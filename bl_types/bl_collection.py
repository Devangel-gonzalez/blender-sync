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


import bpy
from deepdiff import DeepDiff, Delta
from replication.protocol import ReplicatedDatablock

from .. import utils
from .bl_datablock import resolve_datablock_from_uuid
from .dump_anything import Dumper, Loader


def dump_collection_children(collection):
    collection_children = []
    for child in collection.children:
        if child not in collection_children:
            collection_children.append(child.uuid)
    return collection_children


def dump_collection_objects(collection):
    collection_objects = []
    for object in collection.objects:
        if object not in collection_objects:
            collection_objects.append(object.uuid)

    return collection_objects


# DEF-08/AC-F4-11 (P4-05c): el unlink y el re-link ocurren en oleadas de apply
# DISTINTAS (wave 1 deslinka por uuid ausente, wave 2 re-linka tras adopción).
# Un guard que captura y restaura dentro de la misma llamada no ve nada que
# restaurar en la wave 2 (el objeto aún no está linkado al capturar). El estado
# local capturado se guarda aquí hasta que el datablock vuelva a linkarse.
_pending_view_state = {}


def _capture_local_view_state(collection):
    """Registra el estado LOCAL por vista (ojo del outliner y exclude/hide de
    LayerCollection) de lo que está linkado AHORA. Lo que ya está deslinkado
    conserva su entrada pendiente de oleadas anteriores. Si el usuario cambió
    el estado local entre oleadas (p.ej. desocultó), la entrada se descarta."""
    try:
        scenes = list(bpy.data.scenes)
    except Exception:
        return
    for scene in scenes:
        for vl in scene.view_layers:
            for ob in collection.objects:
                key = (scene.name, vl.name, "obj", ob.name)
                try:
                    if ob.hide_get(view_layer=vl):
                        _pending_view_state[key] = True
                    else:
                        _pending_view_state.pop(key, None)
                except Exception:
                    pass
            # A scene that has just been created has none until Blender uses it.
            root = vl.layer_collection
            lc = root.children.get(collection.name) if root else None
            if lc is None:
                continue
            for child in collection.children:
                clc = lc.children.get(child.name)
                key = (scene.name, vl.name, "lc", collection.name, child.name)
                if clc is not None:
                    _pending_view_state[key] = (clc.exclude, clc.hide_viewport)
                else:
                    _pending_view_state.pop(key, None)


def _restore_local_view_state(collection):
    """Aplica lo pendiente a lo que acabe de (re-)linkarse en esta colección."""
    for key, val in list(_pending_view_state.items()):
        try:
            scene = bpy.data.scenes.get(key[0])
            vl = scene.view_layers.get(key[1]) if scene else None
            if vl is None:
                _pending_view_state.pop(key, None)
                continue
            if key[2] == "obj":
                ob = bpy.data.objects.get(key[3])
                if ob is None:
                    _pending_view_state.pop(key, None)
                    continue
                if ob.name in collection.objects.keys():
                    ob.hide_set(True, view_layer=vl)
                    _pending_view_state.pop(key, None)
            else:
                parent = bpy.data.collections.get(key[3])
                child = bpy.data.collections.get(key[4])
                if parent is None or child is None:
                    _pending_view_state.pop(key, None)
                    continue
                if child.name in parent.children.keys():
                    lc = vl.layer_collection.children.get(parent.name)
                    clc = lc.children.get(child.name) if lc else None
                    if clc is not None:
                        clc.exclude, clc.hide_viewport = val
                        _pending_view_state.pop(key, None)
        except Exception:
            pass


def load_collection_objects(dumped_objects, collection):
    _capture_local_view_state(collection)
    for object in dumped_objects:
        object_ref = utils.find_from_attr('uuid', object, bpy.data.objects)

        if object_ref is None:
            continue
        elif object_ref.name not in collection.objects.keys():
            collection.objects.link(object_ref)

    for object in list(collection.objects):
        if object.uuid not in dumped_objects:
            collection.objects.unlink(object)
    _restore_local_view_state(collection)


def load_collection_childrens(dumped_childrens, collection):
    _capture_local_view_state(collection)
    for child_collection in dumped_childrens:
        collection_ref = utils.find_from_attr(
            'uuid',
            child_collection,
            bpy.data.collections)

        if collection_ref is None:
            continue
        if collection_ref.name not in collection.children.keys():
            collection.children.link(collection_ref)

    for child_collection in list(collection.children):
        if child_collection.uuid not in dumped_childrens:
            collection.children.unlink(child_collection)
    _restore_local_view_state(collection)


def resolve_collection_dependencies(collection):
    deps = []

    for child in collection.children:
        deps.append(child)
    for object in collection.objects:
        deps.append(object)

    return deps


class BlCollection(ReplicatedDatablock):
    bl_id = "collections"
    bl_icon = 'FILE_FOLDER'
    bl_class = bpy.types.Collection
    bl_reload_parent = False

    use_delta = True

    @staticmethod
    def construct(data: dict) -> object:
        instance = bpy.data.collections.new(data["name"])
        return instance

    @staticmethod
    def load(data: dict, datablock: object):
        loader = Loader()
        loader.load(datablock, data)

        # Objects
        load_collection_objects(data['objects'], datablock)

        # Link childrens
        load_collection_childrens(data['children'], datablock)

        # FIXME: Find a better way after the replication big refacotoring
        # Keep other user from deleting collection object by flushing their history
        utils.flush_history()

    @staticmethod
    def dump(datablock: object) -> dict:
        dumper = Dumper()
        dumper.depth = 1
        dumper.include_filter = [
            "name",
            "instance_offset",
            # D-39c: preservar los flags de colección en la adopción/actualización
            "hide_viewport",
            "hide_render",
            "hide_select",
            "color_tag",
        ]
        data = dumper.dump(datablock)

        # dump objects
        data['objects'] = dump_collection_objects(datablock)

        # dump children collections
        data['children'] = dump_collection_children(datablock)

        return data

    @staticmethod
    def resolve(data: dict) -> object:
        uuid = data.get('uuid')
        return resolve_datablock_from_uuid(uuid, bpy.data.collections)

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        return resolve_collection_dependencies(datablock)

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


_type = bpy.types.Collection
_class = BlCollection
