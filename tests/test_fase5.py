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
modifier when it is removed, as every reload does.

P5-01f (DD-17): an Armature constraint keeps its list of targets, and an
Action constraint its Action and slot. The shape keys of a curve keep the
radius, tilt and handles of each point, which a Spline IK reads.

P5-01g (DD-17): rebuilding the constraints leaves the curves and drivers that
point to them on the constraint they had.

P5-02 (DD-42): a node tree keeps its active node and the texture that Solid
shows, which are two different settings.

P5-03 (DD-28): the weights of a vertex keep their order. Look for the final `RESULT: PASS` line.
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


def purge_actions(bpy):
    for action in list(bpy.data.actions):
        bpy.data.actions.remove(action)


def armature_targets(bpy, BlObject):
    section("P5-01f: targets del constraint Armature")
    path = 'pose.bones["leg"].constraints["Armature"].targets[{}].weight'
    host = fresh_rig(bpy)
    host.pose.bones["ctl"]["parent_switch"] = 1
    constraint = host.pose.bones["leg"].constraints.new('ARMATURE')
    for bone, weight in (("ctl", 0.25), ("thigh", 0.75), ("ctl", 0.0)):
        target = constraint.targets.new()
        target.target = host
        target.subtarget = bone
        target.weight = weight
    empty = constraint.targets.new()
    empty.weight = 0.5
    driver = host.driver_add(path.format(2)).driver
    variable = driver.variables.new()
    variable.name = "var"
    variable.targets[0].id = host
    variable.targets[0].data_path = 'pose.bones["ctl"]["parent_switch"]'
    driver.expression = "var == 1"
    object_constraint = host.constraints.new('ARMATURE')
    object_constraint.targets.new().subtarget = "ctl"
    evaluate(bpy, host)
    data = pickle.loads(pickle.dumps(BlObject.dump(host), protocol=4))

    client = fresh_rig(bpy)
    client.name = "renamed_on_client"
    expected = [(client, "ctl", 0.25), (client, "thigh", 0.75),
                (client, "ctl", 1.0), (None, "", 0.5)]
    for attempt in ("primera carga", "recarga"):
        BlObject.load(data, client)
        client.name = "renamed_on_client"
        state = evaluate(bpy, client)
        got = [(t.target, t.subtarget, round(t.weight, 4)) for t in
               client.pose.bones["leg"].constraints["Armature"].targets]
        check(got == expected,
              f"{attempt}: mismo objeto, hueso, peso y orden "
              f"({len(got)} de {len(expected)} targets)")
        check(state["drivers"] == 1 and state["invalid"] == 0,
              f"{attempt}: el driver del peso es valido")
    check(len(client.constraints[0].targets) == 1,
          "el constraint Armature de objeto tambien conserva sus targets")


def action_constraint(bpy, BlObject, BlAction):
    section("P5-01f: Action del constraint Action")
    purge_actions(bpy)
    host = fresh_rig(bpy)
    action = bpy.data.actions.new("open_hand")
    action.uuid = "uuid-action"
    for name in ("first", "second"):
        slot = action.slots.new('OBJECT', name)
        strip = (action.layers[0].strips[0] if action.layers else
                 action.layers.new("Layer").strips.new(type='KEYFRAME'))
        curve = strip.channelbag(slot, ensure=True).fcurves.new(
            'pose.bones["leg"].location', index=0)
        curve.keyframe_points.insert(1, 0.0)
    constraint = host.pose.bones["leg"].constraints.new('ACTION')
    constraint.action = action
    constraint.action_slot = action.slots[1]
    no_slot = host.pose.bones["leg"].constraints.new('ACTION')
    no_slot.name = "no_slot"
    no_slot.action = action
    no_slot.action_slot = None
    host.pose.bones["leg"].constraints.new('ACTION').name = "no_action"

    check(action in BlObject.resolve_deps(host),
          "la Action del constraint se declara como dependencia")
    data = pickle.loads(pickle.dumps(BlObject.dump(host), protocol=4))
    action_data = pickle.loads(pickle.dumps(BlAction.dump(action), protocol=4))

    client = fresh_rig(bpy)
    purge_actions(bpy)
    received = BlAction.construct(action_data)
    received.uuid = "uuid-action"
    received.name = "renamed_on_client"
    BlAction.load(action_data, received)
    received.name = "renamed_on_client"
    for attempt in ("primera carga", "recarga"):
        BlObject.load(data, client)
        got = client.pose.bones["leg"].constraints
        slot = got["Action"].action_slot
        check(got["Action"].action == received
              and slot is not None and slot.name_display == "second",
              f"{attempt}: misma Action y mismo slot")
        check(got["no_slot"].action == received
              and got["no_slot"].action_slot is None,
              f"{attempt}: Action sin slot, igual que en el Host")
        check(got["no_action"].action is None,
              f"{attempt}: un constraint sin Action sigue sin Action")

    purge_actions(bpy)
    BlObject.load(data, client)
    check(client.pose.bones["leg"].constraints["Action"].action is None,
          "si la Action no existe, la carga termina sin error")


