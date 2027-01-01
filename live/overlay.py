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

"""The temporary keyframe: how a Client shows what the Host is editing.

It is keyed at the Host's frame in the Action that animates the object, or in a
temporary one when there is none (D-60), and all of it is taken back when the
Host ends. Only OverlayApplier._open tells one case from the other (D-66).
"""

import itertools
import logging
import math
import time

import bpy
from bpy_extras import anim_utils
from replication.interface import session

from .. import interaction_registry, shared_data
from ..bl_types.bl_action import load_fcurve
from .adapter import IDLE, INTERACTING, RESOLVING, ClientAdapter
from .transform import CHANNELS, MATRIX_EPSILON, channel_values, rotation_path

# D-60: name prefix for the local, never-published temporary Action created
# when what is edited has no usable (governing) Action/slot.
TEMP_ACTION_PREFIX = "TL_pose_overlay_"


# As close as Blender itself takes two keyframes for the same one when it inserts
# them (BEZT_BINARYSEARCH_THRESH).
SAME_FRAME = 0.01

# What is shown is looked at again this often even if nothing new arrives, in
# case something else has removed it.
CHECK_INTERVAL = 1.0

# Handles that Blender works out from the neighbours, whatever they were.
FLOWING_HANDLES = frozenset({"AUTO", "AUTO_CLAMPED", "VECTOR"})


def _flowing(point) -> bool:
    return (point.handle_left_type in FLOWING_HANDLES
            and point.handle_right_type in FLOWING_HANDLES)


def _index_at(points, frame: float):
    """Index of the keyframe at a frame, or None. They are in order."""
    index = _index_after(points, frame)
    if index < len(points) and points[index].co.x < frame + SAME_FRAME:
        return index
    return None


def _index_after(points, frame: float) -> int:
    """Index of the first keyframe that is not before a frame."""
    low, high = 0, len(points)
    while low < high:
        middle = (low + high) // 2
        if points[middle].co.x <= frame - SAME_FRAME:
            low = middle + 1
        else:
            high = middle
    return low


def _fcurve_container(action, owner):
    """The F-Curve collection actually backing an object's Action.

    Blender 5.0 moved F-Curves off the Action into per-slot channelbags, so
    ``action.fcurves`` no longer exists.

    D-60 / KI-09: the only usable slot is the one the object actually has
    assigned (``animation_data.action_slot``). We deliberately do NOT fall
    back to ``action.slots[0]``: that slot may belong to another ID, and
    writing into its channelbag would produce keys nothing evaluates. When
    there is no governing slot the caller treats the Action as unusable and
    creates a temporary one (D-60).
    """
    animation_data = owner.animation_data
    slot = animation_data.action_slot if animation_data is not None else None
    if slot is None:
        return None

    return anim_utils.action_ensure_channelbag_for_slot(action, slot).fcurves


def _new_fcurve(fcurves, data_path: str, index: int, group: str):
    return fcurves.new(data_path, index=index, group_name=group)


def _in_host(action, curve):
    """The curve as the Host has it: its data, None if the Host has no such
    curve, or False if that is not known."""
    if action.name.startswith("TL_") and not action.uuid:
        return None
    node = (session.repository.graph.get(action.uuid)
            if session.repository else None)
    if node is None or not node.data:
        return False
    same = {}
    for slot in action.slots:
        name = (slot.target_id_type, slot.name_display)
        same[name] = same.get(name, -1) + 1
        bag = anim_utils.action_get_channelbag_for_slot(action, slot)
        if bag is None or bag.fcurves.find(
                curve.data_path, index=curve.array_index) != curve:
            continue
        slots = [data for data in node.data["slots"].values()
                 if (data["target_id_type"], data["name_display"]) == name]
        if same[name] >= len(slots):
            return False
        return next(
            (data for data in slots[same[name]]["fcurves"]
             if data["data_path"] == curve.data_path
             and data["dumped_array_index"] == curve.array_index), None)
    return False


