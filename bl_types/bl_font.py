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

from pathlib import Path

import bpy
from replication.interface import session
from replication.protocol import ReplicatedDatablock

from .bl_datablock import resolve_datablock_from_uuid
from .bl_file import cached_name, get_filepath, is_file, source_file

BUILTIN = '<builtin>'


def _shared_name(font: bpy.types.VectorFont) -> str:
    return (BUILTIN if font.filepath == BUILTIN
            else cached_name(source_file(font)))


def _local_path(data: dict) -> str:
    name = data['filename']
    return BUILTIN if name == BUILTIN else get_filepath(name)


class BlFont(ReplicatedDatablock):
    bl_id = "fonts"
    bl_class = bpy.types.VectorFont
    bl_icon = 'FILE_FONT'
    bl_reload_parent = False

    @staticmethod
    def construct(data: dict) -> object:
        path = _local_path(data)
        # Blender does not load a font whose file is missing.
        return bpy.data.fonts.load(path if is_file(path) else BUILTIN)

    @staticmethod
    def load(data: dict, datablock: object):
        path = _local_path(data)
        if datablock.filepath != path and (path == BUILTIN or is_file(path)):
            # The path of a font cannot be changed.
            uuid, old = datablock.uuid, datablock
            datablock = bpy.data.fonts.load(path)
            datablock.uuid = uuid
            old.user_remap(datablock)
            bpy.data.fonts.remove(old)
            node = (session.repository.graph.get(uuid)
                    if session.repository else None)
            if node is not None:
                node.instance = datablock

    @staticmethod
    def dump(datablock: object) -> dict:
        return {
            'filename': _shared_name(datablock),
            'name': datablock.name
        }

    @staticmethod
    def resolve(data: dict) -> object:
        uuid = data.get('uuid')
        return resolve_datablock_from_uuid(uuid, bpy.data.fonts)

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        path = source_file(datablock)
        return [Path(bpy.path.abspath(path))] if is_file(path) else []

    @staticmethod
    def needs_update(datablock: object, data: dict) -> bool:
        return _shared_name(datablock) != data['filename']


_type = bpy.types.VectorFont
_class = BlFont
