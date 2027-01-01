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

import logging
from contextlib import contextmanager

import bpy
import mathutils
from bpy.utils import escape_identifier
from deepdiff import Delta
from replication.exception import ContextError
from replication.protocol import ReplicatedDatablock

from ..utils import get_preferences
from .bl_action import (
    dump_animation_data,
    iter_action_fcurves,
    load_animation_data,
    resolve_animation_dependencies,
)
from .bl_datablock import (get_datablock_from_uuid, load_first,
                           resolve_datablock_from_uuid)
from .bl_material import IGNORED_SOCKETS, USED_TYPES
from .dump_anything import (Dumper, Loader, np_dump_collection,
                            np_load_collection)
from .unchanged import changes, holds, same, stack_holds

SKIN_DATA = ["radius", "use_loose", "use_root"]

SHAPEKEY_BLOCK_ATTR = [
    "mute",
    "value",
    "slider_min",
    "slider_max",
]

# What the live channel carries.
CHANNELS = frozenset((
    "location", "scale", "rotation_quaternion", "rotation_axis_angle",
    "rotation_euler"))
PARENTING = ("parent_uid", "parent_type", "parent_bone", "parent_vertices")

# uuids of the objects whose pose is not to be committed -> what keeping_pose
# was told.
_held = {}


def moves(animated) -> bool:
    """Whether some of these animated paths is of the transform of an object."""
    return not CHANNELS.isdisjoint(animated)


def moved_by_hand(current, last, animated) -> bool:
    """Whether what nothing animates in the transform of an object is not as in
    its last commit. That stays where the user leaves it: it is final."""
    if "matrix_basis" not in last:
        return False
    parts = zip(("location", "rotation", "scale"), *(
        mathutils.Matrix(data["matrix_basis"]).decompose()
        for data in (current, last)))
    for name, now, before in parts:
        if any(path.startswith(name) for path in animated):
            continue
        if name == "rotation":
            # Both signs are the same rotation
            now = now if now.dot(before) >= 0 else -now
            # And a whole turn is not seen in a matrix
            now = [*now, *current.get("rotation", ())]
            before = [*before, *last.get("rotation", ())]
            if len(now) != len(before):
                return True
        if any(abs(a - b) > 1e-5 for a, b in zip(now, before)):
            return True
    return False


def node_sockets(modifier):
    """The sockets that a Geometry Nodes modifier shows, each with what holds
    its value or the name of its attribute."""
    if not modifier.node_group:
        return
    for item in modifier.node_group.interface.items_tree:
        if item.item_type != 'SOCKET' or item.socket_type in IGNORED_SOCKETS:
            continue
        side = (modifier.properties.inputs if item.in_out == 'INPUT'
                else modifier.properties.outputs)
        socket = getattr(side, item.identifier, None)
        if socket is not None:
            yield item, socket


def dump_physics(target: bpy.types.Object) -> dict:
    """
    Dump all physics settings from a given object excluding modifier
    related physics settings (such as softbody, cloth, dynapaint and fluid)
    """
    dumper = Dumper()
    dumper.depth = 1
    physics_data = {}

    # Collisions (collision)
    if target.collision and target.collision.use:
        physics_data["collision"] = dumper.dump(target.collision)

    # Field (field)
    if target.field and target.field.type != "NONE":
        physics_data["field"] = dumper.dump(target.field)

    # Rigid Body (rigid_body)
    if target.rigid_body:
        physics_data["rigid_body"] = dumper.dump(target.rigid_body)

    # Rigid Body constraint (rigid_body_constraint)
    if target.rigid_body_constraint:
        physics_data["rigid_body_constraint"] = dumper.dump(
            target.rigid_body_constraint
        )

    return physics_data


def load_physics(dumped_settings: dict, target: bpy.types.Object):
    """Load all physics settings from a given object excluding modifier
    related physics settings (such as softbody, cloth, dynapaint and fluid)
    """
    loader = Loader()

    if "collision" in dumped_settings:
        loader.load(target.collision, dumped_settings["collision"])

    if "field" in dumped_settings:
        loader.load(target.field, dumped_settings["field"])

    if "rigid_body" in dumped_settings:
        if not target.rigid_body:
            with bpy.context.temp_override(object=target):
                bpy.ops.rigidbody.object_add()
        loader.load(target.rigid_body, dumped_settings["rigid_body"])
    elif target.rigid_body:
        with bpy.context.temp_override(object=target):
            bpy.ops.rigidbody.object_remove()

    if "rigid_body_constraint" in dumped_settings:
        if not target.rigid_body_constraint:
            with bpy.context.temp_override(object=target):
                bpy.ops.rigidbody.constraint_add()
        loader.load(
            target.rigid_body_constraint, dumped_settings["rigid_body_constraint"]
        )
    elif target.rigid_body_constraint:
        with bpy.context.temp_override(object=target):
            bpy.ops.rigidbody.constraint_remove()


def dump_modifier_geometry_node_props(modifier: bpy.types.Modifier) -> list:
    """Dump the inputs of a Geometry Nodes modifier, and the attributes that its
    outputs are stored in

    :arg modifier: geometry node modifier to dump
    :type modifier: bpy.type.Modifier
    """
    dumped = []
    for item, socket in node_sockets(modifier):
        data = {'id': item.identifier}
        for name in ('type', 'attribute_name'):
            if hasattr(socket, name):
                data[name] = getattr(socket, name)
        if hasattr(socket, 'value'):
            value = socket.value
            if isinstance(value, bpy.types.ID):
                data['uuid'] = value.uuid
            elif value is None or isinstance(value, (bool, int, float, str)):
                data['value'] = value
            else:
                data['value'] = list(value)
        dumped.append(data)
    return dumped


def load_modifier_geometry_node_props(
    dumped_modifier: dict, target_modifier: bpy.types.Modifier
):
    """Load geometry node modifier inputs

    :arg dumped_modifier: source dumped modifier to load
    :type dumped_modifier: dict
    :arg target_modifier: target geometry node modifier
    :type target_modifier: bpy.type.Modifier
    """
    sockets = {item.identifier: socket
               for item, socket in node_sockets(target_modifier)}
    for data in dumped_modifier["props"]:
        socket = sockets.get(data['id'])
        if socket is None:
            # The group with this input is yet to come, and then loads it.
            continue
        try:
            for name in ('type', 'attribute_name'):
                if name in data and getattr(socket, name) != data[name]:
                    setattr(socket, name, data[name])
            if 'uuid' in data:
                socket.value = get_datablock_from_uuid(data['uuid'], None)
            elif 'value' in data:
                socket.value = data['value']
        except (AttributeError, TypeError, ValueError) as e:
            logging.warning(
                f"Modifier '{target_modifier.name}', input {data['id']}: {e}")


