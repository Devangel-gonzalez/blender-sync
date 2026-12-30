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

"""Phase 4 verification harness (DD-06 cache per peer, DEF-03).

    blender --background --factory-startup --python tests/test_fase4_cache.py

Covers ORDEN-FASE-4 criteria AC-F4-03 (peer subtree <hash_endpoint>/<username>/
without pid, content-hash naming, atomic write), AC-F4-04 (purge on clean close
of OWN writes only, INV-3 with a homonymous peer) and AC-F4-07 (manual clear
scoped to own writes; no global purge on any connection route; reconnect does
not re-purge). AC-F4-01/02 stay covered by tests/test_fase4.py.
Look for the final `RESULT: PASS` line.
"""

import hashlib
import inspect
import shutil
import sys
import tempfile
import traceback
import types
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
    workdir = Path(tempfile.mkdtemp(prefix="mu_f4c_"))
    package_dir = workdir / PACKAGE_NAME
    shutil.copytree(
        ADDON_SRC, package_dir,
        ignore=shutil.ignore_patterns(".git", "__pycache__", "tests"),
    )
    wheels = package_dir / "wheels"
    for wheel in sorted(wheels.glob("*.whl")):
        sys.path.insert(0, str(wheel))
    sys.path.insert(0, str(workdir))
    return workdir


def patch_prefs(base):
    fake = types.SimpleNamespace(
        cache_directory=str(base),
        clear_memory_filecache=False,
        ip="127.0.0.1",
        port=5555,
        username="tester",
    )
    import multi_user.utils as utils
    import multi_user.cache as cache
    import multi_user.bl_types.bl_image as bl_image
    import multi_user.bl_types.bl_file as bl_file
    utils.get_preferences = lambda: fake
    cache.get_preferences = lambda: fake
    bl_image.get_preferences = lambda: fake
    bl_file.get_preferences = lambda: fake
    return fake


def expected_peer_dir(base):
    key = hashlib.sha256(b"127.0.0.1:5555").hexdigest()[:16]
    return base / key / "tester"


def make_png(bpy, tmp, name):
    gen = bpy.data.images.new(name + "Src", 4, 4)
    png = tmp / (name + ".png")
    gen.filepath_raw = str(png)
    gen.file_format = 'PNG'
    gen.save()
    return png


def test_peer_subtree(cache, base):
    section("AC-F4-03: subárbol por peer sin pid")
    d = cache.peer_cache_dir()
    check(d == expected_peer_dir(base) and d.is_dir(),
          f"AC-F4-03: <hash_endpoint>/<username>/ creado (got {d})")
    check(str(d.parent.parent) == str(base) and len(d.relative_to(base).parts) == 2,
          "AC-F4-03: dos niveles bajo la base, sin componente pid")


def test_content_naming(cache):
    section("AC-F4-03: nombre por hash de contenido")
    a = cache.content_filename(b"hola", "png")
    b = cache.content_filename(b"hola", ".png")
    c = cache.content_filename(b"otro", "png")
    check(a == b and a != c,
          "AC-F4-03: mismo contenido mismo nombre; distinto contenido distinto")
    check(len(a.split('.')[0]) == 64 and a.endswith(".png"),
          "AC-F4-03: sha256 hex de 64 + extensión")


def test_atomic_write(cache, peer):
    section("AC-F4-03: escritura atómica + registro propio")
    dest = peer / "atomic.bin"
    cache.atomic_write(dest, b"payload-atomico")
    check(dest.read_bytes() == b"payload-atomico",
          "AC-F4-03: bytes finales exactos")
    check(not list(peer.glob(".tmp_*")),
          "AC-F4-03: sin temporales residuales")
    check(str(dest) in cache._own_writes,
          "AC-F4-03: escritura registrada como propia")


def test_blfile_dest_and_load(bpy, cache, peer):
    section("AC-F4-03/D-43: BlFile destino por hash y load atómico")
    from multi_user.bl_types.bl_file import BlFile
    h = hashlib.sha256(b"contenido").hexdigest()
    d = BlFile.construct({'name': 'x.png', 'hash': h})
    r = BlFile.resolve({'name': 'x.png', 'hash': h})
    check(Path(d) == peer / (h + ".png") and Path(r) == Path(d),
          "AC-F4-03: construct/resolve usan <sha256>.<ext> en el subárbol propio")
    legacy = BlFile.construct({'name': 'x.png'})
    check(Path(legacy) == peer / "x.png",
          "Frontera: payload legacy sin hash cae al nombre dentro del subárbol")
    target = peer / "loaded.bin"
    BlFile.load({'file': b"contenido"}, target)
    check(target.read_bytes() == b"contenido" and str(target) in cache._own_writes,
          "AC-F4-03: BlFile.load escribe atómico y registra lo propio")


