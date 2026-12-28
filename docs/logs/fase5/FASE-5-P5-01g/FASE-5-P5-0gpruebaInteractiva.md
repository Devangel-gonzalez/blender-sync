# Prueba interactiva 4a

```python
import bpy
a = bpy.data.objects["rig"].animation_data.action
print(*sorted(f.data_path for l in a.layers for s in l.strips for b in s.channelbags for f in b.fcurves if "constraints[" in f.data_path), sep="\n")
```

Host

```log
pose.bones["c_eye_target.x"].constraints["Copiar posición"].influence
pose.bones["c_hand_ik.l"].constraints["Subordinar"].influence
```

Cliente

```log
pose.bones["c_eye_target.x"].constraints["Copiar posición"].influence
pose.bones["c_hand_ik.l"].constraints["Subordinar"].influence
```