def load_geometry_nodes_inputs(data: dict, target: bpy.types.Object):
    """Load only the inputs, after their node groups changed."""
    for dumped_modifier in data.get("modifiers", []):
        modifier = target.modifiers.get(dumped_modifier["name"])
        if modifier and modifier.type == "NODES" and "props" in dumped_modifier:
            load_modifier_geometry_node_props(dumped_modifier, modifier)


def dump_custom_properties(owner) -> dict:
    """Dump the plain custom properties (numbers, strings, arrays) of a bone.

    Groups and datablock pointers are left out: they are other add-ons'
    storage, and a pointer means nothing on another peer.
    """
    dumped = {}
    for key in owner.keys():
        value = owner[key]
        if hasattr(value, "to_list"):
            value = value.to_list()
        elif not isinstance(value, (bool, int, float, str, bytes)):
            continue
        dumped[key] = value
    return dumped


def load_custom_properties(owner, dumped: dict):
    """Write dumped custom properties, keeping the ones the dump doesn't know."""
    current = dump_custom_properties(owner)
    for key, value in dumped.items():
        if (key in current and type(current[key]) is type(value)
                and current[key] == value):
            continue
        if key in owner.keys():
            # Assigning over an existing property can keep its old type.
            del owner[key]
        owner[key] = value


def load_pose(target_bone, data):
    # Changing the mode converts the rotation, so it goes before reading it.
    if target_bone.rotation_mode != data['rotation_mode']:
        target_bone.rotation_mode = data['rotation_mode']

    dumper = Dumper()
    dumper.include_filter = [
        key for key in data if key not in (
            "constraints", "custom_properties", "custom_shape_transform")]
    current = dumper.dump(target_bone)
    changed = {
        key: data[key] for key in dumper.include_filter
        if key not in current or not same(current[key], data[key])
    }
    if changed:
        Loader().load(target_bone, changed)

    # Absent from the session snapshots (.db) saved before P5-06.
    if 'custom_shape_transform' in data:
        override = target_bone.id_data.pose.bones.get(
            data['custom_shape_transform'])
        if target_bone.custom_shape_transform != override:
            target_bone.custom_shape_transform = override


def find_data_from_name(name=None):
    instance = None
    if not name:
        pass
    elif name in bpy.data.meshes.keys():
        instance = bpy.data.meshes[name]
    elif name in bpy.data.lights.keys():
        instance = bpy.data.lights[name]
    elif name in bpy.data.cameras.keys():
        instance = bpy.data.cameras[name]
    elif name in bpy.data.curves.keys():
        instance = bpy.data.curves[name]
    elif name in bpy.data.metaballs.keys():
        instance = bpy.data.metaballs[name]
    elif name in bpy.data.armatures.keys():
        instance = bpy.data.armatures[name]
    elif name in bpy.data.grease_pencils.keys():
        instance = bpy.data.grease_pencils[name]
    elif name in bpy.data.curves.keys():
        instance = bpy.data.curves[name]
    elif name in bpy.data.lattices.keys():
        instance = bpy.data.lattices[name]
    elif name in bpy.data.speakers.keys():
        instance = bpy.data.speakers[name]
    elif name in bpy.data.lightprobes.keys():
        instance = bpy.data.lightprobes[name]
    elif name in bpy.data.volumes.keys():
        instance = bpy.data.volumes[name]
    return instance


def load_data(object, name):
    logging.info("loading data")
    pass


def _is_editmode(object: bpy.types.Object) -> bool:
    child_data = getattr(object, "data", None)
    return child_data and hasattr(child_data, "is_editmode") and child_data.is_editmode


def find_textures_dependencies(
    modifiers: bpy.types.bpy_prop_collection,
) -> list[bpy.types.Texture]:
    """Find textures lying in a modifier stack

    :arg modifiers: modifiers collection
    :type modifiers: bpy.types.bpy_prop_collection
    :return: list of bpy.types.Texture pointers
    """
    textures = []
    for mod in modifiers:
        modifier_attributes = [
            getattr(mod, attr_name) for attr_name in mod.bl_rna.properties.keys()
        ]
        for attr in modifier_attributes:
            if issubclass(type(attr), bpy.types.Texture) and attr is not None:
                textures.append(attr)

    return textures


def find_geometry_nodes_dependencies(
    modifiers: bpy.types.bpy_prop_collection,
) -> list[bpy.types.NodeTree]:
    """Find geometry nodes dependencies from a modifier stack

    :arg modifiers: modifiers collection
    :type modifiers: bpy.types.bpy_prop_collection
    :return: list of bpy.types.NodeTree pointers
    """
    dependencies = []
    for mod in modifiers:
        if mod.type == "NODES" and mod.node_group:
            dependencies.append(mod.node_group)
            # Avoid to handle 'COLLECTION', 'OBJECT' to avoid circular dependencies
            dependencies.extend(
                socket.value for _, socket in node_sockets(mod)
                if isinstance(getattr(socket, 'value', None), USED_TYPES))

    return dependencies


def dump_vertex_groups(src_object: bpy.types.Object) -> dict:
    """Dump object's vertex groups

    Weights are listed per point, as (group index, weight), because their order
    inside each point is part of the data (DD-28).

    :param target_object: dump vertex groups of this object
    :type  target_object: bpy.types.Object
    """
    if isinstance(src_object.data, bpy.types.GreasePencil):
        logging.warning(
            "Grease pencil vertex groups are not supported yet. More info: https://gitlab.com/slumber/multi-user/-/issues/161"
        )
        return None

    return {
        "names": [vg.name for vg in src_object.vertex_groups],
        "weights": dump_point_weights(weighted_points(src_object)),
    }


def weighted_points(src_object: bpy.types.Object):
    """The points that hold the weights, or None if they are not supported."""
    if isinstance(src_object.data, bpy.types.GreasePencil):
        return None
    if isinstance(src_object.data, bpy.types.Mesh):
        return src_object.data.vertices
    return getattr(src_object.data, "points", None)


def dump_point_weights(points) -> list:
    return [[(vg.group, vg.weight) for vg in point.groups] for point in points]


