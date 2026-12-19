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

"""Phase 4 verification harness (DD-13 packed images inline, DEF-03).

    blender --background --factory-startup --python tests/test_fase4.py

Covers ORDEN-FASE-4 criteria AC-F4-01 (packed travels inline as packed data,
no cache extraction / no file node), AC-F4-02 (packed without original
filepath, no WindowsPath node) and the Host-integrity part of AC-F4-05
(resolve_deps must not save()/unpack() the Host's packed data).
Packed fixtures are REAL packed FILE images (png on disk -> load -> pack),
the same shape as packed images inside a real .blend; a diagnostic section
prints how Image.pack behaves on GENERATED in this Blender build.
AC-F4-03/04/07 (cache per peer, atomic, own-write purge) land with P4-02;
AC-F4-05/06 + VP-26 (real Horse/Lilia .blend + clean synthetic case, two
peers) with P4-03.
Look for the final `RESULT: PASS` line.
"""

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
    workdir = Path(tempfile.mkdtemp(prefix="mu_f4_"))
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
    """Hermetic preferences: point the cache at a temp dir, no addon prefs."""
    fake = types.SimpleNamespace(
        cache_directory=str(cache_dir),
        clear_memory_filecache=False,
    )
    import multi_user.utils as utils
    import multi_user.bl_types.bl_image as bl_image
    import multi_user.bl_types.bl_file as bl_file
    utils.get_preferences = lambda: fake
    bl_image.get_preferences = lambda: fake
    bl_file.get_preferences = lambda: fake
    return fake


def make_packed(bpy, name, tmp, fill=None):
    """Real packed FILE image: png on disk -> images.load -> pack()."""
    gen = bpy.data.images.new(name + "Src", 8, 8)
    if fill is not None:
        gen.pixels[:] = [fill] * (8 * 8 * 4)
    png = tmp / (name + ".png")
    gen.filepath_raw = str(png)
    gen.file_format = 'PNG'
    gen.save()
    img = bpy.data.images.load(str(png))
    img.pack()
    return img


def diag_pack_semantics(bpy, tmp):
    section("DIAGNÓSTICO (informativo): Image.pack en este Blender")
    g = bpy.data.images.new("DiagGenerated", 4, 4)
    g.pack()
    print(f"  info - GENERATED.pack() -> packed_file={'sí' if g.packed_file else 'NO'}")
    h = bpy.data.images.new("DiagPackData", 4, 4)
    payload = b"\x89PNG\r\n\x1a\n"
    try:
        h.pack(data=payload, data_len=len(payload))
        print(f"  info - GENERATED.pack(data=..) -> packed_file={'sí' if h.packed_file else 'NO'}")
    except Exception as e:
        print(f"  info - GENERATED.pack(data=..) lanzó {type(e).__name__}: {e}")


def test_packed_dump_inline(bpy, tmp):
    section("AC-F4-01: dump transporta los datos empaquetados inline")
    img = make_packed(bpy, "PackedInline", tmp)
    check(img.packed_file is not None,
          "precond: pack() produjo packed_file en el Host sintético (FILE)")
    img.colorspace_settings.name = 'Non-Color'
    data = bpy.BlImage.dump(img)
    check(isinstance(data.get('packed'), bytes) and len(data['packed']) > 0,
          "AC-F4-01: payload lleva 'packed' como bytes no vacíos")
    check(data.get('name') == img.name and list(data['size']) == list(img.size),
          "AC-F4-01: name/size presentes en el payload")
    return img, data


def test_packed_roundtrip(bpy, img, data):
    section("AC-F4-01: load restaura packed sin caché ni fichero externo")
    dst = bpy.BlImage.construct(data)
    bpy.BlImage.load(data, dst)
    check(dst.packed_file is not None,
          "AC-F4-01: el receptor queda empaquetado")
    check(dst.packed_file is not None and dst.packed_file.data == data['packed'],
          "AC-F4-01: bytes empaquetados idénticos tras el roundtrip")
    check(tuple(dst.size) == tuple(img.size),
          "AC-F4-01: size preservado")
    check(dst.filepath_raw == "",
          "AC-F4-01: sin referencia a fichero externo (inmune a mover el .blend)")
    check(dst.colorspace_settings.name == img.colorspace_settings.name,
          "AC-F4-01: colorspace preservado")
    return dst


