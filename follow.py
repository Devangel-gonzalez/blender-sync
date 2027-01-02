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


"""What a Client follows of the Host, and what it decides for itself.

The Host always publishes everything. A Client applies it all when a scene
arrives, and remembers how each group was left. If it finds something else
later, its user changed it: that group is no longer followed, and nothing the
Host does touches it until the user asks to follow it again (D-70, D-73).
"""

import logging
from ast import literal_eval
from functools import lru_cache

import bpy
from replication.constants import STATE_ACTIVE
from replication.interface import session

from . import live_sync
from .bl_types.bl_action import animated_paths
from .bl_types.bl_datablock import resolve_datablock_from_uuid

# How each group was left after applying what the Host sent, by the uuid of the
# scene and the name of its switch.
_applied = {}
# In the Host, the settings of each scene when they were last looked at.
_watched = {}


def start():
    """Forget the last session: everything is followed as from the factory."""
    _applied.clear()
    _watched.clear()
    props = bpy.context.window_manager.session
    for switch in GROUPS:
        setattr(props, switch, props.bl_rna.properties[switch].default)


# --- Settings of a scene -----------------------------------------------------

# In the order they have to be loaded: which looks there are depends on the
# view transform, and which transforms, on the display.
SETTINGS = ('render', 'display_settings', 'view_settings', 'eevee',
            'eevee.ray_tracing_options', 'display', 'display.shading',
            'grease_pencil_settings', 'cycles', 'cycles_curves')
FIRST = ('engine', 'view_transform', 'light')
CURVES = ('view_settings.curve_mapping', 'render.motion_blur_shutter_curve')
FRAME_RATE = ('render.fps', 'render.fps_base')

# What belongs to each computer, or to the file where a render is saved (D-72)
OWN = {
    'render.threads', 'render.threads_mode', 'render.use_persistent_data',
    'render.use_texture_cache', 'render.use_auto_generate_texture_cache',
    'render.compositor_device', 'render.compositor_denoise_device',
    'render.use_lock_interface', 'render.filepath', 'render.save_output',
    'render.use_overwrite', 'render.use_placeholder',
    'render.use_file_extension', 'render.use_render_cache',
    'render.metadata_input',
    'cycles.name', 'cycles.device', 'cycles.preview_pause',
    'cycles.use_auto_tile', 'cycles.tile_size', 'cycles.denoising_use_gpu',
    'cycles.preview_denoising_use_gpu', 'cycles_curves.name',
    # It follows from the temperature and the tint
    'view_settings.white_balance_whitepoint',
    # Blender leaves it in the scene without a valid value
    'display.shading.wireframe_color_type',
}
OWN_PREFIXES = ('render.use_stamp', 'render.stamp_', 'cycles.debug_',
                'render.use_border', 'render.border_',
                'render.use_crop_to_border')
# It makes the 3D view of each computer lighter, so it only comes once
SIMPLIFY = ('render.use_simplify', 'render.simplify_')


def resolve_path(scene, path):
    """The owner of a setting, None if this Blender does not have it."""
    for name in path.split('.'):
        scene = getattr(scene, name, None)
    return scene


@lru_cache(maxsize=None)
def setting_names(rna_type, path) -> tuple:
    """(path, name, size) of the settings of a struct: what this Blender has,
    instead of a list that grows old."""
    properties = sorted(
        (prop for prop in rna_type.bl_rna.properties
         if not prop.is_readonly and prop.type not in {'POINTER', 'COLLECTION'}),
        key=lambda prop: prop.identifier not in FIRST)
    return tuple(
        (f'{path}.{prop.identifier}', prop.identifier,
         prop.array_length if getattr(prop, 'is_array', False) else 0)
        for prop in properties
        if f'{path}.{prop.identifier}' not in OWN
        and not f'{path}.{prop.identifier}'.startswith(OWN_PREFIXES))


def iter_settings(scene):
    for path in SETTINGS:
        owner = resolve_path(scene, path)
        if owner is not None:
            for setting in setting_names(type(owner), path):
                yield owner, *setting


def dump_settings(scene) -> dict:
    """Every setting that travels, by its path.

    Not what an animation or a driver moves, which each computer works out. The
    components of a vector go apart: the order of a list is not taken into
    account when looking for what has changed."""
    settings, animated = {}, animated_paths(scene)
    for owner, path, name, size in iter_settings(scene):
        if path in animated:
            continue
        value = getattr(owner, name)
        if size:
            settings.update((f'{path}[{index}]', component)
                            for index, component in enumerate(value))
        else:
            settings[path] = value
    for path in CURVES:
        mapping = resolve_path(scene, path)
        if mapping is not None:
            settings[path] = repr(read_curves(mapping))
    return settings


def is_render_setting(path) -> bool:
    return path not in FRAME_RATE and not path.startswith(SIMPLIFY)


def load_settings(data, scene, wanted):
    """Load the received settings whose path is wanted. Only what is not so
    yet: Blender draws the 3D views again for each one that is set."""
    for owner, path, name, size in iter_settings(scene):
        if not wanted(path):
            continue
        if size:
            paths = [f'{path}[{index}]' for index in range(size)]
            if any(component not in data for component in paths):
                continue
            value, current = [data[p] for p in paths], list(getattr(owner, name))
        elif path in data:
            value, current = data[path], getattr(owner, name)
        else:
            continue
        if value != current:
            try:
                setattr(owner, name, value)
            except (AttributeError, TypeError, ValueError) as e:
                # Such as the denoiser of a card that this computer lacks
                logging.info(f"Setting {path} not available here: {e}")
    for path in CURVES:
        mapping = resolve_path(scene, path)
        if mapping is not None and path in data and wanted(path):
            load_curves(mapping, literal_eval(data[path]))


