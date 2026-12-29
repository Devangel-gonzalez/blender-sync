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


import bpy
import logging
import re
from functools import lru_cache

from deepdiff import Delta

from .dump_anything import Loader, Dumper
from .node_sockets import (dump_interface, dump_item_lists, load_interface,
                           load_item_lists, load_menu_defaults)
from .unchanged import STAMPS, changes, holds
from replication.protocol import ReplicatedDatablock

from .bl_datablock import (get_datablock_from_uuid, load_first,
                           resolve_datablock_from_uuid)
from .bl_action import (
    dump_animation_data,
    load_animation_data,
    resolve_animation_dependencies,
)

NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
IGNORED_SOCKETS = [
    "NodeSocketGeometry",
    "NodeSocketShader",
    "CUSTOM",
    "NodeSocketVirtual",
]

# What a node can use that is sent by itself. Objects and collections would make
# circular dependencies.
USED_TYPES = (bpy.types.Image, bpy.types.Material, bpy.types.NodeTree,
              bpy.types.Sound, bpy.types.Texture, bpy.types.VectorFont)


def load_node(node_data: dict, node_tree: bpy.types.ShaderNodeTree):
    """ Load a node into a node_tree from a dict

        :arg node_data: dumped node data
        :type node_data: dict
        :arg node_tree: target node_tree
        :type node_tree: bpy.types.NodeTree
    """
    loader = Loader()
    target_node = node_tree.nodes.new(type=node_data["bl_idname"])
    target_node.select = False
    # 'inputs'/'outputs' are loaded separately by load_node_io() (it maps
    # dumped values onto the node's existing sockets by index). Letting the
    # generic loader touch them too makes it try to resize target_node.inputs
    # /outputs to match, which built-in node types reject with "Unable to
    # remove sockets from built-in node".
    loader.exclude_filter = ["inputs", "outputs", "image_user"]
    loader.load(target_node, node_data)
    image_uuid = node_data.get('image_uuid', None)
    node_tree_uuid = node_data.get('node_tree_uuid', None)

    if image_uuid and not target_node.image:
        image = resolve_datablock_from_uuid(image_uuid, bpy.data.images)
        if image is None:
            logging.error(f"Fail to find material image from uuid {image_uuid}")
        else:
            target_node.image = image

    # DD-44: restaurar image_user con guarda por campo/versión.
    iu_data = node_data.get('image_user')
    if iu_data and hasattr(target_node, 'image_user'):
        for k, v in iu_data.items():
            if hasattr(target_node.image_user, k):
                setattr(target_node.image_user, k, v)

    if node_tree_uuid:
        load_first(node_tree_uuid)
        target_node.node_tree = get_datablock_from_uuid(node_tree_uuid, None)

    load_item_lists(target_node, node_data.get('item_lists', {}))


def value_sockets(sockets) -> list:
    return [socket for socket in sockets if hasattr(socket, 'default_value')]


def dump_socket_value(socket):
    value = socket.default_value
    if isinstance(value, bpy.types.ID):
        return value.uuid
    dumper = Dumper()
    dumper.depth = 2
    dumper.include_filter = ["default_value"]
    return dumper.dump(value)


def load_socket_values(sockets, values: list, node_name: str):
    sockets = value_sockets(sockets)
    if len(sockets) != len(values):
        # The group of the node may arrive later: this tree is loaded again.
        logging.info(
            f"Node {node_name}: {len(values)} values for {len(sockets)} "
            f"sockets")
    for socket, value in zip(sockets, values):
        if socket.bl_rna.properties['default_value'].type == 'POINTER':
            value = get_datablock_from_uuid(value, None)
        elif value == '' and socket.type == 'MENU':
            # Linked to a menu that has no entries.
            continue
        try:
            socket.default_value = value
        except Exception as e:
            logging.warning(
                f"Node {node_name} socket {socket.name} parameter not "
                f"supported, skipping ({e})")


def load_node_io(nodes_data: dict, node_tree: bpy.types.ShaderNodeTree):
    for target_node in node_tree.nodes:
        node_data = nodes_data[target_node.name]
        if node_data.get('inputs'):
            load_socket_values(
                target_node.inputs, node_data['inputs'], target_node.name)
        if node_data.get('outputs'):
            load_socket_values(
                target_node.outputs, node_data['outputs'], target_node.name)


