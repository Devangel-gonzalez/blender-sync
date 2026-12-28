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


import math

import bpy
from deepdiff import Delta


from .dump_anything import Loader, Dumper
from .. import utils
from replication.protocol import ReplicatedDatablock
from .bl_datablock import resolve_datablock_from_uuid
from .unchanged import TOLERANCE, changes, same
from .bl_action import (
    dump_animation_data,
    load_animation_data,
    resolve_animation_dependencies,
)

from . import get_data_translation_protocol

def get_roll(bone: bpy.types.Bone) -> float:
    """ Compute the actuall roll of a pose bone

        :arg pose_bone: target pose bone
        :type pose_bone: bpy.types.PoseBone
        :return: float
    """
    return bone.AxisRollFromMatrix(bone.matrix_local.to_3x3())[1]


def get_datablock_users(datablock):
    users = []
    supported_types = get_data_translation_protocol().implementations.values()#utils.get_preferences().supported_datablocks
    if hasattr(datablock, 'users_collection') and datablock.users_collection:
        users.extend(list(datablock.users_collection))
    if hasattr(datablock, 'users_scene') and datablock.users_scene:
        users.extend(list(datablock.users_scene))
    if hasattr(datablock, 'users_group') and datablock.users_scene:
        users.extend(list(datablock.users_scene))
    for datatype in supported_types:
        if datatype.bl_id != 'users' and hasattr(bpy.data, datatype.bl_id):
            root = getattr(bpy.data, datatype.bl_id)
            for item in root:
                if (
                    hasattr(item, "data")
                    and datablock == item.data
                    or datatype.bl_id != "collections"
                    and hasattr(item, "children")
                    and datablock in item.children
                ):
                    users.append(item)
    return users


REST = [
    'tail_local',
    'head_local',
    'tail_radius',
    'head_radius',
    'use_connect',
    'name',
    'layers',
    # DD-48 (PRE-02) grupo A: deformacion y herencia (reposo)
    'use_deform',
    'inherit_scale',
    'use_inherit_rotation',
    'use_local_location',
    'use_relative_parent',
    'use_envelope_multiply',
    'envelope_distance',
    'envelope_weight',
    # DD-48 enmienda B (PRE-02) grupo B-min: bendy bones (reposo)
    'bbone_segments',
    'bbone_x',
    'bbone_z',
    'bbone_easein',
    'bbone_easeout',
]


def dump_rest_bone(bone: bpy.types.Bone) -> dict:
    dumper = Dumper()
    dumper.include_filter = REST
    data = dumper.dump(bone)
    if bone.parent:
        data['parent'] = bone.parent.name
    data['roll'] = get_roll(bone)
    return data


def dump_rest(armature: bpy.types.Armature) -> dict:
    """Dump the armature's own properties and the rest state of its bones."""
    dumper = Dumper()
    dumper.include_filter = REST
    data = dumper.dump(armature)
    data['bones'] = {bone.name: dump_rest_bone(bone) for bone in armature.bones}
    return data


def rest_holds(data: dict, armature: bpy.types.Armature) -> bool:
    """Whether the armature already has all these bones, as they come."""
    if armature.is_editmode:
        return False
    current = dump_rest(armature)['bones']
    for name, incoming in data['bones'].items():
        bone = current.get(name)
        ignore = ['roll']
        if incoming['use_connect']:
            # Edit mode keeps it equal to the radius of the parent's tail.
            ignore.append('head_radius')
        if bone is None or not same(bone, incoming, ignore):
            return False
        # A roll of pi and one of -pi are the same.
        turn = math.remainder(bone['roll'] - incoming['roll'], math.tau)
        if abs(turn) > TOLERANCE:
            return False
    return True


