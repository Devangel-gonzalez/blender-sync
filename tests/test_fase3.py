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

"""Phase 3 verification harness (modifier payload DD-19, create/update DD-20).

    blender --background --factory-startup --python tests/test_fase3.py

Covers ORDEN-FASE-3 criteria AC-F3-01 (Hook vertex_indices), AC-F3-02
(matrix_inverse in rest space), AC-F3-03 (Mirror/Displace/Shrinkwrap/Lattice/
vertex_group payload) and AC-F3-04 (create/update unification, DD-20: both
routes apply the same dump through load_modifiers; update must not leak pose
into matrix_inverse). AC-F3-05/06 + VP-25 (real Horse/Lilia .blend, two peers)
with P3-03.
Look for the final `RESULT: PASS` line.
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
    workdir = Path(tempfile.mkdtemp(prefix="mu_f3_"))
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


def ensure_uuid_prop(bpy):
    if not hasattr(bpy.types.ID, "uuid"):
        bpy.types.ID.uuid = bpy.props.StringProperty(name="UUID", default="")


CUBE = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0),
        (0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1)]


def build_mesh(bpy, name="Cube"):
    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata(CUBE, [], [])
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def reset_scene(bpy):
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for coll in list(bpy.data.collections):
        bpy.data.collections.remove(coll)
    for mesh in list(bpy.data.meshes):
        bpy.data.meshes.remove(mesh)
    for lat in list(bpy.data.lattices):
        bpy.data.lattices.remove(lat)


def roundtrip(bpy, src, dst):
    from multi_user.bl_types.bl_object import dump_modifiers, load_modifiers
    dumped = dump_modifiers(src.modifiers)
    load_modifiers(dumped, dst.modifiers)
    return dumped


def test_hook_indices(bpy):
    section("AC-F3-01: Hook conserva vertex_indices (DD-19)")
    reset_scene(bpy)
    target = bpy.data.objects.new("Target", None)
    src = build_mesh(bpy, "Src")
    hook = src.modifiers.new("Hook", "HOOK")
    hook.object = target
    hook.vertex_indices_set([0, 1, 2])
    dst = build_mesh(bpy, "Dst")
    roundtrip(bpy, src, dst)
    got = list(dst.modifiers[0].vertex_indices)
    check(got == [0, 1, 2], f"AC-F3-01: vertex_indices preservados (got {got})")


def test_hook_matrix_rest(bpy):
    section("AC-F3-02: matrix_inverse en espacio de reposo (DD-19)")
    import mathutils
    reset_scene(bpy)
    target = bpy.data.objects.new("Target", None)
    src = build_mesh(bpy, "Src")
    hook = src.modifiers.new("Hook", "HOOK")
    hook.object = target
    hook.vertex_indices_set([0, 1, 2])
    dumped = None
    from multi_user.bl_types.bl_object import dump_modifiers, load_modifiers
    dumped = dump_modifiers(src.modifiers)
    rest = [list(r) for r in hook.matrix_inverse]
    # Pose the target AFTER the dump: binding must not leak pose into the inverse.
    target.matrix_world = mathutils.Matrix.Scale(2.0, 4)
    dst = build_mesh(bpy, "Dst")
    load_modifiers(dumped, dst.modifiers)
    got = [list(r) for r in dst.modifiers[0].matrix_inverse]
    check(got == rest, "AC-F3-02: matrix_inverse igual al reposo dumpeado (no pose)")
    check(list(dst.modifiers[0].vertex_indices) == [0, 1, 2],
          "AC-F3-02: índices intactos tras re-aserción de matriz")


def test_other_modifiers(bpy):
    section("AC-F3-03: payload Mirror/Displace/Shrinkwrap/Lattice (DD-19)")
    reset_scene(bpy)
    # Shrinkwrap/Mirror targets are real geometry objects with a stamped UUID,
    # so resolution exercises the uuid path (not the name fallback).
    target = build_mesh(bpy, "Target")
    target.uuid = "tgt-uuid-0001"
    # LatticeModifier.object expects an OBJECT whose data is a lattice, not the
    # lattice datablock itself (Blender RNA: expected a Object type).
    lat_data = bpy.data.lattices.new("Lat")
    lat = bpy.data.objects.new("LatObj", lat_data)
    bpy.context.scene.collection.objects.link(lat)
    src = build_mesh(bpy, "Src")
    src.vertex_groups.new(name="VG")
    mir = src.modifiers.new("Mirror", "MIRROR")
    mir.mirror_object = target
    mir.use_axis[0] = True
    mir.merge_threshold = 0.5
    dis = src.modifiers.new("Displace", "DISPLACE")
    dis.strength = 0.7
    dis.vertex_group = "VG"
    shr = src.modifiers.new("Shrinkwrap", "SHRINKWRAP")
    shr.target = target
    latt = src.modifiers.new("Lattice", "LATTICE")
    latt.object = lat
    dst = build_mesh(bpy, "Dst")
    dst.vertex_groups.new(name="VG")
    roundtrip(bpy, src, dst)
    m = {mod.name: mod for mod in dst.modifiers}
    check(m["Mirror"].mirror_object == target and m["Mirror"].use_axis[0]
          and abs(m["Mirror"].merge_threshold - 0.5) < 1e-6,
          "AC-F3-03: Mirror (mirror_object, eje, merge) preservado")
    check(abs(m["Displace"].strength - 0.7) < 1e-6 and m["Displace"].vertex_group == "VG",
          "AC-F3-03: Displace (strength, vertex_group) preservado")
    check(m["Shrinkwrap"].target == target, "AC-F3-03: Shrinkwrap target preservado")
    check(m["Lattice"].object == lat, "AC-F3-03: Lattice object preservado")


def test_create_update_unified(bpy):
    section("AC-F3-04: create y update aplican el mismo dump (DD-20)")
    import mathutils
    from multi_user.bl_types.bl_object import dump_modifiers, load_modifiers
    reset_scene(bpy)
    target = build_mesh(bpy, "Target")
    target.uuid = "tgt-uuid-0002"
    src = build_mesh(bpy, "Src")
    hook = src.modifiers.new("Hook", "HOOK")
    hook.object = target
    hook.vertex_indices_set([0, 1, 2, 3])
    dumped = dump_modifiers(src.modifiers)
    rest = [list(r) for r in hook.matrix_inverse]
    # Create route: a fresh object receives the dump.
    created = build_mesh(bpy, "Created")
    load_modifiers(dumped, created.modifiers)
    # Pose the target, then the update route reloads the same dump in place.
    target.matrix_world = mathutils.Matrix.Scale(3.0, 4)
    load_modifiers(dumped, created.modifiers)
    got = [list(r) for r in created.modifiers[0].matrix_inverse]
    check(got == rest, "AC-F3-04: update no sobrescribe matrix_inverse con pose")
    check(list(created.modifiers[0].vertex_indices) == [0, 1, 2, 3],
          "AC-F3-04: update conserva vertex_indices")
    created2 = build_mesh(bpy, "Created2")
    load_modifiers(dumped, created2.modifiers)
    check([list(r) for r in created2.modifiers[0].matrix_inverse] == got,
          "AC-F3-04: create y update producen el mismo rest")


def main():
    import bpy
    workdir = bootstrap()
    try:
        ensure_uuid_prop(bpy)
        import multi_user  # noqa: F401  (registers replication types)
        test_hook_indices(bpy)
        test_hook_matrix_rest(bpy)
        test_other_modifiers(bpy)
        test_create_update_unified(bpy)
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
