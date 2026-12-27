"""Verificacion determinista P5-01c (DD-48 enmienda B): round-trip de constraints de pose.

Ejecutar en Blender 5.2 background DESPUES de reinstalar la extension con P5-01b+P5-01c:
  & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python verifica_constraints_p501d.py

No toca ningun .blend real: crea una armadura sintetica en memoria.
Comprueba: (1) orden de argumentos correcto en BlObject.load; (2) dump_constraints ->
load_constraints reconstruye tipo/orden/target/subtarget/influence; (3) remove-loop
idempotente (re-cargar no duplica); (4) pila vacia -> load no-op sin excepcion.
"""
import inspect
import sys

import bpy

FAIL = []


def check(label, cond):
    print(("  ok   - " if cond else "  FAIL - ") + label)
    if not cond:
        FAIL.append(label)


def main():
    try:
        from bl_ext.user_default.true_level_playblast.bl_types import bl_object as bo
    except ImportError:
        from multi_user.bl_types import bl_object as bo

    src = inspect.getsource(bo.BlObject.load)
    check(
        "orden de argumentos: load_constraints(lista_dumpeada, coleccion)",
        'load_constraints(bone_data["constraints"], target_bone.constraints)' in src,
    )
    check(
        "remove-loop presente (PoseBoneConstraints sin .clear())",
        "constraints.remove(existing)" in inspect.getsource(bo.load_constraints),
    )

    # Armadura sintetica: dos huesos, pose disponible en Object mode.
    arm = bpy.data.armatures.new("VerifArm")
    obj = bpy.data.objects.new("VerifObj", arm)
    bpy.context.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode="EDIT")
    for name in ("src", "dst"):
        eb = arm.edit_bones.new(name)
        eb.head = (0, 0, 0 if name == "src" else 1)
        eb.tail = (0, 0, 1 if name == "src" else 2)
    bpy.ops.object.mode_set(mode="OBJECT")
    pb_src = obj.pose.bones["src"]
    pb_dst = obj.pose.bones["dst"]

    c1 = pb_src.constraints.new("COPY_ROTATION")
    c1.name = "ik_rot"
    c1.target = obj
    c1.subtarget = "dst"
    c1.influence = 0.7
    c2 = pb_src.constraints.new("LIMIT_ROTATION")
    c2.name = "lim"
    c2.use_limit_x = True
    c2.min_x = -0.5
    c2.max_x = 0.5
    c3 = pb_src.constraints.new("COPY_SCALE")
    c3.name = "fk_scale"
    c3.target = obj
    c3.subtarget = "dst"
    c3.influence = 0.0

    dumped = bo.dump_constraints(pb_src.constraints)
    check("dump_constraints devuelve lista de 3 con type", len(dumped) == 3 and all("type" in d for d in dumped))

    bo.load_constraints(dumped, pb_dst.constraints)
    got = list(pb_dst.constraints)
    check("load reconstruye 3 constraints", len(got) == 3)
    check("orden de pila preservado", [c.name for c in got] == ["ik_rot", "lim", "fk_scale"])
    check("tipos preservados", [c.type for c in got] == ["COPY_ROTATION", "LIMIT_ROTATION", "COPY_SCALE"])
    check("influence preservada", [round(c.influence, 3) for c in got] == [0.7, 1.0, 0.0])
    check("target/subtarget por nombre", got[0].target == obj and got[0].subtarget == "dst")
    check("limites preservados", got[1].use_limit_x and abs(got[1].min_x + 0.5) < 1e-6 and abs(got[1].max_x - 0.5) < 1e-6)

    # Idempotencia: re-cargar la misma pila no duplica (remove-loop).
    bo.load_constraints(dumped, pb_dst.constraints)
    check("remove-loop idempotente (sigue 3)", len(pb_dst.constraints) == 3)

    # Pila vacia: load no-op sin excepcion.
    empty = bo.dump_constraints(obj.pose.bones["dst"].constraints)
    pb_src.constraints.new("COPY_LOCATION")
    bo.load_constraints([], pb_src.constraints)
    check("lista vacia limpia la pila sin excepcion", len(pb_src.constraints) == 0)

    print()
    if FAIL:
        print("RESULT: FAIL (%d)" % len(FAIL))
        sys.exit(1)
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
