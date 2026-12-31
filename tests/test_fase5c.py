"""Phase 5c: the live channel.

    blender --background --factory-startup --python tests/test_fase5c.py

P5c-01: each live type is in its own file and follows the same contract, the
rest of the add-on names none, and what travels and what the Client keys is the
same as before. A single place decides where the temporary keyframe goes, with
an Action or without one.

Look for the final `RESULT: PASS` line.
"""

import importlib
import inspect
import json
import queue
import shutil
import sys
import tempfile
import traceback
from pathlib import Path
from types import ModuleType, SimpleNamespace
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


def live(name):
    """A module of the live types, inside the staged package."""
    return importlib.import_module(f"{PACKAGE_NAME}.live.{name}")


def bootstrap():
    workdir = Path(tempfile.mkdtemp(prefix="mu_f5c_"))
    package_dir = workdir / PACKAGE_NAME
    shutil.copytree(
        ADDON_SRC, package_dir,
        ignore=shutil.ignore_patterns(".git", "__pycache__", "tests", "docs"),
    )
    for wheel in sorted((package_dir / "wheels").glob("*.whl")):
        sys.path.insert(0, str(wheel))
    sys.path.insert(0, str(workdir))
    return workdir


# --------------------------------------------------------------------------- #
# Scenes
# --------------------------------------------------------------------------- #

def purge(bpy):
    if bpy.context.object and bpy.context.object.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for name in ("objects", "meshes", "actions", "armatures"):
        collection = getattr(bpy.data, name)
        for datablock in list(collection):
            collection.remove(datablock)
    bpy.context.scene.frame_set(1)


def empty(bpy, name, *frames):
    obj = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(obj)
    obj.uuid = name
    for frame in frames:
        obj.location.x = frame
        obj.keyframe_insert("location", frame=frame)
    return obj


def rig(bpy, name, *frames, bones=("uno", "dos")):
    obj = bpy.data.objects.new(name, bpy.data.armatures.new(name))
    bpy.context.scene.collection.objects.link(obj)
    obj.uuid = name
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode='EDIT')
    for number, bone_name in enumerate(bones):
        bone = obj.data.edit_bones.new(bone_name)
        bone.head, bone.tail = (number, 0, 0), (number, 1, 0)
    bpy.ops.object.mode_set(mode='OBJECT')
    for bone in obj.pose.bones:
        bone.rotation_mode = 'XYZ'
        for frame in frames:
            bone.location.x = frame
            bone.keyframe_insert("location", frame=frame)
    return obj


def keys(obj) -> dict:
    """Curve -> its keyframes, in the Action that animates the object."""
    animation = obj.animation_data
    action = animation.action if animation else None
    if not action or not action.layers:
        return {}
    return {(curve.data_path, curve.array_index):
            [(point.co.x, round(point.co.y, 5)) for point in
             curve.keyframe_points]
            for bag in action.layers[0].strips[0].channelbags
            if bag.slot == animation.action_slot
            for curve in bag.fcurves}


class Wire:
    """What the Host sends, and an engine of a Client that receives it."""

    client_count = 1

    def __init__(self, live_sync):
        self.sent = []
        self.engine = live_sync.LiveSyncEngine()
        self.engine.receiver = SimpleNamespace(inbox=queue.Queue())

    def broadcast(self, message):
        self.sent.append(message)
        self.engine.receiver.inbox.put(json.loads(json.dumps(message)))


# --------------------------------------------------------------------------- #
# P5c-01
# --------------------------------------------------------------------------- #

def types_apart(bpy):
    """Every type follows the contract, and nobody else names it."""
    from multi_user import (client_undo, handlers, interaction_registry,
                            live_sync, timers)
    section("P5c-01: cada tipo en su archivo (AC-F5C-21)")
    base = live("adapter")
    halves = {}
    for kind, entry in interaction_registry.INTERACTIONS.items():
        halves[kind] = interaction_registry.resolve_adapters_for(kind)
        check(issubclass(halves[kind][0], base.HostAdapter)
              and issubclass(halves[kind][1], base.ClientAdapter),
              f"{kind}: sus dos mitades cumplen el contrato")
        check(all(half.__module__.endswith(entry["module"])
                  for half in halves[kind]), f"{kind}: en su propio archivo")
    check(len({half.__module__ for pair in halves.values() for half in pair})
          == len(halves), "un archivo por tipo")
    every = [half for pair in halves.values() for half in pair]
    check(not any(issubclass(one, other) for one in every for other in every
                  if one is not other), "ninguno hereda de otro")

    names = {half.__name__ for half in every}
    for entry in interaction_registry.INTERACTIONS.values():
        names |= {entry["module"].rpartition(".")[2] + "\"", entry["module"],
                  *entry["entity_key"]}
    for module in (live_sync, handlers, client_undo):
        source = inspect.getsource(module)
        found = sorted(name for name in names if name in source)
        check(not found, f"{module.__name__.rpartition('.')[2]}.py no nombra "
              f"ningun tipo {found or ''}")

    check(not hasattr(timers, "ContinuousActionPushTimer"),
          "ContinuousActionPushTimer ya no existe (D-12)")
    check(not any('"WinMan"' in text or "'WinMan'" in text for text in (
        path.read_text(encoding="utf-8") for path in ADDON_SRC.glob("*.py"))),
          "nadie busca el WindowManager por su nombre (D-13)")
    check(live_sync.is_host() is False, "is_host funciona sin ese nombre")
    session = bpy.context.window_manager.session
    session.is_host = True
    try:
        check(live_sync.is_host() is True
              and live_sync.engine._runtime_settings() == session,
              "y encuentra los ajustes de la sesion")
    finally:
        session.is_host = False


