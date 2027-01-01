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

"""What the live types that send transforms share: the running operator, the
rotation channels, and the Host half that follows what is selected."""

import logging
import math
import time
import zlib

import bpy
import mathutils

from .adapter import IDLE, INTERACTING, HostAdapter
from .transport import Replacing

# How often what changes is sent, and in how many messages (VP-29)
UPDATE_INTERVAL = 1.0 / 60.0
MESSAGES_PER_UPDATE = 1
# So that none can get near MAX_MESSAGE_SIZE, however long the names are
ITEMS_PER_MESSAGE = 1000

# What is said of each thing
CHANNELS = ("location", "rotation_mode", "rotation", "scale")

# Blender exposes a running operator under several different names depending on
# where you look: the dotted bl_idname ("transform.rotate"), the RNA identifier
# ("TRANSFORM_OT_rotate") and the Python class name. Which one it answers to is
# not stable across versions, so all forms are listed and all are checked.
TRANSFORM_OPERATORS = frozenset({
    "transform.rotate",
    "transform.translate",
    "transform.resize",
    "transform.transform",
    "transform.trackball",
    "TRANSFORM_OT_rotate",
    "TRANSFORM_OT_translate",
    "TRANSFORM_OT_resize",
    "TRANSFORM_OT_transform",
    # The 3D viewport's R key runs the trackball transform when the rotation
    # method is set to Trackball, which is a default on many keymaps. A real
    # session log showed exactly this identifier on the stack while the user
    # rotated a pose bone and nothing streamed.
    "TRANSFORM_OT_trackball",
})

# How long an in-progress transform may produce no motion before it is treated
# as finished.
TRANSFORM_IDLE_TIMEOUT = 1.0

# All that is selected is sent again this often, even if nothing changes, in
# case a viewer has missed something.
HEARTBEAT_INTERVAL = 1.0

# Set once modal_operators has proven unreadable, so the warning is emitted a
# single time instead of on every one of the 60 ticks per second.
_operator_stack_error_reported = False

MATRIX_EPSILON = 1e-4


def interactive_transform_active():
    """Return the running move/rotate/scale modal operator, or None.

    Shared by the live types and handlers.on_scene_update. README 7.8 keeps
    porcelain out of an interactive transform for two reasons: a full
    commit+push cannot keep up at 60 Hz, and pushing intermediate poses makes
    viewers apply them through porcelain, which rebuilds the Action and wipes
    the temporary keyframe overlay the live channel just wrote.

    wm.operators cannot tell: it lists the operators that have finished, so a
    transform is only there once it ends, and it stays last until another
    operator is added. Nothing was sent all that time.
    """
    try:
        running = [op for window in bpy.context.window_manager.windows
                   for op in window.modal_operators]
    except (AttributeError, ReferenceError) as e:
        # Returning None here is indistinguishable from "no transform is
        # running", so an unreadable operator stack used to look exactly like
        # an idle streamer in the log. Reported once: tick() calls this at
        # 60 Hz and the failure, if real, does not come and go.
        global _operator_stack_error_reported
        if not _operator_stack_error_reported:
            _operator_stack_error_reported = True
            logging.warning(
                f"Live Sync: cannot read modal_operators ({e!r}); interactive "
                f"transforms will not be detected and poses will not stream")
        return None

    for op in running:
        for identity in _operator_identities(op):
            if identity in TRANSFORM_OPERATORS:
                return op
    return None


# Operators that keep hold of keyframes while they run: those of the Dope Sheet
# and the Graph Editor, and the sliders of Pose Mode.
KEY_OPERATORS = ("ACTION_OT_", "GRAPH_OT_", "NLA_OT_", "POSE_OT_")


def dragging_keyframes() -> bool:
    """Whether the user is dragging keyframes in this Blender.

    Until they are released, Blender points at them in memory. Writing in their
    curves, or loading their Action, moves them and crashes it (OBS-F1-05).
    """
    for window in bpy.context.window_manager.windows:
        for op in window.modal_operators:
            if (op.bl_idname.startswith(KEY_OPERATORS)
                    or _transforms_keyframes(window, op)):
                return True
    return False