def test_packed_no_dep_host_intact(bpy, img):
    section("AC-F4-01/05: sin nodo de fichero y Host intacto")
    before_path = img.filepath_raw
    deps = bpy.BlImage.resolve_deps(img)
    check(deps == [],
          f"AC-F4-01: resolve_deps(packed) no declara dependencia (got {deps})")
    check(img.packed_file is not None,
          "AC-F4-05: el Host conserva sus datos empaquetados (sin unpack)")
    check(img.filepath_raw == before_path,
          "AC-F4-05: el Host no ve mutada su ruta")


def test_packed_without_filepath(bpy, tmp):
    section("AC-F4-02: packed sin filepath original")
    img = make_packed(bpy, "PackedNoPath", tmp)
    img.filepath_raw = ""
    data = bpy.BlImage.dump(img)
    deps = bpy.BlImage.resolve_deps(img)
    check(isinstance(data.get('packed'), bytes) and deps == [],
          "AC-F4-02: viaja inline y sin nodo WindowsPath sin UUID")


def test_external_still_file_dep(bpy, tmp):
    section("Frontera: imagen externa real sigue como dependencia de fichero")
    gen = bpy.data.images.new("ExtSrc", 4, 4)
    png = tmp / "ext_real.png"
    gen.filepath_raw = str(png)
    gen.file_format = 'PNG'
    gen.save()
    ext = bpy.data.images.load(str(png))
    data = bpy.BlImage.dump(ext)
    deps = bpy.BlImage.resolve_deps(ext)
    check('packed' not in data,
          "Frontera: externa real no lleva 'packed'")
    check(len(deps) == 1 and Path(deps[0]).is_file(),
          f"Frontera: externa real declara su fichero (got {deps})")


def test_generated_unchanged(bpy, cache_dir):
    section("Frontera: GENERATED sin pack sigue exportando al caché (P4-02)")
    g = bpy.data.images.new("GenUnpacked", 4, 4)
    deps = bpy.BlImage.resolve_deps(g)
    check(len(deps) == 1 and Path(deps[0]).is_file(),
          f"Frontera: generated exporta al caché como hoy (got {deps})")


def test_needs_update_packed_no_disk(bpy, img, cache_dir):
    section("AC-F4-05: needs_update(packed) no escribe a disco")
    before = {p.name for p in cache_dir.iterdir()}
    bpy.BlImage.needs_update(img, bpy.BlImage.dump(img))
    after = {p.name for p in cache_dir.iterdir()}
    check(before == after,
          "AC-F4-05: packed no genera fichero en el caché al evaluar update")


def test_update_replaces_packed(bpy, dst, tmp):
    section("AC-F4-01: ruta update repack sobre datablock existente")
    other = make_packed(bpy, "PackedOther", tmp, fill=1.0)
    data2 = bpy.BlImage.dump(other)
    bpy.BlImage.load(data2, dst)
    check(dst.packed_file is not None and dst.packed_file.data == data2['packed'],
          "AC-F4-01: load sobre existente reemplaza los datos empaquetados")


