"""Phase 5c: the live channel.

    blender --background --factory-startup --python tests/test_fase5c.py

P5c-01: each live type is in its own file and follows the same contract, the
rest of the add-on names none, and what travels and what the Client keys is the
same as before. A single place decides where the temporary keyframe goes, with
an Action or without one.

P5c-04: the keyframes that are dragged in the Host move in the Client, over
the temporary ones; they stay when they are dropped, and go back when it is
cancelled. Nothing is committed meanwhile.

P5c-03: only what changes travels, in one message for each instant and
armature, with exact turns; the Client tells if the add-on of the Host is
another, the channel opens again by itself, and what is shown comes back at
once.

P5c-02: the temporary keyframe leaves the curves exactly as they were, moves
instead of being created at each frame, gives back what had no Action, keeps
out of an incoming Action that is not its own, and waits while the user of the
Client drags keyframes. The period of the Elastic easing travels.

Look for the final `RESULT: PASS` line.
"""

import importlib
import inspect
import json
import math
import queue
import shutil
import sys
import tempfile
import time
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


def hello(**changes):
    """The first thing that a Client receives."""
    adapter = live("adapter")
    return {"channel": adapter.CHANNEL, "action": adapter.GREETING,
            "version": "1.0.0", "format": adapter.FORMAT, **changes}


