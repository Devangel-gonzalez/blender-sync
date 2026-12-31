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

P5-03 (DD-28): the weights of a vertex keep their order.

P5-04 (DD-14): a reload only rewrites what differs from what the datablock
holds at that moment. The blend of curve modifiers, the modifiers of driver
curves and the automatic smoothing of curves arrive as they were.

P5-05 (DD-47): on the Host, what did not change costs little and is not sent,
and an edit only sends what changed.

P5-05b (DD-47): a change of frame sends nothing until the frame stops changing.

P5-06: the way bones are drawn, the handle types of Bezier splines and the
extrapolation and mute of animation curves arrive. A finished transform does
not count as running, and the live overlay always removes its keyframes.

P5-07 (SRS 6.1): the edits of an object are sent also while something is
selected. A pose or a transform is not one of them, nor what the animation and
the drivers write.

Look for the final `RESULT: PASS` line.
"""

import importlib
import os
import pickle
import random
import shutil
import sys
import tempfile
import time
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


def live(name):
    """A module of the live types, inside the staged package."""
    return importlib.import_module(f"{PACKAGE_NAME}.live.{name}")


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


def travel(data):
    return pickle.loads(pickle.dumps(data, protocol=4))


def stamp(data):
    """What replication adds to every dump."""
    data["type_id"] = "Type"
    data["uuid"] = "uuid-stamped-by-the-session"
    return data


def action_with_curves(bpy, name, paths):
    action = bpy.data.actions.new(name)
    slot = action.slots.new('OBJECT', "rig")
    strip = action.layers.new("Layer").strips.new(type='KEYFRAME')
    curves = strip.channelbag(slot, ensure=True).fcurves
    for path, index in paths:
        curve = curves.new(path, index=index)
        for frame, value in ((1, 0.0), (10, 3.0), (20, -1.0)):
            curve.keyframe_points.insert(frame, value)
    return action, curves


def client_curves(action):
    return {(curve.data_path, curve.array_index): curve
            for curve in action.layers[0].strips[0].channelbags[0].fcurves}


def add_modifiers(curve):
    noise = curve.modifiers.new('NOISE')
    noise.strength = 0.5
    noise.use_restricted_range = True
    noise.frame_start = 5
    noise.frame_end = 60
    noise.blend_in = 4
    noise.blend_out = 30
    # The range was shortened later: the blend stays longer than the range.
    noise.frame_end = 18
    generator = curve.modifiers.new('GENERATOR')
    generator.poly_order = 2
    generator.coefficients = (0.5, 2.0, 0.25)
    limits = curve.modifiers.new('LIMITS')
    limits.use_max_y = True
    limits.max_y = 4.0
    limits.use_restricted_range = True
    limits.frame_start = -30
    limits.frame_end = -10
    envelope = curve.modifiers.new('ENVELOPE')
    for frame, low, high in ((0, -1.0, 1.0), (20, -2.0, 3.0)):
        point = envelope.control_points.add(frame)
        point.min = low
        point.max = high


def modifier_state(curve):
    skip = {"rna_type", "active", "is_valid", "control_points"}
    state = []
    for modifier in curve.modifiers:
        values = {}
        for prop in modifier.bl_rna.properties:
            if prop.identifier in skip:
                continue
            value = getattr(modifier, prop.identifier)
            values[prop.identifier] = (
                tuple(value) if hasattr(value, "__len__")
                and not isinstance(value, str) else value)
        if modifier.type == 'ENVELOPE':
            values["points"] = [
                (p.frame, p.min, p.max) for p in modifier.control_points]
        state.append(values)
    return state


def handles(curve):
    return [round(value, 5) for point in curve.keyframe_points
            for value in (*point.handle_left, *point.handle_right)]


def cyclic_curves(bpy, BlAction, BlObject, bl_action):
    """Handles as an old file keeps them, not as Blender would work them out."""
    def prepare(curve):
        curve.modifiers.new('CYCLES')
        for index, point in enumerate(curve.keyframe_points):
            side = 1.5 + index / 4
            point.handle_left = (point.co.x - side, point.co.y)
            point.handle_right = (point.co.x + side, point.co.y)

    host, curves = action_with_curves(bpy, "host", (("location", 0),))
    prepare(curves[0])
    client = bpy.data.actions.new("client")
    BlAction.load(travel(BlAction.dump(host)), client)
    check(handles(client_curves(client)["location", 0]) == handles(curves[0]),
          "una curva con ciclos conserva las asas de sus keyframes")

    host = fresh_rig(bpy)
    curve = host.driver_add('pose.bones["leg"].location', 0)
    prepare(curve)
    curve.modifiers.new('LIMITS')
    expected = handles(curve)
    data = travel(BlObject.dump(host))
    # The unnamed modifiers of old files; the API cannot create them.
    modifiers = data["animation_data"]["drivers"][0]["modifiers"]
    for modifier in (modifiers.values() if isinstance(modifiers, dict)
                     else modifiers):
        modifier["name"] = ""
    client = fresh_rig(bpy)
    BlObject.load(data, client)
    before = client.animation_data.drivers[0].as_pointer()
    check(handles(client.animation_data.drivers[0]) == expected,
          "y un driver con ciclos tambien")
    created = []
    original = bl_action.load_driver
    bl_action.load_driver = lambda *args: (created.append(1), original(*args))
    try:
        BlObject.load(data, client)
    finally:
        bl_action.load_driver = original
    check(not created and client.animation_data.drivers[0].as_pointer() == before,
          "un modificador sin nombre no obliga a crear el driver otra vez")

    data["animation_data"]["drivers"][0]["modifiers"] = {
        modifier["type"]: modifier for modifier in (
            modifiers.values() if isinstance(modifiers, dict) else modifiers)}
    client = fresh_rig(bpy)
    BlObject.load(data, client)
    check([m.type for m in client.animation_data.drivers[0].modifiers]
          == ['CYCLES', 'LIMITS'],
          "una sesion guardada antes del parche carga los modificadores")


def curve_settings(bpy, BlAction, BlObject):
    section("P5-04 B: modificadores y suavizado de curvas")
    purge_actions(bpy)
    host, curves = action_with_curves(
        bpy, "host", (("location", 0), ("location", 1)))
    add_modifiers(curves[0])
    curves[0].auto_smoothing = 'CONT_ACCEL'
    curves[1].auto_smoothing = 'NONE'
    expected = modifier_state(curves[0])
    check((expected[0]["blend_in"], expected[0]["blend_out"]) == (4, 30),
          "Host: la entrada y salida gradual de partida es 4 y 30")
    data = travel(BlAction.dump(host))
    client = bpy.data.actions.new("client")
    for attempt in ("primera carga", "recarga"):
        BlAction.load(data, client)
        got = client_curves(client)
        state = modifier_state(got["location", 0])
        for index, name in enumerate(("Noise", "Generator", "Limits", "Envelope")):
            check(len(state) == 4 and state[index] == expected[index],
                  f"{attempt}: el modificador {name} llega igual")
        check(got["location", 0].auto_smoothing == 'CONT_ACCEL'
              and got["location", 1].auto_smoothing == 'NONE',
              f"{attempt}: cada curva conserva su suavizado")
        worst = max(abs(got["location", 0].evaluate(frame / 2)
                        - curves[0].evaluate(frame / 2))
                    for frame in range(-10, 130))
        check(worst < 1e-5, f"{attempt}: la curva vale lo mismo ({worst:.6f})")

    for curve in data["slots"][host.slots[0].identifier]["fcurves"]:
        curve.pop("auto_smoothing", None)
    client = bpy.data.actions.new("old")
    BlAction.load(data, client)
    check(len(client_curves(client)) == 2,
          "un dump anterior al parche carga sin error")
    purge_actions(bpy)

    host = fresh_rig(bpy)
    host.pose.bones["ctl"]["stretch_length"] = 0.75
    driver_curve = host.driver_add('pose.bones["leg"].location', 0)
    variable = driver_curve.driver.variables.new()
    variable.name = "var"
    variable.targets[0].id = host
    variable.targets[0].data_path = SOURCE_PATH
    driver_curve.driver.expression = "var"
    add_modifiers(driver_curve)
    expected = modifier_state(driver_curve)
    evaluate(bpy, host)
    value = host.pose.bones["leg"].location.x
    data = travel(BlObject.dump(host))
    client = fresh_rig(bpy)
    for attempt in ("primera carga", "recarga"):
        BlObject.load(data, client)
        driver_curve = client.animation_data.drivers[0]
        check(modifier_state(driver_curve) == expected,
              f"driver, {attempt}: llegan los 4 modificadores de su curva")
        client.pose.bones["leg"].location.x = 0
        evaluate(bpy, client)
        got = client.pose.bones["leg"].location.x
        check(abs(value - 0.75) > 0.01 and abs(got - value) < 1e-5,
              f"driver, {attempt}: mismo resultado ({got:.4f}, Host {value:.4f})")


def addresses(items):
    return [item.as_pointer() for item in items]


def rig_addresses(obj):
    return {
        "constraints": {
            bone.name: addresses(bone.constraints) for bone in obj.pose.bones},
        "object": addresses(obj.constraints),
        "drivers": {(d.data_path, d.array_index): d.as_pointer()
                    for d in obj.animation_data.drivers},
        "bones": addresses(obj.data.bones),
    }


def unchanged_rig(bpy, BlObject, BlArmature):
    section("P5-04 A: recarga de un rig sin cambios")
    host = host_rig(bpy)
    for name in ("ctl", "thigh"):
        constraint = host.pose.bones[name].constraints.new('LIMIT_LOCATION')
        constraint.use_min_x = True
        constraint.min_x = -0.5
    host.pose.bones["ctl"].location = (0.1, 0.2, 0.3)
    host.pose.bones["leg"].rotation_mode = 'XYZ'
    host.pose.bones["leg"].rotation_euler = (0.3, 0.2, 0.1)
    evaluate(bpy, host)
    data = travel(BlObject.dump(host))
    armature_data = stamp(travel(BlArmature.dump(host.data)))

    client = fresh_rig(bpy)

    def load(new_data=data):
        BlArmature.load(armature_data, client.data)
        BlObject.load(new_data, client)
        evaluate(bpy, client)

    load()
    before = rig_addresses(client)
    # Reuse of a freed address could hide a rebuild; these keep them busy.
    fillers = []
    for _ in range(3):
        load()
        fillers.append(bpy.data.objects.new("filler", None))
        fillers[-1].constraints.new('LIMIT_SCALE')
        after = rig_addresses(client)
        for key, label in (("constraints", "constraints de los huesos"),
                           ("object", "constraints del objeto"),
                           ("drivers", "drivers"), ("bones", "huesos")):
            check(after[key] == before[key], f"no se reconstruyen: {label}")

    changed = travel(data)
    changed["pose"]["bones"]["thigh"]["constraints"][0]["min_x"] = -0.25
    before = rig_addresses(client)
    load(changed)
    after = rig_addresses(client)
    check(client.pose.bones["thigh"].constraints[0].min_x == -0.25,
          "llega el cambio de un constraint")
    check(after["constraints"]["ctl"] == before["constraints"]["ctl"]
          and after["constraints"]["leg"] == before["constraints"]["leg"]
          and after["drivers"] == before["drivers"],
          "y no se toca nada de los otros huesos")
    load()

    changed = travel(data)
    driver = next(d for d in changed["animation_data"]["drivers"]
                  if d["data_path"] == SCALE_PATH and d["array_index"] == 1)
    driver["driver"]["expression"] = "var * 0.5"
    before = rig_addresses(client)["drivers"]
    load(changed)
    after = rig_addresses(client)["drivers"]
    check(abs(client.pose.bones["thigh"].scale.y - 0.5) < 1e-5,
          "llega el cambio de un driver")
    kept = [key for key in before if after.get(key) == before[key]]
    check(len(after) == len(before) and len(kept) >= len(before) - 1,
          f"y los demas drivers siguen siendo los mismos ({len(kept)})")
    load()

    section("P5-04 A: lo cambiado en el Cliente se corrige")
    for label, distance, applied in (("0.00002", 2e-5, True),
                                     ("0.000005", 5e-6, False)):
        bone = client.pose.bones["ctl"]
        bone.location.x = data["pose"]["bones"]["ctl"]["location"][0] + distance
        constraint = bone.constraints[0]
        constraint.min_x = -0.5 + distance
        load()
        if applied:
            check(abs(bone.location.x - 0.1) < 1e-6
                  and client.pose.bones["ctl"].constraints[0].min_x == -0.5,
                  f"se aplica una diferencia de {label}")
        else:
            check(abs(bone.location.x - 0.1) < 1e-5,
                  f"una de {label} queda dentro de la tolerancia")

    leg = client.pose.bones["leg"]
    leg.rotation_mode = 'QUATERNION'
    leg.rotation_quaternion = (1, 0, 0, 0)
    leg.constraints.remove(leg.constraints[0])
    client.pose.bones["ctl"].constraints.new('LIMIT_SCALE')
    client.driver_remove(SCALE_PATH, 0)
    client.driver_add('pose.bones["ctl"].location', 2)
    client.animation_data.drivers.find(
        SCALE_PATH, index=2).driver.expression = "5"
    load()
    current = travel(BlObject.dump(client))
    check(leg.rotation_mode == 'XYZ'
          and max(abs(a - b) for a, b in zip(
              leg.rotation_euler, (0.3, 0.2, 0.1))) < 1e-5,
          "la rotacion vuelve con su modo")
    check([len(client.pose.bones[name].constraints)
           for name in ("ctl", "thigh", "leg")] == [1, 1, 1],
          "vuelve el constraint borrado y se va el agregado")
    check({(d["data_path"], d["array_index"]) for d in
           current["animation_data"]["drivers"]}
          == {(d["data_path"], d["array_index"]) for d in
              data["animation_data"]["drivers"]},
          "vuelve el driver borrado y se va el agregado")
    check(max(abs(value - 1) for value in client.pose.bones["thigh"].scale)
          < 1e-5, "el driver editado vuelve a su expresion")

    ctl = client.pose.bones["ctl"]
    del ctl["stretch_length"]
    evaluate(bpy, client)
    broken = [d for d in client.animation_data.drivers
              if d.data_path == SCALE_PATH and not d.driver.is_valid]
    load()
    check(broken and all(d.driver.is_valid for d in client.animation_data.drivers),
          f"los drivers invalidos ({len(broken)}) se crean de nuevo")

    bpy.context.view_layer.objects.active = client
    bpy.ops.object.mode_set(mode='EDIT')
    client.data.edit_bones["leg"].tail.x += 0.5
    bpy.ops.object.mode_set(mode='OBJECT')
    load()
    check(abs(client.data.bones["leg"].tail_local.x) < 1e-5,
          "un hueso movido en modo edicion vuelve a su sitio")
    for filler in fillers:
        bpy.data.objects.remove(filler)


def paused_frame(bpy, BlObject):
    section("P5-04 A: Cliente en pausa en otro fotograma")
    purge_actions(bpy)
    scene = bpy.context.scene
    rig = fresh_rig(bpy)
    bone = rig.pose.bones["ctl"]
    for frame, value in ((1, 0.0), (21, 4.0)):
        rig.location.x = bone.location.x = value
        rig.keyframe_insert("location", frame=frame)
        bone.keyframe_insert("location", frame=frame)
    rig.animation_data.action.uuid = "uuid-paused"
    driver = rig.driver_add('pose.bones["leg"].location', 0).driver
    driver.expression = "frame"
    scene.frame_set(1)
    data = travel(BlObject.dump(rig))
    scene.frame_set(21)
    for attempt in ("primera carga", "recarga"):
        BlObject.load(data, rig)
        bpy.context.view_layer.update()
        got = [round(value, 4) for value in (
            rig.location.x, bone.location.x,
            rig.pose.bones["leg"].location.x)]
        check(got == [4.0, 4.0, 21.0],
              f"{attempt}: objeto, hueso y driver en su fotograma: {got}")
    scene.frame_set(1)
    purge_actions(bpy)


def connected_bones(bpy, BlArmature):
    section("P5-04 A: radios de los huesos conectados")

    def rig(radius):
        obj = fresh_rig(bpy)
        bpy.ops.object.mode_set(mode='EDIT')
        bones = obj.data.edit_bones
        # Blender keeps the radii that both bones had before connecting them.
        bones["thigh"].tail_radius = radius
        bones["leg"].head_radius = radius / 2
        bones["leg"].use_connect = True
        bpy.ops.object.mode_set(mode='OBJECT')
        return obj

    host = rig(0.5)
    data = travel(BlArmature.dump(host.data))
    check(data["bones"]["leg"]["head_radius"] == 0.25,
          "Host: los dos radios de partida son distintos")
    client = fresh_rig(bpy)
    BlArmature.load(data, client.data)
    before = addresses(client.data.bones)
    check(client.data.bones["thigh"].tail_radius == 0.5,
          "llega el radio de la cola del padre")
    BlArmature.load(data, client.data)
    check(addresses(client.data.bones) == before,
          "la recarga no reconstruye los huesos")


def unchanged_action(bpy, BlAction, bl_action):
    section("P5-04 A: recarga de una accion")
    purge_actions(bpy)
    host, curves = action_with_curves(
        bpy, "host", [("location", index) for index in range(3)])
    add_modifiers(curves[1])
    data = travel(BlAction.dump(host))
    client = bpy.data.actions.new("client")
    BlAction.load(data, client)

    written = []
    original = bl_action.load_fcurve

    def spy(fcurve_data, fcurve):
        written.append(fcurve_data["dumped_array_index"])
        original(fcurve_data, fcurve)

    bl_action.load_fcurve = spy
    try:
        BlAction.load(data, client)
        check(written == [], f"sin cambios no se escriben curvas: {written}")

        del written[:]
        curves[2].keyframe_points.insert(15, 7.0)
        BlAction.load(travel(BlAction.dump(host)), client)
        check(written == [2], f"un keyframe nuevo escribe su curva: {written}")
        check(client_curves(client)["location", 2].evaluate(15) == 7.0,
              "y el keyframe llega")

        del written[:]
        data = travel(BlAction.dump(host))
        client_curves(client)["location", 0].keyframe_points.insert(5, 9.0)
        client_curves(client)["location", 1].modifiers[0].strength = 3.0
        BlAction.load(data, client)
        check(sorted(written) == [0, 1]
              and travel(BlAction.dump(client))["slots"].popitem()[1]["fcurves"]
              == data["slots"].popitem()[1]["fcurves"],
              f"las curvas tocadas en el Cliente vuelven: {written}")
    finally:
        bl_action.load_fcurve = original
    purge_actions(bpy)


def unchanged_mesh(bpy, BlObject, BlMesh):
    section("P5-04 A: recarga de una malla con pesos y shape keys")
    mesh = bpy.data.meshes.new("Body")
    mesh.from_pydata([(i % 4, i // 4, 0) for i in range(16)], [],
                     [(i, i + 1, i + 5, i + 4) for i in (0, 1, 2, 4, 5, 6)])
    mesh.uuid = "uuid-body-data"
    obj = bpy.data.objects.new("body", mesh)
    obj.uuid = "uuid-body"
    bpy.context.scene.collection.objects.link(obj)
    for name in ("a", "b"):
        obj.vertex_groups.new(name=name).add(range(0, 16, 2), 0.5, 'REPLACE')
    obj.shape_key_add(name="Basis")
    key = obj.shape_key_add(name="Smile")
    key.slider_max = 2.0
    key.value = 0.25
    key.data[3].co.z = 1.0
    driver = mesh.shape_keys.driver_add('key_blocks["Smile"].slider_min')
    driver.driver.expression = "0"
    obj.modifiers.new("Bend", 'SIMPLE_DEFORM').angle = 0.5
    obj.modifiers.new("Wave", 'WAVE').height = 0.25
    data = travel(BlObject.dump(obj))
    mesh_data = stamp(travel(BlMesh.dump(mesh)))

    def load():
        BlMesh.load(mesh_data, mesh)
        BlObject.load(data, obj)

    def mark():
        # Settings that do not travel: a rebuild resets them.
        obj.vertex_groups["a"].lock_weight = True
        mesh.shape_keys.key_blocks["Smile"].lock_shape = True
        return addresses(obj.modifiers)

    def kept(label, groups=True, keys=True):
        check(obj.vertex_groups["a"].lock_weight == groups,
              f"{label}: los pesos {'no ' * groups}se reconstruyen")
        check(mesh.shape_keys.key_blocks["Smile"].lock_shape == keys,
              f"{label}: las shape keys {'no ' * keys}se reconstruyen")

    load()
    modifiers = mark()
    load()
    kept("sin cambios")
    check(addresses(obj.modifiers) == modifiers,
          "sin cambios: los modificadores no se reconstruyen")

    smile = mesh.shape_keys.key_blocks["Smile"]
    smile.value = 1.5
    load()
    kept("otro valor de shape key")
    check(mesh.shape_keys.key_blocks["Smile"].value == 0.25,
          "el valor de la shape key se corrige")

    obj.vertex_groups["b"].add([4], 0.75, 'REPLACE')
    obj.modifiers["Wave"].height = 2.0
    load()
    kept("un peso cambiado", groups=False)
    check(abs(obj.vertex_groups["b"].weight(4) - 0.5) < 1e-6
          and obj.modifiers["Wave"].height == 0.25,
          "el peso y el modificador se corrigen")

    mark()
    mesh.shape_keys.key_blocks["Smile"].data[3].co.z = 3.0
    load()
    kept("una shape key deformada", keys=False)
    check(mesh.shape_keys.key_blocks["Smile"].data[3].co.z == 1.0
          and mesh.shape_keys.key_blocks["Smile"].slider_max == 2.0
          and len(mesh.shape_keys.animation_data.drivers) == 1,
          "la shape key se corrige y conserva su driver")

    mesh.vertices[5].co.z = 4.0
    load()
    check(mesh.vertices[5].co.z == 0.0
          and abs(obj.vertex_groups["b"].weight(4) - 0.5) < 1e-6
          and mesh.shape_keys.key_blocks["Smile"].data[3].co.z == 1.0,
          "un vertice movido vuelve, con sus pesos y shape keys")
    bpy.data.objects.remove(obj)


def unchanged_nodes(bpy, BlMaterial, BlWorld, BlNodeGroup):
    section("P5-04 A: recarga de nodos")
    material = bpy.data.materials.new("host")
    world = bpy.data.worlds.new("host")
    group = bpy.data.node_groups.new("host", 'ShaderNodeTree')
    group.interface.new_socket("Value", in_out='INPUT',
                               socket_type='NodeSocketFloat')
    for label, implementation, host in (("material", BlMaterial, material),
                                        ("World", BlWorld, world),
                                        ("grupo", BlNodeGroup, group)):
        if label != "grupo":
            host.use_nodes = True
        tree = getattr(host, "node_tree", None) or host
        fill_node_tree(tree, "Math", "Color")
        tree.nodes["Math"].inputs[0].default_value = 0.125
        tree.links.new(tree.nodes["Math"].inputs[1],
                       tree.nodes["Color"].outputs[0])
        data = travel(implementation.dump(host))
        stamp(data)
        implementation.load(data, host)
        # `hide` does not travel: a rebuild resets it.
        tree.nodes["Math"].hide = True
        tree.nodes.active = tree.nodes["Normal"]
        implementation.load(data, host)
        check(tree.nodes["Math"].hide, f"{label}: no se reconstruyen los nodos")
        check(tree_state(tree) == ("Math", ["Color"]),
              f"{label}: el nodo activo se corrige: {tree_state(tree)}")
        tree.nodes["Math"].inputs[0].default_value = 0.5
        tree.links.clear()
        implementation.load(data, host)
        check(tree.nodes["Math"].inputs[0].default_value == 0.125
              and any(link.to_node.name == "Math" for link in tree.links),
              f"{label}: el valor y el enlace tocados se corrigen")


def received(last, commit):
    """What a peer that held `last` ends up with."""
    from deepdiff import Delta
    from replication.objects import Commit
    wire = Commit()
    wire._deserialize(commit._serialize())
    assert isinstance(wire.delta, Delta)
    return travel(last) + wire.delta


def host_repository(datablocks):
    """Repository where the Host has already committed the datablocks."""
    from multi_user.bl_types import get_data_translation_protocol
    from replication import porcelain
    from replication.constants import UP
    from replication.repository import Repository
    repository = Repository(
        rdp=get_data_translation_protocol(), username="host")
    nodes = []
    for datablock in datablocks:
        node = repository.graph[porcelain.add(repository, datablock)]
        porcelain.commit(repository, node.uuid)
        node.state = UP
        nodes.append(node)
    return repository, nodes


class Counter:
    """Count the calls to a function of a module while the block runs."""

    def __init__(self, module, name):
        self.module, self.name, self.calls = module, name, 0

    def __enter__(self):
        self.original = getattr(self.module, self.name)

        def counted(*args, **kwargs):
            self.calls += 1
            return self.original(*args, **kwargs)

        setattr(self.module, self.name, counted)
        return self

    def __exit__(self, *_):
        setattr(self.module, self.name, self.original)


def edited_action(bpy):
    """Each edit of an animator reaches the peers, sending only its curve."""
    from replication import porcelain
    from replication.constants import COMMITED, UP
    section("P5-05: editar una accion en el Host")
    purge_actions(bpy)
    paths = [(f'pose.bones["{name}"].{path}', index)
             for name in ("hand.L", "hand's", *(f"b{n}" for n in range(10)))
             for path in ("location", "scale") for index in range(3)]
    action, curves = action_with_curves(bpy, "host", paths)
    repository, (node,) = host_repository([action])

    def edit(label, change, most=0.1):
        change()
        last = node.data
        whole = len(pickle.dumps(last))
        porcelain.commit(repository, node.uuid)
        sent = node.state == COMMITED
        same = sent and received(last, node.last_commit) == node.data
        size = len(node.last_commit._serialize()[-1]) if sent else 0
        check(same and node.data == repository.rdp.dump(
            action, stamp_uuid=node.uuid), f"{label}: llega igual")
        check(0 < size < whole * most,
              f"{label}: solo viaja lo que cambia ({size} de {whole} bytes)")
        node.state = UP

    edit("insertar un keyframe",
         lambda: curves[40].keyframe_points.insert(15, 7.0))
    edit("insertar en un hueso con comilla en el nombre",
         lambda: curves[7].keyframe_points.insert(15, 7.0))

    def move():
        curves[3].keyframe_points[1].co.y += 0.5
        curves[3].keyframe_points[1].handle_left.x -= 1
    edit("mover un keyframe", move)
    edit("cambiar la interpolacion",
         lambda: setattr(curves[3].keyframe_points[0], 'interpolation',
                         'CONSTANT'))
    edit("borrar un keyframe", lambda: curves[12].keyframe_points.remove(
        curves[12].keyframe_points[0]))
    edit("curva nueva", lambda: curves.new(
        'pose.bones["new"].location', index=0).keyframe_points.insert(1, 2.0))
    edit("borrar una curva del medio", lambda: curves.remove(curves[20]))

    def several():
        for curve in (curves[0], curves[30], curves[-1]):
            curve.keyframe_points.insert(33, 1.5)
    edit("insertar en varias curvas a la vez", several, 0.2)

    porcelain.commit(repository, node.uuid)
    check(node.state == UP, "sin cambios no se envia nada")
    purge_actions(bpy)


def random_dumps(BlAction):
    """Any two dumps: the changes turn one into the other."""
    from deepdiff import Delta
    section("P5-05: cambios entre dos volcados cualesquiera")
    generator = random.Random(5)
    names = ['a', 'b c', "it's", 'say "hi"', '["x"]', 'a.b', '0', '12',
             "both\"'", 'ñ', 'back\\slash', '', 'root[1]']

    def value(depth):
        kind = generator.random()
        if depth < 4 and kind < 0.35:
            return {generator.choice(names): value(depth + 1)
                    for _ in range(generator.randint(0, 5))}
        if depth < 4 and kind < 0.5:
            return [{'n': generator.randint(0, 9), 'v': value(depth + 2)}
                    for _ in range(generator.randint(0, 14))]
        if kind < 0.6:
            return [generator.random() for _ in range(generator.randint(0, 4))]
        return generator.choice([1, 2.5, 'x', '', None, True, b'\0\1', (1, 2)])

    def edit(data, depth=0):
        kind = generator.random()
        if isinstance(data, dict):
            if data and kind < 0.6:
                key = generator.choice(list(data))
                data[key] = edit(data[key], depth + 1)
            elif data and kind < 0.75:
                del data[generator.choice(list(data))]
            else:
                data[generator.choice(names)] = value(depth + 1)
            return data
        if isinstance(data, list):
            start = generator.randint(0, max(len(data) - 1, 0))
            if data and kind < 0.4:
                data[start] = edit(data[start], depth + 1)
            elif data and kind < 0.7:
                del data[start:start + generator.randint(1, 3)]
            else:
                data[start:start] = [{'n': 99, 'v': value(3)}] * 2
            return data
        return value(depth)

    wrong = 0
    for _ in range(1500):
        last = {name: value(1) for name in generator.sample(names, 6)}
        current = travel(last)
        for _ in range(generator.randint(1, 3)):
            current = edit(current)
        delta = BlAction.compute_delta(last, current)
        try:
            result = (travel(last) + Delta(delta.dumps())
                      if delta and delta.diff else last)
            wrong += result != current
        except Exception:
            wrong += 1
    check(wrong == 0, f"1500 pares al azar llegan iguales ({wrong} mal)")


def quick_host(bpy, BlObject, BlAction, BlArmature, BlMaterial):
    """Nothing changed: no DeepDiff. The cost follows what changed."""
    from deepdiff import diff
    section("P5-05: coste en el Host")

    def compares(label, implementation, datablock):
        last = implementation.dump(datablock)
        current = implementation.dump(datablock)
        with Counter(diff.DeepDiff, '__init__') as deep:
            delta = implementation.compute_delta(last, current)
        check(not deep.calls and (delta is None or not delta.diff),
              f"{label} sin cambios: ni DeepDiff ni envio")

    rig = host_rig(bpy)
    compares("rig", BlObject, rig)
    compares("esqueleto", BlArmature, rig.data)
    material = bpy.data.materials.new("mat")
    material.use_nodes = True
    compares("material", BlMaterial, material)

    for bones in (10, 100, 500):
        purge_actions(bpy)
        action, curves = action_with_curves(bpy, "host", [
            (f'pose.bones["b{bone}"].{path}', index)
            for bone in range(bones)
            for path in ("location", "rotation_euler", "scale")
            for index in range(3)])
        start = time.perf_counter()
        last = BlAction.dump(action)
        dump = time.perf_counter() - start
        current = BlAction.dump(action)
        start = time.perf_counter()
        BlAction.compute_delta(last, current)
        equal = time.perf_counter() - start
        curves[1].keyframe_points.insert(15, 7.0)
        current = BlAction.dump(action)
        start = time.perf_counter()
        BlAction.compute_delta(last, current)
        insert = time.perf_counter() - start
        check(equal < dump and insert < dump,
              f"{bones} huesos: comparar cuesta menos que leer (leer {dump:.4f}"
              f" s, sin cambios {equal:.4f} s, un keyframe {insert:.4f} s)")
    purge_actions(bpy)


def dumped_values(bpy, dump_anything, bl_mesh):
    """The quick reads give the same values as asking each item."""
    section("P5-05: lecturas rapidas")
    purge_actions(bpy)
    _, curves = action_with_curves(bpy, "host", [("location", 0)])
    keys = curves[0].keyframe_points
    keys[0].interpolation = 'BEZIER'
    keys[1].interpolation = 'ELASTIC'
    keys[1].easing = 'EASE_IN_OUT'
    keys[2].handle_left_type = 'VECTOR'
    for name in ('interpolation', 'easing', 'handle_left_type', 'type'):
        items = keys[0].bl_rna.properties[name].enum_items
        check(dump_anything.np_dump_collection_enum(keys, name)
              == [items[getattr(key, name)].value for key in keys],
              f"keyframes: {name}")

    mesh = bpy.data.meshes.new("flags")
    mesh.from_pydata([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (2, 0, 0)],
                     [], [(0, 1, 2), (0, 2, 3), (1, 4, 2)])

    def reads(label):
        data = bl_mesh.BlMesh.dump(mesh)
        check(data["edges"] == dump_anything.np_dump_collection(
            mesh.edges, bl_mesh.EDGE)
            and data["polygons"] == dump_anything.np_dump_collection(
                mesh.polygons, bl_mesh.POLYGON), f"malla {label}")

    reads("recien creada")
    mesh.edges[1].use_seam = True
    mesh.edges[2].use_edge_sharp = True
    mesh.polygons[0].use_smooth = False
    mesh.polygons[1].use_smooth = True
    mesh.polygons[2].material_index = 3
    reads("con costuras, bordes, suavizado y materiales")
    mesh.attributes.remove(mesh.attributes["material_index"])
    mesh.attributes.new("material_index", 'FLOAT', 'POINT')
    reads("con un atributo ajeno del mismo nombre")
    bpy.data.meshes.remove(mesh)
    empty = bpy.data.meshes.new("empty")
    check(bl_mesh.BlMesh.dump(empty)["edges"] == {}, "malla vacia")
    bpy.data.meshes.remove(empty)


def changed_images(bpy, bl_image, workdir):
    """Images are looked at on every change of the scene."""
    from multi_user import handlers
    from multi_user.bl_types import bl_file
    from replication import porcelain
    from replication.constants import COMMITED, UP
    section("P5-05: imagenes")

    path = workdir / "image.tga"
    source = bpy.data.images.new("source", 8, 8)
    source.file_format = 'TARGA_RAW'
    source.filepath_raw = str(path)
    source.save()
    image = bpy.data.images.load(str(path))
    first = bl_image.BlImage.dump(image)
    with Counter(bl_file, 'file_content_hash') as reads:
        bl_image.BlImage.dump(image)
    check(reads.calls == 0, "un archivo sin cambios no se vuelve a leer")
    content = bytearray(path.read_bytes())
    content[-1] ^= 255
    path.write_bytes(content)
    changed = path.stat().st_mtime_ns + 10**9
    os.utime(path, ns=(changed, changed))
    check(bl_image.BlImage.dump(image)["file_hash"] != first["file_hash"],
          "un archivo cambiado llega, aunque mida lo mismo")

    images = []
    for index in range(4):
        packed = bpy.data.images.new(f"packed{index}", 8, 8)
        packed.pack(data=bytes(content), data_len=len(content))
        images.append(packed)
    repository, nodes = host_repository(images)
    real, pushed = handlers.session.repository, []
    real_push = porcelain.push
    handlers.session.repository = repository
    porcelain.push = lambda repo, remote, uuid: pushed.append(
        repo.graph[uuid].state == COMMITED)

    def scene_change():
        with Counter(porcelain, 'commit') as commits:
            handlers.update_external_dependencies()
        sent = [index for index, node in enumerate(nodes)
                if node.state == COMMITED]
        for node in nodes:
            node.state = UP
        return commits.calls, sent

    try:
        calls = [scene_change() for _ in range(4)]
        check(calls == [(1, [])] * 4,
              f"empaquetadas sin cambios: una lectura por vez: {calls}")
        images[2].colorspace_settings.name = 'Non-Color'
        check(scene_change()[1] == [2], "un ajuste nuevo llega al momento")
        images[1].pack(data=bytes(content) + b'\0', data_len=len(content) + 1)
        check(scene_change()[1] == [1], "otro contenido llega al momento")
        content[-2] ^= 255
        images[0].pack(data=bytes(content), data_len=len(content))
        sent = [scene_change()[1] for _ in range(4)]
        check(sorted(sent) == [[], [], [], [0]]
              and nodes[0].data['packed'] == bytes(content),
              f"otro contenido del mismo tamano llega por turno: {sent}")
    finally:
        handlers.session.repository = real
        porcelain.push = real_push
    for image in list(bpy.data.images):
        bpy.data.images.remove(image)


def frame_changes(bpy):
    """A change of frame sends nothing until the frame stops changing."""
    from types import SimpleNamespace

    from multi_user import handlers, live_sync
    from replication import porcelain
    from replication.constants import COMMITED, STATE_ACTIVE, UP
    section("P5-05b: cambiar de fotograma en el Host")
    purge_actions(bpy)
    rig = fresh_rig(bpy)
    scene = bpy.context.scene
    scene.uuid = "not-in-the-session"
    action, curves = action_with_curves(
        bpy, "host", [('pose.bones["thigh"].location', 0)])
    rig.animation_data_create().action = action
    rig.animation_data.action_slot = action.slots[0]
    mesh = bpy.data.meshes.new("still")
    still = bpy.data.objects.new("still", mesh)
    scene.collection.objects.link(still)
    material = bpy.data.materials.new("mat")
    mesh.materials.append(material)
    datablocks = (action, material, still, rig)
    repository, nodes = host_repository(datablocks)
    names = dict(zip((node.uuid for node in nodes),
                     ("action", "material", "still", "rig")))
    sent, read = [], []

    def push(repo, remote, uuid, force=False):
        if repo.graph[uuid].state == COMMITED:
            sent.append(names[uuid])
            repo.graph[uuid].state = UP

    def commit(repo, uuid):
        read.append(names[uuid])
        real_commit(repo, uuid)

    real = (handlers.session, live_sync.is_host, porcelain.push,
            porcelain.commit, porcelain.purge_orphan_nodes)
    real_commit = porcelain.commit
    handlers.session = SimpleNamespace(
        state=STATE_ACTIVE, repository=repository)
    live_sync.is_host = lambda: True
    porcelain.push, porcelain.commit = push, commit
    porcelain.purge_orphan_nodes = lambda repo: None
    bpy.app.handlers.depsgraph_update_post.append(handlers.on_scene_update)

    def report(frame=None):
        """Blender reports every datablock, and the new frame if there is one."""
        sent.clear(), read.clear()
        if frame is not None:
            handlers._evaluated_frames[scene.name] = frame - 1.0
        for datablock in datablocks:
            datablock.update_tag()
        bpy.context.view_layer.update()
        return sorted(sent)

    def stop():
        """The frame has stopped long enough: run the timer until it ends."""
        sent.clear(), read.clear()
        handlers._last_frame_change -= handlers.FRAME_SETTLE_TIME
        steps = 0
        while handlers.publish_deferred() is not None and steps < 50:
            steps += 1
        return sorted(sent)

    try:
        handlers.track_frame(scene)
        report()
        check("action" in read, "sin cambio de fotograma se envia al momento")

        here = scene.frame_current_final
        material.roughness = 0.9
        curves[0].keyframe_points.insert(33, 5.0)
        check(report(here) == [] and read == [],
              f"al cambiar de fotograma no se lee nada: {read}")
        wait = handlers.publish_deferred()
        check(0 < wait <= handlers.FRAME_SETTLE_TIME and read == [],
              "mientras no se detiene, espera")
        check(stop() == ["action", "material"],
              f"al detenerse se envia lo que cambio: {sent}")
        check("rig" not in read and "still" not in read,
              f"sin leer los objetos que solo se animan: {read}")
        check(stop() == [] and read == [], "y no se repite")

        still.location.x = 4
        report(here)
        check(stop() == ["still"],
              "un objeto sin animacion que se movio se envia")

        curves[0].keyframe_points.insert(44, 5.0)
        check(report() == ["action"],
              "un keyframe despues del scrub se envia al momento")

        handlers._evaluated_frames[scene.name] = here - 7
        handlers.track_frame(scene)
        curves[0].keyframe_points.insert(55, 5.0)
        check(report() == ["action"],
              "y tambien despues de reproducir la animacion")

        handlers._evaluated_frames[scene.name] = here - 7
        handlers.resolve_deps_graph(None)
        still.location.x = 5
        check("still" in report(), "lo que restaura un deshacer se envia")

        report(here)
        real_transform = live_sync.interactive_transform_active
        live_sync.interactive_transform_active = lambda: True
        stop_now = handlers._last_frame_change
        handlers._last_frame_change = stop_now - 1
        read.clear()
        waits = handlers.publish_deferred()
        live_sync.interactive_transform_active = real_transform
        check(waits and read == [], "no se envia en mitad de un arrastre")

        handlers.session.state = 0
        check(handlers.publish_deferred() is None and not handlers._deferred,
              "al terminar la sesion se olvida lo pendiente")
        handlers.session.state = STATE_ACTIVE

        live_sync.is_host = lambda: False
        report(here)
        check(not handlers._deferred, "el Cliente no deja nada pendiente")
    finally:
        bpy.app.handlers.depsgraph_update_post.remove(handlers.on_scene_update)
        (handlers.session, live_sync.is_host, porcelain.push,
         porcelain.commit, porcelain.purge_orphan_nodes) = real
        handlers._evaluated_frames.clear()
        scene.uuid = ""
    purge_actions(bpy)


def bone_display(bpy, BlObject):
    section("P5-06: como se dibujan los huesos")
    # Blender 5.0 added some of them.
    values = {name: value for name, value in (
        ("custom_shape_translation", (1.0, 2.0, 3.0)),
        ("custom_shape_rotation_euler", (0.5, 0.25, 0.125)),
        ("custom_shape_wire_width", 4.0),
        ("use_transform_at_custom_shape", True),
        ("use_transform_around_custom_shape", True),
        ("hide", True),
    ) if name in bpy.types.PoseBone.bl_rna.properties}

    def held(bone):
        got = {}
        for name in values:
            value = getattr(bone, name)
            got[name] = tuple(value) if hasattr(value, "__len__") else value
        return got

    host = fresh_rig(bpy)
    bones = host.pose.bones
    # Each one points to a bone that loads after it, and before it.
    bones["ctl"].custom_shape_transform = bones["leg"]
    bones["leg"].custom_shape_transform = bones["ctl"]
    for name, value in values.items():
        setattr(bones["ctl"], name, value)
    expected = held(bones["ctl"])
    data = travel(BlObject.dump(host))
    bones["leg"].custom_shape_transform = None
    bones["ctl"].custom_shape_transform = bones["thigh"]
    changed = travel(BlObject.dump(host))

    client = fresh_rig(bpy)
    for attempt in ("primera carga", "recarga"):
        BlObject.load(data, client)
        bones = client.pose.bones
        check(bones["ctl"].custom_shape_transform == bones["leg"]
              and bones["leg"].custom_shape_transform == bones["ctl"]
              and bones["thigh"].custom_shape_transform is None,
              f"{attempt}: cada hueso apunta como el hueso que toma de guia")
        for name, value in held(bones["ctl"]).items():
            check(value == expected[name], f"{attempt}: {name} llega: {value}")
    BlObject.load(changed, client)
    check(bones["leg"].custom_shape_transform is None
          and bones["ctl"].custom_shape_transform == bones["thigh"],
          "cambiarlo o quitarlo en el Host tambien llega")

    for bone in changed["pose"]["bones"].values():
        for name in ("custom_shape_transform", *values):
            bone.pop(name, None)
    BlObject.load(changed, client)
    check(bones["ctl"].custom_shape_transform == bones["thigh"],
          "un dump anterior al parche carga sin error")


def bezier_handles(bpy, BlCurve):
    section("P5-06: tipos de asa de las curvas Bezier")

    def curve(name):
        data = bpy.data.curves.new(name, 'CURVE')
        data.dimensions = '3D'
        return data

    types = ('AUTO', 'VECTOR', 'ALIGNED', 'FREE')
    host = curve("host")
    points = host.splines.new('BEZIER').bezier_points
    points.add(3)
    for index, (point, kind) in enumerate(zip(points, types)):
        point.co = (index, index % 2, index * 0.5)
        point.handle_left_type = kind
        point.handle_right_type = kind
        if kind in {'ALIGNED', 'FREE'}:
            point.handle_left = (index - 0.4, 0.2, index * 0.5)
            point.handle_right = (index + 0.8, 1.4, index * 0.5)
    bpy.context.view_layer.update()

    def state(data):
        return [(point.handle_left_type, point.handle_right_type)
                for point in data.splines[0].bezier_points]

    def distance(a, b):
        return max(
            (getattr(p, name) - getattr(q, name)).length
            for p, q in zip(a.splines[0].bezier_points,
                            b.splines[0].bezier_points)
            for name in ("co", "handle_left", "handle_right"))

    data = travel(BlCurve.dump(host))
    client = curve("client")
    for attempt in ("primera carga", "recarga"):
        BlCurve.load(data, client)
        check(state(client) == [(kind, kind) for kind in types],
              f"{attempt}: llegan los tipos: {state(client)}")
        check(distance(host, client) < 1e-5,
              f"{attempt}: y las asas quedan en su sitio "
              f"({distance(host, client):.6f})")
    host.splines[0].bezier_points[1].co.y = 3
    client.splines[0].bezier_points[1].co.y = 3
    for datablock in (host, client):
        obj = bpy.data.objects.new("holder", datablock)
        bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.update()
    check(distance(host, client) < 1e-5,
          "al mover un punto, las asas automaticas responden igual")

    for spline in data["splines"].values():
        spline["bezier_points"].pop("handle_left_type", None)
        spline["bezier_points"].pop("handle_right_type", None)
    old = curve("old")
    BlCurve.load(data, old)
    check(len(old.splines) == 1, "un dump anterior al parche carga sin error")


def curve_switches(bpy, BlAction, BlObject):
    section("P5-06: silenciado y extrapolacion de las curvas")
    purge_actions(bpy)
    host, curves = action_with_curves(
        bpy, "host", (("location", 0), ("location", 1)))
    curves[0].extrapolation = 'LINEAR'
    curves[1].mute = True
    data = travel(BlAction.dump(host))
    client = bpy.data.actions.new("client")
    for attempt in ("primera carga", "recarga"):
        BlAction.load(data, client)
        got = client_curves(client)
        state = [(got["location", index].extrapolation,
                  got["location", index].mute) for index in (0, 1)]
        check(state == [('LINEAR', False), ('CONSTANT', True)],
              f"{attempt}: llegan los dos ajustes: {state}")
        check(abs(got["location", 0].evaluate(60)
                  - curves[0].evaluate(60)) < 1e-4,
              f"{attempt}: la curva sigue igual despues del ultimo keyframe")
    curves[1].mute = False
    BlAction.load(travel(BlAction.dump(host)), client)
    check(not client_curves(client)["location", 1].mute,
          "dejar de silenciarla tambien llega")
    for curve in data["slots"][host.slots[0].identifier]["fcurves"]:
        curve.pop("mute", None)
        curve.pop("extrapolation", None)
    BlAction.load(data, client)
    check(client_curves(client)["location", 0].extrapolation == 'LINEAR',
          "un dump anterior al parche carga sin error")
    purge_actions(bpy)

    host = fresh_rig(bpy)
    driver_curve = host.driver_add('pose.bones["leg"].location', 0)
    driver_curve.driver.expression = "1"
    driver_curve.mute = True
    data = travel(BlObject.dump(host))
    client = fresh_rig(bpy)
    BlObject.load(data, client)
    check(client.animation_data.drivers[0].mute,
          "un driver silenciado llega silenciado")
    purge_actions(bpy)


def finished_transform(live_sync):
    from types import SimpleNamespace
    section("P5-06: una transformacion terminada no sigue en curso")

    def operator(name):
        return SimpleNamespace(bl_idname=name)

    def active(finished, *windows):
        manager = SimpleNamespace(
            operators=[operator(name) for name in finished],
            windows=[SimpleNamespace(
                modal_operators=[operator(name) for name in running])
                for running in windows])
        live("transform").bpy = SimpleNamespace(
            context=SimpleNamespace(window_manager=manager))
        return live_sync.interactive_transform_active() is not None

    real = live("transform").bpy
    try:
        check(not active(["TRANSFORM_OT_translate"], []),
              "soltar el hueso basta para volver a enviar")
        check(active([], ["TRANSFORM_OT_translate"]),
              "un arrastre se detecta aunque sea el primero")
        check(active([], [], ["VIEW3D_OT_x", "TRANSFORM_OT_rotate"]),
              "tambien en otra ventana o debajo de otro operador")
        check(not active([], ["SCREEN_OT_animation_step"]),
              "otro operador en curso no detiene el envio")
    finally:
        live("transform").bpy = real


def overlay_keys(bpy, BlAction, BlObject, live_sync):
    """The keyframes of the live overlay never outlive it."""
    from types import SimpleNamespace

    from multi_user import timers
    from replication.constants import FETCHED, STATE_ACTIVE, UP
    section("P5-06: keyframes temporales del Cliente")
    path = 'pose.bones["ctl"].location'

    def setup():
        purge_actions(bpy)
        rig = fresh_rig(bpy)
        action, curves = action_with_curves(bpy, "rig", [(path, 0)])
        action.uuid = "uuid-rig-action"
        rig.animation_data_create().action = action
        rig.animation_data.action_slot = action.slots[0]
        other, _ = action_with_curves(bpy, "other", [(path, 0)])
        other.uuid = "uuid-other-action"
        return rig, action, other

    def send(applier, action, value=4.0):
        applier.apply({
            "channel": "live_sync", "action": action,
            "armature_uuid": "uuid-rig", "bone_name": "ctl", "frame": 30,
            "location": (value, 5.0, 6.0), "rotation_mode": "QUATERNION",
            "rotation": (1.0, 0.0, 0.0, 0.0), "scale": (1.0, 1.0, 1.0)})

    def keys(action):
        return {(curve.data_path, curve.array_index): tuple(
                    (round(point.co.x, 3), round(point.co.y, 3))
                    for point in curve.keyframe_points)
                for curve in action.layers[0].strips[0].channelbags[0].fcurves}

    def receive(nodes, applier):
        """Run the timer that applies what arrived from the Host."""
        graph = {uuid: SimpleNamespace(
            uuid=uuid, state=FETCHED, instance=instance, data=data,
            dependencies=deps) for uuid, instance, data, deps in nodes}

        class Graph(dict):
            def rbfs_from(self, uuid):
                return [*self[uuid].dependencies, uuid]

            def get_parents(self, uuid):
                return []

        graph = Graph(graph)
        loaders = {"Action": BlAction, "Object": BlObject}

        def apply(repository, uuid, force=False):
            for dep in graph.rbfs_from(uuid):
                node = graph[dep]
                if node.state == FETCHED or force:
                    loader = loaders.get(node.data["type_id"])
                    if loader:
                        loader.load(node.data, node.instance)
                    node.state = UP

        def implementation(instance):
            return SimpleNamespace(
                bl_reload_parent=False,
                bl_reload_child=isinstance(instance, bpy.types.Material))

        real = (timers.session, timers.porcelain, live_sync.engine.clients["pose"])
        timers.session = SimpleNamespace(
            state=STATE_ACTIVE, repository=SimpleNamespace(
                graph=graph, rdp=SimpleNamespace(
                    get_implementation=implementation)))
        timers.porcelain = SimpleNamespace(apply=apply)
        live_sync.engine.clients["pose"] = applier
        try:
            timers.ApplyTimer().execute()
        finally:
            timers.session, timers.porcelain, live_sync.engine.clients["pose"] = real

    def dumped(implementation, datablock, kind):
        return {**travel(implementation.dump(datablock)), "type_id": kind}

    rig, action, other = setup()
    before = keys(action)
    applier = live("pose").ClientPoseApplier()
    send(applier, "start")
    send(applier, "update")
    check((30.0, 4.0) in keys(action)[path, 0], "el temporal esta puesto")
    data = dumped(BlAction, other, "Action")
    receive([("uuid-other-action", other, data, [])], applier)
    send(applier, "end")
    check(keys(action) == before,
          "si llega la Action de otro objeto, el temporal se quita al terminar")

    rig, action, other = setup()
    material = bpy.data.materials.new("mat")
    applier = live("pose").ClientPoseApplier()
    send(applier, "start")
    send(applier, "update")
    receive([("mat", material, {"type_id": "Material"}, ["uuid-other-action"]),
             ("uuid-other-action", other, data, [])], applier)
    send(applier, "end")
    check(keys(action) == before, "tampoco queda si llega un material animado")

    # The Host inserts a keyframe where the overlay was: its data wins.
    for name, order in (("la Action", 1), ("el objeto y con el su Action", 0)):
        rig, action, other = setup()
        curve = client_curves(action)[path, 0]
        curve.keyframe_points.insert(30, 9.0)
        confirmed = keys(action)
        data = dumped(BlAction, action, "Action")
        pose = dumped(BlObject, rig, "Object")
        curve.keyframe_points.remove(curve.keyframe_points[-1])
        applier = live("pose").ClientPoseApplier()
        send(applier, "start")
        send(applier, "update")
        nodes = [("uuid-rig", rig, pose, ["uuid-rig-action"]),
                 ("uuid-rig-action", action, data, [])]
        receive(nodes[order:], applier)
        send(applier, "end")
        check(keys(action) == confirmed,
              f"si llega {name}, queda el keyframe del Host")

    rig, action, other = setup()
    applier = live("pose").ClientPoseApplier()
    send(applier, "start")
    send(applier, "update")
    rig.animation_data.action = other
    rig.animation_data.action_slot = other.slots[0]
    send(applier, "update", 7.0)
    check(keys(action) == before,
          "si el rig cambia de Action, se quita de la anterior")
    check((30.0, 7.0) in keys(other)[path, 0], "y pasa a la nueva")
    send(applier, "end")
    check(keys(other) == before, "de donde tambien se quita al terminar")

    rig, action, other = setup()
    rig.animation_data.action = None
    applier = live("pose").ClientPoseApplier()
    send(applier, "start")
    send(applier, "update")
    rig.animation_data.action = action
    rig.animation_data.action_slot = action.slots[0]
    send(applier, "end")
    check(rig.animation_data.action == action and keys(action) == before,
          "si el rig recibe una Action durante el arrastre, la conserva")
    check(not [a for a in bpy.data.actions if a.name.startswith("TL_")],
          "sin dejar la Action temporal")
    purge_actions(bpy)


def drive(owner, name, rig):
    """Have the property follow the position of the ctl bone."""
    driver = owner.driver_add(name).driver
    driver.type = 'SUM'
    source = driver.variables.new()
    source.targets[0].id = rig
    source.targets[0].data_path = 'pose.bones["ctl"].location.x'


def edit_scene(bpy):
    """A rig and a mesh bound to it, with something of each kind to edit."""
    purge_actions(bpy)
    rig = fresh_rig(bpy)
    scene = bpy.context.scene
    ctl, thigh = rig.pose.bones["ctl"], rig.pose.bones["thigh"]
    ctl["slider"], ctl["keyed"] = 0.5, 0.5
    follow = thigh.constraints.new('COPY_ROTATION')
    follow.target, follow.subtarget = rig, "ctl"
    driven = thigh.constraints.new('COPY_SCALE')
    drive(driven, "influence", rig)
    space = rig.pose.bones["leg"].constraints.new('ARMATURE')
    for bone in ("ctl", "thigh"):
        target = space.targets.new()
        target.target, target.subtarget = rig, bone
    drive(space.targets[1], "weight", rig)
    action, _ = action_with_curves(
        bpy, "rig", [('pose.bones["ctl"]["keyed"]', 0)])
    rig.animation_data.action = action
    rig.animation_data.action_slot = action.slots[0]

    mesh = bpy.data.meshes.new("skin")
    mesh.from_pydata([(x, 0, 0) for x in range(1200)], [], [])
    skin = bpy.data.objects.new("skin", mesh)
    scene.collection.objects.link(skin)
    skin.parent = rig
    skin.modifiers.new("Armature", 'ARMATURE').object = rig
    group = skin.vertex_groups.new(name="thigh")
    group.add(range(1200), 0.5, 'REPLACE')
    for name in ("Basis", "free", "driven"):
        skin.shape_key_add(name=name)
    drive(mesh.shape_keys.key_blocks["driven"], "value", rig)
    bpy.context.view_layer.update()
    return rig, skin


def told_edits(bpy, BlObject, BlArmature):
    """What is, and what is not, an edit of an object."""
    from multi_user.bl_types.edits import edits
    section("P5-07: que es una edicion de un objeto")
    rig, skin = edit_scene(bpy)
    ctl, thigh = rig.pose.bones["ctl"], rig.pose.bones["thigh"]
    keys = skin.data.shape_keys.key_blocks
    space = rig.pose.bones["leg"].constraints[0]
    impl = {rig: BlObject, skin: BlObject, rig.data: BlArmature}

    def edited(datablock, change, live=False):
        last = stamp(impl[datablock].dump(datablock))
        change()
        bpy.context.view_layer.update()
        return any(edits(datablock, last, live))

    def put(owner, name, value):
        return lambda: setattr(owner, name, value)

    for datablock in impl:
        check(not edited(datablock, lambda: None),
              f"{datablock.name}: sin tocarlo, nada")

    # Not edits.
    check(not edited(rig, put(ctl, "location", (0.7, 0, 0))),
          "posar un hueso no lo es, ni lo que mueve con drivers")
    check(abs(keys["driven"].value - 0.7) < 1e-4
          and abs(thigh.constraints[1].influence - 0.7) < 1e-4
          and abs(space.targets[1].weight - 0.7) < 1e-4,
          "(los drivers se movieron)")
    check(not edited(skin, put(ctl, "location", (0.2, 0, 0))),
          "ni la malla que deforma, aunque cambie una shape key con driver")
    check(not edited(rig, lambda: ctl.__setitem__("keyed", 0.9)),
          "ni una propiedad que escribe la animacion")
    check(edited(rig, put(rig, "location", (3, 0, 0))),
          "mover un objeto si, aunque su Action anime otra cosa")
    check(edited(skin, put(skin, "location", (3, 0, 0)), live=True),
          "tambien si ya va por el canal en vivo (AC-F5C-36)")
    check(edited(skin, put(skin, "location", (4, 0, 0))),
          "mover otro objeto sin animacion si lo es")

    # Edits.
    def driver_edit():
        rig.animation_data.drivers[0].driver.expression = "var * 2"
        rig.animation_data.drivers[0].driver.type = 'SCRIPTED'

    for label, datablock, change in (
            ("un constraint de hueso nuevo", rig,
             lambda: ctl.constraints.new('LIMIT_SCALE')),
            ("la influencia de un constraint", rig,
             put(thigh.constraints[0], "influence", 0.3)),
            ("el peso de un destino", rig,
             put(space.targets[0], "weight", 0.3)),
            ("una propiedad de hueso", rig,
             lambda: ctl.__setitem__("slider", 0.8)),
            ("una propiedad de hueso nueva", rig,
             lambda: ctl.__setitem__("nueva", 1)),
            ("el modo de rotacion", rig, put(ctl, "rotation_mode", 'XYZ')),
            ("la forma de un hueso", rig, put(ctl, "custom_shape", skin)),
            ("bloquear un canal de IK", rig, put(thigh, "lock_ik_x", True)),
            ("un driver", rig, driver_edit),
            ("dejar el objeto sin Action", rig,
             put(rig.animation_data, "action", None)),
            ("la visualizacion", rig, put(rig, "show_in_front", True)),
            ("un hueso que no deforma", rig.data,
             put(rig.data.bones["ctl"], "use_deform", False)),
            ("el nombre", skin, put(skin, "name", "otro")),
            ("el color", skin, put(skin, "color", (1, 0, 0, 1))),
            ("no renderizar", skin, put(skin, "hide_render", True)),
            ("un modificador nuevo", skin,
             lambda: skin.modifiers.new("Subsurf", 'SUBSURF')),
            ("un valor de modificador", skin,
             lambda: setattr(skin.modifiers["Subsurf"], "levels", 3)),
            ("el orden de los modificadores", skin,
             lambda: skin.modifiers.move(0, 1)),
            ("quitar un modificador", skin,
             lambda: skin.modifiers.remove(skin.modifiers["Subsurf"])),
            ("un constraint de objeto", skin,
             lambda: skin.constraints.new('LIMIT_LOCATION')),
            ("quitarlo", skin,
             lambda: skin.constraints.remove(skin.constraints[0])),
            ("un peso", skin,
             lambda: skin.vertex_groups[0].add([1100], 0.25, 'REPLACE')),
            ("un grupo de vertices", skin,
             lambda: skin.vertex_groups.new(name="otro")),
            ("el valor de una shape key", skin,
             put(keys["free"], "value", 0.4)),
            ("la forma de una shape key", skin,
             lambda: setattr(keys["free"].data[7], "co", (0, 0, 5))),
            ("quitar una shape key", skin,
             lambda: skin.shape_key_remove(keys["free"])),
            ("quitar el padre", skin, put(skin, "parent", None))):
        check(edited(datablock, change), f"si lo es: {label}")
        check(not edited(datablock, lambda: None), "   y no se repite")
    purge_actions(bpy)


def selected_edits(bpy, BlObject):
    """The Host sends them while something is selected, and only them."""
    from types import SimpleNamespace

    from multi_user import client_undo, handlers, live_sync
    from multi_user.bl_types import edits
    from replication import porcelain
    from replication.constants import COMMITED, STATE_ACTIVE, UP
    section("P5-07: editar con algo seleccionado")
    rig, skin = edit_scene(bpy)
    ctl = rig.pose.bones["ctl"]
    mesh = bpy.data.meshes.new("box")
    mesh.from_pydata([(0, 0, 0), (1, 0, 0), (0, 1, 0)], [], [(0, 1, 2)])
    box = bpy.data.objects.new("box", mesh)
    bpy.context.scene.collection.objects.link(box)
    scene = bpy.context.scene
    scene.uuid = "not-in-the-session"
    box.keyframe_insert("location", frame=scene.frame_current)
    datablocks = (rig.animation_data.action, box.animation_data.action,
                  rig.data, rig, mesh, skin, box)
    repository, nodes = host_repository(datablocks)
    data = {node.uuid: node for node in nodes}
    sent = []

    def push(repo, remote, uuid, force=False):
        if repo.graph[uuid].state == COMMITED:
            sent.append(repo.graph[uuid].instance.name)
            repo.graph[uuid].state = UP

    engine = live_sync.engine
    real = (client_undo.session, handlers.session, live_sync.is_host,
            porcelain.push, porcelain.purge_orphan_nodes,
            live_sync.interactive_transform_active,
            handlers.DEFERRED_STEP_TIME)
    client_undo.session = handlers.session = SimpleNamespace(
        state=STATE_ACTIVE, repository=repository)
    live_sync.is_host = lambda: True
    porcelain.push = push
    porcelain.purge_orphan_nodes = lambda repo: None
    bpy.app.handlers.depsgraph_update_post.append(handlers.on_scene_update)

    def select(*objects, pose=False):
        engine.hosts["pose"].state = (
            live_sync.INTERACTING if pose else live_sync.IDLE)
        engine.hosts["object_transform"]._items = {
            (obj.uuid,): {} for obj in objects}
        engine.hosts["object_transform"].state = (
            live_sync.INTERACTING if objects else live_sync.IDLE)

    def rest():
        """Blender has rested long enough: run the timer until it ends."""
        handlers._last_report -= handlers.FRAME_SETTLE_TIME
        handlers._last_frame_change -= handlers.FRAME_SETTLE_TIME
        steps = 0
        while handlers._reported and steps < 5000:
            if handlers.publish_edits():
                break
            steps += 1
        return steps

    def after(change, *tagged):
        """Names of what is sent when Blender reports the change."""
        sent.clear()
        change()
        for datablock in tagged:
            datablock.update_tag()
        bpy.context.view_layer.update()
        rest()
        return sorted(sent)

    try:
        handlers.track_frame(scene)
        select(pose=True)
        # The first report of an Action sends its object, as before.
        after(lambda: None, rig)

        with Counter(BlObject, 'dump') as whole:
            names = after(lambda: setattr(ctl, "location", (0.4, 0, 0)),
                          rig, skin, rig.data)
        check(names == [] and whole.calls == 0,
              f"soltar una pose no envia nada, ni lee nada entero: {names}")

        rig.data.update_tag(), rig.update_tag(), skin.update_tag()
        bpy.context.view_layer.update()
        handlers.DEFERRED_STEP_TIME = 0
        with Counter(edits, 'dump_pose_bone') as bones, \
                Counter(edits, 'dump_point_weights') as weights:
            steps = rest()
        handlers.DEFERRED_STEP_TIME = real[-1]
        check(steps > bones.calls + weights.calls and bones.calls == 3
              and weights.calls == 3,
              f"lo compara en pasos cortos: {steps} pasos")

        names = after(lambda: ctl.constraints.new('LIMIT_SCALE'))
        kept = data[rig.uuid].data["pose"]["bones"]["ctl"]
        check(names == ["rig"] and len(kept["constraints"]) == 1,
              f"un constraint de hueso se envia al momento: {names}")
        check(kept["location"][0] != ctl.location.x,
              "sin la pose, que no tiene keyframe")
        check(after(lambda: None, rig) == [], "y no se repite")
        check(after(lambda: setattr(rig.data.bones["ctl"], "use_deform",
                                    False), rig.data) == [rig.data.name],
              "un ajuste de hueso de la armadura se envia")
        check(after(lambda: skin.modifiers.new("S", 'SUBSURF')) == ["skin"],
              "un modificador de otro objeto se envia")

        select(box)
        # The first report of an Action sends its object, as before.
        after(lambda: None, box)
        names = after(lambda: setattr(box, "location", (2, 0, 0)))
        check(names == [], "mover el objeto seleccionado, si esta animado, "
                           f"no se envia: {names}")
        names = after(lambda: setattr(box, "display_type", 'WIRE'))
        moved = data[box.uuid].data["transforms"]["matrix_basis"][0][3]
        check(names == ["box"] and moved == 0
              and data[box.uuid].data["display_type"] == 'WIRE',
              f"su visualizacion si, sin el movimiento: {names} {moved}")
        check(after(lambda: setattr(skin, "location", (1, 0, 0))) == ["skin"],
              "mover uno que no lo esta se envia")

        sent.clear()
        box.show_name = True
        bpy.context.view_layer.update()
        select()
        rest()
        check(sent == ["box"]
              and data[box.uuid].data["transforms"]["matrix_basis"][0][3] == 0,
              "deseleccionar antes de que se envie no lo pierde")
        select(box)
        box.animation_data_clear()

        def apply_transform():
            mesh.transform(box.matrix_basis)
            mesh.update()
            box.matrix_basis.identity()
            box.location.y = 0.5
        names = after(apply_transform, mesh, box)
        moved = data[box.uuid].data["transforms"]["matrix_basis"]
        check(names == ["box", "box"] and moved[1][3] == 0.5,
              f"aplicar la transformacion envia malla y objeto: {names}")

        def set_parent():
            box.parent = skin
            box.location = (0, 0, 7)
        names = after(set_parent)
        moved = data[box.uuid].data["transforms"]["matrix_basis"]
        check(names == ["box"] and moved[2][3] == 7,
              "un padre nuevo va con su transformacion")

        sent.clear()
        live_sync.interactive_transform_active = lambda: True
        box.show_axis = True
        handlers.publish([box])
        handlers._last_report -= 1
        check(handlers.publish_edits() == handlers.FRAME_SETTLE_TIME
              and sent == [], "en mitad de un arrastre no se envia")
        live_sync.interactive_transform_active = real[5]
        rest()
        check(sent == ["box"], "y al soltar si")

        sent.clear()
        box.show_wire = True
        bpy.context.view_layer.update()
        check(0 < handlers.publish_edits() <= handlers.FRAME_SETTLE_TIME
              and sent == [], "mientras un valor cambia, espera")
        handlers._last_frame_change = handlers._last_report + 1
        handlers._last_report -= 1
        check(handlers.publish_edits() > 0 and sent == [],
              "y mientras cambia el fotograma")
        handlers._last_frame_change = 0.0
        rest()

        sent.clear()
        bpy.context.view_layer.objects.active = box
        bpy.ops.object.mode_set(mode='EDIT')
        select(skin)
        handlers.report(box)
        skin.show_name = True
        bpy.context.view_layer.update()
        rest()
        check(sent == ["skin"] and box.uuid in handlers._reported,
              "un objeto en modo edicion espera sin parar a los demas")
        bpy.ops.object.mode_set(mode='OBJECT')

        handlers.report(rig)
        handlers._last_report -= 1
        handlers.DEFERRED_STEP_TIME = 0
        handlers.publish_edits()
        handlers.DEFERRED_STEP_TIME = real[-1]
        running = handlers._comparing is not None
        handlers.resolve_deps_graph(None)
        check(running and handlers._comparing is None and handlers._reported,
              "un deshacer hace empezar la comparacion de nuevo")

        handlers.session.state = 0
        check(handlers.publish_edits() is None and not handlers._reported,
              "al terminar la sesion se olvida lo pendiente")
        handlers.session.state = STATE_ACTIVE

        live_sync.is_host = lambda: False
        box.show_axis = False
        bpy.context.view_layer.update()
        check(not handlers._reported, "el Cliente no compara nada")
    finally:
        bpy.app.handlers.depsgraph_update_post.remove(handlers.on_scene_update)
        (client_undo.session, handlers.session, live_sync.is_host,
         porcelain.push, porcelain.purge_orphan_nodes,
         live_sync.interactive_transform_active,
         handlers.DEFERRED_STEP_TIME) = real
        engine.hosts["object_transform"].reset()
        engine.hosts["pose"].reset()
        handlers.forget_reported()
        handlers._stream_action_cache.clear()
        handlers._evaluated_frames.clear()
        scene.uuid = ""
    purge_actions(bpy)


def main():
    workdir = bootstrap()
    import bpy
    import addon_utils
    addon_utils.enable(PACKAGE_NAME, default_set=True, persistent=True)
    if not hasattr(bpy.types.ID, "uuid"):
        bpy.types.ID.uuid = bpy.props.StringProperty(name="UUID", default="")
    from multi_user import live_sync
    from multi_user.bl_types import (bl_action, bl_image, bl_mesh,
                                     dump_anything)
    from multi_user.bl_types.bl_action import BlAction
    from multi_user.bl_types.bl_armature import BlArmature
    from multi_user.bl_types.bl_curve import BlCurve
    from multi_user.bl_types.bl_material import BlMaterial
    from multi_user.bl_types.bl_mesh import BlMesh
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
        curve_settings(bpy, BlAction, BlObject)
        cyclic_curves(bpy, BlAction, BlObject, bl_action)
        unchanged_rig(bpy, BlObject, BlArmature)
        paused_frame(bpy, BlObject)
        connected_bones(bpy, BlArmature)
        unchanged_action(bpy, BlAction, bl_action)
        unchanged_mesh(bpy, BlObject, BlMesh)
        unchanged_nodes(bpy, BlMaterial, BlWorld, BlNodeGroup)
        edited_action(bpy)
        random_dumps(BlAction)
        quick_host(bpy, BlObject, BlAction, BlArmature, BlMaterial)
        dumped_values(bpy, dump_anything, bl_mesh)
        changed_images(bpy, bl_image, workdir)
        frame_changes(bpy)
        bone_display(bpy, BlObject)
        bezier_handles(bpy, BlCurve)
        curve_switches(bpy, BlAction, BlObject)
        finished_transform(live_sync)
        overlay_keys(bpy, BlAction, BlObject, live_sync)
        told_edits(bpy, BlObject, BlArmature)
        selected_edits(bpy, BlObject)
    except Exception:
        traceback.print_exc()
        check(False, "excepcion no controlada en el arnes")

    print(f"\n{_checks - len(_failures)}/{_checks} checks passed")
    print("RESULT: PASS" if not _failures else f"RESULT: FAIL ({len(_failures)})")
    shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    main()
