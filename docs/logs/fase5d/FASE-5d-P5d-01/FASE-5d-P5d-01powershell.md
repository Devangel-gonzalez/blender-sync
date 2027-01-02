```powershell
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git fetch origin
>>
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git rev-parse HEAD; git rev-parse origin/main
>>
65b6c40388b7c6fbe5ce2f72c39a31f1d8cf8c87
65b6c40388b7c6fbe5ce2f72c39a31f1d8cf8c87
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git status --short
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git apply --check patches\P5d-01.patch
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git apply patches\P5d-01.patch
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git status --short
 M bl_types/bl_scene.py
 M operators.py
 M preferences.py
 M timers.py
 M ui.py
?? follow.py
?? tests/test_fase5d.py
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --factory-startup --command extension build
building: true_level_playblast-1.0.0.zip
complete
created: ".\true_level_playblast-1.0.0.zip", 438870
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2>
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> $log = "docs\logs\fase5d\FASE-5d-P5d-01"
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> mkdir $log -Force


    Directorio: C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\docs\logs\fase5d


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----     02/01/2027  06:40 a. m.                FASE-5d-P5d-01


PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> foreach ($t in "test_fase5d","test_fase5c","test_fase5b","test_fase5","test_live_sync","test_fase1b","test_fase1c","test_fase1d","test_fase2","test_fase3","test_fase4","test_fase4_cache","test_fase4_repro") {
>>   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python "tests/$t.py" 2>&1 | Tee-Object -FilePath "$log\$t.log"
>> }
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f5d_0us5lgnk\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f5d_0us5lgnk\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f5d_0us5lgnk\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})
00:02.953  cycles           | WARNING CUEW initialization failed: Error opening the library
00:02.953  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:02.968  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:02.968  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.000  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.000  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.000  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.000  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.000  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.000  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.015  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.015  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.015  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.015  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.015  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.015  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.031  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.031  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.031  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.031  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.047  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.047  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.047  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.047  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.047  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.047  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.047  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.047  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.047  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.047  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.062  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.062  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.062  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.062  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.062  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.062  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.078  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.078  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.078  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.078  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.078  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.078  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.078  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.093  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.093  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.093  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.093  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.093  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.093  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.093  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.109  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.109  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.109  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.109  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.109  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.109  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.109  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.109  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.109  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.109  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.125  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.125  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.125  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.140  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.140  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.140  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.140  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.140  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.156  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.156  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.156  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.156  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.156  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.156  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.156  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.156  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.156  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.172  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.172  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.172  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.187  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.187  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.187  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.187  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.187  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.187  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.203  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.218  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.218  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.218  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.218  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.218  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.218  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.234  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.234  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.250  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.265  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.265  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.265  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.265  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.265  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.265  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.281  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.281  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.281  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.281  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.281  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.297  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.297  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.297  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.297  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.297  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.297  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.297  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.312  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.312  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.312  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.312  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.312  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.312  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.312  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.312  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.328  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.328  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.328  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.328  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.328  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.328  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.328  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.343  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.343  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.343  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.343  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.343  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.359  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.359  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.359  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.359  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.359  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.359  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.375  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.375  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.375  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.375  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.375  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.375  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.375  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.375  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.375  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.390  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.390  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.390  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.406  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.406  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.406  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.406  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.406  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.406  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.406  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.406  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.422  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.437  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.437  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.437  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.437  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.437  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.453  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.453  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.453  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.468  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.468  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.468  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.468  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.468  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.468  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.468  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.468  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.468  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.468  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.484  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.484  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.484  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.484  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.484  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.484  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.484  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.484  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.500  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.500  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.500  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.500  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.500  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.500  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.515  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.515  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.515  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.515  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.515  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.531  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.531  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.531  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.531  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.531  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.531  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.547  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.547  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.547  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.547  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.547  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.547  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.547  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.547  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.547  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.562  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.562  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.562  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.578  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.578  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.578  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.578  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.578  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.578  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.578  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.578  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.593  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.609  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.609  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.609  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.609  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.609  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.609  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.656  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.656  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.656  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.656  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.656  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.656  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.656  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.656  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.672  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.672  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.672  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.672  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.687  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.687  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.687  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.687  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.687  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.687  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.687  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.687  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.703  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.718  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.718  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.718  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.718  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.734  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.734  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.734  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.750  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.765  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.765  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.765  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.781  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.781  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.781  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.781  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.781  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.797  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.797  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.797  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.797  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.797  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.797  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.797  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.797  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.812  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.812  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.812  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.812  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.812  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.828  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.828  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.828  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.828  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.828  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.828  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.828  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.828  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.843  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.843  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.843  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.843  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.843  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.843  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.843  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.859  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.859  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.859  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.859  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.859  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.859  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.875  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.875  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.875  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.875  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.875  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.875  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.890  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.890  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.890  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.890  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.890  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'
00:03.906  bpy.rna          | WARNING current value '9' matches no enum in 'View3DShading', '(null)', 'studio_light'

=== Los ajustes de render: todos los de este Blender (AC 05, 23, 24) ===
  ok   - viaja eevee.use_raytracing
  ok   - viaja eevee.use_fast_gi
  ok   - viaja eevee.ray_tracing_options.trace_max_roughness
  ok   - viaja cycles.preview_samples
  ok   - viaja cycles.use_light_tree
  ok   - viaja view_settings.use_white_balance
  ok   - viaja view_settings.exposure
  ok   - viaja display_settings.display_device
  ok   - viaja render.resolution_x
  ok   - viaja render.film_transparent
  ok   - viaja render.use_motion_blur
  ok   - viaja display.shading.light
  ok   - no viaja lo de cada ordenador: []
  ok   - cambiados 259 ajustes en el Host
  ok   - el Cliente los tiene todos igual: {}
  ok   - y los sigue
  ok   - los de EEVEE viajan aunque el motor sea Cycles

=== Un color con los mismos n├║meros en otro orden tambi├®n llega ===
  ok   - el color del Host

=== Las curvas de color y del desenfoque (AC 23) ===
  ok   - con sus puntos y sus asas
  ok   - la del desenfoque
  ok   - y al quitar un punto
  ok   - sin dejar de seguirlos
  ok   - cambiar una curva en el Cliente apaga el interruptor

=== Simplificar llega una vez y la regi├│n, nunca (AC 25, 36) ===
  ok   - al entrar, Simplificar es el del Host
  ok   - y no hay regi├│n
  ok   - despu├®s es del Cliente
  ok   - la regi├│n que dibuj├│, tambi├®n
  ok   - y sigue lo dem├ís

=== Se sigue hasta que el Cliente lo cambia (AC 01 a 03, 06, 19) ===
  ok   - follow_frame_range, frame_start
  ok   - follow_frame_range, frame_start, antes de que mire el temporizador
  ok   - follow_frame_range, frame_end
  ok   - follow_frame_range, frame_end, antes de que mire el temporizador
  ok   - follow_frame_range, frame_step
  ok   - follow_frame_range, frame_step, antes de que mire el temporizador
  ok   - follow_frame_rate, fps
  ok   - follow_frame_rate, fps, antes de que mire el temporizador
  ok   - follow_render_settings, resolution_x
  ok   - follow_render_settings, resolution_x, antes de que mire el temporizador
  ok   - follow_render_settings, samples
  ok   - follow_render_settings, samples, antes de que mire el temporizador
  ok   - follow_render_settings, exposure
  ok   - follow_render_settings, exposure, antes de que mire el temporizador

=== Cada sesi├│n empieza con los valores de f├íbrica (AC 18) ===
  ok   - los cuatro interruptores
  ok   - y las dos opciones antiguas ya no existen

=== La c├ímara activa la decide cada Cliente (AC 04) ===
  ok   - al entrar, la del Host
  ok   - despu├®s no cambia con la del Host
  ok   - al activarlo, toma la del Host
  ok   - y la sigue
  ok   - elegir otra lo apaga
  ok   - y se queda la del Cliente
  ok   - tambi├®n si el Host no tiene ninguna

=== Los marcadores con c├ímara mandan (AC 07, 27, 28) ===
  ok   - la misma c├ímara que elige Blender: []
  ok   - un corte del Host no cambia lo que env├¡a
  ok   - al entrar, el Cliente ve la de su fotograma
  ok   - un corte no apaga el interruptor
  ok   - un marcador nuevo se ve al momento
  ok   - borrarlos todos los borra
  ok   - y vuelve a mandar Follow active camera
  ok   - con el interruptor apagado, mandan los marcadores igual

=== Un ajuste animado no es una decisi├│n del Cliente ===
  ok   - el Host no env├¡a la escena por moverse en el tiempo
  ok   - el Cliente lo anima
  ok   - sin apagar el interruptor
  ok   - otro ajuste s├¡ lo apaga

=== Un ajuste cambiado por un script sale solo (AC 23) ===
  ok   - sin cambios no publica
  ok   - con uno de Cycles, una vez
  ok   - el dispositivo no cuenta

=== Lo que un ordenador no tiene no lo detiene ===
  ok   - llega lo dem├ís, y se sigue siguiendo

67/67 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f5c_t7oh40ex\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f5c_t7oh40ex\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f5c_t7oh40ex\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})
00:03.406  cycles           | WARNING CUEW initialization failed: Error opening the library
Traceback (most recent call last):
  File "C:\Users\israe\AppData\Local\Temp\mu_f5c_wheel_bfm4039j\replication\server.py", line 933, in <module>
    cli()
    ~~~^^
  File "C:\Users\israe\AppData\Local\Temp\mu_f5c_wheel_bfm4039j\replication\server.py", line 907, in cli
    handler = logging.FileHandler(args.log_file, mode="w")
  File "C:\Program Files\Blender Foundation\Blender 5.2\5.2\python\Lib\logging\__init__.py", line 1219, in __init__
    StreamHandler.__init__(self, self._open())
                                 ~~~~~~~~~~^^
  File "C:\Program Files\Blender Foundation\Blender 5.2\5.2\python\Lib\logging\__init__.py", line 1248, in _open
    return open_func(self.baseFilename, self.mode,
                     encoding=self.encoding, errors=self.errors)
FileNotFoundError: [Errno 2] No such file or directory:
'C:\\Users\\israe\\AppData\\Local\\Temp\\mu_f5c_log_b4icjtq5\\no\\existe\\multiuser_server.log'

=== P5c-05 ┬À Cualquier clave de sesion y cualquier contrase├▒a (AC-F5C-17) ===
  ok   - la clave de sesion puede empezar por 64 caracteres
  ok   - la clave llega al servidor con los 64
  ok   - y la contrase├▒a tambien
  ok   - y las contrase├▒as raras, con una clave que es todo guiones

=== P5c-05 ┬À 20 arranques seguidos, en el mismo puerto (AC-F5C-17 y 26) ===
  ok   - 20 de 20, sin pausa entre uno y otro
  ok   - el mas lento tardo 0.9 s

=== P5c-05 ┬À Con los ajustes de Python de otros programas (AC-F5C-26) ===
  ok   - la sesion se abre y sigue abierta

=== P5c-05 ┬À Si el servidor no arranca, el Host lo dice enseguida (AC-F5C-26) ===
  ok   - dice que el servidor no pudo arrancar: The server could not start (code 1). The system console says why
  ok   - en 0.5 s, sin esperar los 5
  ok   - y la sesion queda cerrada
  ok   - se puede volver a hostear
  ok   - otro hostea
  ok   - quien hosteo antes puede entrar despues como Cliente
  ok   - y sigue dentro
  ok   - al cerrar el Host, el Cliente lo sabe: Server lost

=== P5c-05 ┬À Un puerto ocupado (AC-F5C-26) ===
  ok   - el primero hostea
  ok   - al segundo se le dice que el puerto esta ocupado: Port 21500 is already in use by another session or program. Close it or choose another port
  ok   - en 0.0 s
  ok   - y no deja nada a medias
  ok   - la sesion del primero sigue igual, con el solo
  ok   - ocupado por otro programa: Port 21500 is already in use by another session or program. Close it or choose another port
  ok   - con el puerto libre, hostea
  ok   - si el sistema no deja abrir el puerto, se dice
  ok   - si solo niega la direccion local, que el servidor no abre, no
  ok   - dos servidores no pueden compartir un puerto

=== P5c-05 ┬À El latido no da la sesion por perdida antes de tiempo (AC-F5C-26) ===
  ok   - si se le despierta sin mensaje, sigue esperando
  ok   - si la conexion se cierra, no
  ok   - con medio mensaje, sigue esperando el resto
  ok   - y contesta cuando llega entero
  ok   - si el servidor cierra, el latido termina
  ok   - y si calla, termina pasado el plazo

=== P5c-05 ┬À Si Blender se cierra de golpe, no deja nada atras ===
  ok   - un Host en su propio proceso: open
  ok   - entra un Cliente
  ok   - el Host se cierra de golpe y el Cliente lo sabe en 0.0 s: Server lost
  ok   - su servidor termina y suelta el puerto
  ok   - y se puede volver a hostear
  ok   - entra un Cliente en su propio proceso: ['cliente', 'host']
  ok   - se cierra de golpe y el Host deja de verlo en 5.0 s: ['host']
  ok   - y puede volver a entrar con su nombre

=== P5c-05 ┬À Si uno se cae justo cuando se le escribe, los demas siguen ===
  ok   - en 4 casos, el servidor sigue leyendo a los otros

=== P5c-01: cada tipo en su archivo (AC-F5C-21) ===
  ok   - pose: sus dos mitades cumplen el contrato
  ok   - pose: en su propio archivo
  ok   - object_transform: sus dos mitades cumplen el contrato
  ok   - object_transform: en su propio archivo
  ok   - action_keys: sus dos mitades cumplen el contrato
  ok   - action_keys: en su propio archivo
  ok   - un archivo por tipo
  ok   - ninguno hereda de otro
  ok   - live_sync.py no nombra ningun tipo
  ok   - handlers.py no nombra ningun tipo
  ok   - client_undo.py no nombra ningun tipo
  ok   - ContinuousActionPushTimer ya no existe (D-12)
  ok   - nadie busca el WindowManager por su nombre (D-13)
  ok   - is_host funciona sin ese nombre
  ok   - y encuentra los ajustes de la sesion

=== P5c-01: un tipo nuevo funciona con registrarlo (AC-F5C-22) ===
  ok   - el Host envia sus cambios
  ok   - sin pasar por una pose
  ok   - el Cliente los muestra
  ok   - Ctrl+Z sabe que son del Host
  ok   - una Action que llega no le afecta
  ok   - y se retira con todos los demas
  ok   - apagar el canal lo retira
  ok   - y detiene al Host

=== P5c-03: que viaja, y cuando (AC-F5C-05 y 06) ===
  ok   - objeto: al seleccionarlo
  ok   - con los campos del SRS 5.7, y sin matrix_basis
  ok   - al moverlo, cambiar de fotograma y seleccionar otro, en un mensaje
  ok   - solo el que se mueve
  ok   - quietos no se reenvian
  ok   - salvo un envio completo por segundo
  ok   - y al momento si entra otro Cliente
  ok   - se sabe de que objetos es
  ok   - y al deseleccionar
  ok   - huesos: al seleccionarlos
  ok   - con los campos del SRS 5.7, y sin matrix_basis
  ok   - solo el que se mueve, y sin perder vueltas
  ok   - y al salir del modo Pose

=== P5c-01: un solo sitio para el keyframe temporal (AC-F5C-28) ===
  ok   - pose.py no sabe donde se escribe
  ok   - object_transform.py no sabe donde se escribe
  ok   - pose sin Action: el keyframe esta en el fotograma del Host
  ok   - pose sin Action: escrito donde toca
  ok   - pose sin Action: se retira el suyo, y quedan 9
  ok   - pose sin Action: se retira el suyo, y quedan 0
  ok   - pose sin Action: al terminar no queda nada
  ok   - pose con Action: el keyframe esta en el fotograma del Host
  ok   - pose con Action: escrito donde toca
  ok   - pose con Action: se retira el suyo, y quedan 9
  ok   - pose con Action: se retira el suyo, y quedan 0
  ok   - pose con Action: al terminar no queda nada
  ok   - object_transform sin Action: el keyframe esta en el fotograma del Host
  ok   - object_transform sin Action: escrito donde toca
  ok   - object_transform sin Action: se retira el suyo, y quedan 0
  ok   - object_transform sin Action: al terminar no queda nada
  ok   - object_transform con Action: el keyframe esta en el fotograma del Host
  ok   - object_transform con Action: escrito donde toca
  ok   - object_transform con Action: se retira el suyo, y quedan 0
  ok   - object_transform con Action: al terminar no queda nada

=== P5c-02: las curvas quedan identicas (AC-F5C-01) ===
  ok   - pose FREE: uno solo, y en cada fotograma
  ok   - pose FREE: puntos, asas y forma como estaban
  ok   - object_transform FREE: uno solo, y en cada fotograma
  ok   - object_transform FREE: puntos, asas y forma como estaban
  ok   - pose ALIGNED: uno solo, y en cada fotograma
  ok   - pose ALIGNED: puntos, asas y forma como estaban
  ok   - object_transform ALIGNED: uno solo, y en cada fotograma
  ok   - object_transform ALIGNED: puntos, asas y forma como estaban
  ok   - pose VECTOR: uno solo, y en cada fotograma
  ok   - pose VECTOR: puntos, asas y forma como estaban
  ok   - object_transform VECTOR: uno solo, y en cada fotograma
  ok   - object_transform VECTOR: puntos, asas y forma como estaban
  ok   - pose AUTO: uno solo, y en cada fotograma
  ok   - pose AUTO: puntos, asas y forma como estaban
  ok   - object_transform AUTO: uno solo, y en cada fotograma
  ok   - object_transform AUTO: puntos, asas y forma como estaban
  ok   - pose AUTO_CLAMPED: uno solo, y en cada fotograma
  ok   - pose AUTO_CLAMPED: puntos, asas y forma como estaban
  ok   - object_transform AUTO_CLAMPED: uno solo, y en cada fotograma
  ok   - object_transform AUTO_CLAMPED: puntos, asas y forma como estaban
  ok   - FREE: movido se ve igual que insertado
  ok   - ALIGNED: movido se ve igual que insertado
  ok   - VECTOR: movido se ve igual que insertado
  ok   - AUTO: movido se ve igual que insertado
  ok   - AUTO_CLAMPED: movido se ve igual que insertado

=== P5c-02: el keyframe temporal se mueve (AC-F5C-02 a 04) ===
  ok   - al cambiar de fotograma no se borra ni se crea
  ok   - el mismo dato otra vez no escribe nada
  ok   - si algo lo borra, vuelve en un segundo

=== P5c-02: keyframes en fotogramas con decimales (AC-F5C-32) ===
  ok   - el de 10.3 no se toca con el Host en el 10
  ok   - y al terminar todo esta como estaba

=== P5c-02: sin Action vuelve a su sitio (AC-F5C-29) ===
  ok   - pose: sigue al Host
  ok   - pose: al deseleccionar, vuelve
  ok   - pose: tambien si se descarta
  ok   - pose: si llega el dato definitivo, queda ese
  ok   - pose: con un keyframe del Host, manda ese
  ok   - object_transform: sigue al Host
  ok   - object_transform: al deseleccionar, vuelve
  ok   - object_transform: tambien si se descarta
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5c.py:1320: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  material.use_nodes = True
06:41:27 SERVER WARNING  Live Sync: different add-ons. Host: 0.9 (live format 2). This Client: 1.0.0 (live format 2).
Install the same version on both.
06:41:27 SERVER WARNING  Live Sync: different add-ons. Host: 1.0.0 (live format 99). This Client: 1.0.0 (live format
2). You can stay in the session, but what the Host is editing is not shown live until both have the same version.
06:41:27 SERVER WARNING  Live Sync: different add-ons. Host: older (live format unknown). This Client: 1.0.0 (live
format 2). You can stay in the session, but what the Host is editing is not shown live until both have the same
version.
06:41:32 SERVER WARNING  Live Sync: the keyframes of accion did not arrive; going back to the last ones received
  ok   - object_transform: si llega el dato definitivo, queda ese
  ok   - object_transform: con un keyframe del Host, manda ese

=== P5c-02c: arrastrar el keyframe temporal en el Cliente ===
  ok   - a un sitio libre: solo queda el del Host
  ok   - a un sitio libre: al deseleccionar, como estaba
  ok   - y a otro valor: solo queda el del Host
  ok   - y a otro valor: al deseleccionar, como estaba
  ok   - encima de otro keyframe: solo queda el del Host
  ok   - encima de otro keyframe: al deseleccionar, como estaba
  ok   - desde encima de otro: solo queda el del Host
  ok   - desde encima de otro: al deseleccionar, como estaba
  ok   - sin Action, tampoco queda copia
  ok   - y al deseleccionar no queda nada

=== P5c-02b: la seleccion de keyframes del Cliente ===
  ok   - nada seleccionado, y sigue asi
  ok   - sigue seleccionado lo mismo
  ok   - el que se quita no deja a otros seleccionados
  ok   - los que llegan nuevos, sin seleccionar

=== P5c-02c: la animacion de un material sigue en su nodo ===
  ok   - al recargarlo no cambia de nodo

=== P5c-02c: deseleccionar los huesos en Modo Pose ===
  ok   - se envia el hueso seleccionado
  ok   - y ninguno al deseleccionar, aunque siga activo

=== P5c-02b: sin animacion, lo que confirma el Host es definitivo ===
  ok   - un objeto sin Action se envia donde queda
  ok   - tambien si su Action anima otra cosa
  ok   - con keyframes, no
  ok   - sin keyframes en el giro, una vuelta entera tambien se envia
  ok   - sin seleccionar huesos no se envia pose
  ok   - el hueso sin curvas se envia donde queda
  ok   - y el que tiene keyframes en la misma Action, no
  ok   - si se cancela o deshace, no hay cambio
  ok   - un hueso seleccionado no se compara al tocarlo
  ok   - un hueso cambiado y deseleccionado a la vez se envia
  ok   - una sola vez
  ok   - tambien al salir del Modo Pose
  ok   - si queda como estaba, no
  ok   - lo que se mueve sin seleccionarlo, tampoco
  ok   - elegido, cambiado y deseleccionado de una vez, si
  ok   - y no por seguir activo

=== P5c-02: llega una Action (AC-F5C-30) ===
  ok   - los de otra Action no se tocan
  ok   - ni los de un objeto sin Action
  ok   - y cada uno se retira al terminar

=== P5c-02: el Cliente arrastra keyframes (AC-F5C-31) ===
  ok   - TRANSFORM_OT_transform ['TIME_TRANSLATE']: espera
  ok   - TRANSFORM_OT_translate ['', 'GRAPH_EDITOR']: espera
  ok   - TRANSFORM_OT_translate ['']: sigue
  ok   - SCREEN_OT_animation_play []: sigue
  ok   - mientras arrastra no se escribe
  ok   - y de lo que llega se guarda lo ultimo
  ok   - las Actions tambien esperan
  ok   - al soltar se pone al dia
  ok   - y si el Host acabo, se retira

=== P5c-02: un Cliente que no da abasto (AC-F5C-03) ===
  ok   - lo primero se ve
  ok   - lo que solo mueve espera
  ok   - y luego se ve lo ultimo
  ok   - lo que algo ha quitado vuelve sin esperar
  ok   - al deseleccionar se quita sin esperar
  ok   - tras 0.001 s, no espera
  ok   - tras 0.03 s, espera un poco
  ok   - tras 9 s, espera un poco

=== P5c-02: el periodo de Elastic viaja (AC-F5C-19) ===
  ok   - cambiar solo el periodo llega
  ok   - un .db anterior, sin periodo, se abre igual

=== P5c-02: huesos con comillas en el nombre ===
  ok   - siguen al Host
  ok   - y vuelven

=== P5c-03: huesos de varias armaduras a la vez (AC-F5C-33) ===
  ok   - un mensaje por armadura, con sus huesos
  ok   - cada hueso con su pose, aunque se llamen igual
  ok   - el Cliente ve las dos
  ok   - cambiar de armadura activa no corta la otra
  ok   - y al salir no queda nada

=== P5c-03: los giros llegan exactos (AC-F5C-24) ===
  ok   - 180 grados: en vivo
  ok   - 180 grados: y el dato definitivo de un objeto
  ok   - 270 grados: en vivo
  ok   - 270 grados: y el dato definitivo de un objeto
  ok   - -270 grados: en vivo
  ok   - -270 grados: y el dato definitivo de un objeto
  ok   - 1260 grados: en vivo
  ok   - 1260 grados: y el dato definitivo de un objeto
  ok   - si no es el de la matriz, o no llega, vale la matriz
  ok   - un modo de rotacion se convierte bien en otro

=== P5c-03: mensajes por instante (AC-F5C-07) ===
  ok   - con 1: [10]
  ok   - con 2: [5, 5]
  ok   - con 3: [4, 4, 2]
  ok   - con 4: [3, 3, 3, 1]

=== P5c-03: otra version del add-on (AC-F5C-25) ===
  ok   - la misma: no avisa
  ok   - la misma: se ve en vivo
  ok   - la misma: un solo aviso
  ok   - otra version: avisa con las dos
  ok   - otra version: se ve en vivo
  ok   - otra version: un solo aviso
  ok   - otro formato: avisa con las dos
  ok   - otro formato: no aplica nada en vivo
  ok   - otro formato: un solo aviso
  ok   - sin saludo: avisa con las dos
  ok   - sin saludo: no aplica nada en vivo
  ok   - sin saludo: un solo aviso
  ok   - el saludo es lo primero que llega
  ok   - y el Host sabe que ha entrado

=== P5c-03: el keyframe temporal vuelve al momento (AC-F5C-09) ===
  ok   - sin Action: tras un Ctrl+Z, sin esperar al Host
  ok   - sin Action: y si acabo, no vuelve
  ok   - sin Action: al reconectar no queda ninguno perdido
  ok   - con Action: tras un Ctrl+Z, sin esperar al Host
  ok   - con Action: tras llegar la Action
  ok   - con Action: y si acabo, no vuelve
  ok   - con Action: al reconectar no queda ninguno perdido

=== P5c-03: apagar Pose Live Sync en el Host ===
  ok   - el Cliente retira el keyframe temporal

=== P5c-03: el canal se recupera solo (AC-F5C-34) ===
  ok   - puerto ocupado: reintenta cada 5 s
  ok   - con un solo aviso
  ok   - y al quedar libre, abre
  ok   - Host: mientras funciona no se toca
  ok   - Host: si su hilo muere, abre otro
  ok   - Cliente: mientras funciona no se toca
  ok   - Cliente: si su hilo muere, abre otro

=== P5c-03: un Cliente que no da abasto ===
  ok   - de cada hueso, solo lo ultimo, y en orden
  ok   - ya repartido, se queda igual
  ok   - lo sustituido ni se reparte
  ok   - se pueden leer todos
  ok   - los sustituidos ni se leen
  ok   - uno roto no estropea los otros

=== P5c-04: los keyframes arrastrados se ven en el Cliente (AC-F5C-10 y 11) ===
  ok   - objeto: sin cambios no viaja nada
  ok   - objeto: durante el arrastre no hay commit
  ok   - objeto: se mueven en tiempo y en valor
  ok   - objeto: al pasar por encima de otro, cada uno conserva su interpolacion
  ok   - objeto: tambien las asas y su tipo
  ok   - objeto: quieto no se reenvia
  ok   - objeto: tambien si alguno desaparece
  ok   - huesos: sin cambios no viaja nada
  ok   - huesos: durante el arrastre no hay commit
  ok   - huesos: se mueven en tiempo y en valor
  ok   - huesos: al pasar por encima de otro, cada uno conserva su interpolacion
  ok   - huesos: tambien las asas y su tipo
  ok   - huesos: quieto no se reenvia
  ok   - huesos: tambien si alguno desaparece

=== P5c-04: al soltar y al cancelar (AC-F5C-12 y 13) ===
  ok   - al soltar se queda lo que se ve
  ok   - y se pide el commit, por si Blender no avisa
  ok   - llega el definitivo, y es igual
  ok   - sobre otro keyframe, lo sustituye
  ok   - el Cliente conserva lo que tiene seleccionado
  ok   - sin noticias en 10 s, vuelve atras
  ok   - al cancelar queda exactamente igual
  ok   - y no hay commit

=== P5c-04: otro arrastre antes de que llegue el commit del primero ===
  ok   - el segundo tambien se ve en vivo
  ok   - llega el primero, y sigue viendose el segundo
  ok   - al soltarlo tambien
06:41:33 SERVER WARNING  Action 'cosaAction' lost keyframes on reload: 15 -> 6 (payload carried 3 curve(s))
  ok   - y un tercero
  ok   - llega el segundo, y no se ve
  ok   - llega el ultimo

=== P5c-04: con el keyframe temporal en las mismas curvas (AC-F5C-14 y 16) ===
  ok   - sigue ahi durante el arrastre
  ok   - y se mueven los dos
  ok   - al deseleccionar quedan los del Host, exactos
  ok   - con Ctrl+Z en el Cliente se retira todo
  ok   - y vuelve al momento
  ok   - si entra otro Cliente, le llega lo que lleva movido
  ok   - si sale, ya sin sesion, no queda nada a medias

=== P5c-04: el Dope Sheet avisa de todas las Actions que muestra ===
  ok   - la editada viaja aunque las otras no cambien (43)
  ok   - y las otras no
  ok   - sin leer de mas
06:41:34 SERVER WARNING  Action 'cosaAction' lost keyframes on reload: 21 -> 12 (payload carried 6 curve(s))

=== P5c-04: si la curva no es la misma, no se toca ===
  ok   - el Cliente espera a la version que falta
  ok   - y al llegar, se pone al dia
  ok   - ni la que el Cliente ha cambiado
  ok   - un mensaje roto no rompe nada: values
  ok   - un mensaje roto no rompe nada: at
  ok   - un mensaje roto no rompe nada: columns
  ok   - un mensaje roto no rompe nada: counts
  ok   - un mensaje roto no rompe nada: signatures
  ok   - un mensaje roto no rompe nada: curves
  ok   - un mensaje roto no rompe nada: block

=== P5c-04: valores del panel y deslizadores (AC-F5C-27) ===
  ok   - GRAPH_OT_breakdown
  ok   - GRAPH_OT_blend_to_neighbor
  ok   - GRAPH_OT_select_box
  ok   - GRAPH_OT_cursor_set
  ok   - POSE_OT_breakdown
  ok   - un cambio suelto se envia como siempre
  ok   - al arrastrar un valor, en vivo
  ok   - al arrastrar un valor, en vivo
  ok   - al arrastrar un valor, en vivo
  ok   - tambien si cada paso tarda 2 s
  ok   - y un bloqueo de Blender no da el arrastre por terminado
  ok   - si termina un operador, se envia
  ok   - al soltar, un commit

=== P5c-04b: al llegar el commit, el keyframe temporal no parpadea ===
  ok   - objeto: la carga lo quita
  ok   - objeto: y vuelve antes de que Blender dibuje
  ok   - objeto: al acabar, se retira
  ok   - hueso: la carga lo quita
  ok   - hueso: y vuelve antes de que Blender dibuje
  ok   - hueso: al acabar, se retira

=== P5c-04b: con un deslizador no se lee nada mas en cada paso ===
  ok   - Breakdown: no se lee nada
  ok   - ni mientras sigue en curso
  ok   - al soltar, lo que han movido
  ok   - sin el canal en vivo, tambien los keyframes
  ok   - valor del panel: tampoco
  ok   - y al terminar, lo que ha movido
  ok   - un cambio suelto se envia como siempre

=== P5c-06: el Cliente entra en el fotograma del Host (AC-F5C-23) ===
  ok   - si aun no se sabe el fotograma, reintenta
  ok   - se coloca en el fotograma del Host
  ok   - deshacer no lo devuelve al de antes
  ok   - y los editores lo muestran (P5c-06b)
  ok   - el Host se queda donde esta
  ok   - al volver a entrar, otra vez
  ok   - la vista solo se mueve al entrar
  ok   - en todas las ventanas, y si uno falla siguen los demas
  ok   - sin ventanas no se toca ninguna vista
  ok   - y ninguna mas

331/331 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f5b_wm5eb3ua\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f5b_wm5eb3ua\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f5b_wm5eb3ua\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Modifier 'Nodos', input Input_107: bpy_struct: item.attr = val: Input_107.value expected an int type, not
float
WARNING:root:Modifier 'Nodos', input Input_107: bpy_struct: item.attr = val: Input_107.value expected an int type, not
float
WARNING:root:Modifier 'Nodos', input Input_107: bpy_struct: item.attr = val: Input_107.value expected an int type, not
float
WARNING:root:Modifier 'Nodos', input Input_107: bpy_struct: item.attr = val: Input_107.value expected an int type, not
float
WARNING:root:Node group 'GN': the inputs do not get the identifiers of the Host, so their animation is lost
(ValueError('unknown .blend layout'))
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5b.py:746: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  material.use_nodes = True
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5b.py:811: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  material.use_nodes = True
WARNING:root:Node tree 'Shader Nodetree': no link from Value, output 0, to usa C, input 1: a socket is missing
WARNING:root:Node tree 'B': no link from Group Input, output 0, to Group, input 1: a socket is missing
WARNING:root:Node tree 'A': no link from Group, output 0, to Group.001, input 1: a socket is missing
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5b.py:854: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  material.use_nodes = True
WARNING:root:Node Group socket s1 parameter not supported, skipping (bpy_struct: item.attr = val:
NodeSocketFloat.default_value expected a float type, not list)
WARNING:root:Node Group socket en Uno parameter not supported, skipping (bpy_struct: item.attr = val:)
WARNING:root:Node Group socket s1 parameter not supported, skipping (bpy_struct: item.attr = val:
NodeSocketFloat.default_value expected a float type, not list)
WARNING:root:Node Group socket en Uno parameter not supported, skipping (bpy_struct: item.attr = val:)
WARNING:root:Node Group socket s3 parameter not supported, skipping (bpy_struct: item.attr = val:
NodeSocketFloat.default_value expected a float type, not list)
WARNING:root:Node Group socket en Uno parameter not supported, skipping (bpy_struct: item.attr = val:)

=== P5b-02: entradas de Geometry Nodes ===
  ok   - entradas: entrar
  ok   - entradas: cambiar un vector
  ok   - entradas: cambiar el menu
  ok   - entradas: poner un material nuevo
  ok   - entradas: vaciar el objeto
  ok   - entradas: pasar una entrada a atributo
  ok   - entradas: poner un keyframe
  ok   - entradas: entrar, al reves
  ok   - entradas: cambiar un vector, al reves
  ok   - entradas: cambiar el menu, al reves
  ok   - entradas: poner un material nuevo, al reves
  ok   - entradas: vaciar el objeto, al reves
  ok   - entradas: pasar una entrada a atributo, al reves
  ok   - entradas: poner un keyframe, al reves
  ok   - entradas: entrar, de uno en uno
  ok   - entradas: cambiar un vector, de uno en uno
  ok   - entradas: cambiar el menu, de uno en uno
  ok   - entradas: poner un material nuevo, de uno en uno
  ok   - entradas: vaciar el objeto, de uno en uno
  ok   - entradas: pasar una entrada a atributo, de uno en uno
  ok   - entradas: poner un keyframe, de uno en uno
  ok   - entradas: entrar, de uno en uno, al reves
  ok   - entradas: cambiar un vector, de uno en uno, al reves
  ok   - entradas: cambiar el menu, de uno en uno, al reves
  ok   - entradas: poner un material nuevo, de uno en uno, al reves
  ok   - entradas: vaciar el objeto, de uno en uno, al reves
  ok   - entradas: pasar una entrada a atributo, de uno en uno, al reves
  ok   - entradas: poner un keyframe, de uno en uno, al reves
  ok   - grupo compartido: entrar
  ok   - grupo compartido: otro grupo
  ok   - grupo compartido: entrar, al reves
  ok   - grupo compartido: otro grupo, al reves
  ok   - grupo compartido: entrar, de uno en uno
  ok   - grupo compartido: otro grupo, de uno en uno
  ok   - grupo compartido: entrar, de uno en uno, al reves
  ok   - grupo compartido: otro grupo, de uno en uno, al reves
  ok   - Shade Auto Smooth: entrar
  ok   - Shade Auto Smooth: cambiar el angulo
  ok   - Shade Auto Smooth: entrar, al reves
  ok   - Shade Auto Smooth: cambiar el angulo, al reves
  ok   - Shade Auto Smooth: entrar, de uno en uno
  ok   - Shade Auto Smooth: cambiar el angulo, de uno en uno
  ok   - Shade Auto Smooth: entrar, de uno en uno, al reves
  ok   - Shade Auto Smooth: cambiar el angulo, de uno en uno, al reves

=== P5b-02: grupos creados antes de Blender 4.0 ===
  ok   - el Host recupera la entrada tal como era
  ok   - grupo de Blender 3: entrar
  ok   - grupo de Blender 3: entrada nueva
  ok   - grupo de Blender 3: quitar una entrada
  ok   - grupo de Blender 3: deshacer
  ok   - grupo de Blender 3: cambiar de tipo
  ok   - grupo de Blender 3: volver al tipo de antes
  ok   - grupo de Blender 3: entrar, al reves
  ok   - grupo de Blender 3: entrada nueva, al reves
  ok   - grupo de Blender 3: quitar una entrada, al reves
  ok   - grupo de Blender 3: deshacer, al reves
  ok   - grupo de Blender 3: cambiar de tipo, al reves
  ok   - grupo de Blender 3: volver al tipo de antes, al reves
  ok   - grupo de Blender 3: entrar, de uno en uno
  ok   - grupo de Blender 3: entrada nueva, de uno en uno
  ok   - grupo de Blender 3: quitar una entrada, de uno en uno
  ok   - grupo de Blender 3: deshacer, de uno en uno
  ok   - grupo de Blender 3: cambiar de tipo, de uno en uno
  ok   - grupo de Blender 3: volver al tipo de antes, de uno en uno
  ok   - grupo de Blender 3: entrar, de uno en uno, al reves
  ok   - grupo de Blender 3: entrada nueva, de uno en uno, al reves
  ok   - grupo de Blender 3: quitar una entrada, de uno en uno, al reves
  ok   - grupo de Blender 3: deshacer, de uno en uno, al reves
  ok   - grupo de Blender 3: cambiar de tipo, de uno en uno, al reves
  ok   - grupo de Blender 3: volver al tipo de antes, de uno en uno, al reves
  ok   - el grupo provisional no deja nada en el archivo
  ok   - si Blender cambiara el formato, la entrada llega sin su identificador

=== P5b-02: cambiar una entrada con algo seleccionado ===
  ok   - sin tocar nada no hay edicion
  ok   - lo que escriben la animacion y los drivers no es una edicion
  ok   - cambiar Vector es una edicion
  ok   - cambiar Int es una edicion
  ok   - cambiar Menu es una edicion
  ok   - cambiar Object es una edicion
  ok   - pasar una entrada a atributo es una edicion

=== P5b-02: grupos de nodos dentro de otros ===
  ok   - material con A, B, C: entrar
  ok   - material con A, C, B: entrar
  ok   - material con B, A, C: entrar
  ok   - material con B, C, A: entrar
  ok   - material con C, A, B: entrar
  ok   - material con C, B, A: entrar
  ok   - edicion: entrar
  ok   - edicion: un valor dentro de un grupo
  ok   - edicion: entrada nueva y enlazada
  ok   - edicion: la entrada nueva pasa a ser la primera
  ok   - edicion: renombrar una entrada
  ok   - edicion: quitar una entrada
  ok   - edicion: grupo nuevo que usa otro
  ok   - edicion: dos grupos nuevos, uno dentro del otro
  ok   - edicion: entrar, al reves
  ok   - edicion: un valor dentro de un grupo, al reves
  ok   - edicion: entrada nueva y enlazada, al reves
  ok   - edicion: la entrada nueva pasa a ser la primera, al reves
  ok   - edicion: renombrar una entrada, al reves
  ok   - edicion: quitar una entrada, al reves
  ok   - edicion: grupo nuevo que usa otro, al reves
  ok   - edicion: dos grupos nuevos, uno dentro del otro, al reves
  ok   - edicion: entrar, de uno en uno
  ok   - edicion: un valor dentro de un grupo, de uno en uno
  ok   - edicion: entrada nueva y enlazada, de uno en uno
  ok   - edicion: la entrada nueva pasa a ser la primera, de uno en uno
  ok   - edicion: renombrar una entrada, de uno en uno
  ok   - edicion: quitar una entrada, de uno en uno
  ok   - edicion: grupo nuevo que usa otro, de uno en uno
  ok   - edicion: dos grupos nuevos, uno dentro del otro, de uno en uno
  ok   - edicion: entrar, de uno en uno, al reves
  ok   - edicion: un valor dentro de un grupo, de uno en uno, al reves
  ok   - edicion: entrada nueva y enlazada, de uno en uno, al reves
  ok   - edicion: la entrada nueva pasa a ser la primera, de uno en uno, al reves
  ok   - edicion: renombrar una entrada, de uno en uno, al reves
  ok   - edicion: quitar una entrada, de uno en uno, al reves
  ok   - edicion: grupo nuevo que usa otro, de uno en uno, al reves
  ok   - edicion: dos grupos nuevos, uno dentro del otro, de uno en uno, al reves

=== P5b-02: paneles y ajustes de las entradas ===
  ok   - paneles: entrar
  ok   - paneles: entrada en un panel
  ok   - paneles: un panel dentro de otro
  ok   - paneles: quitar un panel y dejar lo suyo
  ok   - paneles: valor por defecto
  ok   - paneles: entrar, al reves
  ok   - paneles: entrada en un panel, al reves
  ok   - paneles: un panel dentro de otro, al reves
  ok   - paneles: quitar un panel y dejar lo suyo, al reves
  ok   - paneles: valor por defecto, al reves
  ok   - paneles: entrar, de uno en uno
  ok   - paneles: entrada en un panel, de uno en uno
  ok   - paneles: un panel dentro de otro, de uno en uno
  ok   - paneles: quitar un panel y dejar lo suyo, de uno en uno
  ok   - paneles: valor por defecto, de uno en uno
  ok   - paneles: entrar, de uno en uno, al reves
  ok   - paneles: entrada en un panel, de uno en uno, al reves
  ok   - paneles: un panel dentro de otro, de uno en uno, al reves
  ok   - paneles: quitar un panel y dejar lo suyo, de uno en uno, al reves
  ok   - paneles: valor por defecto, de uno en uno, al reves

=== P5b-02: nodos con lista de elementos ===
  ok   - FunctionNodeFormatString (Geometry): entrar
  ok   - FunctionNodeFormatString (Geometry): cambiar la lista
  ok   - FunctionNodeFormatString (Geometry): entrar, al reves
  ok   - FunctionNodeFormatString (Geometry): cambiar la lista, al reves
  ok   - FunctionNodeFormatString (Geometry): entrar, de uno en uno
  ok   - FunctionNodeFormatString (Geometry): cambiar la lista, de uno en uno
  ok   - FunctionNodeFormatString (Geometry): entrar, de uno en uno, al reves
  ok   - FunctionNodeFormatString (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeBake (Geometry): entrar
  ok   - GeometryNodeBake (Geometry): cambiar la lista
  ok   - GeometryNodeBake (Geometry): entrar, al reves
  ok   - GeometryNodeBake (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeBake (Geometry): entrar, de uno en uno
  ok   - GeometryNodeBake (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeBake (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeBake (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeCaptureAttribute (Geometry): entrar
  ok   - GeometryNodeCaptureAttribute (Geometry): cambiar la lista
  ok   - GeometryNodeCaptureAttribute (Geometry): entrar, al reves
  ok   - GeometryNodeCaptureAttribute (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeCaptureAttribute (Geometry): entrar, de uno en uno
  ok   - GeometryNodeCaptureAttribute (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeCaptureAttribute (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeCaptureAttribute (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeClosureToList (Geometry): entrar
  ok   - GeometryNodeClosureToList (Geometry): cambiar la lista
  ok   - GeometryNodeClosureToList (Geometry): entrar, al reves
  ok   - GeometryNodeClosureToList (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeClosureToList (Geometry): entrar, de uno en uno
  ok   - GeometryNodeClosureToList (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeClosureToList (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeClosureToList (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeFieldToGrid (Geometry): entrar
  ok   - GeometryNodeFieldToGrid (Geometry): cambiar la lista
  ok   - GeometryNodeFieldToGrid (Geometry): entrar, al reves
  ok   - GeometryNodeFieldToGrid (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeFieldToGrid (Geometry): entrar, de uno en uno
  ok   - GeometryNodeFieldToGrid (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeFieldToGrid (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeFieldToGrid (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeFieldToList (Geometry): entrar
  ok   - GeometryNodeFieldToList (Geometry): cambiar la lista
  ok   - GeometryNodeFieldToList (Geometry): entrar, al reves
  ok   - GeometryNodeFieldToList (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeFieldToList (Geometry): entrar, de uno en uno
  ok   - GeometryNodeFieldToList (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeFieldToList (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeFieldToList (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeForeachGeometryElementOutput (Geometry): entrar
  ok   - GeometryNodeForeachGeometryElementOutput (Geometry): cambiar la lista
  ok   - GeometryNodeForeachGeometryElementOutput (Geometry): entrar, al reves
  ok   - GeometryNodeForeachGeometryElementOutput (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeForeachGeometryElementOutput (Geometry): entrar, de uno en uno
  ok   - GeometryNodeForeachGeometryElementOutput (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeForeachGeometryElementOutput (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeForeachGeometryElementOutput (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeIndexSwitch (Geometry): entrar
  ok   - GeometryNodeIndexSwitch (Geometry): cambiar la lista
  ok   - GeometryNodeIndexSwitch (Geometry): entrar, al reves
  ok   - GeometryNodeIndexSwitch (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeIndexSwitch (Geometry): entrar, de uno en uno
  ok   - GeometryNodeIndexSwitch (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeIndexSwitch (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeIndexSwitch (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeMenuSwitch (Geometry): entrar
  ok   - GeometryNodeMenuSwitch (Geometry): cambiar la lista
  ok   - GeometryNodeMenuSwitch (Geometry): entrar, al reves
  ok   - GeometryNodeMenuSwitch (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeMenuSwitch (Geometry): entrar, de uno en uno
  ok   - GeometryNodeMenuSwitch (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeMenuSwitch (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeMenuSwitch (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeRepeatOutput (Geometry): entrar
  ok   - GeometryNodeRepeatOutput (Geometry): cambiar la lista
  ok   - GeometryNodeRepeatOutput (Geometry): entrar, al reves
  ok   - GeometryNodeRepeatOutput (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeRepeatOutput (Geometry): entrar, de uno en uno
  ok   - GeometryNodeRepeatOutput (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeRepeatOutput (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeRepeatOutput (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeSimulationOutput (Geometry): entrar
  ok   - GeometryNodeSimulationOutput (Geometry): cambiar la lista
  ok   - GeometryNodeSimulationOutput (Geometry): entrar, al reves
  ok   - GeometryNodeSimulationOutput (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeSimulationOutput (Geometry): entrar, de uno en uno
  ok   - GeometryNodeSimulationOutput (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeSimulationOutput (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeSimulationOutput (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeViewer (Geometry): entrar
  ok   - GeometryNodeViewer (Geometry): cambiar la lista
  ok   - GeometryNodeViewer (Geometry): entrar, al reves
  ok   - GeometryNodeViewer (Geometry): cambiar la lista, al reves
  ok   - GeometryNodeViewer (Geometry): entrar, de uno en uno
  ok   - GeometryNodeViewer (Geometry): cambiar la lista, de uno en uno
  ok   - GeometryNodeViewer (Geometry): entrar, de uno en uno, al reves
  ok   - GeometryNodeViewer (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - NodeClosureOutput (Geometry): entrar
  ok   - NodeClosureOutput (Geometry): cambiar la lista
  ok   - NodeClosureOutput (Geometry): entrar, al reves
  ok   - NodeClosureOutput (Geometry): cambiar la lista, al reves
  ok   - NodeClosureOutput (Geometry): entrar, de uno en uno
  ok   - NodeClosureOutput (Geometry): cambiar la lista, de uno en uno
  ok   - NodeClosureOutput (Geometry): entrar, de uno en uno, al reves
  ok   - NodeClosureOutput (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - NodeCombineBundle (Geometry): entrar
  ok   - NodeCombineBundle (Geometry): cambiar la lista
  ok   - NodeCombineBundle (Geometry): entrar, al reves
  ok   - NodeCombineBundle (Geometry): cambiar la lista, al reves
  ok   - NodeCombineBundle (Geometry): entrar, de uno en uno
  ok   - NodeCombineBundle (Geometry): cambiar la lista, de uno en uno
  ok   - NodeCombineBundle (Geometry): entrar, de uno en uno, al reves
  ok   - NodeCombineBundle (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - NodeEvaluateClosure (Geometry): entrar
  ok   - NodeEvaluateClosure (Geometry): cambiar la lista
  ok   - NodeEvaluateClosure (Geometry): entrar, al reves
  ok   - NodeEvaluateClosure (Geometry): cambiar la lista, al reves
  ok   - NodeEvaluateClosure (Geometry): entrar, de uno en uno
  ok   - NodeEvaluateClosure (Geometry): cambiar la lista, de uno en uno
  ok   - NodeEvaluateClosure (Geometry): entrar, de uno en uno, al reves
  ok   - NodeEvaluateClosure (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - NodeSeparateBundle (Geometry): entrar
  ok   - NodeSeparateBundle (Geometry): cambiar la lista
  ok   - NodeSeparateBundle (Geometry): entrar, al reves
  ok   - NodeSeparateBundle (Geometry): cambiar la lista, al reves
  ok   - NodeSeparateBundle (Geometry): entrar, de uno en uno
  ok   - NodeSeparateBundle (Geometry): cambiar la lista, de uno en uno
WARNING:root:Socket 'dos': data_type skipped (bpy_struct: item.attr = val: enum "DEL_FUTURO" not found in ('FLOAT',
'INT', 'BOOLEAN', 'FLOAT_VECTOR', 'FLOAT_COLOR', 'QUATERNION', 'FLOAT4X4'))
ERROR:root:Node tree 'client': no node 'del futuro' (Error: Node type GeometryNodeDelFuturo undefined
)
WARNING:root:Node tree 'client': no link from del futuro, output 0, to Math, input 1: a socket is missing
WARNING:root:Node tree 'client': no link from Math, output 9, to Group Output, input 0: a socket is missing
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5b.py:1024: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  material.use_nodes = True
  ok   - NodeSeparateBundle (Geometry): entrar, de uno en uno, al reves00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.079  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.094  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.110  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.125  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.157  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.172  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.188  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.219  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.235  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.250  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.266  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.313  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.329  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.360  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.375  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.407  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.407  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.407  object           | ERROR Evaluated mesh is needed to solve parenting, object position can be wrong now
00:09.516  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.516  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.516  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.516  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.516  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.516  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.532  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.532  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.532  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.532  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.532  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.532  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.782  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.938  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.938  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.938  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.938  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.938  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.938  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:09.954  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.954  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.954  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.954  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.954  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:09.954  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:10.047  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:10.047  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:10.047  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:10.047  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:10.047  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:10.047  bpy.rna          | WARNING current value '5' matches no enum in 'Object', 'de vertice', 'parent_type'
00:10.063  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:10.063  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:10.063  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:10.063  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:10.063  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:10.063  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'de hueso', 'parent_type'
00:10.110  depsgraph        | WARNING Dependency cycle detected:
                            |   OBprimero/TRANSFORM_INIT() depends on
                            |   OBpadre instancia/TRANSFORM_FINAL() via 'Parent'
                            |   OBprimero/TRANSFORM_FINAL() via 'Dupligroup'
                            |   OBprimero/TRANSFORM_SIMULATION_INIT() via 'Simulation -> Final Transform'
                            |   OBprimero/TRANSFORM_EVAL() via 'Transform Eval -> Simulation Init'
                            |   OBprimero/TRANSFORM_PARENT() via 'Eval'
                            |   OBprimero/TRANSFORM_LOCAL() via 'ObLocal -> ObParent'
                            |   OBprimero/TRANSFORM_INIT() via 'Transform Init'
                            |
00:10.110  depsgraph        | WARNING Detected 1 dependency cycles
00:10.157  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.157  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.157  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.157  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.157  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.157  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.188  depsgraph        | WARNING Dependency cycle detected:
                            |   OBprimero/TRANSFORM_INIT() depends on
                            |   OBpadre instancia/TRANSFORM_FINAL() via 'Parent'
                            |   OBprimero/TRANSFORM_FINAL() via 'Dupligroup'
                            |   OBprimero/TRANSFORM_SIMULATION_INIT() via 'Simulation -> Final Transform'
                            |   OBprimero/TRANSFORM_EVAL() via 'Transform Eval -> Simulation Init'
                            |   OBprimero/TRANSFORM_PARENT() via 'Eval'
                            |   OBprimero/TRANSFORM_LOCAL() via 'ObLocal -> ObParent'
                            |   OBprimero/TRANSFORM_INIT() via 'Transform Init'
                            |
00:10.188  depsgraph        | WARNING Detected 1 dependency cycles
00:10.250  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.250  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.250  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.250  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.250  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.250  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.250  depsgraph        | WARNING Dependency cycle detected:
                            |   OBprimero/TRANSFORM_INIT() depends on
                            |   OBpadre instancia/TRANSFORM_FINAL() via 'Parent'
                            |   OBprimero/TRANSFORM_FINAL() via 'Dupligroup'
                            |   OBprimero/TRANSFORM_SIMULATION_INIT() via 'Simulation -> Final Transform'
                            |   OBprimero/TRANSFORM_EVAL() via 'Transform Eval -> Simulation Init'
                            |   OBprimero/TRANSFORM_PARENT() via 'Eval'
                            |   OBprimero/TRANSFORM_LOCAL() via 'ObLocal -> ObParent'
                            |   OBprimero/TRANSFORM_INIT() via 'Transform Init'
                            |
00:10.250  depsgraph        | WARNING Detected 1 dependency cycles
00:10.313  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.313  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.313  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.313  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.313  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.313  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.313  depsgraph        | WARNING Dependency cycle detected:
                            |   OBprimero/TRANSFORM_INIT() depends on
                            |   OBpadre instancia/TRANSFORM_FINAL() via 'Parent'
                            |   OBprimero/TRANSFORM_FINAL() via 'Dupligroup'
                            |   OBprimero/TRANSFORM_SIMULATION_INIT() via 'Simulation -> Final Transform'
                            |   OBprimero/TRANSFORM_EVAL() via 'Transform Eval -> Simulation Init'
                            |   OBprimero/TRANSFORM_PARENT() via 'Eval'
                            |   OBprimero/TRANSFORM_LOCAL() via 'ObLocal -> ObParent'
                            |   OBprimero/TRANSFORM_INIT() via 'Transform Init'
                            |
00:10.313  depsgraph        | WARNING Detected 1 dependency cycles
00:10.375  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.375  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.375  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.375  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.375  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.375  bpy.rna          | WARNING current value '7' matches no enum in 'Object', 'primero', 'parent_type'
00:10.375  depsgraph        | WARNING Dependency cycle detected:
                            |   OBprimero/TRANSFORM_INIT() depends on
                            |   OBpadre instancia/TRANSFORM_FINAL() via 'Parent'
                            |   OBprimero/TRANSFORM_FINAL() via 'Dupligroup'
                            |   OBprimero/TRANSFORM_SIMULATION_INIT() via 'Simulation -> Final Transform'
                            |   OBprimero/TRANSFORM_EVAL() via 'Transform Eval -> Simulation Init'
                            |   OBprimero/TRANSFORM_PARENT() via 'Eval'
                            |   OBprimero/TRANSFORM_LOCAL() via 'ObLocal -> ObParent'
                            |   OBprimero/TRANSFORM_INIT() via 'Transform Init'
                            |
00:10.375  depsgraph        | WARNING Detected 1 dependency cycles
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5b.py:1250: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  material.use_nodes = True
WARNING:root:Driver of 'x NODETREE', pass_index[0], not loaded: what it reads has not arrived

  ok   - NodeSeparateBundle (Geometry): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeMenuSwitch (Shader): entrar
  ok   - GeometryNodeMenuSwitch (Shader): cambiar la lista
  ok   - GeometryNodeMenuSwitch (Shader): entrar, al reves
  ok   - GeometryNodeMenuSwitch (Shader): cambiar la lista, al reves
  ok   - GeometryNodeMenuSwitch (Shader): entrar, de uno en uno
  ok   - GeometryNodeMenuSwitch (Shader): cambiar la lista, de uno en uno
  ok   - GeometryNodeMenuSwitch (Shader): entrar, de uno en uno, al reves
  ok   - GeometryNodeMenuSwitch (Shader): cambiar la lista, de uno en uno, al reves
  ok   - GeometryNodeRepeatOutput (Shader): entrar
  ok   - GeometryNodeRepeatOutput (Shader): cambiar la lista
  ok   - GeometryNodeRepeatOutput (Shader): entrar, al reves
  ok   - GeometryNodeRepeatOutput (Shader): cambiar la lista, al reves
  ok   - GeometryNodeRepeatOutput (Shader): entrar, de uno en uno
  ok   - GeometryNodeRepeatOutput (Shader): cambiar la lista, de uno en uno
  ok   - GeometryNodeRepeatOutput (Shader): entrar, de uno en uno, al reves
  ok   - GeometryNodeRepeatOutput (Shader): cambiar la lista, de uno en uno, al reves
  ok   - NodeClosureOutput (Shader): entrar
  ok   - NodeClosureOutput (Shader): cambiar la lista
  ok   - NodeClosureOutput (Shader): entrar, al reves
  ok   - NodeClosureOutput (Shader): cambiar la lista, al reves
  ok   - NodeClosureOutput (Shader): entrar, de uno en uno
  ok   - NodeClosureOutput (Shader): cambiar la lista, de uno en uno
  ok   - NodeClosureOutput (Shader): entrar, de uno en uno, al reves
  ok   - NodeClosureOutput (Shader): cambiar la lista, de uno en uno, al reves
  ok   - NodeCombineBundle (Shader): entrar
  ok   - NodeCombineBundle (Shader): cambiar la lista
  ok   - NodeCombineBundle (Shader): entrar, al reves
  ok   - NodeCombineBundle (Shader): cambiar la lista, al reves
  ok   - NodeCombineBundle (Shader): entrar, de uno en uno
  ok   - NodeCombineBundle (Shader): cambiar la lista, de uno en uno
  ok   - NodeCombineBundle (Shader): entrar, de uno en uno, al reves
  ok   - NodeCombineBundle (Shader): cambiar la lista, de uno en uno, al reves
  ok   - NodeEvaluateClosure (Shader): entrar
  ok   - NodeEvaluateClosure (Shader): cambiar la lista
  ok   - NodeEvaluateClosure (Shader): entrar, al reves
  ok   - NodeEvaluateClosure (Shader): cambiar la lista, al reves
  ok   - NodeEvaluateClosure (Shader): entrar, de uno en uno
  ok   - NodeEvaluateClosure (Shader): cambiar la lista, de uno en uno
  ok   - NodeEvaluateClosure (Shader): entrar, de uno en uno, al reves
  ok   - NodeEvaluateClosure (Shader): cambiar la lista, de uno en uno, al reves
  ok   - NodeSeparateBundle (Shader): entrar
  ok   - NodeSeparateBundle (Shader): cambiar la lista
  ok   - NodeSeparateBundle (Shader): entrar, al reves
  ok   - NodeSeparateBundle (Shader): cambiar la lista, al reves
  ok   - NodeSeparateBundle (Shader): entrar, de uno en uno
  ok   - NodeSeparateBundle (Shader): cambiar la lista, de uno en uno
  ok   - NodeSeparateBundle (Shader): entrar, de uno en uno, al reves
  ok   - NodeSeparateBundle (Shader): cambiar la lista, de uno en uno, al reves
  ok   - ShaderNodeRaycast (Shader): entrar
  ok   - ShaderNodeRaycast (Shader): cambiar la lista
  ok   - ShaderNodeRaycast (Shader): entrar, al reves
  ok   - ShaderNodeRaycast (Shader): cambiar la lista, al reves
  ok   - ShaderNodeRaycast (Shader): entrar, de uno en uno
  ok   - ShaderNodeRaycast (Shader): cambiar la lista, de uno en uno
  ok   - ShaderNodeRaycast (Shader): entrar, de uno en uno, al reves
  ok   - ShaderNodeRaycast (Shader): cambiar la lista, de uno en uno, al reves
  ok   - se han probado 23 nodos con lista

=== P5b-02: lo que no se puede crear no expulsa al Cliente ===
  ok   - el grupo se carga
  ok   - los demas nodos y enlaces llegan

=== P5b-02: animacion dentro de los arboles de nodos ===
  ok   - animacion: entrar
  ok   - animacion: keyframes dentro del grupo
  ok   - animacion: driver dentro del grupo
  ok   - animacion: entrada nueva
  ok   - animacion: quitar la animacion del grupo
  ok   - animacion: entrar, al reves
  ok   - animacion: keyframes dentro del grupo, al reves
  ok   - animacion: driver dentro del grupo, al reves
  ok   - animacion: entrada nueva, al reves
  ok   - animacion: quitar la animacion del grupo, al reves
  ok   - animacion: entrar, de uno en uno
  ok   - animacion: keyframes dentro del grupo, de uno en uno
  ok   - animacion: driver dentro del grupo, de uno en uno
  ok   - animacion: entrada nueva, de uno en uno
  ok   - animacion: quitar la animacion del grupo, de uno en uno
  ok   - animacion: entrar, de uno en uno, al reves
  ok   - animacion: keyframes dentro del grupo, de uno en uno, al reves
  ok   - animacion: driver dentro del grupo, de uno en uno, al reves
  ok   - animacion: entrada nueva, de uno en uno, al reves
  ok   - animacion: quitar la animacion del grupo, de uno en uno, al reves

=== P5b-03: emparentar ===
  ok   - padres: entrar
  ok   - padres: de objeto a hueso
  ok   - padres: otros vertices
  ok   - padres: otro hueso
  ok   - padres: padres nuevos
  ok   - padres: de hueso a objeto
  ok   - padres: quitar el padre
  ok   - padres: entrar, al reves
  ok   - padres: de objeto a hueso, al reves
  ok   - padres: otros vertices, al reves
  ok   - padres: otro hueso, al reves
  ok   - padres: padres nuevos, al reves
  ok   - padres: de hueso a objeto, al reves
  ok   - padres: quitar el padre, al reves
  ok   - padres: entrar, de uno en uno
  ok   - padres: de objeto a hueso, de uno en uno
  ok   - padres: otros vertices, de uno en uno
  ok   - padres: otro hueso, de uno en uno
  ok   - padres: padres nuevos, de uno en uno
  ok   - padres: de hueso a objeto, de uno en uno
  ok   - padres: quitar el padre, de uno en uno
  ok   - padres: entrar, de uno en uno, al reves
  ok   - padres: de objeto a hueso, de uno en uno, al reves
  ok   - padres: otros vertices, de uno en uno, al reves
  ok   - padres: otro hueso, de uno en uno, al reves
  ok   - padres: padres nuevos, de uno en uno, al reves
  ok   - padres: de hueso a objeto, de uno en uno, al reves
  ok   - padres: quitar el padre, de uno en uno, al reves
  ok   - orden: entrar
  ok   - orden: padre e hijo nuevos
  ok   - orden: un empty
  ok   - orden: el padre instancia la coleccion del hijo
  ok   - orden: entrar, al reves
  ok   - orden: padre e hijo nuevos, al reves
  ok   - orden: un empty, al reves
  ok   - orden: el padre instancia la coleccion del hijo, al reves
  ok   - orden: entrar, de uno en uno
  ok   - orden: padre e hijo nuevos, de uno en uno
  ok   - orden: un empty, de uno en uno
  ok   - orden: el padre instancia la coleccion del hijo, de uno en uno
  ok   - orden: entrar, de uno en uno, al reves
  ok   - orden: padre e hijo nuevos, de uno en uno, al reves
  ok   - orden: un empty, de uno en uno, al reves
  ok   - orden: el padre instancia la coleccion del hijo, de uno en uno, al reves
  ok   - otro vertice se envia con el transform que lleva debajo

=== P5b-03: drivers ===
  ok   - drivers despues: entrar
  ok   - drivers despues: drivers y objetos nuevos
  ok   - drivers despues: shape key nueva en lo que lee un driver
  ok   - drivers despues: otros valores
  ok   - drivers despues: leer algo nuevo de lo que ya estaba
  ok   - drivers despues: leer otro material
  ok   - drivers despues: quitar
  ok   - drivers despues: entrar, al reves
  ok   - drivers despues: drivers y objetos nuevos, al reves
  ok   - drivers despues: shape key nueva en lo que lee un driver, al reves
  ok   - drivers despues: otros valores, al reves
  ok   - drivers despues: leer algo nuevo de lo que ya estaba, al reves
  ok   - drivers despues: leer otro material, al reves
  ok   - drivers despues: quitar, al reves
  ok   - drivers despues: entrar, de uno en uno
  ok   - drivers despues: drivers y objetos nuevos, de uno en uno
  ok   - drivers despues: shape key nueva en lo que lee un driver, de uno en uno
  ok   - drivers despues: otros valores, de uno en uno
WARNING:root:Driver of 'y KEY', location[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'y OBJECT', location[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'x KEY', pass_index[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'y OBJECT', location[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'y KEY', location[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'y MATERIAL', location[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'y NODETREE', location[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'y ARMATURE', location[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'y MESH', location[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'x KEY', pass_index[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'x NODETREE', pass_index[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'otro', location[0], not loaded: what it reads has not arrived
WARNING:root:Driver of 'otro', modifiers["no existe"].strength[0], not loaded:
ValueError('Object.path_resolve("modifiers["no existe"].strength") could not be resolved')
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5b.py:1654: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  material.use_nodes = True
  ok   - drivers despues: leer algo nuevo de lo que ya estaba, de uno en uno00:16.532  render           | Video append frame 1
00:16.532  render           | Video append frame 2
00:16.532  render           | Video append frame 3
00:16.532  render           | Video append frame 4
00:16.547  render           | Video append frame 5
00:16.547  render           | Video append frame 6
00:16.547  render           | Video append frame 7
00:16.547  render           | Video append frame 8
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5b.py:1714: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  material.use_nodes = True
WARNING:root:Live Sync: image 'foto.png' points to a missing file:
C:\Users\israe\AppData\Local\Temp\mu_f5b_files_xae3950m\proyecto\foto.png
WARNING:root:Live Sync: image 'foto.png' points to a missing file:
C:\Users\israe\AppData\Local\Temp\mu_f5b_files_xae3950m\proyecto\foto.png
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
00:17.438  render           | Video append frame 1
00:17.438  render           | Video append frame 2
00:17.438  render           | Video append frame 3
00:17.454  render           | Video append frame 4
00:17.454  render           | Video append frame 5
00:17.454  render           | Video append frame 6
00:17.469  render           | Video append frame 7
00:17.469  render           | Video append frame 8
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
WARNING:root:Can stamp uuid on <class 'pathlib._local.WindowsPath'>
00:18.813  cycles           | WARNING CUEW initialization failed: Error opening the library
ERROR:root:Strip 'rara' of type MASK not created: TypeError('StripsTopLevel.new_effect(): error with keyword argument
"type" -  enum "MASK" not found in (\'CROSS\', \'ADD\', \'SUBTRACT\', \'ALPHA_OVER\', \'ALPHA_UNDER\',
\'GAMMA_CROSS\', \'COMPOSITOR\', \'MULTIPLY\', \'WIPE\', \'GLOW\', \'COLOR\', \'SPEED\', \'MULTICAM\', \'ADJUSTMENT\',
\'GAUSSIAN_BLUR\', \'TEXT\', \'COLORMIX\')')
WARNING:root:Strip 'huerfana' not created: what it uses has not arrived
Error in bpy.app.handlers.frame_change_pre[0]:
Traceback (most recent call last):
  File "C:\Users\israe\AppData\Local\Temp\mu_f5b_wm5eb3ua\multi_user\handlers.py", line 1020, in update_client_frame
    porcelain.update_user_metadata(session.repository, {
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
        'frame_current': scene.frame_current
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    })
    ^^
  File "C:\Users\israe\AppData\Local\Temp\mu_f5b_wm5eb3ua\multi_user\wheels\true_level_replication-0.10.5-py3-none-any.
whl\replication\porcelain.py", line 342, in update_user_metadata
    repository.push(repository.remote.command, user_state_update)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'command'
WARNING:root:Change of a deleted datablock skipped: 'NoneType' object has no attribute 'state' and no __dict__ for
setting new attributes
ERROR:root:fallo al entrar
Traceback (most recent call last):
  File "C:\Users\israe\AppData\Local\Temp\mu_f5b_wm5eb3ua\multi_user\timers.py", line 86, in main
    self.execute()
    ~~~~~~~~~~~~^^
  File "C:\Users\israe\AppData\Local\Temp\mu_f5b_wm5eb3ua\multi_user\timers.py", line 124, in execute
    session.listen()
    ~~~~~~~~~~~~~~^^
  File "C:\Users\israe\AppData\Local\Temp\mu_f5b_wm5eb3ua\multi_user\wheels\true_level_replication-0.10.5-py3-none-any.
whl\replication\interface.py", line 528, in listen
    self._snapshot_late_updates.put(update)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^
  File "C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5b.py", line 2244, in snapshot
    raise AttributeError("fallo al entrar")
AttributeError: fallo al entrar
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5b.py:2349: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  material.use_nodes = True

  ok   - drivers despues: leer otro material, de uno en uno
  ok   - drivers despues: quitar, de uno en uno
  ok   - drivers despues: entrar, de uno en uno, al reves
  ok   - drivers despues: drivers y objetos nuevos, de uno en uno, al reves
  ok   - drivers despues: shape key nueva en lo que lee un driver, de uno en uno, al reves
  ok   - drivers despues: otros valores, de uno en uno, al reves
  ok   - drivers despues: leer algo nuevo de lo que ya estaba, de uno en uno, al reves
  ok   - drivers despues: leer otro material, de uno en uno, al reves
  ok   - drivers despues: quitar, de uno en uno, al reves
  ok   - drivers antes: entrar
  ok   - drivers antes: drivers y objetos nuevos
  ok   - drivers antes: shape key nueva en lo que lee un driver
  ok   - drivers antes: otros valores
  ok   - drivers antes: leer algo nuevo de lo que ya estaba
  ok   - drivers antes: leer otro material
  ok   - drivers antes: quitar
  ok   - drivers antes: entrar, al reves
  ok   - drivers antes: drivers y objetos nuevos, al reves
  ok   - drivers antes: shape key nueva en lo que lee un driver, al reves
  ok   - drivers antes: otros valores, al reves
  ok   - drivers antes: leer algo nuevo de lo que ya estaba, al reves
  ok   - drivers antes: leer otro material, al reves
  ok   - drivers antes: quitar, al reves
  ok   - drivers antes: entrar, de uno en uno
  ok   - drivers antes: drivers y objetos nuevos, de uno en uno
  ok   - drivers antes: shape key nueva en lo que lee un driver, de uno en uno
  ok   - drivers antes: otros valores, de uno en uno
  ok   - drivers antes: leer algo nuevo de lo que ya estaba, de uno en uno
  ok   - drivers antes: leer otro material, de uno en uno
  ok   - drivers antes: quitar, de uno en uno
  ok   - drivers antes: entrar, de uno en uno, al reves
  ok   - drivers antes: drivers y objetos nuevos, de uno en uno, al reves
  ok   - drivers antes: shape key nueva en lo que lee un driver, de uno en uno, al reves
  ok   - drivers antes: otros valores, de uno en uno, al reves
  ok   - drivers antes: leer algo nuevo de lo que ya estaba, de uno en uno, al reves
  ok   - drivers antes: leer otro material, de uno en uno, al reves
  ok   - drivers antes: quitar, de uno en uno, al reves
  ok   - lo que lee un driver va por uuid
  ok   - sin lo que lee, el driver no se crea
  ok   - cuando llega, el driver funciona
  ok   - cuando llega, se crea
  ok   - y no queda nada pendiente
  ok   - un driver espera a la propiedad que lee
  ok   - si tampoco funciona en el Host, se crea igual
  ok   - un driver imposible no impide cargar los demas
  ok   - si el Host lo quita, deja de esperarse
  ok   - ni se espera por un objeto que ya no existe
  ok   - una sesion guardada antes se carga por nombre

=== P5b-04: rutas ===
  ok   - el nombre del fichero sale de cualquier forma de ruta
  ok   - Python, en Windows, no lo encuentra en una ruta relativa
  ok   - la textura envia el nombre
  ok   - la tira de imagenes, tambien
Info: Saved as "a.blend"
  ok   - el fichero se guarda con el nombre que buscara quien lo usa
  ok   - un fichero cambiado con el mismo tamano se vuelve a enviar
  ok   - un fichero que desaparece no detiene al Host
Info: Saved as "a.blend"
  ok   - en el Host, lo empaquetado sigue empaquetado
  ok   - ficheros: entrar
  ok   - ficheros: textura editada fuera de Blender
  ok   - ficheros: fuente empaquetada
  ok   - ficheros: entrar, al reves
  ok   - ficheros: textura editada fuera de Blender, al reves
  ok   - ficheros: fuente empaquetada, al reves
  ok   - ficheros: entrar, de uno en uno
  ok   - ficheros: textura editada fuera de Blender, de uno en uno
  ok   - ficheros: fuente empaquetada, de uno en uno
  ok   - ficheros: entrar, de uno en uno, al reves
  ok   - ficheros: textura editada fuera de Blender, de uno en uno, al reves
  ok   - ficheros: fuente empaquetada, de uno en uno, al reves
  ok   - el Host revisa sonidos y fuentes en cada cambio, como las texturas
Info: Saved as "a.blend"
  ok   - lo que sigue perdido no se vuelve a enviar
  ok   - Find Missing Files los encuentra en el Host
  ok   - y el Host envia el sonido y la fuente
  ok   - perdidos: entrar
  ok   - perdidos: encontrarlos
  ok   - perdidos: entrar, al reves
  ok   - perdidos: encontrarlos, al reves
  ok   - perdidos: entrar, de uno en uno
  ok   - perdidos: encontrarlos, de uno en uno
  ok   - perdidos: entrar, de uno en uno, al reves
  ok   - perdidos: encontrarlos, de uno en uno, al reves

=== P5b-04: tiras del editor de video ===
Info: Saved as "a.blend"
  ok   - tiras: entrar
  ok   - tiras: entrar, al reves
  ok   - tiras: intercambiar dos tiras
  ok   - tiras: intercambiar dos tiras, al reves
  ok   - tiras: recortar y cambiar de canal
  ok   - tiras: recortar y cambiar de canal, al reves
  ok   - tiras: recortar lo que usa un efecto
  ok   - tiras: recortar lo que usa un efecto, al reves
  ok   - tiras: otra foto
  ok   - tiras: otra foto, al reves
  ok   - tiras: la fuente de siempre
  ok   - tiras: la fuente de siempre, al reves
  ok   - tiras: mover una meta
  ok   - tiras: mover una meta, al reves
  ok   - tiras: cambiar nombre
  ok   - tiras: cambiar nombre, al reves
  ok   - tiras: quitar una tira y su efecto
  ok   - tiras: quitar una tira y su efecto, al reves
  ok   - tiras: quitar una meta
  ok   - tiras: quitar una meta, al reves
  ok   - las tiras del Cliente leen de su cache
  ok   - volver a crear una tira no quita sus keyframes
  ok   - sin cambios en la escena, no se buscan sus ficheros
  ok   - si cambia algo de ella, se envia
  ok   - y si se edita la foto de una tira, tambien
  ok   - una tira que no se puede crear no impide las demas
  ok   - sin su fichero, una tira ocupa lo mismo
  ok   - y sigue siendo de un fotograma, para leerla despues
  ok   - cuando aparece, se lee entera
  ok   - y se quitan todas
  ok   - un sonido perdido viaja con su nombre

=== P5b-05: varias escenas ===
  ok   - una escena recien creada recibe sus objetos y colecciones
  ok   - y lo que este Cliente oculta sigue oculto
  ok   - EMPTY: Blender copia el uuid
  ok   - EMPTY: la escena nueva se envia, y no la de antes
  ok   - EMPTY: despues, cada una es la suya
  ok   - LINK_COPY: Blender copia el uuid
  ok   - LINK_COPY: la escena nueva se envia, y no la de antes
  ok   - LINK_COPY: despues, cada una es la suya

=== P5b-05: escenas copiadas y deshacer en otra escena ===
  ok   - nada nuevo que enviar
  ok   - una escena copiada es nueva
  ok   - se envia con su propio uuid
  ok   - una sola vez
  ok   - deshacer en la escena que se ve no repasa las demas
  ok   - si vuelve a otra escena, se repasa todo
  ok   - y llega lo que se deshizo, aunque este animado
  ok   - sin dejar nada pendiente

=== P5b-05: rigs en escenas que el Cliente no tiene delante ===
  ok   - los huesos llegan
  ok   - sin dejar objetos ni colecciones de mas
  ok   - el objeto activo del Cliente es el mismo
  ok   - Blender no le da pose: no se ve
  ok   - el objeto recibe su pose
  ok   - y sigue solo en su escena
  ok   - un hueso nuevo llega y la pose se conserva
  ok   - si un hueso no se puede cargar, no queda nada a medias

=== P5b-05: armatures sin huesos ===
  ok   - sin huesos: entrar
  ok   - sin huesos: huesos nuevos
  ok   - sin huesos: entrar, al reves
  ok   - sin huesos: huesos nuevos, al reves
  ok   - sin huesos: entrar, de uno en uno
  ok   - sin huesos: huesos nuevos, de uno en uno
  ok   - sin huesos: entrar, de uno en uno, al reves
  ok   - sin huesos: huesos nuevos, de uno en uno, al reves

=== P5b-05: deshacer una copia antes de que llegue ===
  ok   - el Client sigue en la sesion
  ok   - y recibe lo que viene despues
  ok   - un fallo al entrar en la sesion si la cierra

=== P5b-05: lo que lleva el ZIP ===
  ok   - ni documentos, ni parches, ni tests, ni herramientas
  ok   - solo las carpetas que el add-on usa

=== P5b-06: editar mientras el Host reproduce ===
  ok   - reproducir sin editar no lee ni envia nada: [[], [], [], [], []] []
  ok   - una malla llega con el siguiente fotograma: ['malla quieta']00:19.454  undo             | ERROR called with a nullptr target step
00:19.469  undo             | ERROR called with a nullptr target step
WARNING:root:Action 'llega' lost keyframes on reload: 6 -> 0 (payload carried 0 curve(s))
WARNING:root:Action 'llega' received no slots but already holds 3 curves; keeping the existing keyframes instead of
wiping them
WARNING:root:Action 'animadaAction' lost keyframes on reload: 9 -> 6 (payload carried 3 curve(s))
WARNING:root:Skipping node 30b451e3-8aa9-43b6-9f74-1d9ec2829c22 removal
WARNING:root:Skipping node 67613b1e-fd7f-4156-b076-0cd47d9a20cf removal
WARNING:root:Skipping node a5bb4c1b-e5ef-405e-bbc9-7fcf6603cb03 removal
WARNING:root:Skipping node 1dd96aa3-c3c8-4a36-9e3a-ffb92bae0cdc removal
WARNING:root:Skipping node d9f40ae7-9619-4c42-8fb3-9dd387fe983a removal
WARNING:root:Skipping node ae00fc2d-6284-40fd-ac57-eb5da21f4db8 removal
WARNING:root:Skipping node 63b159af-b1ff-4caf-b1b4-0b433a243e10 removal
WARNING:root:Skipping node 63912568-cc4a-4f2c-bf5d-36af584fd223 removal
WARNING:root:Skipping node 9cbd0779-8489-4e1e-9f3c-017b0f4f2417 removal
WARNING:root:Skipping node 38801673-efb7-4798-b2c9-228f5b74dc2a removal
WARNING:root:Skipping node 8a2034f9-4527-43e1-a343-894f05637648 removal
WARNING:root:Skipping node d0aa3944-70a7-463c-b369-e553a5f8b3f4 removal
WARNING:root:Skipping node 54ba130d-0c85-4194-85cb-374e600970bb removal

  ok   - una sola vez
  ok   - el primer keyframe de un objeto, con su Action: ['quieto']
  ok   - y ya no se vuelve a leer en cada fotograma: []
  ok   - un keyframe de algo que ya se anima: ['brillo', 'accion']
  ok   - tambien si se borra
  ok   - y el de un material: ['brillo', 'accion brillo']
  ok   - un modificador de lo que se anima: ['brillo', 'animado']
  ok   - sin operador, lo que se anima espera
  ok   - y se envia al parar: ['brillo']
  ok   - sin guardar lo reproducido
  ok   - parar otra vez no repasa nada
  ok   - en mitad de un arrastre, nada
  ok   - lo que restaura un deshacer se envia
  ok   - el Cliente no envia nada
  ok   - un operador cuenta una sola vez
  ok   - seleccionar no edita
  ok   - la malla no cambio
  ok   - si su malla se envia aparte, el objeto lo tiene en cuenta

=== P5b-06: entrar en la escena del Host ===
  ok   - sin saber quien es el Host, espera
  ok   - otro Cliente no cuenta
  ok   - ni un Host que aun no dice su escena
  ok   - si la escena no ha llegado, espera
  ok   - entra en la escena del Host
  ok   - y desaparece la vacia que le sobraba
  ok   - las del Host se conservan
  ok   - una escena vacia del Host no se borra
  ok   - ni una que tenga objetos
  ok   - ni una con coleccion
  ok   - ni una con tiras
  ok   - se busca por el nombre que tiene en el Host
  ok   - si falta algo, reintenta
  ok   - si entra tarde, deshacer no trae la escena de antes
  ok   - el Host se queda donde esta

=== P5b-06: la seleccion del Cliente tras deshacer ===
  ok   - los encuentra
  ok   - sin buscarlos en cada redibujado
  ok   - si uno se borra, no falla
  ok   - y si vuelve, se dibuja otra vez

=== P5b-06: Apply delay y los errores al aplicar ===
  ok   - de fabrica vale 0
  ok   - Edit mode updates sigue desactivado
  ok   - 5 intentos y un solo error escrito: 1
  ok   - otro dato que falla se escribe tambien

=== P5b-07: Ctrl+Z en el Cliente ===
  ok   - hay un keyframe temporal: [5.0, 7.0]
  ok   - lo que llego sigue ahi: [5.0]
  ok   - y no se deshace nada
  ok   - en el Host se deshace como siempre
  ok   - y sin sesion tambien

=== P5b-07: borrar todos los keyframes ===
  ok   - llegan los 6
  ok   - y se borran los 6
  ok   - sin soltar la Action ni su slot
  ok   - si vuelven, tambien
  ok   - un dato sin slots no borra nada

=== P5b-07b: Ctrl+Z deshace lo propio del Cliente ===
  ok   - vuelve lo ultimo que se movio, y solo eso
  ok   - y despues lo anterior
  ok   - vuelve una malla editada
  ok   - se quita un keyframe de algo animado
  ok   - y el primero de algo sin animar
  ok   - y un modificador
  ok   - se quita una copia, aunque despues se moviera
  ok   - no lo que ya estaba antes de la sesion
  ok   - lo borrado vuelve a su coleccion
  ok   - con su animacion y sus hijos
  ok   - vuelve la pose, con o sin animacion
  ok   - vuelve a lo ultimo que llego del Host
  ok   - en Edit Mode espera a salir
  ok   - varios cambios de lo mismo se comparan una vez
  ok   - sin nada propio que deshacer, no cambia nada
  ok   - se recuerda cada operacion
  ok   - se recuerda cada operacion al reproducir

=== P5b-07b: el Cliente dibuja cada dato en vivo ===
  ok   - sin datos no se redibuja nada
  ok   - con cada dato, los editores de keyframes y solo ellos

=== P5b-07b: arrastrar el rango de fotogramas ===
  ok   - un cambio suelto se envia ya
  ok   - los pasos de un arrastre no
  ok   - al soltar se envia el ultimo
  ok   - otro arrastre
  ok   - si no para, se envia una vez por segundo
  ok   - una escena nueva no espera
  ok   - ni lo que no es una escena
  ok   - un objeto editado no espera por la escena
  ok   - cargarla no rellena el historial de deshacer

=== P5b-07c: cada pose llega y se aplica sin esperar ===
  ok   - llegan todas y en orden
  ok   - sin esperar a la siguiente tanda: 0.000 s
  ok   - y se detiene al momento
  ok   - sin reproducir se aplica al momento
  ok   - al reproducir, antes del fotograma, y solo lo ultimo
  ok   - no entre dos fotogramas
  ok   - si la reproduccion se detiene, tampoco espera
  ok   - un cambio de fotograma sin reproducir no lo adelanta
  ok   - lo acumulado se aplica de una vez

=== P5b-07c: las curvas temporales se conservan ===
  ok   - rig: al cambiar de fotograma no se crean otras
  ok   - rig: un solo keyframe temporal, en el fotograma del Host
  ok   - rig: esta donde dice el keyframe temporal
  ok   - rig: se sabe si alguien lo movio en el Cliente
  ok   - rig: al deseleccionar no queda nada
  ok   - quieto: al cambiar de fotograma no se crean otras
  ok   - quieto: un solo keyframe temporal, en el fotograma del Host
  ok   - quieto: esta donde dice el keyframe temporal
  ok   - quieto: se sabe si alguien lo movio en el Cliente
  ok   - quieto: al deseleccionar no queda nada
  ok   - animado: al cambiar de fotograma no se crean otras
  ok   - animado: un solo keyframe temporal, en el fotograma del Host
  ok   - animado: esta donde dice el keyframe temporal
  ok   - animado: se sabe si alguien lo movio en el Cliente
  ok   - animado: al deseleccionar no queda nada
  ok   - si el objeto cambia de Action, no queda nada en ninguna

=== P5b-07c: Ctrl+Z del Cliente sin leer el rig entero ===
  ok   - mover un hueso se deshace sin comparar el rig
  ok   - y mover un objeto, tampoco
  ok   - el primer keyframe de un objeto se quita
  ok   - otra operacion si se compara entera
  ok   - un Ctrl+Z no cuenta como un cambio
  ok   - lo que Blender corrige se carga una sola vez
  ok   - y despues se ve si cambia
  ok   - lo que mueve el Host en vivo no gasta un Ctrl+Z

669/669 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f5_ds6p56jd\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f5_ds6p56jd\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f5_ds6p56jd\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})
WARNING:root:Constraint 'Action': could not resolve the Action 'open_hand'
WARNING:root:Constraint 'no_slot': could not resolve the Action 'open_hand'
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5.py:484: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  datablock.use_nodes = True
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5.py:489: DeprecationWarning: 'World.use_nodes' is
expected to be removed in Blender 6.0
  datablock.use_nodes = True
WARNING:root:Grease pencil vertex groups are not supported yet. More info:
https://gitlab.com/slumber/multi-user/-/issues/161

=== P5-01e: propiedades personalizadas de hueso y drivers ===
  ok   - Host: drivers validos y sin huesos colapsados
  ok   - Cliente: 0 drivers invalidos (hay 0)
  ok   - Cliente: 0 huesos colapsados (hay 0)
  ok   - stretch_length: mismo valor y tipo (1.0)
  ok   - ik_fk_switch: mismo valor y tipo (0.25)
  ok   - pole_parent: mismo valor y tipo (1)
  ok   - enabled: mismo valor y tipo (True)
  ok   - rig_type: mismo valor y tipo ('biped')
  ok   - offsets: la lista llega igual
  ok   - grupos de otros add-ons y punteros no viajan
  ok   - una propiedad que solo existe en el Cliente se conserva
  ok   - recargar conserva los 5 drivers, tambien los de constraints
  ok   - la influencia del constraint sigue a su driver (0.25)
  ok   - un cambio posterior del Host llega por delta
  ok   - el driver usa el valor nuevo
  ok   - un dump anterior al parche carga sin error ni borrar propiedades

=== P5-01e: drivers de modificadores tras recargar ===
  ok   - el driver del modificador sobrevive a la recarga (0.75)

=== P5-01f: targets del constraint Armature ===
  ok   - primera carga: mismo objeto, hueso, peso y orden (4 de 4 targets)
  ok   - primera carga: el driver del peso es valido
  ok   - recarga: mismo objeto, hueso, peso y orden (4 de 4 targets)
  ok   - recarga: el driver del peso es valido
  ok   - el constraint Armature de objeto tambien conserva sus targets

=== P5-01f: Action del constraint Action ===
  ok   - la Action del constraint se declara como dependencia
  ok   - primera carga: misma Action y mismo slot
  ok   - primera carga: Action sin slot, igual que en el Host
  ok   - primera carga: un constraint sin Action sigue sin Action
  ok   - recarga: misma Action y mismo slot
  ok   - recarga: Action sin slot, igual que en el Host
  ok   - recarga: un constraint sin Action sigue sin Action
  ok   - si la Action no existe, la carga termina sin error

=== P5-01f: shape keys de curva ===
  ok   - BEZIER: posicion, radio, tilt y asas de cada punto
  ok   - NURBS: posicion, radio, tilt y asas de cada punto

=== P5-01g: curvas de influencia tras recargar ===
  ok   - en_US, primera carga: cada curva sigue en 'Child Of'
  ok   - en_US, primera carga: los drivers de otro objeto tambien
  ok   - en_US, primera carga: conserva su Action y su slot
  ok   - en_US, recarga: cada curva sigue en 'Child Of'
  ok   - en_US, recarga: los drivers de otro objeto tambien
  ok   - en_US, recarga: conserva su Action y su slot
  ok   - es, primera carga: cada curva sigue en 'Subordinar'
  ok   - es, primera carga: los drivers de otro objeto tambien
  ok   - es, primera carga: conserva su Action y su slot
  ok   - es, recarga: cada curva sigue en 'Subordinar'
  ok   - es, recarga: los drivers de otro objeto tambien
  ok   - es, recarga: conserva su Action y su slot

=== P5-02: nodo activo y textura de Solid ===
  ok   - material, Host: activo Color, textura Color
  ok   - material, primera carga: ('Color', ['Color'])
  ok   - material, recarga: ('Color', ['Color'])
  ok   - material, Host: activo Math, textura Color
  ok   - material, primera carga: ('Math', ['Color'])
  ok   - material, recarga: ('Math', ['Color'])
  ok   - material, Host: activo Math, textura None
  ok   - material, primera carga: ('Math', [])
  ok   - material, recarga: ('Math', [])
  ok   - material, Host: activo None, textura None
  ok   - material, primera carga: (None, [])
  ok   - material, recarga: (None, [])
  ok   - World, Host: activo Color, textura Color
  ok   - World, primera carga: ('Color', ['Color'])
  ok   - World, recarga: ('Color', ['Color'])
  ok   - World, Host: activo Math, textura Color
  ok   - World, primera carga: ('Math', ['Color'])
  ok   - World, recarga: ('Math', ['Color'])
  ok   - World, Host: activo Math, textura None
  ok   - World, primera carga: ('Math', [])
  ok   - World, recarga: ('Math', [])
  ok   - World, Host: activo None, textura None
  ok   - World, primera carga: (None, [])
  ok   - World, recarga: (None, [])
  ok   - grupo, Host: activo Color, textura Color
  ok   - grupo, primera carga: ('Color', ['Color'])
  ok   - grupo, recarga: ('Color', ['Color'])
  ok   - grupo, Host: activo Math, textura Color
  ok   - grupo, primera carga: ('Math', ['Color'])
  ok   - grupo, recarga: ('Math', ['Color'])
  ok   - grupo, Host: activo Math, textura None
  ok   - grupo, primera carga: ('Math', [])
  ok   - grupo, recarga: ('Math', [])
  ok   - grupo, Host: activo None, textura None
  ok   - grupo, primera carga: (None, [])
  ok   - grupo, recarga: (None, [])
  ok   - un cambio de nodo activo llega por delta
  ok   - si el nodo no existe, queda activo el de salida
  ok   - el nodo activo no cambia la salida que se renderiza
  ok   - un grupo sin nodo de salida carga sin error
  ok   - un dump anterior al parche carga sin error

=== P5-03: orden de los pesos por vertice ===
  ok   - malla, Host: el orden de partida no es el de los grupos
  ok   - malla, primera carga: mismos pesos en el mismo orden
  ok   - malla, primera carga: mismos grupos, tambien el vacio
  ok   - malla, recarga: mismos pesos en el mismo orden
  ok   - malla, recarga: mismos grupos, tambien el vacio
  ok   - malla: un cambio de pesos llega por delta
  ok   - malla: una sesion guardada antes del parche carga sus pesos
  ok   - lattice, Host: el orden de partida no es el de los grupos
  ok   - lattice, primera carga: mismos pesos en el mismo orden
  ok   - lattice, primera carga: mismos grupos, tambien el vacio
  ok   - lattice, recarga: mismos pesos en el mismo orden
  ok   - lattice, recarga: mismos grupos, tambien el vacio
  ok   - lattice: un cambio de pesos llega por delta
  ok   - lattice: una sesion guardada antes del parche carga sus pesos
  ok   - Grease Pencil con grupos no rompe el dump

=== P5-04 B: modificadores y suavizado de curvas ===
  ok   - Host: la entrada y salida gradual de partida es 4 y 30
  ok   - primera carga: el modificador Noise llega igual
  ok   - primera carga: el modificador Generator llega igual
  ok   - primera carga: el modificador Limits llega igual
  ok   - primera carga: el modificador Envelope llega igual
  ok   - primera carga: cada curva conserva su suavizado
  ok   - primera carga: la curva vale lo mismo (0.000000)
  ok   - recarga: el modificador Noise llega igual
  ok   - recarga: el modificador Generator llega igual
  ok   - recarga: el modificador Limits llega igual
  ok   - recarga: el modificador Envelope llega igual
  ok   - recarga: cada curva conserva su suavizado
  ok   - recarga: la curva vale lo mismo (0.000000)
  ok   - un dump anterior al parche carga sin error
  ok   - driver, primera carga: llegan los 4 modificadores de su curva
  ok   - driver, primera carga: mismo resultado (2.2798, Host 2.2798)
  ok   - driver, recarga: llegan los 4 modificadores de su curva
  ok   - driver, recarga: mismo resultado (2.2798, Host 2.2798)
  ok   - una curva con ciclos conserva las asas de sus keyframes
  ok   - y un driver con ciclos tambien
  ok   - un modificador sin nombre no obliga a crear el driver otra vez
  ok   - una sesion guardada antes del parche carga los modificadores

=== P5-04 A: recarga de un rig sin cambios ===
  ok   - no se reconstruyen: constraints de los huesos
  ok   - no se reconstruyen: constraints del objeto
  ok   - no se reconstruyen: drivers
  ok   - no se reconstruyen: huesos
  ok   - no se reconstruyen: constraints de los huesos
  ok   - no se reconstruyen: constraints del objeto
  ok   - no se reconstruyen: drivers
  ok   - no se reconstruyen: huesos
  ok   - no se reconstruyen: constraints de los huesos
  ok   - no se reconstruyen: constraints del objeto
  ok   - no se reconstruyen: drivers
  ok   - no se reconstruyen: huesos
  ok   - llega el cambio de un constraint
  ok   - y no se toca nada de los otros huesos
  ok   - llega el cambio de un driver
  ok   - y los demas drivers siguen siendo los mismos (5)

=== P5-04 A: lo cambiado en el Cliente se corrige ===
  ok   - se aplica una diferencia de 0.00002
WARNING:root:Action 'client' lost keyframes on reload: 11 -> 10 (payload carried 3 curve(s))
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5.py:1152: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  host.use_nodes = True
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5.py:1152: DeprecationWarning: 'World.use_nodes' is
expected to be removed in Blender 6.0
  host.use_nodes = True
C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\tests\test_fase5.py:1352: DeprecationWarning: 'Material.use_nodes' is
expected to be removed in Blender 6.0
  material.use_nodes = True
WARNING:root:Action 'rig' lost keyframes on reload: 13 -> 4 (payload carried 1 curve(s))
  ok   - una de 0.000005 queda dentro de la tolerancia
  ok   - la rotacion vuelve con su modo
  ok   - vuelve el constraint borrado y se va el agregado
  ok   - vuelve el driver borrado y se va el agregado
  ok   - el driver editado vuelve a su expresion
  ok   - los drivers invalidos (3) se crean de nuevo
  ok   - un hueso movido en modo edicion vuelve a su sitio

=== P5-04 A: Cliente en pausa en otro fotograma ===
  ok   - primera carga: objeto, hueso y driver en su fotograma: [4.0, 4.0, 21.0]
  ok   - recarga: objeto, hueso y driver en su fotograma: [4.0, 4.0, 21.0]

=== P5-04 A: radios de los huesos conectados ===
  ok   - Host: los dos radios de partida son distintos
  ok   - llega el radio de la cola del padre
  ok   - la recarga no reconstruye los huesos

=== P5-04 A: recarga de una accion ===
  ok   - sin cambios no se escriben curvas: []
  ok   - un keyframe nuevo escribe su curva: [2]
  ok   - y el keyframe llega
  ok   - las curvas tocadas en el Cliente vuelven: [0, 1]

=== P5-04 A: recarga de una malla con pesos y shape keys ===
  ok   - sin cambios: los pesos no se reconstruyen
  ok   - sin cambios: las shape keys no se reconstruyen
  ok   - sin cambios: los modificadores no se reconstruyen
  ok   - otro valor de shape key: los pesos no se reconstruyen
  ok   - otro valor de shape key: las shape keys no se reconstruyen
  ok   - el valor de la shape key se corrige
  ok   - un peso cambiado: los pesos se reconstruyen
  ok   - un peso cambiado: las shape keys no se reconstruyen
  ok   - el peso y el modificador se corrigen
  ok   - una shape key deformada: los pesos no se reconstruyen
  ok   - una shape key deformada: las shape keys se reconstruyen
  ok   - la shape key se corrige y conserva su driver
  ok   - un vertice movido vuelve, con sus pesos y shape keys

=== P5-04 A: recarga de nodos ===
  ok   - material: no se reconstruyen los nodos
  ok   - material: el nodo activo se corrige: ('Math', ['Color'])
  ok   - material: el valor y el enlace tocados se corrigen
  ok   - World: no se reconstruyen los nodos
  ok   - World: el nodo activo se corrige: ('Math', ['Color'])
  ok   - World: el valor y el enlace tocados se corrigen
  ok   - grupo: no se reconstruyen los nodos
  ok   - grupo: el nodo activo se corrige: ('Math', ['Color'])
  ok   - grupo: el valor y el enlace tocados se corrigen

=== P5-05: editar una accion en el Host ===
  ok   - insertar un keyframe: llega igual
  ok   - insertar un keyframe: solo viaja lo que cambia (1149 de 20872 bytes)
  ok   - insertar en un hueso con comilla en el nombre: llega igual
  ok   - insertar en un hueso con comilla en el nombre: solo viaja lo que cambia (1137 de 20918 bytes)
  ok   - mover un keyframe: llega igual
  ok   - mover un keyframe: solo viaja lo que cambia (247 de 20964 bytes)
  ok   - cambiar la interpolacion: llega igual
  ok   - cambiar la interpolacion: solo viaja lo que cambia (135 de 20964 bytes)
  ok   - borrar un keyframe: llega igual
  ok   - borrar un keyframe: solo viaja lo que cambia (1079 de 20964 bytes)
  ok   - curva nueva: llega igual
  ok   - curva nueva: solo viaja lo que cambia (480 de 20918 bytes)
  ok   - borrar una curva del medio: llega igual
  ok   - borrar una curva del medio: solo viaja lo que cambia (578 de 21102 bytes)
  ok   - insertar en varias curvas a la vez: llega igual
  ok   - insertar en varias curvas a la vez: solo viaja lo que cambia (3321 de 20822 bytes)
  ok   - sin cambios no se envia nada

=== P5-05: cambios entre dos volcados cualesquiera ===
  ok   - 1500 pares al azar llegan iguales (0 mal)

=== P5-05: coste en el Host ===
  ok   - rig sin cambios: ni DeepDiff ni envio
  ok   - esqueleto sin cambios: ni DeepDiff ni envio
  ok   - material sin cambios: ni DeepDiff ni envio
  ok   - 10 huesos: comparar cuesta menos que leer (leer 0.0086 s, sin cambios 0.0001 s, un keyframe 0.0012 s)
  ok   - 100 huesos: comparar cuesta menos que leer (leer 0.0917 s, sin cambios 0.0008 s, un keyframe 0.0013 s)
  ok   - 500 huesos: comparar cuesta menos que leer (leer 0.4208 s, sin cambios 0.0038 s, un keyframe 0.0052 s)

=== P5-05: lecturas rapidas ===
  ok   - keyframes: interpolation
  ok   - keyframes: easing
  ok   - keyframes: handle_left_type
  ok   - keyframes: type
  ok   - malla recien creada
  ok   - malla con costuras, bordes, suavizado y materiales
  ok   - malla con un atributo ajeno del mismo nombre
  ok   - malla vacia

=== P5-05: imagenes ===
  ok   - un archivo sin cambios no se vuelve a leer
  ok   - un archivo cambiado llega, aunque mida lo mismo
  ok   - empaquetadas sin cambios: una lectura por vez: [(1, []), (1, []), (1, []), (1, [])]
  ok   - un ajuste nuevo llega al momento
  ok   - otro contenido llega al momento
  ok   - otro contenido del mismo tamano llega por turno: [[], [0], [], []]

=== P5-05b: cambiar de fotograma en el Host ===
  ok   - sin cambio de fotograma se envia al momento
  ok   - al cambiar de fotograma no se lee nada: []
  ok   - mientras no se detiene, espera
  ok   - al detenerse se envia lo que cambio: ['action', 'material']
  ok   - sin leer los objetos que solo se animan: ['action', 'material']
  ok   - y no se repite
  ok   - un objeto sin animacion que se movio se envia
  ok   - un keyframe despues del scrub se envia al momento
  ok   - y tambien despues de reproducir la animacion
  ok   - lo que restaura un deshacer se envia
  ok   - no se envia en mitad de un arrastre
  ok   - al terminar la sesion se olvida lo pendiente
  ok   - el Cliente no deja nada pendiente

=== P5-06: como se dibujan los huesos ===
  ok   - primera carga: cada hueso apunta como el hueso que toma de guia
  ok   - primera carga: custom_shape_translation llega: (1.0, 2.0, 3.0)
  ok   - primera carga: custom_shape_rotation_euler llega: (0.5, 0.25, 0.125)
  ok   - primera carga: custom_shape_wire_width llega: 4.0
  ok   - primera carga: use_transform_at_custom_shape llega: True
  ok   - primera carga: use_transform_around_custom_shape llega: True
  ok   - primera carga: hide llega: True
  ok   - recarga: cada hueso apunta como el hueso que toma de guia
  ok   - recarga: custom_shape_translation llega: (1.0, 2.0, 3.0)
  ok   - recarga: custom_shape_rotation_euler llega: (0.5, 0.25, 0.125)
  ok   - recarga: custom_shape_wire_width llega: 4.0
  ok   - recarga: use_transform_at_custom_shape llega: True
  ok   - recarga: use_transform_around_custom_shape llega: True
  ok   - recarga: hide llega: True
  ok   - cambiarlo o quitarlo en el Host tambien llega
  ok   - un dump anterior al parche carga sin error

=== P5-06: tipos de asa de las curvas Bezier ===
  ok   - primera carga: llegan los tipos: [('AUTO', 'AUTO'), ('VECTOR', 'VECTOR'), ('ALIGNED', 'ALIGNED'), ('FREE', 'FREE')]
  ok   - primera carga: y las asas quedan en su sitio (0.000000)
  ok   - recarga: llegan los tipos: [('AUTO', 'AUTO'), ('VECTOR', 'VECTOR'), ('ALIGNED', 'ALIGNED'), ('FREE', 'FREE')]
  ok   - recarga: y las asas quedan en su sitio (0.000000)
  ok   - al mover un punto, las asas automaticas responden igual
  ok   - un dump anterior al parche carga sin error

WARNING:root:Action 'rig' lost keyframes on reload: 13 -> 4 (payload carried 1 curve(s))
=== P5-06: silenciado y extrapolacion de las curvas ===
  ok   - primera carga: llegan los dos ajustes: [('LINEAR', False), ('CONSTANT', True)]
  ok   - primera carga: la curva sigue igual despues del ultimo keyframe
  ok   - recarga: llegan los dos ajustes: [('LINEAR', False), ('CONSTANT', True)]
  ok   - recarga: la curva sigue igual despues del ultimo keyframe
  ok   - dejar de silenciarla tambien llega
  ok   - un dump anterior al parche carga sin error
  ok   - un driver silenciado llega silenciado

=== P5-06: una transformacion terminada no sigue en curso ===
  ok   - soltar el hueso basta para volver a enviar
  ok   - un arrastre se detecta aunque sea el primero
  ok   - tambien en otra ventana o debajo de otro operador
  ok   - otro operador en curso no detiene el envio

=== P5-06: keyframes temporales del Cliente ===
  ok   - el temporal esta puesto
  ok   - si llega la Action de otro objeto, el temporal se quita al terminar
  ok   - tampoco queda si llega un material animado
  ok   - si llega la Action, queda el keyframe del Host
  ok   - si llega el objeto y con el su Action, queda el keyframe del Host
  ok   - si el rig cambia de Action, se quita de la anterior
  ok   - y pasa a la nueva
  ok   - de donde tambien se quita al terminar
  ok   - si el rig recibe una Action durante el arrastre, la conserva
  ok   - sin dejar la Action temporal

=== P5-07: que es una edicion de un objeto ===
  ok   - rig: sin tocarlo, nada
  ok   - skin: sin tocarlo, nada
  ok   - RigData: sin tocarlo, nada
  ok   - posar un hueso no lo es, ni lo que mueve con drivers
  ok   - (los drivers se movieron)
  ok   - ni la malla que deforma, aunque cambie una shape key con driver
  ok   - ni una propiedad que escribe la animacion
  ok   - mover un objeto si, aunque su Action anime otra cosa
  ok   - tambien si ya va por el canal en vivo (AC-F5C-36)
  ok   - mover otro objeto sin animacion si lo es
  ok   - si lo es: un constraint de hueso nuevo
  ok   -    y no se repite
  ok   - si lo es: la influencia de un constraint
  ok   -    y no se repite
  ok   - si lo es: el peso de un destino
  ok   -    y no se repite
  ok   - si lo es: una propiedad de hueso
  ok   -    y no se repite
  ok   - si lo es: una propiedad de hueso nueva
  ok   -    y no se repite
  ok   - si lo es: el modo de rotacion
  ok   -    y no se repite
  ok   - si lo es: la forma de un hueso
  ok   -    y no se repite
  ok   - si lo es: bloquear un canal de IK
  ok   -    y no se repite
  ok   - si lo es: un driver
  ok   -    y no se repite
  ok   - si lo es: dejar el objeto sin Action
  ok   -    y no se repite
  ok   - si lo es: la visualizacion
  ok   -    y no se repite
  ok   - si lo es: un hueso que no deforma
  ok   -    y no se repite
  ok   - si lo es: el nombre
  ok   -    y no se repite
  ok   - si lo es: el color
  ok   -    y no se repite
  ok   - si lo es: no renderizar
  ok   -    y no se repite
  ok   - si lo es: un modificador nuevo
  ok   -    y no se repite
  ok   - si lo es: un valor de modificador
  ok   -    y no se repite
  ok   - si lo es: el orden de los modificadores
  ok   -    y no se repite
  ok   - si lo es: quitar un modificador
  ok   -    y no se repite
  ok   - si lo es: un constraint de objeto
  ok   -    y no se repite
  ok   - si lo es: quitarlo
  ok   -    y no se repite
  ok   - si lo es: un peso
  ok   -    y no se repite
  ok   - si lo es: un grupo de vertices
  ok   -    y no se repite
  ok   - si lo es: el valor de una shape key
  ok   -    y no se repite
  ok   - si lo es: la forma de una shape key
  ok   -    y no se repite
  ok   - si lo es: quitar una shape key
  ok   -    y no se repite
  ok   - si lo es: quitar el padre
  ok   -    y no se repite

=== P5-07: editar con algo seleccionado ===
  ok   - soltar una pose no envia nada, ni lee nada entero: []
  ok   - lo compara en pasos cortos: 42 pasos
  ok   - un constraint de hueso se envia al momento: ['rig']
  ok   - sin la pose, que no tiene keyframe
  ok   - y no se repite
  ok   - un ajuste de hueso de la armadura se envia
  ok   - un modificador de otro objeto se envia
  ok   - mover el objeto seleccionado, si esta animado, no se envia: []
  ok   - su visualizacion si, sin el movimiento: ['box'] 0.0
  ok   - mover uno que no lo esta se envia
  ok   - deseleccionar antes de que se envie no lo pierde
  ok   - aplicar la transformacion envia malla y objeto: ['box', 'box']
  ok   - un padre nuevo va con su transformacion
  ok   - en mitad de un arrastre no se envia
  ok   - y al soltar si
  ok   - mientras un valor cambia, espera
  ok   - y mientras cambia el fotograma
  ok   - un objeto en modo edicion espera sin parar a los demas
  ok   - un deshacer hace empezar la comparacion de nuevo
  ok   - al terminar la sesion se olvida lo pendiente
  ok   - el Cliente no compara nada

356/356 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_livesync_0h7q0hix\multi_user\bl_types\bl_material.py:41:
SyntaxWarning: invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_livesync_0h7q0hix\multi_user\preferences.py:33: SyntaxWarning: invalid escape
sequence '\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_livesync_0h7q0hix\multi_user\preferences.py:34: SyntaxWarning: invalid escape
sequence '\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})
WARNING:root:Animation dep stranded-action is stranded in state 3; forcing it back to UP
Staged package at C:\Users\israe\AppData\Local\Temp\mu_livesync_0h7q0hix

=== Addon registration ===
  ok   - WindowManager.session exists
  ok   - DD-50: global_live_sync property removed
  ok   - pose_live_sync property registered
  ok   - clients property still registered (not clobbered)
  ok   - DD-50: wm.session_toggle_live_sync operator removed
  ok   - wm.session_datablock_commit operator still registered
  ok   - DD-50: global_live_sync attribute absent
  ok   - pose_live_sync defaults to on
  ok   - DD-50: shared_data.session.live_sync_nodes removed
  ok   - DD-50: session state intact (applied_updates preserved)
  ok   - LiveSyncTimer defined

=== Wire format ===
  ok   - single message round-trips
  ok   - batched messages decode
  ok   - partial header yields nothing
  ok   - split delivery reassembles

=== Long messages ===
  ok   - 238 bones take 1728 bytes
  ok   - half a message waits
  ok   - and it survives the round-trip
  ok   - what cannot be read is refused
  ok   - what cannot be read is refused

=== TCP transport ===
  ok   - viewer connects to the broadcaster
  ok   - message is delivered intact
  ok   - receiver reports disconnected after stop

=== Temporary keyframe overlay ===
  ok   - state moves to INTERACTING on start
  ok   - temp keyframe written at frame 30
  ok   - Y channel written
  ok   - one temp keyframe added to the curve
  ok   - pre-existing keyframe at frame 1 untouched
  ok   - pre-existing keyframe at frame 50 untouched
  ok   - second update rewrites the same keyframe
  ok   - no duplicate keyframe created
  ok   - old frame cleared
  ok   - overlay relocated to the new frame
  ok   - cancel removes the keyframe
  ok   - curve back to its original 2 keyframes
  ok   - state returns to IDLE after end
  ok   - no orphaned edit tracking left behind
  ok   - missing rotation/scale curves created
  ok   - curves we created are removed on confirm
  ok   - confirm leaves no orphan keyframe

=== Overwriting an existing keyframe (Case A) ===
  ok   - existing keyframe overwritten with the edit
  ok   - overwrite did not add a point
  ok   - cancel restores the original keyframe value
  ok   - cancel restores the original handle

=== Edge cases ===
  ok   - unknown armature ignored without tracking
  ok   - unknown bone ignored without tracking
  ok   - an update after end does not resurrect the overlay
  ok   - no overlay tracked after a rejected revival
  ok   - no-Action armature gets a temporary Action keyframe (D-60)
  ok   - no-Action temporary Action removed and state restored (D-60)

=== Update without a start ===
  ok   - an update with no start still opens the overlay
  ok   - temp keyframe written from the revived overlay

=== Heartbeat re-sends an unchanged pose ===
  ok   - the first update is broadcast
  ok   - an unchanged pose is not re-broadcast
  ok   - a heartbeat re-broadcasts the unchanged pose
  ok   - a heartbeat does not count as motion

=== Client timeline is never altered ===
  ok   - viewer frame_current untouched by an overlay
  ok   - overlay is written at the Host's frame, not the viewer's
  ok   - viewer frame_current untouched by a Host scrub
  ok   - overlay followed the Host's scrub
  ok   - no frame-follow helper exists on the applier

=== Host streamer ===
  ok   - streamer starts IDLE
  ok   - no traffic while no transform is running
  ok   - streamer stays IDLE
  ok   - reset returns to IDLE

=== Commit control is one-shot after F1 removal (DD-50) ===
  ok   - is_host() is False by default
  ok   - no interactive transform detected while idle
  ok   - handlers and the streamers ask the same function
  ok   - streamer uses the shared transform predicate
  ok   - a selected-but-not-dragged bone does not suppress porcelain
  ok   - pose_stream_active() is True only during a real drag
  ok   - DD-50: SessionToggleLiveSync operator class removed
  ok   - DD-50: global_live_sync setting removed
  ok   - Host draws the one-shot commit button (DD-50)
  ok   - Host commit button is not a toggle (DD-50)
  ok   - viewer draws the one-shot commit button (DD-50)
  ok   - viewer commit button is not a toggle (DD-50)

=== Failed apply leaves no stale marker ===
  ok   - a failed apply leaves no marker behind
  ok   - retrying a failed apply does not accumulate markers

=== Armed push reaches the Action dependency ===
  ok   - owned Action dependency committed
  ok   - owned Action dependency published
  ok   - second owned Action dependency published (DD-51: no COMMON)
  ok   - Action owned by another user is left alone
  ok   - non-Action dependencies are left alone
  ok   - the node itself is not re-published by the helper
  ok   - only a genuinely stranded Action is force-pushed
  ok   - committable Actions push as deltas, not full payloads

=== Action delta detects a moved keyframe ===
  ok   - test scene exposes a location curve
  ok   - moving a keyframe produces a non-empty delta

=== Action delta chain round-trip ===
  ok   - test scene exposes a location curve
  ok   - inserting a keyframe at frame 75 produces a delta
  ok   - sender node.data matches a fresh dump after the patch at 75
  ok   - receiver matches a fresh dump after the insert at 75
  ok   - inserting a keyframe at frame 90 produces a delta
  ok   - sender node.data matches a fresh dump after the patch at 90
  ok   - receiver matches a fresh dump after the insert at 90

=== Action delta round-trip: move and delete ===
  ok   - test scene exposes a location curve
  ok   - move a keyframe: produces a non-empty delta
  ok   - move a keyframe: sender node.data matches a fresh dump after patch
  ok   - move a keyframe: receiver matches a fresh dump after patch
  ok   - delete a keyframe: produces a non-empty delta
  ok   - delete a keyframe: sender node.data matches a fresh dump after patch
  ok   - delete a keyframe: receiver matches a fresh dump after patch

=== Publish rights (owner only, DD-51) ===
  ok   - the Host may publish a node it owns
  ok   - a viewer may not publish, not even a node it owns
  ok   - another peer's node is not publishable, not even by the Host
  ok   - a missing node is never publishable

=== Host-only explicit publish guards (AC-F1-1..6) ===
  ok   - AC-F1-1: Host may publish an owned node
  ok   - AC-F1-1: allowed Host publish emits no warning
  ok   - AC-F1-1: Client may not publish
  ok   - AC-F1-1: denied Client publish emits a WARNING
  ok   - AC-F1-1: missing node is not publishable
  ok   - AC-F1-1: missing node emits a WARNING
  ok   - AC-F1-2: Client commit returns CANCELLED
  ok   - AC-F1-2: Client commit emits a WARNING
  ok   - AC-F1-2: Client remove returns CANCELLED
  ok   - AC-F1-2: Client remove emits a WARNING
  ok   - AC-F1-2: Client explicit routes emit zero porcelain calls
  ok   - AC-F1-3: Host commit still commits and force-pushes
  ok   - AC-F1-3: Host remove still calls porcelain.rm
  ok   - AC-F1-4: SessionCommit.poll stays True
  ok   - AC-F1-4: SessionPropertyRemoveOperator.poll stays True
  ok   - DD-50: Host and Client both draw the one-shot commit button
  ok   - DD-50: global_live_sync setting removed

=== Action reload reuses slots and prunes ===
  ok   - the reload keeps exactly one slot
  ok   - the slot was reused rather than recreated (identifier survives)
  ok   - a curve the dump does not carry is pruned
  ok   - the reload preserved the dumped keyframes exactly
  ok   - a dumped curve is still present after reload
  ok   - the curve keeps the FCurveGroup the dump recorded

=== Modifier object refs survive a reload ===
  ok   - the Armature modifier was dumped
  ok   - the modifier exists after the reload
  ok   - the Armature modifier kept its target object
  ok   - a non-Armature object reference is resolved too

=== Multi-turn rotation is preserved ===
  ok   - rotation_euler channel was keyed
  ok   - 270 degrees is keyed as 270, not normalised to -90
  ok   - the keyed value is not the matrix-decomposed one
  ok   - a matrix-only payload still keys the overlay

=== Invalidate overlays without restoring ===
  ok   - the overlay wrote its temporary keyframe
  ok   - invalidate drops the overlay bookkeeping
  ok   - invalidate returns the applier to idle
  ok   - invalidate leaves the applied curves untouched instead of restoring

=== Unregister ===
  ok   - addon unregistered cleanly

142/142 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f1b_pv1t6ho2\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f1b_pv1t6ho2\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f1b_pv1t6ho2\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})
WARNING:root:PublicationPolicy: blocked Node from Client (viewers never publish the shared graph)
WARNING:root:PublicationPolicy: blocked Commit from Client (viewers never publish the shared graph)
WARNING:root:PublicationPolicy: blocked Delete from Client (viewers never publish the shared graph)
WARNING:root:PublicationPolicy: blocked ServerSnapshot from Client (viewers never publish the shared graph)
WARNING:root:PublicationPolicy: stripped non-presence metadata keys ['frame_set', 'scene_payload']
WARNING:root:PublicationPolicy: dropped UpdateUserMetadata with no allowed presence keys (keys=['frame_set', 'nodes'])
WARNING:root:PublicationPolicy: stripped non-presence metadata keys ['frame_set', 'scene_payload']
WARNING:root:PublicationPolicy: dropped UpdateUserMetadata with no allowed presence keys (keys=['frame_set', 'nodes'])
WARNING:root:Authoritative host connection lost; graph is now read-only for all peers (no promotion, no rebind in 1b).
WARNING:root:Rejected ServerSnapshot from non-authoritative peer b'viewer' (state='INIT').
WARNING:root:Rejected ServerSnapshot from non-authoritative peer b'viewer' (state='SET').
WARNING:root:Rejected ServerSnapshot from non-authoritative peer b'viewer' (state='END').
WARNING:root:Rejected Delete from non-authoritative peer b'viewer'.
WARNING:root:Rejected live data update from non-authoritative peer b'viewer'.
WARNING:root:Authoritative host connection lost; graph is now read-only for all peers (no promotion, no rebind in 1b).
WARNING:root:Rejected live data update from non-authoritative peer b'viewer'.
Staged package at C:\Users\israe\AppData\Local\Temp\mu_f1b_pv1t6ho2

=== Schema declarativo (P1B-01, AC-F1B-15..18) ===
  ok   - AC-F1B-15: SCHEMA_VERSION == 1
  ok   - AC-F1B-15: schema importable sin bpy
  ok   - AC-F1B-18: presence keys == lista ├║nica de la orden
  ok   - AC-F1B-16: las 10 propiedades DD-03 declaradas
  ok   - AC-F1B-16: capa armadura/bone collections declarada
  ok   - AC-F1B-16: entries DD-03 marcadas legacy_phase7 (no implementadas)
  ok   - AC-F1B-17: kinds R1 declarados
  ok   - pose declarado active
  ok   - AC-F1B-17: object_transform active (fase 1c, D-57)
  ok   - AC-F1B-17: object_transform entity_key = object_uuid
  ok   - filter_presence_metadata elimina claves desconocidas
  ok   - filter tolera non-dict
  ok   - filter devuelve {} si no hay claves permitidas

=== PublicationPolicy local (P1B-02, AC-F1B-01..06) ===
  ok   - AC-F1B-01: Repository.push consulta la pol├¡tica
  ok   - AC-F1B-01: porcelain.commit local no consulta la puerta
  ok   - AC-F1B-02: Cliente no env├¡a Node/Commit/Delete/ServerSnapshot (0 sends)
  ok   - AC-F1B-03: Cliente s├¡ env├¡a Auth/Snapshot/RequestServerInfo/Disconnect/presencia
  ok   - AC-F1B-04: Host env├¡a las mismas mutaciones de grafo que antes
  ok   - AC-F1B-05 (host): metadata saneada se env├¡a
  ok   - AC-F1B-05 (host): en el wire solo viajan claves de presencia
  ok   - AC-F1B-05 (host): metadata 100% prohibida se descarta
  ok   - AC-F1B-05 (client): metadata saneada se env├¡a
  ok   - AC-F1B-05 (client): en el wire solo viajan claves de presencia
  ok   - AC-F1B-05 (client): metadata 100% prohibida se descarta
  ok   - Repository sin pol├¡tica (server bare) conserva comportamiento legacy
  ok   - AC-F1B-06: handlers.can_publish sigue presente
  ok   - AC-F1B-06: guarda de rol fase 1 sigue activa (viewer no publica)

=== Host lease y Auth extendido (P1B-03, AC-F1B-11/13/14) ===
  ok   - Host con lease autentica
  ok   - AC-F1B-11: lease correcto -> authoritative
  ok   - autoridad ligada a la conexi├│n del Host
  ok   - viewer sin lease autentica
  ok   - viewer sin lease NO es autoritativo
  ok   - lease incorrecto autentica como viewer
  ok   - lease incorrecto NO gana autoridad
  ok   - peer sin lease autentica como viewer
  ok   - AC-F1B-14: sin lease NO es Host (autoridad solo por lease)
  ok   - segundo peer con lease autentica
  ok   - lease ya consumado: sin rebind
  ok   - AC-F1B-13: autoridad perdida -> nadie autoritativo
  ok   - AC-F1B-13: viewer no promovido
  ok   - reconexi├│n con lease autentica
  ok   - AC-F1B-13: sin rebind de autoridad en 1b
  ok   - servidor sin lease: viewer sigue viewer
  ok   - servidor sin lease: grafo read-only

=== Enforcement de grafo en servidor (P1B-04, AC-F1B-10..14) ===
  ok   - AC-F1B-10: INIT de viewer no cambia estado
  ok   - INIT de viewer recibe respuesta
  ok   - AC-F1B-10: INIT de viewer -> REJECTED
  ok   - AC-F1B-10: SET de viewer descartado sin efecto
  ok   - AC-F1B-10: END de viewer descartado sin efecto
  ok   - AC-F1B-11: INIT de Host aceptado
  ok   - AC-F1B-11: Host recibe ACCEPTED
  ok   - AC-F1B-10: Delete de viewer rechazado antes de aplicar/reenviar
  ok   - AC-F1B-11: Delete de Host aplicado
  ok   - Delete de Host reenviado a todos los clientes
  ok   - AC-F1B-10: update live de viewer rechazado antes de commit/broadcast
  ok   - AC-F1B-11: update live de Host aplicado
  ok   - update de Host reenviado al viewer
  ok   - AC-F1B-13: tras perder Host, viewer sigue sin poder mutar

=== Filtro de presencia en servidor (P1B-04, AC-F1B-12/18) ===
  ok   - AC-F1B-12: servidor guarda solo claves de presencia
  ok   - presencia saneada reenviada al otro peer
  ok   - AC-F1B-18: en el wire solo viajan claves del schema (HOST_LEASE forjado filtrado)
  ok   - AC-F1B-12: metadata 100% prohibida descartada sin efecto
  ok   - AC-F1B-12: presencia no muta el grafo

=== Plumbing del lease CLI->servidor->Auth (P1B-03) ===
  ok   - Session.host genera lease con secrets
  ok   - --host-lease viaja al subprocess y existe en el CLI
  ok   - comparaci├│n de lease en tiempo constante
  ok   - HOST_LEASE en Auth.data y en el dispatch de Auth
  ok   - Session.host lanza el subprocess del servidor
  ok   - Popen incluye --host-lease
  ok   - Popen incluye --host-lease
  ok   - lease aleatorio y distinto por sesi├│n
  ok   - el mismo lease llega a connect()
  ok   - connect(host_lease=...) incluye HOST_LEASE en Auth
  ok   - connect() sin lease NO env├¡a HOST_LEASE (viewer)

=== Presence no invasiva ÔÇö checks est├íticos (P1B-05, AC-F1B-24/25/26) ===
  ok   - AC-F1B-24: presence.py no ejecuta frame_set ni asigna frame_current
  ok   - AC-F1B-24: interface/timers/handlers no ejecutan frame_set, salvo al entrar (D-65)
  ok   - AC-F1B-25: ├║nica asignaci├│n de frame_current est├í en SessionSnapTimeOperator
  ok   - AC-F1B-24: rama UpdateUserMetadata de Session.listen solo actualiza metadata
  ok   - AC-F1B-26: frame_change_pre publica presencia (UpdateUserMetadata), no grafo

=== Presence no invasiva ÔÇö din├ímico en Blender (P1B-05, VP-21) ===
  ok   - AC-F1B-24: UpdateUserMetadata remoto (frame 42) no mueve el frame local (7)
  ok   - AC-F1B-24: la presencia remota s├¡ se guarda para la UI
  ok   - AC-F1B-24: UpdateClientsState remoto (frame 99) no mueve el frame local (7)
  ok   - UpdateClientsState reemplaza online_users sin tocar timeline
  ok   - AC-F1B-25: snap expl├¡cito activo S├ì sigue el frame remoto (42)
  ok   - AC-F1B-25: desactivar snap detiene el seguimiento (CANCELLED)
  ok   - AC-F1B-26: update_client_frame emite UpdateUserMetadata
  ok   - AC-F1B-26: payload de presencia lleva el frame local actual

=== InteractionRegistry (P1B-06, AC-F1B-19..23) ===
  ok   - AC-F1B-19: R1 declara pose, object_transform y, desde P5c-04, action_keys
  ok   - AC-F1B-21: activos los tres (re-gating autorizado)
  ok   - AC-F1B-21: object_transform activo con adapters HostObjectStreamer/ClientObjectApplier (D-57)
  ok   - AC-F1B-20: descriptor pose apunta a las clases existentes
  ok   - AC-F1B-22: mensaje legacy de pose sin kind se acepta como pose
  ok   - kind=pose expl├¡cito se acepta
  ok   - AC-F1B-21/23: object_transform se acepta en 1c (re-gating autorizado)
  ok   - AC-F1B-23: kind desconocido se ignora
  ok   - canal incorrecto se ignora
  ok   - acci├│n no declarada se ignora
  ok   - non-dict se ignora de forma segura
  ok   - AC-F1B-20: resolve_adapters devuelve las clases existentes (sin duplicar m├íquina de estados)

=== InteractionRegistry en el engine (P1B-06, din├ímico Blender) ===
  ok   - AC-F1B-23: engine aplica pose (legacy + expl├¡cita) a su applier; ignora unknown/canal incorrecto
  ok   - AC-F1B-23/D-57: object_transform se enruta a object_applier (re-gating autorizado), no al de pose
  ok   - el drenado no rompe el receptor ni deja mensajes prohibidos pendientes
  ok   - AC-F1B-22: coalescing de pose sin cambio observable (gana el update m├ís reciente)
  ok   - AC-F1B-22: orden start/update/end preservado

=== VP-17 ┬À captura scripted de pose (P1B-07, AC-F1B-22) ===
  ok   - D-62: matrix_basis ya no viaja
  ok   - VP-17: la captura contiene start/update/end
  ok   - VP-17: mensajes de pose sin campo kind (wire format legacy intacto)
  ok   - VP-17: campos obligatorios presentes por acci├│n (sin campos nuevos obligatorios)
  ok   - VP-17: entidad (armature_uuid, bone_name) constante
  ok   - VP-17: canal live_sync en todos los mensajes
  ok   - VP-17: rotation_mode/canales euler XYZ consistentes
  ok   - VP-17: cambio de frame observable en la captura
  ok   - VP-17: deselecci├│n con pose aplicada produce end is_cancelled=False
  ok   - VP-17: cancelaci├│n/restauraci├│n produce end is_cancelled=True

114/114 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f1c__tk2kt29\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f1c__tk2kt29\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f1c__tk2kt29\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})

=== AC-F1C-01/08: InteractionRegistry activo (AC-16) y pose legacy ===
  ok   - AC-F1C-01/AC-16: R1 declara pose, object_transform y action_keys
  ok   - AC-F1C-01: object_transform activo en 1c
  ok   - AC-F1C-01: descriptor object_transform apunta a las clases y entity_key object_uuid
  ok   - AC-F1C-01: schema LIVE_INTERACTION_ENTRIES object_transform active
  ok   - AC-F1C-08: mensaje legacy de pose sin kind se sigue aceptando (VP-17)
  ok   - AC-F1C-01: object_transform se acepta
  ok   - AC-F1C-08: kind desconocido se ignora
  ok   - AC-F1C-08: canal incorrecto se ignora
  ok   - AC-F1C-08: acci├│n no declarada se ignora
  ok   - AC-F1C-01: resolve_adapters_for devuelve las clases existentes

=== AC-F1C-02: HostObjectStreamer start/update/end + multi-objeto ===
  ok   - AC-F1C-02: streamer entra en INTERACTING
  ok   - AC-F1C-02: start con kind/object_uuid
  ok   - AC-F1C-02: update lleva canales de objeto
  ok   - AC-F1C-02: transform_active cierto durante el drag
  ok   - AC-F1C-02: end con is_cancelled=False al confirmar
  ok   - AC-F1C-02: streamer vuelve a IDLE
  ok   - AC-F1C-02: multi-objeto emite un start por object_uuid
  ok   - AC-F1C-02: end por objeto; cancelado si no hubo cambio durable

=== AC-F1C-03/VP-19: is_streaming cubre el drag de objeto ===
  ok   - VP-19: sin stream -> is_streaming False
  ok   - VP-19: drag de objeto -> is_streaming True (handlers suprime porcelain)
  ok   - VP-19: drag de pose sigue reportando streaming (sin regresi├│n)
  ok   - VP-19: reset -> False

=== AC-F1C-04/07: overlay en Action utilizable; cancel restaura; timeline intacto ===
  ok   - AC-F1C-06: sin Action temporal cuando hay Action utilizable
  ok   - AC-F1C-07: Action gobernante intacta
  ok   - AC-F1C-04: keyframe temporal de location al frame del Host con su valor
  ok   - AC-F1C-07: el timeline del Cliente no se mueve (overlay al frame del Host)
  ok   - AC-F1C-04: cancel elimina el keyframe temporal (sin hu├®rfano)

=== AC-F1C-04: confirmar sin key real limpia el overlay (permanencia solo por porcelain) ===
  ok   - AC-F1C-04: confirmar sin keyframe real del Host no deja key permanente
  ok   - AC-F1C-04: applier vuelve a IDLE

=== AC-F1C-06: sin Action -> Action temporal de objeto + limpieza ===
  ok   - AC-F1C-06: exactamente un Action temporal de objeto
  ok   - AC-F1C-06: Action temporal asignado al objeto
  ok   - AC-F1C-06: keyframe temporal al frame del Host
  ok   - AC-F1C-06: Action temporal eliminado al terminar
  ok   - AC-F1C-06: Action previo (None) restaurado

=== AC-F1C-06: Action con slots pero action_slot=None -> NO slots[0] ===
  ok   - precond: action_slot None
  ok   - AC-F1C-06: Action temporal creado (no escribe en slots[0])
  ok   - AC-F1C-06: el Action original no gobernante queda intacto
  ok   - AC-F1C-06: Action original restaurado
  ok   - AC-F1C-06: slot original (None) restaurado

=== AC-F1C-02: multi-objeto independiente en el Cliente ===
  ok   - AC-F1C-02: dos overlays independientes
  ok   - AC-F1C-02: terminar un objeto no afecta al otro

=== AC-F1C-05: invalidate_overlays descarta sin restaurar (handoff durable) ===
  ok   - precond: temporal presente
  ok   - AC-F1C-05: temporal descartado sin restaurar
  ok   - AC-F1C-05: overlays limpiados, applier IDLE

=== AC-F1C-08: el applier de objeto no toca pose; mensajes sin object_uuid se ignoran ===
  ok   - AC-F1C-08: mensaje de pose legacy no crea overlay de objeto

=== AC-F1C-05: el Action temporal de objeto nunca se publica ===
  ok   - AC-F1C-05: Action temporal de objeto ausente del grafo del repositorio

46/46 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f1d_16vyfzwm\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f1d_16vyfzwm\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f1d_16vyfzwm\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})

=== AC-F1D-01/04: sin Action -> Action temporal + keyframe, limpieza ===
  ok   - AC-F1D-01: exactly one temporary Action created
  ok   - AC-F1D-01: temporary Action assigned to the armature
  ok   - AC-F1D-01: temporary keyframe at Host frame with Host value
  ok   - AC-F1D-04: temporary Action removed on end
  ok   - AC-F1D-04: previous (None) Action restored

=== AC-F1D-02: Action con slots pero action_slot=None -> NO slots[0] ===
  ok   - precond: action_slot None
  ok   - AC-F1D-02: temporary Action created (no slots[0] write)
  ok   - AC-F1D-02: original non-governing Action untouched
  ok   - AC-F1D-02: original Action restored
  ok   - AC-F1D-02: original slot (None) restored

=== AC-F1D-03: con Action utilizable -> comportamiento actual ===
  ok   - AC-F1D-03: no temporary Action when usable
  ok   - AC-F1D-03: governing Action kept
  ok   - AC-F1D-03: overlay keyframe in governing slot

=== AC-F1D-07: multi-hueso comparte un Action temporal ===
  ok   - AC-F1D-07: one shared temporary Action
  ok   - AC-F1D-07: survives while one user remains
  ok   - AC-F1D-07: removed when last user ends

=== AC-F1D-04/05: confirmar sin keyframe no persiste el temporal ===
  ok   - AC-F1D-04: confirmed-without-keyframe still cleans the temporary Action

=== VP-23 C / A-02: confirmar sin keyframe no deja hu├®rfano al cambiar hueso ===
  ok   - confirm without keyframe cleans the overlay (no retained keyframe)
  ok   - switching bone leaves no orphan keyframe of the previous bone

=== AC-F1D-06: cleanup / invalidate_overlays descartan el temporal ===
  ok   - AC-F1D-06: cleanup removes temporary Action
  ok   - AC-F1D-06: invalidate drops temporary Action

=== AC-F1D-08: el Action temporal nunca se publica ===
  ok   - AC-F1D-08: temporary Action absent from repository graph

22/22 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f2_1ddp4dmn\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f2_1ddp4dmn\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f2_1ddp4dmn\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})
00:03.062  cycles           | WARNING CUEW initialization failed: Error opening the library

=== AC-F2-01: UUID es la ├║nica identidad (D-39) ===
  ok   - AC-F2-01: resolve por UUID encuentra el datablock
  ok   - AC-F2-01: sin fallback de nombre, un UUID distinto no resuelve (D-39)
  ok   - AC-F2-01: BlObject.resolve es UUID-only
  ok   - AC-F2-01: BlArmature.resolve es UUID-only

=== AC-F2-02/03/05 + AC-03: Modo A adopta todo, sin duplicados ===
  ok   - AC-F2-02: informe de adopci├│n (adopted=7)
  ok   - AC-F2-02: Modo A sin hom├│nimos rechazados
  ok   - AC-F2-05: UUID del Host estampado en los locales (6)
  ok   - AC-03: sin duplicados tras apply (before={'objects': 2, 'meshes': 1, 'armatures': 1, 'collections': 1, 'actions': 1}, after={'objects': 2, 'meshes': 1, 'armatures': 1, 'collections': 1, 'actions': 1})
  ok   - AC-F2-02: Modo A actualiza in situ, 0 creados / 0 renombrados
  ok   - AC-03: el objeto conserva su malla adoptada (puntero intacto)
  ok   - AC-F2-03: colecci├│n adoptada, sin Collection.001 (D-39c)
  ok   - AC-F2-03: Action adoptada, sin Action.001 (D-39c)

=== AC-F2-04: guard estructural O(1) + huella de 32 coords (D-39d) ===
  ok   - AC-F2-04: huella acotada a 32 coordenadas
  ok   - AC-F2-04: malla grande muestrea exactamente 32
  ok   - AC-04: huella tolera ruido < 1e-4
  ok   - AC-04: huella rechaza diferencia > 1e-4
  ok   - AC-F2-04: guard O(1) rechaza distinto n┬║ de v├®rtices
  ok   - AC-F2-04: guard de armadura por nombres de huesos

=== AC-F2-04/07: Modo C hom├│nimos no se fusionan; el remoto cede (D-42) ===
  ok   - AC-F2-04: hom├│nimo estructuralmente distinto NO adoptado (D-39d)
  ok   - AC-F2-04: informe cuenta el hom├│nimo rechazado (1)
  ok   - AC-F2-07/D-42: el local conserva su nombre exacto
  ok   - AC-F2-07/D-42: el remoto cede a CubeMesh.001
  ok   - AC-F2-05/D-43: el remoto construido lleva el UUID del Host

=== AC-F2-06: nombre exacto sin normalizar espacios (DD-36) ===
  ok   - AC-F2-06: 'Eyes ' conserva el espacio final
  ok   - AC-F2-06: el objeto 'Eyes ' se adopta por nombre exacto
  ok   - AC-F2-06: no se crea una variante normalizada 'Eyes'

=== AC-02: la adopci├│n no altera los datos del Host ===
  ok   - AC-02: los datos del Host permanecen intactos tras la adopci├│n
  ok   - AC-02: el Host nunca se renombra ni re-UUID (INV-2/3)

=== AC-F2-03: flags de colecci├│n preservados (D-39c) ===
  ok   - AC-F2-03: el dump vuelca hide_viewport
  ok   - AC-F2-03: el dump vuelca hide_render
  ok   - AC-F2-03: el dump vuelca hide_select
  ok   - AC-F2-03: el dump vuelca color_tag
  ok   - AC-F2-03: load preserva hide_viewport/hide_render
  ok   - AC-F2-03: load preserva hide_select/color_tag

=== AC-F2-05: ficheros identificados por hash de contenido (D-43) ===
  ok   - AC-F2-05: mismo contenido -> mismo hash
  ok   - AC-F2-05: contenido distinto -> hash distinto
  ok   - AC-F2-05: hash SHA-256 hex de 64 caracteres
  ok   - AC-F2-05: BlFile.dump incluye el hash de contenido
  ok   - AC-F2-05: el hash cambia al cambiar el contenido

=== AC-F2-08: orden topol├│gico padres antes que hijos (DD-22) ===
  ok   - AC-F2-08: el padre precede al hijo en el orden topol├│gico
  ok   - AC-F2-08: la dependencia (malla) precede al dependiente
  ok   - AC-F2-08: en la escena real, Parent se aplica antes que Child

=== AC-F2-09: prohibido orphanados (DD-33) ===
  ok   - AC-F2-09: el orphanado Rig est├í en el grafo del Host (parent de Child)
  ok   - AC-F2-09: el orphanado Rig no queda creado (DD-33)
  ok   - AC-F2-09: el objeto vinculado Child s├¡ existe
  ok   - AC-F2-09: orphaned_objects detecta el no vinculado, no el vinculado

46/46 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f3_5bwl6vse\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f3_5bwl6vse\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f3_5bwl6vse\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})

=== AC-F3-01: Hook conserva vertex_indices (DD-19) ===
  ok   - AC-F3-01: vertex_indices preservados (got [0, 1, 2])

=== AC-F3-02: matrix_inverse en espacio de reposo (DD-19) ===
  ok   - AC-F3-02: matrix_inverse igual al reposo dumpeado (no pose)
  ok   - AC-F3-02: ├¡ndices intactos tras re-aserci├│n de matriz

=== AC-F3-03: payload Mirror/Displace/Shrinkwrap/Lattice (DD-19) ===
  ok   - AC-F3-03: Mirror (mirror_object, eje, merge) preservado
  ok   - AC-F3-03: Displace (strength, vertex_group) preservado
  ok   - AC-F3-03: Shrinkwrap target preservado
  ok   - AC-F3-03: Lattice object preservado

=== AC-F3-04: create y update aplican el mismo dump (DD-20) ===
  ok   - AC-F3-04: update no sobrescribe matrix_inverse con pose
  ok   - AC-F3-04: update conserva vertex_indices
  ok   - AC-F3-04: create y update producen el mismo rest

10/10 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f4__wdh2j49\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f4__wdh2j49\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f4__wdh2j49\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})
00:04.219  render           | Video append frame 1
00:04.219  render           | Video append frame 2

=== DIAGN├ôSTICO (informativo): Image.pack en este Blender ===
  info - GENERATED.pack() -> packed_file=NO
  info - GENERATED.pack(data=..) -> packed_file=s├¡

=== AC-F4-01: dump transporta los datos empaquetados inline ===
  ok   - precond: pack() produjo packed_file en el Host sint├®tico (FILE)
  ok   - AC-F4-01: payload lleva 'packed' como bytes no vac├¡os
  ok   - AC-F4-01: name/size presentes en el payload

=== AC-F4-01: load restaura packed sin cach├® ni fichero externo ===
  ok   - AC-F4-01: el receptor queda empaquetado
  ok   - AC-F4-01: bytes empaquetados id├®nticos tras el roundtrip
  ok   - AC-F4-01: size preservado
  ok   - AC-F4-01: sin referencia a fichero externo (inmune a mover el .blend)
  ok   - AC-F4-01: colorspace preservado

=== AC-F4-01/05: sin nodo de fichero y Host intacto ===
  ok   - AC-F4-01: resolve_deps(packed) no declara dependencia (got [])
  ok   - AC-F4-05: el Host conserva sus datos empaquetados (sin unpack)
  ok   - AC-F4-05: el Host no ve mutada su ruta

=== AC-F4-02: packed sin filepath original ===
  ok   - AC-F4-02: viaja inline y sin nodo WindowsPath sin UUID

=== Frontera: imagen externa real sigue como dependencia de fichero ===
  ok   - Frontera: externa real no lleva 'packed'
  ok   - Frontera: externa real declara su fichero (got [WindowsPath('C:/Users/israe/AppData/Local/Temp/mu_f4_data_i81o2_gl/ext_real.png')])

=== Frontera: GENERATED sin pack sigue exportando al cach├® (P4-02) ===
  ok   - Frontera: generated exporta al cach├® como hoy (got [WindowsPath('C:/Users/israe/AppData/Local/Temp/6460677a198b1872/israe/e6840a9ae0d477ef6dfaff3aca3e666213046164acbb7265e6ebc25a8a9b7e25.png')])

=== AC-F4-05: needs_update(packed) no escribe a disco ===
  ok   - AC-F4-05: packed no genera fichero en el cach├® al evaluar update

=== AC-F4-01: ruta update repack sobre datablock existente ===
  ok   - AC-F4-01: load sobre existente reemplaza los datos empaquetados

=== DD-43: source preservado (MOVIE real, FILE, GENERATED->FILE) ===
  ok   - precond: medio de v├¡deo carga como MOVIE
  ok   - DD-43: dump transporta source MOVIE
  ok   - DD-43: receptor conserva MOVIE
  ok   - DD-43: MOVIE aterriza por hash en el sub├írbol propio
  ok   - DD-43: MOVIE del receptor decodifica (size > 0)
  ok   - DD-43: GENERATED viaja como fichero y el receptor queda FILE
  ok   - DD-43: externa FILE conserva FILE

=== AC-F4-08/DD-44: image_user viaja en el nodo de imagen ===
  ok   - DD-44: dump_node transporta image_user
  ok   - DD-44: frame_duration roundtrip
  ok   - DD-44: frame_start roundtrip
  ok   - DD-44: frame_offset roundtrip
  ok   - DD-44: use_cyclic roundtrip
  ok   - DD-44: use_auto_refresh roundtrip

=== AC-F4-11/DEF-08: el ojo local sobrevive al unlink/re-link ===
  ok   - DEF-08: unlink de prueba ejecutado (uuid ausente del dump)
  ok   - DEF-08: tras re-link el ojo local sigue oculto

=== AC-F4-11/DEF-08: exclude local sobrevive al re-link de hija ===
  ok   - DEF-08: tras re-link de la hija el exclude local se preserva

=== AC-F4-11/DEF-08: unhide local entre oleadas no se revierte ===
  ok   - DEF-08: el unhide local del usuario entre oleadas se respeta

=== DEF-09: BlCollection.load completo (firma del guard exercised) ===
  ok   - DEF-09: load de coleccion restaura objetos e hijas sin TypeError
  ok   - DEF-09: el ojo local sobrevive al load completo de coleccion

36/36 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f4c_wmmi2x5g\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f4c_wmmi2x5g\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f4c_wmmi2x5g\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})

=== AC-F4-03: sub├írbol por peer sin pid ===
  ok   - AC-F4-03: <hash_endpoint>/<username>/ creado (got C:\Users\israe\AppData\Local\Temp\mu_f4c_data_oakmt7lv\cachebase\6460677a198b1872\tester)
  ok   - AC-F4-03: dos niveles bajo la base, sin componente pid

=== AC-F4-03: nombre por hash de contenido ===
  ok   - AC-F4-03: mismo contenido mismo nombre; distinto contenido distinto
  ok   - AC-F4-03: sha256 hex de 64 + extensi├│n

=== AC-F4-03: escritura at├│mica + registro propio ===
  ok   - AC-F4-03: bytes finales exactos
  ok   - AC-F4-03: sin temporales residuales
  ok   - AC-F4-03: escritura registrada como propia

=== AC-F4-03/D-43: BlFile destino por hash y load at├│mico ===
  ok   - AC-F4-03: construct/resolve usan <sha256>.<ext> en el sub├írbol propio
  ok   - Frontera: payload legacy sin hash cae al nombre dentro del sub├írbol
  ok   - AC-F4-03: BlFile.load escribe at├│mico y registra lo propio

=== AC-F4-04/INV-3: purga solo de lo propio ante peer hom├│nimo ===
  ok   - AC-F4-04: lo propio se purga al cierre limpio
  ok   - AC-F4-04/INV-3: el fichero del peer hom├│nimo sobrevive

=== AC-F4-07 v1.1: borrado manual acotado y sin sesi├│n activa ===
  ok   - AC-F4-07: wm.session_cache_clear usa purge_manual (sin os.walk global)
  ok   - AC-F4-07 v1.1: clear manual bloqueado con sesi├│n activa

=== AC-F4-07 v1.1/C-lite: clear manual tras reinicio simulado ===
  ok   - C-lite: par de proceso muerto purgado (fichero + manifiesto + lock)
  ok   - C-lite/INV-3: par vivo y su fichero respetados
  ok   - AC-F4-07 v1.2: no reclamado de otro username/endpoint tambien purgado (base local completa)
  ok   - AC-F4-07 v1.2/INV-3: manifiesto vivo de otro username respetado
  ok   - C-lite: fichero legacy no reclamado purgado
  ok   - C-lite: directorios vac├¡os propios limpiados

=== DD-06/DD-27: abandonados se reportan, nunca se borran ===
  ok   - DD-06: sub├írbol abandonado listado y NO borrado

=== AC-F4-03: imagen externa apunta al destino por hash ===
  ok   - AC-F4-03: dump de externa real lleva file_hash
  ok   - AC-F4-03: load de externa apunta a <sha256>.png del sub├írbol propio

=== AC-F4-03: GENERATED exportado con nombre por hash ===
  ok   - AC-F4-03: generated queda como <sha256>.png propio (got [WindowsPath('C:/Users/israe/AppData/Local/Temp/mu_f4c_data_oakmt7lv/cachebase/6460677a198b1872/tester/e6840a9ae0d477ef6dfaff3aca3e666213046164acbb7265e6ebc25a8a9b7e25.png')])

=== AC-F4-03: fichero de un sonido o fuente empaquetados, por hash ===
  ok   - AC-F4-03: copia at├│mica con nombre por hash, y en el Host sigue empaquetado (got C:\Users\israe\AppData\Local\Temp\mu_f4c_data_oakmt7lv\cachebase\6460677a198b1872\tester\e6840a9ae0d477ef6dfaff3aca3e666213046164acbb7265e6ebc25a8a9b7e25.png)

=== AC-F4-04/07: cableado de cierre limpio y de no-purga al conectar ===
  ok   - AC-F4-04: on_exit y unregister purgan lo propio (cierre limpio)
  ok   - AC-F4-07: la ruta de conexi├│n/reconexi├│n NO purga
  ok   - AC-F4-07 v1.2: al desconectar el par manifiesto+lock sobrevive (keep_manifest)
  ok   - AC-F4-07 v1.2: unregister reintenta los unlink fallidos

=== AC-F4-07 v1.2: el par vive hasta el cierre del proceso ===
  ok   - AC-F4-07 v1.2: disconnect purga escrituras pero conserva el par
  ok   - AC-F4-07 v1.2: unregister cierra y borra el par

=== AC-F4-07 v1.2: reintento de unlink fallido ===
  ok   - AC-F4-07 v1.2: retry_pending_unlinks borra y descarga el pendiente

=== AC-F4-10/DEF-05: clave del endpoint real, no constante ===
  ok   - AC-F4-10: con sesion viva la clave sigue al remote (dos endpoints, dos claves)
  ok   - AC-F4-10: sin sesion la clave usa el preset activo
  ok   - AC-F4-10: fallback documentado sin preset = host_port
  ok   - AC-F4-10: el stub de prefs con ip/port sigue siendo valido (arneses)

=== AC-F4-07 v1.3/DEF-07: ficheros sueltos de la raiz y dirs vacios ===
  ok   - AC-F4-07 v1.3: logs sueltos de la raiz (procesos muertos) purgados
  ok   - AC-F4-07 v1.3: directorio de endpoint vacio limpiado
  ok   - AC-F4-07 v1.3: log abierto por proceso vivo conservado y reportado (Windows) / unlink permitido (posix)

39/39 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f4r_nv7ql7da\multi_user\bl_types\bl_material.py:41: SyntaxWarning:
invalid escape sequence '\['
En línea: 2 Carácter: 3
+   & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --b ...
+   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\[':String) [], RemoteException
    + FullyQualifiedErrorId : NativeCommandError

  NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
C:\Users\israe\AppData\Local\Temp\mu_f4r_nv7ql7da\multi_user\preferences.py:33: SyntaxWarning: invalid escape sequence
'\.'
  IP_REGEX =
re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
C:\Users\israe\AppData\Local\Temp\mu_f4r_nv7ql7da\multi_user\preferences.py:34: SyntaxWarning: invalid escape sequence
'\-'
  HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
-9\-]*[A-Za-z0-9])$")
ERROR:root:Failed to create default cache directory ({e})
WARNING:root:Live Sync: image 'CleanExternal.png.002' points to a missing file:
C:\Users\israe\AppData\Local\Temp\mu_f4r_fix_ngq505ev\no_existe.png

=== VP-26 sint├®tico limpio: packed + externa real + GENERATED ===
  ok   - sint├®tico: packed roundtrip con bytes id├®nticos
  ok   - sint├®tico: Host packed intacto (datos y ruta)
  ok   - sint├®tico: externa real con file_hash y dep de fichero
  ok   - sint├®tico: externa aterriza en <sha256>.png del sub├írbol propio
  ok   - sint├®tico: GENERATED exporta al sub├írbol propio por hash
  ok   - sint├®tico: ruta perdida no viaja packed ni declara dep (DD-27)
  ok   - sint├®tico: sin temporales residuales en la base

=== AC-F4-05: repro real OMITIDO (sin ruta .blend) ===
  info - pasa la ruta tras '--' o MU_REPRO_BLEND para medir el .blend real (usa la copia, nunca el original)

7/7 checks passed
RESULT: PASS
Blender 5.2.6 LTS (hash 7ff2de0bb2c1 built 2026-12-15 01:37:47)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> Select-String -Path "$log\*.log" -Pattern "checks passed","RESULT:" | ForEach-Object { "$($_.Filename): $($_.Line)" }
test_fase1b.log: 114/114 checks passed
test_fase1b.log: RESULT: PASS
test_fase1c.log: 46/46 checks passed
test_fase1c.log: RESULT: PASS
test_fase1d.log: 22/22 checks passed
test_fase1d.log: RESULT: PASS
test_fase2.log: 46/46 checks passed
test_fase2.log: RESULT: PASS
test_fase3.log: 10/10 checks passed
test_fase3.log: RESULT: PASS
test_fase4.log: 36/36 checks passed
test_fase4.log: RESULT: PASS
test_fase4_cache.log: 39/39 checks passed
test_fase4_cache.log: RESULT: PASS
test_fase4_repro.log: 7/7 checks passed
test_fase4_repro.log: RESULT: PASS
test_fase5.log: 356/356 checks passed
test_fase5.log: RESULT: PASS
test_fase5b.log: 669/669 checks passed
test_fase5b.log: RESULT: PASS
test_fase5c.log: 331/331 checks passed
test_fase5c.log: RESULT: PASS
test_fase5d.log: 67/67 checks passed
test_fase5d.log: RESULT: PASS
test_live_sync.log: 142/142 checks passed
test_live_sync.log: RESULT: PASS
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2>
```
