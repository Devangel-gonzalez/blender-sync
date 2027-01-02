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

"""Phase 5d, what the Client follows. Run it from the root of the repository:

    blender --background --factory-startup --python tests/test_fase5d.py

P5d-01: the range, the frame rate, the render settings and the active camera
are those of the Host until the Client changes them; what the Client chose
stays whatever the Host does; the markers with a camera rule in each computer.

Look for the final `RESULT: PASS` line.
"""

import contextlib
import pickle
import shutil
import sys
import tempfile
import traceback
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ADDON_SRC = Path(__file__).resolve().parent.parent
PACKAGE_NAME = "multi_user"

_failures = []
_checks = 0


def check(condition, label):
    global _checks
    _checks += 1
    if condition:
        print(f"  ok   - {label}")
    else:
        print(f"  FAIL - {label}")
        _failures.append(label)


def section(title):
    print(f"\n=== {title} ===")


def bootstrap():
    workdir = Path(tempfile.mkdtemp(prefix="mu_f5d_"))
    package_dir = workdir / PACKAGE_NAME
    shutil.copytree(
        ADDON_SRC, package_dir,
        ignore=shutil.ignore_patterns(".git", "__pycache__", "tests", "docs"),
    )
    for wheel in sorted((package_dir / "wheels").glob("*.whl")):
        sys.path.insert(0, str(wheel))
    sys.path.insert(0, str(workdir))
    return workdir


class Pair:
    """A scene of the Host and the one of a Client, in the same Blender."""

    def __init__(self, bpy):
        from multi_user import follow
        from multi_user.bl_types.bl_scene import BlScene
        self.bpy, self.follow, self.BlScene = bpy, follow, BlScene
        for name in ("scenes", "objects", "cameras", "actions"):
            collection = getattr(bpy.data, name)
            for datablock in list(collection)[name == "scenes":]:
                collection.remove(datablock)
        self.host = bpy.context.scene
        self.host.name, self.host.uuid = "Host", "de-antes"
        self.client = bpy.data.scenes.new("Cliente")
        self.client.uuid = "escena"
        self.node = SimpleNamespace(data=None, instance=self.client)
        self.props = bpy.context.window_manager.session
        with self.as_client():
            follow.start()

    @contextlib.contextmanager
    def as_client(self):
        from replication.constants import STATE_ACTIVE
        session = SimpleNamespace(
            state=STATE_ACTIVE,
            repository=SimpleNamespace(graph={"escena": self.node}))
        with mock.patch.object(self.follow.live_sync, "is_host",
                               lambda: False), \
                mock.patch.object(self.follow, "session", session):
            yield

    def send(self):
        """What the Host has now gets to the Client, as a delta if it can."""
        data = pickle.loads(pickle.dumps(self.BlScene.dump(self.host)))
        data.update(uuid="escena", name="Cliente")
        if self.node.data is not None:
            delta = self.BlScene.compute_delta(self.node.data, data)
            data = pickle.loads(pickle.dumps(self.node.data)) + delta
        self.node.data = data
        with self.as_client():
            self.BlScene.load(data, self.client)

    def camera(self, name):
        camera = self.bpy.data.objects.new(
            name, self.bpy.data.cameras.new(name))
        camera.uuid = name
        self.host.collection.objects.link(camera)
        return camera

    def turn_on(self, switch):
        with self.as_client():
            setattr(self.props, switch, True)

    def look(self):
        """What the timer does in a Client."""
        with self.as_client(), self.bpy.context.temp_override(
                scene=self.client):
            self.follow.update()


def other_value(prop, current):
    """A valid value of a property which is not the current one."""
    if prop.type == 'BOOLEAN':
        return [not value for value in current] if prop.is_array \
            else not current
    if prop.type in {'INT', 'FLOAT'}:
        low, high = prop.soft_min, prop.soft_max
        middle = (type(low))((low + min(high, low + 10)) / 2)
        value = middle if current != middle else high
        return [value] * prop.array_length if prop.is_array else value
    if prop.type == 'ENUM':
        return next((item.identifier for item in prop.enum_items
                     if item.identifier != current), current)
    return current


def change_all(follow, scene) -> set:
    """Change as many settings as possible. The paths that did change."""
    before = follow.dump_settings(scene)
    for owner, path, name, size in list(follow.iter_settings(scene)):
        if path in ('render.engine', *follow.FRAME_RATE):
            continue
        value = getattr(owner, name)
        value = list(value) if size else value
        try:
            setattr(owner, name,
                    other_value(owner.bl_rna.properties[name], value))
        except (TypeError, ValueError):
            pass  # A list that depends on something else
    now = follow.dump_settings(scene)
    return {path for path in now if now[path] != before.get(path)}


