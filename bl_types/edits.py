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



"""Tell whether an object was edited, apart from being posed or moved (SRS 6.1).

While something is selected, its pose or transform travels on the live channel,
and Blender reports the object, and all that depends on it, each time a drag
ends. Reading a rig whole takes as long as many frames, so it is compared with
the last data committed in short steps, and only committed if it was edited.
"""

import bpy
from bpy.utils import escape_identifier

from .bl_action import DRIVER_IGNORE, animated_paths, dump_driver
from .bl_armature import dump_rest_bone
from .bl_object import (CHANNELS, dump_constraints, dump_key_block, dump_modifiers,
                        dump_point_weights, dump_pose_bone, dump_settings,
                        moved_by_hand, moves, weighted_points)
from .unchanged import STAMPS, read_only

# Read in steps of their own. The rest of an object is read at once.
PARTS = frozenset((
    "animation_data", "modifiers", "constraints", "pose", "vertex_groups",
    "shape_keys", "transforms"))
# Points whose weights are read in one step.
POINTS_PER_STEP = 500

_missing = object()


def edits(datablock, last: dict, live: bool, posed=()):
    """Compare an object or an armature with the last data committed.

    Yields once per step: True as soon as something differs, False otherwise.
    Between steps Blender may change anything, so nothing but the datablock is
    kept from one to the next. `live`: the live channel carries its transform.
    `posed`: the bones whose pose counts as an edit.
    """
    if isinstance(datablock, bpy.types.Armature):
        yield from _rest_edits(datablock, last)
    else:
        yield from _object_edits(datablock, last, live, posed)


def _differs(current, last, path, animated, ignore=frozenset()) -> bool:
    """`path` is that of the values, up to and including the dot. What the
    animation or a driver writes is not an edit."""
    if current == last:
        return False
    if (isinstance(current, list) and isinstance(last, list)
            and len(current) == len(last)
            and all(isinstance(item, dict) for item in current + last)):
        return any(
            _differs(a, b, f"{path[:-1]}[{index}].", animated, ignore)
            for index, (a, b) in enumerate(zip(current, last)))
    if not (isinstance(current, dict) and isinstance(last, dict)):
        return True
    for key in current.keys() | last.keys():
        a, b = current.get(key, _missing), last.get(key, _missing)
        if key == "armature_targets":
            key = "targets"
        if a == b or key in ignore or f"{path}{key}" in animated:
            continue
        if _differs(a, b, f"{path}{key}.", animated, ignore):
            return True
    return False


def _stack_differs(stack, current, last, path, animated) -> bool:
    """For the constraints or modifiers found at `path`."""
    if len(current) != len(last):
        return True
    for item, a, b in zip(stack, current, last):
        if a == b:
            continue
        name = f'{path}["{escape_identifier(item.name)}"]'
        ignore = read_only(type(item)) | {"active", "is_active"}
        if "props" in a and "props" in b:
            ignore |= {"props"}
            if _inputs_differ(a["props"], b["props"], name, animated):
                return True
        if _differs(a, b, f"{name}.", animated, ignore):
            return True
    return False


def _inputs_differ(current, last, path, animated) -> bool:
    """For the inputs of a Geometry Nodes modifier."""
    if current == last:
        return False
    if [data["id"] for data in current] != [data["id"] for data in last]:
        return True
    return any(
        _differs(a, b, f"{path}.properties.inputs.{a['id']}.", animated)
        for a, b in zip(current, last))


def _object_edits(obj, last, live, posed):
    animated = animated_paths(obj)

    current = dump_settings(obj)
    yield _differs(
        {key: current[key] for key in current.keys() - PARTS},
        {key: last[key] for key in last.keys() - PARTS - set(STAMPS)},
        "", animated)

    # matrix_local is worked out from the parent and the constraints.
    ignore = {"matrix_local"}
    if live or moves(animated):
        ignore |= {"matrix_basis", "rotation"}
        yield moved_by_hand(current["transforms"], last.get("transforms", {}),
                            animated)
    yield _differs(current["transforms"], last.get("transforms", {}), "",
                   frozenset(), ignore)

    yield _stack_differs(obj.modifiers, dump_modifiers(obj.modifiers),
                         last.get("modifiers", []), "modifiers", animated)
    yield _stack_differs(obj.constraints, dump_constraints(obj.constraints),
                         last.get("constraints", []), "constraints", animated)

    yield from _animation_edits(obj, last.get("animation_data") or {})
    yield from _pose_edits(obj, (last.get("pose") or {}).get("bones", {}),
                           animated, posed)
    yield from _weight_edits(obj, last.get("vertex_groups"))
    yield from _shape_key_edits(obj, last.get("shape_keys"))


