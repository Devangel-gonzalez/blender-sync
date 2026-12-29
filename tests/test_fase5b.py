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

Look for the final `RESULT: PASS` line.
"""

import itertools
import pickle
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
                 "images", "collections", "lights", "cameras"):
        collection = getattr(bpy.data, name)
        for datablock in list(collection):
            collection.remove(datablock)


ORDERS = ("", ", al reves", ", de uno en uno")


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
        self.link_objects()

    def link_objects(self):
        import bpy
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
        from replication import adoption
        from replication.constants import FETCHED
        news = [uuid for uuid in sent if self.last.get(uuid) != sent[uuid]]
        if order != ORDERS[0]:
            news.reverse()
        if order == ORDERS[2]:
            first = [uuid for uuid in adoption.topological_order(
                news, lambda uuid: [
                    other for other in sent[uuid][1] if other in news])
                if uuid not in self.last]
            news = first + [uuid for uuid in news if uuid not in first]
        else:
            self.fetch(sent)
        for uuid in news:
            if order == ORDERS[2]:
                self.fetch({uuid: sent[uuid]})
            if self.repository.graph.get(uuid).state == FETCHED:
                self.apply(uuid)
        self.link_objects()


def journey(bpy, label, build, edits, describe):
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


def main():
    workdir = bootstrap()
    import bpy
    import addon_utils
    addon_utils.enable(PACKAGE_NAME, default_set=True, persistent=True)

    for test in (modifier_values, old_groups, modifier_edits, nested_groups,
                 panels, item_lists, missing_pieces, animated_groups):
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
