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

"""Phase 2 verification harness (identity / adoption, D-39..D-42).

    blender --background --factory-startup --python tests/test_fase2.py

Covers ORDEN-FASE-2 v1.2 criteria with the canonical numbering of §4:
AC-F2-01 UUID identity, AC-F2-02 adoption pass + informe, AC-F2-03 collections/
Actions same route + collection flags (D-39c, P2-02), AC-F2-04 structural guard
+ fingerprint, AC-F2-05 mandatory stamp + file content hash (D-43, P2-02),
AC-F2-06 exact name, AC-F2-07 collision cedes, plus normative AC-03 (no
duplicates), AC-02 (Host intact) and AC-04 (scale tolerance 1e-4). The two-peer
interactive Modos A/B/C are exercised by the maintainer under VP-24 (P2-03).
AC-F2-08/09 (DD-22 topological order, DD-33 no orphans) added by P2-03.

The pure matching core is additionally unit-tested without Blender by
workspace-3/fase2/sim_adoption.py. Look for the final `RESULT: PASS` line.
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
    workdir = Path(tempfile.mkdtemp(prefix="mu_f2_"))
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


def reset_scene(bpy):
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for coll in list(bpy.data.collections):
        bpy.data.collections.remove(coll)
    for action in list(bpy.data.actions):
        bpy.data.actions.remove(action)
    for mesh in list(bpy.data.meshes):
        bpy.data.meshes.remove(mesh)
    for arm in list(bpy.data.armatures):
        bpy.data.armatures.remove(arm)


CUBE = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0),
        (0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1)]


def build_mesh_object(bpy, name="Cube", coords=CUBE):
    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata(coords, [], [])
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def build_armature(bpy, name="Armature", bones=("Bone", "Bone.001")):
    arm = bpy.data.armatures.new(name)
    obj = bpy.data.objects.new(name, arm)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode="EDIT")
    prev = None
    for bname in bones:
        eb = arm.edit_bones.new(bname)
        eb.head = (0, 0, 0 if prev is None else 1)
        eb.tail = (0, 0, 1 if prev is None else 2)
        if prev is not None:
            eb.parent = prev
        prev = eb
    bpy.ops.object.mode_set(mode="OBJECT")
    return obj


def build_action(bpy, obj, name="Action"):
    action = bpy.data.actions.new(name)
    obj.animation_data_create()
    obj.animation_data.action = action
    if bpy.app.version >= (5, 0, 0):
        from bpy_extras import anim_utils
        slot = action.slots.new("OBJECT", obj.name)
        obj.animation_data.action_slot = slot
        cb = anim_utils.action_ensure_channelbag_for_slot(action, slot)
        fc = cb.fcurves.new("location", index=0)
        fc.keyframe_points.add(2)
        fc.keyframe_points[0].co = (1, 0)
        fc.keyframe_points[1].co = (10, 1)
    else:
        fc = action.fcurves.new("location", index=0)
        fc.keyframe_points.add(2)
        fc.keyframe_points[0].co = (1, 0)
        fc.keyframe_points[1].co = (10, 1)
    return action


def build_collection(bpy, name="Collection", objs=()):
    coll = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(coll)
    for o in objs:
        coll.objects.link(o)
    return coll


def counts(bpy):
    return {
        "objects": len(bpy.data.objects),
        "meshes": len(bpy.data.meshes),
        "armatures": len(bpy.data.armatures),
        "collections": len(bpy.data.collections),
        "actions": len(bpy.data.actions),
    }


def host_repository(bpy, rdp):
    """Build the authoritative Host graph from the current scene (stamps UUIDs).

    Dumps each node directly instead of porcelain.commit: commit runs
    compute_delta, and BlScene.compute_delta reads get_preferences().sync_flags
    unguarded. The harness does not register the addon preferences (prefs is
    None), so commit would crash with AttributeError. dump() guards prefs and
    is sufficient to populate node.data for the adoption pass.
    """
    from replication import porcelain
    from replication.repository import Repository
    repo = Repository(rdp=rdp, username="host")
    porcelain.add(repo, bpy.context.scene)
    for node in list(repo.graph.values()):
        if node.instance is not None:
            node.data = rdp.dump(node.instance, stamp_uuid=node.uuid)
    return repo


def client_from_host(bpy, rdp, host):
    """Modo A: a Client repo holding the Host snapshot, locals carry NO uuid."""
    from replication.objects import Node
    from replication.repository import Repository
    from replication.constants import FETCHED
    # strip every local UUID -> a .blend copied before hosting
    for cat in ("objects", "meshes", "armatures", "collections", "actions", "scenes"):
        for db in getattr(bpy.data, cat):
            db.uuid = ""
    client = Repository(rdp=rdp, username="client")
    for hn in host.graph.values():
        node = Node(owner=hn.owner, instance=None, uuid=hn.uuid,
                    data=hn.data, dependencies=list(hn.dependencies or []),
                    state=FETCHED)
        client.do_commit(node)
    return client


def step1_construct(bpy, client, report):
    """Mirror initialize_session Step 1: DD-22 topo order, resolve/construct (D-42).

    Returns the created instances so the DD-33 orphan guard can run afterwards.
    """
    from replication import adoption
    graph = client.graph
    order = adoption.topological_order(
        client.index_sorted,
        lambda u: graph.get(u).dependencies if graph.get(u) else [])
    created = []
    for nid in order:
        node = graph.get(nid)
        if node is None or node.state != 3:
            continue
        if node.instance is None:
            node.instance = client.rdp.resolve(node.data)
        if node.instance is None:
            node.instance = client.rdp.construct(node.data)
            node.instance.uuid = node.uuid
            created.append(node.instance)
            report["created"] += 1
            if getattr(node.instance, "name", None) != node.data.get("name"):
                report["renamed"] += 1
    return created


# --- AC-F2-01: UUID sole identity (resolve uuid-only) -----------------------


def test_uuid_only_resolve(bpy, rdp, adoption):
    section("AC-F2-01: UUID es la única identidad (D-39)")
    reset_scene(bpy)
    obj = build_mesh_object(bpy, "Cube")
    obj.uuid = "host-uuid"
    data = rdp.dump(obj, stamp_uuid="host-uuid")
    check(rdp.resolve(data) is obj, "AC-F2-01: resolve por UUID encuentra el datablock")
    data_other = dict(data, uuid="different-uuid")
    check(rdp.resolve(data_other) is None,
          "AC-F2-01: sin fallback de nombre, un UUID distinto no resuelve (D-39)")
    from multi_user.bl_types.bl_object import BlObject
    from multi_user.bl_types.bl_armature import BlArmature
    check(BlObject.resolve(dict(data, uuid="nope")) is None,
          "AC-F2-01: BlObject.resolve es UUID-only")
    check(BlArmature.resolve({"uuid": "nope", "name": "Armature"}) is None,
          "AC-F2-01: BlArmature.resolve es UUID-only")


# --- AC-F2-02/03/05 + AC-03: Modo A adopts everything -----------------------


def test_modo_a_adoption(bpy, rdp, adoption):
    section("AC-F2-02/03/05 + AC-03: Modo A adopta todo, sin duplicados")
    reset_scene(bpy)
    obj = build_mesh_object(bpy, "Cube")
    arm_obj = build_armature(bpy, "Armature")
    build_action(bpy, obj, "Action")
    build_collection(bpy, "Collection", objs=[obj])
    before = counts(bpy)

    host = host_repository(bpy, rdp)
    host_uuids = {n.uuid: n.data.get("name") for n in host.graph.values()}
    client = client_from_host(bpy, rdp, host)
    report = adoption.run_adoption(client)

    check(report["adopted"] >= 5,
          f"AC-F2-02: informe de adopción (adopted={report['adopted']})")
    check(report["homonym_skipped"] == 0, "AC-F2-02: Modo A sin homónimos rechazados")
    # every local datablock got its Host UUID back (D-43 mandatory stamp)
    stamped = 0
    for cat in ("objects", "meshes", "armatures", "collections", "actions"):
        for db in getattr(bpy.data, cat):
            if db.uuid and db.uuid in host_uuids:
                stamped += 1
    check(stamped >= 5, f"AC-F2-05: UUID del Host estampado en los locales ({stamped})")

    step1_construct(bpy, client, report)
    after = counts(bpy)
    check(after == before,
          f"AC-03: sin duplicados tras apply (before={before}, after={after})")
    check(report["created"] == 0 and report["renamed"] == 0,
          "AC-F2-02: Modo A actualiza in situ, 0 creados / 0 renombrados")
    # object still points at its adopted mesh (no dangling pointer)
    cube = bpy.data.objects.get("Cube")
    check(cube is not None and cube.data is bpy.data.meshes.get("CubeMesh"),
          "AC-03: el objeto conserva su malla adoptada (puntero intacto)")
    check(bpy.data.collections.get("Collection") is not None
          and bpy.data.collections.get("Collection.001") is None,
          "AC-F2-03: colección adoptada, sin Collection.001 (D-39c)")
    check(bpy.data.actions.get("Action") is not None
          and bpy.data.actions.get("Action.001") is None,
          "AC-F2-03: Action adoptada, sin Action.001 (D-39c)")


# --- AC-F2-04: structural guard O(1) + 32-coord fingerprint -----------------


def test_structural_guard(bpy, rdp, adoption):
    section("AC-F2-04: guard estructural O(1) + huella de 32 coords (D-39d)")
    fp = adoption.sample_fingerprint(CUBE)
    check(len(fp) <= 32, "AC-F2-04: huella acotada a 32 coordenadas")
    big = [(i, i, i) for i in range(200)]
    check(len(adoption.sample_fingerprint(big)) == 32,
          "AC-F2-04: malla grande muestrea exactamente 32")
    near = [(x + 5e-5, y, z) for x, y, z in CUBE]
    far = [(x + 2e-4, y, z) for x, y, z in CUBE]
    check(adoption.fingerprints_match(fp, adoption.sample_fingerprint(near)),
          "AC-04: huella tolera ruido < 1e-4")
    check(not adoption.fingerprints_match(fp, adoption.sample_fingerprint(far)),
          "AC-04: huella rechaza diferencia > 1e-4")
    check(adoption.structural_match("Mesh", {"vertex_count": 8, "fingerprint": fp},
                                    {"vertex_count": 4, "fingerprint": fp}) is False,
          "AC-F2-04: guard O(1) rechaza distinto nº de vértices")
    check(adoption.structural_match("Armature", {"bone_names": frozenset({"Bone"})},
                                    {"bone_names": frozenset({"Other"})}) is False,
          "AC-F2-04: guard de armadura por nombres de huesos")


# --- AC-F2-04 + AC-F2-07: Modo C homonyms, remote cedes ---------------------


def test_modo_c_homonym(bpy, rdp, adoption):
    section("AC-F2-04/07: Modo C homónimos no se fusionan; el remoto cede (D-42)")
    reset_scene(bpy)
    obj = build_mesh_object(bpy, "Cube", coords=CUBE)  # 8 verts
    build_collection(bpy, "Collection", objs=[obj])
    host = host_repository(bpy, rdp)  # Host snapshot describes the 8-vert mesh
    host_mesh_uuid = next(n.uuid for n in host.graph.values()
                          if n.data.get("type_id") == "Mesh")
    # Shrink the LOCAL mesh to 4 verts: same exact name, different structure.
    local_mesh = bpy.data.meshes["CubeMesh"]
    local_mesh.clear_geometry()
    local_mesh.from_pydata(CUBE[:4], [], [])
    local_mesh.update()
    client = client_from_host(bpy, rdp, host)  # strips local UUIDs (Modo A copy)
    report = adoption.run_adoption(client)
    check(local_mesh.uuid == "",
          "AC-F2-04: homónimo estructuralmente distinto NO adoptado (D-39d)")
    check(report["homonym_skipped"] >= 1,
          f"AC-F2-04: informe cuenta el homónimo rechazado ({report['homonym_skipped']})")
    step1_construct(bpy, client, report)
    check(local_mesh.name == "CubeMesh",
          "AC-F2-07/D-42: el local conserva su nombre exacto")
    remote = bpy.data.meshes.get("CubeMesh.001")
    check(remote is not None,
          "AC-F2-07/D-42: el remoto cede a CubeMesh.001")
    check(remote is not None and remote.uuid == host_mesh_uuid,
          "AC-F2-05/D-43: el remoto construido lleva el UUID del Host")


# --- AC-F2-06: exact name, no normalization ---------------------------------


def test_exact_name(bpy, rdp, adoption):
    section("AC-F2-06: nombre exacto sin normalizar espacios (DD-36)")
    check(adoption.exact_name("Eyes ") == "Eyes ",
          "AC-F2-06: 'Eyes ' conserva el espacio final")
    reset_scene(bpy)
    obj = build_mesh_object(bpy, "Eyes ")
    obj.uuid = ""
    host = host_repository(bpy, rdp)
    client = client_from_host(bpy, rdp, host)
    report = adoption.run_adoption(client)
    eyed = bpy.data.objects.get("Eyes ")
    check(eyed is not None and eyed.uuid in {n.uuid for n in host.graph.values()},
          "AC-F2-06: el objeto 'Eyes ' se adopta por nombre exacto")
    check(bpy.data.objects.get("Eyes") is None,
          "AC-F2-06: no se crea una variante normalizada 'Eyes'")


# --- AC-02: Host intact ------------------------------------------------------


def test_host_intact(bpy, rdp, adoption):
    section("AC-02: la adopción no altera los datos del Host")
    reset_scene(bpy)
    build_mesh_object(bpy, "Cube")
    build_collection(bpy, "Collection")
    host = host_repository(bpy, rdp)
    snapshot = {n.uuid: dict(n.data) for n in host.graph.values()}
    client = client_from_host(bpy, rdp, host)
    adoption.run_adoption(client)
    unchanged = all(dict(n.data) == snapshot[n.uuid] for n in host.graph.values())
    check(unchanged, "AC-02: los datos del Host permanecen intactos tras la adopción")
    check(all(n.data.get("uuid") == n.uuid for n in host.graph.values()),
          "AC-02: el Host nunca se renombra ni re-UUID (INV-2/3)")


# --- AC-F2-03: collection flags preserved (D-39c, P2-02) ---------------------


def test_collection_flags(bpy, rdp, adoption):
    section("AC-F2-03: flags de colección preservados (D-39c)")
    from multi_user.bl_types.bl_collection import BlCollection
    reset_scene(bpy)
    coll = bpy.data.collections.new("FlagsColl")
    coll.hide_viewport = True
    coll.hide_render = True
    coll.hide_select = True
    coll.color_tag = 'COLOR_03'
    data = BlCollection.dump(coll)
    check(data.get("hide_viewport") is True, "AC-F2-03: el dump vuelca hide_viewport")
    check(data.get("hide_render") is True, "AC-F2-03: el dump vuelca hide_render")
    check(data.get("hide_select") is True, "AC-F2-03: el dump vuelca hide_select")
    check(data.get("color_tag") == 'COLOR_03', "AC-F2-03: el dump vuelca color_tag")
    fresh = bpy.data.collections.new("FlagsColl_dst")
    BlCollection.load(data, fresh)
    check(fresh.hide_viewport is True and fresh.hide_render is True,
          "AC-F2-03: load preserva hide_viewport/hide_render")
    check(fresh.hide_select is True and fresh.color_tag == 'COLOR_03',
          "AC-F2-03: load preserva hide_select/color_tag")


# --- AC-F2-05: file dependency identified by content hash (D-43, P2-02) ------


def test_file_content_hash(bpy, rdp, adoption):
    section("AC-F2-05: ficheros identificados por hash de contenido (D-43)")
    h = adoption.file_content_hash(b"true level")
    check(h == adoption.file_content_hash(b"true level"),
          "AC-F2-05: mismo contenido -> mismo hash")
    check(h != adoption.file_content_hash(b"true level!"),
          "AC-F2-05: contenido distinto -> hash distinto")
    check(len(h) == 64, "AC-F2-05: hash SHA-256 hex de 64 caracteres")
    from multi_user.bl_types.bl_file import BlFile
    tmp = Path(tempfile.gettempdir()) / "tl_f2_hash.bin"
    tmp.write_bytes(b"contenido de prueba")
    data = BlFile.dump(tmp)
    check(data.get("hash") == adoption.file_content_hash(b"contenido de prueba"),
          "AC-F2-05: BlFile.dump incluye el hash de contenido")
    tmp.write_bytes(b"contenido cambiado")
    data2 = BlFile.dump(tmp)
    check(data2.get("hash") != data.get("hash"),
          "AC-F2-05: el hash cambia al cambiar el contenido")
    tmp.unlink(missing_ok=True)


# --- AC-F2-08: topological order, parents before children (DD-22, P2-03) -----


def test_topological_order(bpy, rdp, adoption):
    section("AC-F2-08: orden topológico padres antes que hijos (DD-22)")
    deps = {"child": ["parent", "mesh"], "parent": [], "mesh": []}
    order = adoption.topological_order(["child", "parent", "mesh"], lambda u: deps[u])
    check(order.index("parent") < order.index("child"),
          "AC-F2-08: el padre precede al hijo en el orden topológico")
    check(order.index("mesh") < order.index("child"),
          "AC-F2-08: la dependencia (malla) precede al dependiente")
    reset_scene(bpy)
    parent = build_mesh_object(bpy, "Parent")
    child = build_mesh_object(bpy, "Child")
    child.parent = parent
    host = host_repository(bpy, rdp)
    graph = host.graph
    order = adoption.topological_order(
        host.index_sorted, lambda u: graph.get(u).dependencies if graph.get(u) else [])
    puuid = next(n.uuid for n in host.graph.values() if n.data.get("name") == "Parent")
    cuuid = next(n.uuid for n in host.graph.values() if n.data.get("name") == "Child")
    check(order.index(puuid) < order.index(cuuid),
          "AC-F2-08: en la escena real, Parent se aplica antes que Child")


# --- AC-F2-09: no orphaned created datablocks (DD-33, P2-03) -----------------


def test_no_orphans(bpy, rdp, adoption):
    section("AC-F2-09: prohibido orphanados (DD-33)")
    from replication import porcelain
    reset_scene(bpy)
    rig = bpy.data.objects.new("Rig", None)  # empty, NOT linked to any collection
    child = build_mesh_object(bpy, "Child")
    child.parent = rig
    host = host_repository(bpy, rdp)
    check(any(n.data.get("name") == "Rig" for n in host.graph.values()),
          "AC-F2-09: el orphanado Rig está en el grafo del Host (parent de Child)")
    reset_scene(bpy)  # Cliente sin locales coincidentes -> Rig se CONSTRUYE
    client = client_from_host(bpy, rdp, host)
    report = adoption.run_adoption(client)
    created = step1_construct(bpy, client, report)
    for nid in client.heads:
        porcelain.apply(client, nid)
    for orphan in adoption.orphaned_objects(created):
        bpy.data.objects.remove(orphan)
    check(bpy.data.objects.get("Rig") is None,
          "AC-F2-09: el orphanado Rig no queda creado (DD-33)")
    check(bpy.data.objects.get("Child") is not None,
          "AC-F2-09: el objeto vinculado Child sí existe")
    reset_scene(bpy)
    linked = build_mesh_object(bpy, "Linked")
    unlinked = bpy.data.objects.new("Unlinked", None)
    orph = adoption.orphaned_objects([linked, unlinked])
    check(unlinked in orph and linked not in orph,
          "AC-F2-09: orphaned_objects detecta el no vinculado, no el vinculado")


def main():
    import bpy
    workdir = bootstrap()
    try:
        ensure_uuid_prop(bpy)
        import multi_user
        from multi_user import bl_types
        from replication import adoption
        rdp = bl_types.get_data_translation_protocol()
        test_uuid_only_resolve(bpy, rdp, adoption)
        test_modo_a_adoption(bpy, rdp, adoption)
        test_structural_guard(bpy, rdp, adoption)
        test_modo_c_homonym(bpy, rdp, adoption)
        test_exact_name(bpy, rdp, adoption)
        test_host_intact(bpy, rdp, adoption)
        test_collection_flags(bpy, rdp, adoption)
        test_file_content_hash(bpy, rdp, adoption)
        test_topological_order(bpy, rdp, adoption)
        test_no_orphans(bpy, rdp, adoption)
    except Exception:
        traceback.print_exc()
        _failures.append("exception")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    print(f"\n{_checks - len(_failures)}/{_checks} checks passed")
    if _failures:
        print("RESULT: FAIL")
        for f in _failures:
            print("  -", f)
        sys.exit(1)
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
