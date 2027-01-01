# ##### BEGIN GPL LICENSE BLOCK #####
#
#   This program is free software: you can redistribute it and/or modify
#   it under the terms of the GNU General Public License as published by
#   the Free Software Foundation, either version 3 of the License, or
#   (at your option) any later version.
#
#   This program is distributed in the hope that it will be useful,
#   but WITHOUT ANY WARRANTY; without even the implied warranty of
#   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#   GNU General Public License for more details.
#
#   You should have received a copy of the GNU General Public License
#   along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# ##### END GPL LICENSE BLOCK #####

"""Live type ``action_keys`` (D-61): the keyframes being dragged in the Host.

What moves in the Dope Sheet or in the Graph Editor, with a transform, with one
of its sliders or with a value of its panel. All of it is told against the last
data committed of the Action, which both peers have: a Client only needs the
newest message of each curve, whatever it has missed.

When the Host drops them, the Client keeps what it shows until the commit
arrives, so the old animation is never seen again.
"""

import base64
import logging
import time
import zlib
from itertools import chain

import bpy
import numpy as np
from bpy_extras import anim_utils
from replication.constants import UP
from replication.interface import session

from .. import shared_data
from ..bl_types.bl_action import keeping_selection
from .adapter import CHANNEL, IDLE, INTERACTING, ClientAdapter, HostAdapter
from .overlay import redraw_keyframes
from .transform import UPDATE_INTERVAL, editing_keyframes

# Without an operator, as in a value of the panel, the drag is over when
# nothing has changed for this long. Only the time in which Blender answers
# counts: a heavy scene may take longer than this in each step.
REST_TIME = 0.5
LONGEST_TICK = 1 / 30
# How long a Client waits for the commit of what the Host has dropped.
COMMIT_TIMEOUT = 10.0
# Share of its time that each peer gives to this, at most. That of the Client
# is lower because Blender has to evaluate the Action again, and it is playing.
HOST_SHARE = 0.2
CLIENT_SHARE = 0.12
LONGEST_WAIT = 0.3
# What has not changed yet is looked at again this often.
UNCHANGED_WAIT = 0.1
KEYS_PER_MESSAGE = 8000

# A keyframe is a row of numbers: these properties, of one or two columns.
PLACES = (("co", 2), ("handle_left", 2), ("handle_right", 2))
TYPES = (("handle_left_type", 1), ("handle_right_type", 1))
OTHERS = (("amplitude", 1), ("back", 1), ("period", 1), ("easing", 1),
          ("type", 1), ("interpolation", 1))
PROPERTIES = PLACES + TYPES + OTHERS
WHOLE = {"easing", "type", "interpolation"} | {name for name, _ in TYPES}
WIDTH = sum(size for _, size in PROPERTIES)
# The first column of each one
FIRST = {name: sum(size for _, size in PROPERTIES[:index])
         for index, (name, _) in enumerate(PROPERTIES)}
TOLERANCE = 1e-5


# --------------------------------------------------------------------------- #
# Curves and rows
# --------------------------------------------------------------------------- #

def dumped_curves(data: dict) -> list:
    """The curves of a dumped Action, in order: (key, dump of the curve)."""
    return [((slot["target_id_type"], slot["name_display"],
              curve["data_path"], curve["dumped_array_index"]), curve)
            for slot in (data.get("slots") or {}).values()
            for curve in slot.get("fcurves") or ()]


def find_curves(action) -> dict:
    """key -> F-Curve, as in dumped_curves."""
    found = {}
    for slot in action.slots:
        bag = anim_utils.action_get_channelbag_for_slot(action, slot)
        if bag:
            kind, name = slot.target_id_type, slot.name_display
            for curve in bag.fcurves:
                found[kind, name, curve.data_path, curve.array_index] = curve
    return found