def curve_shape_keys(bpy, BlObject):
    section("P5-01f: shape keys de curva")
    for spline_type in ('BEZIER', 'NURBS'):
        curve = bpy.data.curves.new("Path", 'CURVE')
        curve.dimensions = '3D'
        spline = curve.splines.new(spline_type)
        points = (spline.bezier_points if spline_type == 'BEZIER'
                  else spline.points)
        points.add(1)
        obj = bpy.data.objects.new("path", curve)
        curve.uuid = "uuid-path-data"
        obj.uuid = "uuid-path"
        bpy.context.scene.collection.objects.link(obj)
        obj.shape_key_add(name="Basis")
        key = obj.shape_key_add(name="Thin")
        expected = []
        for index, point in enumerate(key.data):
            point.co = (index, 1.0, 2.0)
            point.radius = 0.25 + index
            point.tilt = 0.5
            values = [tuple(point.co), point.radius, point.tilt]
            if spline_type == 'BEZIER':
                point.handle_left = (index - 1.0, 3.0, 0.0)
                point.handle_right = (index + 1.0, 4.0, 0.0)
                values += [tuple(point.handle_left), tuple(point.handle_right)]
            expected.append(values)
        data = pickle.loads(pickle.dumps(BlObject.dump(obj), protocol=4))
        BlObject.load(data, obj)
        got = []
        for point in curve.shape_keys.key_blocks["Thin"].data:
            values = [tuple(point.co), point.radius, point.tilt]
            if spline_type == 'BEZIER':
                values += [tuple(point.handle_left), tuple(point.handle_right)]
            got.append(values)
        check(got == expected,
              f"{spline_type}: posicion, radio, tilt y asas de cada punto")
        bpy.data.objects.remove(obj)
        bpy.data.curves.remove(curve)


def influence_curves(bpy, BlObject):
    section("P5-01g: curvas de influencia tras recargar")
    view = bpy.context.preferences.view
    initial = view.language, view.use_translate_new_dataname
    for language in ('en_US', 'es'):
        view.language = language
        view.use_translate_new_dataname = True
        purge_actions(bpy)
        rig = fresh_rig(bpy)
        reader = bpy.data.objects.new("reader", None)
        expected = []
        for owner, prefix in ((rig.pose.bones["leg"], 'pose.bones["leg"].'),
                              (rig, "")):
            # The second constraint has the name every new one is born with.
            owner.constraints.new('CHILD_OF').name = "First"
            animated = owner.constraints.new('CHILD_OF')
            default_name = animated.name
            path = f'{prefix}constraints["{default_name}"].influence'
            for frame, value in ((1, 0.0), (20, 1.0)):
                animated.influence = value
                animated.keyframe_insert("influence", frame=frame)
            expected.append(path)
            target = reader.driver_add(
                "location", len(expected) - 1).driver.variables.new().targets[0]
            target.id = rig
            target.data_path = path
        action = rig.animation_data.action
        action.uuid = "uuid-influence"
        slot = rig.animation_data.action_slot
        data = pickle.loads(pickle.dumps(BlObject.dump(rig), protocol=4))

        for attempt in ("primera carga", "recarga"):
            BlObject.load(data, rig)
            curves = [
                curve.data_path for bag in action.layers[0].strips[0].channelbags
                for curve in bag.fcurves]
            check(sorted(curves) == sorted(expected),
                  f"{language}, {attempt}: cada curva sigue en "
                  f"'{default_name}'")
            targets = [
                driver.driver.variables[0].targets[0].data_path
                for driver in reader.animation_data.drivers]
            check(targets == expected,
                  f"{language}, {attempt}: los drivers de otro objeto tambien")
            check(rig.animation_data.action == action
                  and rig.animation_data.action_slot == slot,
                  f"{language}, {attempt}: conserva su Action y su slot")
        bpy.data.objects.remove(reader)
    view.language, view.use_translate_new_dataname = initial


