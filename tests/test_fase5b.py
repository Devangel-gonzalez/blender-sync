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

"""Phase 5b: what the Client could not receive, or what expelled it.

    blender --background --factory-startup --python tests/test_fase5b.py

A Host builds a scene and edits it. Its data travels to a Client that starts
empty, which has to end up with the same after joining and after each edit,
whatever the order in which the data arrives.

P5b-02 (M-12, M-20, M-30, M-31): the inputs of Geometry Nodes, also animated and
also in groups made before Blender 4.0; groups inside other groups; the edits of
a group that is in use; and the nodes with a list of items.

P5b-03 (M-21, M-32): the objects parented to a bone or to vertices; and the
drivers that read something that is not an object.

P5b-04 (M-28, M-33): the files that textures, sounds, fonts and strips of the
Video Sequencer use, with every form of path that Blender writes, also the ones
of Windows; and the strips themselves.

P5b-05: files with more than one scene, rigs in any of them, armatures without
bones, and what the package of the add-on takes with it.

P5b-06: what is edited while the Host plays, the scene that the Client is left
in when it joins, what it has selected after an undo in the Host, and how it
applies what arrives.

P5b-07: an undo in the Client, and deleting all the keyframes of something.

P5b-07b: an undo in the Client takes back its own edits, its keyframe
editors follow the live channel, and dragging the frame range is sent once.
P5b-07c: the poses arrive and are applied without a wait, the temporary curves
are kept, and an undo in the Client does not read a rig whole.

Look for the final `RESULT: PASS` line.
"""

import importlib
import itertools
import pickle
import shutil
import sys
import tempfile
import tomllib
import traceback
import wave
from pathlib import Path, PureWindowsPath
from types import SimpleNamespace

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
    workdir = Path(tempfile.mkdtemp(prefix="mu_f5b_"))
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
# Host and Client
# --------------------------------------------------------------------------- #

def purge(bpy):
    for name in ("objects", "meshes", "materials", "node_groups", "actions",
                 "images", "collections", "lights", "cameras", "armatures",
                 "lattices", "sounds", "fonts", "speakers", "curves"):
        collection = getattr(bpy.data, name)
        for datablock in list(collection):
            collection.remove(datablock)


ORDERS = ("", ", al reves", ", de uno en uno", ", de uno en uno, al reves")


class Host:
    """The scene of a Host, and what the session sends of it."""

    def __init__(self):
        from multi_user.bl_types import get_data_translation_protocol
        from replication.repository import Repository
        self.repository = Repository(
            rdp=get_data_translation_protocol(), username="host")

    def send(self, datablocks) -> dict:
        """uuid -> (data, dependencies), of the datablocks and all they use."""
        from replication import porcelain
        graph = self.repository.graph
        for node in graph.values():
            # An undo gives other datablocks, with the same uuid.
            if not isinstance(node.instance, Path):
                node.instance = self.repository.rdp.resolve(node.data)
        pending = [
            node.uuid if node else porcelain.add(self.repository, datablock)
            for datablock in datablocks
            for node in [self.repository.get_node_by_datablock(datablock)]]
        sent = {}
        while pending:
            uuid = pending.pop(0)
            if uuid in sent:
                continue
            node = graph.get(uuid)
            porcelain.evaluate_node_dependencies(self.repository, uuid)
            node.data = self.repository.rdp.dump(
                node.instance, stamp_uuid=uuid)
            sent[uuid] = pickle.loads(
                pickle.dumps((node.data, list(node.dependencies or []))))
            pending.extend(node.dependencies or [])
        return sent


class Client:
    """A peer that receives it, with the code that a session runs."""

    def __init__(self, sent):
        from multi_user.bl_types import get_data_translation_protocol
        from replication import adoption
        from replication.interface import session
        from replication.repository import Repository
        self.repository = Repository(
            rdp=get_data_translation_protocol(), username="client")
        session.repository = self.repository
        self.last = {}
        self.fetch(sent)
        # As in operators.initialize_session, without a scene: what nothing
        # uses is loaded, and that loads the rest.
        graph = self.repository.graph
        for uuid in adoption.topological_order(
                list(graph), lambda uuid: graph.get(uuid).dependencies):
            node = graph.get(uuid)
            node.instance = self.repository.rdp.construct(node.data)
            if hasattr(node.instance, "bl_rna"):
                node.instance.uuid = uuid
        for uuid in list(graph):
            if not graph.get_parents(uuid):
                self.apply(uuid)
        self.settle()

    def settle(self):
        """What the session does after loading what arrived."""
        from multi_user.bl_types.bl_action import load_late_drivers
        load_late_drivers()

    def link_roots(self):
        """What the scene would do, which is not sent here."""
        import bpy
        scene = bpy.context.scene.collection
        inside = {child for collection in bpy.data.collections
                  for child in collection.children}
        for collection in set(bpy.data.collections) - inside:
            if collection.name not in scene.children:
                scene.children.link(collection)
        for obj in bpy.data.objects:
            if not obj.users_collection:
                bpy.context.scene.collection.objects.link(obj)

    def fetch(self, sent) -> list:
        from replication.constants import FETCHED
        from replication.objects import Node
        news = [uuid for uuid in sent if self.last.get(uuid) != sent[uuid]]
        for uuid in news:
            data, dependencies = sent[uuid]
            node = self.repository.graph.get(uuid)
            if node is None:
                node = Node(owner="host", uuid=uuid, data=data)
                self.repository.do_commit(node)
            node.data, node.dependencies = data, dependencies
            node.state = FETCHED
        self.last.update(sent)
        return news

    def apply(self, uuid):
        from replication import porcelain
        porcelain.apply(self.repository, uuid)

    def update(self, sent, order):
        """What the Host sends for one edit comes in any order, and in one go or
        not. Only what is new goes before what uses it."""
        import bpy
        from replication import adoption
        from replication.constants import FETCHED
        news = [uuid for uuid in sent if self.last.get(uuid) != sent[uuid]]
        one_by_one = order in ORDERS[2:]
        if order in ORDERS[1::2]:
            news.reverse()
        if one_by_one:
            first = [uuid for uuid in adoption.topological_order(
                news, lambda uuid: [
                    other for other in sent[uuid][1] if other in news])
                if uuid not in self.last]
            news = first + [uuid for uuid in news if uuid not in first]
        else:
            self.fetch(sent)
        for uuid in news:
            if one_by_one:
                self.fetch({uuid: sent[uuid]})
            if self.repository.graph.get(uuid).state == FETCHED:
                try:
                    self.apply(uuid)
                except Exception:
                    # The session tries it again, once more has arrived.
                    if not one_by_one:
                        raise
            if one_by_one:
                self.settle()
                # Between one arrival and the next, Blender evaluates.
                self.link_roots()
                bpy.context.view_layer.update()
        for uuid in news:
            if self.repository.graph.get(uuid).state == FETCHED:
                self.apply(uuid)
        self.settle()


def journey(bpy, label, build, edits, describe, after_host=None):
    """Compare a Client with the Host after joining and after each edit."""
    purge(bpy)
    host = Host()
    sent, expected = [], []
    datablocks = build()
    for _, edit in [("entrar", None), *edits]:
        if edit:
            datablocks = edit() or datablocks
            # Blender does not notice a value given to an input from Python.
            for obj in bpy.data.objects:
                obj.update_tag()
        bpy.context.view_layer.update()
        sent.append(host.send(datablocks))
        expected.append(describe())
    if after_host:
        after_host()
    for order in ORDERS if edits else ORDERS[:1]:
        purge(bpy)
        client = None
        for (name, _), data, wanted in zip(
                [("entrar", None), *edits], sent, expected):
            try:
                if client is None:
                    client = Client(data)
                else:
                    client.update(data, order)
                client.link_roots()
                bpy.context.view_layer.update()
                got = describe()
            except Exception:
                traceback.print_exc()
                got = {"excepcion": True}
            different = {
                key: (wanted.get(key), got.get(key))
                for key in wanted.keys() | got.keys()
                if wanted.get(key) != got.get(key)}
            for key, values in list(different.items())[:4]:
                print(f"       {key}:\n         Host    {values[0]}\n"
                      f"         Cliente {values[1]}")
            check(not different, f"{label}: {name}{order}")
        from replication.interface import session
        session.repository = None


# --------------------------------------------------------------------------- #
# What is compared
# --------------------------------------------------------------------------- #

def plain(value):
    if hasattr(value, "bl_rna") and hasattr(value, "name"):
        return value.name
    if isinstance(value, float):
        return round(value, 4)
    if value is None or isinstance(value, (bool, int, str)):
        return value
    return [plain(item) for item in value]


def describe_tree(tree) -> dict:
    return {
        "nodos": {
            node.name: (
                node.bl_idname,
                [(s.name, plain(getattr(s, "default_value", None)))
                 for s in node.inputs],
                [s.name for s in node.outputs])
            for node in tree.nodes},
        "enlaces": sorted(
            (link.from_node.name, link.from_socket.name,
             link.to_node.name, link.to_socket.name) for link in tree.links),
        "interfaz": [
            (item.name, item.item_type,
             getattr(item, "identifier", None)
             if item.item_type == 'SOCKET' else None,
             getattr(item, "socket_type", None), item.parent.name,
             item.description,
             plain(getattr(item, "default_value", None)),
             getattr(item, "min_value", None),
             getattr(item, "hide_value", None))
            for item in tree.interface.items_tree],
    }


def describe_trees(bpy) -> dict:
    trees = {f"grupo {g.name}": describe_tree(g) for g in bpy.data.node_groups}
    trees.update({f"material {m.name}": describe_tree(m.node_tree)
                  for m in bpy.data.materials if m.node_tree})
    return {f"{name}, {part}": value for name, tree in trees.items()
            for part, value in tree.items()}


def modifier_inputs(obj) -> dict:
    found = {}
    for modifier in obj.modifiers:
        if modifier.type != 'NODES' or not modifier.node_group:
            continue
        for item in modifier.node_group.interface.items_tree:
            if item.item_type != 'SOCKET':
                continue
            side = getattr(modifier.properties, (
                "inputs" if item.in_out == 'INPUT' else "outputs"))
            socket = getattr(side, item.identifier, None)
            if socket is not None:
                found[f"{obj.name}, {item.name}"] = tuple(
                    plain(getattr(socket, name, None))
                    for name in ("value", "type", "attribute_name"))
    return found


def describe_objects(bpy, frames=(1,)) -> dict:
    found = describe_trees(bpy)
    for frame in frames:
        bpy.context.scene.frame_set(frame)
        graph = bpy.context.evaluated_depsgraph_get()
        for obj in bpy.data.objects:
            if obj.type != 'MESH':
                continue
            mesh = obj.evaluated_get(graph).data
            found[f"{obj.name}, malla en {frame}"] = [
                plain(list(vertex.co)) for vertex in mesh.vertices]
            found[f"{obj.name}, materiales en {frame}"] = [
                material and material.name for material in mesh.materials]
    bpy.context.scene.frame_set(1)
    for obj in bpy.data.objects:
        found.update(modifier_inputs(obj))
        if obj.animation_data:
            found[f"{obj.name}, drivers"] = [
                (driver.data_path, driver.is_valid)
                for driver in obj.animation_data.drivers]
    return found


# --------------------------------------------------------------------------- #
# Building blocks
# --------------------------------------------------------------------------- #

def cube(bpy, name, location=(0, 0, 0)):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(
        [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)], [],
        [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6)])
    obj = bpy.data.objects.new(name, mesh)
    obj.location = location
    bpy.context.scene.collection.objects.link(obj)
    return obj


def new_group(bpy, name, kind, inputs, output):
    group = bpy.data.node_groups.new(name, kind)
    group.interface.new_socket("salida", in_out='OUTPUT', socket_type=output)
    for socket_name, socket_type in inputs:
        group.interface.new_socket(
            socket_name, in_out='INPUT', socket_type=socket_type)
    return (group, group.nodes.new("NodeGroupInput"),
            group.nodes.new("NodeGroupOutput"))


def use_group(tree, group):
    node = tree.nodes.new(
        "GeometryNodeGroup" if tree.bl_idname == "GeometryNodeTree"
        else "ShaderNodeGroup")
    node.node_tree = group
    return node


def item_named(group, name):
    return next(item for item in group.interface.items_tree
                if item.name == name)


VALUES = {
    "Float": 2.5, "Int": 7, "Bool": True, "Vector": (1, 2, 3),
    "Color": (0.1, 0.2, 0.3, 1), "String": "hola", "Rotation": (0.1, 0.2, 0.3),
    "Object": None, "Collection": None, "Image": None, "Material": None,
    "Menu": "Dos"}


def geometry_group(bpy):
    """A group where each input changes the mesh, some made after others that
    are gone."""
    inputs = [("fuera1", "NodeSocketFloat"), ("fuera2", "NodeSocketVector")]
    inputs += [(name, f"NodeSocket{name}") for name in VALUES]
    inputs += [("Animada", "NodeSocketFloat"), ("Driver", "NodeSocketVector"),
               ("Atributo", "NodeSocketFloat")]
    group, source, target = new_group(
        bpy, "GN", "GeometryNodeTree",
        [("malla", "NodeSocketGeometry"), *inputs], "NodeSocketGeometry")
    for name in ("fuera1", "fuera2"):
        group.interface.remove(item_named(group, name))
    group.interface.new_socket(
        "guardar", in_out='OUTPUT', socket_type="NodeSocketFloat")
    new, link = group.nodes.new, group.links.new
    menu = new("GeometryNodeMenuSwitch")
    menu.data_type = 'FLOAT'
    menu.enum_items.clear()
    for index, name in enumerate(("Uno", "Dos", "Tres")):
        menu.enum_items.new(name)
        menu.inputs[index + 1].default_value = index / 10
    link(source.outputs["Menu"], menu.inputs[0])
    item_named(group, "Menu").default_value = "Tres"
    move = new("GeometryNodeTransform")
    link(source.outputs["malla"], move.inputs["Geometry"])
    link(source.outputs["Vector"], move.inputs["Translation"])
    link(source.outputs["Rotation"], move.inputs["Rotation"])
    first = new("ShaderNodeCombineXYZ")
    for index, socket in enumerate((
            source.outputs["Animada"], menu.outputs[0],
            source.outputs["Atributo"])):
        link(socket, first.inputs[index])
    add = new("ShaderNodeVectorMath")
    link(first.outputs[0], add.inputs[0])
    link(source.outputs["Driver"], add.inputs[1])
    offset = new("GeometryNodeSetPosition")
    link(move.outputs[0], offset.inputs["Geometry"])
    link(add.outputs[0], offset.inputs["Offset"])
    other = new("GeometryNodeObjectInfo")
    link(source.outputs["Object"], other.inputs[0])
    join = new("GeometryNodeJoinGeometry")
    link(offset.outputs[0], join.inputs[0])
    link(other.outputs["Geometry"], join.inputs[0])
    paint = new("GeometryNodeSetMaterial")
    link(join.outputs[0], paint.inputs["Geometry"])
    link(source.outputs["Material"], paint.inputs["Material"])
    link(paint.outputs[0], target.inputs[0])
    link(source.outputs["Float"], target.inputs["guardar"])
    return group


def input_of(modifier, name):
    identifier = item_named(modifier.node_group, name).identifier
    side = ("inputs" if hasattr(modifier.properties.inputs, identifier)
            else "outputs")
    return getattr(getattr(modifier.properties, side), identifier), (
        f'modifiers["{modifier.name}"].properties.{side}.{identifier}')


