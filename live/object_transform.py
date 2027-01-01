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

"""Live type ``object_transform`` (D-57): the objects selected in Object Mode.

Location, rotation and scale. Delta transforms, constraints and drivers are out
of scope (R2+, HI-07).
"""

import bpy

from . import overlay
from .adapter import CHANNEL
from .transform import SelectionStreamer


class HostObjectStreamer(SelectionStreamer):
    """Sends each selected object on its own (VP-20)."""

    @staticmethod
    def _active_objects():
        """Tracked objects selected while the active object is in Object Mode."""
        obj = bpy.context.active_object
        if obj is None or obj.mode != "OBJECT":
            return []
        return [o for o in bpy.context.selected_objects if getattr(o, "uuid", "")]

    def _selected(self):
        return {(obj.uuid,): (obj.name, obj) for obj in self._active_objects()}

    def _find(self, key, name):
        return bpy.data.objects.get(name)

    def _evaluated(self, depsgraph):
        found = {key: self._find(key, record["name"])
                 for key, record in self._items.items()}
        return {key: obj.evaluated_get(depsgraph)
                for key, obj in found.items() if obj}

    def _message(self, action, key, **data):
        return {"channel": CHANNEL, "kind": "object_transform",
                "action": action, "object_uuid": key[0], **data}

    def _updates(self, items):
        if items:
            yield ({"channel": CHANNEL, "kind": "object_transform",
                    "action": "update"}, "objects",
                   [{"object_uuid": uuid, **channels}
                    for (uuid,), channels in items])

    def is_live(self, datablock):
        return (getattr(datablock, "uuid", None),) in self._items


class ClientObjectApplier(overlay.OverlayApplier):
    """Shows them as temporary keyframes of the object."""

    kind = "object_transform"
    TEMP_PREFIX = "TL_obj_overlay_"

    @staticmethod
    def _is_owner(datablock):
        return isinstance(datablock, bpy.types.Object)

    @staticmethod
    def _item(owner, key):
        return owner

    @staticmethod
    def _path(key, channel):
        return channel
