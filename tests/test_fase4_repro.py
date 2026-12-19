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

"""Phase 4 P4-03: repro on the REAL .blend (AC-F4-05) + clean synthetic case.

    blender --background --factory-startup --python tests/test_fase4_repro.py -- "<ruta.blend>"

Without the trailing path (or MU_REPRO_BLEND) only the clean synthetic case
runs (6 checks) and the real section is reported as OMITIDO. With the real
.blend (use the "- copia" copy; the harness NEVER saves it) the harness adds
9 checks: every packed Image travels inline and the receiver rebuilds
identical bytes with the Host intact; real external images keep a file
dependency with content hash and land in the own per-peer subtree (the
dependency is transferred as a BlFile node, dump->construct->load, exactly
as the session does: BlImage.load only fixes the hash path, BlFile writes
the bytes); missing
externals (folder moved) are listed and never crash nor travel as packed;
GENERATED exports to the own subtree by hash. Missing-file list feeds the
DD-27 known-issue record (phase 13): a lost relative path is NOT damaged
bytes. Look for the final `RESULT: PASS` line.
"""

import os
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
    workdir = Path(tempfile.mkdtemp(prefix="mu_f4r_"))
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


def ensure_uuid_prop(bpy):
    if not hasattr(bpy.types.ID, "uuid"):
        bpy.types.ID.uuid = bpy.props.StringProperty(name="UUID", default="")


def patch_prefs(cache_dir):
    """Hermetic preferences: temp cache base, fixed endpoint/username."""
    fake = types.SimpleNamespace(
        cache_directory=str(cache_dir),
        clear_memory_filecache=False,
        ip="127.0.0.1",
        port=5555,
        username="tester",
    )
    import multi_user.utils as utils
    import multi_user.cache as cache
    import multi_user.bl_types.bl_image as bl_image
    import multi_user.bl_types.bl_file as bl_file
    for mod in (utils, cache, bl_image, bl_file):
        mod.get_preferences = lambda: fake
    return fake


def blend_path():
    if "--" in sys.argv:
        tail = sys.argv[sys.argv.index("--") + 1:]
        if tail:
            return Path(tail[0])
    env = os.environ.get("MU_REPRO_BLEND")
    return Path(env) if env else None


def make_png(bpy, tmp, name, fill):
    gen = bpy.data.images.new(name + "Src", 8, 8)
    gen.pixels[:] = [fill] * (8 * 8 * 4)
    png = tmp / (name + ".png")
    gen.filepath_raw = str(png)
    gen.file_format = 'PNG'
    gen.save()
    return png


def transfer_deps(bpy, deps):
    """Simula la transferencia de dependencias de fichero de la sesion:
    cada dep viaja como nodo BlFile (dump -> construct -> load atomico).
    BlImage.load solo fija la ruta por hash; el fichero lo escribe BlFile."""
    for path in deps:
        fd = bpy.BlFile.dump(path)
        dst = bpy.BlFile.construct(fd)
        bpy.BlFile.load(fd, dst)


def recv(bpy, data, suffix="_recv"):
    dst = bpy.BlImage.construct(data)
    dst.name = data['name'] + suffix
    bpy.BlImage.load(data, dst)
    return dst


def synthetic_clean(bpy, tmp, cache_dir):
    section("VP-26 sintético limpio: packed + externa real + GENERATED")
    import multi_user.cache as cache
    own = cache.peer_cache_dir()

    png = make_png(bpy, tmp, "CleanPacked", 0.25)
    packed = bpy.data.images.load(str(png))
    packed.pack()
    data = bpy.BlImage.dump(packed)
    r = recv(bpy, data)
    check(r.packed_file is not None
          and r.packed_file.data == packed.packed_file.data,
          "sintético: packed roundtrip con bytes idénticos")
    check(packed.packed_file is not None and packed.filepath == str(png),
          "sintético: Host packed intacto (datos y ruta)")

    ext_png = make_png(bpy, tmp, "CleanExternal", 0.5)
    ext = bpy.data.images.load(str(ext_png))
    edata = bpy.BlImage.dump(ext)
    edeps = bpy.BlImage.resolve_deps(ext)
    transfer_deps(bpy, edeps)
    er = recv(bpy, edata)
    eh = edata.get('file_hash')
    check(bool(eh) and edeps == [ext_png],
          "sintético: externa real con file_hash y dep de fichero")
    check(Path(er.filepath).name == eh + ".png"
          and Path(er.filepath).parent == own
          and Path(er.filepath).is_file()
          and Path(er.filepath).read_bytes() == ext_png.read_bytes(),
          "sintético: externa aterriza en <sha256>.png del subárbol propio")

    g = bpy.data.images.new("CleanGenerated", 8, 8)
    g.pixels[:] = [0.75] * (8 * 8 * 4)
    gdeps = bpy.BlImage.resolve_deps(g)
    check(len(gdeps) == 1 and gdeps[0].parent == own
          and len(gdeps[0].stem) == 64 and gdeps[0].is_file(),
          "sintético: GENERATED exporta al subárbol propio por hash")

    missing = bpy.data.images.load(str(ext_png))
    missing.filepath_raw = str(tmp / "no_existe.png")
    mdata = bpy.BlImage.dump(missing)
    mdeps = bpy.BlImage.resolve_deps(missing)
    check('packed' not in mdata and mdeps == [],
          "sintético: ruta perdida no viaja packed ni declara dep (DD-27)")

    leftovers = [p for p in cache_dir.rglob("*")
                 if p.is_file() and p.name.startswith("tmp")]
    check(not leftovers, "sintético: sin temporales residuales en la base")


