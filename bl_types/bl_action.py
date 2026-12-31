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


import copy
import logging
from contextlib import contextmanager

import bpy
import numpy as np
from bpy_extras import anim_utils
from deepdiff import Delta
from replication.protocol import ReplicatedDatablock

from .. import utils
from .bl_datablock import find_datablock, resolve_datablock_from_uuid
from .dump_anything import (Dumper, Loader, np_dump_collection,
                            np_load_collection, remove_items_from_dict)
from .unchanged import changes, holds, same

KEYFRAME = [
    'amplitude',
    'co',
    'back',
    'period',
    'handle_left',
    'handle_right',
    'easing',
    'handle_left_type',
    'handle_right_type',
    'type',
    'interpolation',
]

SELECTION = (
    'select_control_point',
    'select_left_handle',
    'select_right_handle',
)

# Interface state of a curve modifier.
MODIFIER_UI = ('active', 'is_valid')
# Not compared. Curve modifiers of old files have no name, and Blender gives
# them one, in the interface language, when they are loaded.
CURVE_IGNORE = ('name', 'group')

# Absent from the session snapshots (.db) saved before P5-04 (auto_smoothing)
# and P5-06 (the others). The period of the keyframes, before P5c-02.
CURVE_SETTINGS = ('auto_smoothing', 'extrapolation', 'mute')
DRIVER_IGNORE = ('name', 'is_fallback_used')

# Where what a driver reads may hang from, when it has no uuid of its own.
TREE_OWNERS = ("materials", "worlds", "lights", "textures", "linestyles")

# Drivers that could not be loaded yet: session_uid of the datablock to the
# datablock, its drivers by path and index, and which are already in the log.
_late_drivers = {}


def has_action(datablock):
    """ Check if the datablock datablock has actions
    """
    return (hasattr(datablock, 'animation_data')
            and datablock.animation_data
            and datablock.animation_data.action)


@contextmanager
def action_aside(datablock):
    """Blender removes the curves of what is deleted, such as a node or a strip,
    from the Action. The Action is another datablock and is not loaded after
    this, so it is kept."""
    data = datablock.animation_data
    action = data.action if data else None
    if action:
        slot = data.action_slot
        data.action = None
    try:
        yield
    finally:
        if action:
            data.action = action
            data.action_slot = slot


def has_driver(datablock):
    """ Check if the datablock datablock is driven
    """
    return (hasattr(datablock, 'animation_data')
            and datablock.animation_data
            and datablock.animation_data.drivers)


def dump_driver(driver):
    dumper = Dumper()
    dumper.depth = 6
    data = dumper.dump(driver)
    data['modifiers'] = dump_fcurve_modifiers(driver)
    for variable in driver.driver.variables:
        targets = data['driver']['variables'][variable.name]['targets']
        for index, target in enumerate(variable.targets):
            owner, part = _target_owner(target.id)
            uuid = getattr(owner, 'uuid', None)
            if uuid:
                # Its name may be another one on the Client.
                del targets[index]['id']
                targets[index]['id_uuid'] = uuid
                targets[index]['id_part'] = part

    return data


def _target_owner(datablock) -> tuple:
    """The datablock itself, or for one without uuid, the one that has it and in
    which property."""
    if isinstance(datablock, bpy.types.Key):
        return datablock.user, 'shape_keys'
    if (isinstance(datablock, bpy.types.NodeTree)
            and datablock.is_embedded_data):
        for name in TREE_OWNERS:
            for owner in getattr(bpy.data, name):
                if owner.node_tree == datablock:
                    return owner, 'node_tree'
    return datablock, None


def _find_target(data: dict):
    """What a driver reads. None if it is yet to come."""
    if 'id_uuid' in data:
        owner = find_datablock(data['id_uuid'])
        return getattr(owner, data['id_part'], None) if data['id_part'] else owner
    return utils.resolve_from_id(data['id'], data['id_type'])


def _is_readable(datablock, data_path: str) -> bool:
    try:
        datablock.path_resolve(data_path)
    except ValueError:
        return False
    return True


def dump_fcurve_modifiers(fcurve) -> list:
    dumper = Dumper()
    # Deep enough for the control points of an Envelope.
    dumper.depth = 3
    dumper.exclude_filter = MODIFIER_UI
    return [dumper.dump(modifier) for modifier in fcurve.modifiers]


