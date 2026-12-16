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

"""Phase 2 - single adoption pass at connect time (D-39, D-39b, D-39d, DD-36, D-42).

UUID is the sole identity (D-39); a name never decides identity in the steady
state. When a Client connects, the Host snapshot arrives carrying the Host's
UUIDs. A .blend copied *before* the session was hosted (Modo A) carries no
UUIDs, so a resolve-by-UUID misses every local datablock and the old code
recreated each one under a bumped name (``.001``), dropping the originals and
leaving every pointer to them dangling - that is DEF-02.

This pass runs ONCE, before any construct/resolve in ``initialize_session``:

  * pair each incoming Host datablock with an *unclaimed* local datablock of
    the same type and EXACT name (DD-36 - ``'Eyes '`` keeps its trailing space,
    nothing is normalized);
  * confirm they are structurally the same thing with an O(1) guard plus a
    32-coordinate fingerprint (D-39d). The guard is what stops two unrelated
    homonyms from being fused in Modo C;
  * stamp the Host UUID onto the adopted local datablock (D-43, mandatory).
    Adopted datablocks are then updated in place by ``porcelain.apply`` instead
    of being duplicated;
  * a name collision with a local datablock that was NOT adopted makes the
    REMOTE cede the bumped name (D-42). The local datablock and the Host are
    never renamed.

The matching core (``exact_name``, ``sample_fingerprint``, ``structural_match``,
``host_curve_count``) is pure and unit-testable without Blender; the bpy/numpy
adapters (``local_signature``, ``host_signature``, ``run_adoption``) are thin and
run inside Blender.
"""

import hashlib
import logging

from .constants import FETCHED

# D-39d: a fixed, small fingerprint sampled once per datablock at connect.
FINGERPRINT_SIZE = 32
# AC-04: bone/vertex scale tolerance. Coordinates are quantized to this grid so
# two dumps of the same geometry compare equal despite float noise.
FINGERPRINT_TOLERANCE = 1e-4


def exact_name(name):
    """DD-36: identity matching uses the exact name, never a normalized one.

    Blender allows trailing/leading spaces (``'Eyes '`` is a real bone/object
    name). Stripping or collapsing whitespace would pair the wrong datablocks,
    so this is deliberately the identity function - kept named so the intent is
    explicit at every call site.
    """
    return name


def sample_fingerprint(coords, size=FINGERPRINT_SIZE, tol=FINGERPRINT_TOLERANCE):
    """Quantize up to ``size`` evenly-spaced coordinates into a hashable tuple.

    ``coords`` is any sequence of ``(x, y, z)``. Sampling keeps the guard cheap
    (O(size)) instead of walking the whole mesh; quantizing to a ``1/tol`` grid
    makes the comparison tolerant to float noise (AC-04). Pure: no bpy/numpy.
    """
    n = len(coords)
    if n == 0:
        return ()
    if n <= size:
        indices = range(n)
    else:
        step = n / float(size)
        indices = (int(i * step) for i in range(size))
    inv = 1.0 / tol
    fp = []
    for i in indices:
        x, y, z = coords[i]
        fp.append((round(x * inv), round(y * inv), round(z * inv)))
    return tuple(fp)


def fingerprints_match(a, b):
    """Two fingerprints match when every sampled coordinate agrees within tol.

    Coordinates are quantized to a ``1/tol`` integer grid, so a difference of
    one grid unit (== FINGERPRINT_TOLERANCE) is accepted. Allowing one unit makes
    the comparison robust to a pair of near-equal floats straddling a grid
    boundary (AC-04), while a genuinely different geometry differs by many units.
    """
    if len(a) != len(b):
        return False
    for ca, cb in zip(a, b):
        for va, vb in zip(ca, cb):
            if abs(va - vb) > 1:
                return False
    return True


def file_content_hash(payload):
    """D-43: identify a file dependency by its content, not by its name.

    A ``WindowsPath`` cannot carry a UUID stamp, so a file's identity is the
    SHA-256 of its bytes: two files with identical content share a hash even
    when their names differ, and a single changed byte flips it. Pure (hashlib
    only, no bpy) so it is unit-testable in the CPython sim. ``str`` payloads
    are encoded UTF-8 for convenience.
    """
    if isinstance(payload, str):
        payload = payload.encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def topological_order(uuids, deps_of):
    """DD-22: order nodes so dependencies (parents) precede dependents (children).

    DFS post-order over the dependency graph: a node is emitted only after all
    of its dependencies, so a parent Object is always constructed/applied before
    its children and a child's parent reference resolves by UUID (no name
    fallback). Pure: ``deps_of(u)`` returns the dependency uuids of ``u``; only
    uuids present in ``uuids`` are followed. Cycles are tolerated (a node already
    visited is not revisited).
    """
    uuids = list(uuids)
    known = set(uuids)
    visited = set()
    order = []

    def visit(u):
        if u in visited:
            return
        visited.add(u)
        for d in (deps_of(u) or []):
            if d in known:
                visit(d)
        order.append(u)

    for u in uuids:
        visit(u)
    return order


