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

"""Phase 1b verification harness. Runs inside Blender's Python.

    blender --background --factory-startup --python tests/test_fase1b.py

Covers ORDEN-FASE-1B v1.2 criteria as the patches land:
  P1B-01  schema (AC-F1B-15..18 partial)
  P1B-02  PublicationPolicy local gate (AC-F1B-01..06)
Later patches (P1B-03..06) extend this file with server authority,
presence and InteractionRegistry checks.

Look for the final `RESULT: PASS` / `RESULT: FAIL` line.
"""

import shutil
import sys
import tempfile
import traceback
from pathlib import Path

ADDON_SRC = Path(__file__).resolve().parent.parent
PACKAGE_NAME = "multi_user"

_failures = []
_checks = 0


def check(condition, label):
    global _checks
    _checks += 1
    if condition:
        print(f"  ok   - {label}")
    else:
        print(f"  FAIL - {label}")
        _failures.append(label)


def section(title):
    print(f"\n=== {title} ===")


def bootstrap():
    """Stage the addon with its wheels on sys.path (same as test_live_sync)."""
    workdir = Path(tempfile.mkdtemp(prefix="mu_f1b_"))
    package_dir = workdir / PACKAGE_NAME

    shutil.copytree(
        ADDON_SRC,
        package_dir,
        ignore=shutil.ignore_patterns(".git", "__pycache__", "tests"),
    )

    wheels = package_dir / "wheels"
    for wheel in sorted(wheels.glob("*.whl")):
        sys.path.insert(0, str(wheel))
    sys.path.insert(0, str(workdir))

    return workdir


# --- P1B-01 · schema -------------------------------------------------------


def test_schema():
    section("Schema declarativo (P1B-01, AC-F1B-15..18)")

    from replication import schema

    check(schema.SCHEMA_VERSION == 1, "AC-F1B-15: SCHEMA_VERSION == 1")

    # importable without bpy: the module must not reference bpy at all.
    # Read the source file from the repo tree (the module itself may be
    # loaded from the wheel zip, where inspect.getsource is unavailable).
    src = (ADDON_SRC / "replication" / "schema.py").read_text(encoding="utf-8")
    check("import bpy" not in src, "AC-F1B-15: schema importable sin bpy")

    expected_presence = {
        "frame_current",
        "scene_current",
        "mode_current",
        "view_matrix",
        "view_corners",
        "color",
        "selected_objects",
    }
    check(
        set(schema.PRESENCE_METADATA_KEYS) == expected_presence,
        "AC-F1B-18: presence keys == lista única de la orden",
    )

    dd03 = {e["property"] for e in schema.DD03_VISIBILITY_ENTRIES}
    required_dd03 = {
        "Object.hide_viewport",
        "Object.hide_select",
        "Object.hide_render",
        "Collection.hide_viewport",
        "Collection.hide_render",
        "Collection.hide_select",
        "LayerCollection.exclude",
        "LayerCollection.hide_viewport",
        "LayerCollection.holdout",
        "LayerCollection.indirect_only",
    }
    check(
        required_dd03.issubset(dd03),
        "AC-F1B-16: las 10 propiedades DD-03 declaradas",
    )
    check(
        any("Bone" in p or "Armature" in p for p in dd03),
        "AC-F1B-16: capa armadura/bone collections declarada",
    )
    check(
        all(e["status"] == "legacy_phase7" for e in schema.DD03_VISIBILITY_ENTRIES),
        "AC-F1B-16: entries DD-03 marcadas legacy_phase7 (no implementadas)",
    )

    live = {e["kind"]: e for e in schema.LIVE_INTERACTION_ENTRIES}
    check(set(live) == {"pose", "object_transform"}, "AC-F1B-17: kinds R1 declarados")
    check(live["pose"]["status"] == "active", "pose declarado active")
    check(
        live["object_transform"]["status"] == "planned_1c",
        "AC-F1B-17: object_transform planned_1c, no activo",
    )
    check(
        live["object_transform"]["entity_key"] == ("object_uuid",),
        "AC-F1B-17: object_transform entity_key = object_uuid",
    )

    # filter helper
    dirty = {
        "frame_current": 12,
        "color": (1.0, 0.0, 0.0),
        "scene_payload": {"nodes": []},
        "frame_set": 99,
    }
    clean = schema.filter_presence_metadata(dirty)
    check(
        clean == {"frame_current": 12, "color": (1.0, 0.0, 0.0)},
        "filter_presence_metadata elimina claves desconocidas",
    )
    check(schema.filter_presence_metadata(None) == {}, "filter tolera non-dict")
    check(
        schema.filter_presence_metadata({"nodes": []}) == {},
        "filter devuelve {} si no hay claves permitidas",
    )


# --- P1B-02 · PublicationPolicy --------------------------------------------


class _RecordingSocket:
    def __init__(self):
        self.sent = []

    def send(self, *args):
        # push() calls send(chunks) locally, send(identity, chunks) server-side
        self.sent.append(args)
        return True


def _mk_repo(policy):
    from replication.repository import Repository

    repo = Repository(username="Tester")
    repo.publication_policy = policy
    return repo


