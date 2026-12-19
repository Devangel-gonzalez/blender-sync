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

"""DD-06 (DEF-03): caché local por peer, con nombre por hash de contenido,
escritura atómica y purga acotada a las escrituras de la propia instancia.

Base conservada: la preferencia ``cache_directory`` (default
``bpy.utils.extension_path_user(__package__, path='cache', create=True)``).
Debajo: ``<hash_endpoint>/<username>/`` SIN pid (el pid proliferaría
subárboles abandonados en cada arranque). Los subárboles abandonados se
reportan para DD-27 y NUNCA se borran automáticamente (INV-3).
"""

import hashlib
import json
import logging
import os
import tempfile
from pathlib import Path

from .utils import get_preferences

# Registro en memoria de lo escrito por ESTA instancia. Un crash lo pierde:
# los restos quedan benignos (disco, no corrección) y la siguiente sesión
# reusa por hash. Nunca se borra lo que no está en este registro.
_own_writes = set()
# DEF-06/AC-F4-07 v1.2: unlinks que fallaron (p.ej. movie clip aún abierto)
# se reintentan en el siguiente purge/unregister.
_pending_unlinks = set()
# DEF-07/AC-F4-07 v1.3: ficheros de la raíz que un proceso vivo mantiene
# abiertos (p.ej. el log de esta instancia) no se pueden borrar en Windows.
_last_purge_kept = 0

# DD-06 / AC-F4-07 v1.1 (C-lite): par manifiesto+lock por proceso. El lock
# exclusivo vive en un fichero `.lock` SEPARADO del contenido `.jsonl`:
# en Windows msvcrt.locking bloquea también la LECTURA de la región
# lockeada, así que lockear el propio manifiesto impediría leer las
# entradas de un proceso vivo (PermissionError medido en P4-04). Con el
# lock aparte, el contenido es siempre legible y la vivacidad se decide
# lockeando el `.lock`. Al morir el proceso (cierre o crash) el SO suelta
# el lock: el clear manual puede entonces purgar sus entradas. Los pares
# con lock retenido (proceso vivo) se respetan, igual que las identidades
# ajenas (INV-3). El pid solo vive en el nombre del par (metadata de
# propiedad), nunca en la ruta de contenido.
_manifest_fh = None
_manifest_path = None
_lock_fh = None
_lock_path = None


def _try_lock(fh) -> bool:
    """Lock exclusivo no bloqueante sobre el primer byte del manifiesto."""
    try:
        fh.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError:
        return False


def _release_lock(fh):
    try:
        fh.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
    except OSError:
        pass


def _ensure_manifest():
    global _manifest_fh, _manifest_path, _lock_fh, _lock_path
    if _manifest_fh is not None:
        return _manifest_path
    d = peer_cache_dir()
    p = d / f".writes-{os.getpid()}.jsonl"
    lp = d / f".writes-{os.getpid()}.lock"
    fh = open(p, "a+", encoding="utf-8")
    if p.stat().st_size == 0:
        fh.write("\n")
        fh.flush()
    lh = open(lp, "a+b")
    if lp.stat().st_size == 0:
        lh.write(b"\n")
        lh.flush()
    if not _try_lock(lh):
        logging.warning(f"Live Sync: cannot lock own cache lockfile {lp}")
    _manifest_fh = fh
    _manifest_path = p
    _lock_fh = lh
    _lock_path = lp
    return p


def _close_manifest(delete=True):
    global _manifest_fh, _manifest_path, _lock_fh, _lock_path
    if _lock_fh is not None:
        _release_lock(_lock_fh)
        _lock_fh.close()
        _lock_fh = None
    if _manifest_fh is not None:
        _manifest_fh.close()
        _manifest_fh = None
    if delete:
        for q in (_manifest_path, _lock_path):
            if q is not None:
                try:
                    Path(q).unlink(missing_ok=True)
                except OSError:
                    pass
        _manifest_path = None
        _lock_path = None
    # Con delete=False (disconnect) se conservan las rutas para que el
    # unregister posterior pueda cerrar/borrar el par (P4-05b).