def test_source_preserved(bpy, tmp, cache_dir):
    section("DD-43: source preservado (MOVIE real, FILE, GENERATED->FILE)")
    from multi_user.bl_types.bl_file import BlFile
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.render.resolution_x = 64
    scene.render.resolution_y = 64
    scene.frame_start = 1
    scene.frame_end = 2
    ifs = scene.render.image_settings
    real_mp4 = True
    try:
        # Blender 4.5+/5.2: el vídeo vive bajo media_type='VIDEO'; el enum
        # IMAGE de file_format ya no ofrece FFMPEG (medido en P4-04).
        if hasattr(ifs, "media_type"):
            ifs.media_type = 'VIDEO'
        ifs.file_format = 'FFMPEG'
        scene.render.ffmpeg.format = 'MPEG4'
        scene.render.ffmpeg.codec = 'H264'
        out = tmp / "clip.mp4"
        scene.render.filepath = str(out)
        bpy.ops.render.render(animation=True)
    except (TypeError, RuntimeError) as e:
        real_mp4 = False
        print(f"  info - render mp4 no disponible ({e}); fixture MOVIE manual")
        g = bpy.data.images.new("MovFallbackSrc", 8, 8)
        g.pixels[:] = [0.4] * (8 * 8 * 4)
        out = tmp / "fallback.png"
        g.filepath_raw = str(out)
        g.file_format = 'PNG'
        g.save()
    mov = bpy.data.images.load(str(out))
    if not real_mp4:
        mov.source = 'MOVIE'
    check(mov.source == 'MOVIE', "precond: medio de vídeo carga como MOVIE")
    data = bpy.BlImage.dump(mov)
    check(data.get('source') == 'MOVIE', "DD-43: dump transporta source MOVIE")
    for dep in bpy.BlImage.resolve_deps(mov):
        fd = BlFile.dump(dep)
        BlFile.load(fd, BlFile.construct(fd))
    r = bpy.BlImage.construct(data)
    bpy.BlImage.load(data, r)
    check(r.source == 'MOVIE', "DD-43: receptor conserva MOVIE")
    h = data.get('file_hash')
    check(bool(h) and Path(r.filepath).name == h + ".mp4"
          and Path(r.filepath).is_file(),
          "DD-43: MOVIE aterriza por hash en el subárbol propio")
    check(r.size[0] > 0 if real_mp4 else Path(r.filepath).is_file(),
          "DD-43: MOVIE del receptor decodifica (size > 0)" if real_mp4
          else "DD-43: MOVIE del receptor con medio transferido (decode en re-sesión)")

    gen = bpy.data.images.new("SrcGenDD43", 8, 8)
    bpy.BlImage.resolve_deps(gen)
    gd = bpy.BlImage.dump(gen)
    gr = bpy.BlImage.construct(gd)
    bpy.BlImage.load(gd, gr)
    check(gr.source == 'FILE' and Path(gr.filepath).is_file(),
          "DD-43: GENERATED viaja como fichero y el receptor queda FILE")

    g2 = bpy.data.images.new("SrcExtDD43", 8, 8)
    g2.pixels[:] = [0.3] * (8 * 8 * 4)
    png = tmp / "ext_dd43.png"
    g2.filepath_raw = str(png)
    g2.file_format = 'PNG'
    g2.save()
    ext = bpy.data.images.load(str(png))
    ed = bpy.BlImage.dump(ext)
    er = bpy.BlImage.construct(ed)
    bpy.BlImage.load(ed, er)
    check(er.source == 'FILE', "DD-43: externa FILE conserva FILE")


def test_image_user_roundtrip(bpy):
    section("AC-F4-08/DD-44: image_user viaja en el nodo de imagen")
    from multi_user.bl_types.bl_material import dump_node, load_node
    mat = bpy.data.materials.new("IU_SRC")
    if not mat.node_tree:
        mat.use_nodes = True
    src = mat.node_tree.nodes.new("ShaderNodeTexImage")
    iu = src.image_user
    iu.frame_duration = 6200
    iu.frame_start = 1
    iu.frame_offset = 5961
    iu.use_cyclic = True
    iu.use_auto_refresh = True
    data = dump_node(src)
    check(isinstance(data.get("image_user"), dict)
          and data["image_user"].get("frame_duration") == 6200,
          "DD-44: dump_node transporta image_user")
    mat2 = bpy.data.materials.new("IU_DST")
    if not mat2.node_tree:
        mat2.use_nodes = True
    load_node(data, mat2.node_tree)
    dst = [n for n in mat2.node_tree.nodes if n.type == 'TEX_IMAGE'][0]
    got = dst.image_user
    check(got.frame_duration == 6200, "DD-44: frame_duration roundtrip")
    check(got.frame_start == 1, "DD-44: frame_start roundtrip")
    check(got.frame_offset == 5961, "DD-44: frame_offset roundtrip")
    check(got.use_cyclic is True, "DD-44: use_cyclic roundtrip")
    check(got.use_auto_refresh is True, "DD-44: use_auto_refresh roundtrip")