def editing_keyframes() -> bool:
    """Whether an operator is editing keyframes step by step in this Blender: a
    transform, or a slider of the Graph Editor such as Breakdown."""
    for window in bpy.context.window_manager.windows:
        for op in window.modal_operators:
            name = op.bl_idname
            if (name.startswith(("ACTION_OT_", "GRAPH_OT_"))
                    and "select" not in name and "cursor" not in name):
                return True
            if _transforms_keyframes(window, op):
                return True
    return False


def _transforms_keyframes(window, op) -> bool:
    """A transform does not tell in which editor it runs, so any of them counts
    if there is a Graph Editor open. The Dope Sheet has modes of its own."""
    return op.bl_idname in TRANSFORM_OPERATORS and (
        getattr(op.properties, "mode", "").startswith("TIME_")
        or any(area.type == 'GRAPH_EDITOR' for area in window.screen.areas))


def _operator_identities(op):
    """Yield every name Blender may expose for a running operator.

    A running operator answers to its dotted bl_idname, to its RNA
    identifier and to its Python class name. Which attribute is actually
    populated varies with the operator and the Blender version, so all three
    are offered to the caller instead of guessing one.
    """
    bl_idname = getattr(op, "bl_idname", None)
    if bl_idname:
        yield bl_idname

    class_name = type(op).__name__
    if class_name:
        yield class_name

    identifier = getattr(getattr(op, "bl_rna", None), "identifier", None)
    if identifier:
        yield identifier


def matrices_equal(a, b) -> bool:
    for r in range(4):
        for c in range(4):
            if abs(a.row[r][c] - b.row[r][c]) > MATRIX_EPSILON:
                return False
    return True


def rotation_path(rotation_mode: str) -> str:
    """The property that holds the rotation channels in this mode.

    The quaternion property is ``rotation_quaternion``, not ``rotation_quat``:
    PoseBone has no ``rotation_quat`` attribute at all. Keying the wrong path
    silently created curves nothing evaluated, which is why quaternion rotation
    never synced.
    """
    if rotation_mode == "QUATERNION":
        return "rotation_quaternion"
    if rotation_mode == "AXIS_ANGLE":
        return "rotation_axis_angle"
    return "rotation_euler"


def _rotation_values(rotation_mode: str, quat):
    if rotation_mode == "QUATERNION":
        return (quat.w, quat.x, quat.y, quat.z)
    if rotation_mode == "AXIS_ANGLE":
        axis, angle = quat.to_axis_angle()
        return (angle, axis.x, axis.y, axis.z)
    euler = quat.to_euler(rotation_mode)
    return (euler.x, euler.y, euler.z)


def _rotation_to_quaternion(rotation_mode: str, values):
    """Rotation channel values as a quaternion, for cross-mode conversion."""
    if rotation_mode == "QUATERNION":
        return mathutils.Quaternion(values)
    if rotation_mode == "AXIS_ANGLE":
        return mathutils.Quaternion(values[1:], values[0])
    return mathutils.Euler(values, rotation_mode).to_quaternion()


def _rotation_values_for_mode(target_mode: str, source_mode: str, values):
    """Rotation values expressed in the receiving bone's rotation_mode.

    Identical modes pass straight through, which is what preserves a
    multi-turn euler exactly. Converting between different modes has to go
    through a quaternion and is therefore lossy past one turn - unavoidable
    when the two peers genuinely disagree on the representation.
    """
    if source_mode == target_mode:
        return tuple(values)
    return _rotation_values(
        target_mode, _rotation_to_quaternion(source_mode, values))


def channel_values(item, message: dict):
    """Location, rotation and scale to key, in this item's rotation_mode."""
    return (tuple(message["location"]),
            _rotation_values_for_mode(item.rotation_mode,
                                      message["rotation_mode"],
                                      message["rotation"]),
            tuple(message["scale"]))


