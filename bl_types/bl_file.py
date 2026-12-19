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


import logging
import sys
from pathlib import Path, WindowsPath, PosixPath

import bpy
from replication.protocol import ReplicatedDatablock
from replication.adoption import file_content_hash

from .. import cache, utils
from ..utils import get_preferences


def get_filepath(filename):
    """
    Construct the local filepath
    """
    # DD-06: subárbol por peer <hash_endpoint>/<username>/ sin pid
    return str(cache.peer_cache_dir() / filename)


def ensure_unpacked(datablock):
    if datablock.packed_file:
        logging.info(f"Unpacking {datablock.name}")

        filename = Path(bpy.path.abspath(datablock.filepath)).name
        datablock.filepath = get_filepath(filename)

        datablock.unpack(method="WRITE_ORIGINAL")

        # DD-06: nombre por hash de contenido + escritura atómica + registro
        p = Path(datablock.filepath)
        if p.is_file():
            blob = p.read_bytes()
            dest = cache.peer_cache_dir() / cache.content_filename(blob, p.suffix)
            cache.atomic_write(dest, blob)
            p.unlink(missing_ok=True)
            datablock.filepath = str(dest)


def _dest_for(data: dict) -> Path:
    # DD-06/D-43: destino nombrado por hash de contenido cuando el payload
    # lo trae; fallback al nombre para payloads legacy sin hash.
    h = data.get('hash')
    if h:
        return cache.peer_cache_dir() / (h + Path(data.get('name', '')).suffix)
    return Path(get_filepath(data.get('name', '')))


class BlFile(ReplicatedDatablock):
    bl_id = 'file'
    bl_name = "file"
    bl_class = Path
    bl_check_common = False
    bl_icon = 'FILE'
    bl_reload_parent = True

    @staticmethod
    def construct(data: dict) -> object:
        return _dest_for(data)

    @staticmethod
    def resolve(data: dict) -> object:
        return _dest_for(data)

    @staticmethod
    def dump(datablock: object) -> dict:
        """
        Read the file and return a dict as:
        {
            name : filename
            extension :
            file: file content
        }
        """
        logging.info("Extracting file metadata")

        data = {
            'name': datablock.name,
        }

        logging.info(f"Reading {datablock.name} content: {datablock.stat().st_size} bytes")

        try:
            file = open(datablock, "rb")
            data['file'] = file.read()

            file.close()
        except IOError:
            logging.warning(f"{datablock} doesn't exist, skipping")
        else:
            file.close()

        # D-43/I-06: la dependencia de fichero se identifica por hash de
        # contenido (WindowsPath no admite estampado de UUID).
        if 'file' in data:
            data['hash'] = file_content_hash(data['file'])

        return data

    @staticmethod
    def load(data: dict, datablock: object):
        """
        Writing the file
        """

        try:
            # DD-06: escritura atómica (temporal + os.replace) + registro propio
            cache.atomic_write(Path(datablock), data['file'])

            if get_preferences().clear_memory_filecache:
                del data["file"]
        except OSError:
            logging.warning(f"{datablock} doesn't exist, skipping")

    @staticmethod
    def resolve_deps(datablock: object) -> list[object]:
        return []

    @staticmethod
    def needs_update(datablock: object, data: dict) -> bool:
        if get_preferences().clear_memory_filecache:
            return False
        else:
            if not datablock:
                return None

            if not data:
                return True

            memory_size = sys.getsizeof(data['file'])-33
            disk_size = datablock.stat().st_size

            if memory_size != disk_size:
                return True
            else:
                return False


_type = [WindowsPath, PosixPath]
_class = BlFile