def type_by_registering(bpy):
    """A type without keyframes nor a frame works just by registering it."""
    from multi_user import interaction_registry, live_sync
    section("P5c-01: un tipo nuevo funciona con registrarlo (AC-F5C-22)")
    base = live("adapter")
    values, shown = {}, {}

    class HostValue(base.HostAdapter):
        def tick(self, broadcaster):
            self.state = base.INTERACTING if values else base.IDLE
            for name, value in values.items():
                broadcaster.broadcast({
                    "channel": base.CHANNEL, "kind": "prueba",
                    "action": "set", "name": name, "value": value})

        def reset(self):
            super().reset()
            values.clear()

    class ClientValue(base.ClientAdapter):
        def apply(self, message):
            self.state = base.INTERACTING
            shown[message["name"]] = message["value"]

        def cleanup(self):
            super().cleanup()
            shown.clear()

        def untouched(self):
            return {(name,) for name in shown}

    module = ModuleType("tipo_de_prueba")
    module.HostValue, module.ClientValue = HostValue, ClientValue
    sys.modules[module.__name__] = module
    interaction_registry.register(
        "prueba", module.__name__, "HostValue", "ClientValue", ("name",),
        actions=("set",))
    try:
        wire = Wire(live_sync)
        engine = wire.engine
        engine.broadcaster = wire
        with mock.patch.object(engine, "_sync_transport", lambda: True), \
                mock.patch.object(live_sync, "engine", engine), \
                mock.patch.object(engine, "_runtime_settings", lambda:
                                  SimpleNamespace(pose_live_sync=active[0])):
            active = [True]
            engine._is_host = True
            values.update(brillo=0.5, fuerza=2)
            engine._tick()
            check(len(wire.sent) == 2 and live_sync.is_streaming(),
                  "el Host envia sus cambios")
            check(not live_sync.is_live(bpy.context.scene)
                  and not live_sync.pose_stream_active(),
                  "sin pasar por una pose")
            engine._is_host = False
            engine._tick()
            check(shown == {"brillo": 0.5, "fuerza": 2},
                  "el Cliente los muestra")
            check(live_sync.untouched() == {("brillo",), ("fuerza",)},
                  "Ctrl+Z sabe que son del Host")
            live_sync.invalidate_overlays("prueba", {"una Action"})
            check(len(shown) == 2, "una Action que llega no le afecta")
            live_sync.cleanup()
            check(not shown, "y se retira con todos los demas")
            engine._is_host = True
            engine._tick()
            engine._is_host = False
            engine._tick()
            active[0] = False
            engine._tick()
            check(not shown, "apagar el canal lo retira")
            engine._is_host = True
            engine._tick()
            check(not live_sync.is_streaming() and not values,
                  "y detiene al Host")
    finally:
        interaction_registry.unregister("prueba")
        del sys.modules[module.__name__]


