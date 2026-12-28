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
import numpy as np
from replication.exception import ContextError
from replication.protocol import ReplicatedDatablock

from ..utils import get_preferences
from .bl_action import (dump_animation_data, load_animation_data,
                        resolve_animation_dependencies)
from .bl_datablock import resolve_datablock_from_uuid
from .bl_material import dump_materials_slots, load_materials_slots
from .dump_anything import (Dumper, Loader, np_dump_collection,
                            np_dump_collection_primitive, np_load_collection,
                            np_load_collection_primitives)
from .unchanged import STAMPS, holds

VERTICE = ['co']

EDGE = [
    'vertices',
    'use_seam',
    'use_edge_sharp',
]
LOOP = [
    'vertex_index',
    'normal',
]

POLYGON = [
    'loop_total',
    'loop_start',
    'use_smooth',
    'material_index',
]

# Mesh attribute that holds each of these settings.
STORED_IN = {
    'use_seam': ('uv_seam', 'EDGE', 'BOOLEAN'),
    'use_edge_sharp': ('sharp_edge', 'EDGE', 'BOOLEAN'),
    'use_smooth': ('sharp_face', 'FACE', 'BOOLEAN'),
    'material_index': ('material_index', 'FACE', 'INT'),
}

GENERIC_ATTRIBUTES =[
    'crease_vert',
    'crease_edge',
    'bevel_weight_vert',
    'bevel_weight_edge'
]

GENERIC_ATTRIBUTES_ENSURE = {
    'crease_vert': 'vertex_crease_ensure',
    'crease_edge': 'edge_crease_ensure'
}


def dump_elements(mesh: bpy.types.Mesh, elements, names: list) -> dict:
    """np_dump_collection for edges and polygons, reading the settings from the
    mesh attributes: asking each edge or polygon for them is ten times slower.
    """
    if len(elements) == 0:
        return {}

    dumped = {}
    for name in names:
        stored = STORED_IN.get(name)
        attribute = mesh.attributes.get(stored[0]) if stored else None
        if stored is None or (attribute and stored[1:] != (
                attribute.domain, attribute.data_type)):
            dumped.update(np_dump_collection(elements, [name]))
            continue

        # Without the attribute, every element has the default: 0 or False.
        values = np.zeros(
            len(elements), dtype=np.int32 if stored[2] == 'INT' else bool)
        if attribute:
            attribute.data.foreach_get('value', values)
        if name == 'use_smooth':
            values = ~values
        dumped[name] = values.tobytes()
    return dumped


def mesh_holds(data: dict, mesh: bpy.types.Mesh) -> bool:
    """Whether loading the data would leave the mesh as it is.

    Clearing the geometry also takes the vertex weights and shape keys with it.
    """
    # Blender works the normals out from the geometry and ignores the ones
    # that are written.
    return holds(
        lambda: BlMesh.dump(mesh), data, ('normal', 'animation_data', *STAMPS))