def read_rows(*several):
    """The keyframes of a curve, or of several in a single matrix."""
    counts = [len(points) for points in several]
    rows = np.empty((sum(counts), WIDTH), np.float32)
    for name, size in PROPERTIES:
        values, start = np.empty(len(rows) * size, kind_of(name)), 0
        for points, count in zip(several, counts):
            points.foreach_get(name, values[start:start + count * size])
            start += count * size
        rows[:, FIRST[name]:FIRST[name] + size] = values.reshape(-1, size)
    return rows


def write_rows(points, rows, columns):
    """Leave these keyframes in a curve, writing only those columns if they
    are as many as there are. Their handles are final."""
    if len(points) != len(rows):
        with keeping_selection(points):
            points.clear()
            points.add(len(rows))
            write_rows(points, rows, range(WIDTH))
        return
    for name, size in touched(columns):
        first = FIRST[name]
        points.foreach_set(
            name, rows[:, first:first + size].astype(kind_of(name)).ravel())


def dumped_rows(curves: list):
    """The same, of some dumped curves."""
    several = [curve["keyframe_points"] for curve in curves]
    count = sum(curve["keyframes_count"] for curve in curves)
    rows = np.empty((count, WIDTH), np.float32)
    for name, size in PROPERTIES:
        parts = [points[name] for points in several]
        values = (np.frombuffer(b"".join(parts), np.float32)
                  if isinstance(parts[0], bytes)
                  else np.fromiter(chain.from_iterable(parts), np.float32))
        rows[:, FIRST[name]:FIRST[name] + size] = values.reshape(-1, size)
    return rows


def kind_of(name):
    return np.int32 if name in WHOLE else np.float32


def touched(columns) -> list:
    """The properties that have some of these columns."""
    columns = set(columns)
    return [(name, size) for name, size in PROPERTIES
            if not columns.isdisjoint(range(FIRST[name], FIRST[name] + size))]


def pack(values) -> str:
    return base64.b64encode(values.tobytes()).decode("ascii")


def unpack(text: str, dtype):
    return np.frombuffer(base64.b64decode(text), dtype)


class Table:
    """Some curves of a dumped Action, with their keyframes in one matrix:
    reading and comparing them one curve at a time is too slow for a rig."""

    def __init__(self, dumped: list, indices):
        self.indices = np.asarray(indices, np.int32)
        chosen = [dumped[index] for index in self.indices.tolist()]
        self.keys = [key for key, _ in chosen]
        self.counts = np.array(
            [curve["keyframes_count"] for _, curve in chosen], np.int32)
        self.starts = first_rows(self.counts)
        self.rows = dumped_rows([curve for _, curve in chosen])
        # Whether both peers have the same keyframes in the same places
        self.signatures = np.array([
            signature(key, *(curve["keyframe_points"][name]
                             for name, _ in PLACES))
            for key, curve in chosen], np.uint32)

    def update(self, known: dict, signatures):
        """Take from `known`, as key -> rows, the curves that have these
        signatures there and not here."""
        parts = {}
        for number in np.flatnonzero(self.signatures != signatures).tolist():
            key = self.keys[number]
            rows = known.get(key)
            if rows is not None and len(rows) and signatures[number] == signature(
                    key, *(rows[:, FIRST[name]:FIRST[name] + size].tobytes()
                           for name, size in PLACES)):
                parts[number] = rows
        if parts:
            self.rows = np.concatenate([
                parts.get(number, self.rows[start:start + count])
                for number, (start, count) in enumerate(
                    zip(self.starts, self.counts))])
            for number, rows in parts.items():
                self.counts[number] = len(rows)
                self.signatures[number] = signatures[number]
            self.starts = first_rows(self.counts)


def signature(key, *places) -> int:
    return zlib.crc32(b"".join(places), zlib.crc32(repr(key).encode("utf-8")))


def first_rows(counts):
    """Where each curve starts in a matrix with all of them."""
    return np.concatenate(([0], np.cumsum(counts)[:-1])).astype(np.int64)