def all_settings(bpy):
    section("Los ajustes de render: todos los de este Blender (AC 05, 23, 24)")
    pair = Pair(bpy)
    follow, host, client = pair.follow, pair.host, pair.client
    paths = set(follow.dump_settings(host))
    for path in ('eevee.use_raytracing', 'eevee.use_fast_gi',
                 'eevee.ray_tracing_options.trace_max_roughness',
                 'cycles.preview_samples', 'cycles.use_light_tree',
                 'view_settings.use_white_balance', 'view_settings.exposure',
                 'display_settings.display_device', 'render.resolution_x',
                 'render.film_transparent', 'render.use_motion_blur',
                 'display.shading.light'):
        check(path in paths, f"viaja {path}")
    own = [path for path in paths if path.split('.')[-1] in {
        'device', 'threads', 'threads_mode', 'tile_size', 'use_auto_tile',
        'filepath', 'use_persistent_data', 'use_border', 'border_min_x',
        'use_crop_to_border', 'use_stamp', 'stamp_note_text',
        'use_overwrite'}]
    check(not own, f"no viaja lo de cada ordenador: {own}")

    pair.send()
    changed = change_all(follow, host)
    check(len(changed) > 200, f"cambiados {len(changed)} ajustes en el Host")
    pair.send()
    got, sent = follow.dump_settings(client), follow.dump_settings(host)
    wrong = {path: (sent[path], got.get(path)) for path in sent
             if follow.is_render_setting(path) and got.get(path) != sent[path]}
    check(not wrong, f"el Cliente los tiene todos igual: {wrong}")
    check(pair.props.follow_render_settings, "y los sigue")

    host.render.engine = 'CYCLES'
    host.eevee.taa_render_samples = 17
    pair.send()
    check(client.render.engine == 'CYCLES'
          and client.eevee.taa_render_samples == 17,
          "los de EEVEE viajan aunque el motor sea Cycles")


def order_of_a_list(bpy):
    section("Un color con los mismos números en otro orden también llega")
    pair = Pair(bpy)
    shading = pair.host.display.shading
    shading.single_color = (1, 0, 0)
    pair.send()
    shading.single_color = (0, 1, 0)
    pair.send()
    check(tuple(pair.client.display.shading.single_color) == (0, 1, 0),
          "el color del Host")


def curves(bpy):
    section("Las curvas de color y del desenfoque (AC 23)")
    pair = Pair(bpy)
    view = pair.host.view_settings
    pair.send()
    view.use_curve_mapping = True
    curve = view.curve_mapping.curves[3]
    curve.points.new(.3, .6)
    curve.points.new(.6, .7)
    curve.points[1].handle_type = 'VECTOR'
    view.curve_mapping.update()
    blur = pair.host.render.motion_blur_shutter_curve
    blur.curves[0].points[0].location = (0, .25)
    blur.update()
    pair.send()
    read = pair.follow.read_curves
    check(read(pair.client.view_settings.curve_mapping)
          == read(view.curve_mapping), "con sus puntos y sus asas")
    check(read(pair.client.render.motion_blur_shutter_curve) == read(blur),
          "la del desenfoque")
    curve.points.remove(curve.points[1])
    view.curve_mapping.update()
    pair.send()
    check(read(pair.client.view_settings.curve_mapping)
          == read(view.curve_mapping), "y al quitar un punto")
    check(pair.props.follow_render_settings, "sin dejar de seguirlos")
    pair.client.view_settings.curve_mapping.curves[3].points[0].location = (
        0, .2)
    pair.look()
    check(not pair.props.follow_render_settings,
          "cambiar una curva en el Cliente apaga el interruptor")


def only_once(bpy):
    section("Simplificar llega una vez y la región, nunca (AC 25, 36)")
    pair = Pair(bpy)
    host, client = pair.host.render, pair.client.render
    host.use_simplify, host.simplify_subdivision = True, 2
    host.use_border = host.use_crop_to_border = True
    host.border_max_x = .5
    pair.send()
    check(client.use_simplify and client.simplify_subdivision == 2,
          "al entrar, Simplificar es el del Host")
    check(not client.use_border and not client.use_crop_to_border
          and client.border_max_x == 1, "y no hay región")
    client.use_simplify = False
    client.use_border, client.border_min_y = True, .25
    pair.look()
    host.simplify_subdivision, host.border_max_x = 3, .7
    host.resolution_x = 640
    pair.send()
    check(not client.use_simplify and client.simplify_subdivision == 2,
          "después es del Cliente")
    check(client.use_border and client.border_min_y == .25
          and client.border_max_x == 1, "la región que dibujó, también")
    check(client.resolution_x == 640 and pair.props.follow_render_settings,
          "y sigue lo demás")


