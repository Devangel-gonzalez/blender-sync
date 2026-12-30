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
from .bl_file import cached_name, get_filepath, is_file, source_file
from .dump_anything import Loader
from .bl_datablock import resolve_datablock_from_uuid
from .sequencer import load_strips


class BlSound(ReplicatedDatablock):
    bl_id = "sounds"
    bl_class = bpy.types.Sound
    bl_icon = 'SOUND'
    bl_reload_parent = False

    @staticmethod
    def construct(data: dict) -> object:
        filename = data.get('filename')

        return bpy.data.sounds.load(get_filepath(filename))

    @staticmethod
    def load(data: dict, datablock: object):
        loader = Loader()
        loader.load(datablock, data)
        # Blender reads the file again even if the path is the same.
        datablock.filepath = get_filepath(data['filename'])
        if session.repository is None:
            return
        # The strips made while the file was missing are as short as they can be.
        for user in session.repository.graph.get_parents(data['uuid']):
            if isinstance(user.instance, bpy.types.Scene):
                load_strips(user.data.get('sequences'), user.instance)

    @staticmethod
    def dump(datablock: object) -> dict:
        return {
            'filename': cached_name(source_file(datablock)),
            'name': datablock.name
        }

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        path = source_file(datablock)
        return [Path(bpy.path.abspath(path))] if is_file(path) else []

    @staticmethod
    def resolve(data: dict) -> object:
        uuid = data.get('uuid')
        return resolve_datablock_from_uuid(uuid, bpy.data.sounds)

    @staticmethod
    def needs_update(datablock: object, data: dict) -> bool:
        return cached_name(source_file(datablock)) != data['filename']


_type = bpy.types.Sound
_class = BlSound
