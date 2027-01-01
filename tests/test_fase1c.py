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

"""Phase 1c verification harness (D-57, object_transform live).

    blender --background --factory-startup --python tests/test_fase1c.py

Covers ORDEN-FASE-1C v1.0 criteria AC-F1C-01..09 (scripted part):
  registry active (AC-16), Host start/update/end + multi-object, VP-19
  suppression gate (is_streaming covers object drag), reversible object overlay
  (cancel restores / confirm cleans / deselect cleans), temporary object Action
  without slots[0] fallback (D-60 analog), viewer timeline untouched, pose
  legacy intact, durable invalidate. The interactive two-peer VP-19/VP-20
  counters are exercised by the maintainer in P1C-03.

Look for the final `RESULT: PASS` / `RESULT: FAIL` line.
"""

import importlib
import shutil
import sys
import tempfile
import traceback
from pathlib import Path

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
    workdir = Path(tempfile.mkdtemp(prefix="mu_f1c_"))
    package_dir = workdir / PACKAGE_NAME
    shutil.copytree(
        ADDON_SRC, package_dir,
        ignore=shutil.ignore_patterns(".git", "__pycache__", "tests"),
    )
    wheels = package_dir / "wheels"
    for wheel in sorted(wheels.glob("*.whl")):
        sys.path.insert(0, str(wheel))
    sys.path.insert(0, str(workdir))
    return workdir


def reset_scene(bpy):
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for action in list(bpy.data.actions):
        bpy.data.actions.remove(action)
    for mesh in list(bpy.data.meshes):
        bpy.data.meshes.remove(mesh)
    for armature in list(bpy.data.armatures):
        bpy.data.armatures.remove(armature)


def action_fcurves(bpy, action, obj):
    """Independent reader (does not reuse live_sync._fcurve_container)."""
    from bpy_extras import anim_utils
    slot = obj.animation_data.action_slot
    if slot is None and len(action.slots):
        slot = action.slots[0]
    return anim_utils.action_ensure_channelbag_for_slot(action, slot).fcurves


def build_object(bpy, uuid, with_action=True, assign_slot=True, name="TestObj"):
    if not hasattr(bpy.types.ID, "uuid"):
        bpy.types.ID.uuid = bpy.props.StringProperty(name="UUID", default="")
    reset_scene(bpy)
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    obj.uuid = uuid
    if with_action:
        action = bpy.data.actions.new("TestAction")
        obj.animation_data_create()
        obj.animation_data.action = action
        slot = action.slots.new("OBJECT", obj.name)
        if assign_slot:
            obj.animation_data.action_slot = slot
    return obj


def obj_msg(action, uuid, frame=30, **extra):
    payload = {
        "channel": "live_sync", "kind": "object_transform", "action": action,
        "object_uuid": uuid, "frame": frame,
        "location": (3.0, 0.0, 0.0), "rotation": (1.0, 0.0, 0.0, 0.0),
        "rotation_mode": "QUATERNION", "scale": (1.0, 1.0, 1.0),
    }
    payload.update(extra)
    return payload


def temp_obj_actions(bpy):
    return [a for a in bpy.data.actions if a.name.startswith("TL_obj_overlay_")]


class _FakeBroadcaster:
    def __init__(self):
        self.sent = []
        self.client_count = self.joined = 1

    def broadcast(self, message):
        self.sent.append(message)


# --- AC-F1C-01 / AC-F1C-08: registry (bpy-free) -----------------------------


def test_registry_static(live_sync):
    section("AC-F1C-01/08: InteractionRegistry activo (AC-16) y pose legacy")
    from multi_user import interaction_registry as reg
    from replication import schema

    check(reg.r1_live_kinds() == {"pose", "object_transform", "action_keys"},
          "AC-F1C-01/AC-16: R1 declara pose, object_transform y action_keys")
    check(reg.active_kinds() == {"pose", "object_transform", "action_keys"},
          "AC-F1C-01: object_transform activo en 1c")
    ot = reg.get("object_transform")
    check(ot["status"] == "active"
          and ot["host_adapter"] == "HostObjectStreamer"
          and ot["client_adapter"] == "ClientObjectApplier"
          and ot["entity_key"] == ("object_uuid",),
          "AC-F1C-01: descriptor object_transform apunta a las clases y entity_key object_uuid")
    declared = {e["kind"]: e for e in schema.LIVE_INTERACTION_ENTRIES}
    check(declared["object_transform"]["status"] == "active",
          "AC-F1C-01: schema LIVE_INTERACTION_ENTRIES object_transform active")

    legacy = {"channel": "live_sync", "action": "update",
              "armature_uuid": "a", "bone_name": "b"}
    check(reg.accepts(legacy) is True,
          "AC-F1C-08: mensaje legacy de pose sin kind se sigue aceptando (VP-17)")
    check(reg.accepts(obj_msg("update", "o")) is True,
          "AC-F1C-01: object_transform se acepta")
    check(reg.accepts(dict(legacy, kind="shader_slider")) is False,
          "AC-F1C-08: kind desconocido se ignora")
    check(reg.accepts(dict(legacy, channel="other")) is False,
          "AC-F1C-08: canal incorrecto se ignora")
    check(reg.accepts(obj_msg("explode", "o")) is False,
          "AC-F1C-08: acción no declarada se ignora")
    h, c = reg.resolve_adapters_for("object_transform")
    check(h is live("object_transform").HostObjectStreamer and c is live("object_transform").ClientObjectApplier,
          "AC-F1C-01: resolve_adapters_for devuelve las clases existentes")


