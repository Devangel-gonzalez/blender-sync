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

"""Undo in a Client: what was last edited in it goes back to how the Host has it.

The history of Blender does not know what arrives from the Host, so a Client
can't go back in it: see handlers.keep_received. Instead, what each operator
worked on is remembered here, and an undo loads the data received for it.
"""

import logging
from itertools import islice

import bpy
from bpy.utils import escape_identifier
from replication.interface import session

from . import live_sync, shared_data
from .bl_types.bl_action import animated_paths, load_late_drivers
from .bl_types.bl_collection import load_collection_objects
from .bl_types.bl_object import CHANNELS, load_transform
from .bl_types.edits import edits

# As many as the steps that Blender keeps unless told otherwise.
MAX_STEPS = 32

# Operators that only move something or change keyframes. After them there is no
# need to compare the rest of an object, which takes long with a rig.
LIGHT_OPERATORS = (
    'TRANSFORM_OT_', 'ANIM_OT_keyframe', 'ACTION_OT_', 'POSE_OT_loc_clear',
    'POSE_OT_rot_clear', 'POSE_OT_scale_clear', 'POSE_OT_transforms_clear',
    'POSE_OT_paste')

# What each operator worked on: the uuids of the datablocks that may be edited,
# those of the objects that may only be posed or moved, those of the deleted
# ones, and the session_uid of the objects it added.
_steps = []
# session_uid of the objects that there were after the last operator.
_objects = set()
# uuids of the meshes, curves... reported as edited since the last operator.
_reshaped = set()
# uuid of the datablocks that Blender never keeps as the Host sent them: the data
# received, and what is read after loading it.
_corrected = {}
# Keys of the temporary keyframes that were shown before the undo in course.
_live = set()


def start():
    """Forget what was done before, and take the objects there are as given."""
    _steps.clear()
    _corrected.clear()
    _live.clear()
    _reshaped.clear()
    _objects.clear()
    _objects.update(obj.session_uid for obj in bpy.data.objects)


def note_updates(depsgraph):
    """Remember the reported datablocks that are not objects."""
    for update in depsgraph.updates:
        datablock = getattr(update.id, 'original', update.id)
        if not isinstance(datablock, bpy.types.Object):
            uuid = getattr(datablock, 'uuid', None)
            if uuid:
                _reshaped.add(uuid)


def note_operators(names):
    """These operators have finished: remember what they worked on, which is
    what is selected now, what is new and what is gone."""
    if not names:
        return
    light = all(name.startswith(LIGHT_OPERATORS) for name in names)
    graph = session.repository.graph
    objects = bpy.context.view_layer.objects
    edited, moved, added = [], [], []
    for obj in {*objects.selected, objects.active} - {None}:
        if not is_received(obj):
            if obj.session_uid not in _objects:
                added.append(obj.session_uid)
            continue
        animation = obj.animation_data
        action = animation.action if animation else None
        if action and graph.get(action.uuid):
            edited.append(action.uuid)
        received = (graph[obj.uuid].data or {}).get('animation_data') or {}
        if (light and obj.mode != 'EDIT' and received.get('action')
                == (action.uuid if action else None)):
            moved.append(obj.uuid)
            continue
        if obj.data and obj.data.uuid in _reshaped:
            edited.append(obj.data.uuid)
        edited.append(obj.uuid)

    known = {uuid for step in _steps for uuid in step[2]}
    deleted = [node.uuid for node in graph.values()
               if node.uuid not in known and is_gone(node)]

    _reshaped.clear()
    _objects.clear()
    _objects.update(obj.session_uid for obj in bpy.data.objects)
    if edited or moved or deleted or added:
        _steps.append((edited, moved, deleted, added))
        del _steps[:-MAX_STEPS]


def note_live():
    """The temporary keyframes are about to go. What moves then was not posed
    here, unless it was not where they said."""
    _live.clear()
    for applier in (live_sync.engine.applier, live_sync.engine.object_applier):
        _live.update(applier.untouched())


def undo():
    """Take the last thing edited here back to how the Host has it."""
    graph = session.repository.graph
    objects = bpy.context.view_layer.objects
    if any(obj.mode not in {'OBJECT', 'POSE'}
           for obj in {*objects.selected, objects.active} - {None}):
        # What is being edited can't be loaded. It is once it leaves the mode.
        return
    while _steps:
        edited, moved, deleted, added = _steps.pop()
        undone = 0
        for obj in list(bpy.data.objects):
            if obj.session_uid in added:
                bpy.data.objects.remove(obj)
                undone += 1
        lost = [graph[uuid] for uuid in deleted
                if graph.get(uuid) and is_missing(graph[uuid])]
        undone += len(lost)
        try:
            restore(lost)
            nodes = [graph[uuid] for uuid in edited
                     if graph.get(uuid) and not is_missing(graph[uuid])]
            undone += sum(map(take_back, nodes))
            load_late_drivers()
            moved = [graph[uuid] for uuid in moved
                     if graph.get(uuid) and not is_missing(graph[uuid])]
            undone += sum(map(take_back_transform, moved))
            undone += take_back_poses(moved + [
                node for node in nodes
                if isinstance(node.instance, bpy.types.Object)])
        except Exception as e:
            logging.error(f"Undo: {e!r}", exc_info=True)
        # They are as in the Host now, so there is no need to look at them again.
        compared = {*edited, *(node.uuid for node in moved)}
        for step in _steps:
            step[0][:] = [uuid for uuid in step[0] if uuid not in edited]
            step[1][:] = [uuid for uuid in step[1] if uuid not in compared]
        if undone:
            logging.info(f"Undo: {undone} datablock(s) as in the Host")
            return