def vertex_groups_hold(
        dumped_vertex_groups: dict, target_object: bpy.types.Object) -> bool:
    """Whether the object already has these groups and weights."""
    if "names" not in dumped_vertex_groups:
        return False
    current = dump_vertex_groups(target_object)
    weights = dumped_vertex_groups["weights"]
    return (
        current["names"] == dumped_vertex_groups["names"]
        and len(current["weights"]) == len(weights)
        and all(
            # The API trims to 0..1 what a file may hold out of that range.
            point == incoming or same(
                point, [(group, min(max(weight, 0.0), 1.0))
                        for group, weight in incoming])
            for point, incoming in zip(current["weights"], weights)
        )
    )


def load_vertex_groups(dumped_vertex_groups: dict, target_object: bpy.types.Object):
    """Load object vertex groups

    :param dumped_vertex_groups: vertex_groups to load
    :type dumped_vertex_groups: dict
    :param target_object: object to load the vertex groups into
    :type  target_object: bpy.types.Object
    """
    if vertex_groups_hold(dumped_vertex_groups, target_object):
        return

    target_object.vertex_groups.clear()

    if "names" not in dumped_vertex_groups:
        # Session snapshot (.db) saved before DD-28: weights listed per group.
        for vg in dumped_vertex_groups.values():
            vertex_group = target_object.vertex_groups.new(name=vg["name"])
            for index, weight in vg["vertices"]:
                vertex_group.add([index], weight, "REPLACE")
        return

    vertex_groups = [
        target_object.vertex_groups.new(name=name)
        for name in dumped_vertex_groups["names"]
    ]
    # Blender appends each weight to its point, so adding them point by point
    # reproduces the order.
    for index, weights in enumerate(dumped_vertex_groups["weights"]):
        for group, weight in weights:
            vertex_groups[group].add([index], weight, "REPLACE")


def dump_curve_key_points(key: bpy.types.ShapeKey) -> list:
    """Dump what a curve shape key holds per point besides its position.

    Read point by point because Bezier and NURBS points, which one curve can
    mix, do not share the same attributes.
    """
    points = []
    for point in key.data:
        dumped_point = {"radius": point.radius, "tilt": point.tilt}
        if hasattr(point, "handle_left"):
            dumped_point["handle_left"] = tuple(point.handle_left)
            dumped_point["handle_right"] = tuple(point.handle_right)
        points.append(dumped_point)
    return points


def dump_key_block(key: bpy.types.ShapeKey) -> dict:
    dumper = Dumper()
    dumper.include_filter = [
        "name",
        "mute",
        "value",
        "slider_min",
        "slider_max",
    ]
    dumped = dumper.dump(key)
    dumped["data"] = np_dump_collection(key.data, ["co"])
    if isinstance(key.id_data.user, bpy.types.Curve):
        dumped["curve_points"] = dump_curve_key_points(key)
    dumped["relative_key"] = key.relative_key.name
    return dumped


def dump_shape_keys(target_key: bpy.types.Key) -> dict:
    """Dump the target shape_keys datablock to a dict using numpy

    :param dumped_key: target key datablock
    :type dumped_key: bpy.types.Key
    :return: dict
    """

    return {
        "reference_key": target_key.reference_key.name,
        "use_relative": target_key.use_relative,
        "key_blocks": [dump_key_block(key) for key in target_key.key_blocks],
        "animation_data": dump_animation_data(target_key),
    }


def shape_keys_hold(
        dumped_shape_keys: dict, target_object: bpy.types.Object) -> bool:
    """Whether the object already has these shape keys, values aside."""
    target_key = target_object.data.shape_keys
    return target_key is not None and holds(
        lambda: dump_shape_keys(target_key)["key_blocks"],
        dumped_shape_keys["key_blocks"], SHAPEKEY_BLOCK_ATTR)


def load_shape_key_values(dumped_key_blocks: list, target_key: bpy.types.Key):
    for dumped_key_block, key_block in zip(
            dumped_key_blocks, target_key.key_blocks):
        changed = {
            attribute: dumped_key_block[attribute]
            for attribute in SHAPEKEY_BLOCK_ATTR
            if not same(getattr(key_block, attribute),
                        dumped_key_block[attribute])
        }
        if changed:
            Loader().load(key_block, changed)


def _key_readers(key: bpy.types.Key) -> list:
    """What makes the drivers of other datablocks read these shape keys."""
    if key is None:
        return []
    return [target for owner, target in _driver_targets()
            if owner != key and target.id == key]


def load_shape_keys(dumped_shape_keys: dict, target_object: bpy.types.Object):
    """Load the target shape_keys datablock to a dict using numpy

    :param dumped_key: src key data
    :type dumped_key: bpy.types.Key
    :param target_object: object used to load the shapekeys data onto
    :type target_object: bpy.types.Object
    """
    if shape_keys_hold(dumped_shape_keys, target_object):
        target_key = target_object.data.shape_keys
        load_shape_key_values(dumped_shape_keys["key_blocks"], target_key)
        load_animation_data(dumped_shape_keys.get("animation_data"), target_key)
        return

    loader = Loader()
    # Remove existing ones
    readers = _key_readers(target_object.data.shape_keys)
    target_object.shape_key_clear()

    # Create keys and load vertices coords
    dumped_key_blocks = dumped_shape_keys.get("key_blocks")
    for dumped_key_block in dumped_key_blocks:
        key_block = target_object.shape_key_add(name=dumped_key_block["name"])

        loader.load(key_block, dumped_key_block)
        np_load_collection(dumped_key_block["data"], key_block.data, ["co"])
        for point, dumped_point in zip(
                key_block.data, dumped_key_block.get("curve_points", [])):
            for attribute, value in dumped_point.items():
                setattr(point, attribute, value)

    # Load relative key after all
    for dumped_key_block in dumped_key_blocks:
        relative_key_name = dumped_key_block.get("relative_key")
        key_name = dumped_key_block.get("name")

        target_keyblock = target_object.data.shape_keys.key_blocks[key_name]
        relative_key = target_object.data.shape_keys.key_blocks[relative_key_name]

        target_keyblock.relative_key = relative_key

    for target in readers:
        target.id = target_object.data.shape_keys

    # Shape keys animation data
    anim_data = dumped_shape_keys.get("animation_data")

    if anim_data:
        load_animation_data(anim_data, target_object.data.shape_keys)