def load_rest(data: dict, armature: bpy.types.Armature,
              parent_object: bpy.types.Object):
    current_mode = bpy.context.mode
    current_active_object = bpy.context.view_layer.objects.active

    # LOAD ARMATURE BONES
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    bpy.context.view_layer.objects.active = parent_object

    bpy.ops.object.mode_set(mode='EDIT')

    for bone in data['bones']:
        if bone not in armature.edit_bones:
            new_bone = armature.edit_bones.new(bone)
        else:
            new_bone = armature.edit_bones[bone]

        bone_data = data['bones'].get(bone)

        new_bone.tail = bone_data['tail_local']
        new_bone.head = bone_data['head_local']
        new_bone.tail_radius = bone_data['tail_radius']
        new_bone.head_radius = bone_data['head_radius']
        new_bone.roll = bone_data['roll']

        if 'parent' in bone_data:
            new_bone.parent = armature.edit_bones[data["bones"][bone]["parent"]]
            new_bone.use_connect = bone_data['use_connect']

        loader = Loader()
        loader.load(new_bone, bone_data)

    # Writing the head of a connected bone also changes its parent's tail.
    for name, bone_data in data['bones'].items():
        armature.edit_bones[name].tail_radius = bone_data['tail_radius']

    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    bpy.context.view_layer.objects.active = current_active_object

    # TODO: clean way to restore previous context
    if 'EDIT' in current_mode:
        bpy.ops.object.mode_set(mode='EDIT')


class BlArmature(ReplicatedDatablock):
    use_delta = True

    bl_id = "armatures"
    bl_class = bpy.types.Armature
    bl_icon = 'ARMATURE_DATA'
    bl_reload_parent = False

    @staticmethod
    def construct(data: dict) -> object:
        return bpy.data.armatures.new(data["name"])

    @staticmethod
    def load(data: dict, datablock: object):
        # Load parent object
        parent_object = utils.find_from_attr(
            'uuid',
            data['user'],
            bpy.data.objects
        )

        if parent_object is None:
            parent_object = bpy.data.objects.new(
                data['user_name'], datablock)
            parent_object.uuid = data['user']

        is_object_in_master = data['user_collection'][0] == "Master Collection"
        # TODO: recursive parent collection loading
        # Link parent object to the collection
        if is_object_in_master:
            parent_collection = bpy.data.scenes[data['user_scene']
                                                [0]].collection
        elif data['user_collection'][0] not in bpy.data.collections.keys():
            parent_collection = bpy.data.collections.new(
                data['user_collection'][0]
            )
        else:
            parent_collection = bpy.data.collections[
                data['user_collection'][0]
            ]

        if parent_object.name not in parent_collection.objects:
            parent_collection.objects.link(parent_object)

        # Link parent collection to the scene master collection
        master_collection = bpy.data.scenes[data['user_scene'][0]].collection
        if (
            not is_object_in_master
            and parent_collection.name not in master_collection.children
        ):
            master_collection.children.link(parent_collection)

        if not rest_holds(data, datablock):
            load_rest(data, datablock, parent_object)

        load_animation_data(data.get('animation_data'), datablock)

    @staticmethod
    def dump(datablock: object) -> dict:
        data = dump_rest(datablock)

        # get the parent Object
        # TODO: Use id_data instead
        object_users = get_datablock_users(datablock)[0]
        data['user'] = object_users.uuid
        data['user_name'] = object_users.name

        # get parent collection
        container_users = get_datablock_users(object_users)
        data['user_collection'] = [item.name for item in container_users if isinstance(item, bpy.types.Collection)]
        data['user_scene'] = [item.name for item in container_users if isinstance(item, bpy.types.Scene)]

        data['animation_data'] = dump_animation_data(datablock)
        return data

    @staticmethod
    def resolve(data: dict) -> object:
        # D-39: UUID-only. Name pairing happens once in the adoption pass with a
        # structural guard (bone-name set), never as an ad-hoc fallback here.
        uuid = data.get('uuid')
        return resolve_datablock_from_uuid(uuid, bpy.data.armatures)

    @staticmethod
    def compute_delta(last_data: dict, current_data: dict) -> Delta:
        return changes(last_data, current_data)

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        return resolve_animation_dependencies(datablock)


_type = bpy.types.Armature
_class = BlArmature