# --- AC-F1C-02: Host start/update/end + multi-objeto ------------------------


def test_host_streamer(bpy, live_sync):
    section("AC-F1C-02: HostObjectStreamer start/update/end + multi-objeto")
    obj = build_object(bpy, "uuid-host")
    bc = _FakeBroadcaster()
    st = live("object_transform").HostObjectStreamer()
    st._active_objects = lambda: [obj]
    st._active_transform = lambda: object()  # simula operador modal activo
    st.tick(bc)
    starts = [m for m in bc.sent if m["action"] == "start"]
    updates = [m for m in bc.sent if m["action"] == "update"]
    check(st.state == live_sync.INTERACTING, "AC-F1C-02: streamer entra en INTERACTING")
    check(len(starts) == 1 and starts[0]["kind"] == "object_transform"
          and starts[0]["object_uuid"] == "uuid-host",
          "AC-F1C-02: start con kind/object_uuid")
    updates = [one for m in updates for one in m["objects"]]
    check(len(updates) >= 1 and updates[0]["object_uuid"] == "uuid-host"
          and "location" in updates[0] and "rotation_mode" in updates[0],
          "AC-F1C-02: update lleva canales de objeto")
    check(st.transform_active is True,
          "AC-F1C-02: transform_active cierto durante el drag")

    # confirmación: el transform confirmado se escribe en bpy.data
    import mathutils
    obj.matrix_basis = mathutils.Matrix.Translation((5.0, 0.0, 0.0))
    bc.sent.clear()
    st._active_objects = lambda: []
    st.tick(bc)
    ends = [m for m in bc.sent if m["action"] == "end"]
    check(len(ends) == 1 and ends[0]["is_cancelled"] is False,
          "AC-F1C-02: end con is_cancelled=False al confirmar")
    check(st.state == live_sync.IDLE, "AC-F1C-02: streamer vuelve a IDLE")

    # multi-objeto + cancelación
    obj2 = bpy.data.objects.new("TestObj2", bpy.data.meshes.new("m2"))
    bpy.context.scene.collection.objects.link(obj2)
    obj2.uuid = "uuid-host2"
    bc.sent.clear()
    st._active_objects = lambda: [obj, obj2]
    st.tick(bc)
    starts = [m for m in bc.sent if m["action"] == "start"]
    check({m["object_uuid"] for m in starts} == {"uuid-host", "uuid-host2"},
          "AC-F1C-02: multi-objeto emite un start por object_uuid")
    bc.sent.clear()
    st._active_objects = lambda: []
    st.tick(bc)
    ends = [m for m in bc.sent if m["action"] == "end"]
    check(len(ends) == 2 and all(m["is_cancelled"] for m in ends),
          "AC-F1C-02: end por objeto; cancelado si no hubo cambio durable")


# --- AC-F1C-03 / VP-19: puerta de supresión ---------------------------------


def test_vp19_suppression(bpy, live_sync):
    section("AC-F1C-03/VP-19: is_streaming cubre el drag de objeto")
    eng = live_sync.engine
    eng.hosts["pose"].reset()
    eng.hosts["object_transform"].reset()
    check(live_sync.is_streaming() is False, "VP-19: sin stream -> is_streaming False")
    eng.hosts["object_transform"].state = live_sync.INTERACTING
    check(live_sync.is_streaming() is True,
          "VP-19: drag de objeto -> is_streaming True (handlers suprime porcelain)")
    eng.hosts["object_transform"].reset()
    eng.hosts["pose"].state = live_sync.INTERACTING
    check(live_sync.is_streaming() is True,
          "VP-19: drag de pose sigue reportando streaming (sin regresión)")
    eng.hosts["pose"].reset()
    check(live_sync.is_streaming() is False, "VP-19: reset -> False")


# --- AC-F1C-04 / AC-F1C-07: overlay reversible, timeline intacto ------------