def tree_state(tree):
    active = tree.nodes.active
    return (active.name if active else None,
            [node.name for node in tree.nodes if node.show_texture])


def fill_node_tree(tree, active, texture):
    """Two images, the one Solid shows not being the last one created."""
    for name in ("Color", "Normal"):
        tree.nodes.new('ShaderNodeTexImage').name = name
    tree.nodes.new('ShaderNodeMath').name = "Math"
    if texture:
        tree.nodes.active = tree.nodes[texture]
    tree.nodes.active = tree.nodes[active] if active else None


def active_nodes(bpy, BlMaterial, BlWorld, BlNodeGroup):
    section("P5-02: nodo activo y textura de Solid")

    def material(name):
        datablock = bpy.data.materials.new(name)
        datablock.use_nodes = True
        return datablock

    def world(name):
        datablock = bpy.data.worlds.new(name)
        datablock.use_nodes = True
        return datablock

    def group(name):
        return bpy.data.node_groups.new(name, 'ShaderNodeTree')

    for label, implementation, create in (
            ("material", BlMaterial, material), ("World", BlWorld, world),
            ("grupo", BlNodeGroup, group)):
        for active, texture in (("Color", "Color"), ("Math", "Color"),
                                ("Math", None), (None, None)):
            host = create("host")
            tree = getattr(host, "node_tree", None) or host
            fill_node_tree(tree, active, texture)
            expected = (active, [texture] if texture else [])
            check(tree_state(tree) == expected,
                  f"{label}, Host: activo {active}, textura {texture}")
            data = pickle.loads(
                pickle.dumps(implementation.dump(host), protocol=4))
            client = create("client")
            for attempt in ("primera carga", "recarga"):
                implementation.load(data, client)
                got = tree_state(getattr(client, "node_tree", None) or client)
                check(got == expected, f"{label}, {attempt}: {got}")

    host = material("host")
    fill_node_tree(host.node_tree, "Color", "Color")
    second_output = host.node_tree.nodes.new('ShaderNodeOutputMaterial')
    second_output.name = "Second Output"
    data = BlMaterial.dump(host)
    host.node_tree.nodes.active = host.node_tree.nodes["Normal"]
    delta = BlMaterial.compute_delta(data, BlMaterial.dump(host))
    client = material("client")
    if delta:
        BlMaterial.load(data + delta, client)
    check(tree_state(client.node_tree) == ("Normal", ["Normal"]),
          "un cambio de nodo activo llega por delta")

    BlMaterial.load(data, client)
    rendered = client.node_tree.get_output_node('ALL').name
    data = pickle.loads(pickle.dumps(data, protocol=4))
    data["node_tree"]["active_node"] = "missing"
    data["node_tree"]["active_texture"] = "missing"
    BlMaterial.load(data, client)
    active = client.node_tree.nodes.active
    check(active is not None and active.name == rendered,
          "si el nodo no existe, queda activo el de salida")
    check(client.node_tree.get_output_node('ALL').name == rendered,
          "el nodo activo no cambia la salida que se renderiza")

    empty = group("empty")
    data = BlNodeGroup.dump(empty)
    data["active_node"] = "missing"
    BlNodeGroup.load(data, empty)
    check(empty.nodes.active is None,
          "un grupo sin nodo de salida carga sin error")

    data = BlMaterial.dump(host)
    data["node_tree"].pop("active_node", None)
    data["node_tree"].pop("active_texture", None)
    BlMaterial.load(data, client)
    check(len(client.node_tree.nodes) == len(host.node_tree.nodes),
          "un dump anterior al parche carga sin error")


def weights_of(points):
    return [[(g.group, round(g.weight, 6)) for g in point.groups]
            for point in points]