def load_fcurve_modifiers(modifiers_data: list, fcurve):
    """Rebuild the modifier stack of an action or driver curve.

    Goes before loading the keyframes: Blender works the handles out again
    whenever the modifiers change.
    """
    for modifier in list(fcurve.modifiers):
        fcurve.modifiers.remove(modifier)

    loader = Loader()
    loader.exclude_filter = ['blend_in', 'blend_out']
    # The size of a generator's coefficients depends on its order, and the end
    # of the range cannot go before its start.
    loader.order = ['mode', 'poly_order', 'frame_start', 'frame_end', '*']
    for data in modifiers_data:
        modifier = fcurve.modifiers.new(data['type'])
        loader.load(modifier, data)
        for point_data in data.get('control_points', {}).values():
            point = modifier.control_points.add(point_data['frame'])
            point.min = point_data['min']
            point.max = point_data['max']

        blend_in = data.get('blend_in', 0)
        blend_out = data.get('blend_out', 0)
        if blend_in or blend_out:
            # Blender trims both to the length of the range when they are
            # written, but not when the range is shortened afterwards.
            modifier.frame_end = max(
                data['frame_end'], data['frame_start'] + blend_in + blend_out)
            modifier.blend_in = blend_in
            modifier.blend_out = blend_out
            modifier.frame_end = data['frame_end']


def load_driver(target_datablock, src_driver) -> bool:
    """Create a driver. False, and nothing is created, if something that it
    reads is yet to come."""
    # Blender accepts a driver for a property that does not exist, and never
    # tries it again.
    target_datablock.path_resolve(src_driver['data_path'])

    found = {}
    for name, variable in src_driver['driver']['variables'].items():
        for index, target in variable['targets'].items():
            if target.get('id_uuid') or target.get('id'):
                used = found[name, index] = _find_target(target)
                # Blender stops trying a driver, for good, the first time that
                # it cannot read something.
                if used is None or (
                        variable['type'] == 'SINGLE_PROP'
                        and src_driver['driver'].get('is_valid')
                        and not _is_readable(used, target['data_path'])):
                    return False

    loader = Loader()
    drivers = target_datablock.animation_data.drivers
    src_driver_data = src_driver['driver']
    new_driver = drivers.new(src_driver['data_path'], index=src_driver['array_index'])

    # Settings
    new_driver.driver.type = src_driver_data['type']
    new_driver.driver.expression = src_driver_data['expression']
    loader.load(new_driver,  src_driver)

    # Variables
    for src_variable in src_driver_data['variables']:
        src_var_data = src_driver_data['variables'][src_variable]
        new_var = new_driver.driver.variables.new()
        new_var.name = src_var_data['name']
        new_var.type = src_var_data['type']

        for src_target in src_var_data['targets']:
            src_target_data = src_var_data['targets'][src_target]
            new_target = new_var.targets[src_target]
            if (src_variable, src_target) in found:
                if new_var.type == 'SINGLE_PROP':
                    # The other types only read objects.
                    new_target.id_type = src_target_data['id_type']
                new_target.id = found[src_variable, src_target]
            loader.load(new_target, src_target_data)

    modifiers_data = src_driver.get('modifiers', [])
    if isinstance(modifiers_data, dict):
        # Session snapshot (.db) saved before P5-04.
        modifiers_data = list(modifiers_data.values())
    load_fcurve_modifiers(modifiers_data, new_driver)

    # Fcurve
    new_fcurve = new_driver.keyframe_points
    for p in reversed(new_fcurve):
        new_fcurve.remove(p, fast=True)

    new_fcurve.add(len(src_driver['keyframe_points']))

    for index, src_point in enumerate(src_driver['keyframe_points']):
        new_point = new_fcurve[index]
        loader.load(new_point, src_driver['keyframe_points'][src_point])
    return True


def dump_fcurve(fcurve: bpy.types.FCurve, use_numpy: bool = True) -> dict:
    """ Dump a sigle curve to a dict

        :arg fcurve: fcurve to dump
        :type fcurve: bpy.types.FCurve
        :arg use_numpy: use numpy to eccelerate dump
        :type use_numpy: bool
        :return: dict
    """
    fcurve_data = {
        "data_path": fcurve.data_path,
        "dumped_array_index": fcurve.array_index,
        "auto_smoothing": fcurve.auto_smoothing,
        "extrapolation": fcurve.extrapolation,
        "mute": fcurve.mute,
        "use_numpy": use_numpy
    }

    # The FCurveGroup is what nests a curve under its bone in the Dope Sheet.
    # Dropping it made every replicated curve land directly under the Action,
    # so the viewer's bone channel looked empty while its curves sat one level
    # up - and the pose overlay, which does pass a group, filed its own curves
    # under the bone, splitting one bone's channels across two levels.
    if fcurve.group is not None:
        fcurve_data["group"] = fcurve.group.name

    if use_numpy:
        points = fcurve.keyframe_points
        fcurve_data['keyframes_count'] = len(fcurve.keyframe_points)
        fcurve_data['keyframe_points'] = np_dump_collection(points, KEYFRAME)
    else:  # Legacy method
        dumper = Dumper()
        fcurve_data["keyframe_points"] = []

        for k in fcurve.keyframe_points:
            fcurve_data["keyframe_points"].append(
                dumper.dump(k)
            )

    if fcurve.modifiers:
        fcurve_data['modifiers'] = dump_fcurve_modifiers(fcurve)

    return fcurve_data