class Wire:
    """What the Host sends, and an engine of a Client that receives it."""

    client_count = joined = 1

    def __init__(self, live_sync):
        self.sent = []
        self.engine = live_sync.LiveSyncEngine()
        self.engine.receiver = SimpleNamespace(inbox=queue.Queue())
        self.engine.receiver.inbox.put(hello())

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
                  *(f'"{field}"' for field in entry["entity_key"])}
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
    """What travels, field by field."""
    from multi_user import live_sync
    section("P5c-03: que viaja, y cuando (AC-F5C-05 y 06)")
    purge(bpy)
    scene = bpy.context.scene
    posed = rig(bpy, "rig")
    boxes = [empty(bpy, "a"), empty(bpy, "b")]
    wire = Wire(live_sync)

    def summary():
        return [tuple(message[name] for name in message
                      if name != "channel")
                for message in wire.sent]

    def moved(name, values, rotation=(0, 0, 0)):
        return {"bone_name" if name in ("uno", "dos") else "object_uuid": name,
                "location": values, "rotation_mode": "XYZ",
                "rotation": rotation, "scale": (1, 1, 1)}

    def select(*objects):
        bpy.context.view_layer.update()
        for obj in bpy.context.view_layer.objects:
            obj.select_set(obj in objects)
        bpy.context.view_layer.objects.active = objects[0] if objects else None

    zero = (0, 0, 0)
    streamer = live("object_transform").HostObjectStreamer()
    select(boxes[0])
    streamer.tick(wire)
    check(summary() == [
        ("object_transform", "start", "a", 1),
        ("object_transform", "update", 1, [moved("a", zero)])],
        "objeto: al seleccionarlo")
    check(list(wire.sent[1]) == [
        "channel", "kind", "action", "frame", "objects"],
        "con los campos del SRS 5.7, y sin matrix_basis")
    wire.sent.clear()
    boxes[0].location.x = 2
    scene.frame_set(7)
    select(*boxes)
    streamer._last_send = 0
    streamer.tick(wire)
    check(summary() == [
        ("object_transform", "start", "b", 1),
        ("object_transform", "update", 7,
         [moved("a", (2, 0, 0)), moved("b", zero)])],
        "al moverlo, cambiar de fotograma y seleccionar otro, en un mensaje")
    wire.sent.clear()
    boxes[1].location.x = 3

    def again():
        bpy.context.view_layer.update()
        streamer._last_send = 0
        streamer.tick(wire)

    again()
    check(summary() == [("object_transform", "update", 7,
                         [moved("b", (3, 0, 0))])], "solo el que se mueve")
    boxes[1].location.x = 0
    again()
    wire.sent.clear()
    for _ in range(20):
        again()
    check(not wire.sent, "quietos no se reenvian")
    streamer._last_full -= 1
    again()
    check([len(message["objects"]) for message in wire.sent] == [2],
          "salvo un envio completo por segundo")
    wire.sent.clear()
    wire.joined = 2
    streamer.tick(wire)
    check([len(message["objects"]) for message in wire.sent] == [2],
          "y al momento si entra otro Cliente")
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
        + [("update", "rig", 1, [moved(bone, zero)
                                 for bone in ("uno", "dos")])]),
        "huesos: al seleccionarlos")
    check(list(wire.sent[-1]) == [
        "channel", "action", "armature_uuid", "frame", "bones"],
        "con los campos del SRS 5.7, y sin matrix_basis")
    wire.sent.clear()
    posed.pose.bones["uno"].rotation_euler.x = 7
    bpy.context.view_layer.update()
    streamer._last_send = 0
    streamer.tick(wire)
    check([message["bones"] for message in wire.sent]
          == [[moved("uno", zero, (7, 0, 0))]],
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


def pose_message(action, uuid="cosa", bone="uno", frame=5.0, x=9.0):
    return {"channel": live("adapter").CHANNEL, "kind": "pose",
            "action": action, "frame": frame, "armature_uuid": uuid,
            "bone_name": bone, "location": (x, 2, 3), "rotation_mode": "XYZ",
            "rotation": (0, 0, 0), "scale": (1, 1, 1)}


def object_message(action, uuid="cosa", frame=5.0, x=9.0):
    return {"channel": live("adapter").CHANNEL, "kind": "object_transform",
            "action": action, "frame": frame, "object_uuid": uuid,
            "location": (x, 2, 3), "rotation_mode": "XYZ",
            "rotation": (1, 0, 0), "scale": (2, 1, 1)}


def curves_of(obj):
    from bpy_extras import anim_utils
    animation = obj.animation_data
    return anim_utils.action_get_channelbag_for_slot(
        animation.action, animation.action_slot).fcurves


def exact(obj):
    """Every keyframe with its handles, and the shape of the curves."""
    return [
        (curve.data_path, curve.array_index,
         [(*point.co, *point.handle_left, *point.handle_right,
           point.handle_left_type, point.handle_right_type,
           point.interpolation) for point in curve.keyframe_points],
         [curve.evaluate(frame) for frame in range(0, 60)])
        for curve in curves_of(obj)]


def near(one, other):
    if isinstance(one, (list, tuple)):
        return len(one) == len(other) and all(map(near, one, other))
    if isinstance(one, float):
        return abs(one - other) < 1e-4
    return one == other


HANDLES = ('FREE', 'ALIGNED', 'VECTOR', 'AUTO', 'AUTO_CLAMPED')


def exact_curves(bpy):
    section("P5c-02: las curvas quedan identicas (AC-F5C-01)")
    # Between keyframes, on one, before the first and past the last
    path = (5, 6, 7, 15, 20, 21, 33, 34, 50, 0, -3, 12, 12)
    for handles in HANDLES:
        for kind, make, message in (("pose", rig, pose_message),
                                    ("object_transform", empty,
                                     object_message)):
            purge(bpy)
            obj = make(bpy, "cosa", 1, 10, 20, 32)
            for curve in curves_of(obj):
                for number, point in enumerate(curve.keyframe_points):
                    point.co.y = (0, 4, 1, 6)[number]
                    point.handle_left_type = handles
                    point.handle_right_type = handles
                curve.update()
                if handles in {'FREE', 'ALIGNED'}:
                    for point in curve.keyframe_points:
                        x, y = point.co
                        point.handle_left = (x - 4, y - 1)
                        point.handle_right = (x + 4, y + 1)
                    curve.update()
            before = exact(obj)
            client = live_client(kind)
            client.apply(message("start"))
            shown = True
            for frame in path:
                client.apply(message("update", frame=frame, x=frame / 2))
                curve = curves_of(obj)[0]
                found = [point.co.y for point in curve.keyframe_points
                         if abs(point.co.x - frame) < 1e-4]
                extra = 0 if frame == 20 else 1
                shown = (shown and found == [frame / 2]
                         and len(curve.keyframe_points) == 4 + extra)
            check(shown, f"{kind} {handles}: uno solo, y en cada fotograma")
            client.apply(message("end"))
            check(near(exact(obj), before),
                  f"{kind} {handles}: puntos, asas y forma como estaban")

    # What is seen while it moves is what inserting it there gives
    for handles in HANDLES:
        shapes = []
        for path in ((5, 6, 8), (8,)):
            purge(bpy)
            obj = empty(bpy, "cosa", 1, 10, 20)
            for curve in curves_of(obj):
                for point in curve.keyframe_points:
                    point.handle_left_type = handles
                    point.handle_right_type = handles
                curve.update()
            client = live_client("object_transform")
            client.apply(object_message("start"))
            for frame in path:
                client.apply(object_message("update", frame=frame))
            shapes.append(exact(obj))
        check(near(*shapes), f"{handles}: movido se ve igual que insertado")
    purge(bpy)


def live_client(kind):
    from multi_user import live_sync
    return live_sync.LiveSyncEngine().clients[kind]


def less_work(bpy):
    """The temporary keyframe is moved, and what does not change is left."""
    section("P5c-02: el keyframe temporal se mueve (AC-F5C-02 a 04)")
    overlay = live("overlay")
    purge(bpy)
    obj = rig(bpy, "cosa", 1, 30)
    client = live_client("pose")
    client.apply(pose_message("start"))
    client.apply(pose_message("update", frame=5))
    with mock.patch.object(overlay.TemporaryKey, "_insert") as inserted, \
            mock.patch.object(overlay.TemporaryKey, "_remove") as removed:
        for frame in (6, 7, 20, 8):
            client.apply(pose_message("update", frame=frame))
    check(not inserted.called and not removed.called,
          "al cambiar de fotograma no se borra ni se crea")

    with mock.patch.object(overlay.TemporaryKey, "put",
                           autospec=True) as written:
        client.apply(pose_message("update", frame=8))
    check(not written.called, "el mismo dato otra vez no escribe nada")

    curve = curves_of(obj)[0]
    point = next(p for p in curve.keyframe_points if abs(p.co.x - 8) < .1)
    curve.keyframe_points.remove(point)
    next(iter(client._edits.values())).checked -= 2
    client.apply(pose_message("update", frame=8))
    check(8 in [round(p.co.x) for p in curves_of(obj)[0].keyframe_points],
          "si algo lo borra, vuelve en un segundo")
    client.apply(pose_message("end"))
    purge(bpy)


def close_frames(bpy):
    section("P5c-02: keyframes en fotogramas con decimales (AC-F5C-32)")
    purge(bpy)
    obj = empty(bpy, "cosa", 1, 10.3, 20)
    before = exact(obj)
    client = live_client("object_transform")
    client.apply(object_message("start", frame=10))
    client.apply(object_message("update", frame=10))
    points = [(round(p.co.x, 3), round(p.co.y, 3))
              for p in curves_of(obj)[0].keyframe_points]
    check(points == [(1, 1), (10, 9), (10.3, 10.3), (20, 20)],
          "el de 10.3 no se toca con el Host en el 10")
    client.apply(object_message("update", frame=11))
    client.apply(object_message("end"))
    check(near(exact(obj), before), "y al terminar todo esta como estaba")
    purge(bpy)


def dragged_away(bpy):
    """A temporary keyframe that the Client drags to another frame."""
    section("P5c-02c: arrastrar el keyframe temporal en el Cliente")
    from multi_user.bl_types import bl_action
    overlay = live("overlay")

    def drag(obj, frame, to, up=0):
        for curve in curves_of(obj):
            for point in curve.keyframe_points:
                if abs(point.co.x - frame) < .1:
                    point.co_ui = (to, point.co.y + up)
            curve.update()

    def frames(obj):
        return {round(point.co.x, 2) for curve in curves_of(obj)
                for point in curve.keyframe_points}

    def host_has(obj):
        action = obj.animation_data.action
        action.uuid = "del Host"
        node = mock.Mock(data=bl_action.BlAction.dump(action), instance=None)
        nodes = {"del Host": node}
        return mock.patch.object(
            overlay, "session", mock.Mock(repository=mock.Mock(graph=nodes)))

    for name, frame, to, up in (("a un sitio libre", 17, 12, 0),
                                ("y a otro valor", 17, 12, 3),
                                ("encima de otro keyframe", 17, 1, 0),
                                ("desde encima de otro", 40, 30, 0)):
        purge(bpy)
        obj = empty(bpy, "cosa", 1, 40)
        before = exact(obj)
        client = live_client("object_transform")
        with host_has(obj):
            client.apply(object_message("start", frame=frame))
            client.apply(object_message("update", frame=frame))
            for _ in range(2):
                drag(obj, frame, to, up)
                next(iter(client._edits.values())).checked -= 2
                client.apply(object_message("update", frame=frame))
            check(frames(obj) == {1, 40, frame}, f"{name}: solo queda el del Host")
            drag(obj, frame, to, up)
            client.apply(object_message("end", frame=frame))
        check(near(exact(obj), before), f"{name}: al deseleccionar, como estaba")

    purge(bpy)
    obj = empty(bpy, "cosa")
    client = live_client("object_transform")
    client.apply(object_message("start", frame=17))
    client.apply(object_message("update", frame=17))
    drag(obj, 17, 12)
    next(iter(client._edits.values())).checked -= 2
    client.apply(object_message("update", frame=17))
    check(frames(obj) == {17}, "sin Action, tampoco queda copia")
    client.apply(object_message("end"))
    check(not bpy.data.actions, "y al deseleccionar no queda nada")
    purge(bpy)


def selection_kept(bpy):
    """What the Client has selected in the Dope Sheet when a curve reloads."""
    section("P5c-02b: la seleccion de keyframes del Cliente")
    from multi_user.bl_types import bl_action
    purge(bpy)
    obj = empty(bpy, "cosa", 1, 10, 40)
    curve = curves_of(obj)[0]
    data = bl_action.dump_fcurve(curve)
    parts = bl_action.SELECTION

    def select(*chosen):
        for point in curve.keyframe_points:
            for part in parts:
                setattr(point, part, (round(point.co.x), part) in chosen)

    def selected():
        return {(round(point.co.x), part) for point in curve.keyframe_points
                for part in parts if getattr(point, part)}

    select()
    bl_action.load_fcurve(data, curve)
    check(not selected(), "nada seleccionado, y sigue asi")
    chosen = {(10, parts[0]), (40, parts[2])}
    select(*chosen)
    bl_action.load_fcurve(data, curve)
    check(selected() == chosen, "sigue seleccionado lo mismo")
    select()
    curve.keyframe_points.insert(20, 5)
    bl_action.load_fcurve(data, curve)
    check(not selected(), "el que se quita no deja a otros seleccionados")
    curve.keyframe_points.clear()
    bl_action.load_fcurve(data, curve)
    check(not selected(), "los que llegan nuevos, sin seleccionar")
    purge(bpy)


def nodes_with_default_names(bpy):
    """A node is created with a default name, and then given its own."""
    section("P5c-02c: la animacion de un material sigue en su nodo")
    from multi_user.bl_types import bl_material
    from multi_user.bl_types.bl_action import iter_action_fcurves

    purge(bpy)
    material = bpy.data.materials.new("m")
    material.use_nodes = True
    tree = material.node_tree
    tree.nodes.clear()
    second = tree.nodes.new("ShaderNodeMixShader")
    default = second.name
    second.name = default + ".002"
    tree.nodes.new("ShaderNodeMixShader").inputs[0].keyframe_insert(
        "default_value", frame=1)
    action = tree.animation_data.action
    before = [curve.data_path for curve in iter_action_fcurves(action)]
    data = bl_material.dump_node_tree(tree)
    tree.nodes[default].inputs[0].default_value = .9
    bl_material.load_node_tree(data, tree)
    check([curve.data_path for curve in iter_action_fcurves(action)] == before
          and default in before[0] and ".002" not in before[0],
          "al recargarlo no cambia de nodo")
    bpy.data.materials.remove(material)
    purge(bpy)


def nothing_selected(bpy):
    """Blender keeps a bone active when all are deselected."""
    section("P5c-02c: deseleccionar los huesos en Modo Pose")
    purge(bpy)
    obj = rig(bpy, "cosa", 1)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode='POSE')
    bones = obj.pose.bones
    obj.data.bones.active = obj.data.bones["uno"]
    for bone in bones:
        bone.select = bone.name == "uno"
    streamer = live("pose").HostPoseStreamer()
    check([key[1] for key in streamer._selected()] == ["uno"],
          "se envia el hueso seleccionado")
    bones["uno"].select = False
    check(obj.data.bones.active and not streamer._selected(),
          "y ninguno al deseleccionar, aunque siga activo")
    bpy.ops.object.mode_set(mode='OBJECT')
    purge(bpy)


