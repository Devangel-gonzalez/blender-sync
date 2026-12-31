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

import logging

import bpy
from replication.interface import session

from .. import interaction_registry, shared_data
from .adapter import IDLE, INTERACTING, RESOLVING, ClientAdapter
from .transform import MATRIX_EPSILON, channel_values, rotation_path

# D-60: name prefix for the local, never-published temporary Action created
# when what is edited has no usable (governing) Action/slot.
TEMP_ACTION_PREFIX = "TL_pose_overlay_"


def _find_point(fcurve, frame: float):
    """Fresh lookup of the keyframe at a frame.

    Keyframe wrappers are invalidated as soon as the point collection is
    rebuilt (an insert, or an fcurve.update()), so they must never be held
    across operations - always re-resolve by frame right before use.
    """
    for point in fcurve.keyframe_points:
        if abs(point.co.x - frame) < 0.5:
            return point
    return None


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
    from bpy_extras import anim_utils

    animation_data = owner.animation_data
    slot = animation_data.action_slot if animation_data is not None else None
    if slot is None:
        return None

    return anim_utils.action_ensure_channelbag_for_slot(action, slot).fcurves


def _new_fcurve(fcurves, data_path: str, index: int, group: str):
    return fcurves.new(data_path, index=index, group_name=group)


def redraw_keyframes():
    """Blender does not redraw these editors when a script moves a keyframe."""
    for window in bpy.context.window_manager.windows:
        for area in window.screen.areas:
            if area.type in {'DOPESHEET_EDITOR', 'GRAPH_EDITOR'}:
                area.tag_redraw()