def drop_stale_curves(fcurves, dumped_fcurves: list):
    """Remove the curves that the dump does not carry.

    The dump is the whole truth. load_fcurve only clears the points of curves
    that appear in the dump, so a curve the pose overlay had to invent -
    location and scale when the Host only keyed rotation - would survive the
    reload. invalidate_overlays then drops the overlay bookkeeping without
    restoring, orphaning that temporary keyframe in the viewer's action, which
    reads exactly as a keyframe the viewer had confirmed.
    """
    dumped_keys = {(fc["data_path"], fc["dumped_array_index"])
                   for fc in dumped_fcurves}
    for curve in list(fcurves):
        if (curve.data_path, curve.array_index) not in dumped_keys:
            fcurves.remove(curve)


@contextmanager
def keeping_selection(points):
    """Blender selects every keyframe it creates. Selected, after loading, are
    only those at the frames where they were."""
    count = len(points)
    frames = np.empty(count * 2, dtype=np.float32)
    points.foreach_get('co', frames)
    frames = np.round(frames[::2], 2)
    selected = {}
    for part in SELECTION:
        flags = np.empty(count, dtype=bool)
        points.foreach_get(part, flags)
        selected[part] = frames[flags]
    yield
    count = len(points)
    frames = np.empty(count * 2, dtype=np.float32)
    points.foreach_get('co', frames)
    frames = np.round(frames[::2], 2)
    for part, before in selected.items():
        points.foreach_set(part, np.isin(frames, before))


def load_fcurve(fcurve_data, fcurve):
    """ Load a dumped fcurve, keeping what this instance has selected

        :arg fcurve_data: a dumped fcurve
        :type fcurve_data: dict
        :arg fcurve: fcurve to dump
        :type fcurve: bpy.types.FCurve
    """
    with keeping_selection(fcurve.keyframe_points):
        _load_fcurve(fcurve_data, fcurve)


def _load_fcurve(fcurve_data, fcurve):
    use_numpy = fcurve_data.get('use_numpy')
    keyframe_points = fcurve.keyframe_points

    for setting in CURVE_SETTINGS:
        if setting in fcurve_data:
            setattr(fcurve, setting, fcurve_data[setting])
    load_fcurve_modifiers(fcurve_data.get('modifiers', []), fcurve)

    # Remove all keyframe points
    for i in range(len(keyframe_points)):
        keyframe_points.remove(keyframe_points[0], fast=True)

    if use_numpy:
        keyframe_points.add(fcurve_data['keyframes_count'])
        points_data = fcurve_data["keyframe_points"]
        np_load_collection(
            points_data, keyframe_points,
            [name for name in KEYFRAME if name in points_data])

    else:
        # paste dumped keyframes
        for dumped_keyframe_point in fcurve_data["keyframe_points"]:
            if dumped_keyframe_point['type'] == '':
                dumped_keyframe_point['type'] = 'KEYFRAME'

            new_kf = keyframe_points.insert(
                dumped_keyframe_point["co"][0],
                dumped_keyframe_point["co"][1],
                options={'FAST', 'REPLACE'}
            )

            keycache = copy.copy(dumped_keyframe_point)
            keycache = remove_items_from_dict(
                keycache,
                ["co", "handle_left", "handle_right", 'type']
            )

            loader = Loader()
            loader.load(new_kf, keycache)

            new_kf.type = dumped_keyframe_point['type']
            new_kf.handle_left = [
                dumped_keyframe_point["handle_left"][0],
                dumped_keyframe_point["handle_left"][1]
            ]
            new_kf.handle_right = [
                dumped_keyframe_point["handle_right"][0],
                dumped_keyframe_point["handle_right"][1]
            ]

            fcurve.update()