def geometry_scene(bpy, group):
    """An object with every kind of input in use."""
    other = cube(bpy, "otro", (5, 0, 0))
    collection = bpy.data.collections.new("coleccion")
    bpy.context.scene.collection.children.link(collection)
    collection.objects.link(cube(bpy, "de la coleccion", (0, 0, 9)))
    image = bpy.data.images.new("imagen", 4, 4)
    image.pack()
    material = bpy.data.materials.new("solo en el modificador")
    used = {"Object": other, "Collection": collection, "Image": image,
            "Material": material}

    obj = cube(bpy, "cubo")
    modifier = obj.modifiers.new("Nodos", 'NODES')
    modifier.node_group = group
    for name, value in VALUES.items():
        input_of(modifier, name)[0].value = used.get(name, value)
    weight = input_of(modifier, "Atributo")[0]
    weight.type = 'ATTRIBUTE'
    weight.attribute_name = "position"
    input_of(modifier, "guardar")[0].attribute_name = "resultado"
    socket, path = input_of(modifier, "Animada")
    for frame, value in ((1, 0), (20, 2)):
        socket.value = value
        obj.keyframe_insert(f"{path}.value", frame=frame)
    path = input_of(modifier, "Driver")[1]
    obj.driver_add(f"{path}.value", 1).driver.expression = "frame / 10"
    bpy.context.scene.frame_set(1)
    return [obj, other, *collection.objects, collection]


# --------------------------------------------------------------------------- #
# Tests
# --------------------------------------------------------------------------- #

def modifier_values(bpy):
    """AC-F5B-02, 03, 04: each kind of input, still or animated."""
    section("P5b-02: entradas de Geometry Nodes")

    def modifier():
        return bpy.data.objects["cubo"].modifiers["Nodos"]

    def value(name, new):
        return lambda: setattr(input_of(modifier(), name)[0], "value", new)

    def attribute():
        socket = input_of(modifier(), "Float")[0]
        socket.type, socket.attribute_name = 'ATTRIBUTE', "position"

    def material():
        input_of(modifier(), "Material")[0].value = (
            bpy.data.materials.new("otro material"))

    def keyframe():
        obj = bpy.data.objects["cubo"]
        socket, path = input_of(modifier(), "Animada")
        socket.value = 5
        obj.keyframe_insert(f"{path}.value", frame=40)

    journey(
        bpy, "entradas",
        lambda: geometry_scene(bpy, geometry_group(bpy)),
        [("cambiar un vector", value("Vector", (4, 5, 6))),
         ("cambiar el menu", value("Menu", "Tres")),
         ("poner un material nuevo", material),
         ("vaciar el objeto", value("Object", None)),
         ("pasar una entrada a atributo", attribute),
         ("poner un keyframe", keyframe)],
        lambda: describe_objects(bpy, (1, 13, 40)))

    def spread(outer, near, far, group):
        # The graph gives the object of the inner collection before the group,
        # which is nearer to the root through the other object.
        last = outer
        for name in ("en medio", "dentro"):
            inner = bpy.data.collections.new(name)
            last.children.link(inner)
            last = inner
        for obj, collection in ((near, outer), (far, last)):
            bpy.context.scene.collection.objects.unlink(obj)
            collection.objects.link(obj)
            if not obj.modifiers:
                modifier = obj.modifiers.new("Nodos", 'NODES')
                modifier.node_group = group
                input_of(modifier, "Menu")[0].value = "Dos"

    def shared():
        group = geometry_group(bpy)
        far, *others = geometry_scene(bpy, group)
        outer = bpy.data.collections.new("fuera")
        bpy.context.scene.collection.children.link(outer)
        spread(outer, cube(bpy, "cerca"), far, group)
        return [outer, *others]

    def second():
        spread(bpy.data.collections["fuera"], cube(bpy, "cerca 2"),
               cube(bpy, "lejos 2"), geometry_group(bpy))

    journey(bpy, "grupo compartido", shared, [("otro grupo", second)],
            lambda: describe_objects(bpy))

    def smooth():
        obj = cube(bpy, "suave")
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.shade_auto_smooth()
        return [obj]

    def angle():
        obj = bpy.data.objects["suave"]
        input_of(obj.modifiers[0], "Angle")[0].value = 1.2

    journey(bpy, "Shade Auto Smooth", smooth, [("cambiar el angulo", angle)],
            lambda: describe_objects(bpy))


def old_groups(bpy):
    """AC-F5B-04: the identifiers of Blender 3, which cannot be created."""
    from multi_user.bl_types import node_sockets
    from multi_user.bl_types.bl_node_group import BlNodeGroup
    section("P5b-02: grupos creados antes de Blender 4.0")

    def aged(group):
        """The same group as if Blender 3 had made it."""
        data = BlNodeGroup.dump(group)
        for number, item in enumerate(data["interface"]):
            side = "Input" if item["in_out"] == 'INPUT' else "Output"
            # As if some had been deleted, up to numbers of three digits.
            item["id"] = f"{side}_{number * 7 + 2}"
        old = node_sockets.with_host_sockets(group, data["interface"])
        BlNodeGroup.load(data, old)
        return old

    def scene():
        return geometry_scene(bpy, aged(geometry_group(bpy)))

    def group():
        return bpy.data.objects["cubo"].modifiers["Nodos"].node_group

    def add():
        group().interface.new_socket(
            "nueva", in_out='INPUT', socket_type="NodeSocketFloat")

    before = {}

    def remove():
        before["data"] = pickle.loads(
            pickle.dumps(BlNodeGroup.dump(group())))
        before["id"] = item_named(group(), "Vector").identifier
        group().interface.remove(item_named(group(), "Vector"))

    def undo():
        # What Ctrl+Z leaves: the same socket, with its identifier and links.
        BlNodeGroup.load(before["data"], group())
        check(item_named(group(), "Vector").identifier == before["id"],
              "el Host recupera la entrada tal como era")
        input_of(bpy.data.objects["cubo"].modifiers["Nodos"],
                 "Vector")[0].value = (7, 8, 9)

    def kind(name):
        return lambda: setattr(
            item_named(group(), "Animada"), "socket_type", name)

    journey(
        bpy, "grupo de Blender 3", scene,
        [("entrada nueva", add), ("quitar una entrada", remove),
         ("deshacer", undo), ("cambiar de tipo", kind("NodeSocketInt")),
         ("volver al tipo de antes", kind("NodeSocketFloat"))],
        lambda: describe_objects(bpy, (1, 13)))

    purge(bpy)
    loose = geometry_group(bpy)
    libraries = len(bpy.data.libraries)
    old = aged(loose)
    check(old.name == "GN" and len(bpy.data.node_groups) == 1
          and len(bpy.data.libraries) == libraries,
          "el grupo provisional no deja nada en el archivo")
    node_sockets.STORED, pattern = node_sockets.re.compile(b"nada"), (
        node_sockets.STORED)
    try:
        data = node_sockets.dump_interface(old)
        data[1]["id"] = "Input_555"
        kept = node_sockets.with_host_sockets(old, data)
        node_sockets.load_interface(kept, data)
        check(kept == old and len(kept.interface.items_tree) == len(data),
              "si Blender cambiara el formato, la entrada llega sin su "
              "identificador")
    finally:
        node_sockets.STORED = pattern


def modifier_edits(bpy):
    """AC-F5B-03: with something selected, only what was edited is sent."""
    from multi_user.bl_types.bl_object import BlObject
    from multi_user.bl_types.edits import edits
    section("P5b-02: cambiar una entrada con algo seleccionado")
    purge(bpy)
    obj = geometry_scene(bpy, geometry_group(bpy))[0]
    modifier = obj.modifiers["Nodos"]
    last = pickle.loads(pickle.dumps(BlObject.dump(obj)))

    def edited():
        return any(edits(obj, last, True))

    check(not edited(), "sin tocar nada no hay edicion")
    bpy.context.scene.frame_set(15)
    bpy.context.view_layer.update()
    check(input_of(modifier, "Animada")[0].value > 1 and not edited(),
          "lo que escriben la animacion y los drivers no es una edicion")
    for name, new in (("Vector", (4, 5, 6)), ("Int", 9), ("Menu", "Tres"),
                      ("Object", None)):
        socket = input_of(modifier, name)[0]
        old = socket.value
        old = old if isinstance(old, (int, str)) or name == "Object" else (
            tuple(old))
        socket.value = new
        found = edited()
        socket.value = old
        check(found and not edited(), f"cambiar {name} es una edicion")
    socket = input_of(modifier, "Float")[0]
    socket.type = 'ATTRIBUTE'
    check(edited(), "pasar una entrada a atributo es una edicion")


def nested_groups(bpy):
    """AC-F5B-05, 12: groups inside groups, and their edits in session."""
    section("P5b-02: grupos de nodos dentro de otros")

    def build(order):
        def scene():
            groups = {}
            groups["C"], source, target = new_group(
                bpy, "C", "ShaderNodeTree", [("v", "NodeSocketFloat")],
                "NodeSocketFloat")
            math = groups["C"].nodes.new("ShaderNodeMath")
            math.inputs[1].default_value = 2
            groups["C"].links.new(source.outputs[0], math.inputs[0])
            groups["C"].links.new(math.outputs[0], target.inputs[0])
            for name, used in (("B", "C"), ("A", "BC")):
                groups[name], source, target = new_group(
                    bpy, name, "ShaderNodeTree", [("v", "NodeSocketFloat")],
                    "NodeSocketFloat")
                last = source.outputs[0]
                for other in used:
                    node = use_group(groups[name], groups[other])
                    groups[name].links.new(last, node.inputs[0])
                    last = node.outputs[0]
                groups[name].links.new(last, target.inputs[0])
            material = bpy.data.materials.new("mat")
            material.use_nodes = True
            tree = material.node_tree
            shader = next(n for n in tree.nodes if n.type == 'BSDF_PRINCIPLED')
            for name, target in zip(order, ("Roughness", "Metallic", "IOR")):
                node = use_group(tree, groups[name])
                node.name = f"usa {name}"
                node.inputs[0].default_value = ord(name) / 100
                tree.links.new(node.outputs[0], shader.inputs[target])
            obj = cube(bpy, "cubo")
            obj.data.materials.append(material)
            return [obj]
        return scene

    def group(name):
        return bpy.data.node_groups[name]

    def value():
        group("C").nodes["Math"].inputs[1].default_value = 5

    def add():
        group("C").interface.new_socket(
            "extra", in_out='INPUT', socket_type="NodeSocketFloat")
        tree = bpy.data.materials["mat"].node_tree
        source = tree.nodes.new("ShaderNodeValue")
        tree.links.new(
            source.outputs[0], tree.nodes["usa C"].inputs["extra"])

    def first():
        # The sockets that were there keep their links and values.
        interface = group("C").interface
        interface.move_to_parent(
            item_named(group("C"), "extra"),
            interface.items_tree[0].parent, 0)

    def rename():
        item_named(group("B"), "v").name = "otro nombre"

    def remove():
        group("C").interface.remove(item_named(group("C"), "v"))

    def nest():
        new, source, target = new_group(
            bpy, "N", "ShaderNodeTree", [], "NodeSocketFloat")
        node = use_group(new, group("C"))
        new.links.new(node.outputs[0], target.inputs[0])
        tree = bpy.data.materials["mat"].node_tree
        tree.links.new(
            use_group(tree, new).outputs[0], tree.nodes["usa A"].inputs[0])

    def nest_two():
        groups = []
        for name in ("X", "Y"):
            group, source, target = new_group(
                bpy, name, "ShaderNodeTree", [("v", "NodeSocketFloat")],
                "NodeSocketFloat")
            last = source.outputs[0]
            for other in groups:
                node = use_group(group, other)
                group.links.new(last, node.inputs[0])
                last = node.outputs[0]
            group.links.new(last, target.inputs[0])
            groups.append(group)
        for material, used in (("mat", groups), ("otro", groups[::-1])):
            material = (bpy.data.materials.get(material)
                        or bpy.data.materials.new(material))
            material.use_nodes = True
            for group in used:
                use_group(material.node_tree, group)
            if material.name == "otro":
                bpy.data.objects["cubo"].data.materials.append(material)

    for order in itertools.permutations("ABC"):
        journey(bpy, f"material con {', '.join(order)}", build(order),
                [], lambda: describe_trees(bpy))
    journey(
        bpy, "edicion", build("CBA"),
        [("un valor dentro de un grupo", value),
         ("entrada nueva y enlazada", add),
         ("la entrada nueva pasa a ser la primera", first),
         ("renombrar una entrada", rename), ("quitar una entrada", remove),
         ("grupo nuevo que usa otro", nest),
         ("dos grupos nuevos, uno dentro del otro", nest_two)],
        lambda: describe_trees(bpy))


def panels(bpy):
    """AC-F5B-12: the panels of a group and the settings of its sockets."""
    section("P5b-02: paneles y ajustes de las entradas")

    def build():
        group, source, target = new_group(
            bpy, "P", "ShaderNodeTree", [("suelta", "NodeSocketFloat")],
            "NodeSocketFloat")
        interface = group.interface
        one, two = interface.new_panel("Uno"), interface.new_panel("Dos")
        inner = interface.new_panel("Dentro", default_closed=True)
        interface.move_to_parent(inner, two, 0)
        for index, panel in enumerate((one, two, inner, one)):
            socket = interface.new_socket(
                f"s{index}", in_out='INPUT', socket_type="NodeSocketFloat",
                parent=panel)
            socket.min_value, socket.default_value = -3, index / 4
            socket.description, socket.hide_value = f"texto {index}", index == 1
        vector = interface.new_socket(
            "vector", in_out='INPUT', socket_type="NodeSocketVector")
        vector.default_value = (1, 2, 3)
        group.links.new(source.outputs["s2"], target.inputs[0])
        material = bpy.data.materials.new("mat")
        material.use_nodes = True
        node = use_group(material.node_tree, group)
        for index in range(4):
            node.inputs[f"s{index}"].default_value = index
        obj = cube(bpy, "cubo")
        obj.data.materials.append(material)
        return [obj]

    def interface():
        return bpy.data.node_groups["P"].interface

    def add():
        interface().new_socket(
            "en Uno", in_out='INPUT', socket_type="NodeSocketColor",
            parent=interface().items_tree["Uno"])

    def swap():
        interface().move_to_parent(
            interface().items_tree["Uno"], interface().items_tree["Dos"], 0)

    def remove():
        interface().remove(
            interface().items_tree["Dos"], move_content_to_parent=True)

    def default():
        interface().items_tree["s1"].default_value = 9

    journey(
        bpy, "paneles", build,
        [("entrada en un panel", add), ("un panel dentro de otro", swap),
         ("quitar un panel y dejar lo suyo", remove),
         ("valor por defecto", default)],
        lambda: describe_trees(bpy))