def _record(path):
    _own_writes.add(str(path))
    try:
        _ensure_manifest()
        _manifest_fh.seek(0, 2)
        _manifest_fh.write(json.dumps(str(path)) + "\n")
        _manifest_fh.flush()
    except OSError as e:
        logging.warning(f"Live Sync: cannot record own cache write {path}: {e}")


def _read_entries(fh):
    fh.seek(0)
    out = []
    for line in fh:
        line = line.strip()
        if line.startswith('"'):
            try:
                out.append(json.loads(line))
            except ValueError:
                pass
    return out


def _unlink_count(p) -> int:
    p = Path(p)
    if not p.is_file():
        return 0
    try:
        p.unlink()
        return 1
    except OSError as e:
        logging.warning(f"Live Sync: cannot purge cache file {p}: {e}")
        _pending_unlinks.add(str(p))
        return 0


def retry_pending_unlinks() -> int:
    """AC-F4-07 v1.2: reintento de los unlink que fallaron antes."""
    removed = 0
    for raw in sorted(_pending_unlinks):
        q = Path(raw)
        try:
            q.unlink(missing_ok=True)
            removed += 1
            _pending_unlinks.discard(raw)
        except OSError:
            pass
    return removed


def _prefs():
    return get_preferences()


def _session():
    try:
        from .replication.interface import session
        return session
    except Exception:
        return None


def _session_active():
    return getattr(_session(), "state", 0) != 0


def _active_preset():
    """DEF-05: preset seleccionado en la UI (viewer) o None."""
    try:
        import bpy
        p = _prefs()
        presets = getattr(p, "server_preset", None)
        if not presets:
            return None
        idx = getattr(bpy.context.window_manager, "server_index", 0)
        idx = idx if idx <= len(presets) - 1 else 0
        return presets[idx]
    except Exception:
        return None


def _endpoint_key():
    # DEF-05/AC-F4-10: la clave debe derivarse del endpoint REAL. SessionPrefs
    # no expone ip/port (getattr caía a ""/0 y la clave era constante para
    # todos los servidores). Orden: remote vivo de la sesión > preset activo >
    # puerto de host. El stub de los arneses (ip/port en prefs) sigue válido.
    p = _prefs()
    ip = getattr(p, "ip", "") or ""
    port = getattr(p, "port", 0) or 0
    if not ip:
        remote = getattr(_session(), "remote", None)
        if remote is not None and getattr(remote, "address", ""):
            ip = remote.address
            port = getattr(remote, "port", 0) or 0
        else:
            preset = _active_preset()
            if preset is not None:
                ip = getattr(preset, "ip", "") or "127.0.0.1"
                port = getattr(preset, "port", 0) or 0
            else:
                ip = "127.0.0.1"
                port = getattr(p, "host_port", 5555) or 5555
    return hashlib.sha256(f"{ip}:{port}".encode("utf-8")).hexdigest()[:16]


def _username():
    p = _prefs()
    u = getattr(p, "username", "") or ""
    if u:
        return u
    return os.environ.get("USERNAME") or os.environ.get("USER") or "peer"


def base_dir():
    p = _prefs()
    d = getattr(p, "cache_directory", "") or ""
    return Path(d) if d else Path(tempfile.gettempdir())


def peer_cache_dir(create=True):
    d = base_dir() / _endpoint_key() / _username()
    if create:
        d.mkdir(parents=True, exist_ok=True)
    return d


def content_filename(data: bytes, ext: str) -> str:
    ext = (ext or "").lstrip(".")
    digest = hashlib.sha256(data).hexdigest()
    return digest + ("." + ext if ext else "")


