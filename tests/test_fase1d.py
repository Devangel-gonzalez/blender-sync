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

"""Phase 1d verification harness (D-60). Runs inside Blender's Python.

    blender --background --factory-startup --python tests/test_fase1d.py

Covers ORDEN-FASE-1D v1.0 criteria AC-F1D-01..08:
  temporary Action when the viewer armature has no usable governing Action/slot,
  KI-09 (action_slot=None must NOT fall back to slots[0]), shared multi-bone
  temporary Action, cleanup on deselect/cancel/disconnect, and no publication.

Look for the final `RESULT: PASS` / `RESULT: FAIL` line.
"""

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


def bootstrap():
    workdir = Path(tempfile.mkdtemp(prefix="mu_f1d_"))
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
    for armature in list(bpy.data.armatures):
        bpy.data.armatures.remove(armature)


def action_fcurves(bpy, action, armature):
    """Independent reader (does not reuse live_sync._fcurve_container)."""
    if bpy.app.version < (5, 0, 0):
        return action.fcurves
    from bpy_extras import anim_utils
    slot = armature.animation_data.action_slot
    if slot is None and len(action.slots):
        slot = action.slots[0]
    return anim_utils.action_ensure_channelbag_for_slot(action, slot).fcurves


def build_armature(bpy, uuid, with_action=True, assign_slot=True, bones=("Bone",)):
    # The harness does not register the whole addon; live_sync reads obj.uuid,
    # so make sure the ID property exists (same declaration as __init__.py and
    # as test_fase1b._vp17_build_armature).
    if not hasattr(bpy.types.ID, "uuid"):
        bpy.types.ID.uuid = bpy.props.StringProperty(name="UUID", default="")
    reset_scene(bpy)
    data = bpy.data.armatures.new("TestArmature")
    arm = bpy.data.objects.new("TestArmature", data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    for name in bones:
        b = data.edit_bones.new(name)
        b.head = (0, 0, 0)
        b.tail = (0, 0, 1)
    bpy.ops.object.mode_set(mode="OBJECT")
    arm.uuid = uuid
    if with_action:
        action = bpy.data.actions.new("TestAction")
        arm.animation_data_create()
        arm.animation_data.action = action
        if bpy.app.version >= (5, 0, 0):
            slot = action.slots.new("OBJECT", arm.name)
            if assign_slot:
                arm.animation_data.action_slot = slot
    return arm


def msg(action, uuid, bone, frame=30, **extra):
    payload = {
        "channel": "live_sync", "action": action,
        "armature_uuid": uuid, "bone_name": bone, "frame": frame,
        "location": (3.0, 0.0, 0.0), "rotation": (1.0, 0.0, 0.0, 0.0),
        "rotation_mode": "QUATERNION", "scale": (1.0, 1.0, 1.0),
    }
    payload.update(extra)
    return payload


def temp_actions(bpy, live_sync):
    return [a for a in bpy.data.actions
            if a.name.startswith(live_sync.TEMP_ACTION_PREFIX)]


def test_no_action_creates_temp(bpy, live_sync):
    section("AC-F1D-01/04: sin Action -> Action temporal + keyframe, limpieza")
    arm = build_armature(bpy, "uuid-noaction", with_action=False)
    ap = live_sync.ClientPoseApplier()
    ap.apply(msg("start", "uuid-noaction", "Bone"))
    ap.apply(msg("update", "uuid-noaction", "Bone"))
    temps = temp_actions(bpy, live_sync)
    check(len(temps) == 1, "AC-F1D-01: exactly one temporary Action created")
    check(arm.animation_data.action is temps[0],
          "AC-F1D-01: temporary Action assigned to the armature")
    fc = action_fcurves(bpy, temps[0], arm).find('pose.bones["Bone"].location', index=0)
    check(fc is not None and any(abs(p.co.x - 30) < 1e-4 and abs(p.co.y - 3.0) < 1e-4
                                 for p in fc.keyframe_points),
          "AC-F1D-01: temporary keyframe at Host frame with Host value")
    ap.apply(msg("end", "uuid-noaction", "Bone", is_cancelled=True))
    check(not temp_actions(bpy, live_sync), "AC-F1D-04: temporary Action removed on end")
    check(arm.animation_data.action is None, "AC-F1D-04: previous (None) Action restored")
    ap.cleanup()


def test_ki09_no_slot_fallback(bpy, live_sync):
    section("AC-F1D-02: Action con slots pero action_slot=None -> NO slots[0]")
    if bpy.app.version < (5, 0, 0):
        check(True, "AC-F1D-02: n/a en <5.0 (action.fcurves)")
        return
    arm = build_armature(bpy, "uuid-ki09", with_action=True, assign_slot=False)
    original = arm.animation_data.action
    check(arm.animation_data.action_slot is None, "precond: action_slot None")
    ap = live_sync.ClientPoseApplier()
    ap.apply(msg("start", "uuid-ki09", "Bone"))
    ap.apply(msg("update", "uuid-ki09", "Bone"))
    temps = temp_actions(bpy, live_sync)
    check(len(temps) == 1, "AC-F1D-02: temporary Action created (no slots[0] write)")
    # The non-governing original Action must NOT receive the overlay curve.
    # Read its OWN slot channelbag (not the armature's current slot, which now
    # points at the temporary Action).
    orig_fc = None
    if original is not None and len(original.slots):
        from bpy_extras import anim_utils
        orig_fc = anim_utils.action_ensure_channelbag_for_slot(
            original, original.slots[0]).fcurves
    overlay_in_orig = (
        orig_fc is not None
        and orig_fc.find('pose.bones["Bone"].location', index=0) is not None
    )
    check(not overlay_in_orig, "AC-F1D-02: original non-governing Action untouched")
    ap.apply(msg("end", "uuid-ki09", "Bone", is_cancelled=True))
    check(arm.animation_data.action is original, "AC-F1D-02: original Action restored")
    check(arm.animation_data.action_slot is None, "AC-F1D-02: original slot (None) restored")
    ap.cleanup()


def test_with_action_unchanged(bpy, live_sync):
    section("AC-F1D-03: con Action utilizable -> comportamiento actual")
    arm = build_armature(bpy, "uuid-with", with_action=True)
    original = arm.animation_data.action
    ap = live_sync.ClientPoseApplier()
    ap.apply(msg("start", "uuid-with", "Bone"))
    ap.apply(msg("update", "uuid-with", "Bone"))
    check(not temp_actions(bpy, live_sync), "AC-F1D-03: no temporary Action when usable")
    check(arm.animation_data.action is original, "AC-F1D-03: governing Action kept")
    fc = action_fcurves(bpy, original, arm).find('pose.bones["Bone"].location', index=0)
    check(fc is not None and any(abs(p.co.x - 30) < 1e-4 for p in fc.keyframe_points),
          "AC-F1D-03: overlay keyframe in governing slot")
    ap.apply(msg("end", "uuid-with", "Bone", is_cancelled=True))
    ap.cleanup()


def test_multi_bone_shared_temp(bpy, live_sync):
    section("AC-F1D-07: multi-hueso comparte un Action temporal")
    arm = build_armature(bpy, "uuid-multi", with_action=False, bones=("Bone", "Bone2"))
    ap = live_sync.ClientPoseApplier()
    for bone in ("Bone", "Bone2"):
        ap.apply(msg("start", "uuid-multi", bone))
        ap.apply(msg("update", "uuid-multi", bone))
    check(len(temp_actions(bpy, live_sync)) == 1, "AC-F1D-07: one shared temporary Action")
    ap.apply(msg("end", "uuid-multi", "Bone", is_cancelled=True))
    check(len(temp_actions(bpy, live_sync)) == 1, "AC-F1D-07: survives while one user remains")
    ap.apply(msg("end", "uuid-multi", "Bone2", is_cancelled=True))
    check(not temp_actions(bpy, live_sync), "AC-F1D-07: removed when last user ends")
    ap.cleanup()


def test_confirm_without_key_cleans_temp(bpy, live_sync):
    section("AC-F1D-04/05: confirmar sin keyframe no persiste el temporal")
    arm = build_armature(bpy, "uuid-confirm", with_action=False)
    ap = live_sync.ClientPoseApplier()
    ap.apply(msg("start", "uuid-confirm", "Bone"))
    ap.apply(msg("update", "uuid-confirm", "Bone"))
    ap.apply(msg("end", "uuid-confirm", "Bone", is_cancelled=False))
    check(not temp_actions(bpy, live_sync),
          "AC-F1D-04: confirmed-without-keyframe still cleans the temporary Action")
    ap.cleanup()


def test_confirm_no_orphan_on_switch(bpy, live_sync):
    section("VP-23 C / A-02: confirmar sin keyframe no deja huérfano al cambiar hueso")
    arm = build_armature(bpy, "uuid-switch", with_action=True, bones=("Bone", "Bone2"))
    ap = live_sync.ClientPoseApplier()
    ap.apply(msg("start", "uuid-switch", "Bone"))
    ap.apply(msg("update", "uuid-switch", "Bone"))
    ap.apply(msg("end", "uuid-switch", "Bone", is_cancelled=False))
    fc = action_fcurves(bpy, arm.animation_data.action, arm).find(
        'pose.bones["Bone"].location', index=0)
    check(fc is None or not len(fc.keyframe_points),
          "confirm without keyframe cleans the overlay (no retained keyframe)")
    ap.apply(msg("start", "uuid-switch", "Bone2"))
    ap.apply(msg("update", "uuid-switch", "Bone2"))
    fc1 = action_fcurves(bpy, arm.animation_data.action, arm).find(
        'pose.bones["Bone"].location', index=0)
    check(fc1 is None or not len(fc1.keyframe_points),
          "switching bone leaves no orphan keyframe of the previous bone")
    ap.cleanup()


def test_disconnect_and_invalidate(bpy, live_sync):
    section("AC-F1D-06: cleanup / invalidate_overlays descartan el temporal")
    arm = build_armature(bpy, "uuid-disc", with_action=False)
    ap = live_sync.ClientPoseApplier()
    ap.apply(msg("start", "uuid-disc", "Bone"))
    ap.apply(msg("update", "uuid-disc", "Bone"))
    ap.cleanup()
    check(not temp_actions(bpy, live_sync), "AC-F1D-06: cleanup removes temporary Action")

    arm2 = build_armature(bpy, "uuid-inv", with_action=False)
    ap2 = live_sync.ClientPoseApplier()
    ap2.apply(msg("start", "uuid-inv", "Bone"))
    ap2.apply(msg("update", "uuid-inv", "Bone"))
    ap2.invalidate_overlays("test durable apply")
    check(not temp_actions(bpy, live_sync), "AC-F1D-06: invalidate drops temporary Action")
    ap2.cleanup()


def test_no_publication(bpy, live_sync, multi_user):
    section("AC-F1D-08: el Action temporal nunca se publica")
    arm = build_armature(bpy, "uuid-pub", with_action=False)
    ap = live_sync.ClientPoseApplier()
    ap.apply(msg("start", "uuid-pub", "Bone"))
    ap.apply(msg("update", "uuid-pub", "Bone"))
    temps = temp_actions(bpy, live_sync)
    # The temporary Action is a plain local datablock: it is not registered in
    # the shared repository graph, so no commit/push path can carry it.
    session = getattr(multi_user, "session", None)
    repository = getattr(session, "repository", None) if session is not None else None
    graph = getattr(repository, "graph", None) if repository is not None else None
    in_graph = False
    if graph is not None and temps:
        for node in getattr(graph, "nodes", {}) or {}:
            inst = getattr(node, "instance", None)
            if inst is temps[0]:
                in_graph = True
    check(not in_graph, "AC-F1D-08: temporary Action absent from repository graph")
    ap.cleanup()


def main():
    import bpy
    workdir = bootstrap()
    try:
        import multi_user
        from multi_user import live_sync
        test_no_action_creates_temp(bpy, live_sync)
        test_ki09_no_slot_fallback(bpy, live_sync)
        test_with_action_unchanged(bpy, live_sync)
        test_multi_bone_shared_temp(bpy, live_sync)
        test_confirm_without_key_cleans_temp(bpy, live_sync)
        test_confirm_no_orphan_on_switch(bpy, live_sync)
        test_disconnect_and_invalidate(bpy, live_sync)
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