def dump_modifiers(modifiers: bpy.types.bpy_prop_collection) -> dict:
    """Dump all modifiers of a modifier collection into a dict

    :param modifiers: modifiers
    :type modifiers: bpy.types.bpy_prop_collection
    :return: dict
    """
    dumped_modifiers = []
    dumper = Dumper()
    dumper.depth = 1
    dumper.exclude_filter = ["is_active"]

    for modifier in modifiers:
        dumped_modifier = dumper.dump(modifier)
        # hack to dump geometry nodes inputs
        if modifier.type == "NODES":
            if modifier.node_group:
                dumped_modifier["node_group_uuid"] = modifier.node_group.uuid
            dumped_modifier["props"] = dump_modifier_geometry_node_props(modifier)
        elif modifier.type == "PARTICLE_SYSTEM":
            dumper.exclude_filter = ["is_edited", "is_editable", "is_global_hair"]
            dumped_modifier["particle_system"] = dumper.dump(modifier.particle_system)
            dumped_modifier["particle_system"][
                "settings_uuid"
            ] = modifier.particle_system.settings.uuid

        elif modifier.type in ["SOFT_BODY", "CLOTH"]:
            dumped_modifier["settings"] = dumper.dump(modifier.settings)
        elif modifier.type == "UV_PROJECT":
            dumped_modifier["projectors"] = [
                p.object.name for p in modifier.projectors if p and p.object
            ]

        # Every modifier type can hold an object reference, so this runs
        # unconditionally rather than in the per-type branches below.
        dump_modifier_object_refs(modifier, dumped_modifier)

        dumped_modifiers.append(dumped_modifier)
    return dumped_modifiers


def dump_constraints(constraints: bpy.types.bpy_prop_collection) -> list:
    """Dump all constraints to a list

    :param constraints: constraints
    :type constraints: bpy.types.bpy_prop_collection
    :return: dict
    """
    dumper = Dumper()
    dumper.depth = 2
    dumper.include_filter = None
    dumped_constraints = []
    for constraint in constraints:
        dumped_constraint = dumper.dump(constraint)
        if constraint.type == "ARMATURE":
            dump_armature_targets(constraint, dumped_constraint)
        elif constraint.type == "ACTION":
            dump_constraint_action(constraint, dumped_constraint)
        dumped_constraints.append(dumped_constraint)
    return dumped_constraints


def dump_armature_targets(constraint: bpy.types.Constraint, dumped: dict):
    """Record the target list, which the generic Loader cannot rebuild."""
    dumped.pop("targets", None)
    dumped["armature_targets"] = [
        {
            "target": target.target.name if target.target else None,
            "target_uuid": getattr(target.target, "uuid", None),
            "subtarget": target.subtarget,
            "weight": target.weight,
        }
        for target in constraint.targets
    ]


def load_armature_targets(constraint: bpy.types.Constraint, dumped: dict):
    for dumped_target in dumped.get("armature_targets", []):
        # An unresolved target still takes its place: drivers address the
        # list by index.
        target = constraint.targets.new()
        name = dumped_target["target"]
        if name:
            target.target = resolve_datablock_from_uuid(
                dumped_target["target_uuid"], bpy.data.objects, name)
            if target.target is None:
                logging.warning(
                    f"Constraint '{constraint.name}': could not resolve the "
                    f"target object '{name}'")
        # Assigning the target resets the subtarget, so it goes after.
        target.subtarget = dumped_target["subtarget"]
        target.weight = dumped_target["weight"]


def dump_constraint_action(constraint: bpy.types.Constraint, dumped: dict):
    """Record the Action by uuid and its slot by identifier.

    A slot handle is only valid in the file that created it.
    """
    for key in ("action", "action_slot", "action_slot_handle",
                "action_suitable_slots", "last_slot_identifier"):
        dumped.pop(key, None)
    action = constraint.action
    dumped["action_name"] = action.name if action else None
    dumped["action_uuid"] = getattr(action, "uuid", None)
    slot = getattr(constraint, "action_slot", None)
    dumped["action_slot_id"] = slot.identifier if slot else None


def load_constraint_action(constraint: bpy.types.Constraint, dumped: dict):
    name = dumped.get("action_name")
    if not name:
        return
    action = resolve_datablock_from_uuid(
        dumped["action_uuid"], bpy.data.actions, name)
    if action is None:
        logging.warning(
            f"Constraint '{constraint.name}': could not resolve the Action "
            f"'{name}'")
        return
    constraint.action = action
    if hasattr(constraint, "action_slot"):
        # Blender may pick a slot on its own when the Action is assigned.
        slot_id = dumped["action_slot_id"]
        slot = action.slots.get(slot_id) if slot_id else None
        if slot is None and slot_id and len(action.slots) == 1:
            slot = action.slots[0]
        constraint.action_slot = slot


def constraint_actions(datablock: bpy.types.Object) -> list:
    """Actions used by the Action constraints of an object and its bones."""
    owners = [datablock]
    if datablock.pose:
        owners.extend(datablock.pose.bones)
    return [
        constraint.action
        for owner in owners
        for constraint in owner.constraints
        if constraint.type == "ACTION" and constraint.action
    ]


def _animated_ids():
    for prop in bpy.data.bl_rna.properties:
        if prop.type != 'COLLECTION' or prop.identifier == "all_ids":
            continue
        for item in getattr(bpy.data, prop.identifier):
            yield item
            node_tree = getattr(item, "node_tree", None)
            if node_tree:
                yield node_tree


def _driver_targets():
    """Yield what every driver reads, with the datablock that has the driver."""
    for item in _animated_ids():
        anim_data = getattr(item, "animation_data", None)
        for driver in anim_data.drivers if anim_data else ():
            for variable in driver.driver.variables:
                for target in variable.targets:
                    yield item, target


def _constraint_path_holders(datablock: bpy.types.Object):
    """Yield whatever stores a path to a constraint of the object.

    Its own drivers are left out: Blender deletes them with the constraint,
    and load_animation_data creates them again.
    """
    actions = set()
    anim_data = datablock.animation_data
    if anim_data:
        actions.add(anim_data.action)
        for track in anim_data.nla_tracks:
            actions.update(strip.action for strip in track.strips)
    for action in actions - {None}:
        yield from iter_action_fcurves(action)

    for owner, target in _driver_targets():
        if owner != datablock and target.id == datablock:
            yield target


