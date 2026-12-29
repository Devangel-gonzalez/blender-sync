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

from replication.constants import UP
from replication.interface import session
from replication.protocol import ReplicatedDatablock
from .bl_material import (dump_node_tree,
                          load_node_tree,
                          get_node_tree_dependencies)
from .bl_datablock import resolve_datablock_from_uuid
from .bl_action import (dump_animation_data, load_animation_data,
                        resolve_animation_dependencies)
from .bl_object import load_geometry_nodes_inputs
from .node_sockets import holds_interface, with_host_sockets


def reload_users(uuid: str):
    """Load again what uses a node group whose sockets changed: it may have lost
    links and values, or have been loaded before the group."""
    repository = session.repository
    if repository is None:
        return
    for user in repository.graph.get_parents(uuid):
        if user.state == UP and user.instance is not None:
            if isinstance(user.instance, bpy.types.Object):
                load_geometry_nodes_inputs(user.data, user.instance)
            else:
                repository.rdp.load(user.data, user.instance)


class BlNodeGroup(ReplicatedDatablock):
    use_delta = True

    bl_id = "node_groups"
    bl_class = bpy.types.NodeTree
    bl_icon = 'NODETREE'
    bl_reload_parent = False

    @staticmethod
    def construct(data: dict) -> object:
        return with_host_sockets(
            bpy.data.node_groups.new(data["name"], data["type"]),
            data["interface"])

    @staticmethod
    def load(data: dict, datablock: object):
        interface = data['interface']
        changed = not holds_interface(datablock, interface)
        group = with_host_sockets(datablock, interface)
        if group is not datablock and session.repository:
            node = session.repository.graph.get(group.uuid)
            if node is not None:
                node.instance = group
        load_node_tree(data, group)
        load_animation_data(data.get('animation_data'), group)
        if changed:
            reload_users(group.uuid)

    @staticmethod
    def dump(datablock: object) -> dict:
        data = dump_node_tree(datablock)
        data['animation_data'] = dump_animation_data(datablock)
        return data

    @staticmethod
    def resolve(data: dict) -> object:
        uuid = data.get('uuid')
        return resolve_datablock_from_uuid(uuid, bpy.data.node_groups)

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        deps = []
        deps.extend(get_node_tree_dependencies(datablock))
        deps.extend(resolve_animation_dependencies(datablock))
        return deps


_type = [bpy.types.ShaderNodeTree, bpy.types.GeometryNodeTree]
_class = BlNodeGroup
