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


"""Tell whether incoming data is what a datablock already holds (DD-14).

The incoming data is compared with the datablock itself, never with the last
data applied: a local edit, or a temporary key of the pose overlay, still has
to be corrected by the next reload.
"""

import logging
from functools import lru_cache

TOLERANCE = 1e-5

# Added to every dump by the session, not read from the datablock.
STAMPS = ("uuid", "type_id")


def same(current, incoming, ignore=()) -> bool:
    """Compare two dumped values, leaving out the `ignore` keys at any depth."""
    if current == incoming:
        return True
    if isinstance(current, dict) and isinstance(incoming, dict):
        keys = (current.keys() | incoming.keys()).difference(ignore)
        return all(
            key in current and key in incoming
            and same(current[key], incoming[key], ignore)
            for key in keys
        )
    if isinstance(current, (list, tuple)) and isinstance(incoming, (list, tuple)):
        return len(current) == len(incoming) and all(
            same(a, b, ignore) for a, b in zip(current, incoming))
    if isinstance(current, (int, float)) and isinstance(incoming, (int, float)):
        return abs(current - incoming) <= TOLERANCE
    return False


@lru_cache(maxsize=None)
def _state(rna_type) -> frozenset:
    """Properties that Blender fills in by itself, so loading cannot change
    them. Arrays are left out: a few have a setter of their own."""
    return frozenset(
        prop.identifier for prop in rna_type.bl_rna.properties
        if prop.is_readonly and prop.identifier != "type"
        and prop.type not in {"POINTER", "COLLECTION"}
        and not getattr(prop, "is_array", False))


def stack_holds(stack, dump, incoming: list) -> bool:
    """Same as holds, for a stack of constraints or modifiers."""
    try:
        current = dump(stack)
        return len(current) == len(incoming) and all(
            same(a, b, _state(type(item)) | {"active", "is_active"})
            for item, a, b in zip(stack, current, incoming))
    except Exception as e:
        logging.debug(f"Cannot compare before loading: {e!r}")
        return False


def holds(dump, incoming, ignore=()) -> bool:
    """Whether dump(), which reads the datablock, gives the incoming data.

    A datablock halfway through a load may not be readable; it is then loaded
    as if it were different.
    """
    try:
        return same(dump(), incoming, ignore)
    except Exception as e:
        logging.debug(f"Cannot compare before loading: {e!r}")
        return False
