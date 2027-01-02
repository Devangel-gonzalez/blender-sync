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
  P1B-03  host lease + extended Auth (AC-F1B-11, 13, 14 partial)
  P1B-04  server graph enforcement + presence filter (AC-F1B-10..14, 18)
Later patches (P1B-05..06) extend this file with presence no-invasiveness
and InteractionRegistry checks.

Look for the final `RESULT: PASS` / `RESULT: FAIL` line.
"""

import importlib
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


def live(name):
    """A module of the live types, inside the staged package."""
    return importlib.import_module(f"{PACKAGE_NAME}.live.{name}")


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
    check(set(live) == {"pose", "object_transform", "action_keys"}, "AC-F1B-17: kinds R1 declarados")
    check(live["pose"]["status"] == "active", "pose declarado active")
    check(
        live["object_transform"]["status"] == "active",
        "AC-F1B-17: object_transform active (fase 1c, D-57)",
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
        ServerSnapshot(owner="server", data={"STATE": "INIT", "SIZE": 0, "NODES": []}),
    ]
    repo = _mk_repo(client)
    sock = _RecordingSocket()
    for obj in graph_objs:
        repo.push(sock, obj)
    check(
        len(sock.sent) == 0,
        "AC-F1B-02: Cliente no envía Node/Commit/Delete/ServerSnapshot (0 sends)",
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
        not handlers.can_publish(None, "Host", False),
        "AC-F1B-06: guarda de rol fase 1 sigue activa (viewer no publica)",
    )


# --- P1B-03/04 · host lease + server authority ------------------------------


class _FakeRouter:
    """Records server-side send(identity, chunks) without any socket."""

    def __init__(self):
        self.sent = []

    def send(self, identity, chunks):
        self.sent.append((identity, chunks))
        return True


def _mk_service(host_lease="test-lease"):
    """ServerNetService without listen(): no threads, no sockets."""
    from replication.constants import STATE_WAITING
    from replication.server import ServerNetService

    svc = ServerNetService()
    svc._host_lease = host_lease
    svc._server_password = "None"  # cli() passes str(None)
    svc._state = STATE_WAITING
    svc._command = _FakeRouter()
    return svc


def _login(svc, uid, name, lease=None):
    from replication import __version__

    return svc._login_client(
        "CLIENT",
        uid,
        name,
        None,
        __version__,
        host_lease=lease,
    )


def test_host_lease():
    section("Host lease y Auth extendido (P1B-03, AC-F1B-11/13/14)")

    from replication.constants import STATE_WAITING

    svc = _mk_service("secret-lease")
    check(_login(svc, b"host", "Host", lease="secret-lease") == "LOBBY", "Host con lease autentica")
    check(svc.clients[b"host"]["authoritative"] is True, "AC-F1B-11: lease correcto -> authoritative")
    check(svc._authoritative_identity == b"host", "autoridad ligada a la conexión del Host")

    check(_login(svc, b"v1", "Viewer1") == "LOBBY", "viewer sin lease autentica")
    check(svc.clients[b"v1"]["authoritative"] is False, "viewer sin lease NO es autoritativo")
    check(_login(svc, b"v2", "Viewer2", lease="wrong-lease") == "LOBBY", "lease incorrecto autentica como viewer")
    check(svc.clients[b"v2"]["authoritative"] is False, "lease incorrecto NO gana autoridad")
    check(_login(svc, b"adm", "Admin") == "LOBBY", "peer sin lease autentica como viewer")
    check(svc.clients[b"adm"]["authoritative"] is False, "AC-F1B-14: sin lease NO es Host (autoridad solo por lease)")
    check(_login(svc, b"host2", "Host2", lease="secret-lease") == "LOBBY", "segundo peer con lease autentica")
    check(svc.clients[b"host2"]["authoritative"] is False, "lease ya consumado: sin rebind")

    # AC-F1B-13: losing the authoritative connection promotes nobody,
    # and 1b does not rebind even if the same lease is presented again.
    svc.disconnect_client(b"host", "test")
    check(svc._authoritative_identity is None, "AC-F1B-13: autoridad perdida -> nadie autoritativo")
    check(svc.clients[b"v1"]["authoritative"] is False, "AC-F1B-13: viewer no promovido")
    check(_login(svc, b"host3", "Host3", lease="secret-lease") == "LOBBY", "reconexión con lease autentica")
    check(svc.clients[b"host3"]["authoritative"] is False, "AC-F1B-13: sin rebind de autoridad en 1b")

    # Server without a lease (standalone CLI): nobody is authoritative.
    svc2 = _mk_service(host_lease=None)
    _login(svc2, b"adm", "Admin")
    check(svc2.clients[b"adm"]["authoritative"] is False, "servidor sin lease: viewer sigue viewer")
    check(svc2._authoritative_identity is None, "servidor sin lease: grafo read-only")


def test_server_graph_enforcement():
    section("Enforcement de grafo en servidor (P1B-04, AC-F1B-10..14)")

    from replication.constants import STATE_SRV_SYNC, STATE_WAITING
    from replication.objects import Delete, Node, ServerSnapshot

    from replication.constants import STATE_LOBBY

    svc = _mk_service("lease")
    _login(svc, b"host", "Host", lease="lease")
    _login(svc, b"viewer", "Viewer")
    # simulate the pending-auth resolution having completed
    svc.clients[b"host"]["status"] = STATE_LOBBY
    svc.clients[b"viewer"]["status"] = STATE_LOBBY

    # --- ServerSnapshot INIT/SET/END ---
    viewer_init = ServerSnapshot(owner="viewer", data={"STATE": "INIT", "SIZE": 0, "NODES": []})
    viewer_init.sender = b"viewer"
    svc._command.sent.clear()
    svc.handle_server_repository_init(viewer_init)
    check(svc._state == STATE_WAITING, "AC-F1B-10: INIT de viewer no cambia estado")
    check(len(svc._command.sent) == 1, "INIT de viewer recibe respuesta")
    from replication.objects import ReplicationObject

    reply = ReplicationObject.from_raw_chunks(svc._command.sent[0][1])
    check(reply.data.get("STATE") == "REJECTED", "AC-F1B-10: INIT de viewer -> REJECTED")

    for state in ("SET", "END"):
        cmd = ServerSnapshot(owner="viewer", data={"STATE": state, "DATA": None})
        cmd.sender = b"viewer"
        svc._command.sent.clear()
        svc.handle_server_repository_init(cmd)
        check(svc._state == STATE_WAITING and not svc._command.sent, f"AC-F1B-10: {state} de viewer descartado sin efecto")

    host_init = ServerSnapshot(owner="host", data={"STATE": "INIT", "SIZE": 0, "NODES": []})
    host_init.sender = b"host"
    svc._command.sent.clear()
    svc.handle_server_repository_init(host_init)
    check(svc._state == STATE_SRV_SYNC, "AC-F1B-11: INIT de Host aceptado")
    reply = ReplicationObject.from_raw_chunks(svc._command.sent[0][1])
    check(reply.data.get("STATE") == "ACCEPTED", "AC-F1B-11: Host recibe ACCEPTED")

    # --- Delete ---
    node = Node(uuid="n1", data={"type_id": "SCENE"}, owner="Host")
    svc._repository.object_store["n1"] = node

    del_cmd = Delete(owner="viewer", data="n1")
    del_cmd.sender = b"viewer"
    svc._command.sent.clear()
    svc.handle_graph_command(del_cmd)
    check("n1" in svc._repository.object_store and not svc._command.sent, "AC-F1B-10: Delete de viewer rechazado antes de aplicar/reenviar")

    del_host = Delete(owner="host", data="n1")
    del_host.sender = b"host"
    svc._command.sent.clear()
    svc.handle_graph_command(del_host)
    check("n1" not in svc._repository.object_store, "AC-F1B-11: Delete de Host aplicado")
    check(len(svc._command.sent) == 2, "Delete de Host reenviado a todos los clientes")

    # --- ServerData live updates ---
    from replication.server import ServerData

    data = ServerData.__new__(ServerData)  # no thread start
    data._repository = svc._repository
    data.clients = svc.clients
    data._data = _FakeRouter()

    update = Node(uuid="n2", data={"type_id": "OBJECT"}, owner="Viewer")
    data._process_update(b"viewer", update)
    check("n2" not in svc._repository.object_store and not data._data.sent, "AC-F1B-10: update live de viewer rechazado antes de commit/broadcast")

    update_h = Node(uuid="n2", data={"type_id": "OBJECT"}, owner="Host")
    data._process_update(b"host", update_h)
    check("n2" in svc._repository.object_store, "AC-F1B-11: update live de Host aplicado")
    check(len(data._data.sent) == 1 and data._data.sent[0][0] == b"viewer", "update de Host reenviado al viewer")

    # After the Host disconnects, live updates from nobody are accepted.
    svc.disconnect_client(b"host", "test")
    data._data.sent.clear()
    update_late = Node(uuid="n3", data={"type_id": "OBJECT"}, owner="Host")
    data._process_update(b"viewer", update_late)
    check("n3" not in svc._repository.object_store and not data._data.sent, "AC-F1B-13: tras perder Host, viewer sigue sin poder mutar")


def test_server_presence_filter():
    section("Filtro de presencia en servidor (P1B-04, AC-F1B-12/18)")

    from replication.objects import ReplicationObject, UpdateUserMetadata
    from replication.schema import PRESENCE_METADATA_KEYS

    svc = _mk_service("lease")
    _login(svc, b"host", "Host", lease="lease")
    _login(svc, b"viewer", "Viewer")

    dirty = UpdateUserMetadata(
        owner="viewer",
        data={"frame_current": 12, "color": (1.0, 0.0, 0.0), "scene_payload": {"nodes": []}, "HOST_LEASE": "forged"},
    )
    dirty.sender = b"viewer"
    svc._command.sent.clear()
    svc.handle_user_metadata(dirty)
    check(
        svc.clients[b"viewer"]["metadata"] == {"frame_current": 12, "color": (1.0, 0.0, 0.0)},
        "AC-F1B-12: servidor guarda solo claves de presencia",
    )
    check(len(svc._command.sent) == 1 and svc._command.sent[0][0] == b"host", "presencia saneada reenviada al otro peer")
    on_wire = ReplicationObject.from_raw_chunks(svc._command.sent[0][1])
    check(
        set(on_wire.data) <= set(PRESENCE_METADATA_KEYS),
        "AC-F1B-18: en el wire solo viajan claves del schema (HOST_LEASE forjado filtrado)",
    )

    forbidden = UpdateUserMetadata(owner="viewer", data={"nodes": [], "frame_set": 3})
    forbidden.sender = b"viewer"
    svc._command.sent.clear()
    before = dict(svc.clients[b"viewer"]["metadata"])
    graph_before = set(svc._repository.object_store.keys())
    svc.handle_user_metadata(forbidden)
    check(not svc._command.sent and svc.clients[b"viewer"]["metadata"] == before, "AC-F1B-12: metadata 100% prohibida descartada sin efecto")
    check(set(svc._repository.object_store.keys()) == graph_before, "AC-F1B-12: presencia no muta el grafo")


def test_lease_plumbing():
    section("Plumbing del lease CLI->servidor->Auth (P1B-03)")

    from replication import interface

    # Static checks on the repo source (wheel zip has no inspect source).
    iface_src = (ADDON_SRC / "replication" / "interface.py").read_text(encoding="utf-8")
    server_src = (ADDON_SRC / "replication" / "server.py").read_text(encoding="utf-8")
    check("secrets.token_urlsafe" in iface_src, "Session.host genera lease con secrets")
    check('"--host-lease=' in iface_src and '"--host-lease"' in server_src, "--host-lease viaja al subprocess y existe en el CLI")
    check("hmac.compare_digest" in server_src, "comparación de lease en tiempo constante")
    check('"HOST_LEASE"' in iface_src and '"HOST_LEASE"' in server_src, "HOST_LEASE en Auth.data y en el dispatch de Auth")

    # Dynamic: Session.host() -> Popen args + connect(host_lease=...)
    class _FakeRemote:
        address = "127.0.0.1"
        port = 5560
        uuid = b"\x01" * 16
        command = None

    class _FakeRepo:
        username = "Tester"
        rdp = None
        remotes = {"origin": _FakeRemote()}

        def __init__(self):
            self.pushed = []

        def push(self, sock, obj, **kw):
            self.pushed.append(obj)

    popen_calls = []

    class _FakePopen:
        def __init__(self, args, *a, **kw):
            popen_calls.append(args)

    session = interface.Session()  # fresh instance, not the singleton
    captured = {}
    session.connect = lambda **kw: captured.update(kw)

    orig_popen = interface.subprocess.Popen
    interface.subprocess.Popen = _FakePopen
    try:
        session.host(repository=_FakeRepo(), cache_directory=".")
        session.host(repository=_FakeRepo(), cache_directory=".")
    finally:
        interface.subprocess.Popen = orig_popen

    check(len(popen_calls) == 2, "Session.host lanza el subprocess del servidor")
    leases = []
    for args in popen_calls:
        # P5c-05: option and value in one argument, a lease can start with "-".
        lease = [arg.partition("=")[2] for arg in args if arg.startswith("--host-lease=")]
        check(len(lease) == 1, "Popen incluye --host-lease")
        leases.append(lease[0])
    check(leases[0] and leases[1] and leases[0] != leases[1], "lease aleatorio y distinto por sesión")
    check(captured.get("host_lease") == leases[1], "el mismo lease llega a connect()")

    # connect() puts HOST_LEASE in Auth only when given
    repo = _FakeRepo()
    repo2 = _FakeRepo()
    interface.subprocess.Popen = _FakePopen
    try:
        s2 = interface.Session()
        s2.connect(repository=repo, host_lease="abc123")
        s3 = interface.Session()
        s3.connect(repository=repo2)
    finally:
        interface.subprocess.Popen = orig_popen

    auth = repo.pushed[0]
    check(auth.data.get("HOST_LEASE") == "abc123", "connect(host_lease=...) incluye HOST_LEASE en Auth")
    # plain connect: no HOST_LEASE key at all
    check("HOST_LEASE" not in repo2.pushed[0].data, "connect() sin lease NO envía HOST_LEASE (viewer)")


# --- P1B-05 · presence/playhead no invasivo ---------------------------------


def test_presence_non_invasive_static():
    section("Presence no invasiva — checks estáticos (P1B-05, AC-F1B-24/25/26)")

    import re

    presence_src = (ADDON_SRC / "presence.py").read_text(encoding="utf-8")
    iface_src = (ADDON_SRC / "replication" / "interface.py").read_text(encoding="utf-8")
    ops_src = (ADDON_SRC / "operators.py").read_text(encoding="utf-8")
    handlers_src = (ADDON_SRC / "handlers.py").read_text(encoding="utf-8")
    timers_src = (ADDON_SRC / "timers.py").read_text(encoding="utf-8")

    check(
        "frame_set(" not in presence_src and not re.search(r"frame_current\s*=", presence_src),
        "AC-F1B-24: presence.py no ejecuta frame_set ni asigna frame_current",
    )
    check(
        "frame_set(" not in iface_src and "frame_set(" not in timers_src
        and handlers_src.count("frame_set(") == 1
        and "frame_set(" in handlers_src.split("def enter_host_scene(")[1].split("\n\n\ndef ")[0],
        "AC-F1B-24: interface/timers/handlers no ejecutan frame_set, salvo al entrar (D-65)",
    )

    # The only frame_current assignment in operators.py must live inside
    # SessionSnapTimeOperator (the explicit user action).
    snap_body = ops_src.split("class SessionSnapTimeOperator")[1].split("\nclass ")[0]
    all_assigns = re.findall(r"frame_current\s*=", ops_src)
    snap_assigns = re.findall(r"frame_current\s*=", snap_body)
    check(
        len(all_assigns) == len(snap_assigns) and len(snap_assigns) >= 1,
        "AC-F1B-25: única asignación de frame_current está en SessionSnapTimeOperator",
    )

    listen_body = iface_src.split("def listen(")[1].split("\n    def ")[0]
    meta_branch = listen_body.split("if isinstance(command, UpdateUserMetadata):")[1].split("# SERVER-->CLIENT SNAPSHOT")[0]
    check(
        "frame_current" not in meta_branch and "frame_set" not in meta_branch,
        "AC-F1B-24: rama UpdateUserMetadata de Session.listen solo actualiza metadata",
    )

    frame_handler = handlers_src.split("def update_client_frame(")[1].split("\n\n")[0]
    check(
        "update_user_metadata" in frame_handler and "frame_current" in frame_handler
        and "Node(" not in frame_handler and "Commit(" not in frame_handler,
        "AC-F1B-26: frame_change_pre publica presencia (UpdateUserMetadata), no grafo",
    )


def test_presence_non_invasive_blender():
    section("Presence no invasiva — dinámico en Blender (P1B-05, VP-21)")

    try:
        import bpy
    except ImportError:
        print("  (sin bpy: checks dinámicos omitidos; ejecutar dentro de Blender)")
        return

    import types
    from replication.constants import STATE_ACTIVE
    from replication.interface import Session
    from replication.objects import UpdateClientsState, UpdateUserMetadata, ReplicationObject

    scene = bpy.context.scene
    original_frame = scene.frame_current
    scene.frame_current = 7

    class _FakePoller:
        def poll(self, timeout):
            return None

    class _FakeTTL:
        def poll(self):
            return None

    class _FakeRemote:
        def __init__(self):
            self.online_users = {"Host": {"metadata": {}}}
            self.poller = _FakePoller()
            self.command = object()
            self.data = object()

    class _FakeRepo:
        def __init__(self, remote, commands):
            self.remote = remote
            self._commands = list(commands)
            self.pushed = []
            self.username = "Viewer"

        def fetch(self, socket):
            if socket is self.remote.command and self._commands:
                return (b"server", self._commands.pop(0))
            return None

        def push(self, socket, obj, **kw):
            self.pushed.append(obj)

    remote = _FakeRemote()
    cmd = UpdateUserMetadata(owner="Host", data={"frame_current": 42, "color": (1.0, 0.0, 0.0)})
    repo = _FakeRepo(remote, [cmd])
    s = Session()
    s._state = STATE_ACTIVE
    s._ttl = _FakeTTL()
    s._connection_timeout = 10**9
    s.remote = remote
    s.repository = repo
    s.listen(timeout=0)
    check(scene.frame_current == 7, "AC-F1B-24: UpdateUserMetadata remoto (frame 42) no mueve el frame local (7)")
    check(remote.online_users["Host"]["metadata"].get("frame_current") == 42, "AC-F1B-24: la presencia remota sí se guarda para la UI")

    remote2 = _FakeRemote()
    cmd2 = UpdateClientsState(owner="server", data={"Host": {"metadata": {"frame_current": 99}}})
    repo2 = _FakeRepo(remote2, [cmd2])
    s2 = Session()
    s2._state = STATE_ACTIVE
    s2._ttl = _FakeTTL()
    s2._connection_timeout = 10**9
    s2.remote = remote2
    s2.repository = repo2
    s2.listen(timeout=0)
    check(scene.frame_current == 7, "AC-F1B-24: UpdateClientsState remoto (frame 99) no mueve el frame local (7)")
    check(remote2.online_users["Host"]["metadata"]["frame_current"] == 99, "UpdateClientsState reemplaza online_users sin tocar timeline")

    # Explicit snap operator: the ONLY path that follows a remote playhead.
    from multi_user import operators as ops

    fake_session = types.SimpleNamespace(online_users={"Host": {"metadata": {"frame_current": 42}}})
    orig_session = ops.session
    ops.session = fake_session
    try:
        wm = types.SimpleNamespace(
            session=types.SimpleNamespace(user_snap_running=True),
            event_timer_remove=lambda timer: None,
        )
        ctx = types.SimpleNamespace(window_manager=wm, scene=scene)
        event = types.SimpleNamespace(type="TIMER")
        op_self = types.SimpleNamespace(target_client="Host", _timer=None)
        # Bind the real cancel() so the CANCELLED branch exercises the
        # operator's own timer teardown instead of a missing fake attribute.
        op_self.cancel = types.MethodType(ops.SessionSnapTimeOperator.cancel, op_self)
        result = ops.SessionSnapTimeOperator.modal(op_self, ctx, event)
        check(scene.frame_current == 42 and result == {"PASS_THROUGH"}, "AC-F1B-25: snap explícito activo SÍ sigue el frame remoto (42)")
        wm.session.user_snap_running = False
        result2 = ops.SessionSnapTimeOperator.modal(op_self, ctx, event)
        check(result2 == {"CANCELLED"}, "AC-F1B-25: desactivar snap detiene el seguimiento (CANCELLED)")
    finally:
        ops.session = orig_session
        scene.frame_current = 7

    # frame_change_pre handler publishes presence, not graph.
    from multi_user import handlers as h

    remote3 = _FakeRemote()
    repo3 = _FakeRepo(remote3, [])
    fake_session3 = types.SimpleNamespace(state=STATE_ACTIVE, repository=repo3)
    orig_h_session = h.session
    h.session = fake_session3
    try:
        h.update_client_frame(scene)
        check(len(repo3.pushed) == 1 and isinstance(repo3.pushed[0], UpdateUserMetadata), "AC-F1B-26: update_client_frame emite UpdateUserMetadata")
        check(repo3.pushed[0].data == {"frame_current": 7}, "AC-F1B-26: payload de presencia lleva el frame local actual")
    finally:
        h.session = orig_h_session
        scene.frame_current = original_frame


# --- P1B-06 · InteractionRegistry -------------------------------------------


def test_interaction_registry_static():
    section("InteractionRegistry (P1B-06, AC-F1B-19..23)")

    from multi_user import interaction_registry as reg

    check(reg.r1_live_kinds() == {"pose", "object_transform", "action_keys"}, "AC-F1B-19: R1 declara pose, object_transform y, desde P5c-04, action_keys")
    check(reg.active_kinds() == {"pose", "object_transform", "action_keys"}, "AC-F1B-21: activos los tres (re-gating autorizado)")
    ot = reg.get("object_transform")
    check(ot["status"] == "active" and ot["host_adapter"] == "HostObjectStreamer" and ot["client_adapter"] == "ClientObjectApplier", "AC-F1B-21: object_transform activo con adapters HostObjectStreamer/ClientObjectApplier (D-57)")
    pose = reg.get("pose")
    check(pose["host_adapter"] == "HostPoseStreamer" and pose["client_adapter"] == "ClientPoseApplier", "AC-F1B-20: descriptor pose apunta a las clases existentes")

    legacy = {"channel": "live_sync", "action": "update", "armature_uuid": "a", "bone_name": "b"}
    check(reg.accepts(legacy) is True, "AC-F1B-22: mensaje legacy de pose sin kind se acepta como pose")
    check(reg.accepts(dict(legacy, kind="pose")) is True, "kind=pose explícito se acepta")
    check(reg.accepts(dict(legacy, kind="object_transform")) is True, "AC-F1B-21/23: object_transform se acepta en 1c (re-gating autorizado)")
    check(reg.accepts(dict(legacy, kind="shader_slider")) is False, "AC-F1B-23: kind desconocido se ignora")
    check(reg.accepts(dict(legacy, channel="otro")) is False, "canal incorrecto se ignora")
    check(reg.accepts(dict(legacy, action="explode")) is False, "acción no declarada se ignora")
    check(reg.accepts(None) is False and reg.accepts("x") is False, "non-dict se ignora de forma segura")

    host, client = reg.resolve_adapters_for("pose")
    check(host is live("pose").HostPoseStreamer and client is live("pose").ClientPoseApplier, "AC-F1B-20: resolve_adapters devuelve las clases existentes (sin duplicar máquina de estados)")


def test_interaction_registry_blender():
    section("InteractionRegistry en el engine (P1B-06, dinámico Blender)")

    try:
        import bpy
    except ImportError:
        print("  (sin bpy: checks dinámicos omitidos; ejecutar dentro de Blender)")
        return

    import queue
    import types
    from multi_user import live_sync

    engine = live_sync.LiveSyncEngine()
    applied = []

    class _RecordingApplier(live("adapter").ClientAdapter):
        def apply(self, message):
            applied.append(message)

    engine.clients["pose"] = _RecordingApplier()
    applied_obj = []

    class _RecordingObjectApplier(live("adapter").ClientAdapter):
        def apply(self, message):
            applied_obj.append(message)

    engine.clients["object_transform"] = _RecordingObjectApplier()
    inbox = queue.Queue()
    engine._rest = lambda took: None  # each message is applied at once
    engine.receiver = types.SimpleNamespace(inbox=inbox)
    inbox.put({
        "channel": live_sync.CHANNEL, "action": "hello",
        "version": "1.0.0", "format": live_sync.FORMAT})

    base = {"channel": "live_sync", "action": "update", "armature_uuid": "a", "bone_name": "b"}
    inbox.put(dict(base))  # legacy pose
    # Use a different bone for the explicit-kind message: two updates for the
    # same bone would (correctly) coalesce into one, which is tested below.
    inbox.put(dict(base, kind="pose", bone_name="c"))  # explicit pose
    inbox.put(dict(base, kind="object_transform", object_uuid="o"))  # active (1c)
    inbox.put(dict(base, kind="unknown_kind"))  # unknown
    inbox.put(dict(base, channel="other"))  # wrong channel
    engine._drain_inbox()
    check(len(applied) == 2 and all(m.get("kind", "pose") == "pose" for m in applied), "AC-F1B-23: engine aplica pose (legacy + explícita) a su applier; ignora unknown/canal incorrecto")
    check(len(applied_obj) == 1 and applied_obj[0].get("kind") == "object_transform", "AC-F1B-23/D-57: object_transform se enruta a object_applier (re-gating autorizado), no al de pose")
    check(engine.clients["pose"] is not None and inbox.empty(), "el drenado no rompe el receptor ni deja mensajes prohibidos pendientes")

    # Coalescing for pose is unchanged: newest update per bone wins.
    applied.clear()
    inbox.put(dict(base, location=(0, 0, 0)))
    inbox.put(dict(base, location=(1, 1, 1)))
    engine._drain_inbox()
    check(len(applied) == 1 and applied[0]["location"] == (1, 1, 1), "AC-F1B-22: coalescing de pose sin cambio observable (gana el update más reciente)")

    # start/end order preserved.
    applied.clear()
    inbox.put(dict(base, action="start"))
    inbox.put(dict(base, action="update"))
    inbox.put(dict(base, action="end"))
    engine._drain_inbox()
    check([m["action"] for m in applied] == ["start", "update", "end"], "AC-F1B-22: orden start/update/end preservado")


# --- P1B-07 · VP-17 scripted pose capture -----------------------------------


def _vp17_set_selection(bpy, armature, pbone, selected):
    """Select/deselect the single pose bone across Blender versions.

    Blender 5.x removed the ``Bone.select`` property. Prefer ``select_set``
    when present, then the legacy ``select`` property, then the stable pose
    operator as a last resort. There is exactly one bone in this scene.
    """
    bone = pbone.bone
    done = False
    if hasattr(bone, "select_set"):
        try:
            bone.select_set(selected)
            done = True
        except Exception:
            done = False
    if not done and hasattr(bone, "select"):
        try:
            bone.select = selected
            done = True
        except Exception:
            done = False
    if not done:
        bpy.ops.pose.select_all(action="SELECT" if selected else "DESELECT")
    armature.data.bones.active = bone if selected else None
    bpy.context.view_layer.update()


def _vp17_build_armature(bpy):
    """Minimal tracked armature with one pose bone, deterministic channels."""
    # The harness does not register the whole addon; live_sync reads obj.uuid,
    # so make sure the ID property exists (same declaration as __init__.py).
    if not hasattr(bpy.types.ID, "uuid"):
        bpy.types.ID.uuid = bpy.props.StringProperty(name="UUID", default="")

    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for arm in list(bpy.data.armatures):
        bpy.data.armatures.remove(arm)

    data = bpy.data.armatures.new("VP17Armature")
    armature = bpy.data.objects.new("VP17Armature", data)
    bpy.context.scene.collection.objects.link(armature)
    bpy.context.view_layer.objects.active = armature
    armature.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bone = data.edit_bones.new("Bone")
    bone.head = (0, 0, 0)
    bone.tail = (0, 0, 1)
    bpy.ops.object.mode_set(mode="POSE")
    armature.uuid = "vp17-armature-uuid"

    pbone = armature.pose.bones["Bone"]
    pbone.rotation_mode = "XYZ"
    pbone.location = (0, 0, 0)
    pbone.rotation_euler = (0, 0, 0)
    pbone.scale = (1, 1, 1)
    _vp17_set_selection(bpy, armature, pbone, True)
    bpy.context.scene.frame_current = 1
    bpy.context.view_layer.update()
    return armature, pbone


def _vp17_capture(bpy, live_sync):
    """Deterministic start/update/end capture (no modal operator, no network).

    Session A: select -> pose change -> frame change -> deselect (end,
    is_cancelled=False because bpy.data holds the moved pose).
    Session B: select -> pose change -> restore -> finish (end,
    is_cancelled=True because bpy.data matches the snapshot).
    """
    armature, pbone = _vp17_build_armature(bpy)
    sent = []

    class _FakeBroadcaster:
        client_count = joined = 1

        def broadcast(self, message):
            sent.append(dict(message))

    broadcaster = _FakeBroadcaster()
    streamer = live("pose").HostPoseStreamer()

    # Session A
    streamer._begin(broadcaster)
    pbone.location = (0.25, 0, 0)
    pbone.rotation_euler = (0.1, 0, 0)
    bpy.context.view_layer.update()
    streamer._update(broadcaster, force=True)
    bpy.context.scene.frame_current = 5
    bpy.context.view_layer.update()
    streamer._update(broadcaster, force=True)
    _vp17_set_selection(bpy, armature, pbone, False)
    streamer._update_selection(broadcaster)
    streamer.reset()

    # Session B (cancellation / restoration)
    pbone.location = (0, 0, 0)
    pbone.rotation_euler = (0, 0, 0)
    _vp17_set_selection(bpy, armature, pbone, True)
    bpy.context.scene.frame_current = 1
    bpy.context.view_layer.update()
    streamer._begin(broadcaster)
    pbone.location = (0.5, 0, 0)
    bpy.context.view_layer.update()
    streamer._update(broadcaster, force=True)
    pbone.location = (0, 0, 0)
    bpy.context.view_layer.update()
    streamer._finish(broadcaster)

    return sent


def test_vp17_pose_capture_blender():
    section("VP-17 · captura scripted de pose (P1B-07, AC-F1B-22)")

    try:
        import bpy
    except ImportError:
        print("  (sin bpy: captura omitida; ejecutar dentro de Blender)")
        return

    from multi_user import live_sync

    from multi_user import interaction_registry
    messages = _vp17_capture(bpy, live_sync)
    check(not any("matrix_basis" in str(m) for m in messages),
          "D-62: matrix_basis ya no viaja")
    # D-62: un update lleva todos los huesos de un instante
    messages = [one for m in messages for one in interaction_registry.split(m)]
    actions = [m.get("action") for m in messages]
    check("start" in actions and "update" in actions and "end" in actions,
          "VP-17: la captura contiene start/update/end")
    check(all("kind" not in m for m in messages),
          "VP-17: mensajes de pose sin campo kind (wire format legacy intacto)")

    mandatory = {
        "start": {"channel", "action", "armature_uuid", "bone_name", "frame"},
        "update": {"channel", "action", "armature_uuid", "bone_name", "frame",
                   "location", "rotation_mode", "rotation", "scale"},
        "end": {"channel", "action", "armature_uuid", "bone_name", "frame", "is_cancelled"},
    }
    ok_fields = True
    for m in messages:
        req = mandatory.get(m.get("action"))
        if req is None or not req.issubset(m.keys()):
            ok_fields = False
    check(ok_fields, "VP-17: campos obligatorios presentes por acción (sin campos nuevos obligatorios)")

    entity = {(m.get("armature_uuid"), m.get("bone_name")) for m in messages}
    check(entity == {("vp17-armature-uuid", "Bone")},
          "VP-17: entidad (armature_uuid, bone_name) constante")
    check(all(m.get("channel") == "live_sync" for m in messages),
          "VP-17: canal live_sync en todos los mensajes")

    updates = [m for m in messages if m.get("action") == "update"]
    check(all(m.get("rotation_mode") == "XYZ" and len(m.get("rotation", ())) == 3 for m in updates),
          "VP-17: rotation_mode/canales euler XYZ consistentes")
    frames = {m.get("frame") for m in messages}
    check(1 in frames and 5 in frames, "VP-17: cambio de frame observable en la captura")

    ends = [m for m in messages if m.get("action") == "end"]
    check(any(m.get("is_cancelled") is False for m in ends),
          "VP-17: deselección con pose aplicada produce end is_cancelled=False")
    check(any(m.get("is_cancelled") is True for m in ends),
          "VP-17: cancelación/restauración produce end is_cancelled=True")


def main():
    workdir = bootstrap()
    print(f"Staged package at {workdir}")

    try:
        test_schema()
        test_publication_policy()
        test_host_lease()
        test_server_graph_enforcement()
        test_server_presence_filter()
        test_lease_plumbing()
        test_presence_non_invasive_static()
        test_presence_non_invasive_blender()
        test_interaction_registry_static()
        test_interaction_registry_blender()
        test_vp17_pose_capture_blender()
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