def until_it_changes(bpy):
    section("Se sigue hasta que el Cliente lo cambia (AC 01 a 03, 06, 19)")
    cases = (
        ('follow_frame_range', lambda scene: scene, 'frame_start', 5, 9, 7),
        ('follow_frame_range', lambda scene: scene, 'frame_end', 90, 80, 70),
        ('follow_frame_range', lambda scene: scene, 'frame_step', 2, 3, 4),
        ('follow_frame_rate', lambda scene: scene.render, 'fps', 30, 12, 50),
        ('follow_render_settings', lambda scene: scene.render,
         'resolution_x', 640, 320, 800),
        ('follow_render_settings', lambda scene: scene.cycles,
         'samples', 11, 12, 13),
        ('follow_render_settings', lambda scene: scene.view_settings,
         'exposure', 1, 2, 3),
    )
    for switch, owner, name, first, mine, last in cases:
        for timer in (True, False):
            pair = Pair(bpy)
            pair.send()
            setattr(owner(pair.host), name, first)
            pair.send()
            arrived = getattr(owner(pair.client), name) == first
            followed = getattr(pair.props, switch)
            setattr(owner(pair.client), name, mine)
            if timer:
                pair.look()
            others = [other for other in pair.follow.GROUPS
                      if other != switch and getattr(pair.props, other)]
            setattr(owner(pair.host), name, last)
            pair.camera('nueva')
            pair.send()
            kept = getattr(owner(pair.client), name) == mine
            off = not getattr(pair.props, switch)
            pair.turn_on(switch)
            back = getattr(owner(pair.client), name) == last
            pair.look()
            check((arrived, followed, kept, off, len(others), back,
                   getattr(pair.props, switch))
                  == (True, True, True, True, 2, True, True),
                  f"{switch}, {name}"
                  f"{'' if timer else ', antes de que mire el temporizador'}")


def own_start(bpy):
    section("Cada sesión empieza con los valores de fábrica (AC 18)")
    pair = Pair(bpy)
    pair.send()
    for switch in pair.follow.GROUPS:
        setattr(pair.props, switch, switch == 'follow_active_camera')
    with pair.as_client():
        pair.follow.start()
    check([getattr(pair.props, switch) for switch in pair.follow.GROUPS]
          == [True, True, True, False], "los cuatro interruptores")
    from multi_user.utils import get_preferences
    flags = get_preferences().sync_flags.bl_rna.properties.keys()
    check('sync_render_settings' not in flags
          and 'sync_active_camera' not in flags,
          "y las dos opciones antiguas ya no existen")


def active_camera(bpy):
    section("La cámara activa la decide cada Cliente (AC 04)")
    pair = Pair(bpy)
    host, client = pair.host, pair.client
    one, two = pair.camera('una'), pair.camera('dos')
    host.camera = one
    pair.send()
    check(client.camera == one, "al entrar, la del Host")
    host.camera = two
    pair.send()
    check(client.camera == one, "después no cambia con la del Host")
    pair.turn_on('follow_active_camera')
    check(client.camera == two, "al activarlo, toma la del Host")
    host.camera = one
    pair.send()
    check(client.camera == one and pair.props.follow_active_camera,
          "y la sigue")
    client.camera = two
    pair.look()
    check(not pair.props.follow_active_camera,
          "elegir otra lo apaga")
    host.camera = None
    pair.send()
    check(client.camera == two, "y se queda la del Cliente")
    pair.turn_on('follow_active_camera')
    check(client.camera is None, "también si el Host no tiene ninguna")