def fcurve_holds(fcurve_data, fcurve) -> bool:
    """Whether the curve already is what load_fcurve would make of it."""
    ignore = CURVE_IGNORE + tuple(
        setting for setting in CURVE_SETTINGS if setting not in fcurve_data)
    if 'period' not in fcurve_data['keyframe_points']:
        ignore += ('period',)
    return holds(
        lambda: dump_fcurve(fcurve, use_numpy=fcurve_data.get('use_numpy')),
        fcurve_data, ignore)


def dump_animation_data(datablock):
    animation_data = {}
    if has_action(datablock):
        animation_data['action'] = datablock.animation_data.action.uuid
        # Blender 5 does not populate action_slot when an action is assigned,
        # so it can legitimately be None even with an action set. Reading
        # .identifier unconditionally raised AttributeError here; it propagated
        # out of SessionListenTimer.execute and Timer.main turned it into a
        # session.disconnect, so the session died the second it started.
        # load_animation_data reads a missing slot as "leave action_slot unset".
        action_slot = datablock.animation_data.action_slot
        if action_slot is not None:
            animation_data['action_slot'] = action_slot.identifier
    if has_driver(datablock):
        animation_data['drivers'] = []
        for driver in datablock.animation_data.drivers:
            animation_data['drivers'].append(dump_driver(driver))

    return animation_data


def load_drivers(drivers_data, datablock):
    """Leave the datablock with these drivers, creating only those that differ."""
    drivers = datablock.animation_data.drivers
    incoming = {
        (data['data_path'], data['array_index']): data for data in drivers_data}
    kept = set()
    for driver in list(drivers):
        key = (driver.data_path, driver.array_index)
        # is_valid is compared on purpose: a driver that Blender gave up on
        # only works again once it is created anew.
        if (key in incoming and key not in kept
                and same(dump_driver(driver), incoming[key], DRIVER_IGNORE)):
            kept.add(key)
        else:
            drivers.remove(driver)

    late = {key: data for key, data in incoming.items()
            if key not in kept and _why_not_loaded(datablock, data)}
    if late:
        _late_drivers[datablock.session_uid] = datablock, late, set()


def _why_not_loaded(datablock, data) -> str:
    """Try to load a driver. Empty if it could be loaded."""
    try:
        if load_driver(datablock, data):
            return ""
        return "what it reads has not arrived"
    except (AttributeError, KeyError, RuntimeError, TypeError, ValueError) as e:
        # It drives something that is yet to come, such as the input of a node
        # group.
        drivers = datablock.animation_data.drivers
        driver = drivers.find(data['data_path'], index=data['array_index'])
        if driver:
            drivers.remove(driver)
        return repr(e)


def load_late_drivers():
    """Load the drivers that were waiting for something else to be loaded. Called
    after loading what the session brought."""
    for uid, (datablock, late, told) in list(_late_drivers.items()):
        try:
            for key, data in list(late.items()):
                reason = _why_not_loaded(datablock, data)
                if not reason:
                    del late[key]
                elif key not in told:
                    told.add(key)
                    logging.warning(
                        f"Driver of '{datablock.name}', {key[0]}[{key[1]}], "
                        f"not loaded: {reason}")
        except ReferenceError:
            late.clear()
        if not late:
            del _late_drivers[uid]


def load_animation_data(animation_data, datablock):
    _late_drivers.pop(datablock.session_uid, None)
    # Load animation data
    if animation_data:
        if datablock.animation_data is None:
            datablock.animation_data_create()

        load_drivers(animation_data.get('drivers', []), datablock)

        action = animation_data.get('action')
        if action:
            action = resolve_datablock_from_uuid(action, bpy.data.actions)
            if datablock.animation_data.action != action:
                datablock.animation_data.action = action
            # Blender 5 does not populate action_slot when the action is
            # assigned, so it has to be set explicitly. The slot can still be
            # legitimately absent, or target an incompatible id-type, and
            # raising here aborts the whole apply: the datablock is then left
            # unlinked from an action whose slots were already rebuilt, which
            # is how an armature ends up showing no keyframes at all.
            slot_id = animation_data.get('action_slot')
            slot = action.slots.get(slot_id) if slot_id else None
            if slot is None and len(action.slots) == 1:
                # The dumped identifier did not survive the rebuild, but with a
                # single slot there is no ambiguity about which one to use.
                # Leaving action_slot unset is what makes an armature keep its
                # action yet display no keyframes at all.
                slot = action.slots[0]
            if slot is None:
                logging.warning(
                    f"Action slot '{slot_id}' missing on '{action.name}', "
                    f"leaving action_slot unset")
            elif datablock.animation_data.action_slot != slot:
                try:
                    datablock.animation_data.action_slot = slot
                except (RuntimeError, TypeError) as e:
                    logging.warning(
                        f"Cannot assign action slot '{slot_id}' of "
                        f"'{action.name}' to "
                        f"'{getattr(datablock, 'name', datablock)}': {e!r}")
        elif datablock.animation_data.action:
            datablock.animation_data.action = None

        # The caller may have written values of the Host's frame over animated
        # or driven properties: have Blender work out the ones of this frame.
        datablock.update_tag(refresh={'TIME'})

    # Remove existing animation data if there is not more to load
    elif hasattr(datablock, 'animation_data') and datablock.animation_data:
        datablock.animation_data_clear()


