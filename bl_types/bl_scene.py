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

from deepdiff import DeepDiff, Delta
from replication.protocol import ReplicatedDatablock

from .. import follow
from .bl_action import (
    dump_animation_data,
    load_animation_data,
    resolve_animation_dependencies,
)
from .bl_collection import (
    dump_collection_children,
    dump_collection_objects,
    load_collection_childrens,
    load_collection_objects,
    resolve_collection_dependencies,
)
from .bl_datablock import resolve_datablock_from_uuid
from .bl_file import is_file
from .dump_anything import Dumper, Loader
from .sequencer import dump_strips, load_strips, strip_files


class BlScene(ReplicatedDatablock):
    is_root = True
    use_delta = True

    bl_id = "scenes"
    bl_class = bpy.types.Scene
    bl_icon = 'SCENE_DATA'
    bl_reload_parent = False

    @staticmethod
    def construct(data: dict) -> object:
        return bpy.data.scenes.new(data["name"])

    @staticmethod
    def load(data: dict, datablock: object):
        # Load other meshes metadata
        loader = Loader()
        # 'collection' (the scene's master collection) is loaded manually
        # below via load_collection_objects()/load_collection_childrens();
        # letting the generic loader touch it too makes it try to resolve
        # the master Collection pointer using the whole {children, objects}
        # dict as a lookup name.
        # What each Client may decide for itself is loaded in follow.load().
        loader.exclude_filter = ["collection", "camera", "frame_start",
                                 "frame_end", "frame_step"]
        loader.load(datablock, data)

        # Load master collection
        load_collection_objects(
            data['collection']['objects'], datablock.collection)
        load_collection_childrens(
            data['collection']['children'], datablock.collection)

        if 'world' in data.keys():
            datablock.world = bpy.data.worlds[data['world']]

        # Timeline markers
        datablock.timeline_markers.clear()
        for name, frame, camera in data['timeline_markers']:
            marker = datablock.timeline_markers.new(name, frame=frame)
            if camera:
                marker.camera = resolve_datablock_from_uuid(camera, bpy.data.objects)
            marker.select = False

        # Before the strips: the length of a sound depends on the frame rate
        loaded = follow.load(data, datablock)

        load_strips(data.get('sequences'), datablock)
        # After the strips: Blender does not keep a driver for one that is not
        # there.
        load_animation_data(data.get('animation_data'), datablock)

        follow.remember(datablock, loaded)

    @staticmethod
    def dump(datablock: object) -> dict:
        data = {}
        data['animation_data'] = dump_animation_data(datablock)

        # Metadata
        scene_dumper = Dumper()
        scene_dumper.depth = 1
        scene_dumper.include_filter = [
            'name',
            'world',
            'id',
            'frame_start',
            'frame_end',
            'frame_step',
        ]
        data.update(scene_dumper.dump(datablock))
        if not follow.bound_markers(datablock):
            # With them, each computer shows that of its own frame
            data['camera'] = getattr(datablock.camera, 'uuid', None)

        # Master collection
        data['collection'] = {}
        data['collection']['children'] = dump_collection_children(
            datablock.collection)
        data['collection']['objects'] = dump_collection_objects(
            datablock.collection)

        # Always everything: each Client decides what to follow
        data['settings'] = follow.dump_settings(datablock)

        strips = dump_strips(datablock)
        if strips:
            data['sequences'] = strips

        # Timeline markers
        data['timeline_markers'] = [
            (m.name, m.frame, getattr(m.camera, 'uuid', None))
            for m in datablock.timeline_markers]

        return data

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        deps = []

        # Master Collection
        deps.extend(resolve_collection_dependencies(datablock.collection))

        # world
        if datablock.world:
            deps.append(datablock.world)

        # TODO: support annotations (Scene.annotation)

        deps.extend(resolve_animation_dependencies(datablock))

        editor = datablock.sequence_editor
        for strip in editor.strips_all if editor else ():
            deps.extend(Path(bpy.path.abspath(path))
                        for path in strip_files(strip) if is_file(path))
            for name in ('sound', 'font'):
                if getattr(strip, name, None):
                    deps.append(getattr(strip, name))

        return deps

    @staticmethod
    def resolve(data: dict) -> object:
        uuid = data.get('uuid')
        name = data.get('name')
        datablock = resolve_datablock_from_uuid(uuid, bpy.data.scenes)
        if datablock is None:
            datablock = bpy.data.scenes.get(name)

        return datablock

    @staticmethod
    def compute_delta(last_data: dict, current_data: dict) -> Delta:
        diff_params = {
            'ignore_order': True,
            'report_repetition': True
        }
        delta_params = {
            # 'mutate': True
        }

        return Delta(
            DeepDiff(last_data,
                     current_data,
                     cache_size=5000,
                     **diff_params),
            **delta_params)


_type = bpy.types.Scene
_class = BlScene
