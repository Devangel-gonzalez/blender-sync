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


"""What gives a node group and its nodes their sockets.

A node group shows sockets and panels to what uses it (M-12, M-20, M-30). Links,
animation, drivers and modifiers hold on to the identifier of a socket, which
Blender picks and nobody can write: `Socket_N`, with a number that only grows,
or `Input_N` and `Output_N` in the groups made before Blender 4.0. The Client
needs the ones of the Host, or an animated input would not move there.

Some nodes also have a list of items, each with its own sockets (M-31).
"""

import logging
import os
import re
import tempfile

import bpy

from .unchanged import same

# Set first, because the other settings of a socket depend on them.
FIRST = ('socket_type', 'dimensions', 'subtype', 'min_value', 'max_value')
SKIPPED = ('name', 'default_value', 'select', 'bl_socket_idname')
NUMBERED = re.compile(r'(Socket|Panel)_(\d+)')
# A string of its own in a .blend: the header of the block, with its length,
# and the identifier.
STORED = re.compile(
    rb'(DATA\0{4}.{8}).\0{7}(\x01\0{7})(Socket_\d+)\0', re.DOTALL)


def item_id(item) -> str:
    return (item.identifier if item.item_type == 'SOCKET'
            else f'Panel_{item.persistent_uid}')


def _number(key: str) -> int:
    """The number that Blender gave to the item, or -1 if it cannot give it
    to another one."""
    match = NUMBERED.fullmatch(key)
    return int(match.group(2)) if match else -1


def _find(interface, key: str):
    return next((item for item in interface.items_tree
                 if item_id(item) == key), None)


def _settings(item) -> list:
    names = [
        prop.identifier for prop in item.bl_rna.properties
        if prop.type in {'STRING', 'ENUM', 'INT', 'FLOAT', 'BOOLEAN'}
        and not prop.is_readonly and prop.identifier not in SKIPPED]
    return sorted(names, key=lambda name: (
        FIRST.index(name) if name in FIRST else len(FIRST)))


def dump_interface(node_tree: bpy.types.NodeTree) -> list:
    dumped = []
    for item in node_tree.interface.items_tree:
        data = {
            'id': item_id(item),
            'item_type': item.item_type,
            'name': item.name,
            # The root is a panel too, with no place of its own.
            'parent': item.parent.index if item.parent.index != -1 else None,
        }
        if item.item_type == 'SOCKET':
            data['in_out'] = item.in_out
        for name in _settings(item):
            data[name] = getattr(item, name)
        default = getattr(item, 'default_value', None)
        if default is not None and not isinstance(default, bpy.types.ID):
            data['default'] = (
                default if isinstance(default, (bool, int, float, str))
                else list(default))
        dumped.append(data)
    return dumped


def _new_item(interface, data: dict):
    """Create an item with the Host's identifier. None if its number has gone
    by already."""
    while True:
        if data['item_type'] == 'PANEL':
            item = interface.new_panel(data['name'])
        else:
            item = interface.new_socket(
                data['name'], in_out=data['in_out'],
                socket_type=data['socket_type'])
        if item_id(item) == data['id']:
            return item
        late = _number(item_id(item)) > _number(data['id'])
        if late and data['item_type'] == 'PANEL':
            # Nothing holds on to the identifier of a panel.
            return item
        interface.remove(item)
        if late:
            return None


