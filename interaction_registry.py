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

Declarative registry of live interaction kinds. R1 declares exactly two
kinds: ``pose`` (active, wrapping the existing HostPoseStreamer /
ClientPoseApplier) and ``object_transform`` (active from fase 1c, D-57,
wrapping HostObjectStreamer / ClientObjectApplier).

This module is intentionally bpy-free and does not import live_sync at
module load (live_sync imports this module). Adapter classes are referenced
by name and resolved lazily via :func:`resolve_adapters`.

The engine consults :func:`accepts` to decide whether an incoming live
message may reach the applier. Legacy pose messages carry no ``kind`` field
and are treated as ``pose`` so the wire format stays unchanged (VP-17).
"""

CHANNEL = "live_sync"

# Adapter class names live in live_sync.py; resolved lazily to avoid a
# circular import and to keep this module importable without bpy.
POSE_HOST_ADAPTER = "HostPoseStreamer"
POSE_CLIENT_ADAPTER = "ClientPoseApplier"
OBJECT_HOST_ADAPTER = "HostObjectStreamer"
OBJECT_CLIENT_ADAPTER = "ClientObjectApplier"

INTERACTIONS = {
    "pose": {
        "kind": "pose",
        "channel": CHANNEL,
        "entity_key": ("armature_uuid", "bone_name"),
        "status": "active",
        "host_adapter": POSE_HOST_ADAPTER,
        "client_adapter": POSE_CLIENT_ADAPTER,
        "actions": ("start", "update", "end"),
    },
    "object_transform": {
        "kind": "object_transform",
        "channel": CHANNEL,
        "entity_key": ("object_uuid",),
        "status": "active",
        "host_adapter": OBJECT_HOST_ADAPTER,
        "client_adapter": OBJECT_CLIENT_ADAPTER,
        "actions": ("start", "update", "end"),
    },
}


def r1_live_kinds():
    """All kinds declared for R1 (active or planned). AC-F1B-19."""
    return set(INTERACTIONS)


def active_kinds():
    """Kinds whose adapter is active in this phase. 1c: pose + object_transform."""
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


def resolve_adapters(live_sync_module):
    """Return (host_adapter_cls, client_adapter_cls) for pose.

    Called by tests / engine wiring with the already-imported live_sync
    module. Raises AttributeError if the existing classes were renamed,
    which would break the parity contract (AC-F1B-20).
    """
    entry = INTERACTIONS["pose"]
    host = getattr(live_sync_module, entry["host_adapter"])
    client = getattr(live_sync_module, entry["client_adapter"])
    return host, client


def resolve_adapters_for(kind, live_sync_module):
    """Return (host_adapter_cls, client_adapter_cls) for any declared kind.

    D-57: the object end resolves HostObjectStreamer / ClientObjectApplier the
    same lazy way pose does. Raises AttributeError if a class was renamed.
    """
    entry = INTERACTIONS[kind]
    host = getattr(live_sync_module, entry["host_adapter"])
    client = getattr(live_sync_module, entry["client_adapter"])
    return host, client
