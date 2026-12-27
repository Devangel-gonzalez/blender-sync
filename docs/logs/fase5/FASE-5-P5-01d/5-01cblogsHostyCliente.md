En Constrains.blend

import bpy
pb = bpy.data.objects["Esqueleto"].pose.bones["Hueso"]
c = pb.constraints[0]
print("target=", getattr(c,"target",None), "subtarget=", repr(getattr(c,"subtarget","")), "n=", len(pb.constraints))

> Host

```log
>> target= None subtarget= '' n= 29
```

> Cliente

```log
target= None subtarget= '' n= 29
```