def as_in_host(curve):
    """Undo what was done to the curve in this Client."""
    data = _in_host(curve.id_data, curve)
    if data:
        load_fcurve(data, curve)
    elif data is None:
        curve.keyframe_points.clear()


def redraw_keyframes():
    """Blender does not redraw these editors when a script moves a keyframe."""
    for window in bpy.context.window_manager.windows:
        for area in window.screen.areas:
            if area.type in {'DOPESHEET_EDITOR', 'GRAPH_EDITOR'}:
                area.tag_redraw()


class TemporaryKey:
    """The temporary keyframe of one F-Curve, and what it has to give back.

    Only plain values are kept, never a keyframe: Blender moves them all in
    memory each time that one is inserted or removed.
    """

    __slots__ = (
        "frame", "index", "value", "flowing", "alone", "covered", "around",
        "span")

    def __init__(self):
        self.frame = None  # None while there is none
        self.index = 0
        self.value = 0.0
        self.flowing = False  # its own handles are worked out by Blender
        self.alone = False  # in the curve
        # Value and handles of the keyframe that was already there
        self.covered = None
        # Otherwise, frame and handles of those before and after: Blender
        # shortens them when it inserts one between them, and does not give
        # them back when it is removed.
        self.around = ()
        # Between which frames it can be moved, as if inserted again
        self.span = None

    def put(self, curve, frame: float, value: float):
        """Have the keyframe there, moving it if that is enough: inserting and
        removing one takes longer."""
        points = curve.keyframe_points
        point = self._point(curve)
        if point is not None and self.frame == frame and value == self.value:
            return
        if point is not None and self.frame != frame and not (
                self.span and self.span[0] < frame < self.span[1]):
            self._remove(points, point)
            point = None
        # As few properties as possible: Blender works after each of them
        is_new = point is None
        if is_new:
            point = self._insert(points, frame, value)
            self.alone = len(points) == 1
            if not self.flowing:
                point.handle_left.y = value
                point.handle_right.y = value
        where = (frame if self.covered is None else point.co.x, value)
        if self.flowing or is_new:
            point.co = where
        else:
            point.co_ui = where  # with its handles
        self.frame, self.value = frame, value
        if is_new or not self.alone:
            curve.update()

    def _point(self, curve):
        """The keyframe, or None if it is not there any more.

        Then it has been dragged away in this Client: which one it is now can't
        be told, and it may have replaced one of the Host."""
        if self.frame is None:
            return None
        points = curve.keyframe_points
        try:
            point = points[self.index]
            if abs(point.co.x - self.frame) <= SAME_FRAME:
                return point
        except IndexError:
            pass
        self.index = _index_at(points, self.frame)
        if self.index is None:
            self.frame, self.index = None, 0
            as_in_host(curve)
            return None
        return points[self.index]

    def _insert(self, points, frame, value):
        self.frame = frame
        self.covered, self.around, self.span = None, (), None
        self.index = index = _index_after(points, frame)
        if index < len(points) and points[index].co.x < frame + SAME_FRAME:
            point = points[index]
            self.covered = (point.co.y, tuple(point.handle_left),
                            tuple(point.handle_right))
            self.flowing = len(points) > 1 and _flowing(point)
            return point

        before = points[index - 1] if index else None
        after = points[index] if index < len(points) else None
        beside = [point for point in (before, after) if point]
        self.around = [(point.co.x, tuple(point.handle_left),
                        tuple(point.handle_right)) for point in beside]
        if all(map(_flowing, beside)):
            self.span = (before.co.x + SAME_FRAME if before else -math.inf,
                         after.co.x - SAME_FRAME if after else math.inf)
        points.insert(frame, value, options={"FAST"})
        # Alone in the curve, Blender leaves them where they are
        self.flowing = len(points) > 1 and _flowing(points[index])
        return points[index]

    def take_out(self, curve):
        """Leave the curve as it was before."""
        points = curve.keyframe_points
        point = self._point(curve)
        if point is not None:
            self._remove(points, point)
            curve.update()

    def _remove(self, points, point):
        self.frame = None
        if self.covered:
            point.co.y, point.handle_left, point.handle_right = self.covered
        else:
            points.remove(point, fast=True)
            for frame, left, right in self.around:
                index = _index_at(points, frame)
                if index is not None:
                    points[index].handle_left = left
                    points[index].handle_right = right