def atomic_write(path: Path, data: bytes) -> Path:
    """Temporal en el mismo directorio + os.replace: nunca un fichero a medias."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=".tmp_", suffix=path.suffix)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp, str(path))
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    _record(path)
    return path


def register_own(path):
    _record(path)


def purge_own(keep_manifest=False) -> int:
    """Purga al cierre limpio SOLO lo escrito por esta instancia (INV-3).

    AC-F4-07 v1.2: con keep_manifest=True (desconexión de sesión) el par
    manifiesto+lock sobrevive hasta el cierre del proceso; unregister usa
    keep_manifest=False y lo cierra/borra."""
    removed = 0
    for p in sorted(_own_writes):
        removed += _unlink_count(p)
    _own_writes.clear()
    _close_manifest(delete=not keep_manifest)
    removed += retry_pending_unlinks()
    return removed


def _purge_subtree(own) -> int:
    """C-lite sobre un subárbol <hash_endpoint>/<username>/."""
    if not own.is_dir():
        return 0
    removed = 0
    live_claims = set()
    for lk in sorted(own.glob(".writes-*.lock")):
        m = lk.with_suffix(".jsonl")
        try:
            lh = open(lk, "r+b")
        except OSError:
            continue
        if _try_lock(lh):
            # proceso muerto: purgar sus entradas y el par manifiesto+lock
            try:
                with open(m, "r", encoding="utf-8") as fh:
                    for entry in _read_entries(fh):
                        removed += _unlink_count(entry)
            except OSError:
                pass
            _release_lock(lh)
            lh.close()
            for q in (m, lk):
                try:
                    q.unlink(missing_ok=True)
                except OSError:
                    pass
        else:
            try:
                with open(m, "r", encoding="utf-8") as fh:
                    live_claims.update(_read_entries(fh))
            except OSError:
                pass
            lh.close()
    for p in sorted(own.rglob("*")):
        if not p.is_file():
            continue
        if p.name.startswith(".writes-") and p.suffix in (".jsonl", ".lock"):
            continue
        if str(p) in live_claims:
            continue
        removed += _unlink_count(p)
    dirs = [d for d in own.rglob("*") if d.is_dir()]
    for d in sorted(dirs, key=lambda x: len(x.parts), reverse=True):
        try:
            d.rmdir()
        except OSError:
            pass
    try:
        own.rmdir()
    except OSError:
        pass
    return removed


def purge_manual() -> int:
    """Clear manual (AC-F4-07 v1.2, C-lite sobre toda la base local).

    Sin sesión activa borra TODA la base local (todos los endpoints y
    usernames de esta máquina): el username cambia entre sesiones y el clear
    acotado al username actual dejaba restos invisibles (purged 0 medido).
    En cada subárbol: registro del proceso vivo + manifiestos de procesos
    MUERTOS (lock libre) + ficheros no reclamados por ningún manifiesto vivo
    (builds antiguos sin manifiesto, huérfanos de crash). Nunca ficheros
    reclamados por procesos vivos (INV-3: ningún peer remoto escribe aquí).
    Con sesión activa (poll lo bloquea) se acota al subárbol propio."""
    removed = purge_own()
    base = base_dir()
    if not base.is_dir():
        return removed
    if _session_active():
        roots = [peer_cache_dir(create=False)]
    else:
        roots = [d for ep in sorted(base.iterdir()) if ep.is_dir()
                 for d in sorted(ep.iterdir()) if d.is_dir()]
    for own in roots:
        removed += _purge_subtree(own)
    # DEF-07/AC-F4-07 v1.3: ficheros sueltos de la RAIZ de la base (logs
    # multiuser_*.log / multiuser_server.log). Los que un proceso vivo mantiene
    # abiertos no se pueden borrar en Windows: se conservan y se reportan.
    global _last_purge_kept
    kept = 0
    for f in sorted(base.iterdir()):
        if not f.is_file():
            continue
        try:
            f.unlink()
            removed += 1
        except OSError:
            kept += 1
    for ep in sorted(base.iterdir()):
        if ep.is_dir() and not any(ep.iterdir()):
            try:
                ep.rmdir()
            except OSError:
                pass
    _last_purge_kept = kept
    removed += retry_pending_unlinks()
    return removed


def abandoned_subtrees():
    """Subárboles de otros peers/sesiones: se reportan (DD-27), nunca se borran."""
    base = base_dir()
    if not base.is_dir():
        return []
    current = peer_cache_dir(create=False)
    out = []
    for ep in sorted(base.iterdir()):
        if not ep.is_dir():
            continue
        for user in sorted(ep.iterdir()):
            if user.is_dir() and user != current:
                out.append(user)
    return out