def dump_node(node: bpy.types.ShaderNode) -> dict:
    """ Dump a single node to a dict

        :arg node: target node
        :type node: bpy.types.Node
        :retrun: dict
    """

    node_dumper = Dumper()
    node_dumper.depth = 1
    node_dumper.exclude_filter = [
        "dimensions",
        "show_expanded",
        "name_full",
        "select",
        "bl_label",
        "bl_height_min",
        "bl_height_max",
        "bl_height_default",
        "bl_width_min",
        "bl_width_max",
        "type",
        "bl_icon",
        "bl_width_default",
        "bl_static_type",
        "show_tetxure",
        "is_active_output",
        "hide",
        "show_options",
        "show_preview",
        "show_texture",
        "outputs",
        "width_hidden"
    ]

    dumped_node = node_dumper.dump(node)

    # DD-44: los ajustes de animación de la imagen viven en image_user
    # (ImageUser), no en Image. Sin transporte explícito el receptor queda
    # con los defaults (100/1/0, cíclico/auto off) y el vídeo no se reproduce.
    if node.type == 'TEX_IMAGE' and hasattr(node, 'image_user'):
        iu_dumper = Dumper()
        iu_dumper.depth = 1
        iu_dumper.include_filter = [
            k for k in ('frame_duration', 'frame_start', 'frame_offset',
                        'use_cyclic', 'use_auto_refresh', 'use_deinterlace',
                        'use_field_order')
            if hasattr(node.image_user, k)]
        dumped_node['image_user'] = iu_dumper.dump(node.image_user)

    if node.parent:
        dumped_node['parent'] = node.parent.name

    dump_io_needed = (node.type not in ['REROUTE', 'OUTPUT_MATERIAL'])

    if dump_io_needed:
        for side in ('inputs', 'outputs'):
            if hasattr(node, side):
                dumped_node[side] = [
                    dump_socket_value(socket)
                    for socket in value_sockets(getattr(node, side))]

    if hasattr(node, 'color_ramp'):
        ramp_dumper = Dumper()
        ramp_dumper.depth = 4
        ramp_dumper.include_filter = [
            'elements',
            'alpha',
            'color',
            'position',
            'interpolation',
            'hue_interpolation',
            'color_mode'
        ]
        dumped_node['color_ramp'] = ramp_dumper.dump(node.color_ramp)
    if hasattr(node, 'mapping'):
        curve_dumper = Dumper()
        curve_dumper.depth = 5
        curve_dumper.include_filter = [
            'curves',
            'points',
            'location'
        ]
        dumped_node['mapping'] = curve_dumper.dump(node.mapping)
    if hasattr(node, 'image') and getattr(node, 'image'):
        dumped_node['image_uuid'] = node.image.uuid
    if hasattr(node, 'node_tree') and getattr(node, 'node_tree'):
        dumped_node['node_tree_uuid'] = node.node_tree.uuid

    if getattr(node, 'paired_output', None):
        dumped_node['paired_output'] = node.paired_output.name

    lists = dump_item_lists(node)
    if lists:
        dumped_node['item_lists'] = lists
    return dumped_node


def load_links(links_data, node_tree):
    """ Load node_tree links from a list

        :arg links_data: dumped node links
        :type links_data: list
        :arg node_tree: node links collection
        :type node_tree: bpy.types.NodeTree
    """

    for link in links_data:
        try:
            input_socket = node_tree.nodes[link['to_node']].inputs[int(link['to_socket'])]
            output_socket = node_tree.nodes[link['from_node']].outputs[int(link['from_socket'])]
        except (IndexError, KeyError):
            # The group that gives the socket may arrive later, and then this
            # tree is loaded again.
            logging.warning(
                f"Node tree '{node_tree.name}': no link from "
                f"{link['from_node']}, output {link['from_socket']}, to "
                f"{link['to_node']}, input {link['to_socket']}: a socket is "
                f"missing")
            continue
        node_tree.links.new(input_socket, output_socket)


def dump_links(links):
    """ Dump node_tree links collection to a list

        :arg links: node links collection
        :type links: bpy.types.NodeLinks
        :retrun: list
    """

    links_data = []

    for link in links:
        to_socket = NODE_SOCKET_INDEX.search(
            link.to_socket.path_from_id()).group(1)
        from_socket = NODE_SOCKET_INDEX.search(
            link.from_socket.path_from_id()).group(1)
        links_data.append({
            'to_node': link.to_node.name,
            'to_socket': to_socket,
            'from_node': link.from_node.name,
            'from_socket': from_socket,
        })

    return links_data


def dump_node_tree(node_tree: bpy.types.ShaderNodeTree) -> dict:
    """ Dump a shader node_tree to a dict including links and nodes

        :arg node_tree: dumped shader node tree
        :type node_tree: bpy.types.ShaderNodeTree`
        :return: dict
    """
    node_tree_data = {
        'nodes': {node.name: dump_node(node) for node in node_tree.nodes},
        'links': dump_links(node_tree.links),
        'name': node_tree.name,
        'type': type(node_tree).__name__
    }

    node_tree_data['interface'] = dump_interface(node_tree)
    dump_active_nodes(node_tree, node_tree_data)

    return node_tree_data