def test_client_with_action(bpy, live_sync):
    section("AC-F1C-04/07: overlay en Action utilizable; cancel restaura; timeline intacto")
    obj = build_object(bpy, "uuid-with")
    original = obj.animation_data.action
    bpy.context.scene.frame_current = 1
    ap = live("object_transform").ClientObjectApplier()
    ap.apply(obj_msg("start", "uuid-with"))
    ap.apply(obj_msg("update", "uuid-with"))
    check(not temp_obj_actions(bpy), "AC-F1C-06: sin Action temporal cuando hay Action utilizable")
    check(obj.animation_data.action is original, "AC-F1C-07: Action gobernante intacta")
    fc = action_fcurves(bpy, original, obj).find("location", index=0)
    check(fc is not None and any(abs(p.co.x - 30) < 1e-4 and abs(p.co.y - 3.0) < 1e-4
                                 for p in fc.keyframe_points),
          "AC-F1C-04: keyframe temporal de location al frame del Host con su valor")
    check(bpy.context.scene.frame_current == 1,
          "AC-F1C-07: el timeline del Cliente no se mueve (overlay al frame del Host)")
    ap.apply(obj_msg("end", "uuid-with", is_cancelled=True))
    fc = action_fcurves(bpy, original, obj).find("location", index=0)
    check(fc is None or not len(fc.keyframe_points),
          "AC-F1C-04: cancel elimina el keyframe temporal (sin huérfano)")
    ap.cleanup()


def test_client_confirm_cleans(bpy, live_sync):
    section("AC-F1C-04: confirmar sin key real limpia el overlay (permanencia solo por porcelain)")
    obj = build_object(bpy, "uuid-confirm")
    ap = live("object_transform").ClientObjectApplier()
    ap.apply(obj_msg("start", "uuid-confirm"))
    ap.apply(obj_msg("update", "uuid-confirm"))
    ap.apply(obj_msg("end", "uuid-confirm", is_cancelled=False))
    fc = action_fcurves(bpy, obj.animation_data.action, obj).find("location", index=0)
    check(fc is None or not len(fc.keyframe_points),
          "AC-F1C-04: confirmar sin keyframe real del Host no deja key permanente")
    check(ap.state == live_sync.IDLE, "AC-F1C-04: applier vuelve a IDLE")
    ap.cleanup()


# --- AC-F1C-06: Action temporal de objeto (D-60 analog) ---------------------


def test_client_temp_action(bpy, live_sync):
    section("AC-F1C-06: sin Action -> Action temporal de objeto + limpieza")
    obj = build_object(bpy, "uuid-noaction", with_action=False)
    ap = live("object_transform").ClientObjectApplier()
    ap.apply(obj_msg("start", "uuid-noaction"))
    ap.apply(obj_msg("update", "uuid-noaction"))
    temps = temp_obj_actions(bpy)
    check(len(temps) == 1, "AC-F1C-06: exactamente un Action temporal de objeto")
    check(obj.animation_data.action is temps[0],
          "AC-F1C-06: Action temporal asignado al objeto")
    fc = action_fcurves(bpy, temps[0], obj).find("location", index=0)
    check(fc is not None and any(abs(p.co.x - 30) < 1e-4 and abs(p.co.y - 3.0) < 1e-4
                                 for p in fc.keyframe_points),
          "AC-F1C-06: keyframe temporal al frame del Host")
    ap.apply(obj_msg("end", "uuid-noaction", is_cancelled=True))
    check(not temp_obj_actions(bpy), "AC-F1C-06: Action temporal eliminado al terminar")
    check(obj.animation_data.action is None, "AC-F1C-06: Action previo (None) restaurado")
    ap.cleanup()


def test_client_ki09_no_slot(bpy, live_sync):
    section("AC-F1C-06: Action con slots pero action_slot=None -> NO slots[0]")
    obj = build_object(bpy, "uuid-ki09", with_action=True, assign_slot=False)
    original = obj.animation_data.action
    check(obj.animation_data.action_slot is None, "precond: action_slot None")
    ap = live("object_transform").ClientObjectApplier()
    ap.apply(obj_msg("start", "uuid-ki09"))
    ap.apply(obj_msg("update", "uuid-ki09"))
    check(len(temp_obj_actions(bpy)) == 1,
          "AC-F1C-06: Action temporal creado (no escribe en slots[0])")
    orig_fc = None
    if original is not None and len(original.slots):
        from bpy_extras import anim_utils
        orig_fc = anim_utils.action_ensure_channelbag_for_slot(
            original, original.slots[0]).fcurves
    check(orig_fc is None or orig_fc.find("location", index=0) is None,
          "AC-F1C-06: el Action original no gobernante queda intacto")
    ap.apply(obj_msg("end", "uuid-ki09", is_cancelled=True))
    check(obj.animation_data.action is original, "AC-F1C-06: Action original restaurado")
    check(obj.animation_data.action_slot is None, "AC-F1C-06: slot original (None) restaurado")
    ap.cleanup()


