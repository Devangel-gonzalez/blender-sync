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
#   along with this program.  If not, see <https://www.gnu.org/licenses/>
#
# ##### END GPL LICENSE BLOCK #####

"""D-55 · InteractionRegistry (R1).

The live types, and the only list of them there is: the engine, the handlers
and client_undo go through it and name none (D-64). A new type is its file in
``live/`` plus its entry here, or a call to :func:`register`.

This module is bpy-free and does not import ``live`` at module load: the
adapters are imported when :func:`resolve_adapters_for` is asked for them.

The engine consults :func:`accepts` to decide whether an incoming live
message may reach the applier. Legacy pose messages carry no ``kind`` field
and are treated as ``pose`` so the wire format stays unchanged (VP-17).
"""

from importlib import import_module

CHANNEL = "live_sync"
ACTIONS = ("start", "update", "end")

INTERACTIONS = {
    "pose": {
        "kind": "pose",
        "channel": CHANNEL,
        "entity_key": ("armature_uuid", "bone_name"),
        "items": "bones",
        "status": "active",
        "module": ".live.pose",
        "host_adapter": "HostPoseStreamer",
        "client_adapter": "ClientPoseApplier",
        "actions": ACTIONS,
    },
    "object_transform": {
        "kind": "object_transform",
        "channel": CHANNEL,
        "entity_key": ("object_uuid",),
        "items": "objects",
        "status": "active",
        "module": ".live.object_transform",
        "host_adapter": "HostObjectStreamer",
        "client_adapter": "ClientObjectApplier",
        "actions": ACTIONS,
    },
    "action_keys": {
        "kind": "action_keys",
        "channel": CHANNEL,
        "entity_key": ("action_uuid", "block"),
        "items": None,
        "status": "active",
        "module": ".live.action_keys",
        "host_adapter": "HostKeyStreamer",
        "client_adapter": "ClientKeyApplier",
        "actions": ("update", "end"),
    },
}


def register(kind, module, host_adapter, client_adapter, entity_key,
             actions=ACTIONS, items=None):
    """Declare a live type. The engines made from now on have it.

    A message can be about several things at once: `items` is the field with
    the list of what is said of each one."""
    INTERACTIONS[kind] = {
        "kind": kind,
        "channel": CHANNEL,
        "entity_key": tuple(entity_key),
        "items": items,
        "status": "active",
        "module": module,
        "host_adapter": host_adapter,
        "client_adapter": client_adapter,
        "actions": tuple(actions),
    }


def unregister(kind):
    del INTERACTIONS[kind]


def r1_live_kinds():
    """All kinds declared for R1 (active or planned). AC-F1B-19."""
    return set(INTERACTIONS)


def active_kinds():
    """Kinds whose adapter is active in this phase."""
    return {k for k, v in INTERACTIONS.items() if v["status"] == "active"}


def get(kind):
    return INTERACTIONS.get(kind)


def is_active(kind):
    entry = INTERACTIONS.get(kind)
    return bool(entry and entry["status"] == "active")


def message_kind(message):
    """Legacy pose messages have no ``kind``; treat them as pose."""
    if not isinstance(message, dict):
        return None
    return message.get("kind", "pose")


def accepts(message):
    """True only for messages the current phase may apply.

    Rules:
      - channel must be the live sync channel;
      - missing ``kind`` is legacy pose (wire format unchanged);
      - declared but inactive kinds are rejected;
      - unknown kinds are rejected;
      - action must be one of the declared actions for the kind.

    Rejection is silent and safe: the engine simply does not forward the
    message to the applier, so no overlay or graph mutation can occur.
    """
    if not isinstance(message, dict):
        return False
    if message.get("channel") != CHANNEL:
        return False
    kind = message_kind(message)
    entry = INTERACTIONS.get(kind)
    if entry is None or entry["status"] != "active":
        return False
    if message.get("channel") != entry["channel"]:
        return False
    action = message.get("action")
    return action in entry["actions"]


def entity_key(kind, message):
    """What tells apart, among the messages of this kind, those of one thing."""
    return tuple(message.get(field) for field in INTERACTIONS[kind]["entity_key"])


def split(message, seen=None):
    """One message for each thing that a message is about. What is not in its
    list is common to all of them.

    Those in `seen`, a set, are left out, and the rest are added to it: for a
    Client that falls behind, what has been replaced is never built."""
    kind = message_kind(message)
    field, names = INTERACTIONS[kind]["items"], INTERACTIONS[kind]["entity_key"]
    items, common = message.get(field), {}
    if isinstance(items, list):
        common = {name: value for name, value in message.items()
                  if name != field}
    else:
        items = [message]
    found = []
    for item in reversed(items):
        if not isinstance(item, dict):
            continue
        if seen is not None:
            entity = (kind, *[item[name] if name in item else common.get(name)
                              for name in names])
            if entity in seen:
                continue
            seen.add(entity)
        found.append({**common, **item})
    found.reverse()
    return found


def resolve_adapters_for(kind):
    """Return (host_adapter_cls, client_adapter_cls) for any declared kind."""
    entry = INTERACTIONS[kind]
    module = import_module(entry["module"], __package__)
    return (getattr(module, entry["host_adapter"]),
            getattr(module, entry["client_adapter"]))