def orphaned_objects(instances):
    """DD-33: created Objects left in no collection are orphaned.

    A created datablock must end up linked (and animated) or not exist at all;
    an orphaned parent silently spawns ``.001`` duplicates. This thin adapter
    returns the created Objects that no collection links, so the caller can
    drop them. Blender-only (bpy).

    Two RNA subtleties are handled explicitly (P2-03b):
    * ``isinstance(x, bpy.types.Object)`` is unreliable for RNA structs, so the
      type is read from ``bl_rna.identifier`` (the codebase's dispatch pattern).
    * A scene's master collection is part of the scene, not ``bpy.data.collections``,
      so ``users_collection`` alone can under-report linkage; the master
      collections of every scene are scanned as well.
    """
    import bpy

    master_linked = set()
    for sc in bpy.data.scenes:
        master_linked.update(sc.collection.objects)

    orphans = []
    for inst in instances:
        rna = getattr(inst, "bl_rna", None)
        if rna is None or rna.identifier != "Object":
            continue
        if getattr(inst, "users_collection", None):
            continue
        if inst in master_linked:
            continue
        orphans.append(inst)
    return orphans


def host_curve_count(host_data):
    """Total F-Curve count carried by an Action dump (Blender 5 slots or legacy)."""
    slots = host_data.get("slots") or {}
    total = sum(len(slot.get("fcurves") or []) for slot in slots.values())
    total += len(host_data.get("fcurves") or [])
    return total


def structural_match(type_id, local_sig, host_sig):
    """D-39d O(1) structural guard between two signature dicts.

    Returns True only when the local candidate is structurally the same
    datablock as the incoming Host one. Types without a cheap structural
    signature fall back to name-only matching (the name already paired them).
    Pure: operates on plain dicts computed by the adapters.
    """
    if type_id == "Mesh":
        if local_sig.get("vertex_count") != host_sig.get("vertex_count"):
            return False
        return fingerprints_match(
            local_sig.get("fingerprint", ()), host_sig.get("fingerprint", ())
        )
    if type_id == "Armature":
        return local_sig.get("bone_names") == host_sig.get("bone_names")
    if type_id == "Object":
        if local_sig.get("type") != host_sig.get("type"):
            return False
        return local_sig.get("data_name") == host_sig.get("data_name")
    if type_id == "Collection":
        return local_sig.get("object_count") == host_sig.get(
            "object_count"
        ) and local_sig.get("child_count") == host_sig.get("child_count")
    if type_id == "Action":
        return local_sig.get("curve_count") == host_sig.get("curve_count")
    return True


def _decode_host_vertices(host_data):
    """Decode the dumped mesh vertex buffer into a list of (x, y, z).

    ``BlMesh.dump`` stores ``vertices['co']`` as a numpy float32 byte buffer
    (``np_dump_collection_primitive``). numpy is only available inside Blender,
    so this adapter imports it lazily; a missing/empty buffer yields no coords.
    """
    vertices = host_data.get("vertices") or {}
    raw = vertices.get("co")
    if not raw:
        return []
    try:
        import numpy as np
    except ImportError:  # pragma: no cover - only outside Blender
        return []
    arr = np.frombuffer(raw, dtype=np.float32)
    if arr.size % 3:
        return []
    arr = arr.reshape(-1, 3)
    return [tuple(map(float, row)) for row in arr]


def host_signature(type_id, host_data):
    """Compute the Host-side structural signature from a node's dumped data."""
    if type_id == "Mesh":
        return {
            "vertex_count": host_data.get("vertex_count"),
            "fingerprint": sample_fingerprint(_decode_host_vertices(host_data)),
        }
    if type_id == "Armature":
        return {"bone_names": frozenset((host_data.get("bones") or {}).keys())}
    if type_id == "Object":
        return {
            "type": host_data.get("type"),
            "data_name": host_data.get("data"),
        }
    if type_id == "Collection":
        return {
            "object_count": len(host_data.get("objects") or []),
            "child_count": len(host_data.get("children") or []),
        }
    if type_id == "Action":
        return {"curve_count": host_curve_count(host_data)}
    return {}


def _action_curve_count(action):
    """Total F-Curves of a live Action (Blender 5 channelbag, or legacy fcurves).

    Self-contained in the wheel: importing the addon's ``bl_types.bl_action``
    from ``replication`` would fail (``bl_types`` lives under ``multi_user``,
    not at top level), so the count is computed here with bpy/anim_utils.
    """
    import bpy

    if bpy.app.version >= (5, 0, 0):
        from bpy_extras import anim_utils

        total = 0
        for slot in action.slots:
            channelbag = anim_utils.action_get_channelbag_for_slot(action, slot)
            if channelbag is not None:
                total += len(channelbag.fcurves)
        return total
    return len(action.fcurves)


