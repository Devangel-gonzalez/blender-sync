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


"""Tell what changed, to do no work for what did not.

On the Client (DD-14), the incoming data is compared with the datablock itself,
never with the last data applied: a local edit, or a temporary key of the pose
overlay, still has to be corrected by the next reload.

On the Host (DD-47), the datablock is compared with the last data committed.
"""

import logging
from functools import lru_cache

from deepdiff import Delta
from deepdiff.path import parse_path, stringify_path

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
def read_only(rna_type) -> frozenset:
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
            same(a, b, read_only(type(item)) | {"active", "is_active"})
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


class HostDelta(Delta):
    """The changes between two dumps, ready to be sent.

    Adding it to the older dump gives the newer one, which the Host already
    has: there is no need to copy the older dump and rebuild it.
    """

    def __init__(self, diff, last, current):
        super().__init__(diff)
        self._dumps = (last, current)

    def __add__(self, other):
        last, current = self._dumps
        if current is not None and other is last:
            # The commit outlives the patch; the dumps should not.
            self._dumps = (None, None)
            return current
        return super().__add__(other)

    __radd__ = __add__


def _path(keys):
    """Path of a value as a Delta writes it, or None if it cannot be read back
    (a name with both kinds of quotes, for instance)."""
    path = stringify_path([(key, 'GET') for key in keys])
    return path if parse_path(path) == list(keys) else None


def _collect(last, current, keys, diff) -> bool:
    """Add to `diff` what turns `last` into `current`. False if a path cannot be
    written, so that the caller sends the whole value that contains it."""
    if isinstance(last, dict) and isinstance(current, dict):
        found = {}
        for key in last.keys() | current.keys():
            if key not in current:
                kind, value = 'dictionary_item_removed', last[key]
            elif key not in last:
                kind, value = 'dictionary_item_added', current[key]
            elif last[key] == current[key]:
                continue
            elif _collect(last[key], current[key], (*keys, key), found):
                continue
            else:
                break
            path = _path((*keys, key))
            if path is None:
                break
            found.setdefault(kind, {})[path] = value
        else:
            for kind, paths in found.items():
                diff.setdefault(kind, {}).update(paths)
            return True
    elif (isinstance(last, list) and isinstance(current, list)
            and len(last) == len(current)
            and all(isinstance(item, dict) for item in current)):
        found = {}
        if all(a == b or _collect(a, b, (*keys, index), found)
               for index, (a, b) in enumerate(zip(last, current))):
            for kind, paths in found.items():
                diff.setdefault(kind, {}).update(paths)
            return True
    elif isinstance(last, list) and isinstance(current, list):
        kind, items = 'iterable_item_added', _inserted(last, current)
        if not items:
            kind, items = 'iterable_item_removed', _inserted(current, last)
        paths = {_path((*keys, index)): value for index, value in items}
        if items and None not in paths:
            diff.setdefault(kind, {}).update(paths)
            return True

    path = _path(keys)
    if path is None:
        return False
    diff.setdefault('values_changed', {})[path] = {'new_value': current}
    return True


def _inserted(last: list, current: list) -> list:
    """The (index, item) pairs added in one block, or nothing if the lists
    differ in any other way."""
    added = len(current) - len(last)
    if added <= 0:
        return []
    start = 0
    while start < len(last) and last[start] == current[start]:
        start += 1
    if last[start:] != current[start + added:]:
        return []
    return list(enumerate(current[start:start + added], start))


def changes(last, current):
    """Delta that turns the last dump committed into the current one, or None.

    A full DeepDiff goes through both dumps value by value, also where they are
    equal, and an action or a rig takes seconds. Here equal branches are
    skipped as a whole.
    """
    if last == current:
        return None
    diff = {}
    _collect(last, current, (), diff)
    return HostDelta(diff, last, current)