def test_local_eye_preserved(bpy):
    section("AC-F4-11/DEF-08: el ojo local sobrevive al unlink/re-link")
    from multi_user.bl_types.bl_collection import load_collection_objects
    col = bpy.data.collections.new("EyeCol")
    bpy.context.scene.collection.children.link(col)
    ob = bpy.data.objects.new("EyeObj", None)
    ob.uuid = "def08-eye-obj"
    col.objects.link(ob)
    ob.hide_set(True)
    load_collection_objects([], col)
    check(ob.name not in col.objects.keys(),
          "DEF-08: unlink de prueba ejecutado (uuid ausente del dump)")
    load_collection_objects([ob.uuid], col)
    check(ob.name in col.objects.keys() and ob.hide_get() is True,
          "DEF-08: tras re-link el ojo local sigue oculto")


def test_local_exclude_preserved(bpy):
    section("AC-F4-11/DEF-08: exclude local sobrevive al re-link de hija")
    from multi_user.bl_types.bl_collection import load_collection_childrens
    parent = bpy.data.collections.new("ExParent")
    bpy.context.scene.collection.children.link(parent)
    child = bpy.data.collections.new("ExChild")
    child.uuid = "def08-ex-child"
    parent.children.link(child)
    lc = bpy.context.view_layer.layer_collection.children["ExParent"]
    lc.children["ExChild"].exclude = True
    load_collection_childrens([], parent)
    load_collection_childrens([child.uuid], parent)
    lc2 = bpy.context.view_layer.layer_collection.children["ExParent"]
    check("ExChild" in lc2.children.keys()
          and lc2.children["ExChild"].exclude is True,
          "DEF-08: tras re-link de la hija el exclude local se preserva")


def test_local_unhide_not_clobbered(bpy):
    section("AC-F4-11/DEF-08: unhide local entre oleadas no se revierte")
    from multi_user.bl_types.bl_collection import load_collection_objects
    col = bpy.data.collections.new("UnhideCol")
    bpy.context.scene.collection.children.link(col)
    ob = bpy.data.objects.new("UnhideObj", None)
    ob.uuid = "def08-unhide-obj"
    col.objects.link(ob)
    ob.hide_set(True)
    load_collection_objects([ob.uuid], col)
    ob.hide_set(False)
    load_collection_objects([ob.uuid], col)
    check(ob.hide_get() is False,
          "DEF-08: el unhide local del usuario entre oleadas se respeta")


def test_collection_load_end_to_end(bpy):
    section("DEF-09: BlCollection.load completo (firma del guard exercised)")
    from multi_user.bl_types.bl_collection import BlCollection
    parent = bpy.data.collections.new("E2EParent")
    parent.uuid = "def09-parent"
    bpy.context.scene.collection.children.link(parent)
    child = bpy.data.collections.new("E2EChild")
    child.uuid = "def09-child"
    parent.children.link(child)
    ob = bpy.data.objects.new("E2EObj", None)
    ob.uuid = "def09-obj"
    parent.objects.link(ob)
    ob.hide_set(True)
    data = BlCollection.dump(parent)
    dst = BlCollection.construct(data)
    BlCollection.load(data, dst)
    check(ob.name in dst.objects.keys() and child.name in dst.children.keys(),
          "DEF-09: load de coleccion restaura objetos e hijas sin TypeError")
    check(ob.hide_get() is True,
          "DEF-09: el ojo local sobrevive al load completo de coleccion")


def main():
    import bpy
    workdir = bootstrap()
    tmp = Path(tempfile.mkdtemp(prefix="mu_f4_data_"))
    cache_dir = tmp / "cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    try:
        ensure_uuid_prop(bpy)
        import multi_user  # noqa: F401  (registers replication types)
        from multi_user.bl_types.bl_image import BlImage
        bpy.BlImage = BlImage
        patch_prefs(cache_dir)
        diag_pack_semantics(bpy, tmp)
        img, data = test_packed_dump_inline(bpy, tmp)
        dst = test_packed_roundtrip(bpy, img, data)
        test_packed_no_dep_host_intact(bpy, img)
        test_packed_without_filepath(bpy, tmp)
        test_external_still_file_dep(bpy, tmp)
        test_generated_unchanged(bpy, cache_dir)
        test_needs_update_packed_no_disk(bpy, img, cache_dir)
        test_update_replaces_packed(bpy, dst, tmp)
        test_source_preserved(bpy, tmp, cache_dir)
        test_image_user_roundtrip(bpy)
        test_local_eye_preserved(bpy)
        test_local_exclude_preserved(bpy)
        test_local_unhide_not_clobbered(bpy)
        test_collection_load_end_to_end(bpy)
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