def deselected_at_once(bpy, obj, last):
    """Alt+R and Alt+A so quick that Blender tells the first after the second,
    however long it takes."""
    from types import SimpleNamespace as Fake

    from multi_user import handlers, live_sync
    from multi_user.bl_types.edits import edits

    def told():
        """Whether what the timer finds deselected is sent."""
        handlers.forget_reported()
        handlers.report_released()
        return obj.uuid in handlers._reported and any(edits(
            obj, last, True, handlers._posed.get(obj.uuid, ())))

    bones, host = obj.pose.bones, live_sync.engine.hosts["pose"]
    known = handlers.session, live_sync.is_host
    handlers.session = Fake(
        state=handlers.STATE_ACTIVE, repository=Fake(
            graph={obj.uuid: Fake(instance=obj)}))
    live_sync.is_host = lambda: True
    try:
        for bone in bones:
            bone.select = bone.name == "uno"
        host._known = set()
        check(not told(), "un hueso seleccionado no se compara al tocarlo")
        bones["uno"].location.x += 1
        bones["uno"].select = False
        check(told(), "un hueso cambiado y deseleccionado a la vez se envia")
        check(not told(), "una sola vez")
        bones["uno"].select = True
        told()
        bpy.ops.object.mode_set(mode='OBJECT')
        check(told(), "tambien al salir del Modo Pose")
        bpy.ops.object.mode_set(mode='POSE')
        told()
        bones["uno"].location.x -= 1
        bones["uno"].select = False
        check(not told(), "si queda como estaba, no")
        bones["uno"].location.x += 1
        check(not told(), "lo que se mueve sin seleccionarlo, tampoco")
        obj.data.bones.active = obj.data.bones["dos"]
        told()
        obj.data.bones.active = obj.data.bones["uno"]
        check(told(), "elegido, cambiado y deseleccionado de una vez, si")
        check(not told(), "y no por seguir activo")
        bones["uno"].location.x -= 1
    finally:
        handlers.session, live_sync.is_host = known
        host._known = set()


def final_without_animation(bpy):
    """What nothing animates stays where the Host confirms it."""
    section("P5c-02b: sin animacion, lo que confirma el Host es definitivo")
    from multi_user import handlers, live_sync
    from multi_user.bl_types.bl_action import animated_paths
    from multi_user.bl_types.bl_object import (BlObject, keeping_pose,
                                               without_held)
    from multi_user.bl_types.edits import edits

    def told(obj, last):
        """Whether it is sent, and what."""
        handlers.forget_reported()
        handlers.report(obj)
        live = handlers._reported[obj.uuid]
        posed = handlers._posed.get(obj.uuid, ())
        with keeping_pose(obj.uuid, live, posed, animated_paths(obj)):
            data = without_held(
                last, dict(BlObject.dump(obj), uuid=obj.uuid))
        return any(edits(obj, last, live, posed)), data

    known, live_sync.is_live = live_sync.is_live, lambda datablock: True
    try:
        purge(bpy)
        obj = empty(bpy, "cosa")
        last = BlObject.dump(obj)
        obj.location.x = 3
        bpy.context.view_layer.update()
        sent, data = told(obj, last)
        check(sent and data["transforms"] != last["transforms"],
              "un objeto sin Action se envia donde queda")
        obj.keyframe_insert("hide_render", frame=1)
        check(told(obj, last)[0], "tambien si su Action anima otra cosa")
        obj.keyframe_insert("location", frame=1)
        last = BlObject.dump(obj)
        obj.location.x = 5
        bpy.context.view_layer.update()
        sent, data = told(obj, last)
        check(not sent and data["transforms"] == last["transforms"],
              "con keyframes, no")
        obj.rotation_euler.z += math.tau
        bpy.context.view_layer.update()
        sent, data = told(obj, last)
        check(sent and near(data["transforms"]["rotation"][2], math.tau),
              "sin keyframes en el giro, una vuelta entera tambien se envia")

        purge(bpy)
        obj = rig(bpy, "cosa", 1)
        for curve in list(curves_of(obj)):
            if '"uno"' in curve.data_path:
                for bag in obj.animation_data.action.layers[0].strips[
                        0].channelbags:
                    bag.fcurves.remove(curve)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.mode_set(mode='POSE')
        last = BlObject.dump(obj)
        bones = obj.pose.bones
        for bone in bones:
            bone.location.x += 2
            bone.select = False
        check(not told(obj, last)[0], "sin seleccionar huesos no se envia pose")
        for bone in bones:
            bone.select = True
        sent, data = told(obj, last)
        before, after = last["pose"]["bones"], data["pose"]["bones"]
        check(sent and after["uno"]["location"] != before["uno"]["location"],
              "el hueso sin curvas se envia donde queda")
        check(after["dos"]["location"] == before["dos"]["location"],
              "y el que tiene keyframes en la misma Action, no")
        bones["uno"].location.x -= 2
        check(not told(obj, last)[0], "si se cancela o deshace, no hay cambio")
        deselected_at_once(bpy, obj, last)
        bpy.ops.object.mode_set(mode='OBJECT')
    finally:
        live_sync.is_live = known
        handlers.forget_reported()
        if bpy.app.timers.is_registered(handlers.publish_edits):
            bpy.app.timers.unregister(handlers.publish_edits)
    purge(bpy)


def without_action(bpy):
    section("P5c-02: sin Action vuelve a su sitio (AC-F5C-29)")
    view = bpy.context.view_layer

    def where(item):
        return [round(value, 4) for channel in (
            item.location, item.rotation_euler, item.scale)
            for value in channel]

    for kind, make, message in (("pose", rig, pose_message),
                                ("object_transform", empty, object_message)):
        purge(bpy)
        obj = make(bpy, "cosa")
        item = obj.pose.bones["uno"] if kind == "pose" else obj
        item.rotation_mode = 'XYZ'
        item.location, item.scale = (1, 1, 1), (1, 1, 3)
        before = where(item)
        client = live_client(kind)

        def drag():
            client.apply(message("start"))
            client.apply(message("update"))
            bpy.context.scene.frame_set(5)
            view.update()

        drag()
        check(where(item) != before, f"{kind}: sigue al Host")
        client.apply(message("end"))
        view.update()
        check(where(item) == before, f"{kind}: al deseleccionar, vuelve")
        drag()
        client.invalidate_overlays("prueba")
        view.update()
        check(where(item) == before and not bpy.data.actions,
              f"{kind}: tambien si se descarta")

        # Its final transform arrives with the thing still selected
        drag()
        item.location = (4, 4, 4)
        client.received("cosa")
        client.apply(message("end"))
        view.update()
        check(where(item)[:3] == [4, 4, 4],
              f"{kind}: si llega el dato definitivo, queda ese")

        # The Host inserts a keyframe
        drag()
        action = bpy.data.actions.new("del Host")
        action.uuid = "del Host"
        slot = action.slots.new('OBJECT', obj.name)
        obj.animation_data.action = action
        obj.animation_data.action_slot = slot
        item.location = (9, 2, 3)
        item.keyframe_insert("location", frame=5)
        client.invalidate_overlays("llega", {"del Host"})
        client.apply(message("update"))
        client.apply(message("end"))
        view.update()
        bpy.context.scene.frame_set(5)
        check(where(item)[:3] == [9, 2, 3]
              and [a.name for a in bpy.data.actions] == ["del Host"],
              f"{kind}: con un keyframe del Host, manda ese")
    purge(bpy)


def incoming_action(bpy):
    section("P5c-02: llega una Action (AC-F5C-30)")
    purge(bpy)
    one = empty(bpy, "una", 1, 20)
    two = empty(bpy, "otra", 1, 20)
    loose = empty(bpy, "suelta")
    one.animation_data.action.uuid = "a1"
    two.animation_data.action.uuid = "a2"
    client = live_client("object_transform")
    before = exact(two)
    for name in ("una", "otra", "suelta"):
        for action in ("start", "update"):
            client.apply(object_message(action, name))
    temporary = loose.animation_data.action
    during, kept = exact(two), exact(loose)
    client.invalidate_overlays("llega la Action de una", {"a1"})
    check(near(exact(two), during), "los de otra Action no se tocan")
    check(loose.animation_data.action == temporary
          and near(exact(loose), kept), "ni los de un objeto sin Action")
    for name in ("una", "otra", "suelta"):
        client.apply(object_message("end", name))
    check(near(exact(two), before) and not loose.animation_data.action
          and len(bpy.data.actions) == 2, "y cada uno se retira al terminar")
    purge(bpy)