def with_host_sockets(node_tree: bpy.types.NodeTree,
                      sockets_data: list) -> bpy.types.NodeTree:
    """Give a group the sockets of the Host that it lacks.

    Returns the group to load, which is another one, already in the place of
    the first, if Blender could not create one of those sockets in it: the group
    comes from Blender 3, or the Host brought a socket back with an undo.
    """
    present = {item_id(item) for item in node_tree.interface.items_tree}
    missing = [data for data in sockets_data if data['id'] not in present
               and data['item_type'] == 'SOCKET']
    for data in sorted(missing, key=lambda data: _number(data['id'])):
        if _new_item(node_tree.interface, data) is None:
            break
    else:
        return node_tree

    try:
        fresh = _exact_group(node_tree.bl_idname, sockets_data)
    except Exception as e:
        logging.warning(
            f"Node group '{node_tree.name}': the inputs do not get the "
            f"identifiers of the Host, so their animation is lost ({e!r})")
        return node_tree
    fresh.uuid = node_tree.uuid
    name = node_tree.name
    node_tree.user_remap(fresh)
    bpy.data.node_groups.remove(node_tree)
    fresh.name = name
    return fresh


def _exact_group(tree_type: str, sockets_data: list) -> bpy.types.NodeTree:
    """A new group with the identifiers of the Host, whatever they are.

    Blender only reads an identifier from a file, so the group goes through a
    temporary one, where the identifiers are replaced.
    """
    sockets = [d for d in sockets_data if d['item_type'] == 'SOCKET']
    panels = {_number(d['id']): d for d in sockets_data
              if d['item_type'] == 'PANEL'}
    last = max((_number(d['id']) for d in sockets_data), default=-1)
    pending, new_ids = sockets[:], {}

    draft = bpy.data.node_groups.new('TL_node_group', tree_type)
    handle, path = tempfile.mkstemp('.blend', dir=bpy.app.tempdir or None)
    os.close(handle)
    try:
        interface = draft.interface
        # Up to the last number, so that Blender does not repeat any later.
        number = 0
        while pending or number <= last:
            if number not in panels and pending:
                data = pending.pop(0)
                item = interface.new_socket(
                    '', in_out=data['in_out'], socket_type=data['socket_type'])
                new_ids[item_id(item).encode()] = data['id'].encode()
            else:
                item = interface.new_panel('')
                if number not in panels:
                    interface.remove(item)
            number += 1

        bpy.data.libraries.write(path, {draft})
        with open(path, 'rb') as file:
            content = file.read()

        def replace(match):
            new_id = new_ids.pop(match.group(3)) + b'\0'
            return (match.group(1) + len(new_id).to_bytes(8, 'little')
                    + match.group(2) + new_id)
        content = STORED.sub(replace, content)
        if new_ids:
            raise ValueError("unknown .blend layout")
        with open(path, 'wb') as file:
            file.write(content)

        libraries = set(bpy.data.libraries)
        with bpy.data.libraries.load(path) as (_, target):
            target.node_groups = [draft.name]
        for library in set(bpy.data.libraries) - libraries:
            bpy.data.libraries.remove(library)
        fresh = target.node_groups[0]
    finally:
        bpy.data.node_groups.remove(draft)
        os.remove(path)
    got = {item_id(item) for item in fresh.interface.items_tree}
    if not got.issuperset(data['id'] for data in sockets):
        bpy.data.node_groups.remove(fresh)
        raise ValueError("identifiers not found in the loaded group")
    return fresh


def _comparable(items_data: list) -> list:
    """Nothing holds on to the identifier of a panel, so it can be another."""
    return [{**data, 'id': None} if data['item_type'] == 'PANEL' else data
            for data in items_data]


def _set(item, name: str, value):
    if getattr(item, name) == value:
        return
    try:
        setattr(item, name, value)
    except (AttributeError, TypeError, ValueError) as e:
        logging.warning(f"Socket '{item.name}': {name} skipped ({e})")


def holds_interface(node_tree: bpy.types.NodeTree, items_data: list) -> bool:
    return same(_comparable(dump_interface(node_tree)), _comparable(items_data))


