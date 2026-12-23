# VP-26 · Hoja de evidencia de la re-sesión (sesión 2) — PARA RELLENAR

\_v2.0 — 2026-11-29. Sustituye a la plantilla v1.0. Companion de `VP-26-INTERACTIVA.md` **v2.0** (guía que cubre toda la fase 4: P4-01…P4-05e). Rellena los `___` y las celdas vacías, pega las salidas donde se indica y devuélveme el archivo. No borres las columnas ESPERADO: son el contraste con el que doy el veredicto. Producción = build P4-05d (1 348 199 B); commit de progreso `af955fc`; P4-05e solo tests.\_

## 0. Datos de la sesión

| Campo                                                                             | Valor (rellenar)                                                                                           |
| --------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Fecha y hora de la sesión                                                         | 19 de diciembre de 2026 - 9:00 a. m.                                                                       |
| Blender (versión y hash del pie de log)                                           | 5.2.0 LTS                                                                                                  |
| Build de la extensión instalado (bytes del `extension build`; esperado 1 348 199) | Build de P4-05e                                                                                            |
| Commit sobre el que pruebas (esperado `af955fc`)                                  | af955fc                                                                                                    |
| Username del Host / del Cliente (deben ser distintos)                             | Host / Cliente                                                                                             |
| Puertos Host / Cliente (sesión 1)                                                 | 5555 / Ambos tienen ques ser el mismo puerto sino el cliente no se puede conectar.                         |
| Puertos Host / Cliente (sesión 2, otro endpoint; observación 10)                  | A tu criterio                                                                                              |
| Ruta del `.blend` usado (debe ser la copia)                                       | C:\Users\israe\Documents\Blender\Proyectos\L\Test true-level-playblast\LA0206 - Buttfuck - 2 - copia.blend |
| ¿Usaste la sonda §1.5? (sí/no; si no, por qué)                                    | Si, lo ejecuté en el Host mientras estaba hosteando.                                                       |
| Hash sha256 de la sonda (nombre del fichero en caché)                             | A tu criterio                                                                                              |
| ¿Guardaste algún `.blend` durante la sesión? (esperado: no)                       | No                                                                                                         |

## 1. Tabla de observaciones (guía §1, 12 filas)

| #   | Observación                                              | ESPERADO (resumen)                                                                                                                                                      | Sí / No / N/A | Qué vi (rellenar)                                                                                                                                                                                                                                                                                                   |
| --- | -------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Packed en el Cliente (Preview/Rendered)                  | iguales al Host; sin magenta/negro nuevo/missing; Host intacto; Solid>Textura no se juzga (DD-42)                                                                       | PASS          | 33/33 empaquetadas, texturas en sus respectivos nodos.                                                                                                                                                                                                                                                              |
| 2   | Source del nodo de vídeo                                 | MOVIE en el Cliente igual que el Host (no FILE); decodifica                                                                                                             | PASS          | El video se transmite correctamente al nodo correspondiente y el nodo tiene los valores correctos. (El source del Cliente apunta a su cache cuando el Host busca archivos faltantes, lo cual esta bien).                                                                                                            |
| 3   | `image_user` del nodo                                    | 6200/1/5961/✓/✓ y 336/1/-83/✓/✓ iguales al Host (tabla §4)                                                                                                              | PASS          | Valores iguales al Host.                                                                                                                                                                                                                                                                                            |
| 4   | Conexión del Cliente                                     | conecta y aplica snapshot sin TypeError ni «Exiting session»                                                                                                            | A tu criterio | No se donde comprobar eso.                                                                                                                                                                                                                                                                                          |
| 5   | Ojo/exclude/unhide **locales del Cliente** entre updates | lo oculto/excluido por ti en el Cliente sigue oculto/excluido tras el update; tu unhide entre oleadas no se revierte; ojo del Host no replicado = KI-12 fase 7, no FAIL | PASS          | Si esta oculto, al momento del Host buscar archivos faltantes, sigue oculta la malla.                                                                                                                                                                                                                               |
| 6   | Subárbol por peer y clave real                           | `<hash16>/<username>/` por peer, sin pid, nombre por hash; nada compartido fuera de subárboles salvo logs de raíz                                                       | PASS          | PASS                                                                                                                                                                                                                                                                                                                |
| 7   | Clear manual CON sesión                                  | bloqueado por poll; no borra nada                                                                                                                                       | PASS          | `Live Sync: purged 0 local cache files (3 kept: open in a live process)` mientras habia un Host y un Cliente. Lo hice desde una tercera instancia desconectada. En realidad, el boton de clear cache no esta disponible mientras estas conectado, solo esta disponible en la ventana antes de conectarte o hostear. |
| 8   | Clear SIN sesión tras cerrar todo                        | base local completa fuera (subárboles + logs de raíz + dirs vacíos); solo el log vivo con conteo 1 y `(1 kept: open in a live process)`; mensaje sin «own cache files»  | PASS          | `Live Sync: purged 4 local cache files` despues de que el Host y el Cliente se desconectaran.                                                                                                                                                                                                                       |
| 9   | Clear con el otro peer vivo                              | solo lo propio/muertos/no reclamados; ficheros del otro peer sobreviven                                                                                                 | PASS          | `Live Sync: purged 0 local cache files (3 kept: open in a live process)` mientras habia un Host y un Cliente. Lo hice desde una tercera instancia desconectada.                                                                                                                                                     |
| 10  | Dos endpoints                                            | dos hash16 distintos, cada uno con su username; clear de una identidad no toca la otra                                                                                  | PASS          | PASS                                                                                                                                                                                                                                                                                                                |
| 11  | Disconnect/reconnect                                     | sin purga global; manifiesto+lock hasta cierre de proceso; reconexión no re-purga                                                                                       | PASS Tecnico  | En realidad lo que pasa es que borra lo de la escena al conectarse, y vuelve a volcar todo como si fuera una sesion fresca, es intencional y esta bien.                                                                                                                                                             |
| 12  | Transferencia legítima + informe                         | objeto/imagen nuevo del Host llega al Cliente sin `.001` nuevos ni ecos; contadores visibles; sin errores DEF-03; missing ≠ bytes dañados                               | A tu criterio | A tu criterio                                                                                                                                                                                                                                                                                                       |

## 2. Conteos de caché (guía §2, momentos A-D)

Nota: Estos comandos los estoy ejecutando mientras el Host y el Cliente estan conectados.  
Pega la salida **tal cual**. `$base` = campo _Cache directory_ de preferencias.

```powershell
PS C:\Users\israe> $base = "$env:APPDATA\Blender Foundation\Blender\5.2\extensions\.user\user_default\true_level_playblast\cache"
>> if (Test-Path $base) { Get-ChildItem $base -Directory -Recurse -Depth 1 | Select-Object FullName; Get-ChildItem $base -File | Select-Object Name } else { "base inexistente: sin escrituras de cache (correcto en proyecto todo packed)" }
>>

FullName
--------
C:\Users\israe\AppData\Roaming\Blender Foundation\Blender\5.2\extensions\.user\user_default\true_level_playblast\cache\2a40238ff860041b
C:\Users\israe\AppData\Roaming\Blender Foundation\Blender\5.2\extensions\.user\user_default\true_level_playblast\cache\2a40238ff860041b\Cliente

PS C:\Users\israe>
```

### 2.1 Momento A — con sesión y sonda transferida (comando 2)

```powershell
PS C:\Users\israe> if (Test-Path $base) { Get-ChildItem $base -Recurse -File | Group-Object { $_.Directory.Parent.Name + "/" + $_.Directory.Name } | Select-Object Name, Count } else { "sin ficheros" }
>>

Name                       Count
----                       -----
true_level_playblast/cache     3
```

### 2.2 Momento B — tras desconectar y reconectar el Cliente (comando 3)

Nota: No fue una reconexion como tal, porque cerre todo, apague la PC, y luego volvi Hostie, volvi a conectarme con el mismo nombre Cliente desde una sesion fresca del Host.

```powershell
PS C:\Users\israe> if (Test-Path $base) { Get-ChildItem $base -Recurse -File | Group-Object { $_.Directory.Parent.Name + "/" + $_.Directory.Name } | Select-Object Name, Count } else { "sin ficheros" }
>>
>>

Name                       Count
----                       -----
true_level_playblast/cache     5


PS C:\Users\israe>
```

### 2.3 Momento C — tras cerrar TODO, reabrir solo el Cliente sin sesión y pulsar clear (comando 4)

```powershell
PS C:\Users\israe> if (Test-Path $base) { Get-ChildItem $base -Recurse -File | Select-Object FullName } else { "base inexistente" }
>>
>>
PS C:\Users\israe>
```

Mensaje del operador clear (pégalo literal, incluido el conteo y el `kept`):

```log
00:08.265  operator         | Live Sync: purged 5 local cache files
```

### 2.4 Momento D — segunda sesión con otro endpoint (comando 5 + comando 1)

No entendí lo de los endpoints ni tu explicacion, pero abri 2 Hosts y un cliente se conecto al Host 1 y otro cliente al host 2. Y no se que es comando 5 ni comando 1, asi que lo hare a como lo entendí.

```text
PS C:\Users\israe> $base = "$env:APPDATA\Blender Foundation\Blender\5.2\extensions\.user\user_default\true_level_playblast\cache"
>> if (Test-Path $base) { Get-ChildItem $base -Directory -Recurse -Depth 1 | Select-Object FullName; Get-ChildItem $base -File | Select-Object Name } else { "base inexistente: sin escrituras de cache (correcto en proyecto todo packed)" }
>>

Name
----
multiuser_2026_12_21_22-03-51.log
multiuser_2026_12_21_22-04-03.log
multiuser_2026_12_21_22-04-10.log
multiuser_2026_12_21_22-04-39.log
multiuser_2026_12_21_22-04-58.log
multiuser_server.log


PS C:\Users\israe>
PS C:\Users\israe> if (Test-Path $base) { Get-ChildItem $base -Recurse -File | Group-Object { $_.Directory.Parent.Name + "/" + $_.Directory.Name } | Select-Object Name, Count } else { "sin ficheros" }
>>

Name                       Count
----                       -----
true_level_playblast/cache     6


PS C:\Users\israe> if (Test-Path $base) { Get-ChildItem $base -Recurse -File | Select-Object FullName } else { "base inexistente" }
>>

FullName
--------
C:\Users\israe\AppData\Roaming\Blender Foundation\Blender\5.2\extensions\.user\user_default\true_level_playblast\cac...
C:\Users\israe\AppData\Roaming\Blender Foundation\Blender\5.2\extensions\.user\user_default\true_level_playblast\cac...
C:\Users\israe\AppData\Roaming\Blender Foundation\Blender\5.2\extensions\.user\user_default\true_level_playblast\cac...
C:\Users\israe\AppData\Roaming\Blender Foundation\Blender\5.2\extensions\.user\user_default\true_level_playblast\cac...
C:\Users\israe\AppData\Roaming\Blender Foundation\Blender\5.2\extensions\.user\user_default\true_level_playblast\cac...
C:\Users\israe\AppData\Roaming\Blender Foundation\Blender\5.2\extensions\.user\user_default\true_level_playblast\cac...


PS C:\Users\israe>

```