def dragging_waits(bpy):
    section("P5c-02: el Cliente arrastra keyframes (AC-F5C-31)")
    from multi_user import live_sync, timers
    transform = live("transform")

    def window(name, mode="", editor='VIEW_3D'):
        return SimpleNamespace(
            modal_operators=[SimpleNamespace(
                bl_idname=name, properties=SimpleNamespace(mode=mode))],
            screen=SimpleNamespace(areas=[SimpleNamespace(type=editor)]))

    for expected, *case in (
            (True, "TRANSFORM_OT_transform", "TIME_TRANSLATE"),
            (True, "TRANSFORM_OT_translate", "", 'GRAPH_EDITOR'),
            (False, "TRANSFORM_OT_translate", ""),
            (False, "SCREEN_OT_animation_play")):
        context = SimpleNamespace(window_manager=SimpleNamespace(
            windows=[window(*case)]))
        with mock.patch.object(transform, "bpy",
                               SimpleNamespace(context=context)):
            check(transform.dragging_keyframes() == expected,
                  f"{case[0]} {case[1:]}: {'espera' if expected else 'sigue'}")

    purge(bpy)
    obj = empty(bpy, "cosa", 1, 20)
    before = exact(obj)
    engine = live_sync.LiveSyncEngine()
    engine.receiver = SimpleNamespace(inbox=queue.Queue())
    engine.receiver.inbox.put(hello())

    def arrive(*messages):
        for message in messages:
            engine.receiver.inbox.put(message)
        engine._drain_inbox()

    arrive(object_message("start"), object_message("update"))
    during = exact(obj)
    with mock.patch.object(live_sync, "dragging_keyframes",
                           return_value=True):
        for frame in range(6, 200):
            arrive(object_message("update", frame=frame))
        check(near(exact(obj), during), "mientras arrastra no se escribe")
        check(len(engine._batch) == 1, "y de lo que llega se guarda lo ultimo")
        graph = mock.MagicMock()
        with mock.patch.object(timers, "session", graph), \
                mock.patch.object(timers.porcelain, "apply") as applied:
            graph.state = timers.STATE_ACTIVE
            timers.ApplyTimer().execute()
        check(not applied.called and not graph.repository.mock_calls,
              "las Actions tambien esperan")
    engine._drain_inbox()
    check(199 in [round(p.co.x) for p in curves_of(obj)[0].keyframe_points],
          "al soltar se pone al dia")
    with mock.patch.object(live_sync, "dragging_keyframes",
                           return_value=True):
        arrive(object_message("end"))
    engine._drain_inbox()
    check(near(exact(obj), before), "y si el Host acabo, se retira")
    purge(bpy)


def applying_rests(bpy):
    section("P5c-02: un Cliente que no da abasto (AC-F5C-03)")
    from multi_user import live_sync
    purge(bpy)
    obj = rig(bpy, "cosa", 1, 30)
    engine = live_sync.LiveSyncEngine()
    engine.receiver = SimpleNamespace(inbox=queue.Queue())
    engine.receiver.inbox.put(hello())

    def shown():
        return [round(p.co.x) for p in curves_of(obj)[0].keyframe_points]

    def send(*messages):
        for message in messages:
            engine.receiver.inbox.put(message)
        engine._drain_inbox()

    send(pose_message("start"), pose_message("update", frame=5))
    check(shown() == [1, 5, 30], "lo primero se ve")
    engine._rest_until = time.monotonic() + 60
    send(pose_message("update", frame=6))
    send(pose_message("update", frame=7))
    check(shown() == [1, 5, 30], "lo que solo mueve espera")
    engine._rest_until = 0
    send()
    check(shown() == [1, 7, 30], "y luego se ve lo ultimo")
    engine._rest_until = time.monotonic() + 60
    engine.clients["pose"].cleanup()
    send()
    check(shown() == [1, 7, 30], "lo que algo ha quitado vuelve sin esperar")
    engine._rest_until = time.monotonic() + 60
    send(pose_message("end"))
    check(shown() == [1, 30], "al deseleccionar se quita sin esperar")
    for took, waits in ((0.001, False), (0.03, True), (9, True)):
        engine._rest_until = 0
        with mock.patch.object(live_sync, "QUICK", 0.005):
            engine._rest(took)
        left = engine._rest_until - time.monotonic()
        check((left > 0) == waits and left <= live_sync.LONGEST_REST,
              f"tras {took} s, {'espera un poco' if waits else 'no espera'}")
    purge(bpy)


def elastic_period(bpy):
    section("P5c-02: el periodo de Elastic viaja (AC-F5C-19)")
    from multi_user.bl_types.bl_action import BlAction
    purge(bpy)
    obj = empty(bpy, "cosa", 1, 20)
    action = obj.animation_data.action
    for curve in curves_of(obj):
        curve.keyframe_points[0].interpolation = 'ELASTIC'
        curve.keyframe_points[0].period = 3
    first = BlAction.dump(action)
    curves_of(obj)[0].keyframe_points[0].period = 7
    second = BlAction.dump(action)
    BlAction.load(first, action)
    BlAction.load(second, action)
    check([curve.keyframe_points[0].period for curve in curves_of(obj)]
          == [7, 3, 3], "cambiar solo el periodo llega")

    def strip(data):
        """As in the snapshots saved before this patch."""
        if isinstance(data, dict):
            return {key: strip(value) for key, value in data.items()
                    if key != "period"}
        if isinstance(data, (list, tuple)):
            return type(data)(map(strip, data))
        return data

    BlAction.load(strip(first), action)
    check(len(curves_of(obj)[0].keyframe_points) == 2
          and curves_of(obj)[0].keyframe_points[0].interpolation == 'ELASTIC',
          "un .db anterior, sin periodo, se abre igual")
    purge(bpy)


def odd_names(bpy):
    section("P5c-02: huesos con comillas en el nombre")
    purge(bpy)
    name = 'hue"so'
    obj = rig(bpy, "cosa", bones=(name,))
    client = live_client("pose")
    for action in ("start", "update"):
        client.apply(pose_message(action, bone=name))
    bpy.context.scene.frame_set(5)
    bpy.context.view_layer.update()
    check(tuple(obj.pose.bones[name].location) == (9, 2, 3), "siguen al Host")
    client.apply(pose_message("end", bone=name))
    check(tuple(obj.pose.bones[name].location) == (0, 0, 0), "y vuelven")
    purge(bpy)


def pose_both(bpy, *rigs):
    """Pose Mode in all of them, with every bone selected."""
    bpy.context.view_layer.update()
    for obj in bpy.context.view_layer.objects:
        obj.select_set(obj in rigs)
    bpy.context.view_layer.objects.active = rigs[0]
    bpy.ops.object.mode_set(mode='POSE')
    bpy.ops.pose.select_all(action='SELECT')


def several_armatures(bpy):
    section("P5c-03: huesos de varias armaduras a la vez (AC-F5C-33)")
    from multi_user import live_sync
    purge(bpy)
    # The same names in both
    rigs = [rig(bpy, "A"), rig(bpy, "B")]
    pose_both(bpy, *rigs)
    for number, obj in enumerate(rigs, 1):
        for bone in obj.pose.bones:
            bone.location.x = number
    bpy.context.view_layer.update()
    wire = Wire(live_sync)
    streamer = live("pose").HostPoseStreamer()
    streamer.tick(wire)
    updates = [m for m in wire.sent if m["action"] == "update"]
    check(sorted((m["armature_uuid"], len(m["bones"])) for m in updates)
          == [("A", 2), ("B", 2)], "un mensaje por armadura, con sus huesos")
    check({(m["armature_uuid"], bone["location"][0]) for m in updates
           for bone in m["bones"]} == {("A", 1), ("B", 2)},
          "cada hueso con su pose, aunque se llamen igual")
    wire.engine._drain_inbox()
    check(all(len(keys(obj)) == 18 for obj in rigs), "el Cliente ve las dos")

    wire.sent.clear()
    bpy.context.view_layer.objects.active = rigs[1]
    streamer._last_send = 0
    streamer.tick(wire)
    check(not any(m["action"] == "end" for m in wire.sent)
          and len(streamer._items) == 4,
          "cambiar de armadura activa no corta la otra")
    bpy.ops.object.mode_set(mode='OBJECT')
    streamer.tick(wire)
    wire.engine._drain_inbox()
    check(not any(keys(obj) for obj in rigs), "y al salir no queda nada")
    purge(bpy)