def resolve_animation_dependencies(datablock):
    if has_action(datablock):
        return [datablock.animation_data.action]
    else:
        return []


def fcurve_group_kwargs(dumped_fcurve: dict) -> dict:
    """Keyword filing a new curve under the group the dump recorded.

    Naming a group that does not exist yet is safe: Blender creates it (probed
    on 5.2.2, where a missing group_name is accepted and materialises the
    ActionGroup). An empty dict when the dump carries no group, so a genuinely
    ungrouped curve stays ungrouped instead of being filed under None.
    """
    group = dumped_fcurve.get("group")
    if not group:
        return {}
    return {"group_name": group}


def apply_fcurve_group(fcurve, groups, group_name):
    """Move an existing curve into the group the dump says it belongs to.

    Needed for curves created by an earlier build, before the group was dumped:
    fcurves.find() returns them as-is, sitting directly under the Action, so
    recreating is not an option and the group has to be assigned afterwards.
    """
    if not group_name:
        return
    if getattr(fcurve.group, "name", None) == group_name:
        return
    group = groups.get(group_name)
    if group is None:
        group = groups.new(group_name)
    fcurve.group = group


def iter_action_fcurves(action):
    """Every F-Curve of an action, whatever slot holds it."""
    for slot in action.slots:
        channelbag = anim_utils.action_get_channelbag_for_slot(action, slot)
        if channelbag is not None:
            yield from channelbag.fcurves


def animated_paths(datablock) -> frozenset:
    """Data paths of the properties that its Action, its NLA tracks or its
    drivers write."""
    data = getattr(datablock, 'animation_data', None)
    if not data:
        return frozenset()
    used = [(data.action, data.action_slot)] if data.action else []
    used.extend((strip.action, strip.action_slot) for track in data.nla_tracks
                for strip in track.strips if strip.action)
    paths = {driver.data_path for driver in data.drivers}
    for action, slot in used:
        channelbag = slot and anim_utils.action_get_channelbag_for_slot(
            action, slot)
        if channelbag:
            paths.update(curve.data_path for curve in channelbag.fcurves)
    return frozenset(paths)


def count_action_curves(action):
    """Total number of F-Curves an action currently holds.

    The curves live in one channelbag per slot. A slot without a channelbag
    simply contributes nothing.
    """
    return sum(1 for _ in iter_action_fcurves(action))


def count_action_keyframes(action):
    """Total number of keyframe points an action currently holds.

    Used to detect a reload that silently loses data: counting curves alone is
    not enough, because a partial payload can rebuild every curve while
    carrying fewer points than the action already had.
    """
    return sum(len(fcurve.keyframe_points)
               for fcurve in iter_action_fcurves(action))