def real_repro(bpy, path, cache_dir):
    section(f"AC-F4-05: repro sobre el .blend real ({path.name})")
    bpy.ops.wm.open_mainfile(filepath=str(path))
    check(True, "real: .blend abierto en background (solo lectura, sin save)")

    packed, external, missing, generated = [], [], [], []
    for img in bpy.data.images:
        if img.packed_file:
            packed.append(img)
        elif img.source == 'GENERATED':
            generated.append(img)
        elif img.source == 'FILE' and img.filepath:
            p = Path(bpy.path.abspath(img.filepath))
            (external if p.is_file() else missing).append(img)
    print(f"  info - inventario: packed={len(packed)} externas_ok={len(external)} "
          f"externas_missing={len(missing)} generated={len(generated)} "
          f"otras={len(bpy.data.images) - len(packed) - len(external) - len(missing) - len(generated)}")

    bad_payload, bad_recv, bad_host = [], [], []
    for img in packed:
        before_path = img.filepath
        data = bpy.BlImage.dump(img)
        blob = data.get('packed')
        if not blob:
            bad_payload.append(img.name)
            continue
        r = recv(bpy, data)
        if not (r.packed_file and r.packed_file.data == blob):
            bad_recv.append(img.name)
        if not (img.packed_file and img.filepath == before_path):
            bad_host.append(img.name)
    check(not bad_payload,
          f"real: las {len(packed)} packed dumpean 'packed' no vacío "
          f"(faltan: {bad_payload[:5]})")
    check(not bad_recv,
          f"real: todos los receptores packed reconstruyen bytes idénticos "
          f"(fallan: {bad_recv[:5]})")
    check(not bad_host,
          f"real: Host packed intacto en todas (fallan: {bad_host[:5]})")

    bad_hash, bad_dest = [], []
    for img in external:
        data = bpy.BlImage.dump(img)
        deps = bpy.BlImage.resolve_deps(img)
        h = data.get('file_hash')
        src = Path(bpy.path.abspath(img.filepath))
        if not h or deps != [src]:
            bad_hash.append(img.name)
            continue
        transfer_deps(bpy, deps)
        r = recv(bpy, data)
        dst = Path(r.filepath)
        if not (dst.name == h + src.suffix and dst.is_file()
                and dst.read_bytes() == src.read_bytes()):
            bad_dest.append(img.name)
    check(not bad_hash,
          f"real: las {len(external)} externas ok llevan file_hash y dep "
          f"(fallan: {bad_hash[:5]})")
    check(not bad_dest,
          f"real: externas ok aterrizan por hash con bytes idénticos "
          f"(fallan: {bad_dest[:5]})")

    bad_missing = []
    for img in missing:
        try:
            data = bpy.BlImage.dump(img)
            deps = bpy.BlImage.resolve_deps(img)
            if 'packed' in data or deps:
                bad_missing.append(img.name)
        except Exception:
            bad_missing.append(img.name)
    check(not bad_missing,
          f"real: las {len(missing)} externas missing no rompen ni viajan "
          f"packed (fallan: {bad_missing[:5]})")
    if missing:
        print("  info - DD-27 (fase 13, known issue): rutas perdidas al mover "
              "carpeta, NO bytes dañados:")
        for img in missing[:20]:
            print(f"         - {img.name}: {img.filepath}")

    bad_gen = []
    for img in generated:
        deps = bpy.BlImage.resolve_deps(img)
        if not (len(deps) == 1 and deps[0].is_file()
                and len(deps[0].stem) == 64):
            bad_gen.append(img.name)
    check(not bad_gen,
          f"real: las {len(generated)} GENERATED exportan por hash al subárbol "
          f"propio (fallan: {bad_gen[:5]})")

    import multi_user.cache as cache
    own = cache.peer_cache_dir()
    rel = own.relative_to(cache_dir)
    check(len(rel.parts) == 2 and own.is_dir(),
          f"real: subárbol propio de dos niveles sin pid ({rel})")


def main():
    workdir = bootstrap()
    import bpy
    import addon_utils
    addon_utils.enable(PACKAGE_NAME, default_set=True, persistent=True)
    ensure_uuid_prop(bpy)
    from multi_user.bl_types.bl_image import BlImage
    from multi_user.bl_types.bl_file import BlFile
    bpy.BlImage = BlImage
    bpy.BlFile = BlFile
    cache_dir = Path(tempfile.mkdtemp(prefix="mu_f4r_data_")) / "cachebase"
    patch_prefs(cache_dir)
    tmp = Path(tempfile.mkdtemp(prefix="mu_f4r_fix_"))

    path = blend_path()
    try:
        synthetic_clean(bpy, tmp, cache_dir)
        if path and path.is_file():
            real_repro(bpy, path, cache_dir)
        else:
            section("AC-F4-05: repro real OMITIDO (sin ruta .blend)")
            print("  info - pasa la ruta tras '--' o MU_REPRO_BLEND para "
                  "medir el .blend real (usa la copia, nunca el original)")
    except Exception:
        traceback.print_exc()
        check(False, "excepción no controlada en el arnés")

    print(f"\n{_checks - len(_failures)}/{_checks} checks passed")
    print("RESULT: PASS" if not _failures else f"RESULT: FAIL ({len(_failures)})")
    shutil.rmtree(workdir, ignore_errors=True)
    shutil.rmtree(cache_dir.parent, ignore_errors=True)
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