@contextmanager
def keep_constraint_paths(datablock: bpy.types.Object):
    """Undo the animation paths Blender rewrites while constraints are rebuilt.

    A constraint is born with a default name, which depends on the interface
    language, and renaming it redirects every path that used that name. When
    another constraint of the stack really has it, its curves end up on the
    wrong constraint.
    """
    saved = [
        (holder, holder.data_path)
        for holder in _constraint_path_holders(datablock)
        if "constraints[" in holder.data_path
    ]
    try:
        yield
    finally:
        for holder, data_path in saved:
            if holder.data_path != data_path:
                holder.data_path = data_path


def load_constraints(
    dumped_constraints: list, constraints: bpy.types.bpy_prop_collection
):
    """Load dumped constraints

    :param dumped_constraints: list of constraints to load
    :type dumped_constraints: list
    :param constraints: constraints
    :type constraints: bpy.types.bpy_prop_collection
    """
    if stack_holds(constraints, dump_constraints, dumped_constraints):
        return

    loader = Loader()
    # PoseBoneConstraints no expone .clear(); remove-loop vale para objeto y pose.
    for existing in list(constraints):
        constraints.remove(existing)
    for dumped_constraint in dumped_constraints:
        constraint_type = dumped_constraint.get("type")
        new_constraint = constraints.new(constraint_type)
        loader.load(new_constraint, dumped_constraint)
        # Blender resetea subtarget/space_subtarget al asignar target/space_object;
        # el Loader (order=['*']) los escribe antes ⇒ re-aplicarlos tras el load.
        for key in ("subtarget", "space_subtarget"):
            if key in dumped_constraint and hasattr(new_constraint, key):
                setattr(new_constraint, key, dumped_constraint[key])
        if constraint_type == "ARMATURE":
            load_armature_targets(new_constraint, dumped_constraint)
        elif constraint_type == "ACTION":
            load_constraint_action(new_constraint, dumped_constraint)


def object_pointer_props(modifier: bpy.types.Modifier):
    """Yield the identifiers of a modifier's pointer-to-Object properties.

    Shared by the dump and the load so the two cannot drift apart on which
    properties count as object references.
    """
    for prop in modifier.bl_rna.properties:
        if prop.type != 'POINTER':
            continue
        fixed = getattr(prop, 'fixed_type', None)
        # fixed_type is not a class on every pointer property, and issubclass
        # raises TypeError instead of returning False for those.
        if not isinstance(fixed, type):
            continue
        try:
            if not issubclass(fixed, bpy.types.Object):
                continue
        except TypeError:
            continue
        yield prop.identifier


def dump_modifier_object_refs(modifier: bpy.types.Modifier, dumped: dict):
    """Record a modifier's object targets by uuid, not only by name.

    Names are not stable across peers: applying the snapshot can rename a
    datablock to avoid a collision, so a viewer ended up with Esqueleto.002
    while the dumped modifier still said Esqueleto.001 and resolved to the
    wrong armature. uuid is the identity this addon replicates by, which is why
    PARTICLE_SYSTEM already resolves its settings that way.
    """
    for identifier in object_pointer_props(modifier):
        target = getattr(modifier, identifier, None)
        if target is not None:
            dumped[f"{identifier}_uuid"] = getattr(target, "uuid", None)


def resolve_modifier_object_refs(modifier: bpy.types.Modifier, dumped: dict):
    """Point a loaded modifier's object references at the real datablocks.

    The generic Loader cannot restore them: the Dumper serialises an ID
    property as its name, so assigning that string back to a pointer property
    is silently skipped and the modifier comes back with the target unset.
    Probed on 5.2.2 - a dumped Armature modifier carries ``object: 'ProbeArm'``
    as a plain string.

    Driven off bl_rna rather than an enumerated list of modifier types, so it
    covers every pointer-to-Object property (Armature.object, Boolean.object,
    Shrinkwrap.target, MeshDeform.object, Lattice.object, ...) instead of only
    the one that happened to be reported.

    Resolution prefers uuid and falls back to name, so a datablock renamed by
    the apply still resolves to the right object. Leaving an Armature modifier
    without its target is what makes a parented, automatically weighted mesh
    keep its vertex groups yet stop following the bone.
    """
    for identifier in object_pointer_props(modifier):
        target = None
        by_name = False
        uuid = dumped.get(f"{identifier}_uuid")
        if uuid:
            target = get_datablock_from_uuid(uuid, None)
        if target is None:
            name = dumped.get(identifier)
            if isinstance(name, str):
                target = bpy.data.objects.get(name)
                by_name = target is not None
        if target is not None:
            if by_name:
                # A rename by the apply invalidates every name-based reference,
                # so this fallback can silently bind to the wrong object.
                logging.warning(
                    f"Modifier '{modifier.name}': resolved '{identifier}' by "
                    f"NAME fallback to '{target.name}'; uuid {uuid!r} matched "
                    f"no local object")
            setattr(modifier, identifier, target)
        elif getattr(modifier, identifier, None) is None:
            logging.warning(
                f"Modifier '{modifier.name}': could not resolve the target "
                f"object for '{identifier}' (uuid={uuid!r}, "
                f"name={dumped.get(identifier)!r}); it will have no effect")