CURVE_LIMITS = ('use_clip', 'clip_min_x', 'clip_min_y', 'clip_max_x',
                'clip_max_y', 'extend', 'tone', 'black_level', 'white_level')


def read_curves(mapping) -> tuple:
    return (
        tuple(value if isinstance(value, (bool, float, str)) else tuple(value)
              for value in (getattr(mapping, name) for name in CURVE_LIMITS)),
        tuple(tuple((*point.location, point.handle_type)
                    for point in curve.points) for curve in mapping.curves))


def load_curves(mapping, data):
    if read_curves(mapping) == data:
        return
    limits, curves = data
    for name, value in zip(CURVE_LIMITS, limits):
        setattr(mapping, name, value)
    for curve, points in zip(mapping.curves, curves):
        while len(curve.points) > len(points):
            curve.points.remove(curve.points[-1])
        while len(curve.points) < len(points):
            curve.points.new(1.0, 1.0)
        for point, (x, y, handle) in zip(curve.points, points):
            point.location, point.handle_type = (x, y), handle
    mapping.update()


# --- What is followed --------------------------------------------------------

def read_settings(wanted):
    return lambda scene: {path: value for path, value
                          in dump_settings(scene).items() if wanted(path)}


def read_range(scene):
    return scene.frame_start, scene.frame_end, scene.frame_step


def load_range(data, scene):
    # The start pushes the end forward, so the end goes after it
    for name in ('frame_start', 'frame_end', 'frame_step'):
        if getattr(scene, name) != data[name]:
            setattr(scene, name, data[name])


def read_camera(scene):
    """None while the markers decide it: that is no choice of anybody."""
    if bound_markers(scene):
        return None
    return scene.camera.session_uid if scene.camera else 0


def load_camera(data, scene):
    if bound_markers(scene):
        show_marker_camera(scene)
    elif 'camera' in data:
        camera = resolve_datablock_from_uuid(data['camera'], bpy.data.objects)
        if camera or not data['camera']:
            scene.camera = camera


# Switch in the session properties: how to read a group, and how to load it
GROUPS = {
    'follow_frame_range': (read_range, load_range),
    'follow_frame_rate': (
        read_settings(FRAME_RATE.__contains__),
        lambda data, scene: load_settings(
            data['settings'], scene, FRAME_RATE.__contains__)),
    'follow_render_settings': (
        read_settings(is_render_setting),
        lambda data, scene: load_settings(
            data['settings'], scene, is_render_setting)),
    'follow_active_camera': (read_camera, load_camera),
}


def is_followed(switch, scene) -> bool:
    """Whether a group still has to be as in the Host. It is not any more from
    the moment that the user of this Client changes it."""
    props = bpy.context.window_manager.session
    before = _applied.get(scene.uuid, {}).get(switch)
    if getattr(props, switch) and before is not None \
            and GROUPS[switch][0](scene) not in (before, None):
        setattr(props, switch, False)
    return getattr(props, switch)


def load(data, scene) -> list:
    """Load what this computer follows, and everything the first time.

    Returns the switches of what was loaded, for remember()."""
    first = live_sync.is_host() or scene.uuid not in _applied
    loaded = [switch for switch in GROUPS
              if first or is_followed(switch, scene)]
    for switch in loaded:
        GROUPS[switch][1](data, scene)
    if first:
        load_settings(data['settings'], scene,
                      lambda path: path.startswith(SIMPLIFY))
    if 'follow_active_camera' not in loaded:
        show_marker_camera(scene)
    return loaded


def remember(scene, switches):
    """This is how the Host has it, as far as this Blender allows."""
    if not live_sync.is_host():
        _applied.setdefault(scene.uuid, {}).update(
            (switch, GROUPS[switch][0](scene)) for switch in switches)


def take(props, switch):
    """The user asks to follow a group again: as the Host has it now."""
    if not getattr(props, switch) or live_sync.is_host() \
            or not session or session.state != STATE_ACTIVE:
        return
    for scene in bpy.data.scenes:
        node = session.repository.graph.get(scene.uuid)
        if scene.uuid in _applied and node and node.data:
            GROUPS[switch][1](node.data, scene)
            remember(scene, [switch])


def update() -> bool:
    """Look at the scene that is shown, every so often. In a Client, for what
    its user changed. In the Host, whether there are settings to publish:
    Blender does not report those of Cycles if a script changes them."""
    scene = bpy.context.scene
    if live_sync.is_host():
        now = dump_settings(scene)
        before = _watched.get(scene.uuid)
        _watched[scene.uuid] = now
        return before not in (now, None)
    for switch in GROUPS:
        if scene.uuid in _applied:
            is_followed(switch, scene)
    return False


# --- Cameras bound to markers ------------------------------------------------

def bound_markers(scene) -> list:
    """The markers that decide the active camera. Blender skips those whose
    camera is not rendered."""
    return [marker for marker in scene.timeline_markers
            if marker.camera and not marker.camera.hide_render]


def show_marker_camera(scene):
    """The camera of the last marker passed or, before the first one, its own.
    Blender only does it when the frame changes."""
    markers = bound_markers(scene)
    if not markers:
        return
    passed = [marker for marker in markers
              if marker.frame <= scene.frame_current]
    marker = (max(passed, key=lambda marker: marker.frame) if passed
              else min(markers, key=lambda marker: marker.frame))
    if scene.camera != marker.camera:
        scene.camera = marker.camera
