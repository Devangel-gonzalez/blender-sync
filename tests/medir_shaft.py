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

"""VP-25 / AC-F3-05: medición de escala XZ de DEF-Shaft* y radios de la curva.

Ejecutar DENTRO de cada peer conectado (Host y Cliente, Modos A y B), sin
modificar nada. En la consola de Blender de cada peer:

    exec(open(r"C:\\Users\\israe\\Desktop\\add-on-multi-user-v0.8.2\\tests\\medir_shaft.py").read())

Imprime la escala (longitud de columnas de pose_bone.matrix) de DEF-Shaft_01…07
y los radios de _MCH-Shaft_spline, y un veredicto. Escala XZ normal ≈ 0.98/0.95
(decreciente); el defecto DEF-01 daba 5.5/10.0. Umbral de anomalía: XZ > 2.0.
"""

import bpy
import mathutils

ARM = "JawsHorseCock_Armature"
CURVE = "_MCH-Shaft_spline"


def col_lengths(m):
    return tuple(round(mathutils.Vector((m[0][i], m[1][i], m[2][i])).length, 4)
                 for i in range(3))


def main():
    print("== VP-25 medicion de escala ==")
    obj = bpy.data.objects.get(ARM)
    if obj is None or obj.type != 'ARMATURE':
        print("RESULT: FAIL (armadura '%s' no encontrada)" % ARM)
        return
    anom = False
    found = 0
    for i in range(1, 8):
        pb = None
        for name in ("DEF-Shaft_%02d" % i, "DEF-Shaft_%d" % i):
            pb = obj.pose.bones.get(name)
            if pb is not None:
                break
        if pb is None:
            print("  falta DEF-Shaft_%02d" % i)
            anom = True
            continue
        found += 1
        x, y, z = col_lengths(pb.matrix)
        bad = (x > 2.0 or z > 2.0)
        anom = anom or bad
        print("  %s: X=%s Y=%s Z=%s %s" % (pb.name, x, y, z,
                                           "ANOMALO" if bad else "ok"))
    cur = bpy.data.objects.get(CURVE)
    if cur is not None and cur.type == 'CURVE' and cur.data.splines:
        pts = cur.data.splines[0].bezier_points
        print("  curva puntos=%d radios=%s" % (
            len(pts), [round(p.radius, 4) for p in pts]))
    else:
        print("  curva '%s' no encontrada" % CURVE)
    if found == 0:
        print("RESULT: FAIL (sin huesos DEF-Shaft)")
    elif anom:
        print("RESULT: FAIL (escalado anomalo o huesos ausentes)")
    else:
        print("RESULT: PASS (escala XZ normal, sin 5.5/10)")


main()