def dump_active_nodes(node_tree: bpy.types.NodeTree, node_tree_data: dict):
    """Record the active node and the node whose texture Solid shows (DD-42).

    They differ when the last node clicked is not a texture: Solid keeps the
    texture that was active before.
    """
    active = node_tree.nodes.active
    node_tree_data['active_node'] = active.name if active else None
    node_tree_data['active_texture'] = next(
        (node.name for node in node_tree.nodes if node.show_texture), None)


def load_active_nodes(node_tree_data: dict, node_tree: bpy.types.NodeTree):
    if 'active_node' not in node_tree_data:
        return
    nodes = node_tree.nodes
    active_name = node_tree_data['active_node']
    active = nodes.get(active_name) if active_name else None
    if active_name and active is None:
        active = next(
            (node for node in nodes if getattr(node, 'is_active_output', False)),
            None)
    if nodes.active != active:
        nodes.active = active

    # Activating a texture node also makes it the one Solid shows, so this
    # goes after.
    texture_name = node_tree_data['active_texture']
    for node in nodes:
        if node.show_texture != (node.name == texture_name):
            node.show_texture = node.name == texture_name


def clear_nodes(node_tree: bpy.types.NodeTree):
    """With a node, Blender removes its animation, also from the Action. The
    Action is another datablock and is not loaded after this, so it is kept."""
    data = node_tree.animation_data
    action = data.action if data else None
    if action:
        slot = data.action_slot
        data.action = None
    node_tree.nodes.clear()
    if action:
        data.action = action
        data.action_slot = slot


def load_node_tree(node_tree_data: dict, target_node_tree: bpy.types.ShaderNodeTree) -> dict:
    """Load a shader node_tree from dumped data

        :arg node_tree_data: dumped node data
        :type node_tree_data: dict
        :arg target_node_tree: target node_tree
        :type target_node_tree: bpy.types.NodeTree
    """
    if not target_node_tree.is_property_readonly('name'):
        target_node_tree.name = node_tree_data['name']

    # Rebuilding the nodes makes Blender compile the shader again. The name of
    # an embedded tree is read-only and depends on the interface language.
    if holds(
            lambda: {**dump_node_tree(target_node_tree),
                     'name': node_tree_data['name']},
            node_tree_data,
            ('active_node', 'active_texture', 'animation_data', *STAMPS)):
        load_active_nodes(node_tree_data, target_node_tree)
        return

    # TODO: load only required nodes
    clear_nodes(target_node_tree)

    if 'interface' in node_tree_data:
        load_interface(target_node_tree, node_tree_data['interface'])

    # Load nodes
    for name, node_data in node_tree_data["nodes"].items():
        try:
            load_node(node_data, target_node_tree)
        except RuntimeError as e:
            # A type of node that this version of Blender does not have.
            logging.error(f"Node tree '{target_node_tree.name}': "
                          f"no node '{name}' ({e})")

    for node_id, node_data in node_tree_data["nodes"].items():
        target_node = target_node_tree.nodes.get(node_id, None)
        if target_node is None:
            continue
        elif 'parent' in node_data:
            target_node.parent =  target_node_tree.nodes[node_data['parent']]
        else:
            target_node.parent = None

    # Load the zones: repeat, simulation, for each element and closure
    for name, node_data in node_tree_data["nodes"].items():
        zone_input = target_node_tree.nodes.get(name)
        zone_output = target_node_tree.nodes.get(
            node_data.get('paired_output', ''))
        if zone_input and zone_output:
            zone_input.pair_with_output(zone_output)

    # TODO: load only required nodes links
    # Load nodes links
    target_node_tree.links.clear()

    load_links(node_tree_data["links"], target_node_tree)

    load_node_io(node_tree_data["nodes"], target_node_tree)

    if 'interface' in node_tree_data:
        load_menu_defaults(target_node_tree, node_tree_data['interface'])

    load_active_nodes(node_tree_data, target_node_tree)


@lru_cache(maxsize=None)
def used_properties(node_type) -> tuple:
    """The properties of a type of node that may use something of USED_TYPES."""
    used = {kind.bl_rna.identifier for kind in USED_TYPES}
    return tuple(
        prop.identifier for prop in node_type.bl_rna.properties
        if prop.type == 'POINTER' and prop.fixed_type.identifier in used)


def get_node_tree_dependencies(node_tree: bpy.types.NodeTree) -> list:
    deps = []
    for node in node_tree.nodes:
        values = [getattr(node, name) for name in used_properties(type(node))]
        values.extend(
            getattr(socket, 'default_value', None) for socket in node.inputs
            if socket.type in {'IMAGE', 'MATERIAL', 'TEXTURE', 'FONT', 'SOUND'})
        deps.extend(value for value in values if isinstance(value, USED_TYPES))
    return deps