**Contraste que yo aplicaré:** A = un grupo por peer con la sonda por hash; B = grupo del Host idéntico a A; C = **un solo fichero** (log vivo) + mensaje con `1` y `(1 kept: open in a live process)`, sin dirs vacíos ni logs viejos; D = **dos hash16** distintos y conteos independientes por identidad.

## 3. Sonda §1.5 (si la usaste)

Ejecuté
import bpy
img = bpy.data.images.new("VP26Probe", 8, 8)
img.pixels[:] = [0.9, 0.2, 0.2, 1.0] _ (8 _ 8)
img.update()
pero no me diste instrucciones claras asi que no se.

| Campo                                                          | Valor (rellenar) |
| -------------------------------------------------------------- | ---------------- |
| Comando/consola usado (Host) y cómo se publicó la imagen       | A tu criterio    |
| Ruta del fichero en el subárbol del Host                       | A tu criterio    |
| Ruta del fichero en el subárbol del Cliente                    | A tu criterio    |
| ¿Mismo nombre por hash en ambos, directorios distintos?        | A tu criterio    |
| ¿El commit de la sonda sirvió de update para la observación 5? | A tu criterio    |

## 4. `image_user` Host vs Cliente (observación 3)

| Nodo                 | Campo            | Host | Cliente | ¿Iguales? |
| -------------------- | ---------------- | ---- | ------- | --------- |
| vídeo `hiikaiti.mp4` | frame_duration   | 6200 | \_\_\_  | Si        |
| vídeo `hiikaiti.mp4` | frame_start      | 1    | \_\_\_  | Si        |
| vídeo `hiikaiti.mp4` | frame_offset     | 5961 | \_\_\_  | Si        |
| vídeo `hiikaiti.mp4` | use_cyclic       | ✓    | \_\_\_  | Si        |
| vídeo `hiikaiti.mp4` | use_auto_refresh | ✓    | \_\_\_  | Si        |
| segundo nodo         | frame_duration   | 336  | \_\_\_  | Si        |
| segundo nodo         | frame_start      | 1    | \_\_\_  | Si        |
| segundo nodo         | frame_offset     | -83  | \_\_\_  | Si        |
| segundo nodo         | use_cyclic       | ✓    | \_\_\_  | Si        |
| segundo nodo         | use_auto_refresh | ✓    | \_\_\_  | Si        |

## 5. Ojo/exclude local del Cliente (observación 5)

| Paso                                                                                    | Estado esperado                          | Qué vi (rellenar)                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------- | ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Antes del update: objeto oculto por ti en el Cliente (ojo ✗) / LayerCollection excluida | ✗ / excluida                             | Cuando el cliente se conecta, los objetos volcados todavia no replican lo del ojo, monitor, camara, seleccion, etc. Pero si en el cliente un objeto esta oculto (el ojo) al momento del update, se mantiene. PASS |
| Update del Host con unlink/re-link (commit de la sonda u otro cambio de colección)      | sin errores                              | PASS por lo menos con el video.                                                                                                                                                                                   |
| Después del update: ojo del objeto / exclude de la colección                            | sigue ✗ / sigue excluida                 | PASS                                                                                                                                                                                                              |
| Desocultas tú el objeto entre oleadas y llega otro update                               | sigue visible (no se revierte tu unhide) | PASS                                                                                                                                                                                                              |
| Objeto oculto en el **Host** que llega visible al Cliente                               | KI-12 fase 7: se anota, **no** es FAIL   | Llega sin ocultar, como los demas objetos, es algo que se arregla despues.                                                                                                                                        |

## 6. Logs y capturas

| Artefacto                                           | Ruta o pega aquí |
| --------------------------------------------------- | ---------------- |
| Log de consola del Host (si lo guardaste)           | Abajo            |
| Log de consola del Cliente (conexión y updates)     | Abajo            |
| Capturas de texturas incorrectas (si las hubo)      | N/A              |
| Salida del comando 1 de la guía (subárboles + raíz) | N/A              |
| Captura del mensaje del clear (momento C)           |                  |

Nota: Estos logs son en nivel info, si necesitas el nivel debug pidemelo, no lo puse aqui porque debug es demasiado largo.

- Log de consola del Host:

```log
01:11.718  blend            | Read blend: "C:\Users\israe\Documents\Blender\Proyectos\L\Test true-level-playblast\LA0206 - Buttfuck - 2.blend"
01:13.203  anim.driver      | WARNING Invalid driver on Mesh 'HorsecockMesh' - tension_props.strength[0]
01:13.203  anim.driver      | WARNING Invalid driver on Object 'Horse_Cock_Jaws' - modifiers["Displace"].strength[0]
01:13.203  anim.driver      | WARNING Invalid driver on Object 'Horse_Cock_Jaws' - modifiers["Displace_Tension_Wrinkle"].show_render[0]
01:15.359  gpu.texture      | ERROR Failed to create GPU texture from Blender image
16:56:15 CLIENT WARNING  Live Sync: image 'hiikaiti.mp4' points to a missing file: C:\Users\israe\Documents\Blender\Proyectos\L\Test true-level-playblast\..\Assets\Vid\hiikaiti.mp4
16:56:15 CLIENT INFO     Adding remote origin (127.0.0.1:5555)
16:56:15 CLIENT INFO     Detecting realtime remote origin
16:56:16 SERVER INFO     Listening on 5555.
Welcome the replication server shell.
   Type help or ? to list commands.

>> 16:56:16 SERVER INFO     Host logged in.
16:56:16 SERVER INFO     Host bound as authoritative host.
16:56:16 CLIENT INFO     Request server init
16:56:21 CLIENT WARNING  Live Sync: image 'hiikaiti.mp4' points to a missing file: C:\Users\israe\Documents\Blender\Proyectos\L\Test true-level-playblast\..\Assets\Vid\hiikaiti.mp4
02:33.140  cycles           | WARNING CUEW initialization failed: Error opening the library
16:56:22 CLIENT INFO     Registering timers
16:56:22 SERVER INFO     Done
16:56:26 CLIENT INFO     Live Sync: session endpoint 127.0.0.1:5556 (role=HOST broadcaster)
16:56:26 CLIENT INFO     Live Sync: broadcasting on port 5556
16:56:26 CLIENT INFO     Live Sync: start on 1 bone(s) of 'rig' at frame 573 (0 viewer(s) connected)
16:56:26 CLIENT INFO     Live Sync: depsgraph batch Armature:rig, Collection:Escena, Collection:Horse, Collection:Lillia, Collection:Luces, Collection:RigidBodyWorld, Collection:Scene Collection, Collection:character1_cs, Object:20240804_185842, Object:Camara con modificaciones, Object:Camera.001, Object:Cum, Object:Eyebrows, Object:Eyelashes, Object:Eyes , Object:Fondo, Object:Fondo.001, Object:Hair, Object:Horse_Cock_Jaws, Object:Horse_Cock_Physcage, Object:Imagen de publicación de Patreon-4, Object:JawsHorseCock_Armature, Object:Lilia, Object:POV, Object:Piso, Object:Punto, Object:Teeth, Object:_MCH-Shaft_spline, Object:char_grp, Object:cs_arrow, Object:cs_arrow_cross, Object:cs_arrow_twist, Object:cs_base_finger, Object:cs_base_finger_end, Object:cs_box, Object:cs_c_eye, Object:cs_c_eye_offset, Object:cs_c_eyelid_micro, Object:cs_cheek_inflate, Object:cs_circle_head, Object:cs_circle_squashed, Object:cs_curve, Object:cs_eye_aim, Object:cs_eye_aim_global, Object:cs_eyelid2, Object:cs_foot.l, Object:cs_foot.r, Object:cs_foot_roll, Object:cs_grp, Object:cs_half_circle, Object:cs_hand, Object:cs_jaw_square, Object:cs_plane_3, Object:cs_pos, Object:cs_semi_sphere, Object:cs_semi_sphere_inv, Object:cs_sphere, Object:cs_sphere_dir1, Object:cs_spine, Object:cs_square, Object:cs_torus_01, Object:cs_torus_03, Object:cs_torus_04, Object:cs_user_Stick, Object:cs_user_Stick.002, Object:cs_user_Stick.005, Object:cs_user_c_arm_fk.l, Object:cs_user_c_arm_fk.r, Object:cs_user_c_arm_ik.r, Object:cs_user_c_leg_fk.l, Object:cs_user_c_leg_fk.r, Object:cs_user_c_root.x, Object:cs_user_c_root_master.x, Object:cs_user_c_shoulder.l, Object:cs_user_c_shoulder.r, Object:cs_user_c_spine_01.x, Object:cs_user_c_spine_02.x, Object:cs_user_c_thigh_fk.l, Object:cs_user_c_thigh_fk.r, Object:cs_user_hair, Object:cs_user_hair.r, Object:cs_user_hair.r.001, Object:cs_user_hairFrontRight, Object:cs_wire_eyebrow, Object:heartfull, Object:heartfull_M, Object:hiikaiti, Object:hiikaiti.001, Object:rig, Object:this, Object:this.001, Object:videoplayback, Object:Área, Object:Área.002, Object:Área.003, Scene:Scene
16:56:26 CLIENT INFO     Live Sync: Action reference/slot changed on 'Camara con modificaciones' while streaming; publishing object + Action deps
16:56:26 CLIENT INFO     Live Sync: Action reference/slot changed on 'heartfull' while streaming; publishing object + Action deps
16:56:26 CLIENT INFO     Live Sync: Action reference/slot changed on 'Cum' while streaming; publishing object + Action deps
16:56:26 CLIENT INFO     Live Sync: Action reference/slot changed on 'JawsHorseCock_Armature' while streaming; publishing object + Action deps
16:56:26 CLIENT INFO     Live Sync: Action reference/slot changed on 'this.001' while streaming; publishing object + Action deps
16:56:26 CLIENT INFO     Live Sync: Action reference/slot changed on 'this' while streaming; publishing object + Action deps
16:56:27 CLIENT INFO     Live Sync: Action reference/slot changed on 'rig' while streaming; publishing object + Action deps
16:56:28 CLIENT WARNING  Live Sync: image 'hiikaiti.mp4' points to a missing file: C:\Users\israe\Documents\Blender\Proyectos\L\Test true-level-playblast\..\Assets\Vid\hiikaiti.mp4
16:56:28 CLIENT INFO     Live Sync: end (1 bone(s) at frame 573, cancelled=True)
16:56:28 CLIENT INFO     Live Sync: object_transform start on 1 object(s) at frame 573 (0 viewer(s) connected)
16:56:29 CLIENT INFO     Live Sync: depsgraph batch Armature:rig, Object:rig, Scene:Scene
16:56:29 CLIENT WARNING  Live Sync: image 'hiikaiti.mp4' points to a missing file: C:\Users\israe\Documents\Blender\Proyectos\L\Test true-level-playblast\..\Assets\Vid\hiikaiti.mp4
16:56:30 CLIENT INFO     Live Sync: object_transform end (1 object(s) at frame 573, cancelled=True)
16:56:30 CLIENT INFO     Live Sync: depsgraph batch Scene:Scene
16:56:30 CLIENT WARNING  Live Sync: image 'hiikaiti.mp4' points to a missing file: C:\Users\israe\Documents\Blender\Proyectos\L\Test true-level-playblast\..\Assets\Vid\hiikaiti.mp4
16:56:46 SERVER INFO     Cliente logged in.
16:56:46 SERVER INFO     Cliente - Snapshot : Pushing nodes catalog
03:12.968  blend.writefile  | WARNING Found an ID 'OBheartfull' flagged as copy/paste clipboard data while writing a regular blendfile, clearing the flag
03:12.968  blend.writefile  | WARNING Found an ID 'OBheartfull_M' flagged as copy/paste clipboard data while writing a regular blendfile, clearing the flag
16:57:03 SERVER INFO     Cliente - Snapshot : done.
16:57:22 CLIENT WARNING  Live Sync: image 'hiikaiti.mp4' points to a missing file: C:\Users\israe\Documents\Blender\Proyectos\L\Test true-level-playblast\..\Assets\Vid\hiikaiti.mp4
16:57:27 CLIENT INFO     Live Sync: depsgraph batch Image:Cumsito, Image:Eye Emission.png, Image:Eyes HighLights.png.002, Image:HorseCock_Diffuse_1.png, Image:HorseCock_Mask.png, Image:HorseCock_Normals.png, Image:HorseCock_Roughness.png, Image:HorseCock_SSS.png, Image:HorseCock_Veins.png, Image:HorseCock_WetMapGradient.png, Image:hiikaiti.mp4, Material:hiikaiti, Object:20240804_185842, Object:Camara con modificaciones, Object:Camera.001, Object:Cum, Object:Eyebrows, Object:Eyelashes, Object:Eyes , Object:Fondo, Object:Fondo.001, Object:Hair, Object:Horse_Cock_Jaws, Object:Horse_Cock_Physcage, Object:Imagen de publicación de Patreon-4, Object:JawsHorseCock_Armature, Object:Lilia, Object:POV, Object:Piso, Object:Punto, Object:Teeth, Object:_MCH-Shaft_spline, Object:char_grp, Object:cs_arrow, Object:cs_arrow_cross, Object:cs_arrow_twist, Object:cs_base_finger, Object:cs_base_finger_end, Object:cs_box, Object:cs_c_eye, Object:cs_c_eye_offset, Object:cs_c_eyelid_micro, Object:cs_cheek_inflate, Object:cs_circle_head, Object:cs_circle_squashed, Object:cs_curve, Object:cs_eye_aim, Object:cs_eye_aim_global, Object:cs_eyelid2, Object:cs_foot.l, Object:cs_foot.r, Object:cs_foot_roll, Object:cs_grp, Object:cs_half_circle, Object:cs_hand, Object:cs_jaw_square, Object:cs_plane_3, Object:cs_pos, Object:cs_semi_sphere, Object:cs_semi_sphere_inv, Object:cs_sphere, Object:cs_sphere_dir1, Object:cs_spine, Object:cs_square, Object:cs_torus_01, Object:cs_torus_03, Object:cs_torus_04, Object:cs_user_Stick, Object:cs_user_Stick.002, Object:cs_user_Stick.005, Object:cs_user_c_arm_fk.l, Object:cs_user_c_arm_fk.r, Object:cs_user_c_arm_ik.r, Object:cs_user_c_leg_fk.l, Object:cs_user_c_leg_fk.r, Object:cs_user_c_root.x, Object:cs_user_c_root_master.x, Object:cs_user_c_shoulder.l, Object:cs_user_c_shoulder.r, Object:cs_user_c_spine_01.x, Object:cs_user_c_spine_02.x, Object:cs_user_c_thigh_fk.l, Object:cs_user_c_thigh_fk.r, Object:cs_user_hair, Object:cs_user_hair.r, Object:cs_user_hair.r.001, Object:cs_user_hairFrontRight, Object:cs_wire_eyebrow, Object:heartfull, Object:heartfull_M, Object:hiikaiti, Object:hiikaiti.001, Object:rig, Object:this, Object:this.001, Object:videoplayback, Object:Área, Object:Área.002, Object:Área.003, Scene:Scene, ShaderNodeTree:Shader Nodetree
16:57:27 CLIENT WARNING  Can stamp uuid on <class 'pathlib._local.WindowsPath'>
16:57:27 CLIENT INFO     Extracting file metadata
16:57:27 CLIENT INFO     Reading hiikaiti.mp4 content: 100661216 bytes
16:57:30 CLIENT INFO     Live Sync: committed Image f3af9a59-5d0a-46d5-ac3b-fe5ff32c7539 (state 4 -> 1)
```