class Overlay:
    """The temporary keyframe of one key, plus all that is needed to undo it."""

    def __init__(self, key, owner, name: str, frame: int):
        self.key = key
        self.owner = owner  # the object that has the Action
        self.name = name
        self.frame = frame
        # (data_path, array_index) -> plain-data backup. Holds no RNA wrappers.
        self.backups = {}
        # (data_path, array_index) for curves we had to add to the Action.
        self.created_curves = []
        # (Action, slot handle) the keyframes were written into.
        self.target = None
        # Whether that is the temporary Action of its owner (D-60).
        self.in_temp = False
        # The rotation-mode diagnostic fires once per overlay. It cannot key
        # off `backups` being empty: a frame change clears backups, so while
        # the Host scrubs the timeline that would log on every single frame.
        self.mode_logged = False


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

    @classmethod
    def _written_fcurves(cls, edit):
        """The F-Curves that hold the overlay, or None if they are gone.

        The Host may have given the owner another Action since then.
        """
        action = cls._get_action(edit.owner)
        if edit.target is None or edit.target == cls._target(edit.owner):
            return (None if action is None
                    else _fcurve_container(action, edit.owner))
        action, handle = edit.target
        for slot in action.slots:
            if slot.handle == handle:
                from bpy_extras import anim_utils
                bag = anim_utils.action_get_channelbag_for_slot(action, slot)
                return bag.fcurves if bag else None
        return None

    # -- where it is written ---------------------------------------------- #

    def _open(self, edit):
        """The F-Curves to key the overlay in, or None.

        Those of the Action that animates the owner or, when there is no usable
        Action or slot, those of a local temporary Action (D-60). That one is
        never published. It is created once per owner, shared by all of its
        overlays, and kept until the last of them ends."""
        action = self._get_action(edit.owner)
        record = self._temp_actions.get(edit.key[0])
        fcurves = None
        if action is not None:
            fcurves = _fcurve_container(action, edit.owner)
        if fcurves is None:
            if record is None:
                record = self._create_temp_action(edit)
            fcurves = _fcurve_container(record["action"], edit.owner)
        elif record is not None and action != record["action"]:
            record = None

        if record is not None:
            # Each overlay counts, or the Action would be deleted under the
            # others when the first one ends (AC-F1D-07).
            record["users"].add(edit.key)
            edit.in_temp = True
        edit.target = self._target(edit.owner)
        return fcurves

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
        if record is None:
            return
        record["users"].discard(edit.key)
        if record["users"]:
            return
        self._temp_actions.pop(edit.key[0], None)
        self._discard_temp_record(record, restore=True)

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

        # A payload carries either the raw rotation channels or, from an older
        # Host build, only matrix_basis. Either is enough to write the overlay.
        if not message.get("matrix_basis") and message.get("rotation") is None:
            return

        self._move(edit, int(message.get("frame", edit.frame)))
        self._write(edit, item, message)

    def _move(self, edit, frame: int):
        """The Host scrubbed mid-edit, or changed the Action: have the overlay
        written there, and leave what it was in exactly as it was.

        While the Action is the same its curves are kept: adding or removing
        one has Blender build the relations of the whole scene again."""
        if edit.target not in (None, self._target(edit.owner)):
            self._restore(edit)
        elif frame != edit.frame:
            self._restore_points(edit)
        edit.frame = frame

    def _on_end(self, key, message):
        # Record the end before anything else, including when there is no
        # overlay to tear down: a viewer that joined late still has to know the
        # stream is over, so the updates still in flight do not resurrect it.
        self._ended.add(key)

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

    def _write(self, edit, item, message: dict):
        self._suppress_depsgraph(edit.owner)
        fcurves = self._open(edit)
        if fcurves is None:
            return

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

        for channel, values in zip(("location", rotation, "scale"),
                                   channel_values(item, message)):
            data_path = self._path(edit.key, channel)
            for index, value in enumerate(values):
                fcurve = fcurves.find(data_path, index=index)
                if fcurve is None:
                    fcurve = _new_fcurve(fcurves, data_path, index, edit.name)
                    edit.created_curves.append((data_path, index))
                self._backup(edit, fcurve, data_path, index)
                self._set_keyframe(fcurve, edit.frame, float(value))

        current = self._get_action(edit.owner)
        if current is not None:
            current.update_tag()

    @staticmethod
    def _set_keyframe(fcurve, frame: int, value: float):
        """Insert or update the single temporary keyframe for this channel.

        Uses the FAST path and reuses an existing point rather than recreating
        it, so a dragged transform stays cheap at 60 updates per second.
        """
        point = _find_point(fcurve, frame)
        if point is not None:
            point.co.y = value
            point.handle_left.y = value
            point.handle_right.y = value
            fcurve.update()
            return

        fcurve.keyframe_points.insert(frame, value, options={"FAST"})
        fcurve.update()

    @staticmethod
    def _backup(edit, fcurve, data_path: str, index: int) -> dict:
        """Snapshot the channel's state at the target frame, once.

        Only plain values are stored. Keyframe and F-Curve wrappers go stale as
        soon as the collection is rebuilt, so restoring re-resolves both.
        """
        backup_key = (data_path, index)
        if backup_key in edit.backups:
            return edit.backups[backup_key]

        existing = _find_point(fcurve, edit.frame)
        backup = {
            "data_path": data_path,
            "array_index": index,
            "frame": float(edit.frame),
            "created": existing is None,
            "co": tuple(existing.co) if existing else None,
            "handle_left": tuple(existing.handle_left) if existing else None,
            "handle_right": tuple(existing.handle_right) if existing else None,
        }
        edit.backups[backup_key] = backup
        return backup

    # -- restoring -------------------------------------------------------- #

    def _restore_points(self, edit):
        """Put the keyframes back as they were before the overlay, and return
        the F-Curves that held it, if they are still there."""
        try:
            fcurves = self._written_fcurves(edit)
        except ReferenceError:
            fcurves = None

        if fcurves is not None:
            self._suppress_depsgraph(edit.owner)

            for backup in list(edit.backups.values()):
                fcurve = fcurves.find(
                    backup["data_path"], index=backup["array_index"]
                )
                if fcurve is None:
                    # The Action was rebuilt underneath us (repository apply);
                    # there is nothing left of ours to undo.
                    continue

                point = _find_point(fcurve, backup["frame"])
                if point is None:
                    continue

                try:
                    if backup["created"]:
                        # A point we inserted: drop it so no orphan survives.
                        fcurve.keyframe_points.remove(point)
                    else:
                        point.co = backup["co"]
                        point.handle_left = backup["handle_left"]
                        point.handle_right = backup["handle_right"]
                    fcurve.update()
                except (ReferenceError, RuntimeError, TypeError):
                    continue

        edit.backups.clear()
        return fcurves

    def _restore(self, edit):
        """Put the viewer's animation back exactly as it was before the overlay."""
        fcurves = self._restore_points(edit)
        if fcurves is not None:
            for data_path, array_index in list(edit.created_curves):
                try:
                    fcurve = fcurves.find(data_path, index=array_index)
                    if fcurve is not None and not len(fcurve.keyframe_points):
                        fcurves.remove(fcurve)
                except (ReferenceError, RuntimeError, TypeError):
                    continue

        edit.created_curves.clear()
        edit.target = None
        self._release_temp_action(edit)

    # -- teardown --------------------------------------------------------- #

    def cleanup(self):
        for edit in list(self._edits.values()):
            self._restore(edit)
        self._edits.clear()
        # D-60: any temporary Action left without a live overlay is removed
        # and the owner's previous Action/slot restored.
        for record in list(self._temp_actions.values()):
            self._discard_temp_record(record, restore=True)
        self._temp_actions.clear()
        self._owners.clear()
        self.state = IDLE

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
                    if (curve.data_path, curve.array_index) in edit.backups]
            except (ReferenceError, ValueError):
                continue
            if all(abs(value[index] - keyed) < MATRIX_EPSILON
                   for value, index, keyed in values):
                keys.add(key)
        return keys

    def invalidate_overlays(self, reason: str, actions=None):
        """Drop overlays WITHOUT restoring them: those written into one of the
        given Actions (a set of uuids), or all of them.

        BlAction.load removes all of an Action's slots and rebuilds them, so the
        moment an apply lands, every fcurve wrapper and backed-up value an
        overlay holds is dead. Restoring afterwards writes stale values into the
        freshly applied curves: that is how a keyframe the Host had just
        confirmed vanished on the viewer, and how the bone could lose all of
        them. cleanup() is wrong here precisely because it restores.

        Nothing is lost by dropping: the Host re-sends the pose within one
        heartbeat, so the overlay is rebuilt from live data in a fraction of a
        second.

        The overlays written into other Actions are kept. Their keyframes are
        still there, and only the overlay knows how to remove them.
        """
        # D-60: temporary Actions are dropped without restoring the previous
        # Action/slot: the durable apply has already replaced the animation,
        # so restoring stale values over it would undo the Host's keyframe.
        for record in list(self._temp_actions.values()):
            self._discard_temp_record(record, restore=False)
        self._temp_actions.clear()

        dropped = [key for key, edit in self._edits.items()
                   if actions is None or self._written_in(edit, actions)]
        if not dropped:
            return
        logging.info(
            f"Live Sync: dropping {len(dropped)} overlay(s) without "
            f"restoring them: {reason}")
        for key in dropped:
            del self._edits[key]
        self._owners.clear()
        if not self._edits:
            self._ended.clear()
            self.state = IDLE

    @staticmethod
    def _written_in(edit, actions) -> bool:
        if edit.in_temp:
            return True
        if edit.target is None:
            return False
        try:
            return edit.target[0].uuid in actions
        except ReferenceError:
            return True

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

    redraw = staticmethod(redraw_keyframes)