def dump_materials_slots(materials: bpy.types.bpy_prop_collection) -> list:
    """ Dump material slots collection

        :arg materials: material slots collection to dump
        :type materials: bpy.types.bpy_prop_collection
        :return: list of tuples (mat_uuid, mat_name)
    """
    return [(m.uuid, m.name) for m in materials if m]


def load_materials_slots(src_materials: list, dst_materials: bpy.types.bpy_prop_collection):
    """ Load material slots

        :arg src_materials: dumped material collection (ex: object.materials)
        :type src_materials: list of tuples (uuid, name)
        :arg dst_materials: target material collection pointer
        :type dst_materials: bpy.types.bpy_prop_collection
    """
    # MATERIAL SLOTS
    dst_materials.clear()

    for mat_uuid, mat_name in src_materials:
        mat_ref = None
        if mat_uuid:
            mat_ref = get_datablock_from_uuid(mat_uuid, None)
        else:
            mat_ref = bpy.data.materials[mat_name]
        dst_materials.append(mat_ref)


class BlMaterial(ReplicatedDatablock):
    use_delta = True

    bl_id = "materials"
    bl_class = bpy.types.Material
    bl_icon = 'MATERIAL_DATA'
    bl_reload_parent = False
    bl_reload_child = True

    @staticmethod
    def construct(data: dict) -> object:
        return bpy.data.materials.new(data["name"])

    @staticmethod
    def load(data: dict, datablock: object):

        is_grease_pencil = data.get('is_grease_pencil')
        use_nodes = data.get('use_nodes')

        # 'node_tree' is loaded manually below via load_node_tree() (it owns
        # the nodes/links/interface structure); letting the generic loader
        # touch it too makes it try to recurse into node_tree.nodes/interface
        # generically, which fails on built-in node/socket types.
        loader = Loader()
        loader.exclude_filter = ["node_tree"]
        loader.load(datablock, data)

        if is_grease_pencil:
            if not datablock.is_grease_pencil:
                bpy.data.materials.create_gpencil_data(datablock)
            loader.load(datablock.grease_pencil, data['grease_pencil'])
        elif use_nodes:
            if datablock.node_tree is None:
                datablock.use_nodes = True

            load_node_tree(data['node_tree'], datablock.node_tree)
            load_animation_data(data.get('nodes_animation_data'), datablock.node_tree)
        load_animation_data(data.get('animation_data'), datablock)

    @staticmethod
    def dump(datablock: object) -> dict:
        mat_dumper = Dumper()
        mat_dumper.depth = 2
        mat_dumper.include_filter = [
            'name',
            'blend_method',
            'shadow_method',
            'alpha_threshold',
            'show_transparent_back',
            'use_backface_culling',
            'use_screen_refraction',
            'use_sss_translucency',
            'refraction_depth',
            'preview_render_type',
            'use_preview_world',
            'pass_index',
            'use_nodes',
            'diffuse_color',
            'specular_color',
            'roughness',
            'specular_intensity',
            'metallic',
            'line_color',
            'line_priority',
            'is_grease_pencil'
        ]
        data = mat_dumper.dump(datablock)

        if datablock.is_grease_pencil:
            gp_mat_dumper = Dumper()
            gp_mat_dumper.depth = 3

            gp_mat_dumper.include_filter = [
                'color',
                'fill_color',
                'mix_color',
                'mix_factor',
                'mix_stroke_factor',
                # 'texture_angle',
                # 'texture_scale',
                # 'texture_offset',
                'pixel_size',
                'hide',
                'lock',
                'ghost',
                # 'texture_clamp',
                'flip',
                'use_overlap_strokes',
                'show_stroke',
                'show_fill',
                'alignment_mode',
                'pass_index',
                'mode',
                'stroke_style',
                # 'stroke_image',
                'fill_style',
                'gradient_type',
                # 'fill_image',
                'use_stroke_holdout',
                'use_overlap_strokes',
                'use_fill_holdout',
            ]
            data['grease_pencil'] = gp_mat_dumper.dump(datablock.grease_pencil)
        elif datablock.use_nodes:
            data['node_tree'] = dump_node_tree(datablock.node_tree)
            data['nodes_animation_data'] = dump_animation_data(datablock.node_tree)

        data['animation_data'] = dump_animation_data(datablock)

        return data

    @staticmethod
    def compute_delta(last_data: dict, current_data: dict) -> Delta:
        return changes(last_data, current_data)

    @staticmethod
    def resolve(data: dict) -> object:
        uuid = data.get('uuid')
        return resolve_datablock_from_uuid(uuid, bpy.data.materials)

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        deps = []

        if datablock.use_nodes and datablock.node_tree:
            deps.extend(get_node_tree_dependencies(datablock.node_tree))
            deps.extend(resolve_animation_dependencies(datablock.node_tree))
        deps.extend(resolve_animation_dependencies(datablock))

        return deps


_type = bpy.types.Material
_class = BlMaterial