def test_publication_policy():
    section("PublicationPolicy local (P1B-02, AC-F1B-01..06)")

    from multi_user.publication_policy import PublicationPolicy
    from replication.objects import (
        Auth,
        Commit,
        Delete,
        Disconnect,
        Node,
        RequestServerInfo,
        Right,
        ServerSnapshot,
        Snapshot,
        UpdateUserMetadata,
    )

    host = PublicationPolicy("host")
    client = PublicationPolicy("client")

    # AC-F1B-01: the gate is at Repository.push, not porcelain.commit.
    # Static check against the repo source (wheel zip has no inspect source).
    repo_src = (ADDON_SRC / "replication" / "repository.py").read_text(encoding="utf-8")
    push_body = repo_src.split("def push(")[1].split("\n    def ")[0]
    check(
        "publication_policy" in push_body,
        "AC-F1B-01: Repository.push consulta la política",
    )
    porc_src = (ADDON_SRC / "replication" / "porcelain.py").read_text(encoding="utf-8")
    commit_body = porc_src.split("def commit(")[1].split("\ndef ")[0]
    check(
        "publication_policy" not in commit_body,
        "AC-F1B-01: porcelain.commit local no consulta la puerta",
    )

    # AC-F1B-02: client graph mutations never reach the socket
    from deepdiff import Delta

    commit = Commit()
    commit.node_id = "n1"
    commit.deps = []
    commit.delta = Delta({"a": 1}, {"a": 2})
    graph_objs = [
        Node(uuid="n1", data={"type_id": "SCENE"}, owner="Tester"),
        commit,
        Delete(owner="client", data="n1"),
        Right(owner="client", data={"uuid": ["n1"], "owner": "Tester"}),
        ServerSnapshot(owner="server", data={"STATE": "INIT", "SIZE": 0, "NODES": []}),
    ]
    repo = _mk_repo(client)
    sock = _RecordingSocket()
    for obj in graph_objs:
        repo.push(sock, obj)
    check(
        len(sock.sent) == 0,
        "AC-F1B-02: Cliente no envía Node/Commit/Delete/Right/ServerSnapshot (0 sends)",
    )

    # AC-F1B-03: client control/presence traffic still flows
    allowed = [
        Auth(owner="Tester", data={"AUTH_TYPE": "CLIENT", "VERSION": "0.10.4"}),
        Snapshot(owner="Tester", data={"STATE": "REQUEST_INIT"}),
        Snapshot(owner="Tester", data={"STATE": "GET", "ID": "n1"}),
        Snapshot(owner="Tester", data={"STATE": "DONE"}),
        RequestServerInfo(owner="Tester", data={}),
        Disconnect(owner="Tester", data={}),
        UpdateUserMetadata(owner="Tester", data={"frame_current": 7}),
    ]
    repo = _mk_repo(client)
    sock = _RecordingSocket()
    for obj in allowed:
        repo.push(sock, obj)
    check(
        len(sock.sent) == len(allowed),
        "AC-F1B-03: Cliente sí envía Auth/Snapshot/RequestServerInfo/Disconnect/presencia",
    )

    # AC-F1B-04: host graph mutations still flow, semantics unchanged
    repo = _mk_repo(host)
    sock = _RecordingSocket()
    for obj in graph_objs:
        repo.push(sock, obj)
    check(
        len(sock.sent) == len(graph_objs),
        "AC-F1B-04: Host envía las mismas mutaciones de grafo que antes",
    )

    # AC-F1B-05: forbidden metadata keys are stripped, never forwarded
    for role in (host, client):
        repo = _mk_repo(role)
        sock = _RecordingSocket()
        dirty = UpdateUserMetadata(
            owner="Tester",
            data={"frame_current": 3, "scene_payload": {"nodes": []}, "frame_set": 9},
        )
        repo.push(sock, dirty)
        check(len(sock.sent) == 1, f"AC-F1B-05 ({role.role}): metadata saneada se envía")
        # decode what actually went on the wire
        from replication.objects import ReplicationObject

        chunks = sock.sent[0][-1]
        on_wire = ReplicationObject.from_raw_chunks(chunks)
        check(
            isinstance(on_wire, UpdateUserMetadata)
            and on_wire.data == {"frame_current": 3},
            f"AC-F1B-05 ({role.role}): en el wire solo viajan claves de presencia",
        )

        # all-forbidden payload is dropped entirely
        sock2 = _RecordingSocket()
        repo.push(
            sock2, UpdateUserMetadata(owner="Tester", data={"nodes": [], "frame_set": 1})
        )
        check(
            len(sock2.sent) == 0,
            f"AC-F1B-05 ({role.role}): metadata 100% prohibida se descarta",
        )

    # default: no policy installed -> legacy behavior (server bare repo)
    repo = _mk_repo(None)
    sock = _RecordingSocket()
    repo.push(sock, Delete(owner="client", data="n1"))
    check(
        len(sock.sent) == 1,
        "Repository sin política (server bare) conserva comportamiento legacy",
    )

    # AC-F1B-06: phase-1 guards still present
    from multi_user import handlers

    check(
        callable(getattr(handlers, "can_publish", None)),
        "AC-F1B-06: handlers.can_publish sigue presente",
    )
    check(
        not handlers.can_publish(None, "Host", False, False),
        "AC-F1B-06: guarda de rol fase 1 sigue activa (viewer no publica)",
    )


def main():
    workdir = bootstrap()
    print(f"Staged package at {workdir}")

    try:
        test_schema()
        test_publication_policy()
    except Exception:
        traceback.print_exc()
        _failures.append("unhandled exception (see traceback above)")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    print(f"\n{_checks - len(_failures)}/{_checks} checks passed")
    if _failures:
        print("Failed checks:")
        for f in _failures:
            print(f"  - {f}")
        print("RESULT: FAIL")
        sys.exit(1)
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