# --------------------------------------------------------------------------- #
# Host
# --------------------------------------------------------------------------- #

class Block:
    """Curves of a drag that travel in one message."""

    def __init__(self, dumped, indices):
        self.table = Table(dumped, indices)
        self.rows = self.table.rows.copy()  # as they were last read
        self.reads = 0
        self.sent = None  # the last message
        self.is_changed = False
        self.mixed = self._mixed()

    def _mixed(self):
        """Which curves have keyframes of several types. In the others, they
        cannot have changed by moving."""
        types, starts = self.rows[:, FIRST["handle_left_type"]:], self.table.starts
        first = np.repeat(types[starts], self.table.counts, axis=0)
        return np.logical_or.reduceat((types != first).any(axis=1), starts)

    def changes(self, curves, every: bool) -> dict:
        """What has to be done to the base to have what there is now, reading
        `every` property or only what a move can change."""
        table, rows = self.table, self.rows
        spans, others = [], {}
        for number, key in enumerate(table.keys):
            curve = curves.get(key)
            if curve is None:
                continue
            points = curve.keyframe_points
            if len(points) == table.counts[number]:
                start = int(table.starts[number])
                spans.append((start, start + len(points), points,
                              self.mixed[number]))
            else:
                others[number] = read_rows(points)

        # Operators change the type of the handles when they start
        starting, self.reads = self.reads < 3, self.reads + 1
        for name, size in PROPERTIES:
            chosen = spans if every or (name, size) in PLACES or (
                starting and (name, size) in TYPES) else [
                span for span in spans if span[3]]
            if not chosen:
                continue
            first = FIRST[name]
            values = rows[:, first:first + size].astype(kind_of(name)).ravel()
            for start, end, points, _ in chosen:
                points.foreach_get(name, values[start * size:end * size])
            rows[:, first:first + size] = values.reshape(-1, size)
        if starting:
            self.mixed = self._mixed()

        self.is_changed = bool(others) or bool(
            (np.abs(rows - table.rows) > TOLERANCE).any())
        moved = rows != table.rows
        if not others:
            at = np.flatnonzero(moved.any(axis=1))
            columns = np.flatnonzero(moved.any(axis=0))
            counts, source = None, rows
        else:
            # With more or less keyframes, all those of the curve
            parts, at, counts = [], [], table.counts.copy()
            start = 0
            for number, count in enumerate(table.counts.tolist()):
                span = slice(table.starts[number], table.starts[number] + count)
                part, which = others.get(number), None
                if part is None:
                    part = rows[span]
                    which = np.flatnonzero(moved[span].any(axis=1))
                else:
                    which = np.arange(len(part))
                counts[number] = len(part)
                parts.append(part)
                at.append(which + start)
                start += len(part)
            source, at = np.concatenate(parts), np.concatenate(at)
            columns = np.arange(WIDTH)
        # By columns, which compresses better
        return {"curves": pack(table.indices),
                "signatures": pack(table.signatures),
                "counts": None if counts is None else pack(counts),
                "at": pack(at.astype(np.int32)), "columns": columns.tolist(),
                "values": pack(source[np.ix_(at, columns)].T)}


class Drag:
    """An Action whose keyframes are being edited."""

    def __init__(self, data):
        self.data = data  # the last commit, that all is told against
        self.curves = dumped_curves(data)
        self.blocks = None  # until it is known which curves are edited
        self.selected = 0  # how many of the blocks are of what is selected
        self.widened = False  # whether the others are read too
        self.started = time.monotonic()
        self.read = self.read_all = 0.0  # when they were last read
        self.dirty = True  # edited since it was last read
        self.modal = False  # by an operator
        self.edited = 0.0

    @property
    def is_changed(self):
        return any(block.is_changed for block in self.blocks or ())

    def follow(self, indices):
        """Add these curves to those that are read and sent."""
        self.blocks = self.blocks or []
        chosen, keys = [], 0
        for index in indices:
            count = self.curves[index][1]["keyframes_count"]
            if chosen and keys + count > KEYS_PER_MESSAGE:
                self.blocks.append(Block(self.curves, chosen))
                chosen, keys = [], 0
            if count:
                chosen.append(index)
                keys += count
        if chosen:
            self.blocks.append(Block(self.curves, chosen))


