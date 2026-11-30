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

"""PublicationPolicy — the single local gate on the network egress (D-52).

Phase 1b, ORDEN-FASE-1B v1.2. The gate lives at ``Repository.push`` (the
network egress), NOT at ``porcelain.commit`` (a local staging/dump operation
that stays legal for everyone). The phase-1 guards in operators/handlers/
timers are kept as the first line of defense; this policy is the choke point
that covers every current and future caller of ``Repository.push``.

Classification (order §4.1):

  graph mutation   Node, Commit, Delete, Right, ServerSnapshot
                   -> Host only; a Client never publishes the shared graph.
  presence         UpdateUserMetadata
                   -> both roles, but only PRESENCE_METADATA_KEYS survive;
                      unknown keys are stripped, never forwarded.
  everything else  Auth, Snapshot (fetch), RequestServerInfo, Disconnect,
                   Config, UpdateClientsState, Kick
                   -> unchanged for both roles (Kick is audited, not
                      converted, per ADR §6.3 / order §4.1).

The Host's existing owner/RP_COMMON/bl_check_common semantics are NOT
changed here: they live in ``handlers.can_publish`` and
``Repository.assert_modification_rights`` and keep applying upstream of this
gate. This policy only adds the role rule on top.

The policy object is installed on the Repository by the session operators
(``repo.publication_policy = PublicationPolicy("host"|"client")``). The wheel
side (``replication/repository.py``) only knows the duck-typed ``check()``
hook, so the library never imports addon code and the server's bare
Repository (no policy) keeps its legacy behavior — server-side enforcement
is D-53 / P1B-04, a separate barrier.
"""

import logging

from replication.objects import (
    Commit,
    Delete,
    Node,
    Right,
    ServerSnapshot,
    UpdateUserMetadata,
)
from replication.schema import PRESENCE_METADATA_KEYS, filter_presence_metadata

ROLE_HOST = "host"
ROLE_CLIENT = "client"

# Mutations of the shared replication graph. Only the Host may emit these.
GRAPH_MUTATION_TYPES = (Node, Commit, Delete, Right, ServerSnapshot)


class PublicationPolicy:
    """Role-based egress policy consulted by ``Repository.push``.

    ``check(replication_object)`` returns the object to send (possibly a
    sanitized copy), or ``None`` to drop the message before it reaches the
    socket. It never raises for a policy denial: a denied publication is
    logged and silently dropped, matching the phase-1 guard behavior.
    """

    def __init__(self, role):
        if role not in (ROLE_HOST, ROLE_CLIENT):
            raise ValueError(f"Unknown publication role: {role!r}")
        self.role = role

    @property
    def is_host(self):
        return self.role == ROLE_HOST

    def check(self, replication_object):
        # Presence: both roles may publish, but only schema keys survive.
        if isinstance(replication_object, UpdateUserMetadata):
            return self._check_metadata(replication_object)

        # Shared-graph mutations: Host only.
        if isinstance(replication_object, GRAPH_MUTATION_TYPES):
            if not self.is_host:
                logging.warning(
                    "PublicationPolicy: blocked %s from Client "
                    "(viewers never publish the shared graph)",
                    type(replication_object).__name__,
                )
                return None
            return replication_object

        # Auth / Snapshot fetch / RequestServerInfo / Disconnect / Config /
        # UpdateClientsState / Kick: unchanged for both roles in 1b.
        return replication_object

    def _check_metadata(self, command):
        data = command.data
        filtered = filter_presence_metadata(data)

        if not filtered:
            logging.warning(
                "PublicationPolicy: dropped UpdateUserMetadata with no "
                "allowed presence keys (keys=%s)",
                sorted(data.keys()) if isinstance(data, dict) else type(data).__name__,
            )
            return None

        if isinstance(data, dict) and len(filtered) == len(data):
            return command  # nothing to strip

        dropped = (
            sorted(set(data.keys()) - PRESENCE_METADATA_KEYS)
            if isinstance(data, dict)
            else ["<non-dict payload>"]
        )
        logging.warning(
            "PublicationPolicy: stripped non-presence metadata keys %s",
            dropped,
        )
        return UpdateUserMetadata(owner=command.owner, data=filtered)