- Log de consola del Cliente (conexión y updates)

```log
16:56:46 CLIENT INFO     Adding remote origin (localhost:5555)
16:56:46 CLIENT INFO     Detecting realtime remote origin
16:56:46 CLIENT INFO     Snapshot: request init
16:56:46 CLIENT INFO     client init
16:57:03 CLIENT INFO     Snapshot : Applying 0 late updates.
16:57:03 CLIENT INFO     Snapshot : done.
16:57:03 CLIENT INFO     Intializing the scene
16:57:03 CLIENT INFO     Adoption pass: 1 adopted, 0 homonyms skipped
16:57:03 CLIENT INFO     Instantiating nodes
16:57:03 CLIENT INFO     Applying nodes
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_root' (uuid 'b890f01f-624e-4215-8f3c-25e59990811a', dump name 'WGT-JawsHorseCock_Armature_root', dump uuid 'b890f01f-624e-4215-8f3c-25e59990811a')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Testicle.R' (uuid '65b5ea3c-ef73-4cfb-b731-83697053a02f', dump name 'WGT-JawsHorseCock_Armature_Testicle.R', dump uuid '65b5ea3c-ef73-4cfb-b731-83697053a02f')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Testicle.L' (uuid 'a8402c62-39db-4557-8697-c149e54be1ce', dump name 'WGT-JawsHorseCock_Armature_Testicle.L', dump uuid 'a8402c62-39db-4557-8697-c149e54be1ce')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Testicles_Root' (uuid '0de199f5-4ef0-4b59-9e06-c2852dc97c66', dump name 'WGT-JawsHorseCock_Armature_Testicles_Root', dump uuid '0de199f5-4ef0-4b59-9e06-c2852dc97c66')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Ring' (uuid '51ce9fd7-8151-4730-a111-69680d93226b', dump name 'WGT-JawsHorseCock_Armature_Ring', dump uuid '51ce9fd7-8151-4730-a111-69680d93226b')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_end' (uuid '3302e67a-2c04-423e-8f0c-ba8fc639c53a', dump name 'WGT-JawsHorseCock_Armature_Shaft_end', dump uuid '3302e67a-2c04-423e-8f0c-ba8fc639c53a')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_end01' (uuid 'c3db551b-ec33-4574-afc7-3273994aed1f', dump name 'WGT-JawsHorseCock_Armature_Shaft_end01', dump uuid 'c3db551b-ec33-4574-afc7-3273994aed1f')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_mid01' (uuid '942126ff-4817-4579-99f7-9552805b86d1', dump name 'WGT-JawsHorseCock_Armature_Shaft_mid01', dump uuid '942126ff-4817-4579-99f7-9552805b86d1')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_start01' (uuid '24c5ea5f-a1e8-43d4-9ab8-efedfd981ddb', dump name 'WGT-JawsHorseCock_Armature_Shaft_start01', dump uuid '24c5ea5f-a1e8-43d4-9ab8-efedfd981ddb')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_start' (uuid 'f6bd2c1c-df85-475d-886a-cd11076d5f6b', dump name 'WGT-JawsHorseCock_Armature_Shaft_start', dump uuid 'f6bd2c1c-df85-475d-886a-cd11076d5f6b')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_end-twist' (uuid '827e1441-bafd-4725-9e12-dfe3f80bf508', dump name 'WGT-JawsHorseCock_Armature_Shaft_end-twist', dump uuid '827e1441-bafd-4725-9e12-dfe3f80bf508')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_master' (uuid '298b2fd0-729a-400b-815b-9bfdd77d671f', dump name 'WGT-JawsHorseCock_Armature_Shaft_master', dump uuid '298b2fd0-729a-400b-815b-9bfdd77d671f')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_07' (uuid '3e10c5fc-1034-4246-8c25-86cdcacb58ba', dump name 'WGT-JawsHorseCock_Armature_Shaft_07', dump uuid '3e10c5fc-1034-4246-8c25-86cdcacb58ba')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_06' (uuid 'e39aba41-24ae-4a55-bd04-50acdcad05d8', dump name 'WGT-JawsHorseCock_Armature_Shaft_06', dump uuid 'e39aba41-24ae-4a55-bd04-50acdcad05d8')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_05' (uuid 'f7421b8d-b2cf-4867-bb18-62becad721a2', dump name 'WGT-JawsHorseCock_Armature_Shaft_05', dump uuid 'f7421b8d-b2cf-4867-bb18-62becad721a2')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_04' (uuid '059d6f96-e318-42fd-8942-09a7a6565402', dump name 'WGT-JawsHorseCock_Armature_Shaft_04', dump uuid '059d6f96-e318-42fd-8942-09a7a6565402')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_03' (uuid '962792ef-91d3-42e1-bbb6-a14d5b1bb331', dump name 'WGT-JawsHorseCock_Armature_Shaft_03', dump uuid '962792ef-91d3-42e1-bbb6-a14d5b1bb331')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_02' (uuid 'bf530876-221e-476f-88a7-edbff90bbd06', dump name 'WGT-JawsHorseCock_Armature_Shaft_02', dump uuid 'bf530876-221e-476f-88a7-edbff90bbd06')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Shaft_01' (uuid '2f65e8bb-7335-47d3-bbdc-f2ebab953d5a', dump name 'WGT-JawsHorseCock_Armature_Shaft_01', dump uuid '2f65e8bb-7335-47d3-bbdc-f2ebab953d5a')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_AdjustFrontTop' (uuid 'd5cada7c-7020-4b53-a84a-2ef407410057', dump name 'WGT-JawsHorseCock_Armature_AdjustFrontTop', dump uuid 'd5cada7c-7020-4b53-a84a-2ef407410057')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Sheath' (uuid '74eafbb3-5825-451c-ba75-498226397058', dump name 'WGT-JawsHorseCock_Armature_Sheath', dump uuid '74eafbb3-5825-451c-ba75-498226397058')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_AdjustUpper.R' (uuid '974cb1ed-41d5-4c1c-860b-ac85250009d4', dump name 'WGT-JawsHorseCock_Armature_AdjustUpper.R', dump uuid '974cb1ed-41d5-4c1c-860b-ac85250009d4')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_AdjustUpper.L' (uuid '4d39fc11-4615-40d9-b041-ef20b99e14e3', dump name 'WGT-JawsHorseCock_Armature_AdjustUpper.L', dump uuid '4d39fc11-4615-40d9-b041-ef20b99e14e3')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_AdjustMiddle.R' (uuid '52808034-876c-4d3a-bddf-b86fc11cb2d1', dump name 'WGT-JawsHorseCock_Armature_AdjustMiddle.R', dump uuid '52808034-876c-4d3a-bddf-b86fc11cb2d1')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_AdjustMiddle.L' (uuid '7d56ebcb-36ac-4627-a772-e8c3fb0cc11f', dump name 'WGT-JawsHorseCock_Armature_AdjustMiddle.L', dump uuid '7d56ebcb-36ac-4627-a772-e8c3fb0cc11f')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_AdjustBackTop' (uuid '4c96fb77-b358-482d-8374-96572ba9a404', dump name 'WGT-JawsHorseCock_Armature_AdjustBackTop', dump uuid '4c96fb77-b358-482d-8374-96572ba9a404')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_AdjustBackMiddle' (uuid 'de7382ee-9127-4f24-968e-3211101709c8', dump name 'WGT-JawsHorseCock_Armature_AdjustBackMiddle', dump uuid 'de7382ee-9127-4f24-968e-3211101709c8')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_AdjustBackLower' (uuid 'e7e90b64-7b47-4078-91bd-6f5f8c239d34', dump name 'WGT-JawsHorseCock_Armature_AdjustBackLower', dump uuid 'e7e90b64-7b47-4078-91bd-6f5f8c239d34')
16:57:04 CLIENT INFO     Live Sync: BlObject.load on 'WGT-JawsHorseCock_Armature_Penis_Main' (uuid 'e9488fbb-475a-48f4-b250-233204966cf5', dump name 'WGT-JawsHorseCock_Armature_Penis_Main', dump uuid 'e9488fbb-475a-48f4-b250-233204966cf5')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_Stick.002' (uuid '72864e97-0aae-4479-b6fb-ff005058ae78', dump name 'cs_user_Stick.002', dump uuid '72864e97-0aae-4479-b6fb-ff005058ae78')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_hair' (uuid '4b1d84e5-4ddf-45c7-8d64-31fdfed9323f', dump name 'cs_user_hair', dump uuid '4b1d84e5-4ddf-45c7-8d64-31fdfed9323f')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_Stick' (uuid '26e8d4be-c780-4b67-9e16-57f44ccf68e1', dump name 'cs_user_Stick', dump uuid '26e8d4be-c780-4b67-9e16-57f44ccf68e1')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_Stick.005' (uuid '5c7df5cc-aeeb-4cb0-b539-015bc216867c', dump name 'cs_user_Stick.005', dump uuid '5c7df5cc-aeeb-4cb0-b539-015bc216867c')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_Bone' (uuid '32a3cdce-5685-4de8-93f3-ceace4fdf7dc', dump name 'cs_user_Bone', dump uuid '32a3cdce-5685-4de8-93f3-ceace4fdf7dc')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_hairFrontRight' (uuid 'd3cac590-a57e-42c2-a84c-c9d79fa73477', dump name 'cs_user_hairFrontRight', dump uuid 'd3cac590-a57e-42c2-a84c-c9d79fa73477')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_hair.r.001' (uuid 'bfedb4fa-a1d2-488a-a2f0-eb7c72b539e9', dump name 'cs_user_hair.r.001', dump uuid 'bfedb4fa-a1d2-488a-a2f0-eb7c72b539e9')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_hair.r' (uuid '1c6ace84-ff56-4c83-95ea-a93752bcf360', dump name 'cs_user_hair.r', dump uuid '1c6ace84-ff56-4c83-95ea-a93752bcf360')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_root.x' (uuid 'a6ca8b63-a610-48bb-9808-7729ed1cc9b9', dump name 'cs_user_c_root.x', dump uuid 'a6ca8b63-a610-48bb-9808-7729ed1cc9b9')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_root_master.x' (uuid 'c8ea3005-50ec-4077-accc-a1289167acf0', dump name 'cs_user_c_root_master.x', dump uuid 'c8ea3005-50ec-4077-accc-a1289167acf0')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_root.x.001' (uuid '35faf4e1-3564-4806-942a-b6a8f76ee64b', dump name 'cs_user_c_root.x.001', dump uuid '35faf4e1-3564-4806-942a-b6a8f76ee64b')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_spine_01.x' (uuid '3957a7f6-05a7-4a04-a871-f8ff03405063', dump name 'cs_user_c_spine_01.x', dump uuid '3957a7f6-05a7-4a04-a871-f8ff03405063')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_spine_01.x.001' (uuid '72095219-2cb5-4e00-a51b-9c9f074a03c8', dump name 'cs_user_c_spine_01.x.001', dump uuid '72095219-2cb5-4e00-a51b-9c9f074a03c8')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_spine_02.x' (uuid '14654a66-8d97-4eb2-9203-2ffb2586edbd', dump name 'cs_user_c_spine_02.x', dump uuid '14654a66-8d97-4eb2-9203-2ffb2586edbd')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_skull_03.x' (uuid 'd6d65b31-faa6-4bf8-9613-5cfc022b54b5', dump name 'cs_user_c_skull_03.x', dump uuid 'd6d65b31-faa6-4bf8-9613-5cfc022b54b5')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_skull_02.x' (uuid 'b697a051-a4ab-4d02-b8d7-f88086c08b65', dump name 'cs_user_c_skull_02.x', dump uuid 'b697a051-a4ab-4d02-b8d7-f88086c08b65')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_skull_01.x' (uuid '1a4dc146-f65f-4f9c-907f-06576d19b21f', dump name 'cs_user_c_skull_01.x', dump uuid '1a4dc146-f65f-4f9c-907f-06576d19b21f')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_arm_fk.r' (uuid '6ed058a7-5b9e-49e6-8072-31156241c039', dump name 'cs_user_c_arm_fk.r', dump uuid '6ed058a7-5b9e-49e6-8072-31156241c039')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_arm_fk.l' (uuid 'b58f7dc0-54b0-41cb-9c49-88495451b3ae', dump name 'cs_user_c_arm_fk.l', dump uuid 'b58f7dc0-54b0-41cb-9c49-88495451b3ae')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_shoulder.l' (uuid 'feb464d7-d927-4704-ab8e-4d2ce37dfc7a', dump name 'cs_user_c_shoulder.l', dump uuid 'feb464d7-d927-4704-ab8e-4d2ce37dfc7a')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_arm_ik.r' (uuid 'd9c9842a-b64c-4b18-a762-4cb3a19dbdc9', dump name 'cs_user_c_arm_ik.r', dump uuid 'd9c9842a-b64c-4b18-a762-4cb3a19dbdc9')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_shoulder.r' (uuid '21f00078-db5d-44ae-9a89-a002917380eb', dump name 'cs_user_c_shoulder.r', dump uuid '21f00078-db5d-44ae-9a89-a002917380eb')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_yeux' (uuid '86729c91-f0a0-4424-b81c-c98138ae7462', dump name 'cs_yeux', dump uuid '86729c91-f0a0-4424-b81c-c98138ae7462')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_wire_eyebrow' (uuid 'dff80953-cdbe-458d-bbe3-05db22e40bcb', dump name 'cs_wire_eyebrow', dump uuid 'dff80953-cdbe-458d-bbe3-05db22e40bcb')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_thigh_fk.r' (uuid '866d4f0b-37fa-4d1b-a90b-5a6d3ddcef28', dump name 'cs_user_c_thigh_fk.r', dump uuid '866d4f0b-37fa-4d1b-a90b-5a6d3ddcef28')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_thigh_fk.l' (uuid '722dca0e-d037-4d60-ade8-a4e490add228', dump name 'cs_user_c_thigh_fk.l', dump uuid '722dca0e-d037-4d60-ade8-a4e490add228')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_leg_fk.r' (uuid '9085f444-52e9-4162-9ecf-797b36581544', dump name 'cs_user_c_leg_fk.r', dump uuid '9085f444-52e9-4162-9ecf-797b36581544')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_user_c_leg_fk.l' (uuid 'c63199d0-d5eb-487c-aabb-879261432495', dump name 'cs_user_c_leg_fk.l', dump uuid 'c63199d0-d5eb-487c-aabb-879261432495')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_triangle_02' (uuid '830d70d9-2c94-4f84-86f5-582a328b09cd', dump name 'cs_triangle_02', dump uuid '830d70d9-2c94-4f84-86f5-582a328b09cd')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_triangle' (uuid '56ee9911-265a-445d-9e46-382d76f4d82d', dump name 'cs_triangle', dump uuid '56ee9911-265a-445d-9e46-382d76f4d82d')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_torus_05' (uuid 'f874ea3d-3cc9-416b-9a93-20fe95aaa205', dump name 'cs_torus_05', dump uuid 'f874ea3d-3cc9-416b-9a93-20fe95aaa205')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_torus_04_rot2' (uuid '90706a1d-9372-4a2c-aca1-9508ed16496f', dump name 'cs_torus_04_rot2', dump uuid '90706a1d-9372-4a2c-aca1-9508ed16496f')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_torus_04_rot' (uuid 'ca3d8a07-d422-4df4-8531-f6359c4d3b0f', dump name 'cs_torus_04_rot', dump uuid 'ca3d8a07-d422-4df4-8531-f6359c4d3b0f')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_torus_04' (uuid '1eace7c4-6132-415c-bb9a-b04662d8f349', dump name 'cs_torus_04', dump uuid '1eace7c4-6132-415c-bb9a-b04662d8f349')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_torus_03' (uuid '2ca37b8f-f9e1-45a0-9945-a4cd2dbc27d8', dump name 'cs_torus_03', dump uuid '2ca37b8f-f9e1-45a0-9945-a4cd2dbc27d8')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_torus_02' (uuid '75dbeaef-c7ad-46ed-9318-e87c6d3c21e0', dump name 'cs_torus_02', dump uuid '75dbeaef-c7ad-46ed-9318-e87c6d3c21e0')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_torus_01' (uuid 'c30a4924-93d0-479c-a644-1c99a118bad7', dump name 'cs_torus_01', dump uuid 'c30a4924-93d0-479c-a644-1c99a118bad7')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_square' (uuid 'dd76ccc3-5267-4caf-9d20-11b75376cf9c', dump name 'cs_square', dump uuid 'dd76ccc3-5267-4caf-9d20-11b75376cf9c')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_spine' (uuid '71a34b30-68ce-4b67-a4c4-05557e078b0f', dump name 'cs_spine', dump uuid '71a34b30-68ce-4b67-a4c4-05557e078b0f')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_sphere_dir2' (uuid '9922f4f4-65d6-4124-8e66-81aa91b941fd', dump name 'cs_sphere_dir2', dump uuid '9922f4f4-65d6-4124-8e66-81aa91b941fd')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_sphere_dir1' (uuid 'f689ffc2-67d4-4baa-9dc2-fe400ac1654c', dump name 'cs_sphere_dir1', dump uuid 'f689ffc2-67d4-4baa-9dc2-fe400ac1654c')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_sphere' (uuid '2796c47b-0d1a-4c5f-81f4-3e52e9c8b4fc', dump name 'cs_sphere', dump uuid '2796c47b-0d1a-4c5f-81f4-3e52e9c8b4fc')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_triangle' (uuid 'e3737076-a716-43a4-a36d-c792aec39891', dump name 'cs_solid_triangle', dump uuid 'e3737076-a716-43a4-a36d-c792aec39891')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_torus_red' (uuid '87f94848-fd3c-4659-a07a-94268299820d', dump name 'cs_solid_torus_red', dump uuid '87f94848-fd3c-4659-a07a-94268299820d')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_torus_green' (uuid 'e2aed97b-c6f8-431a-990b-9b13254be28e', dump name 'cs_solid_torus_green', dump uuid 'e2aed97b-c6f8-431a-990b-9b13254be28e')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_torus_blue' (uuid '08f9c489-f85e-4c97-9f91-22421746e109', dump name 'cs_solid_torus_blue', dump uuid '08f9c489-f85e-4c97-9f91-22421746e109')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_torus_04_red' (uuid 'a1b7a969-364f-4487-a704-983186460dd3', dump name 'cs_solid_torus_04_red', dump uuid 'a1b7a969-364f-4487-a704-983186460dd3')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_torus_04_blue' (uuid '21820c61-4f6e-411a-aa2f-804692612b89', dump name 'cs_solid_torus_04_blue', dump uuid '21820c61-4f6e-411a-aa2f-804692612b89')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_pupil_red' (uuid '2977248a-8b41-4292-9def-379a9362a698', dump name 'cs_solid_pupil_red', dump uuid '2977248a-8b41-4292-9def-379a9362a698')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_pupil_blue' (uuid '403c9c54-cc5b-40da-8dcc-8ebf2a39be8d', dump name 'cs_solid_pupil_blue', dump uuid '403c9c54-cc5b-40da-8dcc-8ebf2a39be8d')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_plane_5_red' (uuid '2eca9abf-84b7-4f8d-b2e4-3d88cac8e562', dump name 'cs_solid_plane_5_red', dump uuid '2eca9abf-84b7-4f8d-b2e4-3d88cac8e562')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_plane_5_blue' (uuid '1eb53962-c36f-427d-acc8-0f500356dba4', dump name 'cs_solid_plane_5_blue', dump uuid '1eb53962-c36f-427d-acc8-0f500356dba4')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_plane_3_red' (uuid '2082810c-a084-491d-8433-60c44e6620c0', dump name 'cs_solid_plane_3_red', dump uuid '2082810c-a084-491d-8433-60c44e6620c0')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_plane_3_blue' (uuid '32f8225f-6bc3-4e34-8f09-913ab153a09d', dump name 'cs_solid_plane_3_blue', dump uuid '32f8225f-6bc3-4e34-8f09-913ab153a09d')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_plane_3' (uuid '3e6babe7-461b-422a-b11d-a65048634c2c', dump name 'cs_solid_plane_3', dump uuid '3e6babe7-461b-422a-b11d-a65048634c2c')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_plane_2_red' (uuid 'c388486a-768d-403d-bf29-d644489cd5ed', dump name 'cs_solid_plane_2_red', dump uuid 'c388486a-768d-403d-bf29-d644489cd5ed')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_plane_2_blue' (uuid '0c57b597-4643-49e9-bafc-bcfebafca3de', dump name 'cs_solid_plane_2_blue', dump uuid '0c57b597-4643-49e9-bafc-bcfebafca3de')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_plane_2' (uuid 'efd631e6-520e-4f2c-b9a4-28a2373ea9f1', dump name 'cs_solid_plane_2', dump uuid 'efd631e6-520e-4f2c-b9a4-28a2373ea9f1')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_fk_red' (uuid '41533aed-50ea-4e90-ab44-22c5d2923329', dump name 'cs_solid_fk_red', dump uuid '41533aed-50ea-4e90-ab44-22c5d2923329')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_fk_blue' (uuid 'efe3357f-2655-4a64-a188-b17495d6f533', dump name 'cs_solid_fk_blue', dump uuid 'efe3357f-2655-4a64-a188-b17495d6f533')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_eyebrow_red' (uuid '723248e5-cdce-49c1-9158-4235b0a54dad', dump name 'cs_solid_eyebrow_red', dump uuid '723248e5-cdce-49c1-9158-4235b0a54dad')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_eyebrow_blue' (uuid '5f0ba496-df1b-47e6-bdc7-5c82c6a1cf11', dump name 'cs_solid_eyebrow_blue', dump uuid '5f0ba496-df1b-47e6-bdc7-5c82c6a1cf11')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_eye_red' (uuid '0402c6a9-e022-40e2-b8ec-05ec6a46aec2', dump name 'cs_solid_eye_red', dump uuid '0402c6a9-e022-40e2-b8ec-05ec6a46aec2')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_eye_blue' (uuid 'bad7e9e1-72c0-45a5-bbe3-63fd054a69f2', dump name 'cs_solid_eye_blue', dump uuid 'bad7e9e1-72c0-45a5-bbe3-63fd054a69f2')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_eye_aim_red' (uuid '43002447-3221-426d-bd29-a723fa9df313', dump name 'cs_solid_eye_aim_red', dump uuid '43002447-3221-426d-bd29-a723fa9df313')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_eye_aim_global' (uuid '2c940b77-5547-4c38-9cf4-9584bceea60a', dump name 'cs_solid_eye_aim_global', dump uuid '2c940b77-5547-4c38-9cf4-9584bceea60a')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_eye_aim_blue' (uuid '2cb6d62d-03fa-4529-9a57-70646a147b7d', dump name 'cs_solid_eye_aim_blue', dump uuid '2cb6d62d-03fa-4529-9a57-70646a147b7d')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_circle_squashed_red' (uuid 'f896afbd-997c-4d64-bb2d-b894aaa26b45', dump name 'cs_solid_circle_squashed_red', dump uuid 'f896afbd-997c-4d64-bb2d-b894aaa26b45')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_circle_squashed_green' (uuid '2d52a56b-fbea-4713-b16d-2ebd370ad265', dump name 'cs_solid_circle_squashed_green', dump uuid '2d52a56b-fbea-4713-b16d-2ebd370ad265')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_circle_squashed_blue' (uuid '7868b6a6-55ed-4f52-a1fc-797ccd82e711', dump name 'cs_solid_circle_squashed_blue', dump uuid '7868b6a6-55ed-4f52-a1fc-797ccd82e711')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_circle_ik_red' (uuid 'c35ac398-2869-4bc1-ab92-442ee864a625', dump name 'cs_solid_circle_ik_red', dump uuid 'c35ac398-2869-4bc1-ab92-442ee864a625')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_circle_ik_blue' (uuid '0aa387b1-8865-45de-ae0d-307ee16ea4c5', dump name 'cs_solid_circle_ik_blue', dump uuid '0aa387b1-8865-45de-ae0d-307ee16ea4c5')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_circle_02_red' (uuid 'f8f7d728-deaa-4b75-9f7d-fd8c1dc3d51e', dump name 'cs_solid_circle_02_red', dump uuid 'f8f7d728-deaa-4b75-9f7d-fd8c1dc3d51e')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_circle_02_green' (uuid '2995c2f3-2714-4c07-9a61-e1adca1c9f43', dump name 'cs_solid_circle_02_green', dump uuid '2995c2f3-2714-4c07-9a61-e1adca1c9f43')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_circle_02_blue' (uuid '0af49cc9-f497-46e2-90e3-1003fd42cd87', dump name 'cs_solid_circle_02_blue', dump uuid '0af49cc9-f497-46e2-90e3-1003fd42cd87')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_circle_02' (uuid '4bd74266-93f5-4e64-af7a-769a65d62771', dump name 'cs_solid_circle_02', dump uuid '4bd74266-93f5-4e64-af7a-769a65d62771')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_circle_01' (uuid '52a84a33-fb6a-4c5b-b07c-5f7ede61c4cd', dump name 'cs_solid_circle_01', dump uuid '52a84a33-fb6a-4c5b-b07c-5f7ede61c4cd')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_bar_red' (uuid '0b2281c3-88c3-4d2d-ad9f-6f2fa593d5f2', dump name 'cs_solid_bar_red', dump uuid '0b2281c3-88c3-4d2d-ad9f-6f2fa593d5f2')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_bar_blue' (uuid '8243ccee-da32-4924-ad4d-cfc65f1363dd', dump name 'cs_solid_bar_blue', dump uuid '8243ccee-da32-4924-ad4d-cfc65f1363dd')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_bar_01' (uuid '752202f0-feda-44af-ae07-6a66a1088444', dump name 'cs_solid_bar_01', dump uuid '752202f0-feda-44af-ae07-6a66a1088444')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_arrow_twist_red' (uuid '7c618362-40eb-4386-b37e-4cf793db0fd8', dump name 'cs_solid_arrow_twist_red', dump uuid '7c618362-40eb-4386-b37e-4cf793db0fd8')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_solid_arrow_twist_blue' (uuid '916263fe-0fbf-4999-8b78-c2bfd4d01870', dump name 'cs_solid_arrow_twist_blue', dump uuid '916263fe-0fbf-4999-8b78-c2bfd4d01870')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_shoulder.r' (uuid '7c0affb1-7f12-4ed8-bd50-8a3550c758f8', dump name 'cs_shoulder.r', dump uuid '7c0affb1-7f12-4ed8-bd50-8a3550c758f8')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_shoulder.l' (uuid 'cc4bb4f8-305f-4b93-b9a9-e7839fb72298', dump name 'cs_shoulder.l', dump uuid 'cc4bb4f8-305f-4b93-b9a9-e7839fb72298')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_semi_sphere_inv' (uuid '0686938b-16b6-47d6-9f31-166944ccb367', dump name 'cs_semi_sphere_inv', dump uuid '0686938b-16b6-47d6-9f31-166944ccb367')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_semi_sphere' (uuid '3246daf8-0a18-4b9a-9776-98d015136c21', dump name 'cs_semi_sphere', dump uuid '3246daf8-0a18-4b9a-9776-98d015136c21')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_pos_solid_eye_offset_red' (uuid '825fde72-2108-4ad2-ba5d-1e7d1a1ca56d', dump name 'cs_pos_solid_eye_offset_red', dump uuid '825fde72-2108-4ad2-ba5d-1e7d1a1ca56d')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_pos_solid_eye_offset_blue' (uuid 'c318df66-0ee8-442f-a1a9-05c2fd1c3dd4', dump name 'cs_pos_solid_eye_offset_blue', dump uuid 'c318df66-0ee8-442f-a1a9-05c2fd1c3dd4')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_pos_solid' (uuid 'b89b9f55-cbbd-45f6-8d31-b63f310d96b7', dump name 'cs_pos_solid', dump uuid 'b89b9f55-cbbd-45f6-8d31-b63f310d96b7')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_pos' (uuid '9abad9ae-f419-4401-b42f-5e62f72d5316', dump name 'cs_pos', dump uuid '9abad9ae-f419-4401-b42f-5e62f72d5316')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_plane_5' (uuid '4fd1eac4-3659-4508-984c-793825939edf', dump name 'cs_plane_5', dump uuid '4fd1eac4-3659-4508-984c-793825939edf')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_plane_4_fill' (uuid '57eae057-442f-4865-82ca-016756d27a25', dump name 'cs_plane_4_fill', dump uuid '57eae057-442f-4865-82ca-016756d27a25')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_plane_4' (uuid 'd9b9e133-5812-4979-ade5-0d92dc5d898d', dump name 'cs_plane_4', dump uuid 'd9b9e133-5812-4979-ade5-0d92dc5d898d')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_plane_3' (uuid 'ee766fdf-54ec-4ece-bce9-ddecc3f81f5a', dump name 'cs_plane_3', dump uuid 'ee766fdf-54ec-4ece-bce9-ddecc3f81f5a')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_plane_2' (uuid '94f283fd-82a2-4848-8673-f097f3614fae', dump name 'cs_plane_2', dump uuid '94f283fd-82a2-4848-8673-f097f3614fae')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_plane_1' (uuid 'cdd6739a-7695-4533-8ce5-4fd4436e5d7a', dump name 'cs_plane_1', dump uuid 'cdd6739a-7695-4533-8ce5-4fd4436e5d7a')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_jaw_square' (uuid '95d81923-4840-49e3-97bd-f5bdbd8430cd', dump name 'cs_jaw_square', dump uuid '95d81923-4840-49e3-97bd-f5bdbd8430cd')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_jaw' (uuid '2b9f5bbb-85d1-4b51-8a45-45eb582d895e', dump name 'cs_jaw', dump uuid '2b9f5bbb-85d1-4b51-8a45-45eb582d895e')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_hand' (uuid '9dfa71ca-8deb-4940-975d-c8c7bc224120', dump name 'cs_hand', dump uuid '9dfa71ca-8deb-4940-975d-c8c7bc224120')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_half_circle' (uuid '1d47edc6-7ac5-4b7c-924f-cce1a6f20b9e', dump name 'cs_half_circle', dump uuid '1d47edc6-7ac5-4b7c-924f-cce1a6f20b9e')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_foot_roll' (uuid '684beaa5-85d8-4c91-b83a-1b3aa0385f35', dump name 'cs_foot_roll', dump uuid '684beaa5-85d8-4c91-b83a-1b3aa0385f35')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_foot_fk' (uuid '5f8bb0e0-c7a1-4119-aa65-929f6a0655c0', dump name 'cs_foot_fk', dump uuid '5f8bb0e0-c7a1-4119-aa65-929f6a0655c0')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_foot.r' (uuid 'e1688a77-eb22-428a-a03c-ae4d4b7e03f0', dump name 'cs_foot.r', dump uuid 'e1688a77-eb22-428a-a03c-ae4d4b7e03f0')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_foot.l' (uuid '2184b9b6-ca1a-4abe-b2f0-234617b14100', dump name 'cs_foot.l', dump uuid '2184b9b6-ca1a-4abe-b2f0-234617b14100')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_fk' (uuid '86468dfe-5fa6-4ea4-9892-7415006c8bf5', dump name 'cs_fk', dump uuid '86468dfe-5fa6-4ea4-9892-7415006c8bf5')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_fist' (uuid '7e30a4fd-64af-46cc-acf6-aa3adbe7b9eb', dump name 'cs_fist', dump uuid '7e30a4fd-64af-46cc-acf6-aa3adbe7b9eb')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_eyelid2' (uuid '988867a0-28d1-4297-a07b-e4221c410abc', dump name 'cs_eyelid2', dump uuid '988867a0-28d1-4297-a07b-e4221c410abc')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_eyelid' (uuid 'c53d441d-5c51-4c92-a8a2-b04c835c1ea4', dump name 'cs_eyelid', dump uuid 'c53d441d-5c51-4c92-a8a2-b04c835c1ea4')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_eye_aim_global' (uuid '52d5f79b-5d6c-4b93-8418-ebd062f3bef9', dump name 'cs_eye_aim_global', dump uuid '52d5f79b-5d6c-4b93-8418-ebd062f3bef9')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_eye_aim' (uuid '8fd1fc0d-c359-4d27-b027-1672be8186e8', dump name 'cs_eye_aim', dump uuid '8fd1fc0d-c359-4d27-b027-1672be8186e8')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_curve' (uuid 'd19d9616-e0ee-47b8-982c-fc0507dc4a50', dump name 'cs_curve', dump uuid 'd19d9616-e0ee-47b8-982c-fc0507dc4a50')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_cube_03' (uuid '09ff2527-d2b4-4f9f-87d3-e86e72e22938', dump name 'cs_cube_03', dump uuid '09ff2527-d2b4-4f9f-87d3-e86e72e22938')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_cube_02' (uuid 'c1903fdb-686c-48d5-8b87-8c2109655dfe', dump name 'cs_cube_02', dump uuid 'c1903fdb-686c-48d5-8b87-8c2109655dfe')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_cube' (uuid '23bc49e2-7f77-44c1-b251-501b1a702137', dump name 'cs_cube', dump uuid '23bc49e2-7f77-44c1-b251-501b1a702137')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_ctrl_ik_solid_red' (uuid 'd39bac84-92e6-4ae6-b346-c37f3216bf3f', dump name 'cs_ctrl_ik_solid_red', dump uuid 'd39bac84-92e6-4ae6-b346-c37f3216bf3f')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_ctrl_ik_solid_blue' (uuid '2f2c8e67-fe1c-402f-9f50-6b3bb7db6ba9', dump name 'cs_ctrl_ik_solid_blue', dump uuid '2f2c8e67-fe1c-402f-9f50-6b3bb7db6ba9')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_circle_squashed' (uuid 'bf41c969-e321-471f-a4a3-d860fcbc71cd', dump name 'cs_circle_squashed', dump uuid 'bf41c969-e321-471f-a4a3-d860fcbc71cd')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_circle_ik' (uuid '406cf203-42b3-420c-9b56-000bd903bfa7', dump name 'cs_circle_ik', dump uuid '406cf203-42b3-420c-9b56-000bd903bfa7')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_circle_head' (uuid 'b296f8c3-b872-403a-bc06-6bd910da5f59', dump name 'cs_circle_head', dump uuid 'b296f8c3-b872-403a-bc06-6bd910da5f59')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_circle_02' (uuid '5f1718f5-e265-4f17-8da3-75cd7b75b54e', dump name 'cs_circle_02', dump uuid '5f1718f5-e265-4f17-8da3-75cd7b75b54e')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_circle_01' (uuid '80ebd8d0-ccb8-4481-9c36-dd9460f2cdbc', dump name 'cs_circle_01', dump uuid '80ebd8d0-ccb8-4481-9c36-dd9460f2cdbc')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_cheek_inflate' (uuid '28c94ce2-50cb-4b2f-b019-6252259c099c', dump name 'cs_cheek_inflate', dump uuid '28c94ce2-50cb-4b2f-b019-6252259c099c')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_c_eyelid_micro' (uuid '0c864161-2a2a-4c8a-be21-7f2194642150', dump name 'cs_c_eyelid_micro', dump uuid '0c864161-2a2a-4c8a-be21-7f2194642150')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_c_eye_offset' (uuid 'bbdad4df-f9d0-489a-85c3-e50f0b0dae6c', dump name 'cs_c_eye_offset', dump uuid 'bbdad4df-f9d0-489a-85c3-e50f0b0dae6c')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_c_eye' (uuid 'b0fdeb8a-a7db-4312-b189-e065f0ff7ee4', dump name 'cs_c_eye', dump uuid 'b0fdeb8a-a7db-4312-b189-e065f0ff7ee4')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_box_head' (uuid 'df6add44-e0cf-435b-9b6c-73220b5ca370', dump name 'cs_box_head', dump uuid 'df6add44-e0cf-435b-9b6c-73220b5ca370')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_box' (uuid '4918ec22-cb43-4a53-a808-633c97dfd46a', dump name 'cs_box', dump uuid '4918ec22-cb43-4a53-a808-633c97dfd46a')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_base_finger_end' (uuid 'bdd67d2b-88aa-4e2a-8fa4-c810c8c70fc8', dump name 'cs_base_finger_end', dump uuid 'bdd67d2b-88aa-4e2a-8fa4-c810c8c70fc8')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_base_finger' (uuid '0bca0fc0-7e07-4d66-910a-0216fe8e917a', dump name 'cs_base_finger', dump uuid '0bca0fc0-7e07-4d66-910a-0216fe8e917a')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_arrow_twist' (uuid 'd07ee317-9be7-42a4-b92c-006c88455779', dump name 'cs_arrow_twist', dump uuid 'd07ee317-9be7-42a4-b92c-006c88455779')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_arrow_cross_solid' (uuid '1fbf737a-f580-4502-9f34-cef43eb8fb06', dump name 'cs_arrow_cross_solid', dump uuid '1fbf737a-f580-4502-9f34-cef43eb8fb06')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_arrow_cross' (uuid '00944f25-31bf-4e47-86c9-3d70f7c35700', dump name 'cs_arrow_cross', dump uuid '00944f25-31bf-4e47-86c9-3d70f7c35700')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_arrow_03' (uuid '636adca7-83dd-4a2f-98b2-b3d90a077859', dump name 'cs_arrow_03', dump uuid '636adca7-83dd-4a2f-98b2-b3d90a077859')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_arrow_02' (uuid '3214c87c-c80d-40f5-adf1-fc32ddf33a4b', dump name 'cs_arrow_02', dump uuid '3214c87c-c80d-40f5-adf1-fc32ddf33a4b')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_arrow' (uuid '703bcd5f-5bc7-419a-b968-9bab417864f1', dump name 'cs_arrow', dump uuid '703bcd5f-5bc7-419a-b968-9bab417864f1')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'cs_grp' (uuid '291e8291-3e96-40c8-a9e7-a6df30ad2625', dump name 'cs_grp', dump uuid '291e8291-3e96-40c8-a9e7-a6df30ad2625')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'videoplayback' (uuid '19a1fa9e-4f85-463c-b1b9-cf97d408f84a', dump name 'videoplayback', dump uuid '19a1fa9e-4f85-463c-b1b9-cf97d408f84a')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'hiikaiti' (uuid 'aa0b958a-39d3-434a-879b-37ab5fa72ebf', dump name 'hiikaiti', dump uuid 'aa0b958a-39d3-434a-879b-37ab5fa72ebf')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'hiikaiti.001' (uuid '3bbb14c4-6f3a-4298-a0cd-c84fba1024ae', dump name 'hiikaiti.001', dump uuid '3bbb14c4-6f3a-4298-a0cd-c84fba1024ae')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'POV' (uuid '3a897913-a174-4ed6-9e0e-eafae32cc455', dump name 'POV', dump uuid '3a897913-a174-4ed6-9e0e-eafae32cc455')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Camara con modificaciones' (uuid 'a1354d3c-726f-4f40-9854-05cc288dff23', dump name 'Camara con modificaciones', dump uuid 'a1354d3c-726f-4f40-9854-05cc288dff23')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Fondo.001' (uuid '4bcbd85e-0e47-4053-8443-f2a0fa84c1d9', dump name 'Fondo.001', dump uuid '4bcbd85e-0e47-4053-8443-f2a0fa84c1d9')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Fondo' (uuid '38dfe868-cdee-43ad-a841-ff2887e9d376', dump name 'Fondo', dump uuid '38dfe868-cdee-43ad-a841-ff2887e9d376')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Camera.001' (uuid '0ca84ab2-f13d-4d45-bd44-e52934b47421', dump name 'Camera.001', dump uuid '0ca84ab2-f13d-4d45-bd44-e52934b47421')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Piso' (uuid '8dc8ace4-fbb9-40ce-afca-e1a80407cf11', dump name 'Piso', dump uuid '8dc8ace4-fbb9-40ce-afca-e1a80407cf11')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'heartfull' (uuid '4a2d94af-d0bc-46c9-8fe4-44c78f9149a5', dump name 'heartfull', dump uuid '4a2d94af-d0bc-46c9-8fe4-44c78f9149a5')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'heartfull_M' (uuid '16a086e6-0703-46a6-89e8-2a1ad4415c5c', dump name 'heartfull_M', dump uuid '16a086e6-0703-46a6-89e8-2a1ad4415c5c')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Cum' (uuid '4da8b874-b6c7-4627-ae48-b67ee304d252', dump name 'Cum', dump uuid '4da8b874-b6c7-4627-ae48-b67ee304d252')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on '20240804_185842' (uuid '00feec0f-b228-4187-a862-250b58a03c5d', dump name '20240804_185842', dump uuid '00feec0f-b228-4187-a862-250b58a03c5d')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Imagen de publicación de Patreon-4' (uuid '5f1f3aaf-8219-42ec-aad3-d3831e3e7451', dump name 'Imagen de publicación de Patreon-4', dump uuid '5f1f3aaf-8219-42ec-aad3-d3831e3e7451')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Punto' (uuid '84ee3549-1bae-4c9d-9b95-d546989dd24e', dump name 'Punto', dump uuid '84ee3549-1bae-4c9d-9b95-d546989dd24e')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Área.003' (uuid '28e2f5ad-0133-49fd-a8d8-093b8e48c171', dump name 'Área.003', dump uuid '28e2f5ad-0133-49fd-a8d8-093b8e48c171')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Área.002' (uuid '2a645706-c320-4c51-a842-736a3ccacdf0', dump name 'Área.002', dump uuid '2a645706-c320-4c51-a842-736a3ccacdf0')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Área' (uuid '4a9531ef-2c43-4861-957b-946c78f1d710', dump name 'Área', dump uuid '4a9531ef-2c43-4861-957b-946c78f1d710')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on '_MCH-Shaft_spline' (uuid 'adaea214-38de-4cec-952e-f29ff71b58bb', dump name '_MCH-Shaft_spline', dump uuid 'adaea214-38de-4cec-952e-f29ff71b58bb')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'JawsHorseCock_Armature' (uuid 'e4b2b8be-eaa1-4a4b-9a1b-15b9ec51fc14', dump name 'JawsHorseCock_Armature', dump uuid 'e4b2b8be-eaa1-4a4b-9a1b-15b9ec51fc14')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Horse_Cock_Physcage' (uuid '71c033c6-459a-4031-95c8-1a09e39b005b', dump name 'Horse_Cock_Physcage', dump uuid '71c033c6-459a-4031-95c8-1a09e39b005b')
16:57:05 CLIENT INFO     Live Sync: BlObject.load on 'Horse_Cock_Jaws' (uuid 'a2e2178d-4c6c-4724-b03a-cd3e6a54b379', dump name 'Horse_Cock_Jaws', dump uuid 'a2e2178d-4c6c-4724-b03a-cd3e6a54b379')
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["ORG-Shaft_03"].constraints["Copy Transforms.001"].influence[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_start01.hook"].constraints["Copy Location"].mute[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_end.parent"].constraints["SWITCH_PARENT"].targets[1].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["ORG-Shaft_01"].constraints["Copy Transforms.001"].influence[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["ORG-Shaft_04"].constraints["Copy Transforms.001"].influence[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["ORG-Shaft_05"].constraints["Copy Transforms.001"].influence[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["ORG-Shaft_06"].constraints["Copy Transforms.001"].influence[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["ORG-Shaft_07"].constraints["Copy Transforms.001"].influence[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["ORG-Shaft_02"].constraints["Copy Transforms.001"].influence[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_start01.hook"].constraints["Copy Scale"].mute[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_end.parent"].constraints["SWITCH_PARENT"].targets[0].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_end01.hook"].constraints["Copy Location"].mute[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_end01.hook"].constraints["Copy Scale"].mute[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_end01.hook"].constraints["Copy Scale.001"].mute[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_start01.parent"].constraints["SWITCH_PARENT"].targets[0].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_start01.parent"].constraints["SWITCH_PARENT"].targets[1].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_start01.parent"].constraints["SWITCH_PARENT"].targets[2].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_start01.parent"].constraints["SWITCH_PARENT"].targets[3].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_end01.parent"].constraints["SWITCH_PARENT"].targets[3].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_mid01.parent"].constraints["SWITCH_PARENT"].targets[0].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_mid01.parent"].constraints["SWITCH_PARENT"].targets[1].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_mid01.parent"].constraints["SWITCH_PARENT"].targets[2].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_mid01.parent"].constraints["SWITCH_PARENT"].targets[3].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_end01.parent"].constraints["SWITCH_PARENT"].targets[0].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_end01.parent"].constraints["SWITCH_PARENT"].targets[1].weight[0]
03:18.812  anim.driver      | WARNING Invalid driver on Object 'JawsHorseCock_Armature' - pose.bones["MCH-Shaft_end01.parent"].constraints["SWITCH_PARENT"].targets[2].weight[0]
16:57:06 CLIENT INFO     Live Sync: BlObject.load on 'Eyes ' (uuid '4202abeb-b335-458c-9a3d-fe7a996c520b', dump name 'Eyes ', dump uuid '4202abeb-b335-458c-9a3d-fe7a996c520b')
16:57:06 CLIENT INFO     Live Sync: BlObject.load on 'this.001' (uuid '9c7b0dc9-a7ae-4b87-879e-711204707ac7', dump name 'this.001', dump uuid '9c7b0dc9-a7ae-4b87-879e-711204707ac7')
16:57:06 CLIENT INFO     Live Sync: BlObject.load on 'this' (uuid 'ad0d4155-70de-4351-a7f8-ecdb2271104b', dump name 'this', dump uuid 'ad0d4155-70de-4351-a7f8-ecdb2271104b')
16:57:06 CLIENT INFO     Live Sync: BlObject.load on 'Teeth' (uuid '66259286-5a02-4636-a5f8-a14307fb93f5', dump name 'Teeth', dump uuid '66259286-5a02-4636-a5f8-a14307fb93f5')
16:57:06 CLIENT INFO     Live Sync: BlObject.load on 'Lilia' (uuid '17dd6194-41d8-49eb-8d6f-b53643aa2212', dump name 'Lilia', dump uuid '17dd6194-41d8-49eb-8d6f-b53643aa2212')
16:57:06 CLIENT INFO     Live Sync: BlObject.load on 'Hair' (uuid 'e8f15315-6f4f-4037-aa81-5f976237acd9', dump name 'Hair', dump uuid 'e8f15315-6f4f-4037-aa81-5f976237acd9')
16:57:06 CLIENT INFO     Live Sync: BlObject.load on 'Eyelashes' (uuid '12752818-7d87-4e10-80fe-f91ae3ddb795', dump name 'Eyelashes', dump uuid '12752818-7d87-4e10-80fe-f91ae3ddb795')
16:57:06 CLIENT INFO     Live Sync: BlObject.load on 'Eyebrows' (uuid 'e452947a-3d10-42b8-81ae-c4e989164d5d', dump name 'Eyebrows', dump uuid 'e452947a-3d10-42b8-81ae-c4e989164d5d')
16:57:06 CLIENT INFO     Live Sync: BlObject.load on 'rig' (uuid 'f1acc91a-1258-41f5-8888-f34925760f15', dump name 'rig', dump uuid 'f1acc91a-1258-41f5-8888-f34925760f15')
16:57:07 CLIENT INFO     Live Sync: BlObject.load on 'char_grp' (uuid 'c1adbf0f-04c1-49ce-9382-c9bdce87d13d', dump name 'char_grp', dump uuid 'c1adbf0f-04c1-49ce-9382-c9bdce87d13d')
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh.r"].constraints["rotIK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.r"].constraints["rotIK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot.r"].constraints["rotIK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh.r"].constraints["scaleIK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.r"].constraints["locIK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.r"].constraints["Stretch To"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh_b_ik03.r"].constraints["IK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["jaw_ret_bone.x"].constraints["CopyRotSticky"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot.r"].constraints["scaleIK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot.r"].constraints["locIK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh.r"].constraints["rotFK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh.r"].constraints["scaleFK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.r"].constraints["rotFK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.r"].constraints["locFK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh_b_ik03.l"].constraints["IK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.r"].constraints["scaleFK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot.r"].constraints["scaleFK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot.r"].constraints["rotFK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01.r"].constraints["ik_rot"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01.r"].constraints["ik_scale"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_ik.r"].constraints["autostretch"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01.r"].constraints["fk_rot"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_01_offset.r"].constraints["FloorNegZ"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01.r"].constraints["fk_scale"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_stretch_leg.r"].constraints["Copy Location"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_leg_pole.r"].constraints["Child Of_local"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_leg_pole.r"].constraints["Child Of_global"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_ik_nostr.r"].constraints["IK"].pole_angle[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh.l"].constraints["rotIK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh.l"].constraints["scaleIK"].influence[0]
03:20.594  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_01_offset.r"].constraints["FloorPosZ"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.l"].constraints["rotIK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh.l"].constraints["scaleFK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.l"].constraints["Stretch To"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot.l"].constraints["rotIK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot.l"].constraints["scaleIK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot.l"].constraints["locIK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh.l"].constraints["rotFK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_01_offset.l"].constraints["FloorNegZ"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_01_offset.l"].constraints["FloorPosZ"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.l"].constraints["rotFK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.l"].constraints["locFK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.l"].constraints["scaleFK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot.l"].constraints["scaleFK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot.l"].constraints["rotFK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01.l"].constraints["ik_rot"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg.l"].constraints["locIK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_offset.r"].constraints["FloorNegZ"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_offset.r"].constraints["FloorPosZ"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_ik.l"].constraints["autostretch"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01.l"].constraints["fk_rot"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01.l"].constraints["fk_scale"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_stretch_leg.l"].constraints["Copy Location"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_leg_pole.l"].constraints["Child Of_local"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_leg_pole.l"].constraints["Child Of_global"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01.l"].constraints["ik_scale"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_offset.l"].constraints["FloorNegZ"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_ik_nostr.l"].constraints["IK"].pole_angle[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh_dupli_001.r"].constraints["rotIK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh_dupli_001.r"].constraints["scaleIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh_dupli_001.r"].constraints["rotFK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.r"].constraints["locIK"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.r"].constraints["Stretch To"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot_dupli_001.r"].constraints["rotIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_offset.l"].constraints["FloorPosZ"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_offset.x"].constraints["FloorNegZ"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_offset.x"].constraints["FloorPosZ"].influence[0]
03:20.609  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.r"].constraints["rotIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh_dupli_001.r"].constraints["scaleFK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.r"].constraints["rotFK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.r"].constraints["locFK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.r"].constraints["scaleFK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot_dupli_001.r"].constraints["scaleIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot_dupli_001.r"].constraints["locIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01_dupli_001.r"].constraints["fk_scale"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_stretch_leg_dupli_001.r"].constraints["Copy Location"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot_dupli_001.r"].constraints["rotFK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01_dupli_001.r"].constraints["ik_rot"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01_dupli_001.r"].constraints["ik_scale"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_ik_dupli_001.r"].constraints["autostretch"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh_dupli_001.l"].constraints["scaleIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["head_scale_fix.x"].constraints["Child Of_traj"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_eye.l"].constraints["Damped Track"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_leg_pole_dupli_001.r"].constraints["Child Of_local"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_leg_pole_dupli_001.r"].constraints["Child Of_global"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_ik_nostr_dupli_001.r"].constraints["IK"].pole_angle[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh_dupli_001.l"].constraints["rotIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01_dupli_001.r"].constraints["fk_rot"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.l"].constraints["rotIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot_dupli_001.r"].constraints["scaleFK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_eye.r"].constraints["Damped Track"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.l"].constraints["locIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.l"].constraints["Stretch To"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot_dupli_001.l"].constraints["rotIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot_dupli_001.l"].constraints["scaleIK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot_dupli_001.l"].constraints["locIK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot_dupli_001.l"].constraints["rotFK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh_dupli_001.l"].constraints["scaleFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_bot_01_offset.l"].constraints["Copy Transforms"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.l"].constraints["rotFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.l"].constraints["locFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_dupli_001.l"].constraints["scaleFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["foot_dupli_001.l"].constraints["scaleFK"].influence[0]
03:20.625  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["thigh_dupli_001.l"].constraints["rotFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01_dupli_001.l"].constraints["ik_rot"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_leg_pole_dupli_001.l"].constraints["Child Of_global"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_offset.l"].constraints["Copy Transforms"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_ik_dupli_001.l"].constraints["autostretch"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01_dupli_001.l"].constraints["fk_rot"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01_dupli_001.l"].constraints["fk_scale"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["hand.l"].constraints["rotIK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["hand.l"].constraints["rotFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["hand.l"].constraints["scaleFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["leg_ik_nostr_dupli_001.l"].constraints["IK"].pole_angle[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_offset.x"].constraints["Copy Transforms"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.l"].constraints["rotFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.l"].constraints["rotIK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_stretch_leg_dupli_001.l"].constraints["Copy Location"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["arm.l"].constraints["scaleFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.l"].constraints["locFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["hand.l"].constraints["scaleIK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["arm.l"].constraints["scaleIK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_bot_offset.r"].constraints["Copy Transforms"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.l"].constraints["locIK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.l"].constraints["Stretch To"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_leg_pole_dupli_001.l"].constraints["Child Of_local"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["toes_01_dupli_001.l"].constraints["ik_scale"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_arms_pole.l"].constraints["Child Of_local"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["arm.l"].constraints["rotFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["arm.l"].constraints["rotIK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_smile_offset.r"].constraints["Copy Transforms"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_01_offset.l"].constraints["Copy Transforms"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm_ik.l"].constraints["IK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_stretch_arm.l"].constraints["Copy Location"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["hand.r"].constraints["scaleFK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["hand.r"].constraints["rotFK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["hand.r"].constraints["rotIK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.r"].constraints["rotFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["hand.l"].constraints["locIK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["arm.r"].constraints["scaleIK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.r"].constraints["rotIK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.l"].constraints["scaleFK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.r"].constraints["locIK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm_ik_nostr.l"].constraints["IK"].pole_angle[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["hand.r"].constraints["scaleIK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["arm.r"].constraints["rotIK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_bot_offset.l"].constraints["Copy Transforms"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["arm.r"].constraints["rotFK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["arm.r"].constraints["scaleFK"].influence[0]
03:20.640  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_arms_pole.l"].constraints["Child Of_global"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.r"].constraints["Stretch To"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.r"].constraints["locFK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm.r"].constraints["scaleFK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["head_scale_fix.x"].constraints["Child Of"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_bot_offset.x"].constraints["Copy Transforms"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_bot_01_offset.r"].constraints["Copy Transforms"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_smile_offset.l"].constraints["Copy Transforms"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_01_offset.r"].constraints["Copy Transforms"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_lips_top_offset.r"].constraints["Copy Transforms"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_eyelid_base.r"].constraints["Copy Rotation"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["hand.r"].constraints["locIK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_eyelid_base.l"].constraints["Copy Rotation"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm_ik.r"].constraints["IK"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_stretch_arm.r"].constraints["Copy Location"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_arms_pole.r"].constraints["Child Of_local"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["c_arms_pole.r"].constraints["Child Of_global"].influence[0]
03:20.656  anim.driver      | WARNING Invalid driver on Object 'rig' - pose.bones["forearm_ik_nostr.r"].constraints["IK"].pole_angle[0]
16:57:08 CLIENT INFO     Live Sync: BlObject.load on 'Teeth Low' (uuid 'ea05a816-d1b4-49e8-91d2-1764a8a34b3e', dump name 'Teeth Low', dump uuid 'ea05a816-d1b4-49e8-91d2-1764a8a34b3e')
16:57:08 CLIENT INFO     Live Sync: BlObject.load on 'this.001 Low' (uuid '413806df-5d20-4e98-8197-82babb16590f', dump name 'this.001 Low', dump uuid '413806df-5d20-4e98-8197-82babb16590f')
16:57:08 CLIENT INFO     Live Sync: BlObject.load on 'this Low' (uuid '920c7f8d-52fc-4632-b20f-b572b8a54e64', dump name 'this Low', dump uuid '920c7f8d-52fc-4632-b20f-b572b8a54e64')
16:57:08 CLIENT INFO     Live Sync: BlObject.load on 'Lilia Low' (uuid '6c530d62-e7aa-4b28-924a-c6c428af74d0', dump name 'Lilia Low', dump uuid '6c530d62-e7aa-4b28-924a-c6c428af74d0')
16:57:08 CLIENT INFO     Live Sync: BlObject.load on 'Hair Low' (uuid '9267e661-f58f-4566-ab30-3e06903709f2', dump name 'Hair Low', dump uuid '9267e661-f58f-4566-ab30-3e06903709f2')
16:57:08 CLIENT INFO     Live Sync: BlObject.load on 'Eyes Low' (uuid '8f0cb117-27fd-4aaa-acd7-cfc57b33921f', dump name 'Eyes Low', dump uuid '8f0cb117-27fd-4aaa-acd7-cfc57b33921f')
16:57:08 CLIENT INFO     Live Sync: BlObject.load on 'Eyelashes Low' (uuid 'd1b0bd25-0587-4d20-97df-de2065843cd4', dump name 'Eyelashes Low', dump uuid 'd1b0bd25-0587-4d20-97df-de2065843cd4')
16:57:08 CLIENT INFO     Live Sync: BlObject.load on 'Eyebrows Low' (uuid '5c6b7c77-b15f-4913-83f6-afe97eca84df', dump name 'Eyebrows Low', dump uuid '5c6b7c77-b15f-4913-83f6-afe97eca84df')
16:57:08 CLIENT INFO     Live Sync: BlObject.load on 'Horse_Cock_Jaws Low' (uuid 'ea1ec40b-ebc6-4d64-b6c6-a7b803aab1db', dump name 'Horse_Cock_Jaws Low', dump uuid 'ea1ec40b-ebc6-4d64-b6c6-a7b803aab1db')
03:21.750  anim.driver      | WARNING Invalid driver on Mesh 'HorsecockMesh' - tension_props.strength[0]
03:21.750  anim.driver      | WARNING Invalid driver on Object 'Horse_Cock_Jaws' - modifiers["Displace"].strength[0]
03:21.750  anim.driver      | WARNING Invalid driver on Object 'Horse_Cock_Jaws' - modifiers["Displace_Tension_Wrinkle"].show_render[0]
03:22.703  cycles           | WARNING CUEW initialization failed: Error opening the library
03:22.750  anim.driver      | WARNING Invalid driver on Mesh 'HorsecockMesh.001' - tension_props.strength[0]
03:22.750  anim.driver      | WARNING Invalid driver on Object 'Horse_Cock_Jaws Low' - modifiers["Displace"].strength[0]
03:22.750  anim.driver      | WARNING Invalid driver on Object 'Horse_Cock_Jaws Low' - modifiers["Displace_Tension_Wrinkle"].show_render[0]
16:57:10 CLIENT INFO     Adoption complete: 1 adoptados, 476 creados, 0 renombrados
16:57:10 CLIENT INFO     Registering timers
16:57:10 CLIENT INFO     Live Sync: session endpoint localhost:5556 (role=VIEWER receiver)
16:57:10 CLIENT INFO     Live Sync: connected to localhost:5556
16:57:40 CLIENT WARNING  Can stamp uuid on <class 'pathlib._local.WindowsPath'>
16:57:40 CLIENT INFO     Live Sync: depsgraph batch Image:hiikaiti.mp4, Material:hiikaiti, Mesh:hiikaiti, Object:hiikaiti, Object:hiikaiti.001, ShaderNodeTree:Shader Nodetree
```