def item_lists(bpy):
    """AC-F5B-13: the nodes whose sockets come from a list of items."""
    from multi_user.bl_types.node_sockets import _item_lists
    section("P5b-02: nodos con lista de elementos")
    zones = {
        "GeometryNodeRepeatOutput": "GeometryNodeRepeatInput",
        "GeometryNodeSimulationOutput": "GeometryNodeSimulationInput",
        "GeometryNodeForeachGeometryElementOutput":
            "GeometryNodeForeachGeometryElementInput",
        "NodeClosureOutput": "NodeClosureInput"}
    # (value of the node, value of the item)
    kinds = (('VECTOR', "un vector"), ('FLOAT', "un numero"),
             ('BOOLEAN', "otro"))
    seen = 0
    for tree_type in ("GeometryNodeTree", "ShaderNodeTree"):
        for name in sorted(dir(bpy.types)):
            kind = getattr(bpy.types, name)
            if not (isinstance(kind, type)
                    and issubclass(kind, bpy.types.Node)):
                continue
            purge(bpy)
            tree = bpy.data.node_groups.new("lista", tree_type)
            try:
                node = tree.nodes.new(name)
            except RuntimeError:
                continue
            lists = list(_item_lists(node))
            if not lists:
                continue
            seen += 1

            def build():
                purge(bpy)
                tree = bpy.data.node_groups.new("lista", tree_type)
                node = tree.nodes.new(name)
                for _, items, arguments in _item_lists(node):
                    items.clear()
                    for item_type, item_name in kinds:
                        values = [{"socket_type": item_type,
                                   "name": item_name}[a] for a in arguments]
                        try:
                            items.new(*values)
                        except (TypeError, RuntimeError):
                            items.new(*('FLOAT' if v == item_type else v
                                        for v in values))
                if name in zones:
                    start = tree.nodes.new(zones[name])
                    start.pair_with_output(node)
                for number, end in enumerate(list(tree.nodes)):
                    for index, socket in enumerate(end.inputs):
                        if socket.type == 'VALUE':
                            socket.default_value = 0.5
                    linked = [s for s in end.inputs if s.enabled
                              and s.type in ('VALUE', 'VECTOR', 'BOOLEAN')]
                    if linked:
                        source = tree.nodes.new("ShaderNodeValue")
                        tree.links.new(source.outputs[0], linked[-1])
                return [tree]

            def edit():
                node = next(n for n in bpy.data.node_groups["lista"].nodes
                            if n.bl_idname == name)
                items = list(_item_lists(node))[0][1]
                items.move(0, 2)
                items.remove(items[0])

            def describe():
                found = describe_trees(bpy)
                for node in bpy.data.node_groups["lista"].nodes:
                    for title, items, _ in _item_lists(node):
                        found[f"{node.name}, {title}"] = [
                            (getattr(item, "name", None),
                             getattr(item, "socket_type", None),
                             getattr(item, "data_type", None))
                            for item in items]
                    if getattr(node, "paired_output", None):
                        found[node.name] = node.paired_output.name
                return found

            journey(bpy, f"{name} ({tree_type[:-8]})", build,
                    [("cambiar la lista", edit)], describe)
    check(seen >= 16, f"se han probado {seen} nodos con lista")


def missing_pieces(bpy):
    """AC-F5B-13: what cannot be created is told, and the rest arrives."""
    from multi_user.bl_types.bl_node_group import BlNodeGroup
    section("P5b-02: lo que no se puede crear no expulsa al Cliente")
    purge(bpy)
    group, source, target = new_group(
        bpy, "host", "GeometryNodeTree", [("a", "NodeSocketFloat")],
        "NodeSocketFloat")
    math = group.nodes.new("ShaderNodeMath")
    capture = group.nodes.new("GeometryNodeCaptureAttribute")
    capture.capture_items.new('FLOAT', "uno")
    group.links.new(source.outputs[0], math.inputs[0])
    group.links.new(math.outputs[0], target.inputs[0])
    data = pickle.loads(pickle.dumps(BlNodeGroup.dump(group)))
    data["name"] = "client"
    data["links"].insert(0, {
        "from_node": "Math", "from_socket": "9",
        "to_node": "Group Output", "to_socket": "0"})
    data["nodes"]["del futuro"] = {
        **data["nodes"]["Math"], "name": "del futuro",
        "bl_idname": "GeometryNodeDelFuturo", "parent": "marco"}
    data["links"].insert(0, {
        "from_node": "del futuro", "from_socket": "0",
        "to_node": "Math", "to_socket": "1"})
    data["nodes"]["Capture Attribute"]["item_lists"]["capture_items"].append(
        {"name": "dos", "data_type": "DEL_FUTURO"})
    client = BlNodeGroup.construct(data)
    try:
        BlNodeGroup.load(data, client)
        loaded = True
    except Exception:
        traceback.print_exc()
        loaded = False
    check(loaded, "el grupo se carga")
    check(len(client.links) == 2 and "Math" in client.nodes,
          "los demas nodos y enlaces llegan")


def animated_groups(bpy):
    """AC-F5B-12: the animation inside a group, and that of the materials that
    are loaded again because one of their groups changed."""
    section("P5b-02: animacion dentro de los arboles de nodos")

    def build():
        group, source, target = new_group(
            bpy, "G", "ShaderNodeTree", [("v", "NodeSocketFloat")],
            "NodeSocketFloat")
        math = group.nodes.new("ShaderNodeMath")
        group.links.new(source.outputs[0], math.inputs[0])
        group.links.new(math.outputs[0], target.inputs[0])
        material = bpy.data.materials.new("mat")
        material.use_nodes = True
        node = use_group(material.node_tree, group)
        socket = node.inputs[0]
        for frame, value in ((1, 0.0), (20, 1.0)):
            socket.default_value = value
            socket.keyframe_insert("default_value", frame=frame)
        obj = cube(bpy, "cubo")
        obj.data.materials.append(material)
        return [obj]

    def math():
        return bpy.data.node_groups["G"].nodes["Math"]

    def animate():
        for frame, value in ((1, 0.0), (20, 4.0)):
            math().inputs[1].default_value = value
            math().inputs[1].keyframe_insert("default_value", frame=frame)

    def drive():
        math().inputs[2].driver_add("default_value").driver.expression = (
            "frame / 4")

    def add():
        bpy.data.node_groups["G"].interface.new_socket(
            "otra", in_out='INPUT', socket_type="NodeSocketFloat")

    def still():
        bpy.data.node_groups["G"].animation_data_clear()
        math().inputs[1].default_value = 0.75
        math().inputs[2].default_value = 0.25

    def describe():
        found = {}
        for frame in (1, 10, 20):
            bpy.context.scene.frame_set(frame)
            found[f"material en {frame}"] = [
                plain(s.default_value)
                for n in bpy.data.materials["mat"].node_tree.nodes
                if n.type == 'GROUP' for s in n.inputs]
            found[f"grupo en {frame}"] = [
                plain(s.default_value) for s in math().inputs]
        bpy.context.scene.frame_set(1)
        return found

    journey(
        bpy, "animacion", build,
        [("keyframes dentro del grupo", animate),
         ("driver dentro del grupo", drive), ("entrada nueva", add),
         ("quitar la animacion del grupo", still)],
        describe)


# --------------------------------------------------------------------------- #
# P5b-03
# --------------------------------------------------------------------------- #

def rig(bpy, name, data):
    """An armature with two bones, out of any collection."""
    scene = bpy.context.scene.collection
    obj = bpy.data.objects.new(name, bpy.data.armatures.new(data))
    scene.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode='EDIT')
    for number, bone_name in enumerate(("hueso", "otro hueso")):
        bone = obj.data.edit_bones.new(bone_name)
        bone.head, bone.tail = (number, 0, 1), (number, 1, 2)
    bpy.ops.object.mode_set(mode='OBJECT')
    return obj


def describe_places(bpy) -> dict:
    bpy.context.view_layer.update()
    return {
        obj.name: (
            obj.parent and obj.parent.name, obj.parent_type,
            obj.parent_bone if obj.parent_type == 'BONE' else None,
            list(obj.parent_vertices) if "VERTEX" in obj.parent_type else None,
            [plain(list(row)) for row in obj.matrix_world])
        for obj in bpy.data.objects}


def set_parent(obj, parent, kind, **settings):
    obj.parent = parent
    obj.parent_type = kind
    for name, value in settings.items():
        setattr(obj, name, value)
    return obj


def parents(bpy):
    """AC-F5B-09: everything an object can be parented to."""
    section("P5b-03: emparentar")
    objects = bpy.data.objects

    def build():
        armature = rig(bpy, "rig", "rig")
        bone = armature.pose.bones["hueso"]
        bone.rotation_mode = 'XYZ'
        bone.rotation_euler = (0.7, 0.2, 0)
        mesh = cube(bpy, "malla")
        mesh.location, mesh.rotation_euler = (3, 0, 0), (0.3, 0.2, 0.1)
        lattice = objects.new("lattice", bpy.data.lattices.new("lattice"))
        bpy.context.scene.collection.objects.link(lattice)
        children = [
            set_parent(cube(bpy, "de hueso"), armature, 'BONE',
                       parent_bone="hueso"),
            set_parent(cube(bpy, "de vertice"), mesh, 'VERTEX',
                       parent_vertices=(5, 0, 0)),
            set_parent(cube(bpy, "de tres"), mesh, 'VERTEX_3',
                       parent_vertices=(1, 2, 6)),
            set_parent(cube(bpy, "de objeto"), mesh, 'OBJECT'),
            set_parent(cube(bpy, "de lattice"), lattice, 'LATTICE'),
            set_parent(cube(bpy, "de rig"), armature, 'ARMATURE')]
        for child in children:
            child.location = (0.1, 0.2, 0.3)
        bpy.context.view_layer.update()
        objects["de objeto"].matrix_parent_inverse = (
            mesh.matrix_world.inverted())
        return children

    def new_parent():
        other = rig(bpy, "rig nuevo", "rig nuevo")
        set_parent(objects["de vertice"], other, 'BONE',
                   parent_bone="otro hueso")
        set_parent(objects["de hueso"], cube(bpy, "malla nueva"), 'VERTEX',
                   parent_vertices=(3, 0, 0))

    journey(
        bpy, "padres", build,
        [("de objeto a hueso",
          lambda: set_parent(objects["de objeto"], objects["rig"], 'BONE',
                             parent_bone="hueso") and None),
         ("otros vertices",
          lambda: set_parent(objects["de tres"], objects["malla"], 'VERTEX_3',
                             parent_vertices=(7, 3, 0)) and None),
         ("otro hueso",
          lambda: setattr(objects["de hueso"], "parent_bone", "otro hueso")),
         ("padres nuevos", new_parent),
         ("de hueso a objeto",
          lambda: setattr(objects["de objeto"], "parent_type", 'OBJECT')),
         ("quitar el padre",
          lambda: setattr(objects["de hueso"], "parent", None))],
        lambda: describe_places(bpy))


def parent_order(bpy):
    """The Client may be given a child before its parent."""
    from multi_user.bl_types.bl_object import (PARENTING, keeping_pose,
                                               without_held)
    objects = bpy.data.objects

    def collection(name, *held):
        found = bpy.data.collections.new(name)
        for item in held:
            if isinstance(item, bpy.types.Collection):
                found.children.link(item)
            else:
                bpy.context.scene.collection.objects.unlink(item)
                found.objects.link(item)
        return found

    def pair(name):
        parent, child = rig(bpy, f"padre {name}", name), cube(bpy, name)
        set_parent(child, parent, 'BONE', parent_bone="hueso")
        # The parent is nearer to the root than the child.
        outer = collection(f"{name} 1", parent, collection(
            f"{name} 2", collection(f"{name} 3", child)))
        bpy.context.scene.collection.children.link(outer)
        return outer

    roots = []

    def build():
        roots[:] = [pair("primero")]
        return roots

    def more():
        roots.append(pair("segundo"))
        return roots

    def circle():
        # Each one is loaded before the other.
        parent = objects["padre instancia"]
        parent.instance_type = 'COLLECTION'
        parent.instance_collection = bpy.data.collections["primero 3"]
        set_parent(objects["primero"], parent, 'OBJECT').location.x = 5

    def empty():
        obj = objects.new("padre instancia", None)
        bpy.data.collections["primero 1"].objects.link(obj)

    journey(bpy, "orden", build,
            [("padre e hijo nuevos", more), ("un empty", empty),
             ("el padre instancia la coleccion del hijo", circle)],
            lambda: describe_places(bpy))

    before = {"uuid": "x", "parent_vertices": [1, 0, 0],
              "transforms": {"matrix_basis": 1, "matrix_local": 1}}
    after = dict(before, parent_vertices=[2, 0, 0],
                 transforms={"matrix_basis": 2, "matrix_local": 2})
    with keeping_pose("x", True):
        check("parent_vertices" in PARENTING
              and without_held(before, after)["transforms"]["matrix_basis"]
              == 2, "otro vertice se envia con el transform que lleva debajo")


def reader(bpy, name, kind, datablock, path, owner=None, prop="location"):
    """A cube, or `owner`, with a driver that reads the datablock."""
    owner = owner or cube(bpy, name)
    curve = (owner.driver_add(prop, 0) if prop == "location"
             else owner.driver_add(prop))
    variable = curve.driver.variables.new()
    variable.name = "a"
    variable.targets[0].id_type = kind
    variable.targets[0].id = datablock
    variable.targets[0].data_path = path
    curve.driver.expression = "a + 1"
    return owner


def readable(bpy, name) -> tuple:
    """Of each kind that is read: the datablock and one of its properties."""
    obj = cube(bpy, f"fuente {name}")
    obj.shape_key_add(name="Basis")
    obj.shape_key_add(name="clave").value = 0.5
    material = bpy.data.materials.new(f"material {name}")
    material.use_nodes = True
    material.roughness = 0.3
    value = material.node_tree.nodes.new("ShaderNodeValue")
    value.name = "Valor"
    value.outputs[0].default_value = 4
    obj.data.materials.append(material)
    armature = rig(bpy, f"rig {name}", f"rig {name}")
    return armature, (
        ('OBJECT', obj, "scale.x"),
        ('SCENE', bpy.context.scene, "frame_current"),
        ('KEY', obj.data.shape_keys, 'key_blocks["clave"].value'),
        ('MATERIAL', material, "roughness"),
        ('NODETREE', material.node_tree,
         'nodes["Valor"].outputs[0].default_value'),
        ('ARMATURE', armature.data, 'bones["hueso"].tail_radius'),
        ('MESH', obj.data, "vertices[7].co[2]"))


def describe_drivers(bpy) -> dict:
    # What the Host saw is loaded too, and would hide a driver that does nothing.
    for obj in bpy.data.objects:
        if obj.animation_data and obj.animation_data.drivers:
            obj.location.x = 99
            obj.update_tag()
    graph = bpy.context.evaluated_depsgraph_get()
    found = {}
    for obj in bpy.data.objects:
        found[obj.name] = plain(obj.evaluated_get(graph).matrix_world[0])
        keys = getattr(obj.data, "shape_keys", None)
        if keys:
            found[f"{obj.name}, claves"] = [
                (key.name, plain(key.value)) for key in keys.key_blocks]
        for owner in filter(None, (obj, keys)):
            for curve in (owner.animation_data.drivers
                          if owner.animation_data else ()):
                variable = curve.driver.variables[0]
                target = variable.targets[0]
                # The names of the shape keys depend on who made them first.
                read = getattr(target.id, "user", None) or target.id
                found[f"{obj.name}, {curve.data_path}"] = (
                    variable.type, target.id_type, type(target.id).__name__,
                    read and read.name, target.data_path, curve.is_valid,
                    curve.driver.is_valid)
    return found