def exact_turns(bpy):
    section("P5c-03: los giros llegan exactos (AC-F5C-24)")
    from math import pi
    from multi_user import live_sync
    from multi_user.bl_types import bl_object
    for angle in (pi, 1.5 * pi, -1.5 * pi, 7 * pi):
        name = f"{round(angle * 180 / pi)} grados"
        purge(bpy)
        posed, box = rig(bpy, "rig"), empty(bpy, "caja")
        bpy.context.view_layer.update()
        for obj in bpy.context.view_layer.objects:
            obj.select_set(obj == box)
        bpy.context.view_layer.objects.active = box
        box.rotation_mode = 'XYZ'
        box.rotation_euler = (angle, 0.1, 0)
        for bone in posed.pose.bones:
            bone.rotation_euler = (angle, 0.1, 0)
        bpy.context.view_layer.update()
        seen = {}
        for half, obj in (("object_transform", box), ("pose", posed)):
            if half == "pose":
                pose_both(bpy, posed)
            wire = Wire(live_sync)
            live(half).__dict__[{
                "pose": "HostPoseStreamer",
                "object_transform": "HostObjectStreamer"}[half]]().tick(wire)
            wire.engine._drain_inbox()
            seen[half] = [
                points[0][1] for (path, index), points in keys(obj).items()
                if path.endswith("rotation_euler") and index == 0]
        bpy.ops.object.mode_set(mode='OBJECT')
        check(all(values and all(abs(value - angle) < 1e-5
                                 for value in values)
                  for values in seen.values()), f"{name}: en vivo")
        purge(bpy)
        box = empty(bpy, "caja")
        box.rotation_euler = (angle, 0.1, 0)
        data = bl_object.dump_settings(box)
        box.rotation_euler = (0, 0, 0)
        bl_object.load_transform(data, box)
        check(abs(box.rotation_euler.x - angle) < 1e-5,
              f"{name}: y el dato definitivo de un objeto")

    data["transforms"]["rotation"] = [2, 2, 2]
    bl_object.load_transform(data, box)
    turned = box.rotation_euler.x
    data["transforms"].pop("rotation")
    bl_object.load_transform(data, box)
    check(box.rotation_euler.x == turned,
          "si no es el de la matriz, o no llega, vale la matriz")

    import mathutils
    turn = mathutils.Quaternion((0, 0, 1), 1.0)
    values = live("transform").channel_values(
        SimpleNamespace(rotation_mode='QUATERNION'),
        {"location": (0, 0, 0), "scale": (1, 1, 1),
         "rotation_mode": 'AXIS_ANGLE', "rotation": (1.0, 0, 0, 1)})[1]
    check(near(list(values), list(turn)),
          "un modo de rotacion se convierte bien en otro")
    purge(bpy)


def parts_of_an_instant(bpy):
    section("P5c-03: mensajes por instante (AC-F5C-07)")
    from multi_user import live_sync
    purge(bpy)
    obj = rig(bpy, "rig", bones=[f"h{index}" for index in range(10)])
    pose_both(bpy, obj)
    transform = live("transform")
    for wanted, sizes in ((1, [10]), (2, [5, 5]), (3, [4, 4, 2]),
                          (4, [3, 3, 3, 1])):
        wire = Wire(live_sync)
        with mock.patch.object(transform, "MESSAGES_PER_UPDATE", wanted):
            live("pose").HostPoseStreamer().tick(wire)
        wire.engine._drain_inbox()
        check([len(m["bones"]) for m in wire.sent if m["action"] == "update"]
              == sizes and len(keys(obj)) == 90, f"con {wanted}: {sizes}")
        wire.engine._reset_clients()
    purge(bpy)


def other_add_on(bpy):
    section("P5c-03: otra version del add-on (AC-F5C-25)")
    from multi_user import live_sync
    from multi_user.utils import get_version
    ours = {"version": get_version(), "format": live_sync.FORMAT}
    for name, greeting, warned, shown in (
            ("la misma", hello(**ours), False, True),
            ("otra version", hello(format=ours["format"], version="0.9"),
             "0.9", True),
            ("otro formato", hello(version=ours["version"], format=99),
             "99", False),
            ("sin saludo", None, "older", False)):
        purge(bpy)
        obj = empty(bpy, "cosa")
        engine = live_sync.LiveSyncEngine()
        engine.receiver = SimpleNamespace(inbox=queue.Queue())
        if greeting:
            engine.receiver.inbox.put(greeting)
        engine.receiver.inbox.put(object_message("update"))
        engine._drain_inbox()
        check(bool(engine._notice) == bool(warned)
              and (not warned or warned in engine._notice
                   and ours["version"] in engine._notice),
              f"{name}: {'avisa con las dos' if warned else 'no avisa'}")
        check(bool(keys(obj)) == shown, f"{name}: "
              f"{'se ve en vivo' if shown else 'no aplica nada en vivo'}")
        engine._notice = None
        if greeting:
            engine.receiver.inbox.put(greeting)
        engine._drain_inbox()
        check(engine._notice is None, f"{name}: un solo aviso")
        engine._reset_clients()
    purge(bpy)

    # Through the sockets
    transport = live("transport")
    broadcaster = transport.LiveSyncBroadcaster(0, hello())
    broadcaster.start()
    receiver = transport.LiveSyncReceiver(
        "127.0.0.1", broadcaster._listener.getsockname()[1])
    receiver.start()
    try:
        check(receiver.inbox.get(timeout=5) == hello(),
              "el saludo es lo primero que llega")
        limit = time.monotonic() + 5  # it is counted just after sending it
        while not broadcaster.joined and time.monotonic() < limit:
            time.sleep(0.01)
        check(broadcaster.joined == 1, "y el Host sabe que ha entrado")
    finally:
        broadcaster.stop()
        receiver.stop()


def back_at_once(bpy):
    section("P5c-03: el keyframe temporal vuelve al momento (AC-F5C-09)")
    from multi_user import live_sync
    for frames in ((), (1, 20)):
        label = "con Action" if frames else "sin Action"
        purge(bpy)
        obj = empty(bpy, "cosa", *frames)
        before = keys(obj)
        if frames:
            obj.animation_data.action.uuid = "a1"
        wire = Wire(live_sync)
        engine = wire.engine
        for action in ("start", "update"):
            wire.broadcast(object_message(action))
        engine._drain_inbox()
        during = keys(obj)
        engine.cleanup()
        gone = keys(obj)
        engine._drain_inbox()
        check(gone == before and near(sorted(keys(obj).items()),
                                      sorted(during.items())),
              f"{label}: tras un Ctrl+Z, sin esperar al Host")
        if frames:
            for curve in curves_of(obj):
                points = curve.keyframe_points
                for point in [p for p in points if abs(p.co.x - 5) < 1e-3]:
                    points.remove(point)
            with mock.patch.object(live_sync, "engine", engine):
                live_sync.invalidate_overlays("llega", {"a1"})
            engine._drain_inbox()
            check(5 in [round(p.co.x) for p in curves_of(obj)[0]
                        .keyframe_points], f"{label}: tras llegar la Action")
        wire.broadcast(object_message("end"))
        engine._drain_inbox()
        engine.cleanup()
        engine._drain_inbox()
        check(keys(obj).keys() == before.keys() and not engine.clients[
            "object_transform"].pending(), f"{label}: y si acabo, no vuelve")

        # The connection was lost, and the end with it
        for action in ("start", "update"):
            wire.broadcast(object_message(action))
        engine._drain_inbox()
        wire.broadcast(hello())
        engine._drain_inbox()
        check(keys(obj).keys() == before.keys() and engine.clients[
            "object_transform"].state == live_sync.IDLE,
              f"{label}: al reconectar no queda ninguno perdido")
    purge(bpy)


def channel_off(bpy):
    section("P5c-03: apagar Pose Live Sync en el Host")
    from multi_user import live_sync
    purge(bpy)
    obj = empty(bpy, "cosa")
    bpy.context.view_layer.update()
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    wire = Wire(live_sync)
    host = live_sync.LiveSyncEngine()
    host.broadcaster, host._is_host = wire, True
    enabled = [True]
    with mock.patch.object(host, "_sync_transport", lambda: True), \
            mock.patch.object(host, "_runtime_settings", lambda:
                              SimpleNamespace(pose_live_sync=enabled[0])):
        host._tick()
        wire.engine._drain_inbox()
        shown = bool(keys(obj))
        enabled[0] = False
        host._tick()
        wire.engine._drain_inbox()
    check(shown and not keys(obj), "el Cliente retira el keyframe temporal")
    purge(bpy)