## 7. Incidencias y ruido observado

Lista cualquier warning/error visto y si lo consideras del add-on o del proyecto (drivers inválidos, ojos negros, SyntaxWarnings, `({e})`, NativeCommandError = ruido conocido; DD-42 y KI-12 = fuera de alcance):

```log
01:11.718  blend            | Read blend: "C:\Users\israe\Documents\Blender\Proyectos\L\Test true-level-playblast\LA0206 - Buttfuck - 2.blend"
01:13.203  anim.driver      | WARNING Invalid driver on Mesh 'HorsecockMesh' - tension_props.strength[0]
01:13.203  anim.driver      | WARNING Invalid driver on Object 'Horse_Cock_Jaws' - modifiers["Displace"].strength[0]
01:13.203  anim.driver      | WARNING Invalid driver on Object 'Horse_Cock_Jaws' - modifiers["Displace_Tension_Wrinkle"].show_render[0]
01:15.359  gpu.texture      | ERROR Failed to create GPU texture from Blender image
```

## 8. Veredicto del mantenedor

| Campo                                                                        | Valor (rellenar) |
| ---------------------------------------------------------------------------- | ---------------- |
| ¿Filas 1-10 y 12 en sí (11 según proceda; 5 sobre estado local del Cliente)? | A tu criterio    |
| ¿Momento C con conteo 1 y `kept` correcto?                                   | A tu criterio    |
| Veredicto propuesto (PASS / FAIL / PASS con salvedades)                      | A tu criterio    |
| Salvedades o condiciones (DD-42, KI-12, ruido)                               | A tu criterio    |

_Con VP-26 PASS yo emito `CIERRE-FASE-4.md`, volteo CK/hoja/ORDEN/ANCLA (VP-26 ✅, §19 fase 4 CERRADA) y te doy el commit de cierre (docs) + `git tag r1-fase-4` sobre la cadena `999e593 → af955fc → <cierre>`; el commit y el tag los ejecutas tú. Si alguna fila de alcance falla, la corrección va como commit posterior encima de `af955fc`, sin amend._