def drivers(bpy):
    """AC-F5B-14: drivers that read something that is not an object."""
    section("P5b-03: drivers")

    def scene(name, before):
        """The drivers go `before` or after what they read."""
        armature, found = readable(bpy, name)
        readers = [reader(bpy, f"{name} {kind}", kind, datablock, path)
                   for kind, datablock, path in found]
        source = found[0][1]
        reader(bpy, "", 'SCENE', bpy.context.scene, "frame_current",
               source.data.shape_keys.key_blocks["clave"], "value")
        used = [source, armature]
        return readers + used if before else used + readers

    def rotation(name):
        """Another type of variable: it only reads objects."""
        obj = cube(bpy, name)
        curve = obj.driver_add("location", 2)
        variable = curve.driver.variables.new()
        variable.name = "a"
        variable.type = 'TRANSFORMS'
        variable.targets[0].id = bpy.data.objects["fuente x"]
        variable.targets[0].transform_type = 'SCALE_X'
        curve.driver.expression = "a"
        return obj

    everything = []

    def grow(more):
        everything.extend(more)
        return everything

    def build(before):
        # Another object with shape keys: Blender numbers their names, and the
        # Client does not get the same ones.
        gone = cube(bpy, "borrada")
        gone.shape_key_add(name="Basis")
        other = cube(bpy, "otra malla")
        other.shape_key_add(name="Basis")
        bpy.data.meshes.remove(gone.data)
        other.shape_key_add(name="clave").value = 0.9
        everything.clear()
        return grow([other, *scene("x", before), rotation("de giro")])

    def another_key():
        bpy.data.objects["fuente x"].shape_key_add(name="nueva")

    def values():
        # The datablocks that have the drivers are not sent for this.
        obj = bpy.data.objects["fuente x"]
        obj.scale.x, obj.data.vertices[7].co.z = 3, 5
        material = bpy.data.materials["material x"]
        material.roughness = 0.8
        material.node_tree.nodes["Valor"].outputs[0].default_value = 6
        obj.data.materials.update()

    def new_property():
        # In a material that the Client already has.
        tree = bpy.data.materials["material x"].node_tree
        value = tree.nodes.new("ShaderNodeValue")
        value.name = "Otro"
        value.outputs[0].default_value = 7
        reader(bpy, "", 'NODETREE', tree,
               'nodes["Otro"].outputs[0].default_value',
               bpy.data.objects["x NODETREE"], "pass_index")
        key = bpy.data.objects["fuente x"]
        key.shape_key_add(name="ultima").value = 0.75
        reader(bpy, "", 'KEY', key.data.shape_keys,
               'key_blocks["ultima"].value', bpy.data.objects["x KEY"],
               "pass_index")

    def another_target():
        curve = bpy.data.objects["x MATERIAL"].animation_data.drivers[0]
        curve.driver.variables[0].targets[0].id = bpy.data.materials[
            "material y"]

    for before in (False, True):
        journey(
            bpy, "drivers antes" if before else "drivers despues",
            lambda: build(before),
            [("drivers y objetos nuevos", lambda: grow(scene("y", before))),
             ("shape key nueva en lo que lee un driver", another_key),
             ("otros valores", values),
             ("leer algo nuevo de lo que ya estaba", new_property),
             ("leer otro material", another_target),
             ("quitar", lambda: bpy.data.objects["x OBJECT"].driver_remove(
                 "location", 0) and None)],
            lambda: describe_drivers(bpy))


def late_drivers(bpy):
    """What a driver reads, or the property that it writes, may arrive later or
    never."""
    from multi_user.bl_types import bl_action
    purge(bpy)
    obj = reader(bpy, "lector", 'OBJECT', cube(bpy, "leido"), "location.x")
    bpy.data.objects["leido"].uuid = "leido"
    data = bl_action.dump_animation_data(obj)
    target = data["drivers"][0]["driver"]["variables"]["a"]["targets"][0]
    check(target.get("id_uuid") == "leido",
          "lo que lee un driver va por uuid")

    other = cube(bpy, "otro")
    bpy.data.objects.remove(bpy.data.objects["leido"])
    bl_action.load_animation_data(data, other)
    bl_action.load_late_drivers()
    check(not other.animation_data.drivers,
          "sin lo que lee, el driver no se crea")
    found = cube(bpy, "nombre distinto", (4, 0, 0))
    found.uuid = "leido"
    graph = bpy.context.evaluated_depsgraph_get()
    bl_action.load_late_drivers()
    graph.update()
    check(round(other.evaluated_get(graph).location.x, 3) == 5,
          "cuando llega, el driver funciona")
    check(len(other.animation_data.drivers) == 1
          and other.animation_data.drivers[0].driver.variables[0].targets[0].id
          == found, "cuando llega, se crea")
    check(not bl_action._late_drivers, "y no queda nada pendiente")

    # Its property may also arrive later, and Blender tries a driver only once.
    broken = pickle.loads(pickle.dumps(data))
    broken["drivers"][0]["driver"]["variables"]["a"]["targets"][0][
        "data_path"] = "modifiers[0].strength"
    for valid in (True, False):
        broken["drivers"][0]["driver"]["is_valid"] = valid
        other.animation_data_clear()
        bl_action.load_animation_data(broken, other)
        check(bool(other.animation_data.drivers) != valid,
              "un driver espera a la propiedad que lee" if valid
              else "si tampoco funciona en el Host, se crea igual")

    wrong = pickle.loads(pickle.dumps(data))
    wrong["drivers"].insert(0, dict(
        wrong["drivers"][0], data_path='modifiers["no existe"].strength'))
    other.animation_data_clear()
    bl_action.load_animation_data(wrong, other)
    bl_action.load_late_drivers()
    check([curve.data_path for curve in other.animation_data.drivers]
          == ["location"], "un driver imposible no impide cargar los demas")
    bl_action.load_animation_data(None, other)
    check(not bl_action._late_drivers,
          "si el Host lo quita, deja de esperarse")

    bl_action.load_animation_data(wrong, other)
    bpy.data.objects.remove(other)
    bl_action.load_late_drivers()
    check(not bl_action._late_drivers,
          "ni se espera por un objeto que ya no existe")

    old = pickle.loads(pickle.dumps(data))
    target = old["drivers"][0]["driver"]["variables"]["a"]["targets"][0]
    del target["id_uuid"], target["id_part"]
    target["id"] = "nombre distinto"
    obj.animation_data_clear()
    bl_action.load_animation_data(old, obj)
    check(obj.animation_data.drivers[0].driver.variables[0].targets[0].id
          == found, "una sesion guardada antes se carga por nombre")


# --------------------------------------------------------------------------- #
# P5b-04
# --------------------------------------------------------------------------- #