class Overlay:
    """The temporary keyframes of one key, plus all that is needed to undo them."""

    def __init__(self, key, owner, name: str, frame: int):
        self.key = key
        self.owner = owner  # the object that has the Action
        self.name = name
        self.frame = frame
        # (data_path, array_index) -> TemporaryKey. Holds no RNA wrappers.
        self.keys = {}
        # Of those, the curves that had to be added to the Action, and what the
        # property was: without a curve, nothing gives it back.
        self.created = {}
        # (Action, slot handle) the keyframes were written into.
        self.target = None
        # What is keyed, as (channel, (data_path, array_index)), and the rotation
        # property that is in it.
        self.channels, self.rotation = (), None
        # Whether that is the temporary Action of its owner (D-60).
        self.in_temp = False
        # What is shown, and when it was last looked at.
        self.shown = None
        self.checked = 0.0
        # The rotation-mode diagnostic fires once per overlay.
        self.mode_logged = False


class Place:
    """Where the overlays of an owner are keyed now."""

    def __init__(self, target, fcurves, record):
        self.target = target
        self.fcurves = fcurves
        self.record = record  # of the temporary Action, or None (D-60)
        self.curves = {(curve.data_path, curve.array_index): curve
                       for curve in fcurves}


class OverlayApplier(ClientAdapter):
    """Applies streamed transforms as a reversible temporary keyframe overlay.

    The viewer's timeline is never paused, seeked or otherwise driven from
    here: only F-Curve keyframe data at the Host's frame is touched, so the
    loop keeps playing and the edit shows up in context as the playhead passes.

    Each type says whose Action it is, what is keyed and in which path.
    """

    kind = None  # in the InteractionRegistry
    TEMP_PREFIX = TEMP_ACTION_PREFIX

    def __init__(self):
        self.state = IDLE
        self._edits = {}  # key -> Overlay. The uuid of the owner goes first
        self._owners = {}  # uuid -> object
        # D-60: uuid -> temporary-Action record. One shared temporary Action
        # per object, reference-counted by the overlays written into it.
        self._temp_actions = {}
        # Keys whose stream this viewer saw end. An update for one of these is
        # a leftover in flight, not a late join, and must not resurrect the
        # overlay: nothing would ever clean it up again.
        self._ended = set()
        # key -> last update received, and the keys whose overlay something
        # else than the Host has removed: they are shown again at once.
        self._last = {}
        self._removed = {}
        # uuid -> Place, only while the messages that arrived together are
        # applied. Nothing else can remove a curve then.
        self._places = None

    # -- what each type knows --------------------------------------------- #

    @staticmethod
    def _is_owner(datablock) -> bool:
        raise NotImplementedError

    @staticmethod
    def _item(owner, key):
        """What is keyed: the owner, or something in it. None if it is gone."""
        raise NotImplementedError

    @staticmethod
    def _path(key, channel) -> str:
        raise NotImplementedError

    # -- resolution ------------------------------------------------------- #

    def _resolve_owner(self, uuid: str):
        if uuid in self._owners:
            try:
                cached = self._owners[uuid]
                _ = cached.name  # raises ReferenceError once the ID is gone
                return cached
            except ReferenceError:
                self._owners.pop(uuid, None)

        owner = None
        node = session.repository.graph.get(uuid) if session.repository else None
        if node is not None and node.instance is not None:
            try:
                _ = node.instance.name
                owner = node.instance
            except ReferenceError:
                owner = None

        if owner is None:
            from ..bl_types.bl_datablock import get_datablock_from_uuid
            owner = get_datablock_from_uuid(uuid, None)

        if owner is None or not self._is_owner(owner):
            return None

        self._owners[uuid] = owner
        return owner

    @staticmethod
    def _get_action(owner):
        animation_data = owner.animation_data
        if animation_data is None:
            return None
        return animation_data.action

    @staticmethod
    def _target(owner):
        """The Action and the slot that animate the owner now, or None."""
        animation_data = owner.animation_data
        if animation_data is None or animation_data.action is None:
            return None
        slot = getattr(animation_data, "action_slot", None)
        return animation_data.action, slot.handle if slot else None

    @staticmethod
    def _written_fcurves(edit):
        """The F-Curves that hold the overlay, or None if they are gone.

        The Host may have given the owner another Action since then.
        """
        if edit.target is None:
            return None
        action, handle = edit.target
        for slot in action.slots:
            if slot.handle == handle:
                bag = anim_utils.action_get_channelbag_for_slot(action, slot)
                return bag.fcurves if bag else None
        return None

    # -- where it is written ---------------------------------------------- #

    def start(self):
        self._places = {}

    def finish(self):
        self._places = None
        redraw_keyframes()

    def _open(self, edit):
        """The Place to key the overlay in, or None.

        That is the Action that animates the owner or, when there is no usable
        Action or slot, a local temporary Action (D-60). That one is never
        published. It is created once per owner, shared by all of its overlays,
        and kept until the last of them ends."""
        uuid = edit.key[0]
        place = self._places.get(uuid) if self._places is not None else None
        if place is None:
            place = self._find_place(edit)
            if place is None:
                return None
            if self._places is not None:
                self._places[uuid] = place
        if place.record is not None:
            # Each overlay counts, or the Action would be deleted under the
            # others when the first one ends (AC-F1D-07).
            place.record["users"].add(edit.key)
            edit.in_temp = True
        return place

    def _find_place(self, edit):
        action = self._get_action(edit.owner)
        record = self._temp_actions.get(edit.key[0])
        fcurves = None
        if action is not None:
            fcurves = _fcurve_container(action, edit.owner)
        if fcurves is None:
            if record is not None:
                self._drop_temp_action(edit.key[0])
            record = self._create_temp_action(edit)
            fcurves = _fcurve_container(record["action"], edit.owner)
        elif record is not None and action != record["action"]:
            record = None
        return Place(self._target(edit.owner), fcurves, record)

    def _create_temp_action(self, edit):
        """What was there before is remembered, to give it back exactly."""
        owner = edit.owner
        animation_data = owner.animation_data or owner.animation_data_create()
        original_action = animation_data.action
        original_slot = animation_data.action_slot

        temp = bpy.data.actions.new(self.TEMP_PREFIX + owner.name)
        slot = temp.slots.new("OBJECT", owner.name)
        animation_data.action = temp
        animation_data.action_slot = slot

        record = self._temp_actions[edit.key[0]] = {
            "owner": owner,
            "action": temp,
            "original_action": original_action,
            "original_slot": original_slot,
            "users": set(),
        }
        logging.info(
            f"Live Sync: '{owner.name}' has no usable Action/slot; "
            f"created temporary Action '{temp.name}' (D-60)")
        return record

    def _release_temp_action(self, edit):
        """Drop the claim of an overlay on the temporary Action. The last one
        has it removed, and the previous Action and slot restored."""
        if not edit.in_temp:
            return
        edit.in_temp = False
        record = self._temp_actions.get(edit.key[0])
        if record is not None:
            record["users"].discard(edit.key)
            if not record["users"]:
                self._drop_temp_action(edit.key[0])

    def _drop_temp_action(self, uuid, restore=True):
        self._discard_temp_record(self._temp_actions.pop(uuid), restore)
        if self._places is not None:
            self._places.pop(uuid, None)

    @staticmethod
    def _discard_temp_record(record, restore):
        owner = record["owner"]
        try:
            _ = owner.name
        except ReferenceError:
            owner = None
        if owner is not None:
            animation_data = owner.animation_data
            # The Host may have assigned another Action in the meantime.
            if (animation_data is not None and restore
                    and animation_data.action == record["action"]):
                animation_data.action = record["original_action"]
                # Blender rejects assigning a slot when no Action is assigned
                # ("Cannot set slot without an assigned Action"). Only restore
                # the slot when there is an Action to govern it; clearing the
                # Action already clears the slot.
                if record["original_action"] is not None:
                    animation_data.action_slot = record["original_slot"]
        try:
            bpy.data.actions.remove(record["action"])
        except (ReferenceError, RuntimeError):
            pass

    # -- inbound messages ------------------------------------------------- #

    def apply(self, message: dict):
        key = interaction_registry.entity_key(self.kind, message)
        if not all(key):
            return
        action = message.get("action")
        if action == "start":
            self._on_start(key, message)
        elif action == "update":
            self._on_update(key, message)
        elif action == "end":
            self._on_end(key, message)

    def _find(self, key):
        """The owner and what is keyed in it, or None if they are not here."""
        owner = self._resolve_owner(key[0])
        item = self._item(owner, key) if owner is not None else None
        return None if item is None else (owner, item)

    def _track(self, key, owner, item, message):
        edit = self._edits[key] = Overlay(
            key, owner, item.name, int(message.get("frame", 0)))
        self.state = INTERACTING
        return edit

    def _on_start(self, key, message):
        found = self._find(key)
        if found is None:
            logging.info(
                f"Live Sync: ignoring {self.kind} start, "
                f"{'/'.join(key)} not found locally")
            return
        # A restart supersedes whatever was in flight for this key.
        stale = self._edits.pop(key, None)
        if stale is not None:
            self._restore(stale)
        self._ended.discard(key)
        self._track(key, *found, message)

    def _revive_overlay(self, key, message):
        """Rebuild an overlay whose start message this viewer never received.

        The Host begins the stream once, when something is selected, and then
        keeps it open for as long as the selection lasts. A viewer that
        connects after that single start - or that reconnects mid-selection -
        would otherwise drop every update silently and show no temporary
        keyframe at all. An update carries everything a start provides.

        Returns None quietly when it is not present locally: updates arrive at
        a high rate, so a repeated failure must not log.
        """
        if key in self._ended:
            # This viewer already saw the stream end, so the update is a
            # leftover in flight rather than a missed start. Reviving it would
            # leave an overlay no end message will ever clean up.
            return None
        found = self._find(key)
        if found is None:
            return None
        edit = self._track(key, *found, message)
        logging.info(
            f"Live Sync: update arrived with no start for '{edit.name}' "
            f"of '{edit.owner.name}'; rebuilt the overlay at frame "
            f"{edit.frame}")
        return edit

    def _on_update(self, key, message):
        edit = self._edits.get(key) or self._revive_overlay(key, message)
        if edit is None:
            # A start we could not honour (nothing here to key); stay quiet.
            return
        try:
            item = self._item(edit.owner, key)
        except ReferenceError:
            self._edits.pop(key, None)
            return
        if item is None:
            return

        if any(message.get(field) is None for field in CHANNELS):
            return

        self._last[key] = message
        self._removed.pop(key, None)
        self._write(edit, item, int(message.get("frame", edit.frame)), message)

    def _on_end(self, key, message):
        # Record the end before anything else, including when there is no
        # overlay to tear down: a viewer that joined late still has to know the
        # stream is over, so the updates still in flight do not resurrect it.
        self._ended.add(key)
        self._last.pop(key, None)
        self._removed.pop(key, None)

        edit = self._edits.pop(key, None)
        if edit is None:
            return

        self.state = RESOLVING

        # D-60 / A-02 revisado: el overlay NUNCA sobrevive al fin de la
        # transformación, sea cancelada o confirmada. La permanencia solo la
        # da un keyframe real del Host que llegue por porcelain (apply durable
        # + invalidate_overlays). Retener el keyframe temporal en confirmación
        # dejaba huérfanos al cambiar de hueso (VP-23 C) y contradecía los
        # checks de regresión "removed on confirm" / "no orphan keyframe".
        self._restore(edit)

        if not self._edits:
            self.state = IDLE

    # -- writing ---------------------------------------------------------- #

    def _write(self, edit, item, frame: int, message: dict):
        """Key the message, touching only what is not already like that."""
        shown = [frame, item.rotation_mode] + [
            message[field] for field in CHANNELS]
        now = time.monotonic()
        if (shown == edit.shown and now - edit.checked < CHECK_INTERVAL
                and edit.target == self._target_now(edit)):
            return

        if edit.target not in (None, self._target_now(edit)):
            # The Host changed the Action
            self._restore(edit)
        place = self._open(edit)
        if place is None:
            return
        edit.target = place.target
        edit.shown, edit.checked, edit.frame = shown, now, frame

        rotation = rotation_path(item.rotation_mode)
        if not edit.mode_logged:
            edit.mode_logged = True
            # Recorded once per overlay. When a viewer reports that location and
            # scale arrive but rotation does not, the mode and the data path
            # actually written are the first things to compare against the
            # rotation_mode of what is keyed.
            logging.info(
                f"Live Sync: keying '{edit.name}' in {item.rotation_mode} "
                f"mode -> {rotation} at frame {edit.frame}")

        self._suppress_depsgraph(edit.owner)
        groups = channel_values(item, message)
        if edit.rotation != rotation:
            edit.rotation = rotation
            edit.channels = [
                (channel, (self._path(edit.key, channel), index))
                for channel, values in zip(
                    ("location", rotation, "scale"), groups)
                for index in range(len(values))]
        for (channel, where), value in zip(
                edit.channels, itertools.chain(*groups)):
            curve = place.curves.get(where)
            if curve is None:
                curve = place.curves[where] = _new_fcurve(
                    place.fcurves, *where, edit.name)
                edit.created.setdefault(
                    where, getattr(item, channel)[where[1]])
            key = edit.keys.get(where)
            if key is None:
                key = edit.keys[where] = TemporaryKey()
            key.put(curve, frame, float(value))
        place.target[0].update_tag()

    def _target_now(self, edit):
        """What animates the owner, read once for all that arrives together."""
        place = self._places.get(edit.key[0]) if self._places else None
        return place.target if place else self._target(edit.owner)

    # -- restoring -------------------------------------------------------- #

    def _restore(self, edit):
        """Put the viewer's animation back exactly as it was before the overlay."""
        try:
            fcurves = self._written_fcurves(edit)
        except ReferenceError:
            fcurves = None

        if fcurves is not None:
            self._suppress_depsgraph(edit.owner)
            place = (self._places or {}).get(edit.key[0])
            find = (place.curves.get if place and place.target == edit.target
                    else lambda key: fcurves.find(key[0], index=key[1]))
            for channel, key in edit.keys.items():
                curve = find(channel)
                if curve is None:
                    # The Action was rebuilt underneath us; there is nothing
                    # left of ours to undo.
                    continue
                key.take_out(curve)
                if channel in edit.created and not len(curve.keyframe_points):
                    fcurves.remove(curve)
                    if place:
                        place.curves.pop(channel, None)
            edit.target[0].update_tag()
        self._give_back(edit)
        self._release_temp_action(edit)
        self._forget(edit)
        edit.created.clear()

    def _give_back(self, edit):
        """Without a curve, a property stays where the overlay left it. If the
        Host has keyed it meanwhile, its keyframes say where it goes."""
        if not edit.created:
            return
        try:
            action = self._get_action(edit.owner)
            fcurves = _fcurve_container(action, edit.owner) if action else None
            for (path, index), value in edit.created.items():
                if not fcurves or fcurves.find(path, index=index) is None:
                    edit.owner.path_resolve(path)[index] = value
        except (ReferenceError, ValueError):
            pass

    @staticmethod
    def _forget(edit):
        """Its keyframes are not there any more, but what is without a curve
        still has to be given back."""
        edit.keys.clear()
        edit.target = edit.shown = None

    # -- teardown --------------------------------------------------------- #

    def pending(self):
        removed, self._removed = self._removed, {}
        return [self._last[key] for key in removed if key in self._last]

    def reset(self):
        self.cleanup()
        self._ended.clear()
        self._last.clear()
        self._removed.clear()

    def cleanup(self):
        self._removed.update(dict.fromkeys(self._edits))
        for edit in list(self._edits.values()):
            self._restore(edit)
        self._edits.clear()
        # D-60: any temporary Action left without a live overlay is removed
        # and the owner's previous Action/slot restored.
        for uuid in list(self._temp_actions):
            self._drop_temp_action(uuid)
        self._owners.clear()
        self.state = IDLE

    def lift(self, action, curves):
        for edit in self._edits.values():
            try:
                if edit.target is None or edit.target[0] != action:
                    continue
            except ReferenceError:
                continue
            handle = edit.target[1]
            channels = [channel for channel in edit.keys
                        if (handle, *channel) in curves]
            for channel in channels:
                edit.keys.pop(channel).take_out(curves[handle, *channel])
            if channels:
                edit.shown = None
                self._removed[edit.key] = None

    def untouched(self) -> set:
        """Keys of what is where its temporary keyframes say: nobody has moved
        it in this viewer since they were evaluated."""
        frame = bpy.context.scene.frame_current_final
        keys = set()
        for key, edit in self._edits.items():
            try:
                fcurves = self._written_fcurves(edit) or ()
                values = [
                    (edit.owner.path_resolve(curve.data_path),
                     curve.array_index, curve.evaluate(frame))
                    for curve in fcurves
                    if (curve.data_path, curve.array_index) in edit.keys]
            except (ReferenceError, ValueError):
                continue
            if all(abs(value[index] - keyed) < MATRIX_EPSILON
                   for value, index, keyed in values):
                keys.add(key)
        return keys

    def invalidate_overlays(self, reason: str, actions=None):
        """Forget the keyframes of the overlays WITHOUT removing them: those
        written into one of the given Actions (a set of uuids), or all of them.

        BlAction.load removes all of an Action's slots and rebuilds them, so the
        moment an apply lands, every backed-up value an overlay holds is dead.
        Restoring afterwards writes stale values into the freshly applied
        curves: that is how a keyframe the Host had just confirmed vanished on
        the viewer, and how the bone could lose all of them. cleanup() is wrong
        here precisely because it restores.

        Nothing is lost by dropping: the last update received is applied again
        right after, without waiting for the Host.

        The overlays written elsewhere are kept, also those in a temporary
        Action (AC-F5C-30). Their keyframes are still there, and only the
        overlay knows how to remove them.
        """
        dropped = [edit for edit in self._edits.values()
                   if actions is None or self._written_in(edit, actions)]
        self._removed.update(dict.fromkeys(edit.key for edit in dropped))
        for edit in dropped:
            self._forget(edit)
        if actions is None:
            for uuid in list(self._temp_actions):
                self._drop_temp_action(uuid, restore=False)
            for edit in dropped:
                self._give_back(edit)
            self._edits.clear()
            self._owners.clear()
            self._ended.clear()
            self.state = IDLE
        if dropped:
            logging.info(
                f"Live Sync: dropping {len(dropped)} overlay(s) without "
                f"restoring them: {reason}")

    @staticmethod
    def _written_in(edit, actions) -> bool:
        if edit.target is None:
            return False
        try:
            return edit.target[0].uuid in actions
        except ReferenceError:
            return True

    def received(self, uuid: str):
        """Its transform is the final one now: that is what has to be given
        back, and not what there was before."""
        for key, edit in self._edits.items():
            if key[0] != uuid:
                continue
            for path, index in edit.created:
                try:
                    edit.created[path, index] = edit.owner.path_resolve(
                        path)[index]
                except (ReferenceError, ValueError):
                    continue

    # -- helpers ---------------------------------------------------------- #

    @staticmethod
    def _suppress_depsgraph(owner):
        """Keep our own edits from being pushed back to the server.

        Reuses the addon's existing distant-update filter: on_scene_update
        ignores (and consumes) uuids listed in applied_updates.
        """
        try:
            uuid = owner.uuid
        except ReferenceError:
            return
        if uuid and uuid not in shared_data.session.applied_updates:
            shared_data.session.applied_updates.append(uuid)
