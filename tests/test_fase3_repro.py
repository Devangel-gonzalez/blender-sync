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

"""Phase 3 real-rig repro (AC-F3-05 scripted portion, DEF-01).

    blender --background --factory-startup --python tests/test_fase3_repro.py -- <ruta.blend>

Opens the REAL Horse/Lilia .blend and reloads the shaft curve's modifiers in
place (the update route), asserting the DEF-01 payload invariants on the real
rig: Hook vertex_indices non-empty and unchanged, matrix_inverse unchanged
(rest), and the Bezier spline non-degenerate (point count + radii preserved).
The evaluated bone/mesh scale (no 5.5/10) and the two-peer behaviour are the
interactive VP-25 (see VP-25-INTERACTIVA-P3-03.md). Look for `RESULT: PASS`.
"""

import os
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
    workdir = Path(tempfile.mkdtemp(prefix="mu_f3repro_"))
    package_dir = workdir / PACKAGE_NAME
    shutil.copytree(
        ADDON_SRC, package_dir,
        ignore=shutil.ignore_patterns(".git", "__pycache__", "tests"),
    )
    for wheel in sorted((package_dir / "wheels").glob("*.whl")):
        sys.path.insert(0, str(wheel))
    sys.path.insert(0, str(workdir))
    return workdir


def blend_path():
    argv = sys.argv
    if "--" in argv:
        extra = argv[argv.index("--") + 1:]
        if extra:
            return extra[0]
    return os.environ.get("HORSE_BLEND", "")


def main():
    import bpy
    path = blend_path()
    if not path or not Path(path).exists():
        print("RESULT: FAIL")
        print("  - falta el .blend real: pasa la ruta tras '--' o HORSE_BLEND")
        sys.exit(1)
    workdir = bootstrap()
    try:
        if not hasattr(bpy.types.ID, "uuid"):
            bpy.types.ID.uuid = bpy.props.StringProperty(name="UUID", default="")
        import multi_user  # noqa: F401
        from multi_user.bl_types.bl_object import dump_modifiers, load_modifiers

        bpy.ops.wm.open_mainfile(filepath=path)
        section("AC-F3-05 (scripted): repro DEF-01 sobre el rig real")
        curve = next((o for o in bpy.data.objects
                      if "mch-shaft_spline" in o.name.lower()), None)
        check(curve is not None, "AC-F3-05: curva _MCH-Shaft_spline presente en el .blend")
        if curve is None:
            raise RuntimeError("curva no encontrada")
        hooks = [m for m in curve.modifiers if m.type == "HOOK"]
        check(len(hooks) >= 1, f"AC-F3-05: la curva tiene Hooks ({len(hooks)})")
        pre = {m.name: (list(m.vertex_indices),
                        [list(r) for r in m.matrix_inverse]) for m in hooks}
        spl = curve.data.splines[0]
        pre_pts = len(spl.bezier_points)
        pre_radii = [round(p.radius, 6) for p in spl.bezier_points]

        dumped = dump_modifiers(curve.modifiers)
        load_modifiers(dumped, curve.modifiers)  # update route, in place

        post_hooks = {m.name: m for m in curve.modifiers if m.type == "HOOK"}
        ok_idx = all(list(post_hooks[n].vertex_indices) == pre[n][0]
                     and len(pre[n][0]) > 0 for n in pre)
        check(ok_idx, "AC-F3-05: vertex_indices de los Hooks no vacíos e idénticos tras update")
        ok_mat = all([list(r) for r in post_hooks[n].matrix_inverse] == pre[n][1]
                     for n in pre)
        check(ok_mat, "AC-F3-05: matrix_inverse (reposo) idéntico tras update")
        spl = curve.data.splines[0]
        check(len(spl.bezier_points) == pre_pts,
              "AC-F3-05: la curva no degenera (mismo nº de puntos)")
        check([round(p.radius, 6) for p in spl.bezier_points] == pre_radii,
              "AC-F3-05: radios de la curva preservados (no colapsados)")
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