class BlAction(ReplicatedDatablock):
    use_delta = True

    bl_id = "actions"
    bl_class = bpy.types.Action
    bl_icon = 'ACTION_TWEAK'
    bl_reload_parent = False

    @staticmethod
    def construct(data: dict) -> object:
        return bpy.data.actions.new(data["name"])

    @staticmethod
    def load(data: dict, datablock: object):
        # A payload without slots does not say what the action holds, so it is
        # not a reason to erase what is here. One whose slots have no curve
        # does: the Host has deleted all the keyframes.
        incoming_slots = data.get('slots') or {}
        incoming_curves = sum(
            len(slot.get('fcurves') or []) for slot in incoming_slots.values())

        if not incoming_slots:
            local_curves = count_action_curves(datablock)
            if local_curves:
                logging.warning(
                    f"Action '{getattr(datablock, 'name', datablock)}' received "
                    f"no slots but already holds {local_curves} curves; keeping "
                    f"the existing keyframes instead of wiping them")
                return

        # Counted so a reload that silently loses data says so. The guard above
        # only catches a payload carrying no slots at all; any other one still
        # wipes whatever it does not carry, and the viewer then sees every
        # keyframe vanish.
        keys_before = count_action_keyframes(datablock)

        # Load slots
        # Reuse the slots that already exist instead of removing them all and
        # rebuilding. Tearing them down left the armature with no evaluable
        # animation between the removal and the rebuild, and because this runs
        # on every apply the bone visibly froze. Reuse also keeps the channelbag
        # alive, so a pose overlay holding fcurve wrappers is not invalidated.
        #
        # Slots are matched on (target_id_type, name_display): the identifier
        # cannot be used because slots.new() mints a fresh one, so an identifier
        # never survives a round trip.
        available = {}
        for existing in datablock.slots:
            available.setdefault(
                (existing.target_id_type, existing.name_display),
                []).append(existing)

        for slot in incoming_slots.values():
            bucket = available.get((slot['target_id_type'], slot['name_display']))
            new_slot = bucket.pop() if bucket else datablock.slots.new(
                slot['target_id_type'], slot['name_display'])

            channelbag = anim_utils.action_ensure_channelbag_for_slot(datablock, new_slot)
            for dumped_fcurve in slot["fcurves"]:
                dumped_data_path = dumped_fcurve["data_path"]
                dumped_array_index = dumped_fcurve["dumped_array_index"]

                # create fcurve if needed
                fcurve = channelbag.fcurves.find(
                    dumped_data_path,
                    index=dumped_array_index
                )
                if fcurve is None:
                    fcurve = channelbag.fcurves.new(
                        dumped_data_path,
                        index=dumped_array_index,
                        **fcurve_group_kwargs(dumped_fcurve),
                    )
                else:
                    apply_fcurve_group(
                        fcurve, channelbag.groups,
                        dumped_fcurve.get("group"))
                if not fcurve_holds(dumped_fcurve, fcurve):
                    load_fcurve(dumped_fcurve, fcurve)

            drop_stale_curves(channelbag.fcurves, slot["fcurves"])

        # Drop only the slots the incoming data no longer carries. Skipped when
        # the payload holds no slot information at all, so such a payload
        # cannot wipe the action's slots as a side effect.
        if incoming_slots:
            for bucket in available.values():
                for stale in bucket:
                    datablock.slots.remove(stale)

        keys_after = count_action_keyframes(datablock)
        if keys_after < keys_before:
            logging.warning(
                f"Action '{getattr(datablock, 'name', datablock)}' lost "
                f"keyframes on reload: {keys_before} -> {keys_after} "
                f"(payload carried {incoming_curves} curve(s))")

        id_root = data.get('id_root')

        if id_root:
            datablock.id_root = id_root

    @staticmethod
    def dump(datablock: object) -> dict:
        dumper = Dumper()
        dumper.exclude_filter = [
            'name_full',
            'original',
            'use_fake_user',
            'user',
            'is_library_indirect',
            'select_control_point',
            'select_right_handle',
            'select_left_handle',
            'uuid',
            'users',
            'session_uid'
        ]
        dumper.depth = 1
        data = dumper.dump(datablock)


        dumper.depth = 1
        dumper.include_filter = [
            'name_display',
            'target_id_type',
            'identifier'
        ]
        dumper.depth = 2
        data['slots'] = dumper.dump(datablock.slots)
        
        for slot in datablock.slots:
            channelbag = anim_utils.action_get_channelbag_for_slot(datablock, slot)
            data['slots'][slot.identifier]["fcurves"] = []
            if channelbag is None:
                # A slot without a channelbag holds no curve. Reading
                # .fcurves on None raised AttributeError, which escaped the
                # timer and disconnected the whole session.
                logging.warning(
                    f"Action '{datablock.name}' slot '{slot.identifier}' "
                    f"has no channelbag; dumping it empty")
                continue
            for fcurve in channelbag.fcurves:
                data['slots'][slot.identifier]["fcurves"].append(dump_fcurve(fcurve, use_numpy=True))
        return data

    @staticmethod
    def compute_delta(last_data: dict, current_data: dict) -> Delta:
        return changes(last_data, current_data)

    @staticmethod
    def resolve(data: dict) -> object:
        uuid = data.get('uuid')
        return resolve_datablock_from_uuid(uuid, bpy.data.actions)

    @staticmethod
    def resolve_deps(datablock: object) -> [object]:
        return []


_type = bpy.types.Action
_class = BlAction
