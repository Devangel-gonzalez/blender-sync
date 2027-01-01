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

"""Live type ``pose``: the bones selected in Pose Mode."""

import bpy
from bpy.utils import escape_identifier

from . import overlay
from .adapter import CHANNEL
from .transform import SelectionStreamer


class HostPoseStreamer(SelectionStreamer):
    """Sends the bones selected, in one or in several armatures at once."""

    def __init__(self):
        super().__init__()
        # In the last call to released: what was selected, and the active bone
        # (None out of Pose Mode, () if there is none)
        self._known = set()
        self._active = None

    @staticmethod
    def _active_armature():
        obj = bpy.context.active_object
        if obj is None or obj.type != "ARMATURE" or obj.mode != "POSE":
            return None
        return obj

    def _selected(self):
        if self._active_armature() is None:
            return {}
        # Not the active one if it is not selected: Blender keeps it active when
        # everything is deselected.
        owners, selected = {}, {}
        for bone in bpy.context.selected_pose_bones or ():
            armature = bone.id_data
            if armature not in owners:
                owners[armature] = armature.uuid, armature.name
            uuid, name = owners[armature]
            # Without a uuid it is not tracked: nothing to sync against
            if uuid:
                selected[uuid, bone.name] = name, bone
        return selected

    def released(self):
        # While it is sent, that is what is selected
        now = set(self._items or self._selected())
        gone, self._known = self._known - now, now

        armature, active = self._active_armature(), None
        if armature is not None:
            bone = armature.data.bones.active
            active = (armature.uuid, bone.name) if bone else ()
        before, self._active = self._active, active
        if active and active[0] and before not in (None, active):
            # It may have been selected and deselected again between two calls,
            # which are far apart when Blender is busy. It stays the active one.
            gone |= {active} - now

        bones = {}
        for uuid, name in gone:
            bones.setdefault(uuid, set()).add(name)
        return bones

    def _find(self, key, name):
        armature = bpy.data.objects.get(name)
        if armature is None or armature.pose is None:
            return None
        return armature.pose.bones.get(key[1])

    def _evaluated(self, depsgraph):
        owners, found = {}, {}
        for key, record in self._items.items():
            name = record["name"]
            if name not in owners:
                armature = bpy.data.objects.get(name)
                pose = armature and armature.evaluated_get(depsgraph).pose
                owners[name] = pose.bones if pose else {}
            bone = owners[name].get(key[1])
            if bone:
                found[key] = bone
        return found

    def _message(self, action, key, **data):
        return {"channel": CHANNEL, "action": action,
                "armature_uuid": key[0], "bone_name": key[1], **data}

    def _updates(self, items):
        armatures = {}
        for (uuid, bone_name), channels in items:
            armatures.setdefault(uuid, []).append(
                {"bone_name": bone_name, **channels})
        for uuid, bones in armatures.items():
            yield ({"channel": CHANNEL, "action": "update",
                    "armature_uuid": uuid}, "bones", bones)


class ClientPoseApplier(overlay.OverlayApplier):
    """Shows them as temporary keyframes of the armature."""

    kind = "pose"
    TEMP_PREFIX = overlay.TEMP_ACTION_PREFIX

    @staticmethod
    def _is_owner(datablock):
        return getattr(datablock, "type", None) == "ARMATURE"

    @staticmethod
    def _item(owner, key):
        return owner.pose.bones.get(key[1])

    @staticmethod
    def _path(key, channel):
        return f'pose.bones["{escape_identifier(key[1])}"].{channel}'