def test_purge_own_only(cache, peer):
    section("AC-F4-04/INV-3: purga solo de lo propio ante peer homónimo")
    foreign = peer / "foreign.bin"
    foreign.write_bytes(b"de-otro-peer")
    own = peer / "own.bin"
    cache.atomic_write(own, b"mio")
    removed = cache.purge_own()
    check(removed >= 1 and not own.exists(),
          "AC-F4-04: lo propio se purga al cierre limpio")
    check(foreign.exists() and foreign.read_bytes() == b"de-otro-peer",
          "AC-F4-04/INV-3: el fichero del peer homónimo sobrevive")


def test_manual_clear_wiring():
    section("AC-F4-07 v1.1: borrado manual acotado y sin sesión activa")
    from multi_user.operators import SessionClearCache
    src = inspect.getsource(SessionClearCache.execute)
    check("purge_manual" in src and "os.walk" not in src,
          "AC-F4-07: wm.session_cache_clear usa purge_manual (sin os.walk global)")
    poll = inspect.getsource(SessionClearCache.poll)
    check("session.state == 0" in poll,
          "AC-F4-07 v1.1: clear manual bloqueado con sesión activa")


def test_manual_clear_clite(cache, base, peer):
    section("AC-F4-07 v1.1/C-lite: clear manual tras reinicio simulado")
    import json
    peer.mkdir(parents=True, exist_ok=True)
    dead = peer / "dead_session.bin"
    dead.write_bytes(b"viejo")
    dead_m = peer / ".writes-999991.jsonl"
    dead_m.write_text("\n" + json.dumps(str(dead)) + "\n", encoding="utf-8")
    dead_lk = peer / ".writes-999991.lock"
    dead_lk.write_bytes(b"\n")
    live = peer / "live_peer.bin"
    live.write_bytes(b"vivo")
    live_m = peer / ".writes-999992.jsonl"
    live_m.write_text("\n" + json.dumps(str(live)) + "\n", encoding="utf-8")
    live_lk = peer / ".writes-999992.lock"
    live_lk.write_bytes(b"\n")
    lh = open(live_lk, "r+b")
    assert cache._try_lock(lh), "el lockfile vivo debe poder lockearse en el test"
    foreign = base / "deadbeefdeadbeef" / "otheruser"
    foreign.mkdir(parents=True, exist_ok=True)
    ffile = foreign / "ajeno.bin"
    ffile.write_bytes(b"ajeno")
    # AC-F4-07 v1.2: otro username/endpoint con proceso VIVO => respetado.
    flive = foreign / "foreign_live.bin"
    flive.write_bytes(b"vivo ajeno")
    fm = foreign / ".writes-999993.jsonl"
    fm.write_text("\n" + json.dumps(str(flive)) + "\n", encoding="utf-8")
    flk = foreign / ".writes-999993.lock"
    flk.write_bytes(b"\n")
    fh2 = open(flk, "r+b")
    assert cache._try_lock(fh2), "el lockfile vivo ajeno debe lockearse en el test"
    legacy = peer / "legacy.bin"
    legacy.write_bytes(b"sin manifiesto")
    empty = peer / "subvacio"
    empty.mkdir(exist_ok=True)
    removed = cache.purge_manual()
    check(not dead.exists() and not dead_m.exists() and not dead_lk.exists()
          and removed >= 2,
          "C-lite: par de proceso muerto purgado (fichero + manifiesto + lock)")
    check(live.exists() and live_m.exists() and live_lk.exists(),
          "C-lite/INV-3: par vivo y su fichero respetados")
    check(not ffile.exists(),
          "AC-F4-07 v1.2: no reclamado de otro username/endpoint tambien purgado (base local completa)")
    check(flive.exists() and fm.exists() and flk.exists(),
          "AC-F4-07 v1.2/INV-3: manifiesto vivo de otro username respetado")
    check(not legacy.exists(), "C-lite: fichero legacy no reclamado purgado")
    check(not empty.exists(), "C-lite: directorios vacíos propios limpiados")
    cache._release_lock(lh)
    lh.close()
    cache._release_lock(fh2)
    fh2.close()


def test_abandoned_reported(cache, base):
    section("DD-06/DD-27: abandonados se reportan, nunca se borran")
    other = base / "deadbeefdeadbeef" / "otheruser"
    other.mkdir(parents=True, exist_ok=True)
    (other / "old.bin").write_bytes(b"viejo")
    listed = cache.abandoned_subtrees()
    check(other in listed and (other / "old.bin").exists(),
          "DD-06: subárbol abandonado listado y NO borrado")