def same_messages(bpy):
    """The messages are, one by one, those of phase 5b."""
    from multi_user import live_sync
    section("P5c-01: viaja lo mismo que antes (AC-F5C-20)")
    purge(bpy)
    scene = bpy.context.scene
    posed = rig(bpy, "rig")
    boxes = [empty(bpy, "a"), empty(bpy, "b")]
    wire = Wire(live_sync)

    def summary():
        return [tuple(message[name] for name in message
                      if name not in ("channel", "matrix_basis"))
                for message in wire.sent]

    def select(*objects):
        bpy.context.view_layer.update()
        for obj in bpy.context.view_layer.objects:
            obj.select_set(obj in objects)
        bpy.context.view_layer.objects.active = objects[0] if objects else None

    still = ("XYZ", (0, 0, 0), (1, 1, 1))
    streamer = live("object_transform").HostObjectStreamer()
    select(boxes[0])
    streamer.tick(wire)
    check(summary() == [
        ("object_transform", "start", "a", 1),
        ("object_transform", "update", "a", 1, (0, 0, 0), *still)],
        "objeto: al seleccionarlo")
    check(list(wire.sent[1]) == [
        "channel", "kind", "action", "object_uuid", "frame", "matrix_basis",
        "location", "rotation_mode", "rotation", "scale"],
        "con los mismos campos y en el mismo orden")
    wire.sent.clear()
    boxes[0].location.x = 2
    scene.frame_set(7)
    select(*boxes)
    streamer._last_send = 0
    streamer.tick(wire)
    check(summary() == [
        ("object_transform", "start", "b", 1),
        ("object_transform", "update", "a", 7, (2, 0, 0), *still),
        ("object_transform", "update", "b", 7, (0, 0, 0), *still)],
        "al moverlo, cambiar de fotograma y seleccionar otro")
    check(streamer.is_live(boxes[1]) and not streamer.is_live(posed),
          "se sabe de que objetos es")
    wire.sent.clear()
    select()
    streamer.tick(wire)
    check(summary() == [("object_transform", "end", "a", 7, False),
                        ("object_transform", "end", "b", 7, True)]
          and streamer.state == live_sync.IDLE, "y al deseleccionar")

    scene.frame_set(1)
    select(posed)
    bpy.ops.object.mode_set(mode='POSE')
    bpy.ops.pose.select_all(action='SELECT')
    wire.sent.clear()
    streamer = live("pose").HostPoseStreamer()
    streamer.tick(wire)
    check(sorted(summary()) == sorted(
        [("start", "rig", bone, 1) for bone in ("uno", "dos")]
        + [("update", "rig", bone, 1, (0, 0, 0), *still)
           for bone in ("uno", "dos")]),
        "huesos: al seleccionarlos")
    check(list(wire.sent[-1]) == [
        "channel", "action", "armature_uuid", "bone_name", "frame",
        "matrix_basis", "location", "rotation_mode", "rotation", "scale"],
        "con los mismos campos y en el mismo orden")
    wire.sent.clear()
    posed.pose.bones["uno"].rotation_euler.x = 7
    bpy.context.view_layer.update()
    streamer._last_send = 0
    streamer._last_client_count = 1
    streamer.tick(wire)
    check([message["bone_name"] for message in wire.sent] == ["uno"]
          and wire.sent[0]["rotation"][0] == 7,
          "solo el que se mueve, y sin perder vueltas")
    wire.sent.clear()
    bpy.ops.object.mode_set(mode='OBJECT')
    streamer.tick(wire)
    check(sorted(summary()) == [("end", "rig", "dos", 1, True),
                                ("end", "rig", "uno", 1, False)],
          "y al salir del modo Pose")
    purge(bpy)


def one_place(bpy):
    """With an Action or without one, bones and objects are keyed alike."""
    from multi_user import live_sync
    section("P5c-01: un solo sitio para el keyframe temporal (AC-F5C-28)")
    overlay = live("overlay")
    for name in ("pose", "object_transform"):
        text = inspect.getsource(live(name))
        check(not any(word in text for word in (
            "fcurve", "keyframe_points", "animation_data", "action_slot")),
              f"{name}.py no sabe donde se escribe")

    def message(kind, action, uuid, frame=5, bone=None):
        data = {"channel": live_sync.CHANNEL, "kind": kind, "action": action,
                "frame": frame, "location": (1, 2, 3), "rotation_mode": "XYZ",
                "rotation": (0, 0, 0), "scale": (1, 1, 1)}
        return dict(data, **({"object_uuid": uuid} if bone is None else
                             {"armature_uuid": uuid, "bone_name": bone}))

    for kind, bones, make in (("pose", ("uno", "dos"), rig),
                              ("object_transform", (None,), empty)):
        for frames in ((), (1, 10)):
            purge(bpy)
            obj = make(bpy, "cosa", *frames)
            before, actions = keys(obj), set(bpy.data.actions)
            engine = live_sync.LiveSyncEngine()
            with mock.patch.object(
                    overlay.OverlayApplier, "_open", autospec=True,
                    side_effect=overlay.OverlayApplier._open) as opened:
                for bone in bones:
                    for action in ("start", "update"):
                        engine.clients[kind].apply(
                            message(kind, action, "cosa", bone=bone))
            during = keys(obj)
            label = f"{kind} {'con' if frames else 'sin'} Action"
            check(opened.call_count == len(bones) and len(during)
                  == 9 * len(bones) and all(
                      5 in dict(points) for points in during.values()),
                  f"{label}: el keyframe esta en el fotograma del Host")
            check((obj.animation_data.action in actions) == bool(frames),
                  f"{label}: escrito donde toca")
            for number, bone in enumerate(bones, 1):
                engine.clients[kind].apply(message(kind, "end", "cosa",
                                                   bone=bone))
                left = 9 * (len(bones) - number)
                check(sum(5 in dict(points) for points in keys(obj).values())
                      == left, f"{label}: se retira el suyo, y quedan {left}")
            check(keys(obj) == before and set(bpy.data.actions) == actions,
                  f"{label}: al terminar no queda nada")
    purge(bpy)


def main():
    workdir = bootstrap()
    import bpy
    import addon_utils
    addon_utils.enable(PACKAGE_NAME, default_set=True, persistent=True)

    for test in (types_apart, type_by_registering, same_messages, one_place):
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