def weight_order(bpy, BlObject):
    section("P5-03: orden de los pesos por vertice")
    names = ["b", "a", "c", "empty"]
    # Point 1 has no weights; point 2 has one of zero.
    rows = [[(2, 0.25), (0, 0.5), (1, 0.25)], [], [(1, 0.0), (0, 1.0)],
            [(0, 0.1), (1, 0.2), (2, 0.3)]]
    for label in ("malla", "lattice"):
        if label == "malla":
            datablock = bpy.data.meshes.new("Weights")
            datablock.from_pydata([(i, 0, 0) for i in range(4)], [], [])
            points = datablock.vertices
        else:
            datablock = bpy.data.lattices.new("Weights")
            datablock.points_u = datablock.points_v = 2
            datablock.points_w = 1
            points = datablock.points
        datablock.uuid = "uuid-weights-data"
        obj = bpy.data.objects.new("weights", datablock)
        obj.uuid = "uuid-weights"
        for name in names:
            obj.vertex_groups.new(name=name)
        for index, row in enumerate(rows):
            for group, weight in row:
                obj.vertex_groups[group].add([index], weight, 'REPLACE')
        expected = weights_of(points)
        check([[g for g, _ in row] for row in expected]
              == [[g for g, _ in row] for row in rows],
              f"{label}, Host: el orden de partida no es el de los grupos")
        try:
            data = pickle.loads(pickle.dumps(BlObject.dump(obj), protocol=4))
        except AttributeError as error:
            check(False, f"{label}: el dump falla ({error})")
            continue
        for attempt in ("primera carga", "recarga"):
            BlObject.load(data, obj)
            check(weights_of(points) == expected,
                  f"{label}, {attempt}: mismos pesos en el mismo orden")
            check([group.name for group in obj.vertex_groups] == names,
                  f"{label}, {attempt}: mismos grupos, tambien el vacio")

        obj.vertex_groups["a"].remove([0])
        obj.vertex_groups["a"].add([0], 0.75, 'REPLACE')
        obj.vertex_groups["c"].add([1], 0.5, 'REPLACE')
        edited = weights_of(points)
        delta = BlObject.compute_delta(data, BlObject.dump(obj))
        BlObject.load(data, obj)
        BlObject.load(data + delta, obj)
        check(weights_of(points) == edited,
              f"{label}: un cambio de pesos llega por delta")

        # Format of the snapshots saved before this patch.
        data["vertex_groups"] = {
            index: {"name": name, "vertices": [
                (vertex, weight) for vertex, row in enumerate(rows)
                for group, weight in row if group == index]}
            for index, name in enumerate(names)}
        BlObject.load(data, obj)
        check([sorted(row) for row in weights_of(points)]
              == [sorted(row) for row in expected],
              f"{label}: una sesion guardada antes del parche carga sus pesos")
        bpy.data.objects.remove(obj)

    grease_pencil = bpy.data.objects.new(
        "gp", bpy.data.grease_pencils.new("gp"))
    grease_pencil.vertex_groups.new(name="a")
    try:
        BlObject.dump(grease_pencil)
        check(True, "Grease Pencil con grupos no rompe el dump")
    except UnboundLocalError:
        check(False, "Grease Pencil con grupos no rompe el dump")
    bpy.data.objects.remove(grease_pencil)


def main():
    workdir = bootstrap()
    import bpy
    import addon_utils
    addon_utils.enable(PACKAGE_NAME, default_set=True, persistent=True)
    if not hasattr(bpy.types.ID, "uuid"):
        bpy.types.ID.uuid = bpy.props.StringProperty(name="UUID", default="")
    from multi_user.bl_types.bl_action import BlAction
    from multi_user.bl_types.bl_material import BlMaterial
    from multi_user.bl_types.bl_node_group import BlNodeGroup
    from multi_user.bl_types.bl_object import BlObject
    from multi_user.bl_types.bl_world import BlWorld

    try:
        bone_props(bpy, BlObject)
        modifier_drivers(bpy, BlObject)
        armature_targets(bpy, BlObject)
        action_constraint(bpy, BlObject, BlAction)
        curve_shape_keys(bpy, BlObject)
        influence_curves(bpy, BlObject)
        active_nodes(bpy, BlMaterial, BlWorld, BlNodeGroup)
        weight_order(bpy, BlObject)
    except Exception:
        traceback.print_exc()
        check(False, "excepcion no controlada en el arnes")

    print(f"\n{_checks - len(_failures)}/{_checks} checks passed")
    print("RESULT: PASS" if not _failures else f"RESULT: FAIL ({len(_failures)})")
    shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