# --- AC-F1C-02: multi-objeto en el Cliente ----------------------------------


def test_client_multi_object(bpy, live_sync):
    section("AC-F1C-02: multi-objeto independiente en el Cliente")
    obj = build_object(bpy, "uuid-m1")
    obj2 = bpy.data.objects.new("TestObj2", bpy.data.meshes.new("m2"))
    bpy.context.scene.collection.objects.link(obj2)
    obj2.uuid = "uuid-m2"
    obj2.animation_data_create()
    a2 = bpy.data.actions.new("TestAction2")
    obj2.animation_data.action = a2
    obj2.animation_data.action_slot = a2.slots.new("OBJECT", obj2.name)
    ap = live("object_transform").ClientObjectApplier()
    for u in ("uuid-m1", "uuid-m2"):
        ap.apply(obj_msg("start", u))
        ap.apply(obj_msg("update", u))
    check(len(ap._edits) == 2, "AC-F1C-02: dos overlays independientes")
    ap.apply(obj_msg("end", "uuid-m1", is_cancelled=True))
    check(len(ap._edits) == 1 and ("uuid-m2",) in ap._edits,
          "AC-F1C-02: terminar un objeto no afecta al otro")
    ap.cleanup()


# --- AC-F1C-05: invalidate durable ------------------------------------------


def test_invalidate(bpy, live_sync):
    section("AC-F1C-05: invalidate_overlays descarta sin restaurar (handoff durable)")
    obj = build_object(bpy, "uuid-inv", with_action=False)
    ap = live("object_transform").ClientObjectApplier()
    ap.apply(obj_msg("start", "uuid-inv"))
    ap.apply(obj_msg("update", "uuid-inv"))
    check(len(temp_obj_actions(bpy)) == 1, "precond: temporal presente")
    ap.invalidate_overlays("test durable apply")
    check(not temp_obj_actions(bpy), "AC-F1C-05: temporal descartado sin restaurar")
    check(ap.state == live_sync.IDLE and not ap._edits,
          "AC-F1C-05: overlays limpiados, applier IDLE")
    ap.cleanup()


# --- AC-F1C-08: pose legacy intacta -----------------------------------------


def test_pose_legacy_untouched(bpy, live_sync):
    section("AC-F1C-08: el applier de objeto no toca pose; mensajes sin object_uuid se ignoran")
    obj = build_object(bpy, "uuid-leg")
    ap = live("object_transform").ClientObjectApplier()
    ap.apply({"channel": "live_sync", "action": "update",
              "armature_uuid": "a", "bone_name": "b"})  # legacy pose, sin object_uuid
    check(not ap._edits and ap.state == live_sync.IDLE,
          "AC-F1C-08: mensaje de pose legacy no crea overlay de objeto")
    ap.cleanup()


# --- AC-F1C-05 / AC-F1D-08 analog: no publicación ---------------------------


def test_no_publication(bpy, live_sync, multi_user):
    section("AC-F1C-05: el Action temporal de objeto nunca se publica")
    obj = build_object(bpy, "uuid-pub", with_action=False)
    ap = live("object_transform").ClientObjectApplier()
    ap.apply(obj_msg("start", "uuid-pub"))
    ap.apply(obj_msg("update", "uuid-pub"))
    temps = temp_obj_actions(bpy)
    session = getattr(multi_user, "session", None)
    repository = getattr(session, "repository", None) if session is not None else None
    graph = getattr(repository, "graph", None) if repository is not None else None
    in_graph = False
    if graph is not None:
        for t in temps:
            if getattr(t, "uuid", "") and graph.get(t.uuid) is not None:
                in_graph = True
    check(not in_graph, "AC-F1C-05: Action temporal de objeto ausente del grafo del repositorio")
    ap.cleanup()


def main():
    import bpy
    workdir = bootstrap()
    try:
        import multi_user
        from multi_user import live_sync
        test_registry_static(live_sync)
        test_host_streamer(bpy, live_sync)
        test_vp19_suppression(bpy, live_sync)
        test_client_with_action(bpy, live_sync)
        test_client_confirm_cleans(bpy, live_sync)
        test_client_temp_action(bpy, live_sync)
        test_client_ki09_no_slot(bpy, live_sync)
        test_client_multi_object(bpy, live_sync)
        test_invalidate(bpy, live_sync)
        test_pose_legacy_untouched(bpy, live_sync)
        test_no_publication(bpy, live_sync, multi_user)
    except Exception:
        traceback.print_exc()
        _failures.append("exception")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    print(f"\n{_checks - len(_failures)}/{_checks} checks passed")
    if _failures:
        print("RESULT: FAIL")
        for f in _failures:
            print("  -", f)
        sys.exit(1)
    print("RESULT: PASS")


if __name__ == "__main__":
    main()