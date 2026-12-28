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

"""Phase 5: bone data parity on the peer that receives the scene.

    blender --background --factory-startup --python tests/test_fase5.py

P5-01e (DD-48 / PRE-02): pose bone custom properties travel, and drivers are
created after the properties they read and the constraints and modifiers they
drive. Blender flags a driver without its source property invalid for good (a
driven scale then stays at 0), and deletes the drivers of a constraint or
modifier when it is removed, as every reload does. Look for the final
`RESULT: PASS` line.
"""

import pickle
import shutil
import sys
import tempfile
import traceback
from pathlib import Path

ADDON_SRC = Path(__file__).resolve().parent.parent
PACKAGE_NAME = "multi_user"

SCALE_PATH = 'pose.bones["thigh"].scale'
SOURCE_PATH = 'pose.bones["ctl"]["stretch_length"]'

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
    workdir = Path(tempfile.mkdtemp(prefix="mu_f5_"))
    package_dir = workdir / PACKAGE_NAME
    shutil.copytree(
        ADDON_SRC, package_dir,
        ignore=shutil.ignore_patterns(".git", "__pycache__", "tests"),
    )
    for wheel in sorted((package_dir / "wheels").glob("*.whl")):
        sys.path.insert(0, str(wheel))
    sys.path.insert(0, str(workdir))
    return workdir


def fresh_rig(bpy):
    """Bare armature, as a peer has it before BlObject.load runs."""
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj)
    for armature in list(bpy.data.armatures):
        bpy.data.armatures.remove(armature)
    armature = bpy.data.armatures.new("RigData")
    obj = bpy.data.objects.new("rig", armature)
    armature.uuid = "uuid-rig-data"
    obj.uuid = "uuid-rig"
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode='EDIT')
    for index, name in enumerate(("ctl", "thigh", "leg")):
        bone = armature.edit_bones.new(name)
        bone.head = (0, 0, index)
        bone.tail = (0, 0, index + 1)
    armature.edit_bones["leg"].parent = armature.edit_bones["thigh"]
    bpy.ops.object.mode_set(mode='OBJECT')
    return obj


def host_rig(bpy):
    obj = fresh_rig(bpy)
    ctl = obj.pose.bones["ctl"]
    ctl["stretch_length"] = 1.0
    ctl["ik_fk_switch"] = 0.25
    ctl["pole_parent"] = 1
    ctl["enabled"] = True
    ctl["rig_type"] = "biped"
    ctl["offsets"] = [0.5, 1.5, 2.5]
    ctl["addon_group"] = {"inner": 1}
    ctl["pointer"] = obj
    for index in range(3):
        driver = obj.driver_add(SCALE_PATH, index).driver
        driver.type = 'SCRIPTED'
        variable = driver.variables.new()
        variable.name = "var"
        variable.targets[0].id = obj
        variable.targets[0].data_path = SOURCE_PATH
        driver.expression = "var"
    add_influence_drivers(obj)
    return obj


def add_influence_drivers(obj):
    """Drive a bone constraint and an object one, both rebuilt by every load."""
    constraint = obj.pose.bones["leg"].constraints.new('COPY_ROTATION')
    constraint.target = obj
    constraint.subtarget = "ctl"
    for path in (f'pose.bones["leg"].constraints["{constraint.name}"].influence',
                 f'constraints["{obj.constraints.new("LIMIT_SCALE").name}"].influence'):
        driver = obj.driver_add(path).driver
        driver.type = 'SCRIPTED'
        variable = driver.variables.new()
        variable.name = "var"
        variable.targets[0].id = obj
        variable.targets[0].data_path = 'pose.bones["ctl"]["ik_fk_switch"]'
        driver.expression = "var"


def evaluate(bpy, obj):
    scene = bpy.context.scene
    obj.update_tag()
    scene.frame_set(scene.frame_current + 1)
    return {
        "invalid": sum(not d.driver.is_valid for d in obj.animation_data.drivers),
        "drivers": len(obj.animation_data.drivers),
        "collapsed": sum(
            min(b.matrix.to_scale()) < 1e-4 for b in obj.pose.bones),
    }