def test_image_external_hash(bpy, cache, peer, tmp):
    section("AC-F4-03: imagen externa apunta al destino por hash")
    from multi_user.bl_types.bl_image import BlImage
    png = make_png(bpy, tmp, "ExtHash")
    ext = bpy.data.images.load(str(png))
    data = BlImage.dump(ext)
    h = data.get('file_hash')
    check(isinstance(h, str) and len(h) == 64,
          "AC-F4-03: dump de externa real lleva file_hash")
    dst = BlImage.construct(data)
    BlImage.load(data, dst)
    check(Path(dst.filepath_raw) == peer / (h + ".png"),
          "AC-F4-03: load de externa apunta a <sha256>.png del subárbol propio")


def test_generated_hash(bpy, cache, peer):
    section("AC-F4-03: GENERATED exportado con nombre por hash")
    g = bpy.data.images.new("GenHash", 4, 4)
    from multi_user.bl_types.bl_image import BlImage
    deps = BlImage.resolve_deps(g)
    ok = len(deps) == 1 and Path(deps[0]).is_file()
    name = Path(deps[0]).name if deps else ""
    check(ok and len(name.split('.')[0]) == 64 and Path(deps[0]).parent == peer,
          f"AC-F4-03: generated queda como <sha256>.png propio (got {deps})")


def test_packed_source_hash(bpy, cache, peer, tmp):
    section("AC-F4-03: fichero de un sonido o fuente empaquetados, por hash")
    from multi_user.bl_types.bl_file import source_file
    png = make_png(bpy, tmp, "UnpackHash")
    img = bpy.data.images.load(str(png))
    img.pack()
    p = Path(source_file(img))
    check(img.packed_file is not None and img.filepath == str(png)
          and p.is_file()
          and len(p.name.split('.')[0]) == 64 and p.parent == peer,
          f"AC-F4-03: copia atómica con nombre por hash, y en el Host sigue "
          f"empaquetado (got {p})")


def test_close_wiring():
    section("AC-F4-04/07: cableado de cierre limpio y de no-purga al conectar")
    import multi_user.operators as ops
    exit_src = inspect.getsource(ops.on_connection_end)
    unreg_src = inspect.getsource(ops.unregister)
    check("purge_own" in exit_src and "purge_own" in unreg_src,
          "AC-F4-04: on_exit y unregister purgan lo propio (cierre limpio)")
    init_src = inspect.getsource(ops.initialize_session)
    check("purge_own" not in init_src,
          "AC-F4-07: la ruta de conexión/reconexión NO purga")
    check("keep_manifest=True" in exit_src,
          "AC-F4-07 v1.2: al desconectar el par manifiesto+lock sobrevive (keep_manifest)")
    check("retry_pending_unlinks" in unreg_src,
          "AC-F4-07 v1.2: unregister reintenta los unlink fallidos")


def test_pair_lives_until_exit(cache, peer):
    section("AC-F4-07 v1.2: el par vive hasta el cierre del proceso")
    peer.mkdir(parents=True, exist_ok=True)
    f = peer / "pair_probe.bin"
    cache.atomic_write(f, b"probe")
    cache.register_own(f)
    m = peer / f".writes-{__import__('os').getpid()}.jsonl"
    lk = m.with_suffix(".lock")
    cache.purge_own(keep_manifest=True)
    check(not f.exists() and m.exists() and lk.exists(),
          "AC-F4-07 v1.2: disconnect purga escrituras pero conserva el par")
    cache.purge_own()
    check(not m.exists() and not lk.exists(),
          "AC-F4-07 v1.2: unregister cierra y borra el par")


def test_retry_pending(cache, peer, tmp):
    section("AC-F4-07 v1.2: reintento de unlink fallido")
    peer.mkdir(parents=True, exist_ok=True)
    f = peer / "retry_probe.bin"
    f.write_bytes(b"x")
    cache._pending_unlinks.add(str(f))
    n = cache.retry_pending_unlinks()
    check(n == 1 and not f.exists() and str(f) not in cache._pending_unlinks,
          "AC-F4-07 v1.2: retry_pending_unlinks borra y descarga el pendiente")