class BlMesh(ReplicatedDatablock):
    use_delta = True

    bl_id = "meshes"
    bl_class = bpy.types.Mesh
    bl_icon = 'MESH_DATA'
    bl_reload_parent = True

    @staticmethod
    def construct(data: dict) -> object:
        return bpy.data.meshes.new(data.get("name"))

    @staticmethod
    def load(data: dict, datablock: object):
        if not datablock or datablock.is_editmode:
            raise ContextError
        else:
            load_animation_data(data.get('animation_data'), datablock)
            if mesh_holds(data, datablock):
                return

            loader = Loader()
            loader.load(datablock, data)

            # MATERIAL SLOTS
            src_materials = data.get('materials', None)
            if src_materials:
                load_materials_slots(src_materials, datablock.materials)

            # CLEAR GEOMETRY
            if datablock.vertices:
                datablock.clear_geometry()

            datablock.vertices.add(data["vertex_count"])
            datablock.edges.add(data["egdes_count"])
            datablock.loops.add(data["loop_count"])
            datablock.polygons.add(data["poly_count"])

            # LOADING
            np_load_collection(data['vertices'], datablock.vertices, VERTICE)
            np_load_collection(data['edges'], datablock.edges, EDGE)
            np_load_collection(data['loops'], datablock.loops, LOOP)
            np_load_collection(data["polygons"],datablock.polygons, POLYGON)

            # UV Layers
            if 'uv_layers' in data.keys():
                for layer in data['uv_layers']:
                    if layer not in datablock.uv_layers:
                        datablock.uv_layers.new(name=layer)

                    np_load_collection_primitives(
                        datablock.uv_layers[layer].data, 
                        'uv',
                        data["uv_layers"][layer]['data'])

            # Vertex color
            if 'vertex_colors' in data.keys():
                for color_layer in data['vertex_colors']:
                    if color_layer not in datablock.vertex_colors:
                        datablock.vertex_colors.new(name=color_layer)

                    np_load_collection_primitives(
                        datablock.vertex_colors[color_layer].data,
                        'color', 
                        data["vertex_colors"][color_layer]['data'])

            # Generic attibutes
            for attribute_name, attribute_data_type, attribute_domain, attribute_data in data["attributes"]:
                if attribute_name not in datablock.attributes:
                    datablock.attributes.new(
                        attribute_name,
                        attribute_data_type,
                        attribute_domain
                    )
                np_load_collection(attribute_data, datablock.attributes[attribute_name].data, ['value'])

            datablock.validate()
            datablock.update()

    @staticmethod
    def dump(datablock: object) -> dict:
        if (datablock.is_editmode or bpy.context.mode == "SCULPT") and not get_preferences().sync_flags.sync_during_editmode:
            raise ContextError("Mesh is in edit mode")
        mesh = datablock

        dumper = Dumper()
        dumper.depth = 1
        dumper.include_filter = [
            'name',
            'use_auto_smooth',
            'auto_smooth_angle',
            'use_customdata_edge_bevel',
        ]

        data = dumper.dump(mesh)

        data['animation_data'] = dump_animation_data(datablock)

        # VERTICES
        data["vertex_count"] = len(mesh.vertices)
        data["vertices"] = np_dump_collection(mesh.vertices, VERTICE)

        # EDGES
        data["egdes_count"] = len(mesh.edges)
        data["edges"] = dump_elements(mesh, mesh.edges, EDGE)

        # ATTIBUTES
        data["attributes"] = []
        for attribute_name in GENERIC_ATTRIBUTES:
            if attribute_name in datablock.attributes:
                attribute_data = datablock.attributes.get(attribute_name)
                dumped_attr_data = np_dump_collection(attribute_data.data, ['value'])

                data["attributes"].append(
                    (
                        attribute_name,
                        attribute_data.data_type,
                        attribute_data.domain,
                        dumped_attr_data
                    )
                )
        # POLYGONS
        data["poly_count"] = len(mesh.polygons)
        data["polygons"] = dump_elements(mesh, mesh.polygons, POLYGON)

        # LOOPS
        data["loop_count"] = len(mesh.loops)
        data["loops"] = np_dump_collection(mesh.loops, LOOP)

        # UV Layers
        if mesh.uv_layers:
            data['uv_layers'] = {}
            for layer in mesh.uv_layers:
                data['uv_layers'][layer.name] = {}
                data['uv_layers'][layer.name]['data'] = np_dump_collection_primitive(layer.data, 'uv')

        # Vertex color
        if mesh.vertex_colors:
            data['vertex_colors'] = {}
            for color_map in mesh.vertex_colors:
                data['vertex_colors'][color_map.name] = {}
                data['vertex_colors'][color_map.name]['data'] = np_dump_collection_primitive(color_map.data, 'color')

        # Materials
        data['materials'] = dump_materials_slots(datablock.materials)
        return data

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        deps = []

        for material in datablock.materials:
            if material:
                deps.append(material)

        deps.extend(resolve_animation_dependencies(datablock))

        return deps

    @staticmethod
    def resolve(data: dict) -> object:
        uuid = data.get('uuid')
        return resolve_datablock_from_uuid(uuid, bpy.data.meshes)

    @staticmethod
    def needs_update(datablock: object, data: dict) -> bool:
        return ('EDIT' not in bpy.context.mode and bpy.context.mode != 'SCULPT') \
            or get_preferences().sync_flags.sync_during_editmode


_type = bpy.types.Mesh
_class = BlMesh