def channel_recovers(bpy):
    section("P5c-03: el canal se recupera solo (AC-F5C-34)")
    import socket
    from multi_user import live_sync
    busy = socket.socket()
    busy.bind(("0.0.0.0", 0))
    busy.listen(1)
    port = busy.getsockname()[1]
    clock = [100.0]
    for host in (True, False):
        engine = live_sync.LiveSyncEngine()
        side = "Host" if host else "Cliente"
        with mock.patch.object(engine, "_endpoint_for_session",
                               lambda: (host, "127.0.0.1", port)), \
                mock.patch.object(live_sync, "time", SimpleNamespace(
                    monotonic=lambda: clock[0])), \
                mock.patch.object(live_sync.logging, "warning") as warning:
            if host:
                tried = []
                for _ in range(20):
                    clock[0] += 1
                    with mock.patch.object(
                            live_sync, "LiveSyncBroadcaster",
                            side_effect=live_sync.LiveSyncBroadcaster) as made:
                        engine._sync_transport()
                    tried.append(made.called)
                check(sum(tried) == 4, "puerto ocupado: reintenta cada 5 s")
                check(warning.call_count == 1, "con un solo aviso")
                busy.close()
                clock[0] += 5
                check(engine._sync_transport(), "y al quedar libre, abre")
            else:
                engine._sync_transport()
            end = engine.broadcaster or engine.receiver
            check(engine._sync_transport()
                  and end is (engine.broadcaster or engine.receiver),
                  f"{side}: mientras funciona no se toca")
            with mock.patch.object(type(end), "alive", False):
                engine._sync_transport()
            new = engine.broadcaster or engine.receiver
            check(new is not None and new is not end and new.alive,
                  f"{side}: si su hilo muere, abre otro")
            engine.shutdown()


def falling_behind(bpy):
    section("P5c-03: un Cliente que no da abasto")
    from multi_user import interaction_registry, live_sync
    adapter = live("adapter")

    def update(frame, *bones):
        return {"channel": adapter.CHANNEL, "action": "update",
                "armature_uuid": "cosa", "frame": frame, "bones": [
                    {"bone_name": bone, "location": (frame, 2, 3),
                     "rotation_mode": "XYZ", "rotation": (0, 0, 0),
                     "scale": (1, 1, 1)} for bone in bones]}

    batch = [update(5, "uno", "dos"), pose_message("end", bone="tres"),
             update(6, "uno"), update(7, "uno")]
    left = live_sync.LiveSyncEngine._coalesce(batch)
    check([(m["action"], m["bone_name"], m["frame"]) for m in left]
          == [("update", "dos", 5), ("end", "tres", 5), ("update", "uno", 7)],
          "de cada hueso, solo lo ultimo, y en orden")
    check(live_sync.LiveSyncEngine._coalesce(left) == left,
          "ya repartido, se queda igual")
    check(interaction_registry.split(update(5, "uno"), {
        ("pose", "cosa", "uno")}) == [], "lo sustituido ni se reparte")

    # As they come through the socket
    transport = live("transport")
    whole = [transport.Replacing(update(frame, "uno", "dos"))
             for frame in (1, 2, 3)]
    other = transport.Replacing(update(4, "tres"))
    other.number = 8
    raw = b"".join(map(transport.encode_message, [
        *whole[:2], pose_message("end", bone="uno"), other, whole[2]]))
    check(transport.FrameDecoder().feed(raw)[0]["bones"][0]["location"]
          == [1, 2, 3], "se pueden leer todos")
    kept = transport.FrameDecoder(keep=True).feed(raw)
    with mock.patch.object(live_sync, "decode_message",
                           wraps=transport.decode_message) as decoded:
        read = live_sync.LiveSyncEngine._read(kept)
    check([(m["action"], m["frame"]) for m in read]
          == [("end", 5), ("update", 4), ("update", 3)]
          and decoded.call_count == 2, "los sustituidos ni se leen")
    check(live_sync.LiveSyncEngine._read([b"=\0\0\0\1roto", other]) == [other],
          "uno roto no estropea los otros")


class Peers:
    """An Action in the Host and its copy in a Client, each with its half of
    the type, in the same Blender."""

    def __init__(self, bpy, make, *frames):
        from multi_user import live_sync
        from multi_user.bl_types.bl_action import BlAction
        from replication.constants import UP
        purge(bpy)
        self.bpy, self.load, self.dump = bpy, BlAction.load, BlAction.dump
        self.keys, self.live_sync = live("action_keys"), live_sync
        self.source = make(bpy, "host", *frames)
        self.copy = make(bpy, "copia", *frames)
        self.host_action = self.source.animation_data.action
        self.action = self.copy.animation_data.action
        for action in (self.host_action, self.action):
            action.uuid = "accion"
            for slot in action.slots:
                slot.name_display = "ranura"
        self.nodes = [SimpleNamespace(
            uuid="accion", instance=action, state=UP, owner="yo", data=None)
            for action in (self.host_action, self.action)]
        self.commit()
        self.receive()
        self.streamer = self.keys.HostKeyStreamer()
        self.wire = Wire(live_sync)
        self.client = self.wire.engine.clients["action_keys"]
        self.dragging = True

    def side(self, number):
        repository = SimpleNamespace(
            username="yo", graph={"accion": self.nodes[number]})
        return mock.patch.object(
            self.keys, "session", SimpleNamespace(repository=repository))

    def commit(self):
        self.nodes[0].data = self.dump(self.host_action)

    def receive(self):
        """The commit gets to the Client."""
        self.nodes[1].data = self.nodes[0].data
        self.load(self.nodes[1].data, self.action)

    def tick(self, report=True, finished=False):
        self.bpy.context.view_layer.update()
        with self.side(0), mock.patch.object(
                self.keys, "editing_keyframes", lambda: self.dragging):
            held = report and self.streamer.reported(
                self.host_action, finished)
            self.streamer._next = 0
            for drag in self.streamer._drags.values():
                drag.started = drag.read = drag.read_all = -1e9
            self.streamer.tick(self.wire)
        with self.side(1):
            self.client._next = self.wire.engine._rest_until = 0
            self.wire.engine._drain_inbox()
        return held

    def rows(self, number):
        obj = (self.source, self.copy)[number]
        return [self.keys.read_rows(curve.keyframe_points).tolist()
                for curve in curves_of(obj)]

    def equal(self):
        return near(self.rows(0), self.rows(1))


def move(obj, picked, change):
    """As an operator would: each picked keyframe, then in order."""
    for curve in curves_of(obj):
        for point in curve.keyframe_points:
            point.select_control_point = round(point.co.x) in picked
        for point in curve.keyframe_points:
            if point.select_control_point:
                change(point)
        curve.update()


def shift(x, y=0):
    def change(point):
        for vector in (point.co, point.handle_left, point.handle_right):
            vector.x += x
            vector.y += y
    return change


def keys_follow(bpy):
    section("P5c-04: los keyframes arrastrados se ven en el Cliente "
            "(AC-F5C-10 y 11)")
    for label, make in (("objeto", empty), ("huesos", rig)):
        peers = Peers(bpy, make, 1, 10, 20, 30)
        types = ('BEZIER', 'ELASTIC', 'CONSTANT', 'LINEAR')
        for curve in curves_of(peers.source):
            for point, name in zip(curve.keyframe_points, types):
                point.interpolation, point.period = name, len(name)
        peers.commit()
        peers.receive()
        before = peers.rows(1)
        peers.tick()
        check(not peers.wire.sent, f"{label}: sin cambios no viaja nada")
        move(peers.source, {10}, shift(3, 2))
        check(peers.tick(), f"{label}: durante el arrastre no hay commit")
        check(peers.equal() and peers.rows(1) != before,
              f"{label}: se mueven en tiempo y en valor")
        move(peers.source, {13}, shift(12))
        peers.tick()
        check(peers.equal(), f"{label}: al pasar por encima de otro, cada uno "
              "conserva su interpolacion")

        def turn(point):
            point.handle_left_type = point.handle_right_type = 'FREE'
            point.handle_right = (point.co.x + 2, point.co.y + 5)
        move(peers.source, {25}, turn)
        peers.tick()
        check(peers.equal(), f"{label}: tambien las asas y su tipo")
        sent = len(peers.wire.sent)
        peers.tick(report=False)
        check(len(peers.wire.sent) == sent, f"{label}: quieto no se reenvia")

        for curve in curves_of(peers.source):
            curve.keyframe_points.remove(curve.keyframe_points[0])
        peers.tick()
        check(peers.equal(), f"{label}: tambien si alguno desaparece")
    purge(bpy)