class HostKeyStreamer(HostAdapter):
    """Sends the keyframes that are edited step by step."""

    def __init__(self):
        self._drags = {}  # uuid of the Action -> Drag
        self._reports = {}  # uuid of the Action -> when it was last edited
        self._handed = set()
        # Seconds in which Blender was not busy, and when they were counted
        self._free, self._ticked = 0.0, time.monotonic()
        self.reset()

    def reset(self):
        self.state = IDLE
        self._drags.clear()
        self._next = 0.0
        self._joined = None

    def reported(self, datablock, finished):
        if not isinstance(datablock, bpy.types.Action) or not datablock.uuid:
            return False
        uuid, now = datablock.uuid, self._free
        node = session.repository.graph.get(uuid)
        if (node is None or node.state != UP or not node.data
                or node.owner != session.repository.username):
            return False
        modal = editing_keyframes()
        known, self._reports[uuid] = self._reports.get(uuid), now
        drag = self._drags.get(uuid)
        if drag and drag.modal and not modal:
            # Dropped or cancelled: `tick` ends it
            return True
        if not modal and (finished or known is None
                          or now - known > REST_TIME):
            # A single edit: it is just committed
            return False
        if drag is None or drag.data is not node.data:
            drag = self._drags[uuid] = Drag(node.data)
        drag.dirty, drag.modal, drag.edited = True, modal, now
        self.state = INTERACTING
        return True

    @property
    def holding(self):
        return bool(self._drags)

    def handed_off(self):
        handed, self._handed = self._handed, set()
        return handed

    def stop(self, broadcaster):
        for uuid, drag in list(self._drags.items()):
            self._end(broadcaster, uuid, drag)
        self.reset()

    def tick(self, broadcaster):
        now = time.monotonic()
        self._free += min(now - self._ticked, LONGEST_TICK)
        self._ticked = now
        if not self._drags:
            return
        joined = broadcaster.joined != self._joined
        self._joined = broadcaster.joined
        modal = editing_keyframes()
        is_time, sent = now >= self._next, False
        for uuid, drag in list(self._drags.items()):
            node = session.repository.graph.get(uuid)
            if node is None or node.instance is None:
                self._end(broadcaster, uuid, drag)
                continue
            over = node.data is not drag.data or (
                not modal and (drag.modal
                               or self._free - drag.edited > REST_TIME))
            # The Dope Sheet reports every Action it shows, edited or not
            if over or joined or (drag.dirty and is_time and (
                    drag.is_changed or now - drag.read > UNCHANGED_WAIT)):
                self._send(broadcaster, uuid, drag, node.instance,
                           joined, over)
                sent = True
            if over:
                self._end(broadcaster, uuid, drag, node.data is drag.data)
        if sent:
            end = time.monotonic()
            self._next = end + min(LONGEST_WAIT, max(
                UPDATE_INTERVAL, (end - now) * (1 / HOST_SHARE - 1)))
        if not self._drags:
            self.state = IDLE

    def _end(self, broadcaster, uuid, drag, pending=True):
        del self._drags[uuid]
        if drag.is_changed and pending:
            # Blender only reports the end of some of these edits
            self._handed.add(uuid)
        broadcaster.broadcast({
            "channel": CHANNEL, "kind": "action_keys", "action": "end",
            "action_uuid": uuid, "is_cancelled": not drag.is_changed})

    def _send(self, broadcaster, uuid, drag, action, again, over):
        drag.dirty, drag.read = False, time.monotonic()
        curves = find_curves(action)
        if drag.blocks is None:
            drag.follow(self._selected(drag, curves))
            drag.selected = len(drag.blocks)
        every = over or not drag.modal
        chosen, others = (drag.blocks[:drag.selected],
                          drag.blocks[drag.selected:])
        self._changes(broadcaster, uuid, drag, curves, chosen, again, every)
        if any(block.is_changed for block in chosen) and not (
                drag.widened and (over or again)):
            return
        if not (over or any(block.is_changed for block in others)
                or drag.read - max(drag.started, drag.read_all)
                > LONGEST_WAIT):
            drag.dirty = True
            return
        # Perhaps what is edited is not what is selected
        drag.read_all = drag.read
        if not drag.widened:
            drag.widened = True
            known = {index for block in drag.blocks
                     for index in block.table.indices.tolist()}
            drag.follow(index for index in range(len(drag.curves))
                        if index not in known)
            others = drag.blocks[drag.selected:]
        self._changes(broadcaster, uuid, drag, curves, others, again, every)

    @staticmethod
    def _changes(broadcaster, uuid, drag, curves, blocks, again, every):
        for block in blocks:
            was_changed = block.is_changed
            changes = block.changes(curves, every)
            if not block.is_changed and not was_changed:
                continue
            if changes != block.sent or again:
                block.sent = changes
                broadcaster.broadcast({
                    "channel": CHANNEL, "kind": "action_keys",
                    "action": "update", "action_uuid": uuid,
                    "block": drag.blocks.index(block), **changes})

    @staticmethod
    def _selected(drag, curves):
        """The curves with something selected, which is what the operators
        edit."""
        settings = bpy.context.scene.tool_settings
        if settings.use_proportional_action or settings.use_proportional_fcurve:
            return range(len(drag.curves))
        selected = []
        for index, (key, _) in enumerate(drag.curves):
            points = curves[key].keyframe_points if key in curves else ()
            flags = np.empty(len(points), bool)
            for name in ("select_control_point", "select_left_handle",
                         "select_right_handle"):
                if len(points):
                    points.foreach_get(name, flags)
                    if flags.any():
                        selected.append(index)
                        break
        return selected