def load_interface(node_tree: bpy.types.NodeTree, items_data: list):
    """Give a node tree the sockets and panels of the Host.

    What remains is never removed, to keep what holds on to it.
    """
    if holds_interface(node_tree, items_data):
        return

    interface = node_tree.interface
    wanted = {data['id'] for data in items_data}
    for key in [item_id(item) for item in interface.items_tree]:
        if key not in wanted:
            interface.remove(_find(interface, key), move_content_to_parent=True)

    # Host identifier -> the one here, if Blender could not give the same.
    keys = {}
    present = {item_id(item) for item in interface.items_tree}
    for data in sorted(items_data, key=lambda data: _number(data['id'])):
        if data['id'] not in present:
            item = _new_item(interface, data) or interface.new_socket(
                data['name'], in_out=data['in_out'],
                socket_type=data['socket_type'])
            keys[data['id']] = item_id(item)

    def find(data):
        return _find(interface, keys.get(data['id'], data['id']))

    def move(data, place):
        parent = (interface.items_tree[0].parent if data['parent'] is None
                  else find(items_data[data['parent']]))
        interface.move_to_parent(find(data), parent, place)

    # Each one in its panel first: Blender keeps sockets above panels, and one
    # that still has to leave would shift the places.
    for data in items_data:
        move(data, len(items_data))
    places = {}
    for data in items_data:
        place = places[data['parent']] = places.get(data['parent'], -1) + 1
        move(data, place)

    for data in items_data:
        if data['item_type'] == 'SOCKET':
            _set(find(data), 'socket_type', data['socket_type'])
        # Another type of socket is another type of item.
        item = find(data)
        _set(item, 'name', data['name'])
        for name in _settings(item):
            if name in data:
                _set(item, name, data[name])
        if 'default' in data and data['socket_type'] != 'NodeSocketMenu':
            _set_default(item, data)


def _set_default(item, data: dict):
    default = getattr(item, 'default_value', None)
    if default is None:
        return
    current = (default if isinstance(default, (bool, int, float, str))
               else list(default))
    if current != data['default']:
        try:
            item.default_value = data['default']
        except (TypeError, ValueError) as e:
            logging.warning(f"Socket '{item.name}': default skipped ({e})")


def load_menu_defaults(node_tree: bpy.types.NodeTree, items_data: list):
    """The entries of a menu come from the nodes linked to it, so this goes
    after the links."""
    for item, data in zip(node_tree.interface.items_tree, items_data):
        if data.get('socket_type') == 'NodeSocketMenu' and data.get('default'):
            _set_default(item, data)


def _item_lists(node):
    """The lists of items that the user can edit, with the arguments that a
    new item takes."""
    for prop in node.bl_rna.properties:
        if (prop.type != 'COLLECTION'
                or prop.identifier in {'inputs', 'outputs', 'internal_links'}):
            continue
        items = getattr(node, prop.identifier)
        functions = getattr(getattr(items, 'bl_rna', None), 'functions', {})
        if 'new' in functions and 'clear' in functions:
            yield prop.identifier, items, [
                argument.identifier
                for argument in functions['new'].parameters
                if not argument.is_output]


def dump_item_lists(node: bpy.types.Node) -> dict:
    return {
        name: [
            {prop.identifier: getattr(item, prop.identifier)
             for prop in item.bl_rna.properties
             if prop.type in {'STRING', 'ENUM', 'INT', 'FLOAT', 'BOOLEAN'}
             and not prop.is_readonly and not getattr(prop, 'is_array', False)}
            for item in items]
        for name, items, _ in _item_lists(node)}


def load_item_lists(node: bpy.types.Node, lists: dict):
    for name, items, arguments in _item_lists(node):
        if name not in lists:
            continue
        items.clear()
        for data in lists[name]:
            try:
                # Where the item says `data_type`, the values are not those
                # that `new` takes.
                item = items.new(*(
                    data.get(argument, 'FLOAT' if argument == 'socket_type'
                             else '')
                    for argument in arguments))
            except (TypeError, ValueError, RuntimeError) as e:
                logging.warning(
                    f"Node '{node.name}': an item of {name} is missing ({e})")
                continue
            for key, value in data.items():
                _set(item, key, value)