def test_endpoint_key_real(cache, base):
    section("AC-F4-10/DEF-05: clave del endpoint real, no constante")
    import multi_user.cache as c
    orig_session, orig_preset = c._session, c._active_preset
    orig_prefs = c.get_preferences
    # P4-05b: prefs SIN ip/port (como SessionPrefs real) para ejercitar de
    # verdad las ramas remote/preset/host_port (el stub con ip/port las saltaba).
    c.get_preferences = lambda: types.SimpleNamespace(
        cache_directory=str(base), username="tester", host_port=5555,
        server_preset=[types.SimpleNamespace(ip="127.0.0.1", port=5556)])
    sha = lambda s: hashlib.sha256(s.encode()).hexdigest()[:16]
    try:
        c._session = lambda: types.SimpleNamespace(
            state=1, remote=types.SimpleNamespace(address="10.0.0.5", port=7777))
        c._active_preset = lambda: None
        k1 = c._endpoint_key()
        c._session = lambda: types.SimpleNamespace(
            state=1, remote=types.SimpleNamespace(address="10.0.0.9", port=7777))
        k2 = c._endpoint_key()
        check(k1 == sha("10.0.0.5:7777") and k2 == sha("10.0.0.9:7777") and k1 != k2,
              "AC-F4-10: con sesion viva la clave sigue al remote (dos endpoints, dos claves)")
        c._session = lambda: types.SimpleNamespace(state=0, remote=None)
        c._active_preset = lambda: types.SimpleNamespace(ip="127.0.0.1", port=5556)
        check(c._endpoint_key() == sha("127.0.0.1:5556"),
              "AC-F4-10: sin sesion la clave usa el preset activo")
        c._active_preset = lambda: None
        check(c._endpoint_key() == sha("127.0.0.1:5555"),
              "AC-F4-10: fallback documentado sin preset = host_port")
    finally:
        c._session, c._active_preset = orig_session, orig_preset
        c.get_preferences = orig_prefs
    check(c._endpoint_key() == hashlib.sha256(b"127.0.0.1:5555").hexdigest()[:16],
          "AC-F4-10: el stub de prefs con ip/port sigue siendo valido (arneses)")


def test_root_logs_and_empty_dirs(cache, base):
    section("AC-F4-07 v1.3/DEF-07: ficheros sueltos de la raiz y dirs vacios")
    import os
    base.mkdir(parents=True, exist_ok=True)
    old = base / "multiuser_2020_01_01_00-00-00.log"
    old.write_bytes(b"log viejo")
    srv = base / "multiuser_server.log"
    srv.write_bytes(b"server viejo")
    empty_ep = base / "eeeeeeeeeeeeeeee"
    empty_ep.mkdir(exist_ok=True)
    live_log = base / "multiuser_live.log"
    live_log.write_bytes(b"abierto")
    fh = open(live_log, "r+b")
    removed = cache.purge_manual()
    check(not old.exists() and not srv.exists(),
          "AC-F4-07 v1.3: logs sueltos de la raiz (procesos muertos) purgados")
    check(not empty_ep.exists(),
          "AC-F4-07 v1.3: directorio de endpoint vacio limpiado")
    kept_ok = ((live_log.exists() and cache._last_purge_kept >= 1)
               if os.name == "nt" else (not live_log.exists()))
    check(kept_ok,
          "AC-F4-07 v1.3: log abierto por proceso vivo conservado y reportado (Windows) / unlink permitido (posix)")
    fh.close()
    cache.purge_manual()


def main():
    import bpy
    workdir = bootstrap()
    tmp = Path(tempfile.mkdtemp(prefix="mu_f4c_data_"))
    base = tmp / "cachebase"
    base.mkdir(parents=True, exist_ok=True)
    try:
        import multi_user  # noqa: F401
        import multi_user.cache as cache
        patch_prefs(base)
        peer = expected_peer_dir(base)
        test_peer_subtree(cache, base)
        test_content_naming(cache)
        test_atomic_write(cache, peer)
        test_blfile_dest_and_load(bpy, cache, peer)
        test_purge_own_only(cache, peer)
        test_manual_clear_wiring()
        test_manual_clear_clite(cache, base, peer)
        test_abandoned_reported(cache, base)
        test_image_external_hash(bpy, cache, peer, tmp)
        test_generated_hash(bpy, cache, peer)
        test_packed_source_hash(bpy, cache, peer, tmp)
        test_close_wiring()
        test_pair_lives_until_exit(cache, peer)
        test_retry_pending(cache, peer, tmp)
        test_endpoint_key_real(cache, base)
        test_root_logs_and_empty_dirs(cache, base)
    except Exception:
        traceback.print_exc()
        _failures.append("exception")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"\n{_checks - len(_failures)}/{_checks} checks passed")
    if _failures:
        print("RESULT: FAIL")
        for f in _failures:
            print("  -", f)
        sys.exit(1)
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
