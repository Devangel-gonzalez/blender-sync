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

from functools import lru_cache
from pathlib import Path

import bpy
import logging

from deepdiff import Delta
from replication.protocol import ReplicatedDatablock
from .dump_anything import Dumper, Loader
from .bl_file import get_filepath
from .bl_datablock import resolve_datablock_from_uuid
from replication.adoption import file_content_hash
from .unchanged import changes

from .. import cache
from ..utils import get_preferences

format_to_ext = {
    'BMP': 'bmp',
    'IRIS': 'sgi',
    'PNG': 'png',
    'JPEG': 'jpg',
    'JPEG2000': 'jp2',
    'TARGA': 'tga',
    'TARGA_RAW': 'tga',
    'CINEON': 'cin',
    'DPX': 'dpx',
    'OPEN_EXR_MULTILAYER': 'exr',
    'OPEN_EXR': 'exr',
    'HDR': 'hdr',
    'TIFF': 'tiff',
    'AVI_JPEG': 'avi',
    'AVI_RAW': 'avi',
    'FFMPEG': 'mpeg',
}


@lru_cache(maxsize=1024)
def _file_hash(path: Path, modified: int, size: int) -> str:
    """Hash of a file, read again only once its date or size change.

    Every image is dumped each time something changes in the scene."""
    return file_content_hash(path.read_bytes())


def _dump_settings(image: bpy.types.Image) -> dict:
    """Everything sent about an image, except its content."""
    dumper = Dumper()
    dumper.depth = 2
    dumper.include_filter = [
        "name",
        'source',
        'size',
        'alpha_mode']
    return {
        "filename": Path(image.filepath).name,
        **dumper.dump(image),
        'colorspace': image.colorspace_settings.name,
    }


def packed_looks_unchanged(image, data: dict) -> bool:
    """True if a packed image has the settings and the packed size of `data`.

    Reading the packed content copies all of it, so this does not look at it:
    an image edited and packed again can end up with the same size."""
    if not isinstance(image, bpy.types.Image) or not image.packed_file:
        return False
    return (len(data.get('packed') or b'') == image.packed_file.size
            and all(data.get(key) == value
                    for key, value in _dump_settings(image).items()))


class BlImage(ReplicatedDatablock):
    bl_id = "images"
    bl_class = bpy.types.Image
    bl_icon = 'IMAGE_DATA'
    bl_reload_parent = False

    @staticmethod
    def construct(data: dict) -> object:
        return bpy.data.images.new(
            name=data['name'],
            width=data['size'][0],
            height=data['size'][1]
        )

    @staticmethod
    def load(data: dict, datablock: object):
        loader = Loader()
        loader.load(datablock, data)

        # datablock.name = data.get('name')
        packed = data.get('packed')
        if packed is not None:
            # DD-13: restaurar los datos empaquetados sin pasar por el caché
            # ni crear referencia a fichero externo (inmune a mover el .blend).
            # source FILE + ruta vacía = aspecto de una packed real; data_len
            # explícito (firma 5.2 pack(data, data_len)).
            datablock.source = 'FILE'
            datablock.filepath_raw = ""
            datablock.pack(data=packed, data_len=len(packed))
        else:
            # DD-43: respetar el source del Host (MOVIE/SEQUENCE/FILE).
            # GENERATED viaja como fichero exportado al caché: el receptor
            # lo lee como FILE (sus píxeles no se transportan).
            src = data.get('source') or 'FILE'
            datablock.source = 'FILE' if src == 'GENERATED' else src
            h = data.get('file_hash')
            if h:
                datablock.filepath_raw = str(
                    cache.peer_cache_dir() / (h + Path(data['filename']).suffix))
            else:
                datablock.filepath_raw = get_filepath(data['filename'])
        color_space_name = data.get("colorspace")

        if color_space_name:
            datablock.colorspace_settings.name = color_space_name

    @staticmethod
    def dump(datablock: object) -> dict:
        data = _dump_settings(datablock)

        # DD-13 (DEF-03): las imágenes empaquetadas viajan como datos
        # empaquetados inline, identificadas por el UUID del datablock Image.
        # No se extraen al caché ni generan nodo de fichero.
        if datablock.packed_file:
            data['packed'] = datablock.packed_file.data
        else:
            p = Path(bpy.path.abspath(datablock.filepath))
            if p.is_file():
                stat = p.stat()
                data['file_hash'] = _file_hash(
                    p, stat.st_mtime_ns, stat.st_size)

        return data

    @staticmethod
    def resolve(data: dict) -> object:
        uuid = data.get('uuid')
        return resolve_datablock_from_uuid(uuid, bpy.data.images)

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        deps = []

        # Asegurar que la carpeta de cache exista antes de cualquier save()
        cache_dir = Path(get_preferences().cache_directory)
        try:
            if not cache_dir.is_dir():
                cache_dir.mkdir(parents=True, exist_ok=True)
        except OSError as e:
            logging.error(f"Live Sync: cannot create cache dir {cache_dir}: {e}")

        if datablock.packed_file:
            # DD-13 (DEF-03): las packed viajan inline en dump/load por UUID
            # del datablock Image. No se extraen al caché, no se genera nodo
            # de fichero y NO se mutan los datos del Host (antes save() +
            # unpack(method="REMOVE") vaciaban el packed del Host).
            return deps

        elif datablock.source == "GENERATED":
            filename = f"{bpy.path.clean_name(datablock.name)}.png"
            datablock.filepath = get_filepath(filename)
            try:
                datablock.save()
            except RuntimeError as e:
                logging.error(
                    f"Live Sync: could not export generated image "
                    f"'{datablock.name}' to cache ({e}); skipping")
                return deps
            p = Path(datablock.filepath)
            if p.is_file():
                blob = p.read_bytes()
                dest = cache.peer_cache_dir() / cache.content_filename(blob, 'png')
                cache.atomic_write(dest, blob)
                p.unlink(missing_ok=True)
                datablock.filepath = str(dest)

        if datablock.filepath:
            path = Path(bpy.path.abspath(datablock.filepath))
            # Solo declarar la dependencia si el archivo realmente existe
            if path.is_file():
                deps.append(path)
            else:
                logging.warning(
                    f"Live Sync: image '{datablock.name}' points to a "
                    f"missing file: {path}")

        return deps

    @staticmethod
    def needs_update(datablock: object, data: dict) -> bool:
        # DD-13: los píxeles packed viajan inline; save() escribiría a disco
        # y mutaría rutas del Host (DEF-03). Solo las no-packed se salvan.
        if datablock.is_dirty and not datablock.packed_file:
            try:
                datablock.save()
            except RuntimeError as e:
                logging.error(
                    f"Live Sync: could not save dirty image "
                    f"'{datablock.name}': {e}")

        return True

    @staticmethod
    def compute_delta(last_data: dict, current_data: dict) -> Delta:
        return changes(last_data, current_data)


_type = bpy.types.Image
_class = BlImage