def is_received(obj) -> bool:
    """Whether the object came from the Host. A copy made here has the uuid of
    the original."""
    node = session.repository.graph.get(obj.uuid)
    return node is not None and (is_missing(node) or node.instance == obj)


def is_gone(node) -> bool:
    """Whether the datablock has been deleted since it was last looked for."""
    try:
        node.instance and getattr(node.instance, 'name', None)
        return False
    except ReferenceError:
        return True


def is_missing(node) -> bool:
    return node.instance is None or is_gone(node)


def is_as_received(node) -> bool:
    received, data = _corrected.get(node.uuid, (None, None))
    if received is not node.data:
        data = node.data
    if isinstance(node.instance, (bpy.types.Object, bpy.types.Armature)):
        return not any(edits(node.instance, data, False))
    return read(node) == data


def read(node) -> dict:
    return session.repository.rdp.dump(node.instance, stamp_uuid=node.uuid)


def take_back(node) -> bool:
    """Load the data received for this datablock. Whether that changed it: some
    are never the same as in the Host, as Blender corrects them."""
    if is_as_received(node):
        return False
    before = read(node)
    load(node)
    after = read(node)
    _corrected[node.uuid] = node.data, after
    return after != before


def take_back_transform(node) -> bool:
    """For an object without animation. The second thing that is compared is
    where it is."""
    if not any(islice(edits(node.instance, node.data, False), 1, 2)):
        return False
    before = node.instance.matrix_basis.copy()
    load_transform(node.data, node.instance)
    return ((node.uuid,) not in _live and not live_sync.matrices_equal(
        before, node.instance.matrix_basis))


def take_back_poses(nodes) -> bool:
    """What is posed or moved is not an edit of the object. Without animation
    it goes back to what was received, and with it, to what it says."""
    changed, before = False, []
    for node in nodes:
        obj = node.instance
        animated = animated_paths(obj)
        for name, dumped in ((node.data.get('pose') or {}).get('bones')
                             or {}).items():
            bone = obj.pose.bones.get(name) if obj.pose else None
            if bone is None:
                continue
            path = f'pose.bones["{escape_identifier(name)}"].'
            for key in CHANNELS & dumped.keys():
                if (path + key not in animated
                        and tuple(getattr(bone, key)) != tuple(dumped[key])):
                    setattr(bone, key, dumped[key])
                    changed |= (node.uuid, name) not in _live
        if animated:
            before.append((obj, placements(obj)))

    if before:
        scene = bpy.context.scene
        scene.frame_set(scene.frame_current, subframe=scene.frame_subframe)
    return changed or any(
        not live_sync.matrices_equal(old, new)
        for obj, known in before for old, new in zip(known, placements(obj)))


def placements(obj) -> list:
    return [obj.matrix_basis.copy()] * ((obj.uuid,) not in _live) + [
        bone.matrix_basis.copy() for bone in (obj.pose.bones if obj.pose
                                              else ())
        if (obj.uuid, bone.name) not in _live]


def load(node):
    """Load the last data received for this datablock, and nothing else. If it
    is missing, make it again."""
    rdp = session.repository.rdp
    if is_missing(node):
        node.instance = rdp.resolve(node.data)
    if node.instance is None:
        node.instance = rdp.construct(node.data)
        node.instance.uuid = node.uuid
    shared_data.session.applied_updates.append(node.uuid)
    rdp.load(node.data, node.instance)


def restore(nodes):
    """Make deleted datablocks again, and have what used them do so again."""
    graph = session.repository.graph
    uuids = {node.uuid for node in nodes}
    if not uuids:
        return
    order = [uuid for node in nodes for uuid in graph.rbfs_from(node.uuid)]
    for uuid in dict.fromkeys(order):
        if uuid in uuids:
            load(graph[uuid])

    for node in list(graph.values()):
        if (node.uuid in uuids or is_missing(node)
                or not uuids.intersection(node.dependencies or ())):
            continue
        if isinstance(node.instance, bpy.types.Collection):
            load_collection_objects(node.data['objects'], node.instance)
        elif isinstance(node.instance, bpy.types.Scene):
            load_collection_objects(
                node.data['collection']['objects'], node.instance.collection)
        else:
            load(node)