def keys_dropped(bpy):
    section("P5c-04: al soltar y al cancelar (AC-F5C-12 y 13)")
    peers = Peers(bpy, rig, 1, 10, 20)
    before = peers.rows(1)
    move(peers.source, {10}, shift(3))
    peers.tick()
    dropped = peers.rows(1)
    peers.dragging = False
    peers.tick(report=False)
    check(peers.wire.sent[-1]["action"] == "end"
          and not peers.wire.sent[-1]["is_cancelled"]
          and peers.rows(1) == dropped, "al soltar se queda lo que se ve")
    check(peers.streamer.handed_off() == {"accion"}
          and not peers.streamer.handed_off(),
          "y se pide el commit, por si Blender no avisa")
    peers.commit()
    peers.receive()
    with peers.side(1):
        peers.client.invalidate_overlays("llega", {"accion"})
    check(peers.equal() and near(peers.rows(1), dropped)
          and peers.client.state == peers.live_sync.IDLE
          and not peers.client._last, "llega el definitivo, y es igual")

    # Onto another keyframe: Blender removes it when they are dropped
    def chosen():
        return {round(point.co.x) for curve in curves_of(peers.copy)
                for point in curve.keyframe_points
                if point.select_control_point}
    for curve in curves_of(peers.copy):
        for point in curve.keyframe_points:
            point.select_control_point = round(point.co.x) == 1
    peers.dragging = True
    move(peers.source, {13}, shift(7))
    peers.tick()
    for curve in curves_of(peers.source):
        points = curve.keyframe_points
        if len(points) > 2:
            points.remove(next(p for p in points if round(p.co.x) == 20
                               and not p.select_control_point))
    peers.dragging = False
    peers.tick(report=False)
    check(peers.equal() and [row[0] for row in peers.rows(1)[0]] == [1, 20],
          "sobre otro keyframe, lo sustituye")
    check(chosen() == {1}, "el Cliente conserva lo que tiene seleccionado")
    peers.client._deadlines["accion"] -= 11
    peers.tick(report=False)
    check(near(peers.rows(1), dropped) and chosen() == {1},
          "sin noticias en 10 s, vuelve atras")

    peers = Peers(bpy, rig, 1, 10, 20)
    before = peers.rows(1)
    move(peers.source, {10}, shift(3, 1))
    peers.tick()
    move(peers.source, {13}, shift(-3, -1))
    peers.dragging = False
    peers.tick()
    check(peers.wire.sent[-1]["is_cancelled"] and peers.rows(1) == before
          and not peers.client._shown, "al cancelar queda exactamente igual")
    check(not peers.streamer.handed_off(), "y no hay commit")
    purge(bpy)


def keys_dropped_twice(bpy):
    section("P5c-04: otro arrastre antes de que llegue el commit del primero")
    peers = Peers(bpy, rig, 1, 10, 20)

    def drag(frame, x):
        peers.dragging = True
        move(peers.source, {frame}, shift(x, 1))
        peers.tick()

    def drop():
        peers.dragging = False
        peers.tick(report=False)
        peers.commit()  # but it takes a while to arrive
        return peers.nodes[0].data

    def arrives(data):
        peers.nodes[1].data = data
        peers.load(data, peers.action)
        with peers.side(1):
            peers.client.invalidate_overlays("llega", {"accion"})

    drag(10, 3)
    first = drop()
    drag(13, 2)
    check(peers.equal(), "el segundo tambien se ve en vivo")
    arrives(first)
    check(peers.equal(), "llega el primero, y sigue viendose el segundo")
    drag(15, 1)
    second = drop()
    check(peers.equal() and peers.client._deadlines, "al soltarlo tambien")
    drag(16, -2)
    third = drop()
    check(peers.equal(), "y un tercero")
    arrives(second)
    check(peers.equal() and peers.client._deadlines,
          "llega el segundo, y no se ve")
    arrives(third)
    check(peers.equal() and not peers.client._last, "llega el ultimo")
    purge(bpy)


def keys_and_pose(bpy):
    section("P5c-04: con el keyframe temporal en las mismas curvas "
            "(AC-F5C-14 y 16)")
    peers = Peers(bpy, rig, 1, 10, 20)
    before = peers.rows(1)

    def temporary(frame=5):
        return [[row for row in curve if round(row[0]) == frame]
                for curve in peers.rows(1)]

    def pose(action, **data):
        peers.wire.broadcast(pose_message(action, "copia", **data))
        peers.tick(report=False)

    pose("start")
    pose("update")
    before_drag = [bool(row) for row in temporary()]
    move(peers.source, {10}, shift(3))
    peers.tick()
    check([bool(row) for row in temporary()] == before_drag
          and any(before_drag), "sigue ahi durante el arrastre")
    move(peers.source, {13}, shift(-9))
    pose("update", x=7.0)
    peers.tick()
    check(temporary()[0][0][1] == 7 and all(
        round(point.co.x) in (1, 4, 5, 20)
        for curve in list(curves_of(peers.copy))[:3]
        for point in curve.keyframe_points), "y se mueven los dos")
    pose("end")
    check(peers.equal(), "al deseleccionar quedan los del Host, exactos")

    pose("start")
    pose("update")
    with peers.side(1):
        peers.wire.engine.cleanup()
    check(near(peers.rows(1), before), "con Ctrl+Z en el Cliente se retira todo")
    peers.tick(report=False)
    pose("end")
    check(peers.equal(), "y vuelve al momento")
    peers.wire.joined += 1
    peers.wire.sent.clear()
    peers.tick(report=False)
    check(len(peers.wire.sent) == 1 and peers.equal(),
          "si entra otro Cliente, le llega lo que lleva movido")
    peers.wire.engine._reset_clients()
    check(near(peers.rows(1), before) and not peers.client._last,
          "si sale, ya sin sesion, no queda nada a medias")
    purge(bpy)


def keys_of_several_actions(bpy):
    section("P5c-04: el Dope Sheet avisa de todas las Actions que muestra")
    peers = Peers(bpy, rig, 1, 10, 20)
    streamer, keys = peers.streamer, peers.keys
    others = []
    for number in range(4):
        action = empty(bpy, f"otro{number}", 1, 10).animation_data.action
        action.uuid = f"otra{number}"
        others.append(action)
        peers.nodes[0].instance.update_tag()
    graph = {action.uuid: SimpleNamespace(
        uuid=action.uuid, instance=action, state=peers.nodes[0].state,
        owner="yo", data=peers.dump(action)) for action in others}
    graph["accion"] = peers.nodes[0]
    repository = SimpleNamespace(username="yo", graph=graph)
    with mock.patch.object(keys, "session", SimpleNamespace(
            repository=repository)), mock.patch.object(
                keys, "editing_keyframes", lambda: True):
        end, sent = time.monotonic() + 1.0, 0
        while time.monotonic() < end:
            move(peers.source, {10}, shift(0, 0.1))
            for action in [*others, peers.host_action]:
                streamer.reported(action, False)
            before = len(peers.wire.sent)
            streamer.tick(peers.wire)
            sent += len(peers.wire.sent) > before
            time.sleep(0.01)
    check(sent >= 5, f"la editada viaja aunque las otras no cambien ({sent})")
    check({m.get("action_uuid") for m in peers.wire.sent} == {"accion"},
          "y las otras no")
    check(all(not drag.widened or drag.selected
              for drag in streamer._drags.values()), "sin leer de mas")
    purge(bpy)


def keys_of_another_commit(bpy):
    section("P5c-04: si la curva no es la misma, no se toca")
    peers = Peers(bpy, empty, 1, 10, 20)
    move(peers.source, {20}, shift(5))
    peers.commit()  # not received yet
    before = peers.rows(1)
    move(peers.source, {10}, shift(3))
    peers.tick()
    check(peers.rows(1) == before, "el Cliente espera a la version que falta")
    peers.receive()
    with peers.side(1):
        peers.client.invalidate_overlays("llega", {"accion"})
    peers.tick(report=False)
    check(peers.equal(), "y al llegar, se pone al dia")
    peers = Peers(bpy, empty, 1, 10, 20)
    curves_of(peers.copy)[0].keyframe_points[1].co.x = 12
    move(peers.source, {10}, shift(3))
    peers.tick()
    check([row[0] for row in peers.rows(1)[0]] == [1, 12, 20]
          and near(peers.rows(0)[1:], peers.rows(1)[1:]),
          "ni la que el Cliente ha cambiado")
    peers = Peers(bpy, empty, 1, 10, 20)
    before = peers.rows(1)
    move(peers.source, {10}, shift(3))
    drag = peers.keys.Drag(peers.nodes[0].data)
    drag.follow(range(3))
    good = {"channel": "live_sync", "kind": "action_keys", "action": "update",
            "action_uuid": "accion", "block": 0, **drag.blocks[0].changes(
                peers.keys.find_curves(peers.host_action), True)}
    others = peers.keys.pack(peers.keys.np.zeros(3, "uint32"))
    for change in ({"values": "AAAA"}, {"at": "%%"}, {"columns": [99]},
                   {"counts": "AAAAAA=="}, {"signatures": others},
                   {"curves": others[:8]}, {"block": None, "curves": None}):
        peers.client.reset()
        peers.wire.engine.receiver.inbox.put({**good, **change})
        with peers.side(1):
            peers.client._next = 0
            peers.wire.engine._drain_inbox()
        check(peers.rows(1) == before, f"un mensaje roto no rompe nada: "
              f"{list(change)[0]}")
    purge(bpy)