def markers(bpy):
    section("Los marcadores con cámara mandan (AC 07, 27, 28)")
    pair = Pair(bpy)
    host, client = pair.host, pair.client
    cameras = [pair.camera(name) for name in ('A', 'B', 'C')]
    host.camera = cameras[0]
    for name, frame, camera in (('m', 20, 1), ('n', 20, 0), ('o', 50, 2),
                                ('p', 35, 1)):
        host.timeline_markers.new(name, frame=frame).camera = cameras[camera]
    host.timeline_markers.new('sin', frame=60)

    def as_blender(scene):
        """Blender only chooses it on changing the frame."""
        frame = scene.frame_current
        scene.frame_set(frame)
        return scene.camera

    wrong = []
    for hidden in (None, *cameras):
        for camera in cameras:
            camera.hide_render = camera == hidden
        for frame in (1, 19, 20, 21, 34, 35, 49, 50, 51, 60, 200):
            host.frame_set(frame)
            expected = as_blender(host)
            host.camera = None
            pair.follow.show_marker_camera(host)
            if host.camera != expected:
                wrong.append((hidden and hidden.name, frame))
    check(not wrong, f"la misma cámara que elige Blender: {wrong}")
    for camera in cameras:
        camera.hide_render = False

    dumps = []
    for frame in (1, 25, 40, 55):
        host.frame_set(frame)
        dumps.append(pair.BlScene.dump(host))
    check(all(dump == dumps[0] for dump in dumps),
          "un corte del Host no cambia lo que envía")

    host.frame_set(55)
    client.frame_set(25)
    pair.send()
    check(client.camera == as_blender(client) != host.camera,
          "al entrar, el Cliente ve la de su fotograma")
    pair.turn_on('follow_active_camera')
    for frame in (1, 40, 55):
        client.frame_set(frame)
        pair.look()
    check(pair.props.follow_active_camera, "un corte no apaga el interruptor")
    host.timeline_markers.new('otra', frame=52).camera = cameras[0]
    pair.send()
    check(client.camera == cameras[0], "un marcador nuevo se ve al momento")
    host.timeline_markers.clear()
    host.camera = cameras[1]
    pair.send()
    check(not client.timeline_markers, "borrarlos todos los borra")
    check(client.camera == cameras[1] and pair.props.follow_active_camera,
          "y vuelve a mandar Follow active camera")
    pair.props.follow_active_camera = False
    host.timeline_markers.new('x', frame=1).camera = cameras[2]
    pair.send()
    check(client.camera == cameras[2],
          "con el interruptor apagado, mandan los marcadores igual")


def animated(bpy):
    section("Un ajuste animado no es una decisión del Cliente")
    pair = Pair(bpy)
    view = pair.host.view_settings
    for frame, value in ((1, 0), (50, 2)):
        view.exposure = value
        view.keyframe_insert('exposure', frame=frame)
    action = pair.host.animation_data.action
    action.uuid = 'accion'
    pair.host.frame_set(1)
    pair.send()
    before = pair.BlScene.dump(pair.host)
    pair.host.frame_set(30)
    check(pair.BlScene.dump(pair.host) == before,
          "el Host no envía la escena por moverse en el tiempo")
    # Blender only writes what it animates in the scene of a window
    window = bpy.context.window_manager.windows[0]
    window.scene = pair.client
    pair.client.frame_set(30)
    check(pair.client.view_settings.exposure > 0, "el Cliente lo anima")
    pair.look()
    window.scene = pair.host
    check(pair.props.follow_render_settings, "sin apagar el interruptor")
    pair.client.render.resolution_x = 300
    pair.look()
    check(not pair.props.follow_render_settings, "otro ajuste sí lo apaga")


def watched(bpy):
    section("Un ajuste cambiado por un script sale solo (AC 23)")
    pair = Pair(bpy)
    follow, scene = pair.follow, pair.host
    with mock.patch.object(follow.live_sync, "is_host", lambda: True):
        check([follow.update(), follow.update()] == [False, False],
              "sin cambios no publica")
        scene.cycles.samples = 123
        check([follow.update(), follow.update()] == [True, False],
              "con uno de Cycles, una vez")
        scene.cycles.device = 'GPU'
        check(not follow.update(), "el dispositivo no cuenta")


def unavailable(bpy):
    section("Lo que un ordenador no tiene no lo detiene")
    pair = Pair(bpy)
    pair.send()
    pair.host.render.resolution_x = 640
    real = pair.BlScene.dump

    def dump(scene):
        data = real(scene)
        data['settings'].update({'cycles.denoiser': 'NO_EXISTE',
                                 'render.de_otro_blender': 3})
        return data

    with mock.patch.object(pair.BlScene, "dump", dump):
        pair.send()
    pair.look()
    check(pair.client.render.resolution_x == 640
          and pair.props.follow_render_settings,
          "llega lo demás, y se sigue siguiendo")


def main():
    workdir = bootstrap()
    import bpy
    import addon_utils
    addon_utils.enable(PACKAGE_NAME, default_set=True, persistent=True)

    for test in (all_settings, order_of_a_list, curves, only_once,
                 until_it_changes, own_start, active_camera, markers,
                 animated, watched, unavailable):
        try:
            test(bpy)
        except Exception:
            traceback.print_exc()
            check(False, f"{test.__name__}: excepcion no controlada")

    print(f"\n{_checks - len(_failures)}/{_checks} checks passed")
    print("RESULT: PASS" if not _failures else f"RESULT: FAIL ({len(_failures)})")
    shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
