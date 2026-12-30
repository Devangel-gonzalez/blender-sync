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
import os
import re
import stat
from functools import lru_cache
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


def file_name(filepath: str) -> str:
    """Name of a file, whatever the system. On Windows, `//folder\\file`, which is
    how Blender writes a path relative to the .blend, is for Python the root of a
    network share, without a name."""
    return re.split(r"[\\/]", filepath)[-1]


@lru_cache(maxsize=None)
def _file_hash(path: str, modified: int, size: int) -> str:
    """Hash of a file, read again only once its date or size change.

    Every image is dumped each time something changes in the scene, and an image
    strip can have thousands of them."""
    return file_content_hash(Path(path).read_bytes())


def file_hash(path):
    """None if there is no such file. One question to the disk for each file: on
    Windows they are slow, and a strip can have hundreds."""
    path = str(path)
    try:
        info = os.stat(path)
    except (OSError, ValueError):
        return None
    if not stat.S_ISREG(info.st_mode):
        return None
    return _file_hash(path, info.st_mtime_ns, info.st_size)


def is_file(filepath: str) -> bool:
    return bool(filepath) and Path(bpy.path.abspath(filepath)).is_file()


def cached_name(filepath: str) -> str:
    """Name that a file of the Host has in the cache of every peer. While the
    file is missing, its own."""
    name = file_name(filepath)
    content = filepath and file_hash(bpy.path.abspath(filepath))
    return content + Path(name).suffix if content else name


# Packed files already written to the cache: session_uid and size to path.
_exported = {}


def source_file(datablock) -> str:
    """Path of the file of a sound or a font. A packed one is written to the
    cache, and stays packed."""
    packed = datablock.packed_file
    if not packed:
        return datablock.filepath
    key = datablock.session_uid, packed.size
    path = _exported.get(key)
    if path is None or not path.is_file():
        content = packed.data
        path = cache.peer_cache_dir() / cache.content_filename(
            content, Path(file_name(datablock.filepath)).suffix)
        cache.atomic_write(path, content)
        _exported[key] = path
    return str(path)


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
            # El destino sale del contenido: si el fichero cambia, es otro.
            path = _dest_for(data) if data.get('hash') else Path(datablock)
            cache.atomic_write(path, data['file'])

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

            return file_hash(datablock) not in (None, data.get('hash'))


_type = [WindowsPath, PosixPath]
_class = BlFile
