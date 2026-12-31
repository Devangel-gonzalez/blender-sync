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
    """Sends the bones selected in the active armature."""

    @staticmethod
    def _active_armature():
        obj = bpy.context.active_object
        if obj is None or obj.type != "ARMATURE" or obj.mode != "POSE":
            return None
        if not getattr(obj, "uuid", ""):
            # Not tracked by the replication graph: nothing to sync against.
            return None
        return obj

    def _selected(self):
        armature = self._active_armature()
        if armature is None:
            return {}
        # Not the active one if it is not selected: Blender keeps it active when
        # everything is deselected.
        bones = bpy.context.selected_pose_bones or ()
        return {(armature.uuid, bone.name): (armature.name, bone)
                for bone in bones}

    def _find(self, key, name):
        armature = bpy.data.objects.get(name)
        if armature is None or armature.pose is None:
            return None
        return armature.pose.bones.get(key[1])

    def _evaluated(self, depsgraph):
        armature = self._active_armature()
        if armature is None:
            return {}
        bones = armature.evaluated_get(depsgraph).pose.bones
        found = {key: bones.get(key[1]) for key in self._items}
        return {key: bone for key, bone in found.items() if bone}

    def _message(self, action, key, **data):
        return {"channel": CHANNEL, "action": action,
                "armature_uuid": key[0], "bone_name": key[1], **data}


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