def bone_props(bpy, BlObject):
    section("P5-01e: propiedades personalizadas de hueso y drivers")
    host = host_rig(bpy)
    state = evaluate(bpy, host)
    check(state == {"invalid": 0, "drivers": 5, "collapsed": 0},
          "Host: drivers validos y sin huesos colapsados")
    data = pickle.loads(pickle.dumps(BlObject.dump(host), protocol=4))

    host.pose.bones["ctl"]["stretch_length"] = 0.5
    host.pose.bones["ctl"]["added_later"] = 7
    edited = BlObject.dump(host)
    delta = BlObject.compute_delta(data, edited)
    patched = data + delta if delta else data

    client = fresh_rig(bpy)
    client.pose.bones["ctl"]["pole_parent"] = 3.0
    client.pose.bones["ctl"]["local_only"] = 9
    BlObject.load(data, client)
    state = evaluate(bpy, client)
    ctl = client.pose.bones["ctl"]
    check(state["drivers"] == 5 and state["invalid"] == 0,
          f"Cliente: 0 drivers invalidos (hay {state['invalid']})")
    check(state["collapsed"] == 0,
          f"Cliente: 0 huesos colapsados (hay {state['collapsed']})")

    expected = {"stretch_length": 1.0, "ik_fk_switch": 0.25,
                "pole_parent": 1, "enabled": True, "rig_type": "biped"}
    for key, value in expected.items():
        got = ctl.get(key)
        check(type(got) is type(value) and got == value,
              f"{key}: mismo valor y tipo ({got!r})")
    offsets = ctl.get("offsets")
    check(offsets is not None and list(offsets) == [0.5, 1.5, 2.5],
          "offsets: la lista llega igual")
    check("addon_group" not in ctl.keys() and "pointer" not in ctl.keys(),
          "grupos de otros add-ons y punteros no viajan")
    check(ctl.get("local_only") == 9,
          "una propiedad que solo existe en el Cliente se conserva")

    BlObject.load(data, client)
    state = evaluate(bpy, client)
    check(state == {"invalid": 0, "drivers": 5, "collapsed": 0},
          "recargar conserva los 5 drivers, tambien los de constraints")

    influence = client.pose.bones["leg"].constraints[0].influence
    check(abs(influence - 0.25) < 1e-6,
          f"la influencia del constraint sigue a su driver ({influence:.2f})")

    BlObject.load(patched, client)
    state = evaluate(bpy, client)
    check(ctl.get("stretch_length") == 0.5 and ctl.get("added_later") == 7,
          "un cambio posterior del Host llega por delta")
    check(state["invalid"] == 0 and state["drivers"] == 5
          and abs(client.pose.bones["thigh"].scale.x - 0.5) < 1e-6,
          "el driver usa el valor nuevo")

    for bone_data in data["pose"]["bones"].values():
        bone_data.pop("custom_properties", None)
    BlObject.load(data, client)
    check(ctl.get("added_later") == 7,
          "un dump anterior al parche carga sin error ni borrar propiedades")


def modifier_drivers(bpy, BlObject):
    section("P5-01e: drivers de modificadores tras recargar")
    mesh = bpy.data.meshes.new("Cube")
    obj = bpy.data.objects.new("mesh", mesh)
    mesh.uuid = "uuid-mesh-data"
    obj.uuid = "uuid-mesh"
    bpy.context.scene.collection.objects.link(obj)
    obj.modifiers.new("Displace", 'DISPLACE')
    obj.driver_add('modifiers["Displace"].strength').driver.expression = "0.75"
    data = BlObject.dump(obj)
    BlObject.load(data, obj)
    evaluated = evaluate_strength(bpy, obj)
    check(len(obj.animation_data.drivers) == 1 and abs(evaluated - 0.75) < 1e-6,
          f"el driver del modificador sobrevive a la recarga ({evaluated:.2f})")


def evaluate_strength(bpy, obj):
    scene = bpy.context.scene
    scene.frame_set(scene.frame_current + 1)
    return obj.modifiers["Displace"].strength


def main():
    workdir = bootstrap()
    import bpy
    import addon_utils
    addon_utils.enable(PACKAGE_NAME, default_set=True, persistent=True)
    if not hasattr(bpy.types.ID, "uuid"):
        bpy.types.ID.uuid = bpy.props.StringProperty(name="UUID", default="")
    from multi_user.bl_types.bl_object import BlObject

    try:
        bone_props(bpy, BlObject)
        modifier_drivers(bpy, BlObject)
    except Exception:
        traceback.print_exc()
        check(False, "excepcion no controlada en el arnes")

    print(f"\n{_checks - len(_failures)}/{_checks} checks passed")
    print("RESULT: PASS" if not _failures else f"RESULT: FAIL ({len(_failures)})")
    shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