def local_signature(type_id, datablock):
    """Compute the local-side structural signature from a live bpy datablock.

    O(1) where it matters: mesh vertex count is ``len`` and only 32 coordinates
    are sampled; armature uses the bone-name set; object uses type + data name.
    """
    if type_id == "Mesh":
        verts = datablock.vertices
        n = len(verts)
        if n == 0:
            coords = []
        elif n <= FINGERPRINT_SIZE:
            coords = [tuple(v.co) for v in verts]
        else:
            step = n / float(FINGERPRINT_SIZE)
            coords = [tuple(verts[int(i * step)].co) for i in range(FINGERPRINT_SIZE)]
        return {"vertex_count": n, "fingerprint": sample_fingerprint(coords)}
    if type_id == "Armature":
        return {"bone_names": frozenset(b.name for b in datablock.bones)}
    if type_id == "Object":
        return {
            "type": datablock.type,
            "data_name": getattr(datablock.data, "name", None),
        }
    if type_id == "Collection":
        return {
            "object_count": len(datablock.objects),
            "child_count": len(datablock.children),
        }
    if type_id == "Action":
        return {"curve_count": _action_curve_count(datablock)}
    return {}


def _local_unclaimed_index(repository, snapshot_uuids):
    """Index unclaimed local datablocks by (type_id, exact name).

    A local datablock is *unclaimed* when it carries no UUID or its UUID is not
    one of the Host snapshot's UUIDs. Names are unique within a bpy.data
    collection by construction, so the (type, name) key is unambiguous.
    """
    import bpy

    index = {}
    for type_id, impl in repository.rdp.implementations.items():
        bl_id = getattr(impl, "bl_id", None)
        if not bl_id or not hasattr(bpy.data, bl_id):
            continue
        for datablock in getattr(bpy.data, bl_id):
            uuid = getattr(datablock, "uuid", None)
            if uuid and uuid in snapshot_uuids:
                continue  # already carries a Host identity
            index[(type_id, exact_name(datablock.name))] = datablock
    return index


def run_adoption(repository):
    """D-39b: the single adoption pass. Returns a report dict and stamps UUIDs.

    Runs before construct/resolve. For every FETCHED Host node it tries to adopt
    an unclaimed local datablock of the same type and exact name that passes the
    structural guard; on success it stamps the Host UUID (D-43) and binds the
    node instance so ``porcelain.apply`` updates it in place. Non-matches are
    left for construction (created / renamed counters are filled by the caller).
    """
    report = {
        "adopted": 0,
        "created": 0,
        "renamed": 0,
        "homonym_skipped": 0,
        "adopted_names": [],
        "renamed_names": [],
    }

    snapshot_uuids = {n.uuid for n in repository.graph.values()}
    local_index = _local_unclaimed_index(repository, snapshot_uuids)
    claimed = set()

    for node_id in repository.index_sorted:
        node = repository.graph.get(node_id)
        if node is None or node.state != FETCHED or not node.data:
            continue
        type_id = node.data.get("type_id")
        name = exact_name(node.data.get("name"))
        candidate = local_index.get((type_id, name))
        if candidate is None or id(candidate) in claimed:
            continue  # no local pair: constructed later (created / renamed)
        try:
            local_sig = local_signature(type_id, candidate)
            host_sig = host_signature(type_id, node.data)
        except Exception as exc:  # a signature must never break the connect
            logging.debug(f"Adoption signature failed for {type_id} '{name}': {exc}")
            continue
        if not structural_match(type_id, local_sig, host_sig):
            # Modo C: same name, different structure. Do NOT fuse; the remote
            # will cede the bumped name at construction (D-42).
            report["homonym_skipped"] += 1
            logging.info(
                f"Adoption: '{name}' ({type_id}) is a homonym, not adopted "
                f"(structural guard failed)"
            )
            continue
        try:
            candidate.uuid = node.uuid  # D-43: mandatory stamp of the Host UUID
        except AttributeError:
            logging.warning(f"Adoption: cannot stamp uuid on {type_id} '{name}'")
            continue
        node.instance = candidate
        claimed.add(id(candidate))
        report["adopted"] += 1
        report["adopted_names"].append(name)

    repository.adoption_report = report
    logging.info(
        f"Adoption pass: {report['adopted']} adopted, "
        f"{report['homonym_skipped']} homonyms skipped"
    )
    return report


def log_final_report(repository):
    """Log the visible adoption informe (D-39b): X adoptados, Y creados, Z renombrados."""
    report = getattr(repository, "adoption_report", None)
    if not report:
        return None
    logging.info(
        f"Adoption complete: {report['adopted']} adoptados, "
        f"{report['created']} creados, {report['renamed']} renombrados"
    )
    return report