class SelectionStreamer(HostAdapter):
    """Sends the transform of what is selected, while it is.

    Blender does not write an interactive G/R/S into ``bpy.data`` until it is
    confirmed, so it is read from the evaluated depsgraph.

    What is followed is what is *selected*, not only what is being dragged: the
    viewer's temporary keyframe has to be at the Host's frame_current, so a
    timeline scrub has to reach viewers too.
    """

    def __init__(self):
        # key -> name of its object, matrix_basis in bpy.data when it was
        # selected ("original") and channels last sent ("sent")
        self._items = {}
        self.reset()

    def reset(self):
        self.state = IDLE
        self.frame = None
        # True only while a real drag is in progress, which is narrower than
        # "streaming": the overlay also runs while something is merely
        # selected, and that must not suppress porcelain pushes.
        self.transform_active = False
        self._items.clear()
        self._last_send = 0.0
        self._last_motion = 0.0
        self._last_full = 0.0  # when all of it was sent
        self._joined = None  # how many viewers had connected by then

    # -- what each type knows --------------------------------------------- #

    def _selected(self) -> dict:
        """What has to be sent now: key -> (name of its object, item)."""
        raise NotImplementedError

    def _find(self, key, name):
        """The item of this key in bpy.data, or None if it is gone."""
        raise NotImplementedError

    def _evaluated(self, depsgraph) -> dict:
        """The evaluated items that are being sent, by key."""
        raise NotImplementedError

    def _message(self, action, key, **data) -> dict:
        """To tell that a key starts or ends."""
        raise NotImplementedError

    def _updates(self, items: list):
        """What to send when these (key, channels) have changed. Yields each
        message without its list, the name of the list, and the list."""
        raise NotImplementedError

    # -- the stream ------------------------------------------------------- #

    @staticmethod
    def _active_transform():
        """Return the running transform modal operator, if any."""
        return interactive_transform_active()

    def tick(self, broadcaster):
        transform = self._active_transform()
        selected = self._selected()

        if selected:
            if self.state == IDLE:
                self._begin(broadcaster, selected)
            else:
                self._update_selection(broadcaster, selected)
                # A viewer that has just connected needs all of it, and has
                # it at once.
                joined = broadcaster.joined != self._joined
                old = (time.monotonic() - self._last_full
                       >= HEARTBEAT_INTERVAL)
                self._update(broadcaster, force=joined,
                             heartbeat=joined or old)
        elif self.state == INTERACTING:
            self._finish(broadcaster)

        # Suppressing porcelain (README 7.8) is a strictly narrower condition
        # than streaming: something merely selected must not block it.
        self.transform_active = (
            self.state == INTERACTING
            and transform is not None
            and not self._motion_stalled()
        )

    def _motion_stalled(self):
        """True only when the matched operator is a leftover, not a live drag.

        Idleness alone must not end the stream. A real drag holds the evaluated
        pose away from the bpy.data snapshot even while the mouse is briefly
        still. Only idleness *with everything back at its snapshot* proves the
        operator on the stack is a finished leftover.
        """
        if (time.monotonic() - self._last_motion) <= TRANSFORM_IDLE_TIMEOUT:
            return False
        try:
            evaluated = self._evaluated(
                bpy.context.evaluated_depsgraph_get())
        except (ReferenceError, RuntimeError):
            return True
        return all(
            matrices_equal(item.matrix_basis, self._items[key]["original"])
            for key, item in evaluated.items())

    def _start(self, broadcaster, key, name, item):
        self._items[key] = {
            "name": name,
            # Used later to tell a confirmed transform from a cancelled one
            "original": item.matrix_basis.copy(),
            "sent": None,
        }
        broadcaster.broadcast(
            self._message("start", key, frame=self.frame))

    def _end(self, broadcaster, key) -> bool:
        """Tell that a key is no longer sent. Whether it was cancelled: a
        confirmed transform has been written back to bpy.data by now, and a
        cancelled one was rolled back to the snapshot."""
        record = self._items.pop(key)
        item = self._find(key, record["name"])
        is_cancelled = (item is None
                        or matrices_equal(item.matrix_basis,
                                          record["original"]))
        broadcaster.broadcast(self._message(
            "end", key, frame=self.frame, is_cancelled=is_cancelled))
        return is_cancelled

    def _begin(self, broadcaster, selected=None):
        selected = self._selected() if selected is None else selected
        if not selected:
            return
        self.frame = bpy.context.scene.frame_current
        self.state = INTERACTING
        self._items.clear()
        self._last_send = 0.0
        # Start the idle window fresh: without this a stream could be judged
        # stalled on the very next tick, before the drag had a chance to move.
        self._last_motion = time.monotonic()

        for key, (name, item) in selected.items():
            self._start(broadcaster, key, name, item)
        logging.info(
            f"Live Sync: {type(self).__name__} start on {len(selected)} "
            f"item(s) at frame {self.frame} "
            f"({broadcaster.client_count} viewer(s) connected)")
        # Push the first transforms straight away so the viewer is not left
        # waiting a full update interval.
        self._update(broadcaster, force=True)

    def _update_selection(self, broadcaster, selected=None):
        """Follow what is selected now."""
        selected = self._selected() if selected is None else selected
        if selected.keys() == self._items.keys():
            return
        for key in self._items.keys() - selected.keys():
            self._end(broadcaster, key)
        for key, (name, item) in selected.items():
            if key not in self._items:
                self._start(broadcaster, key, name, item)

    def _update(self, broadcaster, force=False, heartbeat=False):
        now = time.monotonic()
        if not force and (now - self._last_send) < UPDATE_INTERVAL:
            return
        try:
            evaluated = self._evaluated(
                bpy.context.evaluated_depsgraph_get())
        except (ReferenceError, RuntimeError) as e:
            logging.debug(f"Live Sync: depsgraph read failed ({e})")
            return

        # The Host is free to scrub while editing; viewers must follow.
        current_frame = bpy.context.scene.frame_current
        frame_changed = current_frame != self.frame
        self.frame = current_frame
        self._last_send = now

        full = heartbeat or frame_changed
        items = []
        for key, item in evaluated.items():
            record = self._items[key]
            # Comparing the raw channels rather than the matrix is what makes
            # a change from 270 to 630 degrees count as motion at all: both
            # produce an identical matrix.
            mode = item.rotation_mode
            channels = (tuple(item.location), mode,
                        tuple(getattr(item, rotation_path(mode))),
                        tuple(item.scale))
            changed = frame_changed or channels != record["sent"]
            if not changed and not full:
                continue
            if changed:
                # A heartbeat re-send is deliberately NOT counted as motion.
                self._last_motion = now
            record["sent"] = channels
            items.append((key, dict(zip(CHANNELS, channels))))

        if full or len(items) == len(self._items):
            self._last_full = now
            self._joined = broadcaster.joined
        for message, field, group in self._updates(items):
            size = min(ITEMS_PER_MESSAGE,
                       math.ceil(len(group) / MESSAGES_PER_UPDATE))
            for start in range(0, len(group), size):
                part = dict(message, frame=self.frame,
                            **{field: group[start:start + size]})
                if len(items) == len(self._items):
                    # All that is selected
                    part = Replacing(part)
                    part.number = zlib.crc32(
                        repr((message, start)).encode("utf-8"))
                broadcaster.broadcast(part)

    def stop(self, broadcaster):
        if self.state == INTERACTING:
            self._finish(broadcaster)
        self.reset()

    def _finish(self, broadcaster):
        """Tell that nothing is sent any more."""
        cancelled = [self._end(broadcaster, key) for key in list(self._items)]
        logging.info(
            f"Live Sync: {type(self).__name__} end ({len(cancelled)} item(s) "
            f"at frame {self.frame}, cancelled={all(cancelled)})")
        self.reset()