def load_modifiers(dumped_modifiers: list, modifiers: bpy.types.bpy_prop_collection):
    """Dump all modifiers of a modifier collection into a dict

    :param dumped_modifiers: list of modifiers to load
    :type dumped_modifiers: list
    :param modifiers: modifiers
    :type modifiers: bpy.types.bpy_prop_collection
    """
    if stack_holds(modifiers, dump_modifiers, dumped_modifiers):
        return

    loader = Loader()
    modifiers.clear()
    for dumped_modifier in dumped_modifiers:
        name = dumped_modifier.get("name")
        mtype = dumped_modifier.get("type")
        loaded_modifier = modifiers.new(name, mtype)
        loader.load(loaded_modifier, dumped_modifier)
        resolve_modifier_object_refs(loaded_modifier, dumped_modifier)

        # DD-19 (P3-01): the Hook payload must survive load. vertex_indices is a
        # read-only dynamic RNA array, so the generic Loader cannot resize it;
        # use the sanctioned setter. matrix_inverse is re-asserted AFTER object
        # refs resolve, because binding the target recomputes it from the
        # target's current (possibly posed) matrix; the dump carries rest space.
        if loaded_modifier.type == "HOOK":
            indices = dumped_modifier.get("vertex_indices")
            if indices:
                loaded_modifier.vertex_indices_set(indices)
            if dumped_modifier.get("matrix_inverse") is not None:
                loaded_modifier.matrix_inverse = mathutils.Matrix(
                    dumped_modifier["matrix_inverse"])

        if loaded_modifier.type == "NODES":
            group_uuid = dumped_modifier.get("node_group_uuid")
            if group_uuid:
                load_first(group_uuid)
                group = get_datablock_from_uuid(group_uuid, None)
                if group and loaded_modifier.node_group != group:
                    loaded_modifier.node_group = group
            load_modifier_geometry_node_props(dumped_modifier, loaded_modifier)
        elif loaded_modifier.type == "PARTICLE_SYSTEM":
            default = loaded_modifier.particle_system.settings
            dumped_particles = dumped_modifier["particle_system"]
            loader.load(loaded_modifier.particle_system, dumped_particles)

            settings = get_datablock_from_uuid(dumped_particles["settings_uuid"], None)
            if settings:
                loaded_modifier.particle_system.settings = settings
                # Hack to remove the default generated particle settings
                if not default.uuid:
                    bpy.data.particles.remove(default)
        elif loaded_modifier.type in ["SOFT_BODY", "CLOTH"]:
            loader.load(loaded_modifier.settings, dumped_modifier["settings"])
        elif loaded_modifier.type == "UV_PROJECT":
            for projector_index, projector_object in enumerate(
                dumped_modifier["projectors"]
            ):
                target_object = bpy.data.objects.get(projector_object)
                if target_object:
                    loaded_modifier.projectors[projector_index].object = target_object
                else:
                    logging.error(
                        "Could't load projector target object {projector_object}"
                    )


def dump_pose_bone(bone: bpy.types.PoseBone) -> dict:
    dumper = Dumper()
    rotation = rotation_channel(bone)
    dumper.include_filter = [
        "rotation_mode",
        "location",
        "scale",
        "custom_shape",
        "use_custom_shape_bone_size",
        "custom_shape_scale_xyz",
        "custom_shape_translation",
        "custom_shape_rotation_euler",
        "custom_shape_wire_width",
        "use_transform_at_custom_shape",
        "use_transform_around_custom_shape",
        "hide",
        # DD-48 (PRE-02) grupo F: bloque IK (pose)
        "lock_ik_x",
        "lock_ik_y",
        "lock_ik_z",
        "ik_stretch",
        "use_ik_limit_x",
        "use_ik_limit_y",
        "use_ik_limit_z",
        "ik_min_x",
        "ik_min_y",
        "ik_min_z",
        "ik_max_x",
        "ik_max_y",
        "ik_max_z",
        "ik_stiffness_x",
        "ik_stiffness_y",
        "ik_stiffness_z",
        "ik_rotation_weight",
        "ik_linear_weight",
        "use_ik_rotation_control",
        "use_ik_linear_control",
        # DD-48 enmienda B: overrides bbone de pose (ease in/out)
        "bbone_easein",
        "bbone_easeout",
        rotation,
    ]
    dumped = dumper.dump(bone)

    override = bone.custom_shape_transform
    dumped["custom_shape_transform"] = (
        override.name if override else "")

    # DD-48 enmienda B: pila completa de constraints de pose (lista con
    # type + datos), no el dict del Dumper generico (que no se reconstruia).
    dumped["constraints"] = dump_constraints(bone.constraints)

    # DD-48 errata e: propiedades personalizadas que leen los drivers.
    dumped["custom_properties"] = dump_custom_properties(bone)
    return dumped


def load_transform(data: dict, datablock: bpy.types.Object):
    transform = data.get("transforms", None)
    if transform:
        datablock.matrix_parent_inverse = mathutils.Matrix(
            transform["matrix_parent_inverse"])
        datablock.matrix_basis = mathutils.Matrix(transform["matrix_basis"])
        load_rotation(datablock, transform.get("rotation"))


def rotation_values(datablock) -> list:
    """The rotation as it is stored: a matrix does not tell 270 degrees from
    -90, nor how many turns there are."""
    return list(getattr(datablock, rotation_channel(datablock)))


def rotation_channel(datablock) -> str:
    if datablock.rotation_mode == "QUATERNION":
        return "rotation_quaternion"
    if datablock.rotation_mode == "AXIS_ANGLE":
        return "rotation_axis_angle"
    return "rotation_euler"


def load_rotation(datablock, values):
    """Only if it is the one of the matrix, which also has the delta rotation,
    and that one is not sent."""
    channel = rotation_channel(datablock)
    if values is None or len(values) != len(getattr(datablock, channel)):
        return
    before, placed = rotation_values(datablock), datablock.matrix_basis.copy()
    setattr(datablock, channel, values)
    if any(abs(a - b) > 1e-4 for row, known in zip(
            datablock.matrix_basis, placed) for a, b in zip(row, known)):
        setattr(datablock, channel, before)


def dump_settings(datablock: bpy.types.Object) -> dict:
    """What an object holds, except the parts that take long to read: see
    BlObject.dump."""
    dumper = Dumper()
    dumper.depth = 1
    dumper.include_filter = [
        "name",
        "rotation_mode",
        "data",
        "library",
        "empty_display_type",
        "empty_display_size",
        "empty_image_offset",
        "empty_image_depth",
        "empty_image_side",
        "show_empty_image_orthographic",
        "show_empty_image_perspective",
        "show_empty_image_only_axis_aligned",
        "use_empty_image_alpha",
        "color",
        "instance_collection",
        "instance_type",
        "lock_location",
        "lock_rotation",
        "lock_scale",
        "hide_render",
        "display_type",
        "display_bounds_type",
        "show_bounds",
        "show_name",
        "show_axis",
        "show_wire",
        "show_all_edges",
        "show_texture_space",
        "show_in_front",
        "type",
        "parent_type",
        "parent_bone",
        "track_axis",
        "up_axis",
    ]

    data = dumper.dump(datablock)
    dumper.include_filter = [
        "matrix_parent_inverse",
        "matrix_local",
        "matrix_basis",
    ]
    data["transforms"] = dumper.dump(datablock)
    data["transforms"]["rotation"] = rotation_values(datablock)
    dumper.include_filter = [
        "show_shadows",
    ]
    data["display"] = dumper.dump(datablock.display)

    data["data_uuid"] = getattr(datablock.data, "uuid", None)

    # PARENTING
    if datablock.parent:
        data["parent_uid"] = (datablock.parent.uuid, datablock.parent.name)
        if datablock.parent_type in {"VERTEX", "VERTEX_3"}:
            data["parent_vertices"] = list(datablock.parent_vertices)

    gp_modifiers = getattr(datablock, "grease_pencil_modifiers", None)

    if gp_modifiers:
        dumper.include_filter = None
        dumper.depth = 1
        gp_modifiers_data = data["grease_pencil_modifiers"] = {}

        for index, modifier in enumerate(gp_modifiers):
            gp_mod_data = gp_modifiers_data[modifier.name] = dict()
            gp_mod_data.update(dumper.dump(modifier))

            if hasattr(modifier, "use_custom_curve") and modifier.use_custom_curve:
                curve_dumper = Dumper()
                curve_dumper.depth = 5
                curve_dumper.include_filter = ["curves", "points", "location"]
                gp_mod_data["curve"] = curve_dumper.dump(modifier.curve)

    object_data = datablock.data
    #  SKIN VERTICES
    if hasattr(object_data, "skin_vertices") and object_data.skin_vertices:
        skin_vertices = list()
        for skin_data in object_data.skin_vertices:
            skin_vertices.append(np_dump_collection(skin_data.data, SKIN_DATA))
        data["skin_vertices"] = skin_vertices

    # CYCLE SETTINGS
    if hasattr(datablock, "cycles_visibility"):
        dumper.include_filter = [
            "camera",
            "diffuse",
            "glossy",
            "transmission",
            "scatter",
            "shadow",
        ]
        data["cycles_visibility"] = dumper.dump(datablock.cycles_visibility)

    # PHYSICS
    data.update(dump_physics(datablock))

    return data


