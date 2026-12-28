# Prueba interactiva 4a

```python
import bpy
o = bpy.data.objects["JawsHorseCock_Armature"]; e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); d = o.animation_data.drivers
print("frame", bpy.context.scene.frame_current, "drivers", len(d), "invalidos", sum(not x.driver.is_valid for x in d))
for n in ("DEF-Shaft_01", "DEF-Shaft_04", "DEF-Shaft_07", "DEF-Ring"): print(n, [round(v, 2) for v in e.pose.bones[n].head], [round(v, 2) for v in e.pose.bones[n].matrix.to_scale()])
```

Host

```log
frame 1 drivers 35 invalidos 0
DEF-Shaft_01 [0.0, 1.14, 1.07] [1.0, 1.0, 1.0]
DEF-Shaft_04 [0.0, 0.92, 1.07] [1.0, 1.0, 1.0]
DEF-Shaft_07 [0.0, 0.7, 1.07] [1.0, 1.0, 1.0]
DEF-Ring [-0.0, 1.11, 1.08] [1.0, 1.0, 1.0]
```

Cliente

```log
frame 1 drivers 35 invalidos 0
DEF-Shaft_01 [0.0, 1.14, 1.07] [1.0, 1.0, 1.0]
DEF-Shaft_04 [0.0, 0.92, 1.07] [1.0, 1.0, 1.0]
DEF-Shaft_07 [0.0, 0.7, 1.07] [1.0, 1.0, 1.0]
DEF-Ring [-0.0, 1.11, 1.08] [1.0, 1.0, 1.0]
```

Host despues de mover

```log
frame 1 drivers 35 invalidos 0
DEF-Shaft_01 [0.0, 1.14, 1.07] [1.0, 1.0, 1.0]
DEF-Shaft_04 [0.0, 0.92, 1.07] [1.0, 1.0, 1.0]
DEF-Shaft_07 [0.0, 0.7, 1.07] [1.0, 1.0, 1.0]
DEF-Ring [-0.0, 1.11, 1.08] [1.0, 1.0, 1.0]
```

Nota, les quite los candados a `DEF-Shaft_04` y al intentar transformarlo en BONE_DATA si se mueven los valores de rotacion y escala, pero en el espacio 3D no se mueve, solo para que lo tengas en cuenta, no es un fallo, asi es el rig original.

Cliente despues de mover

```log
frame 1 drivers 35 invalidos 0
DEF-Shaft_01 [0.0, 1.14, 1.07] [1.0, 1.0, 1.0]
DEF-Shaft_04 [0.0, 0.92, 1.07] [1.0, 1.0, 1.0]
DEF-Shaft_07 [0.0, 0.7, 1.07] [1.0, 1.0, 1.0]
DEF-Ring [-0.0, 1.11, 1.08] [1.0, 1.0, 1.0]
```

Los DEF tienen las rotaciones, escalada y posiciones bloqueadas por diseño (los candados), segun una pagina que vi, los DEF son:
`DEF - bone contributing to deformation`  
Fuente `https://blender.stackexchange.com/questions/49076/what-does-abbreviations-like-def-mch-ctrl-wgt-stands-for-in-rigging`

Aun asi les voy a quitar los candados a `DEF-Shaft_04` para transformarlo con fines de testeo.