def keys_without_operator(bpy):
    section("P5c-04: valores del panel y deslizadores (AC-F5C-27)")
    transform = live("transform")
    for expected, name in ((True, "GRAPH_OT_breakdown"),
                           (True, "GRAPH_OT_blend_to_neighbor"),
                           (False, "GRAPH_OT_select_box"),
                           (False, "GRAPH_OT_cursor_set"),
                           (False, "POSE_OT_breakdown")):
        window = SimpleNamespace(
            modal_operators=[SimpleNamespace(
                bl_idname=name, properties=SimpleNamespace(mode=""))],
            screen=SimpleNamespace(areas=[]))
        with mock.patch.object(transform, "bpy", SimpleNamespace(
                context=SimpleNamespace(window_manager=SimpleNamespace(
                    windows=[window])))):
            check(transform.editing_keyframes() == expected, name)

    peers = Peers(bpy, empty, 1, 10, 20)
    peers.dragging = False
    move(peers.source, {10}, shift(0, 1))
    check(not peers.tick(), "un cambio suelto se envia como siempre")
    peers.commit()
    peers.receive()
    for _ in range(3):
        move(peers.source, {10}, shift(0, 1))
        check(peers.tick() and peers.equal(), "al arrastrar un valor, en vivo")
    # Each step takes 2 s in a heavy scene: Blender does nothing meanwhile
    peers.streamer._ticked -= 2
    move(peers.source, {10}, shift(0, 1))
    check(peers.tick() and peers.equal(), "tambien si cada paso tarda 2 s")
    peers.streamer._ticked -= 2
    peers.tick(report=False)
    check("accion" in peers.streamer._drags,
          "y un bloqueo de Blender no da el arrastre por terminado")
    move(peers.source, {10}, shift(0, 1))
    check(not peers.tick(finished=True), "si termina un operador, se envia")
    drag = peers.streamer._drags["accion"]
    drag.edited -= 2
    peers.tick(report=False)
    check(peers.streamer.handed_off() == {"accion"}
          and not peers.streamer._drags, "al soltar, un commit")
    purge(bpy)


def reload_not_seen(bpy):
    section("P5c-04b: al llegar el commit, el keyframe temporal no parpadea")
    from multi_user import live_sync, timers
    from multi_user.bl_types.bl_action import BlAction
    from replication.constants import FETCHED, STATE_ACTIVE, UP
    for label, make, message in (("objeto", empty, object_message),
                                 ("hueso", rig, pose_message)):
        purge(bpy)
        obj = make(bpy, "cosa", 1, 20)
        action = obj.animation_data.action
        action.uuid = "accion"
        data = dict(BlAction.dump(action), type_id="Action")
        wire = Wire(live_sync)
        for what in ("start", "update"):
            wire.broadcast(message(what))
        wire.engine._drain_inbox()
        during = exact(obj)

        node = SimpleNamespace(uuid="accion", instance=action, state=FETCHED,
                               owner="yo", data=data, dependencies=())
        graph = mock.MagicMock(wraps={"accion": node})
        graph.rbfs_from = lambda uuid: [uuid]
        session = mock.MagicMock(state=STATE_ACTIVE)
        session.repository.graph = graph
        session.repository.rdp.get_implementation = lambda _: BlAction
        loaded = []

        def apply(*_, **__):
            BlAction.load(data, action)
            loaded.append(exact(obj))
            node.state = UP

        with mock.patch.object(timers, "session", session), \
                mock.patch.object(timers.porcelain, "apply", apply), \
                mock.patch.object(live_sync, "engine", wire.engine):
            timers.ApplyTimer().execute()
        check(len(loaded) == 1 and not near(loaded[0], during),
              f"{label}: la carga lo quita")
        check(near(exact(obj), during),
              f"{label}: y vuelve antes de que Blender dibuje")
        wire.broadcast(message("end"))
        wire.engine._drain_inbox()
        check(near(exact(obj), loaded[0]), f"{label}: al acabar, se retira")
    purge(bpy)


def nothing_read_meanwhile(bpy):
    section("P5c-04b: con un deslizador no se lee nada mas en cada paso")
    from multi_user import handlers, live_sync
    from replication.constants import STATE_ACTIVE
    purge(bpy)
    obj = empty(bpy, "cosa", 1, 20)
    action = obj.animation_data.action
    action.uuid = "accion"
    published, held = [], set()
    nodes = {item.uuid: SimpleNamespace(
        uuid=item.uuid, instance=item, data={}, owner="yo")
        for item in (obj, action)}
    session = mock.MagicMock(state=STATE_ACTIVE)
    session.repository.username = "yo"
    session.repository.graph = nodes

    def step():
        """Whether anything is read when the keyframes change."""
        del published[:]
        for curve in curves_of(obj):
            curve.keyframe_points[0].co.y += 1
        action.update_tag()
        posts = bpy.app.handlers.depsgraph_update_post
        posts.append(handlers.on_scene_update)
        bpy.context.view_layer.update()
        posts.remove(handlers.on_scene_update)
        return bool(published)

    def settled():
        del published[:]
        handlers._last_frame_change = -1e9
        while handlers.publish_deferred() == 0.0:
            pass
        return {item.uuid for item in published}

    with mock.patch.object(handlers, "session", session), \
            mock.patch.multiple(
                live_sync, is_host=lambda: True, is_dragging=lambda: True,
                is_holding=lambda: bool(held),
                reported=lambda *_, **__: set(held)), \
            mock.patch.object(handlers, "frame_changed", lambda _: False), \
            mock.patch.object(handlers, "only_animated", lambda _: False), \
            mock.patch.object(handlers, "publish",
                              lambda items, *_: published.extend(items)), \
            mock.patch.object(handlers, "publish_scene_graph"):
        handlers.forget_deferred()
        held.add("accion")
        check(not any(step() for _ in range(3)), "Breakdown: no se lee nada")
        check(not settled(), "ni mientras sigue en curso")
        held.clear()
        live_sync.is_dragging = lambda: False
        check(settled() == {"cosa"}, "al soltar, lo que han movido")

        live_sync.is_dragging = lambda: True
        step()
        live_sync.is_dragging = lambda: False
        check(settled() == {"accion", "cosa"},
              "sin el canal en vivo, tambien los keyframes")

        held.add("accion")
        check(not step() and not settled(), "valor del panel: tampoco")
        held.clear()
        check(settled() == {"cosa"}, "y al terminar, lo que ha movido")
        check(step(), "un cambio suelto se envia como siempre")
        handlers.forget_deferred()
    purge(bpy)


def main():
    workdir = bootstrap()
    import bpy
    import addon_utils
    addon_utils.enable(PACKAGE_NAME, default_set=True, persistent=True)
    from multi_user import live_sync
    live_sync.QUICK = 60  # however slow this machine is, nothing waits

    for test in (types_apart, type_by_registering, same_messages, one_place,
                 exact_curves, less_work, close_frames, without_action,
                 dragged_away, selection_kept, nodes_with_default_names,
                 nothing_selected, final_without_animation,
                 incoming_action, dragging_waits, applying_rests,
                 elastic_period, odd_names,
                 several_armatures, exact_turns, parts_of_an_instant,
                 other_add_on, back_at_once, channel_off, channel_recovers,
                 falling_behind,
                 keys_follow, keys_dropped, keys_dropped_twice,
                 keys_and_pose,
                 keys_of_several_actions, keys_of_another_commit,
                 keys_without_operator, reload_not_seen,
                 nothing_read_meanwhile):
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