@contextmanager
def keeping_pose(uuid: str, transform: bool, posed=(),
                 animated=None):
    """Leave the pose of an object, and its `transform` too, out of what is
    committed: without a keyframe they are not final (SRS 5.4 and 5.12).

    Except for what is not in `animated`, of the object and of its bones
    `posed`: that is final."""
    _held[uuid] = transform, posed, animated
    try:
        yield
    finally:
        del _held[uuid]


def without_held(last: dict, current: dict) -> dict:
    """The data to commit: with the pose and transform of the last commit, if
    the object is in keeping_pose."""
    held = _held.get(current.get("uuid"))
    if held is None or not last:
        return current
    transform, posed, animated = held
    current = dict(current)

    # A new parent and the transform under it are one edit.
    kept = last.get("transforms", {})
    if transform and all(
            current.get(key) == last.get(key) for key in PARENTING) and not (
                animated is not None
                and moved_by_hand(current["transforms"], kept, animated)):
        current["transforms"] = dict(
            current["transforms"],
            **{key: kept[key] for key in ("matrix_basis", "matrix_local",
                                          "rotation")
               if key in kept})

    if "pose" in current and "pose" in last:
        known = last["pose"]["bones"]
        bones = {}
        for name, bone in current["pose"]["bones"].items():
            before = known.get(name)
            if before and before["rotation_mode"] == bone["rotation_mode"]:
                owner = f'pose.bones["{escape_identifier(name)}"]'
                bone = dict(bone, **{
                    key: before[key] for key in CHANNELS & before.keys()
                    if name not in posed or f"{owner}.{key}" in animated})
            bones[name] = bone
        current["pose"] = {"bones": bones}
    return current


def build_pose(obj: bpy.types.Object):
    """Blender only makes the pose of the armatures of the scene that is
    shown, and the object may not be in it, or in none yet."""
    shown = bpy.context.scene.collection.objects
    lent = obj.name not in shown
    if lent:
        shown.link(obj)
    bpy.context.view_layer.update()
    if lent:
        shown.unlink(obj)
    if not obj.pose:
        raise Exception(f"No pose data yet for {obj.name}")