class Folder:
    """A .blend with files next to it, in its folders and out of them. The cache
    of the Client is another folder."""

    def __init__(self, bpy):
        from multi_user import cache
        self.bpy = bpy
        self.root = Path(tempfile.mkdtemp(prefix="mu_f5b_files_"))
        self.host, self.client = self.root / "host", self.root / "client"
        self.project = self.root / "proyecto"
        for path in (self.host, self.client, self.project / "cerca" / "mas",
                     self.root / "fuera"):
            path.mkdir(parents=True)
        self.cache, self.peer_cache_dir = cache, cache.peer_cache_dir
        self.use(self.host)
        purge(bpy)
        bpy.ops.wm.save_as_mainfile(filepath=str(self.project / "a.blend"))

    def use(self, folder):
        self.cache.peer_cache_dir = lambda create=True: folder

    def leave_host(self):
        """From now on, nothing of the Host can be read."""
        shutil.rmtree(self.project / "cerca", ignore_errors=True)
        shutil.rmtree(self.root / "fuera", ignore_errors=True)
        shutil.rmtree(self.host, ignore_errors=True)
        self.use(self.client)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.cache.peer_cache_dir = self.peer_cache_dir
        purge(self.bpy)
        shutil.rmtree(self.root, ignore_errors=True)

    def image(self, name, value) -> Path:
        image = self.bpy.data.images.new("x", 8, 8)
        image.pixels = [value] * 256
        image.filepath_raw = str(self.project / name)
        image.file_format = 'PNG'
        image.save()
        self.bpy.data.images.remove(image)
        return self.project / name

    def sound(self, name, frames) -> Path:
        path = self.project / name
        with wave.open(str(path), "wb") as file:
            file.setnchannels(1)
            file.setsampwidth(2)
            file.setframerate(8000)
            file.writeframes(bytes(range(100)) * (frames * 8000 // 24 // 50))
        return path

    def font(self, name) -> Path:
        fonts = Path(self.bpy.utils.system_resource('DATAFILES', path="fonts"))
        smallest = min(fonts.glob("*.woff2"),
                       key=lambda path: path.stat().st_size)
        return Path(shutil.copy(smallest, self.project / name))

    def movie(self, name) -> Path:
        scene = self.bpy.data.scenes.new("pelicula")
        scene.sequence_editor_create().strips.new_effect(
            name="color", type='COLOR', channel=1, frame_start=1, length=8)
        scene.frame_end = 8
        render = scene.render
        render.resolution_x = render.resolution_y = 32
        render.image_settings.media_type = 'VIDEO'
        render.image_settings.file_format = 'FFMPEG'
        render.ffmpeg.format, render.ffmpeg.codec = 'MPEG4', 'MPEG4'
        render.use_file_extension = False
        render.filepath = str(self.project / name)
        self.bpy.ops.render.render(animation=True, scene=scene.name)
        self.bpy.data.scenes.remove(scene)
        return self.project / name


def content(bpy, filepath):
    """What a datablock reads, and never mind where."""
    path = Path(bpy.path.abspath(filepath))
    return hash(path.read_bytes()) if filepath and path.is_file() else None


def describe_files(bpy, folder) -> dict:
    found = {}
    for name in ("images", "sounds", "fonts"):
        for item in getattr(bpy.data, name):
            if item.filepath == "<builtin>" or getattr(
                    item, "type", None) == 'RENDER_RESULT':
                continue
            # Blender names a font by what is written in its file.
            label = "fuente" if name == "fonts" else item.name
            found[label] = (
                item.packed_file.size if name == "images" and item.packed_file
                else content(bpy, item.filepath))
            if name == "images":
                found[f"{label}, pixeles"] = tuple(item.size), item.source
    for speaker in bpy.data.speakers:
        found[speaker.name] = plain(speaker.sound)
    for curve in bpy.data.curves:
        found[curve.name] = [
            content(bpy, font.filepath) for font in (
                curve.font, curve.font_bold, curve.font_italic)]
    if folder.cache.peer_cache_dir() == folder.client:
        found["fuera de su cache"] = [
            item.filepath for name in ("images", "sounds", "fonts")
            for item in getattr(bpy.data, name)
            if item.filepath not in ("", "<builtin>")
            and Path(item.filepath).parent != folder.client]
    else:
        found["fuera de su cache"] = []
    return found


WINDOWS_PATHS = (
    "foto.png", "//foto.png", "//cerca\\foto.png", "//cerca\\mas\\foto.png",
    "//..\\fuera\\foto.png", "C:\\proyecto\\foto.png",
    "\\\\servidor\\carpeta\\foto.png", "//cerca/foto.png")


def paths(bpy):
    """AC-F5B-10: the paths of Windows, also checked in the other systems."""
    from multi_user.bl_types.bl_file import BlFile, cached_name, file_name
    from multi_user.bl_types.bl_image import BlImage
    from multi_user.bl_types.sequencer import dump_strips
    section("P5b-04: rutas")
    check({file_name(path) for path in WINDOWS_PATHS} == {"foto.png"},
          "el nombre del fichero sale de cualquier forma de ruta")
    check(PureWindowsPath("//cerca\\foto.png").name == "",
          "Python, en Windows, no lo encuentra en una ruta relativa")
    purge(bpy)
    image = bpy.data.images.new("foto", 8, 8)
    image.source = 'FILE'
    names = set()
    for path in WINDOWS_PATHS:
        image.filepath_raw = path
        names.add(BlImage.dump(image)["filename"])
        names.add(cached_name(path))
    check(names == {"foto.png"}, "la textura envia el nombre")
    editor = bpy.context.scene.sequence_editor_create()
    strip = editor.strips.new_image("tira", "foto.png", 1, 1)
    names = set()
    for path in ("//", "//cerca\\", "//cerca/", "C:\\proyecto\\"):
        strip.directory = path
        names.update(dump_strips(bpy.context.scene)["tira"]["files"])
    check(names == {"foto.png"}, "la tira de imagenes, tambien")
    bpy.context.scene.sequence_editor_clear()

    with Folder(bpy) as folder:
        path = folder.image("cerca/foto.png", 0.5)
        data = BlFile.dump(path)
        check(BlFile.construct(data) == folder.host / cached_name(str(path)),
              "el fichero se guarda con el nombre que buscara quien lo usa")
        folder.image("cerca/foto.png", 0.7)
        check(BlFile.needs_update(path, data),
              "un fichero cambiado con el mismo tamano se vuelve a enviar")
        path.unlink()
        check(not BlFile.needs_update(path, data),
              "un fichero que desaparece no detiene al Host")


def files(bpy):
    """AC-F5B-10 and 15: wherever the file is, the Client reads its own copy."""
    with Folder(bpy) as folder:
        def image(name, path, source='FILE'):
            material = bpy.data.materials["m"]
            image = bpy.data.images.load(path)
            image.name, image.source = name, source
            material.node_tree.nodes.new("ShaderNodeTexImage").image = image
            return image

        def speaker(name, path):
            data = bpy.data.speakers.new(name)
            data.sound = bpy.data.sounds.load(path)
            obj = bpy.data.objects.new(name, data)
            bpy.context.scene.collection.objects.link(obj)
            return obj

        def text(name, **fonts):
            curve = bpy.data.curves.new(name, 'FONT')
            for key, font in fonts.items():
                setattr(curve, key, font)
            obj = bpy.data.objects.new(name, curve)
            bpy.context.scene.collection.objects.link(obj)
            return obj

        used = []

        def build():
            forms = ("//junto.png", "//cerca/foto.png", "//cerca/mas/foto.png",
                     "//../fuera/foto.png")
            obj = cube(bpy, "cubo")
            material = bpy.data.materials.new("m")
            material.use_nodes = True
            obj.data.materials.append(material)
            for number, path in enumerate(forms):
                folder.image(path[2:], number / 5)
                image(path, path)
            absolute = folder.image("cerca/absoluta.png", 0.9)
            image("absoluta", str(absolute))
            image("empaquetada", str(absolute)).pack()
            folder.movie("cerca/peli.mp4")
            image("peli", "//cerca/peli.mp4", 'MOVIE')
            folder.sound("cerca/voz.wav", 24)
            folder.font("cerca/letra.woff2")
            font = bpy.data.fonts.load("//cerca/letra.woff2")
            packed = speaker("altavoz lleno", "//cerca/voz.wav")
            packed.data.sound.name = "lleno"
            packed.data.sound.pack()
            used[:] = [obj, speaker("altavoz", "//cerca/voz.wav"), packed,
                       text("texto", font=font, font_italic=font)]
            return used

        def edited():
            folder.image("cerca/foto.png", 0.1)
            bpy.data.images["//cerca/foto.png"].reload()

        def packed_font():
            font = bpy.data.fonts.load("//cerca/letra.woff2")
            font.pack()
            used.append(text("texto nuevo", font=font))
            return used

        def kept():
            check(bpy.data.sounds["lleno"].packed_file is not None
                  and all(font.packed_file for font in bpy.data.fonts
                          if bpy.data.curves["texto nuevo"].font == font),
                  "en el Host, lo empaquetado sigue empaquetado")
            folder.leave_host()

        journey(bpy, "ficheros", build,
                [("textura editada fuera de Blender", edited),
                 ("fuente empaquetada", packed_font)],
                lambda: describe_files(bpy, folder), kept)


def missing_files(bpy):
    """AC-F5B-11 and 15: a missing file stops nobody, and it can be found
    during the session."""
    import inspect
    from multi_user import handlers
    from multi_user.bl_types.bl_font import BlFont
    from multi_user.bl_types.bl_sound import BlSound
    source = inspect.getsource(handlers.update_external_dependencies)
    check("'Sound'" in source and "'VectorFont'" in source,
          "el Host revisa sonidos y fuentes en cada cambio, como las texturas")
    with Folder(bpy) as folder:
        def build():
            folder.image("foto.png", 0.4)
            folder.sound("voz.wav", 24)
            folder.font("letra.woff2")
            obj = cube(bpy, "cubo")
            material = bpy.data.materials.new("m")
            material.use_nodes = True
            obj.data.materials.append(material)
            image = bpy.data.images.load("//foto.png")
            material.node_tree.nodes.new("ShaderNodeTexImage").image = image
            speaker = bpy.data.speakers.new("altavoz")
            speaker.sound = bpy.data.sounds.load("//voz.wav")
            curve = bpy.data.curves.new("texto", 'FONT')
            curve.font = bpy.data.fonts.load("//letra.woff2")
            objects = [obj, *(
                bpy.data.objects.new(data.name, data)
                for data in (speaker, curve))]
            for item in objects[1:]:
                bpy.context.scene.collection.objects.link(item)
            for name in ("foto.png", "voz.wav", "letra.woff2"):
                shutil.move(folder.project / name, folder.root / "fuera")
            image.reload()
            return objects

        def find():
            lost = [(kind, item, kind.dump(item)) for kind, items in (
                (BlSound, bpy.data.sounds), (BlFont, bpy.data.fonts))
                for item in items]
            check(not any(kind.needs_update(item, data)
                          for kind, item, data in lost),
                  "lo que sigue perdido no se vuelve a enviar")
            bpy.ops.file.find_missing_files(directory=str(folder.root))
            check(all(content(bpy, item.filepath) for name in (
                "images", "sounds", "fonts") for item in getattr(
                    bpy.data, name) if item.filepath != "<builtin>"),
                  "Find Missing Files los encuentra en el Host")
            check(all(kind.needs_update(item, data)
                      for kind, item, data in lost
                      if item.filepath != "<builtin>"),
                  "y el Host envia el sonido y la fuente")

        def describe():
            found = describe_files(bpy, folder)
            # Where Blender looks for a file that is not there.
            found.pop("fuera de su cache")
            return {key: value for key, value in found.items()
                    if key != "foto.png, pixeles"
                    and not (key == "fuente" and value is None)}

        journey(bpy, "perdidos", build, [("encontrarlos", find)], describe,
                folder.leave_host)


def strips(bpy):
    """AC-F5B-15: the strips of the Video Sequencer."""
    from multi_user import handlers
    from multi_user.bl_types import sequencer
    from multi_user.bl_types.bl_scene import BlScene
    from multi_user.bl_types.bl_sound import BlSound
    from replication import porcelain
    from replication.constants import UP
    from replication.interface import session
    section("P5b-04: tiras del editor de video")
    with Folder(bpy) as folder:
        host = bpy.context.scene
        editor = host.sequence_editor_create()
        folder.sound("cerca/voz.wav", 48)
        folder.movie("cerca/peli.mp4")
        for number in (1, 2, 3):
            folder.image(f"cerca/f{number}.png", number / 5)
        folder.font("cerca/letra.woff2")

        def strip(name):
            return editor.strips_all[name]

        def client_scene():
            scene = bpy.data.scenes.new("cliente")
            scene.render.fps = host.render.fps
            return scene

        def send(order=1) -> dict:
            """What the Client gets, with what each strip uses in its cache."""
            for item in (*bpy.data.sounds, *bpy.data.fonts):
                if not item.uuid:
                    item.uuid = f"uuid de {item.name}"
            for path in BlScene.resolve_deps(host):
                if isinstance(path, Path):
                    shutil.copy(path, folder.client / sequencer.cached_name(
                        str(path)))
            data = pickle.loads(pickle.dumps(sequencer.dump_strips(host)))
            return dict(list(data.items())[::order])

        def receive(data, scene):
            get_filepath = sequencer.get_filepath
            sequencer.get_filepath = lambda name: str(folder.client / name)
            try:
                sequencer.load_strips(data, scene)
            finally:
                sequencer.get_filepath = get_filepath

        def describe(scene) -> dict:
            found = sequencer.dump_strips(scene)
            for data in found.values():
                data.pop("content_end", None)
            return {f"{name}, {key}": plain(value) if not isinstance(
                        value, dict) else {
                            k: plain(v) for k, v in value.items()}
                    for name, data in found.items()
                    for key, value in data.items()}

        def build():
            new = editor.strips
            new.new_sound("a", "//cerca/voz.wav", 1, 1)
            new.new_sound("b", "//cerca/voz.wav", 1, 100).volume = 0.3
            movie = new.new_movie("peli", "//cerca/peli.mp4", 2, 1)
            movie.transform.scale_x, movie.crop.min_x = 0.5, 3
            photos = new.new_image("fotos", "//cerca/f1.png", 3, 1)
            photos.elements.append("f2.png")
            photos.right_handle = 20
            text = new.new_effect(name="texto", type='TEXT', channel=4,
                                  frame_start=5, length=40)
            text.text = "hola"
            text.font = bpy.data.fonts.load("//cerca/letra.woff2")
            color = new.new_effect(name="color", type='COLOR', channel=5,
                                   frame_start=5, length=40)
            color.color = (1, 0, 0.5)
            new.new_effect(name="0 cruce", type='CROSS', channel=6,
                           frame_start=1, length=1, input1=text, input2=color)
            meta = new.new_meta("0 meta", 7, 200)
            meta.strips.new_sound("dentro", "//cerca/voz.wav", 1, 200)

        def swap():
            strip("b").content_start = 400
            strip("a").content_start = 100
            strip("b").content_start = 1

        def trim():
            strip("peli").right_handle = 5
            strip("a").left_handle = 110
            strip("fotos").channel = 12

        def photos():
            strip("fotos").elements.append("f3.png")

        def change_font():
            strip("texto").font = None

        edits = [
            ("entrar", build), ("intercambiar dos tiras", swap),
            ("recortar y cambiar de canal", trim),
            ("recortar lo que usa un efecto",
             lambda: setattr(strip("texto"), "right_handle", 30)),
            ("otra foto", photos), ("la fuente de siempre", change_font),
            ("mover una meta",
             lambda: setattr(strip("0 meta"), "content_start", 230)),
            ("cambiar nombre", lambda: setattr(strip("b"), "name", "c")),
            ("quitar una tira y su efecto",
             lambda: editor.strips.remove(strip("texto"))),
            ("quitar una meta",
             lambda: editor.strips.remove(strip("0 meta")))]
        clients = {1: client_scene(), -1: client_scene()}
        for label, edit in edits:
            edit()
            sent = [send(order) for order in clients]
            wanted = describe(host)
            for (order, scene), data in zip(clients.items(), sent):
                receive(data, scene)
                got = describe(scene)
                for key in [key for key in wanted.keys() | got.keys()
                            if wanted.get(key) != got.get(key)][:4]:
                    print(f"       {key}:\n         Host    "
                          f"{wanted.get(key)}\n         Cliente "
                          f"{got.get(key)}")
                check(wanted == got, f"tiras: {label}"
                      f"{', al reves' if order == -1 else ''}")
        scene = clients[1]
        check(all(Path(path).parent == folder.client
                  for item in scene.sequence_editor.strips_all
                  for path in sequencer.strip_files(item)),
              "las tiras del Cliente leen de su cache")

        # An Action is another datablock: rebuilding a strip leaves it alone.
        client = scene.sequence_editor.strips_all["fotos"]
        client.blend_alpha = 0.5
        client.keyframe_insert("blend_alpha", frame=1)
        photos()
        receive(send(), scene)
        curves = [
            curve.data_path for layer in scene.animation_data.action.layers
            for item in layer.strips for bag in item.channelbags
            for curve in bag.fcurves]
        check(curves == ['sequence_editor.strips_all["fotos"].blend_alpha'],
              "volver a crear una tira no quita sus keyframes")

        # A click reports the scene: its files are not looked for each time.
        peer = Host()
        peer.send([host])
        node = peer.repository.get_node_by_datablock(host)
        find, looked = peer.repository.get_node_by_datablock, []
        peer.repository.get_node_by_datablock = (
            lambda datablock: looked.append(datablock) or find(datablock))

        def sent_after(edit) -> bool:
            edit()
            for item in peer.repository.graph.values():
                item.state = UP
            return handlers.send(node)

        real, push = session.repository, porcelain.push
        session.repository = peer.repository
        porcelain.push = lambda *args: None
        try:
            check(not sent_after(lambda: None) and not looked,
                  "sin cambios en la escena, no se buscan sus ficheros")
            check(sent_after(lambda: setattr(host, "frame_end", 77))
                  and looked, "si cambia algo de ella, se envia")
            check(sent_after(lambda: folder.image("cerca/f1.png", 0.9)),
                  "y si se edita la foto de una tira, tambien")
        finally:
            session.repository, porcelain.push = real, push

        # A type that cannot be created does not stop the others.
        data = send()
        data["rara"] = dict(data["a"], name="rara", type='MASK')
        data["huerfana"] = dict(data["a"], name="huerfana", meta="no existe")
        alone = client_scene()
        receive(data, alone)
        check(set(alone.sequence_editor.strips_all.keys())
              == set(host.sequence_editor.strips_all.keys()),
              "una tira que no se puede crear no impide las demas")

        # Missing when the Client joined, and found later.
        host.sequence_editor_clear()
        editor = host.sequence_editor_create()
        editor.strips.new_sound("voz", "//cerca/voz.wav", 1, 1)
        editor.strips.new_movie("peli", "//cerca/peli.mp4", 2, 1)
        data, late = send(), client_scene()
        gone = pickle.loads(pickle.dumps(data))
        gone["peli"]["files"] = ["perdida.mp4"]
        sound = strip("voz").sound
        path, sound.filepath = sound.filepath, "//no esta.wav"
        lost = bpy.data.sounds.load("//no esta.wav")
        lost.uuid = "perdido"
        gone["voz"]["uses"]["sound"] = "perdido"
        receive(gone, late)
        spans = [(item.left_handle, item.right_handle)
                 for item in late.sequence_editor.strips_all]
        check(spans == [(item.left_handle, item.right_handle)
                        for item in host.sequence_editor.strips_all],
              "sin su fichero, una tira ocupa lo mismo")
        check([item.content_duration
               for item in late.sequence_editor.strips_all] == [1, 1],
              "y sigue siendo de un fotograma, para leerla despues")
        data["voz"]["uses"]["sound"] = "perdido"
        user = SimpleNamespace(instance=late, data={"sequences": data})
        session.repository = SimpleNamespace(graph=SimpleNamespace(
            get=lambda uuid: None, get_parents=lambda uuid: [user]))
        name = sequencer.cached_name(path)
        shutil.copy(folder.project / "cerca" / "voz.wav", folder.client / name)
        folder.use(folder.client)
        BlSound.load({"uuid": "perdido", "name": "voz", "filename": name}, lost)
        folder.use(folder.host)
        session.repository = None
        lengths = [item.content_duration
                   for item in late.sequence_editor.strips_all]
        check(lengths == [item.content_duration
                          for item in host.sequence_editor.strips_all]
              and min(lengths) > 1, "cuando aparece, se lee entera")

        receive({}, late)
        check(late.sequence_editor is None, "y se quitan todas")
        check(BlSound.dump(sound)["filename"] == "no esta.wav",
              "un sonido perdido viaja con su nombre")
        for scene in list(bpy.data.scenes):
            if scene != host:
                bpy.data.scenes.remove(scene)
        host.sequence_editor_clear()


# --------------------------------------------------------------------------- #
# P5b-05
# --------------------------------------------------------------------------- #

def scenes(bpy):
    """The Client joins, and a scene made during the session is sent."""
    from multi_user import handlers, live_sync
    from multi_user.bl_types import bl_collection
    section("P5b-05: varias escenas")
    purge(bpy)
    current = bpy.context.scene
    try:
        obj = cube(bpy, "cubo")
        inner = bpy.data.collections.new("dentro")
        for datablock, uuid in ((obj, "u obj"), (inner, "u col")):
            datablock.uuid = uuid
        other = bpy.data.scenes.new("otra")
        bl_collection.load_collection_objects(["u obj"], other.collection)
        bl_collection.load_collection_childrens(["u col"], other.collection)
        check(list(other.collection.objects) == [obj]
              and list(other.collection.children) == [inner],
              "una escena recien creada recibe sus objetos y colecciones")
        # What this Client hides is still hidden after loading its collection.
        current.collection.children.link(inner)
        inner.objects.link(obj)
        bpy.context.view_layer.update()
        obj.hide_set(True)
        bl_collection.load_collection_objects([], inner)
        bl_collection.load_collection_objects(["u obj"], inner)
        bpy.context.view_layer.update()
        check(obj.hide_get(), "y lo que este Cliente oculta sigue oculto")

        host = Host()
        host.send([current])
        session, porcelain = handlers.session, handlers.porcelain
        real, calls = session.repository, []
        is_host, push = live_sync.is_host, porcelain.push
        session.repository = host.repository
        live_sync.is_host = lambda: True
        porcelain.push = lambda *args: calls.append(args[-1])
        try:
            for kind in ('EMPTY', 'LINK_COPY'):
                before = list(bpy.data.scenes)
                known = {scene.uuid for scene in before}
                bpy.ops.scene.new(type=kind)
                new = next(scene for scene in bpy.data.scenes
                           if scene not in before)
                check(new.uuid in known, f"{kind}: Blender copia el uuid")
                handlers.publish([new])
                node = host.repository.graph.get(new.uuid)
                check(new.uuid not in known and new.uuid in calls
                      and node.instance == new,
                      f"{kind}: la escena nueva se envia, y no la de antes")
                uuid = new.uuid
                handlers.publish([new, current])
                check(new.uuid == uuid and host.repository.graph.get(
                    current.uuid).instance == current,
                    f"{kind}: despues, cada una es la suya")
        finally:
            session.repository, live_sync.is_host = real, is_host
            porcelain.push = push
    finally:
        for scene in list(bpy.data.scenes):
            if scene != current:
                bpy.data.scenes.remove(scene)
        current.uuid = ""
        purge(bpy)


def rigs_elsewhere(bpy):
    """Rigs in a scene that the Client does not show, as any file whose scene
    is not called the same as the empty one of the Client."""
    from multi_user.bl_types.bl_armature import BlArmature
    from multi_user.bl_types.bl_object import BlObject
    section("P5b-05: rigs en escenas que el Cliente no tiene delante")
    purge(bpy)
    current = bpy.context.scene
    other = bpy.data.scenes.new("otra")

    def bones(obj):
        return {bone.name: (plain(bone.head_local), plain(bone.tail_local))
                for bone in obj.data.bones}

    try:
        source = rig(bpy, "rig", "armature")
        source.pose.bones["hueso"].location.x = 0.5
        source.uuid, source.data.uuid = "u rig", "u armature"
        other.collection.objects.link(source)
        current.collection.objects.unlink(source)
        rest, expected = BlArmature.dump(source.data), bones(source)
        data = BlObject.dump(source)
        bpy.data.armatures.remove(source.data)

        # The armature first, as they arrive.
        armature = bpy.data.armatures.new("llega")
        armature.uuid = "u armature"
        kept = cube(bpy, "activo")
        bpy.context.view_layer.objects.active = kept
        collections = list(bpy.data.collections)
        BlArmature.load(rest, armature)
        check(len(armature.bones) == 2, "los huesos llegan")
        check(list(bpy.data.objects) == [kept]
              and list(bpy.data.collections) == collections,
              "sin dejar objetos ni colecciones de mas")
        check(bpy.context.view_layer.objects.active == kept
              and bpy.context.mode == 'OBJECT',
              "el objeto activo del Cliente es el mismo")

        obj = bpy.data.objects.new("rig", armature)
        other.collection.objects.link(obj)
        check(obj.pose is None, "Blender no le da pose: no se ve")
        BlObject.load(data, obj)
        check(bones(obj) == expected and plain(
            obj.pose.bones["hueso"].location) == [0.5, 0, 0],
            "el objeto recibe su pose")
        check(list(obj.users_scene) == [other], "y sigue solo en su escena")

        # Another bone, once it is there.
        rest["bones"]["nuevo"] = dict(rest["bones"]["hueso"], name="nuevo")
        BlArmature.load(rest, armature)
        check("nuevo" in obj.pose.bones and plain(
            obj.pose.bones["hueso"].location) == [0.5, 0, 0],
            "un hueso nuevo llega y la pose se conserva")

        rest["bones"]["malo"] = {}
        objects = set(bpy.data.objects)
        try:
            BlArmature.load(rest, armature)
            failed = False
        except Exception:
            failed = True
        check(failed and set(bpy.data.objects) == objects
              and bpy.context.mode == 'OBJECT',
              "si un hueso no se puede cargar, no queda nada a medias")
    finally:
        bpy.data.scenes.remove(other)
        purge(bpy)


def scenes_in_session(bpy):
    """Blender does not report a scene that is created or copied, nor what an
    undo changes in a scene that is no longer shown."""
    from unittest import mock
    from multi_user import handlers, live_sync
    from replication.constants import STATE_ACTIVE
    section("P5b-05: escenas copiadas y deshacer en otra escena")
    purge(bpy)
    current, session = bpy.context.scene, handlers.session
    pushed = []

    def push(repository, remote, uuid):
        pushed.append(uuid)

    try:
        animated, still = cube(bpy, "animado"), cube(bpy, "quieto")
        animated.keyframe_insert("location", frame=1)
        host = Host()
        host.send([current])
        for node in host.repository.graph.values():
            node.state = handlers.UP
        with mock.patch.multiple(
                session, _state=STATE_ACTIVE, repository=host.repository), \
                mock.patch.object(live_sync, "is_host", lambda: True), \
                mock.patch.object(handlers.porcelain, "push", push):
            check(handlers.new_scenes() == [], "nada nuevo que enviar")
            bpy.ops.scene.new(type='FULL_COPY')
            copy = next(s for s in bpy.data.scenes if s != current)
            check(handlers.new_scenes() == [copy], "una escena copiada es nueva")
            handlers.publish(handlers.new_scenes())
            check(copy.uuid in pushed and copy.uuid != current.uuid,
                  "se envia con su propio uuid")
            check(handlers.new_scenes() == [], "una sola vez")

            for node in host.repository.graph.values():
                node.state = handlers.UP
            handlers.keep_shown_scene(None)
            handlers.resolve_deps_graph(None)
            check(not handlers._deferred,
                  "deshacer en la escena que se ve no repasa las demas")

            animated.modifiers.new("bisel", 'BEVEL')
            handlers._shown_scene = "la de antes"
            handlers.resolve_deps_graph(None)
            check({animated.uuid, still.uuid} <= set(handlers._deferred),
                  "si vuelve a otra escena, se repasa todo")
            pushed.clear()
            handlers._last_frame_change = 0.0
            while handlers.publish_deferred() is not None:
                pass
            sent = host.repository.graph.get(animated.uuid).data
            check("bisel" in str(sent["modifiers"]),
                  "y llega lo que se deshizo, aunque este animado")
            check(not handlers._edited and not handlers._deferred,
                  "sin dejar nada pendiente")
    finally:
        handlers.forget_deferred()
        for scene in list(bpy.data.scenes):
            if scene != current:
                bpy.data.scenes.remove(scene)
        current.uuid = ""
        purge(bpy)


def boneless(bpy):
    """An armature without bones does not expel the Client."""
    def build():
        found = []
        for name in ("vacio", "otro vacio"):
            obj = bpy.data.objects.new(name, bpy.data.armatures.new(name))
            bpy.context.scene.collection.objects.link(obj)
            found.append(obj)
        found[1].location.x = 2
        return found

    def add_bones():
        obj = bpy.data.objects["vacio"]
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.mode_set(mode='EDIT')
        for index, name in enumerate(("a", "b")):
            bone = obj.data.edit_bones.new(name)
            bone.head, bone.tail = (0, 0, index), (0, 0, index + 1)
        bpy.ops.object.mode_set(mode='OBJECT')
        obj.pose.bones["b"].location.x = 0.5

    def describe():
        return {obj.name: (plain(obj.location), [
            (bone.name, plain(bone.location), plain(bone.bone.head_local))
            for bone in (obj.pose.bones if obj.pose else ())])
            for obj in bpy.data.objects}

    section("P5b-05: armatures sin huesos")
    journey(bpy, "sin huesos", build, [("huesos nuevos", add_bones)], describe)


def undone_copy(bpy):
    """The Host undoes a copy: its deletion reaches the Client before the
    changes sent earlier, which are then about something that is gone."""
    from types import SimpleNamespace
    from unittest import mock
    from multi_user import timers
    from replication.constants import STATE_ACTIVE, STATE_SYNCING
    from replication.interface import session

    section("P5b-05: deshacer una copia antes de que llegue")

    def listen(state, waiting):
        """Whether the Client is still in the session, and what it applied."""
        applied, reasons = [], []
        nodes = {"queda": SimpleNamespace(state=None)}
        remote = SimpleNamespace(command="command", data="data", poller=mock.Mock())

        def fetch(channel):
            if channel == "data" and waiting:
                return "host", waiting.pop(0)
            return None

        def snapshot(command):
            raise AttributeError("fallo al entrar")

        repository = SimpleNamespace(
            fetch=fetch, graph=nodes, remote=remote,
            do_commit=lambda update: applied.append(update.uuid))
        timer = timers.SessionListenTimer(timeout=0.001)
        with mock.patch.multiple(
                session, _state=state, repository=repository, remote=remote,
                is_connection_alive=lambda: True,
                _snapshot_late_updates=SimpleNamespace(put=snapshot),
                disconnect=lambda reason: reasons.append(reason), create=True):
            timer.is_running = True
            timers.timers_registry[timer.id] = timer
            for _ in range(3):
                if timer.main() is None:
                    break
        timers.timers_registry.pop(timer.id, None)
        return not reasons, applied, nodes["queda"].state

    changes = [SimpleNamespace(uuid=uuid) for uuid in ("borrado", "queda")]
    connected, applied, state = listen(STATE_ACTIVE, list(changes))
    check(connected, "el Client sigue en la sesion")
    check(applied == ["borrado", "queda"] and state is not None,
          "y recibe lo que viene despues")
    connected, _, _ = listen(STATE_SYNCING, list(changes))
    check(not connected, "un fallo al entrar en la sesion si la cierra")


def package(bpy):
    """The add-on that is installed does not take the logs of the tests."""
    section("P5b-05: lo que lleva el ZIP")
    manifest = tomllib.loads(
        (ADDON_SRC / "blender_manifest.toml").read_text(encoding="utf-8"))
    excluded = set(manifest["build"]["paths_exclude_pattern"])
    check({"docs/", "patches/", "tests/", "tools/"} <= excluded,
          "ni documentos, ni parches, ni tests, ni herramientas")
    folders = {path.name for path in ADDON_SRC.iterdir()
               if path.is_dir() and not path.name.startswith(".")}
    needed = {"bl_types", "icons", "live", "wheels"}
    check({folder for folder in folders if f"{folder}/" not in excluded}
          <= needed, "solo las carpetas que el add-on usa")


# --------------------------------------------------------------------------- #
# P5b-06
# --------------------------------------------------------------------------- #

def played_edits(bpy):
    """During the playback, Blender only reports most of the edits along with
    all that is animated, when it evaluates the next frame."""
    from unittest import mock
    from multi_user import handlers, live_sync
    from replication.constants import COMMITED, STATE_ACTIVE, UP
    section("P5b-06: editar mientras el Host reproduce")
    purge(bpy)
    scene, session = bpy.context.scene, handlers.session
    host, pushed = Host(), []

    def push(repository, remote, uuid, **_):
        node = repository.graph[uuid]
        if node.state == COMMITED:
            pushed.append(node.data["name"])
        node.state = UP

    def commit(repository, uuid):
        read.append(uuid)
        real_commit(repository, uuid)

    def operator():
        """One that Blender lists as finished, as those that the user runs."""
        bpy.ops.object.empty_add('EXEC_DEFAULT', True)
        bpy.data.objects.remove(bpy.context.object)

    def run(timer):
        for _ in range(100):
            handlers._last_report = handlers._last_frame_change = 0.0
            if timer() is None:
                return
        check(False, f"{timer.__name__} no termina")

    def frame(edit=None) -> list:
        """What is sent if `edit` is evaluated along with the next frame."""
        pushed.clear(), read.clear()
        if edit:
            edit()
        scene.frame_set(scene.frame_current % 40 + 1)
        for timer in (handlers.publish_played, handlers.publish_deferred,
                      handlers.publish_edits):
            run(timer)
        return sorted(set(pushed))

    def curves(obj):
        return obj.animation_data.action.layers[0].strips[0].channelbags[
            0].fcurves

    read, real_commit = [], handlers.porcelain.commit
    try:
        animated, still, skin = (
            cube(bpy, name) for name in ("animado", "quieto", "piel"))
        animated.data.name, still.data.name = "malla animada", "malla quieta"
        for number in (1, 40):
            animated.location.x = number
            animated.keyframe_insert("location", frame=number)
        animated.animation_data.action.name = "accion"
        material = bpy.data.materials.new("material")
        material.use_nodes = True
        still.data.materials.append(material)
        # Both are reported at every frame.
        skin.parent = animated
        shine = bpy.data.materials.new("brillo")
        for number in (1, 40):
            shine.roughness = number / 50
            shine.keyframe_insert("roughness", frame=number)
        shine.animation_data.action.name = "accion brillo"
        skin.data.materials.append(shine)
        host.send([scene])
        for node in host.repository.graph.values():
            node.state = UP
        for obj in scene.objects:
            obj.select_set(False)

        with mock.patch.multiple(
                session, _state=STATE_ACTIVE, repository=host.repository), \
                mock.patch.object(handlers.porcelain, "update_user_metadata"), \
                mock.patch.object(live_sync, "is_host", lambda: True), \
                mock.patch.object(handlers, "is_playing", lambda: True), \
                mock.patch.multiple(
                    handlers.porcelain, push=push, commit=commit):
            handlers.forget_played()
            handlers.operator_finished()
            frame()
            sent = [frame() for _ in range(5)]
            check(sent == [[]] * 5 and not read,
                  f"reproducir sin editar no lee ni envia nada: {sent} {read}")

            def move_vertex():
                still.data.vertices[0].co.x -= 1

            check(frame(move_vertex) == ["malla quieta"],
                  f"una malla llega con el siguiente fotograma: {pushed}")
            check(frame() == [], "una sola vez")

            def new_key():
                still.keyframe_insert("location", frame=3)
                still.animation_data.action.name = "accion nueva"

            check("quieto" in frame(new_key)
                  and still.animation_data.action.uuid
                  in host.repository.graph,
                  f"el primer keyframe de un objeto, con su Action: {pushed}")
            frame()
            read.clear()
            check([frame(), frame()] == [[], []] and not read,
                  f"y ya no se vuelve a leer en cada fotograma: {read}")

            def key():
                operator()
                curves(animated)[0].keyframe_points.insert(20, 7)

            check("accion" in frame(key),
                  f"un keyframe de algo que ya se anima: {pushed}")

            def erase():
                operator()
                points = curves(animated)[0].keyframe_points
                points.remove(points[1])

            check("accion" in frame(erase), "tambien si se borra")

            def material_key():
                operator()
                shine.keyframe_insert("roughness", frame=20)

            check("accion brillo" in frame(material_key),
                  f"y el de un material: {pushed}")

            def bevel():
                operator()
                animated.select_set(True)
                animated.modifiers.new("bisel", 'BEVEL')

            check("animado" in frame(bevel),
                  f"un modificador de lo que se anima: {pushed}")
            animated.select_set(False)

            check(frame(lambda: setattr(shine, "metallic", 0.4)) == [],
                  "sin operador, lo que se anima espera")
            read.clear(), pushed.clear()
            handlers.finish_played(scene)
            for timer in (handlers.publish_deferred, handlers.publish_edits):
                run(timer)
            check(pushed == ["brillo"], f"y se envia al parar: {pushed}")
            check(handlers._every_frame is None, "sin guardar lo reproducido")

            handlers.finish_played(scene)
            check(not handlers._deferred and not handlers._reported,
                  "parar otra vez no repasa nada")

            frame()
            with mock.patch.object(live_sync, "interactive_transform_active",
                                   lambda: True):
                move_vertex()
                scene.frame_set(scene.frame_current + 1)
                check(not handlers._played, "en mitad de un arrastre, nada")
            handlers._undone = True
            curves(animated)[0].keyframe_points.insert(25, 7)
            check("accion" in frame(), "lo que restaura un deshacer se envia")

            with mock.patch.object(live_sync, "is_host", lambda: False):
                move_vertex()
                scene.frame_set(scene.frame_current + 1)
                check(not handlers._played, "el Cliente no envia nada")

            operator()
            check(handlers.operator_finished()
                  and not handlers.operator_finished(),
                  "un operador cuenta una sola vez")
            bpy.ops.object.select_all('EXEC_DEFAULT', True, action='DESELECT')
            check(not handlers.operator_finished(), "seleccionar no edita")

            # Applying the scale changes the object and its mesh.
            handlers.publish([still.data])
            handlers._reported[still.uuid] = True
            handlers.publish([still.data])
            check(still.uuid not in handlers._reshaped, "la malla no cambio")
            move_vertex()
            handlers.publish([still.data])
            check(still.uuid in handlers._reshaped,
                  "si su malla se envia aparte, el objeto lo tiene en cuenta")
    finally:
        handlers.forget_deferred()
        handlers.forget_reported()
        handlers.forget_played()
        handlers._played.clear()
        for timer in (handlers.publish_played, handlers.publish_deferred,
                      handlers.publish_edits):
            if bpy.app.timers.is_registered(timer):
                bpy.app.timers.unregister(timer)
        scene.uuid = ""
        purge(bpy)


def entering(bpy):
    """The Client is left in the scene that the Host is looking at."""
    from unittest import mock
    from multi_user import handlers, live_sync, timers
    section("P5b-06: entrar en la escena del Host")
    purge(bpy)
    window = bpy.context.window_manager.windows[0]
    first, session = bpy.context.scene, handlers.session
    kept_name = first.name

    def graph(**scenes):
        return {scene.uuid: SimpleNamespace(
            instance=scene, data={"name": name}, uuid=scene.uuid)
            for name, scene in scenes.items()}

    def user(name, host=True):
        return {"authoritative": host, "metadata": {
            "scene_current": name, "frame_current": 1}}

    def enter(users, nodes) -> bool:
        with mock.patch.object(
                session, "repository", SimpleNamespace(
                    graph=nodes, remote=SimpleNamespace(online_users=users))):
            return handlers.enter_host_scene()

    def scene(name, uuid=""):
        made = bpy.data.scenes.new(name)
        made.uuid = uuid
        return made

    try:
        start = scene("Scene de prueba")
        window.scene = start
        a, b = scene("a", "u a"), scene("b", "u b")
        nodes = graph(a=a, b=b)
        check(not enter({}, nodes) and window.scene == start,
              "sin saber quien es el Host, espera")
        check(not enter({"yo": user("b", False)}, nodes),
              "otro Cliente no cuenta")
        check(not enter({"h": {"authoritative": True, "metadata": {}}}, nodes),
              "ni un Host que aun no dice su escena")
        check(not enter({"h": user("c")}, nodes) and window.scene == start,
              "si la escena no ha llegado, espera")
        check(enter({"yo": user("a", False), "h": user("b")}, nodes)
              and window.scene == b, "entra en la escena del Host")
        check("Scene de prueba" not in bpy.data.scenes,
              "y desaparece la vacia que le sobraba")
        check(set(nodes) == {"u a", "u b"} and a.name == "a",
              "las del Host se conservan")

        check(enter({"h": user("a")}, nodes) and window.scene == a
              and b.name == "b",
              "una escena vacia del Host no se borra")

        full = scene("con contenido")
        full.collection.objects.link(cube(bpy, "suyo"))
        window.scene = full
        check(enter({"h": user("b")}, nodes)
              and "con contenido" in bpy.data.scenes,
              "ni una que tenga objetos")
        for name, fill in (
                ("con coleccion", lambda one: one.collection.children.link(
                    bpy.data.collections.new("vacia"))),
                ("con tiras", lambda one: one.sequence_editor_create()
                    .strips.new_effect("c", 'COLOR', 1, 1, length=9))):
            one = scene(name)
            fill(one)
            window.scene = one
            check(enter({"h": user("b")}, nodes) and name in bpy.data.scenes,
                  f"ni una {name}")

        # The name that the Client gave it can be another one.
        renamed = scene("Scene", "u scene")
        window.scene = a
        check(enter({"h": user("Scene")}, graph(Scene=renamed))
              and window.scene == renamed,
              "se busca por el nombre que tiene en el Host")

        calls = []
        timer = timers.ClientUpdate()
        with mock.patch.object(timers.utils, "flush_history",
                               lambda: calls.append("historial")), \
                mock.patch.object(live_sync, "is_host", lambda: False), \
                mock.patch.object(timers.handlers, "enter_host_scene",
                                  lambda: False):
            timer.enter()
            check(not timer.entered and not calls, "si falta algo, reintenta")

            def late():
                window.scene = b
                return True

            with mock.patch.object(timers.handlers, "enter_host_scene", late):
                timer.enter()
            check(timer.entered and calls == ["historial"],
                  "si entra tarde, deshacer no trae la escena de antes")
            with mock.patch.object(live_sync, "is_host", lambda: True):
                timer = timers.ClientUpdate()
                timer.enter()
                check(timer.entered and window.scene == b,
                      "el Host se queda donde esta")
    finally:
        window.scene = first
        for one in list(bpy.data.scenes):
            if one != first:
                bpy.data.scenes.remove(one)
        for collection in list(bpy.data.collections):
            bpy.data.collections.remove(collection)
        first.name = kept_name
        purge(bpy)


def selection_after_undo(bpy):
    """What the Client has selected is drawn with other datablocks after an
    undo in the Host."""
    from unittest import mock
    from multi_user import presence
    section("P5b-06: la seleccion del Cliente tras deshacer")
    purge(bpy)
    data = {"selected_objects": ["u uno", "u dos"]}
    try:
        for name in ("uno", "dos"):
            cube(bpy, name).uuid = f"u {name}"
        widget = presence.UserSelectionWidget("cliente")

        def names():
            return [obj.name if obj else None
                    for obj in widget.selected_objects]

        with mock.patch.object(presence.UserSelectionWidget, "data", data), \
                mock.patch.object(
                    presence, "find_from_attr",
                    side_effect=presence.find_from_attr) as search:
            check(names() == ["uno", "dos"], "los encuentra")
            search.reset_mock()
            check(names() == ["uno", "dos"] and not search.called,
                  "sin buscarlos en cada redibujado")
            bpy.data.objects.remove(bpy.data.objects["uno"])
            check(names() == [None, "dos"], "si uno se borra, no falla")
            cube(bpy, "uno").uuid = "u uno"
            check(names() == ["uno", "dos"], "y si vuelve, se dibuja otra vez")
    finally:
        purge(bpy)


def apply_delay(bpy):
    """The Client applies what arrives at once, and does not fill the log."""
    from unittest import mock
    from multi_user import timers, utils
    from replication.constants import FETCHED, STATE_ACTIVE
    section("P5b-06: Apply delay y los errores al aplicar")
    settings = utils.get_preferences()
    check(settings.bl_rna.properties["depsgraph_update_rate"].default == 0
          and settings.depsgraph_update_rate == 0, "de fabrica vale 0")
    check(not settings.sync_flags.bl_rna.properties[
        "sync_during_editmode"].default, "Edit mode updates sigue desactivado")

    node = SimpleNamespace(uuid="u", state=FETCHED, data={"a": 1},
                           instance=None, dependencies=[])
    graph = mock.MagicMock()
    graph.keys.return_value, graph.get.return_value = ["u"], node
    graph.rbfs_from.return_value = []
    tried, errors = [], []

    def fail(*args, **kwargs):
        tried.append(1)
        raise RuntimeError("a proposito")

    with mock.patch.object(timers, "session", SimpleNamespace(
            state=STATE_ACTIVE, repository=mock.MagicMock(graph=graph))), \
            mock.patch.object(timers.porcelain, "apply", fail), \
            mock.patch.object(timers.logging, "error",
                              lambda *a, **k: errors.append(a)):
        timer = timers.ApplyTimer()
        for _ in range(5):
            timer.execute()
        check(len(tried) == 5 and len(errors) == 1,
              f"5 intentos y un solo error escrito: {len(errors)}")
        node.data = {"a": 2}
        timer.execute()
        timer.execute()
        check(len(errors) == 2, "otro dato que falla se escribe tambien")


# --------------------------------------------------------------------------- #
# P5b-07
# --------------------------------------------------------------------------- #

def undo_in_client(bpy):
    """The undo history of Blender ignores what arrives from the Host."""
    from unittest import mock
    from multi_user import handlers, live_sync
    from replication.constants import STATE_ACTIVE, STATE_INITIAL
    section("P5b-07: Ctrl+Z en el Cliente")
    purge(bpy)
    session, applier = handlers.session, live_sync.engine.clients["object_transform"]
    push = bpy.ops.ed.undo_push

    def keys(name="llega"):
        action = bpy.data.objects[name].animation_data.action
        return [point.co.x for point in action.layers[0].strips[0]
                .channelbags[0].fcurves[0].keyframe_points]

    def live(action):
        applier.apply({"action": action, "object_uuid": "u llega", "frame": 7,
                       "location": [1, 2, 3], "rotation_mode": "XYZ",
                       "rotation": [0, 0, 0], "scale": [1, 1, 1]})

    try:
        cube(bpy, "llega").uuid = "u llega"
        cube(bpy, "suyo")
        push(message="inicio")
        bpy.data.objects["suyo"].location.x = 3
        push(message="mueve")
        with mock.patch.multiple(
                session, _state=STATE_ACTIVE, repository=Host().repository), \
                mock.patch.object(live_sync, "is_host", lambda: False), \
                mock.patch.object(handlers, "sanitize_deps_graph"):
            # Not in the history, as all that arrives.
            bpy.data.objects["llega"].keyframe_insert("location", frame=5)
            live("start")
            live("update")
            check(keys() == [5, 7], f"hay un keyframe temporal: {keys()}")
            for step in ("undo", "undo", "redo", "undo", "redo", "redo"):
                if getattr(bpy.ops.ed, step).poll():
                    getattr(bpy.ops.ed, step)()
                live("update")
            applier.cleanup()
            check(keys() == [5], f"lo que llego sigue ahi: {keys()}")
            check(bpy.data.objects["suyo"].location.x == 3,
                  "y no se deshace nada")

        for host, state in ((True, STATE_ACTIVE), (False, STATE_INITIAL)):
            with mock.patch.multiple(session, _state=state), \
                    mock.patch.object(live_sync, "is_host", lambda: host), \
                    mock.patch.object(applier, "cleanup") as cleanup:
                handlers.keep_received(None)
                check(not cleanup.called, "en el Host se deshace como siempre"
                      if host else "y sin sesion tambien")
    finally:
        applier.cleanup()
        purge(bpy)


def all_keys_deleted(bpy):
    """The Host deletes the last keyframe of an Action."""
    from multi_user.bl_types.bl_action import BlAction, count_action_keyframes
    section("P5b-07: borrar todos los keyframes")
    purge(bpy)
    try:
        host, client = cube(bpy, "host"), cube(bpy, "cliente")
        for frame in (1, 10):
            host.keyframe_insert("location", frame=frame)
        action = host.animation_data.action
        full = BlAction.dump(action)
        client.animation_data_create()
        received = bpy.data.actions.new("llega")
        BlAction.load(full, received)
        client.animation_data.action = received
        client.animation_data.action_slot = received.slots[0]
        check(count_action_keyframes(received) == 6, "llegan los 6")

        curves = action.layers[0].strips[0].channelbags[0].fcurves
        for curve in list(curves):
            curves.remove(curve)
        BlAction.load(BlAction.dump(action), received)
        check(count_action_keyframes(received) == 0, "y se borran los 6")
        check(client.animation_data.action == received
              and client.animation_data.action_slot == received.slots[0],
              "sin soltar la Action ni su slot")

        BlAction.load(full, received)
        check(count_action_keyframes(received) == 6, "si vuelven, tambien")
        BlAction.load(dict(full, slots={}), received)
        check(count_action_keyframes(received) == 6,
              "un dato sin slots no borra nada")
    finally:
        purge(bpy)


def own_edits_undone(bpy):
    """Ctrl+Z in a Client: what was edited in it goes back to the Host's."""
    from types import SimpleNamespace
    from unittest import mock
    from multi_user import client_undo, handlers, live_sync
    from replication.constants import STATE_ACTIVE
    section("P5b-07b: Ctrl+Z deshace lo propio del Cliente")
    purge(bpy)
    data = bpy.data

    def select(*names):
        bpy.context.view_layer.update()
        for obj in bpy.context.view_layer.objects:
            obj.select_set(obj.name in names)
        bpy.context.view_layer.objects.active = (
            data.objects[names[0]] if names else None)

    def did(*names, reshaped=(), operator="OBJECT_OT_uno"):
        """An operator has finished, with this selected."""
        select(*names)
        client_undo.note_updates(SimpleNamespace(
            updates=[SimpleNamespace(id=mesh) for mesh in reshaped]))
        client_undo.note_operators([operator])

    def where(name):
        return [round(value, 3) for value in data.objects[name].location]

    def keys(name):
        animation = data.objects[name].animation_data
        action = animation.action if animation else None
        return [point.co.x for point in action.layers[0].strips[0]
                .channelbags[0].fcurves[0].keyframe_points] if action else []

    session = handlers.session
    real = session.repository
    try:
        scene = bpy.context.scene
        scene.frame_set(1)
        boxes = data.collections.new("cajas")
        scene.collection.children.link(boxes)
        for name in ("fija", "otra", "animada"):
            box = cube(bpy, name)
            scene.collection.objects.unlink(box)
            boxes.objects.link(box)
        parent = data.objects["animada"]
        for frame in (1, 10):
            parent.location.x = frame
            parent.keyframe_insert("location", frame=frame)
        cube(bpy, "hija").parent = parent
        posed = rig(bpy, "rig", "rig").pose.bones["hueso"]
        for frame in (1, 10):
            posed.location.y = frame
            posed.keyframe_insert("location", frame=frame)
        scene.frame_set(1)
        sent = Host().send(list(data.objects) + [boxes])
        purge(bpy)

        client = Client(sent)
        client.link_roots()
        scene.frame_set(1)
        cube(bpy, "de antes")
        client_undo.start()
        with mock.patch.multiple(session, _state=STATE_ACTIVE), \
                mock.patch.object(handlers.porcelain, "update_user_metadata"), \
                mock.patch.object(live_sync, "is_host", lambda: False):
            for name, x in (("fija", 2), ("otra", 3), ("fija", 4)):
                data.objects[name].location.x = x
                did(name)
            did("hija")
            client_undo.undo()
            check(where("fija") == [0, 0, 0] and where("otra") == [3, 0, 0],
                  "vuelve lo ultimo que se movio, y solo eso")
            client_undo.undo()
            check(where("otra") == [0, 0, 0], "y despues lo anterior")

            mesh = data.objects["fija"].data
            mesh.vertices[0].co.z = 9
            did("fija", reshaped=[mesh])
            client_undo.undo()
            check(data.objects["fija"].data.vertices[0].co.z == 0,
                  "vuelve una malla editada")

            data.objects["fija"].keyframe_insert("location", frame=3)
            did("fija")
            data.objects["animada"].keyframe_insert("location", frame=3)
            did("animada")
            client_undo.undo()
            check(keys("animada") == [1, 10] and keys("fija") == [3],
                  "se quita un keyframe de algo animado")
            client_undo.undo()
            check(keys("fija") == [], "y el primero de algo sin animar")

            data.objects["fija"].modifiers.new("Subdivision", "SUBSURF")
            did("fija")
            client_undo.undo()
            check(not data.objects["fija"].modifiers, "y un modificador")

            copy = data.objects["fija"].copy()
            scene.collection.objects.link(copy)
            copy.location.x = 5
            did(copy.name)
            copy.location.x = 6
            did(copy.name)
            did("de antes")
            client_undo.undo()
            check("fija.001" not in data.objects and "fija" in data.objects,
                  "se quita una copia, aunque despues se moviera")
            check("de antes" in data.objects,
                  "no lo que ya estaba antes de la sesion")

            data.objects.remove(data.objects["animada"])
            data.objects.remove(data.objects["fija"])
            did()
            did("otra")
            client_undo.undo()
            check({"fija", "animada"} <= set(data.collections["cajas"]
                                             .objects.keys()),
                  "lo borrado vuelve a su coleccion")
            check(keys("animada") == [1, 10] and data.objects["hija"].parent
                  == data.objects["animada"],
                  "con su animacion y sus hijos")

            bones = data.objects["rig"].pose.bones
            bones["otro hueso"].location.x = 2
            bones["hueso"].location.y = 7
            did("rig")
            client_undo.undo()
            check(tuple(bones["otro hueso"].location) == (0, 0, 0)
                  and bones["hueso"].location.y == 1,
                  "vuelve la pose, con o sin animacion")

            data.objects["otra"].location.x = 3
            did("otra")
            node = client.repository.graph.get(data.objects["otra"].uuid)
            known = node.data
            node.data = dict(known, transforms=dict(
                known["transforms"], matrix_basis=[
                    [1, 0, 0, 8], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]))
            client_undo.undo()
            check(where("otra") == [8, 0, 0],
                  "vuelve a lo ultimo que llego del Host")

            data.objects["fija"].location.x = 3
            did("fija")
            bpy.ops.object.mode_set(mode="EDIT")
            client_undo.undo()
            inside = where("fija")
            bpy.ops.object.mode_set(mode="OBJECT")
            client_undo.undo()
            check(inside == [3, 0, 0] and where("fija") == [0, 0, 0],
                  "en Edit Mode espera a salir")

            for x in (3, 4, 5):
                data.objects["fija"].location.x = x
                did("fija")
            with mock.patch.object(client_undo, "is_as_received",
                                   wraps=client_undo.is_as_received) as compared:
                client_undo.undo()
                client_undo.undo()
                check(where("fija") == [0, 0, 0] and compared.call_count == 1,
                      "varios cambios de lo mismo se comparan una vez")

            before = {obj.name: where(obj.name) for obj in data.objects}
            client_undo.undo()
            check(before == {obj.name: where(obj.name)
                             for obj in data.objects},
                  "sin nada propio que deshacer, no cambia nada")

            for playing in (False, True):
                with mock.patch.object(handlers, "finished_operators",
                                       lambda: ["uno"]), \
                        mock.patch.object(client_undo, "note_operators") as note:
                    if playing:
                        handlers.track_frame(
                            scene, bpy.context.view_layer.depsgraph)
                    else:
                        handlers.on_scene_update(scene)
                check(note.call_args == mock.call(["uno"]), "se recuerda cada operacion"
                      + (" al reproducir" if playing else ""))
    finally:
        client_undo.start()
        session.repository = real
        purge(bpy)


def keyframes_redrawn(bpy):
    """The keyframe editors of the Client follow every live update."""
    import queue
    from types import SimpleNamespace
    from unittest import mock
    from multi_user import live_sync
    section("P5b-07b: el Cliente dibuja cada dato en vivo")
    areas = [SimpleNamespace(type=kind, tag_redraw=mock.Mock()) for kind in (
        "DOPESHEET_EDITOR", "GRAPH_EDITOR", "PROPERTIES")]
    window = SimpleNamespace(screen=SimpleNamespace(areas=areas))
    fake = SimpleNamespace(context=SimpleNamespace(
        window_manager=SimpleNamespace(windows=[window])))
    engine = live_sync.LiveSyncEngine()
    engine.receiver = SimpleNamespace(inbox=queue.Queue())
    engine.receiver.inbox.put({
        "channel": live_sync.CHANNEL, "action": "hello",
        "version": "1.0.0", "format": live_sync.FORMAT})
    with mock.patch.object(live("overlay"), "bpy", fake), \
            mock.patch.object(engine.clients["object_transform"], "apply"):
        engine._drain_inbox()
        check(not any(area.tag_redraw.called for area in areas),
              "sin datos no se redibuja nada")
        engine.receiver.inbox.put({
            "channel": live_sync.CHANNEL, "kind": "object_transform",
            "action": "update", "object_uuid": "u", "frame": 1})
        engine._drain_inbox()
        check([area.tag_redraw.called for area in areas]
              == [True, True, False],
              "con cada dato, los editores de keyframes y solo ellos")


def scene_dragged(bpy):
    """A slider of the scene, as that of the frame range, is sent when it
    rests, and loading it does not refill the undo history of the Client."""
    from unittest import mock
    from multi_user import handlers, live_sync, utils
    from multi_user.bl_types.bl_collection import BlCollection
    from multi_user.bl_types.bl_scene import BlScene
    from replication.constants import STATE_ACTIVE
    section("P5b-07b: arrastrar el rango de fotogramas")
    purge(bpy)
    scene, clock, sent = bpy.context.scene, [100.0], []
    old, session = scene.uuid, handlers.session
    host = Host()

    def step(seconds):
        """The scene is edited after this time. Whether it is sent."""
        clock[0] += seconds
        del sent[:]
        bpy.context.view_layer.update()
        scene.frame_end += 1
        dragged = handlers.dragged_scenes([scene])
        if dragged:
            handlers.defer(dragged, True)
        return not dragged

    def timer(seconds):
        clock[0] += seconds
        del sent[:]
        handlers.publish_deferred()
        return sent == [[scene]]

    try:
        host.send([scene])
        with mock.patch.multiple(session, _state=STATE_ACTIVE,
                                 repository=host.repository), \
                mock.patch.object(live_sync, "is_host", lambda: True), \
                mock.patch.object(handlers, "publish", sent.append), \
                mock.patch.object(handlers, "publish_scene_graph"), \
                mock.patch.object(handlers, "_last_frame_change", 0.0), \
                mock.patch.object(handlers.time, "monotonic",
                                  lambda: clock[0]):
            handlers.forget_deferred()
            check(step(0) and step(0.5), "un cambio suelto se envia ya")
            check(not any(step(0.05) for _ in range(10)),
                  "los pasos de un arrastre no")
            check(not timer(0.1) and timer(0.15),
                  "al soltar se envia el ultimo")
            check(step(0.5) and not step(0.05), "otro arrastre")
            waited = [step(0.05) or timer(0) for _ in range(25)]
            check(waited.count(True) == 1,
                  "si no para, se envia una vez por segundo")
            scene.uuid, known = "", scene.uuid
            check(not handlers.dragged_scenes([scene]),
                  "una escena nueva no espera")
            scene.uuid = known
            mesh = bpy.data.meshes.new("malla")
            check(not handlers.dragged_scenes([mesh] * 3),
                  "ni lo que no es una escena")
            step(5), step(0.05)
            box = cube(bpy, "suelto")
            host.send([box])
            box.show_name = True
            handlers.report(box)
            clock[0] += handlers.FRAME_SETTLE_TIME
            with mock.patch.object(handlers, "send_edit") as send_edit:
                while handlers.publish_edits() == 0.0:
                    pass
            check(scene.uuid in handlers._deferred and send_edit.called,
                  "un objeto editado no espera por la escena")
            handlers.forget_deferred()

        data = host.repository.rdp.dump(scene, stamp_uuid=scene.uuid)
        box = bpy.data.collections.new("caja")
        with mock.patch.object(utils, "flush_history") as flush:
            BlScene.load(data, scene)
            BlCollection.load(BlCollection.dump(box), box)
        check(not flush.called and not hasattr(
            sys.modules[BlScene.__module__], "flush_history"),
            "cargarla no rellena el historial de deshacer")
    finally:
        handlers.forget_deferred()
        scene.uuid = old
        scene.frame_end = 250
        purge(bpy)


def poses_at_once(bpy):
    """What the Host sends arrives at once, and while the Client plays it is
    applied along with the next frame."""
    import queue
    import time
    from types import SimpleNamespace
    from unittest import mock
    from multi_user import handlers, live_sync
    from replication.constants import STATE_ACTIVE
    section("P5b-07c: cada pose llega y se aplica sin esperar")
    broadcaster = live_sync.LiveSyncBroadcaster(0)
    broadcaster.start()
    broadcaster.port = broadcaster._listener.getsockname()[1]
    receiver = live_sync.LiveSyncReceiver("127.0.0.1", broadcaster.port)
    receiver.start()
    try:
        end = time.monotonic() + 5
        while not broadcaster.client_count and time.monotonic() < end:
            time.sleep(0.01)
        waits = []
        for index in range(15):
            time.sleep(0.02)
            start = time.monotonic()
            broadcaster.broadcast({"index": index})
            try:
                message = receiver.inbox.get(timeout=2)
            except queue.Empty:
                break
            waits.append(time.monotonic() - start)
        check(len(waits) == 15 and message == {"index": 14},
              "llegan todas y en orden")
        check(len(waits) == 15 and sorted(waits)[7] < 0.03,
              f"sin esperar a la siguiente tanda: {sorted(waits)[7]:.3f} s")
    finally:
        start = time.monotonic()
        broadcaster.stop()
        stopped = time.monotonic() - start
        receiver.stop()
    check(stopped < 1, "y se detiene al momento")

    engine, clock = live_sync.LiveSyncEngine(), [100.0]
    engine.receiver = SimpleNamespace(inbox=queue.Queue())
    engine.receiver.inbox.put({
        "channel": live_sync.CHANNEL, "action": "hello",
        "version": "1.0.0", "format": live_sync.FORMAT})
    applied = []

    def put(count, uuid="u"):
        for index in range(count):
            engine.receiver.inbox.put({
                "channel": live_sync.CHANNEL, "kind": "object_transform",
                "action": "update", "object_uuid": uuid, "frame": index})

    def tick(seconds):
        """The timer runs after this time. The frames that it applies."""
        clock[0] += seconds
        applied.clear()
        engine._tick()
        return [message["frame"] for message in applied]

    playing = [True]
    with mock.patch.object(engine, "_sync_transport", lambda: True), \
            mock.patch.object(engine, "_runtime_settings", lambda:
                              SimpleNamespace(pose_live_sync=True)), \
            mock.patch.object(engine.clients["object_transform"], "apply", applied.append), \
            mock.patch.object(live_sync.time, "monotonic", lambda: clock[0]), \
            mock.patch.object(live_sync, "engine", engine), \
            mock.patch.object(live_sync, "is_host", lambda: False), \
            mock.patch.object(handlers, "is_playing", lambda: playing[0]), \
            mock.patch.multiple(handlers.session, _state=STATE_ACTIVE):
        put(1)
        check(tick(0) == [0], "sin reproducir se aplica al momento")
        put(3)
        applied.clear()
        handlers.apply_live(None)
        check([message["frame"] for message in applied] == [2],
              "al reproducir, antes del fotograma, y solo lo ultimo")
        put(1)
        check(tick(0.05) == [], "no entre dos fotogramas")
        check(tick(0.3) == [0], "si la reproduccion se detiene, tampoco espera")
        playing[0] = False
        put(1)
        applied.clear()
        handlers.apply_live(None)
        check(not applied, "un cambio de fotograma sin reproducir no lo adelanta")
        tick(0.3)
        put(2000)
        put(2000, "otro")
        check(tick(0.3) == [1999, 1999] and engine.receiver.inbox.empty(),
              "lo acumulado se aplica de una vez")


def temporary_curves_kept(bpy):
    """The temporary curves stay while something is selected in the Host: only
    their keyframe moves with its frame."""
    from unittest import mock
    from multi_user import live_sync
    section("P5b-07c: las curvas temporales se conservan")
    purge(bpy)
    scene = bpy.context.scene

    def curves(obj):
        animation = obj.animation_data
        action = animation.action if animation else None
        if not action or not action.layers:
            return {}
        return {(curve.data_path, curve.array_index):
                [(point.co.x, round(point.co.y, 4), point.handle_left_type)
                 for point in curve.keyframe_points]
                for curve in action.layers[0].strips[0].channelbags[0].fcurves}

    posed = rig(bpy, "rig", "rig")
    bone = posed.pose.bones["hueso"]
    for frame in (1, 10):
        bone.location.y = frame
        bone.keyframe_insert("location", frame=frame)
    still, moving = cube(bpy, "quieto"), cube(bpy, "animado")
    for frame in (1, 10):
        moving.location.x = frame
        moving.keyframe_insert("location", frame=frame)
    for obj in (posed, still, moving):
        obj.uuid = obj.name
    before = {obj.name: curves(obj) for obj in (posed, still, moving)}
    actions = set(bpy.data.actions)

    def message(obj, action, frame):
        data = {"channel": live_sync.CHANNEL, "action": action, "frame": frame,
                "location": (frame, 2, 3), "rotation_mode": "XYZ",
                "rotation": (0, 0, 0), "scale": (1, 1, 1)}
        if obj == posed:
            return dict(data, armature_uuid=obj.uuid, bone_name="hueso")
        return dict(data, object_uuid=obj.uuid)

    bone.rotation_mode = "XYZ"
    for obj in (posed, still, moving):
        applier = (live("pose").ClientPoseApplier() if obj == posed
                   else live("object_transform").ClientObjectApplier())
        applier._owners[obj.uuid] = obj
        with mock.patch.object(live("overlay"), "_new_fcurve",
                               wraps=live("overlay")._new_fcurve) as made:
            applier.apply(message(obj, "start", 3))
            applier.apply(message(obj, "update", 3))
            count = made.call_count
            action = obj.animation_data.action
            for frame in (4, 10, 5):
                applier.apply(message(obj, "update", frame))
            check(count and made.call_count == count
                  and obj.animation_data.action == action,
                  f"{obj.name}: al cambiar de fotograma no se crean otras")
        during = curves(obj)
        shown = [points for points in during.values()
                 if [point[0] for point in points if point[0] not in (1, 10)]
                 != [5]]
        check(during and not shown,
              f"{obj.name}: un solo keyframe temporal, en el fotograma del Host")
        scene.frame_set(5)
        check(applier.untouched() == {tuple(applier._edits)[0]},
              f"{obj.name}: esta donde dice el keyframe temporal")
        target = bone if obj == posed else obj
        target.location.x += 1
        check(applier.untouched() == set(),
              f"{obj.name}: se sabe si alguien lo movio en el Cliente")
        applier.apply(message(obj, "end", 5))
        check(curves(obj) == before[obj.name]
              and set(bpy.data.actions) == actions,
              f"{obj.name}: al deseleccionar no queda nada")

    applier = live("object_transform").ClientObjectApplier()
    applier._owners["quieto"] = still
    applier.apply(message(still, "start", 3))
    applier.apply(message(still, "update", 3))
    other = bpy.data.actions.new("otra")
    still.animation_data.action = other
    applier.apply(message(still, "update", 4))
    applier.apply(message(still, "end", 4))
    check(still.animation_data.action == other
          and set(bpy.data.actions) == actions | {other},
          "si el objeto cambia de Action, no queda nada en ninguna")
    scene.frame_set(1)
    purge(bpy)


def quick_undo(bpy):
    """Ctrl+Z in a Client reads a rig whole only if it may have been edited."""
    from unittest import mock
    from multi_user import client_undo, handlers, live_sync
    from replication.constants import STATE_ACTIVE
    section("P5b-07c: Ctrl+Z del Cliente sin leer el rig entero")
    purge(bpy)
    session, scene = handlers.session, bpy.context.scene
    real = session.repository
    try:
        rig(bpy, "rig", "rig")
        cube(bpy, "caja")
        sent = Host().send(list(bpy.data.objects))
        purge(bpy)
        client = Client(sent)
        client.link_roots()
        client_undo.start()
        bpy.context.view_layer.update()
        posed, box = bpy.data.objects["rig"], bpy.data.objects["caja"]
        bone = posed.pose.bones["hueso"]
        node = client.repository.graph[posed.uuid]

        def did(obj, *operators):
            for other in bpy.context.view_layer.objects:
                other.select_set(other == obj)
            bpy.context.view_layer.objects.active = obj
            client_undo.note_operators(operators)

        with mock.patch.multiple(session, _state=STATE_ACTIVE), \
                mock.patch.object(handlers.porcelain, "update_user_metadata"), \
                mock.patch.object(live_sync, "is_host", lambda: False), \
                mock.patch.object(
                    client_undo, "is_as_received",
                    wraps=client_undo.is_as_received) as compared:
            bone.location.x = 2
            did(posed, "TRANSFORM_OT_translate")
            client_undo.undo()
            check(bone.location.x == 0 and not compared.called,
                  "mover un hueso se deshace sin comparar el rig")
            box.location.x = 2
            did(box, "TRANSFORM_OT_translate")
            client_undo.undo()
            check(box.location.x == 0 and not compared.called,
                  "y mover un objeto, tampoco")

            box.keyframe_insert("location", frame=1)
            did(box, "ANIM_OT_keyframe_insert")
            client_undo.undo()
            check(not (box.animation_data and box.animation_data.action),
                  "el primer keyframe de un objeto se quita")

            bone.constraints.new("COPY_LOCATION")
            did(posed, "TRANSFORM_OT_translate", "POSE_OT_constraint_add")
            client_undo.undo()
            check(not bone.constraints and compared.called,
                  "otra operacion si se compara entera")

            client_undo.note_operators([])
            handlers.resolve_deps_graph(None)
            handlers.undo_own_edit()
            handlers.find_own_edits(bpy.context.view_layer.depsgraph)
            check(not client_undo._steps, "un Ctrl+Z no cuenta como un cambio")

            # Something that Blender never keeps as it was sent
            known = node.data
            node.data = dict(known, color=[2, 2, 2, "nunca"])
            with mock.patch.object(client_undo, "load") as load:
                for _ in range(2):
                    did(posed, "OBJECT_OT_uno")
                    client_undo.undo()
                check(load.call_count == 1,
                      "lo que Blender corrige se carga una sola vez")
                posed.show_name = True
                did(posed, "OBJECT_OT_uno")
                client_undo.undo()
                check(load.call_count == 2, "y despues se ve si cambia")
            node.data = known
            posed.show_name = False

            applier = live_sync.engine.clients["pose"]
            applier._edits[posed.uuid, "hueso"] = edit = live("overlay").Overlay(
                (posed.uuid, "hueso"), posed, "hueso", 1)
            bone.location.x = 3
            box.location.x = 4
            did(box, "TRANSFORM_OT_translate")
            did(posed, "TRANSFORM_OT_translate")
            with mock.patch.object(applier, "untouched",
                                   lambda: {(posed.uuid, "hueso")}):
                client_undo.note_live()
            client_undo.undo()
            check(edit and box.location.x == 0,
                  "lo que mueve el Host en vivo no gasta un Ctrl+Z")
            applier._edits.clear()
    finally:
        client_undo.start()
        session.repository = real
        scene.frame_set(1)
        purge(bpy)


def main():
    workdir = bootstrap()
    import bpy
    import addon_utils
    addon_utils.enable(PACKAGE_NAME, default_set=True, persistent=True)

    for test in (modifier_values, old_groups, modifier_edits, nested_groups,
                 panels, item_lists, missing_pieces, animated_groups, parents,
                 parent_order, drivers, late_drivers, paths, files,
                 missing_files, strips, scenes, scenes_in_session,
                 rigs_elsewhere, boneless, undone_copy, package,
                 played_edits, entering, selection_after_undo, apply_delay,
                 undo_in_client, all_keys_deleted, own_edits_undone,
                 keyframes_redrawn, scene_dragged, poses_at_once,
                 temporary_curves_kept, quick_undo):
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