# --------------------------------------------------------------------------- #
# Client
# --------------------------------------------------------------------------- #

class Shown:
    """The curves of an Action that show what the Host is dragging."""

    def __init__(self):
        # key of the curve -> its own keyframes and the columns written, or
        # None if it is not as in the Host, and is left alone.
        self.curves = {}
        self.rows = {}  # key of the curve -> what it shows
        self.blocks = {}  # block -> (data, curves, signatures), Table


class ClientKeyApplier(ClientAdapter):
    """Writes them in the Action of the Client, and can take them back."""

    early = True  # the temporary keyframes go over them

    def __init__(self):
        self._clear()

    def _clear(self):
        self.state = IDLE
        self._shown = {}  # uuid of the Action -> Shown
        self._last = {}  # uuid of the Action -> block -> last message
        self._waiting = {}  # the same, for those still to be written
        self._deadlines = {}  # uuid of the Action dropped -> of its commit
        self._next = 0.0

    # -- the contract ----------------------------------------------------- #

    def apply(self, message):
        uuid = message.get("action_uuid")
        if not uuid:
            return
        if message["action"] == "update":
            for known in (self._last, self._waiting):
                known.setdefault(uuid, {})[message.get("block")] = message
            self._deadlines.pop(uuid, None)
            self.state = INTERACTING
        elif message.get("is_cancelled"):
            self._forget(uuid, restore=True)
        else:
            self._write(uuid, self._waiting.pop(uuid, {}))
            if uuid in self._shown:
                self._deadlines[uuid] = time.monotonic() + COMMIT_TIMEOUT
            else:
                self._forget(uuid)

    def pending(self):
        now = time.monotonic()
        for uuid, deadline in list(self._deadlines.items()):
            if now > deadline:
                logging.warning(
                    f"Live Sync: the keyframes of {uuid} did not arrive; "
                    f"going back to the last ones received")
                self._forget(uuid, restore=True)
        if now < self._next:
            return []
        waiting, self._waiting = self._waiting, {}
        return [message for blocks in waiting.values()
                for message in blocks.values()]

    def finish(self):
        start = time.monotonic()
        if start < self._next:
            return
        waiting, self._waiting = self._waiting, {}
        for uuid, messages in waiting.items():
            self._write(uuid, messages)
        end = time.monotonic()
        # Showing it includes the temporary keyframes that are over it
        self._next = end + min(
            LONGEST_WAIT, 2 * (end - start) * (1 / CLIENT_SHARE - 1))
        redraw_keyframes()

    def cleanup(self):
        for uuid in list(self._shown):
            self._restore(uuid)
        self._waiting = {uuid: dict(blocks)
                         for uuid, blocks in self._last.items()}
        self._next = 0.0
        self.state = IDLE

    def reset(self):
        self.cleanup()
        self._clear()

    def invalidate_overlays(self, reason, actions=None):
        for uuid in list(self._last):
            if actions is None or uuid in actions:
                # It may be the commit that they are told against, late. At
                # once, so that it is not seen without them.
                self._shown.pop(uuid, None)
                self._waiting.pop(uuid, None)
                self._write(uuid, self._last[uuid])
                if uuid in self._deadlines and uuid not in self._shown:
                    self._forget(uuid)

    # -- writing ---------------------------------------------------------- #

    def _forget(self, uuid, restore=False):
        if restore:
            self._restore(uuid)
        for known in (self._shown, self._last, self._waiting,
                      self._deadlines):
            known.pop(uuid, None)
        if not self._last:
            self.state = IDLE

    @staticmethod
    def _action(uuid):
        """The Action and its last data, if they are the same. Without a
        session, only the Action."""
        repository = getattr(session, "repository", None)
        node = repository.graph.get(uuid) if repository else None
        try:
            if node and node.instance and node.instance.name:
                return node.instance, node.data if node.state == UP else None
        except ReferenceError:
            pass
        return next((action for action in bpy.data.actions
                     if action.uuid == uuid), None), None

    def _lift(self, action, curves):
        """The temporary keyframes that are in those curves come back after
        writing in them."""
        handles = {(slot.target_id_type, slot.name_display): slot.handle
                   for slot in action.slots}
        curves = {(handles[key[:2]], *key[2:]): curve
                  for key, curve in curves.items()}
        for peer in self.peers:
            if peer is not self:
                peer.lift(action, curves)

    @staticmethod
    def _tag(uuid, action):
        """Have it evaluated, and not taken for an edit of this Client."""
        action.update_tag()
        if uuid not in shared_data.session.applied_updates:
            shared_data.session.applied_updates.append(uuid)

    def _write(self, uuid, messages):
        action, data = self._action(uuid)
        if not messages or not data:
            return
        shown, curves = self._shown.get(uuid) or Shown(), find_curves(action)
        ready = []
        for message in messages.values():
            try:
                ready.append(self._read(shown, data, curves, message))
            except (ValueError, IndexError, KeyError, TypeError) as e:
                logging.info(f"Live Sync: bad keyframes ignored ({e!r})")
        lifted = {key: curves[key] for spans, _, _ in ready for key in spans}
        if not lifted:
            return
        self._shown[uuid] = shown
        self._lift(action, lifted)
        self._back_up(shown, curves, ready)
        for spans, rows, columns in ready:
            values = [(name, size, rows[:, FIRST[name]:FIRST[name] + size]
                       .astype(kind_of(name)).ravel())
                      for name, size in touched(columns)]
            for key, (start, end, _) in spans.items():
                points = curves[key].keyframe_points
                if shown.curves[key] is None:
                    continue
                own, written = shown.curves[key]
                known = written.issubset(columns)
                written.update(columns)
                if known and len(points) == end - start:
                    for name, size, flat in values:
                        points.foreach_set(name, flat[start * size:end * size])
                else:
                    write_rows(points, rows[start:end], written)
                shown.rows[key] = rows[start:end]
        self._tag(uuid, action)

    @staticmethod
    def _back_up(shown, curves, ready):
        """Keep what the curves that are new have, if it is what the Host
        started from."""
        new = [(key, base) for spans, _, _ in ready
               for key, (_, _, base) in spans.items() if key not in shown.curves]
        if not new:
            return
        every = [curves[key].keyframe_points for key, _ in new]
        rows, start = read_rows(*every), 0
        for (key, base), points in zip(new, every):
            own = rows[start:start + len(points)]
            start += len(points)
            same = len(own) == len(base) and (
                np.abs(own[:, :2] - base[:, :2]) < 1e-3).all()
            shown.curves[key] = (own, set()) if same else None

    @staticmethod
    def _read(shown, data, curves, message):
        """What a message leaves: the curves to write, as key -> (first row,
        last row, base rows), the rows, and the columns that have changed."""
        block = message["block"]
        source = (message["curves"], message["signatures"])
        signatures = unpack(source[1], np.uint32)
        known, table = shown.blocks.get(block, (None, None))
        if known is None or known[0] is not data or known[1] != source:
            table = Table(dumped_curves(data), unpack(source[0], np.int32))
            # Dropped a moment ago, and edited again before that commit arrives
            table.update(shown.rows, signatures)
            shown.blocks[block] = (data, source), table
        # Those that do not match are of a commit that is yet to come
        match = table.signatures == signatures

        at, columns = unpack(message["at"], np.int32), message["columns"]
        values = unpack(message["values"], np.float32).reshape(
            len(columns), len(at)).T
        if message["counts"] is None:
            counts, starts = table.counts, table.starts
            rows = table.rows.copy()
        else:
            counts = unpack(message["counts"], np.int32)
            starts = first_rows(counts)
            if len(counts) != len(table.counts) or (counts < 0).any():
                raise ValueError("curves missing")
            rows = np.zeros((int(counts.sum()), WIDTH), np.float32)
            for number in np.flatnonzero(counts == table.counts).tolist():
                count = int(counts[number])
                start, first = starts[number], table.starts[number]
                rows[start:start + count] = table.rows[first:first + count]
        if len(at):
            rows[np.ix_(at, columns)] = values
        ends = starts + counts

        changed = set(np.unique(np.searchsorted(
            ends, at, side="right")).tolist())
        changed.update(np.flatnonzero(counts != table.counts).tolist())
        spans = {}
        for number, key in enumerate(table.keys):
            if match[number] and key in curves and (
                    number in changed or key in shown.curves):
                first = table.starts[number]
                spans[key] = (int(starts[number]), int(ends[number]),
                              table.rows[first:first + table.counts[number]])
        # In order, as Blender leaves them when they are dropped
        back = np.flatnonzero(np.diff(rows[:, 0]) < 0) + 1
        for number in set(np.searchsorted(ends, back, side="right").tolist()):
            start, end = starts[number], ends[number]
            rows[start:end] = rows[start:end][
                np.argsort(rows[start:end, 0], kind="stable")]
        return spans, rows, columns

    def _restore(self, uuid):
        shown = self._shown.pop(uuid, None)
        action, _ = self._action(uuid)
        if shown is None or action is None:
            return
        curves = find_curves(action)
        ours = {key: own for key, own in shown.curves.items()
                if own and key in curves}
        self._lift(action, {key: curves[key] for key in ours})
        for key, (rows, columns) in ours.items():
            write_rows(curves[key].keyframe_points, rows, columns)
        self._tag(uuid, action)