class BlObject(ReplicatedDatablock):
    use_delta = True

    bl_id = "objects"
    bl_class = bpy.types.Object
    bl_icon = "OBJECT_DATA"
    bl_reload_parent = False

    @staticmethod
    def construct(data: dict) -> object:
        # TODO: refactoring
        object_name = data.get("name")
        data_uuid = data.get("data_uuid")
        data_id = data.get("data")
        data_type = data.get("type")

        object_data = get_datablock_from_uuid(
            data_uuid, find_data_from_name(data_id), ignore=["images"]
        )  # TODO: use resolve_from_id

        if data_type != "EMPTY" and object_data is None:
            raise Exception(f"Fail to load object {data['name']})")

        return bpy.data.objects.new(object_name, object_data)

    @staticmethod
    def load(data: dict, datablock: object):
        loader = Loader()
        # Entry trace. Three diagnostics downstream stayed silent for a viewer
        # whose cube and armature were both being renamed on connect, which
        # only makes sense if this method never ran for them: the rename and the
        # stale modifier target then come from a different path, most likely
        # object creation when resolve() cannot match the local datablock by
        # uuid. Logging the entry separates "load did not run" from "load ran
        # and something inside it renamed the object".
        logging.info(
            f"Live Sync: BlObject.load on '{datablock.name}' "
            f"(uuid {getattr(datablock, 'uuid', None)!r}, "
            f"dump name {data.get('name')!r}, "
            f"dump uuid {data.get('uuid')!r})")

        data_uuid = data.get("data_uuid")
        data_id = data.get("data")

        if datablock.data and (datablock.data.name != data_id):
            datablock.data = get_datablock_from_uuid(
                data_uuid, find_data_from_name(data_id), ignore=["images"]
            )

        # vertex groups
        vertex_groups = data.get("vertex_groups", None)
        if vertex_groups:
            load_vertex_groups(vertex_groups, datablock)

        object_data = datablock.data

        # SHAPE KEYS
        shape_keys = data.get("shape_keys")
        if shape_keys:
            load_shape_keys(shape_keys, datablock)

        # 'modifiers' and 'constraints' are loaded manually below via
        # load_modifiers()/load_constraints() (dumped as lists, not the
        # generic dict format); letting the generic loader touch them too
        # makes it try (and fail) to call .values() on a list.
        loader.exclude_filter = ["modifiers", "constraints"]

        # Parenting. Goes before parent_type and parent_bone, which Blender
        # resets with the parent.
        parent_id = data.get("parent_uid")
        if parent_id:
            load_first(parent_id[0])
            # Resolve by uuid first and only then by name, so the log can say
            # which one answered. A name is not stable across peers: applying
            # the snapshot renames datablocks, so the name fallback can pick a
            # different object than the one the Host meant. Subscripting
            # bpy.data.objects here also used to raise KeyError, aborting the
            # rest of the load - modifiers, constraints and pose included.
            parent = get_datablock_from_uuid(parent_id[0], None)
            by_name = False
            if parent is None:
                parent = bpy.data.objects.get(parent_id[1])
                by_name = parent is not None

            if parent is None:
                logging.warning(
                    f"Could not resolve parent '{parent_id[1]}' "
                    f"(uuid {parent_id[0]}) for '{datablock.name}'; "
                    f"leaving its current parent alone")
            else:
                if by_name:
                    logging.warning(
                        f"Parent of '{datablock.name}' resolved by NAME "
                        f"fallback to '{parent.name}'; uuid {parent_id[0]} "
                        f"matched no local object")
                # Avoid reloading
                if datablock.parent != parent:
                    datablock.parent = parent
        elif datablock.parent:
            datablock.parent = None

        # Load transformation data
        name_before = datablock.name
        loader.load(datablock, data)
        if datablock.name != name_before:
            # A rename by the snapshot apply is what invalidates every
            # name-based reference on this peer, so record it at the moment it
            # happens instead of inferring it later from a wrong parent.
            logging.info(
                f"Live Sync: apply renamed '{name_before}' to "
                f"'{datablock.name}' (dump name {data.get('name')!r}, "
                f"uuid {getattr(datablock, 'uuid', None)!r})")

        #  Object display fields
        if "display" in data:
            loader.load(datablock.display, data["display"])

        # Pose
        # Blender gives no pose to an armature without bones.
        if data.get("pose", {}).get("bones"):
            if not datablock.pose:
                build_pose(datablock)

            # Bones
            with keep_constraint_paths(datablock):
                for bone in data["pose"]["bones"]:
                    target_bone = datablock.pose.bones.get(bone)
                    bone_data = data["pose"]["bones"].get(bone)

                    if "constraints" in bone_data.keys():
                        # DD-48 enmienda B: reconstruir la pila (new(type)+Loader.load),
                        # no loader.load sobre el PoseBone (que no aplicaba nada).
                        load_constraints(bone_data["constraints"], target_bone.constraints)

                    load_custom_properties(
                        target_bone, bone_data.get("custom_properties", {}))

                    load_pose(target_bone, bone_data)

        # TODO: find another way...
        if datablock.empty_display_type == "IMAGE":
            img_uuid = data.get("data_uuid")
            if datablock.data is None and img_uuid:
                datablock.data = get_datablock_from_uuid(img_uuid, None)

        if hasattr(datablock, "cycles_visibility") and "cycles_visibility" in data:
            loader.load(datablock.cycles_visibility, data["cycles_visibility"])

        if hasattr(datablock, "modifiers"):
            load_modifiers(data["modifiers"], datablock.modifiers)

        if (
            hasattr(object_data, "skin_vertices")
            and object_data.skin_vertices
            and "skin_vertices" in data
        ):
            for index, skin_data in enumerate(object_data.skin_vertices):
                np_load_collection(
                    data["skin_vertices"][index], skin_data.data, SKIN_DATA
                )

        constraints = data.get("constraints")
        if constraints:
            with keep_constraint_paths(datablock):
                load_constraints(constraints, datablock.constraints)

        # DD-48 errata e (PRE-02): los drivers van despues de lo que usan.
        # Blender borra los drivers de un constraint o modificador al quitarlo, y
        # deja invalido para siempre el que no encuentra su propiedad de origen
        # (si controla la escala, el hueso queda en 0).
        load_animation_data(data.get('animation_data'), datablock)

        # PHYSICS
        load_physics(data, datablock)

        load_transform(data, datablock)

    @staticmethod
    def dump(datablock: object) -> dict:
        if _is_editmode(datablock):
            if get_preferences().sync_flags.sync_during_editmode:
                datablock.update_from_editmode()
            else:
                raise ContextError("Object is in edit-mode.")

        data = dump_settings(datablock)
        data["animation_data"] = dump_animation_data(datablock)

        # MODIFIERS
        modifiers = getattr(datablock, "modifiers", None)
        if hasattr(datablock, "modifiers"):
            data["modifiers"] = dump_modifiers(modifiers)

        # CONSTRAINTS
        if hasattr(datablock, "constraints"):
            data["constraints"] = dump_constraints(datablock.constraints)

        # POSE
        if hasattr(datablock, "pose") and datablock.pose:
            # BONES
            bones = {}
            for bone in datablock.pose.bones:
                bones[bone.name] = dump_pose_bone(bone)

            data["pose"] = {"bones": bones}

        # VERTEx GROUP
        if len(datablock.vertex_groups) > 0:
            data["vertex_groups"] = dump_vertex_groups(datablock)

        #  SHAPE KEYS
        object_data = datablock.data
        if hasattr(object_data, "shape_keys") and object_data.shape_keys:
            data["shape_keys"] = dump_shape_keys(object_data.shape_keys)

        return data

    @staticmethod
    def compute_delta(last_data: dict, current_data: dict) -> Delta:
        return changes(
            last_data, without_held(last_data, current_data))

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        deps = []

        # Avoid Empty case
        if datablock.data:
            deps.append(datablock.data)

        # Particle systems
        for particle_slot in datablock.particle_systems:
            deps.append(particle_slot.settings)

        if datablock.parent:
            deps.append(datablock.parent)

        if datablock.instance_type == "COLLECTION":
            # TODO: uuid based
            deps.append(datablock.instance_collection)

        if datablock.modifiers:
            deps.extend(find_textures_dependencies(datablock.modifiers))
            deps.extend(find_geometry_nodes_dependencies(datablock.modifiers))

        if hasattr(datablock.data, "shape_keys") and datablock.data.shape_keys:
            deps.extend(resolve_animation_dependencies(datablock.data.shape_keys))

        deps.extend(resolve_animation_dependencies(datablock))
        deps.extend(constraint_actions(datablock))

        return deps

    @staticmethod
    def resolve(data: dict) -> object:
        # D-39: UUID is the sole identity. The one-time name pairing of a
        # pre-hosting .blend copy (Modo A) is done deliberately by the adoption
        # pass (replication.adoption) with a structural guard, not here - a bare
        # name fallback fused unrelated homonyms (Modo C) and is removed.
        uuid = data.get("uuid")
        return resolve_datablock_from_uuid(uuid, bpy.data.objects)


_type = bpy.types.Object
_class = BlObject
