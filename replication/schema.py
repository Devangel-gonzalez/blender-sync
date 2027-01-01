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

"""ReplicationSchema — declarative, versioned registry (D-54, phase 1b).

Importable without bpy: the server subprocess and the local publication
policy both read this module. Declaring an entry here does NOT implement it;
entries carry an explicit status so legacy/planned work stays traceable.

Phase 1b scope (ORDEN-FASE-1B v1.2):
  - PRESENCE_METADATA_KEYS is the single source of truth for D-58.
  - DD03_VISIBILITY_ENTRIES are traceable placeholders for phase 7; no
    dumps/loads are changed here.
  - LIVE_INTERACTION_ENTRIES declares pose (active), object_transform
    (active from fase 1c, D-57) and action_keys (fase 5c, D-61). The
    InteractionRegistry (D-55) is P1B-06.
"""

SCHEMA_VERSION = 1

# --- D-58: presence/playhead metadata -------------------------------------
# The only keys UpdateUserMetadata may carry. frame_current describes where
# a peer is; receiving it never moves the local timeline (no frame_set()).
PRESENCE_METADATA_KEYS = frozenset(
    {
        "frame_current",
        "scene_current",
        "mode_current",
        "view_matrix",
        "view_corners",
        "color",
        "selected_objects",
    }
)


def filter_presence_metadata(metadata):
    """Return a copy of *metadata* restricted to PRESENCE_METADATA_KEYS.

    Non-dict input yields an empty dict. Unknown keys are dropped, never
    forwarded. Used by the local PublicationPolicy (D-52) and, from P1B-05,
    by the server filter, so both sides share one list (AC-F1B-18).
    """
    if not isinstance(metadata, dict):
        return {}
    return {k: v for k, v in metadata.items() if k in PRESENCE_METADATA_KEYS}


# --- DD-03: visibility entries (traceable, NOT implemented in 1b) ---------
# Status "legacy_phase7" means: the property exists in Blender and may be
# partially handled by legacy serializers, but the full round-trip is
# deferred to phase 7 (VP-01/VP-02/VP-04/VP-05/VP-06/VP-07 gate that phase).
DD03_VISIBILITY_ENTRIES = (
    {"property": "Object.hide_viewport", "status": "legacy_phase7"},
    {"property": "Object.hide_select", "status": "legacy_phase7"},
    {"property": "Object.hide_render", "status": "legacy_phase7"},
    {"property": "Collection.hide_viewport", "status": "legacy_phase7"},
    {"property": "Collection.hide_render", "status": "legacy_phase7"},
    {"property": "Collection.hide_select", "status": "legacy_phase7"},
    {"property": "LayerCollection.exclude", "status": "legacy_phase7"},
    {"property": "LayerCollection.hide_viewport", "status": "legacy_phase7"},
    {"property": "LayerCollection.holdout", "status": "legacy_phase7"},
    {"property": "LayerCollection.indirect_only", "status": "legacy_phase7"},
    {"property": "Armature/Bone.hide", "status": "legacy_phase7"},
    {"property": "BoneCollection.is_visible", "status": "legacy_phase7"},
)

# --- D-55: live interaction kinds declared for R1 -------------------------
# pose is wrapped by the existing HostPoseStreamer/ClientPoseApplier in
# P1B-06 without changing the wire format. object_transform is active from
# fase 1c (D-57), wrapped by HostObjectStreamer/ClientObjectApplier.
LIVE_INTERACTION_ENTRIES = (
    {
        "kind": "pose",
        "channel": "live_sync",
        "entity_key": ("armature_uuid", "bone_name"),
        "status": "active",
    },
    {
        "kind": "object_transform",
        "channel": "live_sync",
        "entity_key": ("object_uuid",),
        "status": "active",
    },
    {
        "kind": "action_keys",
        "channel": "live_sync",
        "entity_key": ("action_uuid", "block"),
        "status": "active",
    },
)