def _animation_edits(datablock, last):
    """For the Action in use and the drivers. The Action is another node."""
    data = datablock.animation_data
    action = data.action if data else None
    slot = data.action_slot if action else None
    yield (last.get("action") != (action.uuid if action else None)
           or last.get("action_slot") != (slot.identifier if slot else None))

    drivers = last.get("drivers", [])
    yield len(drivers) != (len(data.drivers) if data else 0)
    for index, driver in enumerate(drivers):
        data = datablock.animation_data
        if data is None or index >= len(data.drivers):
            yield True
            return
        yield _differs(dump_driver(data.drivers[index]), driver, "",
                       frozenset(), DRIVER_IGNORE)


def _pose_edits(obj, last, animated, posed):
    yield len(last) != (len(obj.pose.bones) if obj.pose else 0)
    for name, dumped in last.items():
        bone = obj.pose.bones.get(name) if obj.pose else None
        if bone is None:
            yield True
            return
        current = dump_pose_bone(bone)
        if current == dumped:
            yield False
            continue
        path = f'pose.bones["{escape_identifier(name)}"]'
        known = dumped.get("custom_properties", {})
        props = current["custom_properties"]
        yield (
            _differs(current, dumped, f"{path}.", animated,
                     {"constraints", "custom_properties"}
                     | (frozenset() if name in posed else CHANNELS))
            or _stack_differs(bone.constraints, current["constraints"],
                              dumped["constraints"], f"{path}.constraints",
                              animated)
            or any(props.get(key, _missing) != known.get(key, _missing)
                   and f'{path}["{escape_identifier(key)}"]' not in animated
                   for key in props.keys() | known.keys()))


def _weight_edits(obj, last):
    if not last:
        # None is also what a type of object that is not supported dumps.
        yield last is not None or (
            len(obj.vertex_groups) > 0 and weighted_points(obj) is not None)
        return
    points = weighted_points(obj)
    weights = last.get("weights")
    yield (points is None or weights is None or len(points) != len(weights)
           or [group.name for group in obj.vertex_groups] != last["names"])
    for start in range(0, len(weights), POINTS_PER_STEP):
        points = weighted_points(obj)[start:start + POINTS_PER_STEP]
        yield (dump_point_weights(points)
               != weights[start:start + POINTS_PER_STEP])


def _shape_key_edits(obj, last):
    def keys():
        return getattr(obj.data, "shape_keys", None)

    target = keys()
    yield (target is None) != (last is None)
    if target is None or last is None:
        return
    blocks = last["key_blocks"]
    yield (target.reference_key.name != last["reference_key"]
           or target.use_relative != last["use_relative"]
           or len(target.key_blocks) != len(blocks))
    yield from _animation_edits(target, last.get("animation_data") or {})
    animated = animated_paths(target)
    for index, dumped in enumerate(blocks):
        if keys() is None or index >= len(keys().key_blocks):
            yield True
            return
        block = keys().key_blocks[index]
        yield _differs(
            dump_key_block(block), dumped,
            f'key_blocks["{escape_identifier(block.name)}"].', animated)


def _rest_edits(armature, last):
    # The object and the collections it is in are sent by their own nodes.
    bones = last["bones"]
    yield (armature.name != last["name"]
           or armature.bones.keys() != list(bones))
    yield from _animation_edits(armature, last.get("animation_data") or {})
    animated = animated_paths(armature)
    for name, dumped in bones.items():
        bone = armature.bones.get(name)
        yield bone is None or _differs(
            dump_rest_bone(bone), dumped,
            f'bones["{escape_identifier(name)}"].', animated)
