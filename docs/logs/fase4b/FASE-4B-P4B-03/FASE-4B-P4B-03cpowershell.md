PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git apply --check patches\FASE-4B-P4B-03c.patch

> > PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git apply patches\FASE-4B-P4B-03c.patch
> >
> > PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git status --short
> >
> > M replication/server.py
> > PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> python tools/build_replication_fork.py --builder build --output dist/dev
> >
> > Builder: python -m build (standard)

- Creating isolated environment: venv+pip...
- Installing packages in isolated environment:
  - setuptools>=77
  - wheel
- Getting build dependencies for wheel...
  running egg_info
  creating true_level_replication.egg-info
  writing true_level_replication.egg-info\PKG-INFO
  writing dependency_links to true_level_replication.egg-info\dependency_links.txt
  writing entry points to true_level_replication.egg-info\entry_points.txt
  writing requirements to true_level_replication.egg-info\requires.txt
  writing top-level names to true_level_replication.egg-info\top_level.txt
  writing manifest file 'true_level_replication.egg-info\SOURCES.txt'
  reading manifest file 'true_level_replication.egg-info\SOURCES.txt'
  adding license file 'LICENSE'
  adding license file 'NOTICE.md'
  writing manifest file 'true_level_replication.egg-info\SOURCES.txt'
- Installed build dependency versions:
  - setuptools==84.2.1
  - wheel==0.48.0
- Building wheel...
  running bdist_wheel
  running build
  running build_py
  creating build\lib\replication
  copying replication\adoption.py -> build\lib\replication
  copying replication\constants.py -> build\lib\replication
  copying replication\exception.py -> build\lib\replication
  copying replication\interface.py -> build\lib\replication
  copying replication\net.py -> build\lib\replication
  copying replication\objects.py -> build\lib\replication
  copying replication\porcelain.py -> build\lib\replication
  copying replication\protocol.py -> build\lib\replication
  copying replication\repository.py -> build\lib\replication
  copying replication\schema.py -> build\lib\replication
  copying replication\server.py -> build\lib\replication
  copying replication\ttl.py -> build\lib\replication
  copying replication\utils.py -> build\lib\replication
  copying replication\_\_init**.py -> build\lib\replication
  creating build\lib\replication\net
  copying replication\net\_\_init**.py -> build\lib\replication\net
  running egg_info
  writing true_level_replication.egg-info\PKG-INFO
  writing dependency_links to true_level_replication.egg-info\dependency_links.txt
  writing entry points to true_level_replication.egg-info\entry_points.txt
  writing requirements to true_level_replication.egg-info\requires.txt
  writing top-level names to true_level_replication.egg-info\top_level.txt
  reading manifest file 'true_level_replication.egg-info\SOURCES.txt'
  adding license file 'LICENSE'
  adding license file 'NOTICE.md'
  writing manifest file 'true_level_replication.egg-info\SOURCES.txt'
  installing to build\bdist.win-amd64\wheel
  running install
  running install_lib
  creating build\bdist.win-amd64\wheel
  creating build\bdist.win-amd64\wheel\replication
  copying build\lib\replication\adoption.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\constants.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\exception.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\interface.py -> build\bdist.win-amd64\wheel\.\replication
  creating build\bdist.win-amd64\wheel\replication\net
  copying build\lib\replication\net\_\_init**.py -> build\bdist.win-amd64\wheel\.\replication\net
  copying build\lib\replication\net.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\objects.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\porcelain.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\protocol.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\repository.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\schema.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\server.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\ttl.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\utils.py -> build\bdist.win-amd64\wheel\.\replication
  copying build\lib\replication\_\_init**.py -> build\bdist.win-amd64\wheel\.\replication
  running install_egg_info
  Copying true_level_replication.egg-info to build\bdist.win-amd64\wheel\.\true_level_replication-0.10.4-py3.13.egg-info
  running install_scripts
  creating build\bdist.win-amd64\wheel\true_level_replication-0.10.4.dist-info\WHEEL
  creating 'C:\\Users\\israe\\Desktop\\add-on-multi-user-v0.8.2\\dist\\dev\\.tmp-5g6135v3\\true_level_replication-0.10.4-py3-none-any.whl' and adding 'build\\bdist.win-amd64\\wheel' to it
  adding 'replication/**init**.py'
  adding 'replication/adoption.py'
  adding 'replication/constants.py'
  adding 'replication/exception.py'
  adding 'replication/interface.py'
  adding 'replication/net.py'
  adding 'replication/objects.py'
  adding 'replication/porcelain.py'
  adding 'replication/protocol.py'
  adding 'replication/repository.py'
  adding 'replication/schema.py'
  adding 'replication/server.py'
  adding 'replication/ttl.py'
  adding 'replication/utils.py'
  adding 'replication/net/**init**.py'
  adding 'true_level_replication-0.10.4.dist-info/licenses/LICENSE'
  adding 'true_level_replication-0.10.4.dist-info/licenses/NOTICE.md'
  adding 'true_level_replication-0.10.4.dist-info/METADATA'
  adding 'true_level_replication-0.10.4.dist-info/WHEEL'
  adding 'true_level_replication-0.10.4.dist-info/entry_points.txt'
  adding 'true_level_replication-0.10.4.dist-info/top_level.txt'
  adding 'true_level_replication-0.10.4.dist-info/RECORD'
  removing build\bdist.win-amd64\wheel
  Successfully built true_level_replication-0.10.4-py3-none-any.whl
  Built local review wheel: C:\Users\israe\Desktop\add-on-multi-user-v0.8.2\dist\dev\true_level_replication-0.10.4-py3-none-any.whl
  sha256: 8b160058b19bc48e64d34c78909280aace3cadc42bbbf1171fa0fe01e10c6512
  size: 65798 bytes
  This wheel is NOT published and does NOT replace wheels/.
  PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> copy dist\dev\true_level_replication-0.10.4-py3-none-any.whl wheels\
  > > PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --command extension build
  > >
  > > Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)
  > > building: true_level_playblast-1.0.0.zip
  > > complete
  > > created: ".\true_level_playblast-1.0.0.zip", 1457559
  > > PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase1b.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-03\test_fase1b.log
  > >
  > > blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f1b_i528ee6q\multi_user\preferences.py:33: SyntaxWarning: invalid
  > > escape sequence '\.'
  > > En línea: 1 Carácter: 1

* & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
* ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX = re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-
  9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_f1b_i528ee6q\multi_user\preferences.py:34: SyntaxWarning: invalid escape
  sequence '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z
  0-9\-]*[A-Za-z0-9])$")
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
  Staged package at C:\Users\israe\AppData\Local\Temp\mu_f1b_i528ee6q
  ```

=== Schema declarativo (P1B-01, AC-F1B-15..18) ===
ok - AC-F1B-15: SCHEMA_VERSION == 1
ok - AC-F1B-15: schema importable sin bpy
ok - AC-F1B-18: presence keys == lista ├║nica de la orden
ok - AC-F1B-16: las 10 propiedades DD-03 declaradas
ok - AC-F1B-16: capa armadura/bone collections declarada
ok - AC-F1B-16: entries DD-03 marcadas legacy_phase7 (no implementadas)
ok - AC-F1B-17: kinds R1 declarados
ok - pose declarado active
ok - AC-F1B-17: object_transform active (fase 1c, D-57)
ok - AC-F1B-17: object_transform entity_key = object_uuid
ok - filter_presence_metadata elimina claves desconocidas
ok - filter tolera non-dict
ok - filter devuelve {} si no hay claves permitidas

=== PublicationPolicy local (P1B-02, AC-F1B-01..06) ===
ok - AC-F1B-01: Repository.push consulta la pol├¡tica
ok - AC-F1B-01: porcelain.commit local no consulta la puerta
ok - AC-F1B-02: Cliente no env├¡a Node/Commit/Delete/ServerSnapshot (0 sends)
ok - AC-F1B-03: Cliente s├¡ env├¡a Auth/Snapshot/RequestServerInfo/Disconnect/presencia
ok - AC-F1B-04: Host env├¡a las mismas mutaciones de grafo que antes
ok - AC-F1B-05 (host): metadata saneada se env├¡a
ok - AC-F1B-05 (host): en el wire solo viajan claves de presencia
ok - AC-F1B-05 (host): metadata 100% prohibida se descarta
ok - AC-F1B-05 (client): metadata saneada se env├¡a
ok - AC-F1B-05 (client): en el wire solo viajan claves de presencia
ok - AC-F1B-05 (client): metadata 100% prohibida se descarta
ok - Repository sin pol├¡tica (server bare) conserva comportamiento legacy
ok - AC-F1B-06: handlers.can_publish sigue presente
ok - AC-F1B-06: guarda de rol fase 1 sigue activa (viewer no publica)

=== Host lease y Auth extendido (P1B-03, AC-F1B-11/13/14) ===
ok - Host con lease autentica
ok - AC-F1B-11: lease correcto -> authoritative
ok - autoridad ligada a la conexi├│n del Host
ok - viewer sin lease autentica
ok - viewer sin lease NO es autoritativo
ok - lease incorrecto autentica como viewer
ok - lease incorrecto NO gana autoridad
ok - peer sin lease autentica como viewer
ok - AC-F1B-14: sin lease NO es Host (autoridad solo por lease)
ok - segundo peer con lease autentica
ok - lease ya consumado: sin rebind
ok - AC-F1B-13: autoridad perdida -> nadie autoritativo
ok - AC-F1B-13: viewer no promovido
ok - reconexi├│n con lease autentica
ok - AC-F1B-13: sin rebind de autoridad en 1b
ok - servidor sin lease: viewer sigue viewer
ok - servidor sin lease: grafo read-only

=== Enforcement de grafo en servidor (P1B-04, AC-F1B-10..14) ===
ok - AC-F1B-10: INIT de viewer no cambia estado
ok - INIT de viewer recibe respuesta
ok - AC-F1B-10: INIT de viewer -> REJECTED
ok - AC-F1B-10: SET de viewer descartado sin efecto
ok - AC-F1B-10: END de viewer descartado sin efecto
ok - AC-F1B-11: INIT de Host aceptado
ok - AC-F1B-11: Host recibe ACCEPTED
ok - AC-F1B-10: Delete de viewer rechazado antes de aplicar/reenviar
ok - AC-F1B-11: Delete de Host aplicado
ok - Delete de Host reenviado a todos los clientes
ok - AC-F1B-10: update live de viewer rechazado antes de commit/broadcast
ok - AC-F1B-11: update live de Host aplicado
ok - update de Host reenviado al viewer
ok - AC-F1B-13: tras perder Host, viewer sigue sin poder mutar

=== Filtro de presencia en servidor (P1B-04, AC-F1B-12/18) ===
ok - AC-F1B-12: servidor guarda solo claves de presencia
ok - presencia saneada reenviada al otro peer
ok - AC-F1B-18: en el wire solo viajan claves del schema (HOST_LEASE forjado filtrado)
ok - AC-F1B-12: metadata 100% prohibida descartada sin efecto
ok - AC-F1B-12: presencia no muta el grafo

=== Plumbing del lease CLI->servidor->Auth (P1B-03) ===
ok - Session.host genera lease con secrets
ok - --host-lease viaja al subprocess y existe en el CLI
ok - comparaci├│n de lease en tiempo constante
ok - HOST_LEASE en Auth.data y en el dispatch de Auth
ok - Session.host lanza el subprocess del servidor
ok - Popen incluye --host-lease
ok - Popen incluye --host-lease
ok - lease aleatorio y distinto por sesi├│n
ok - el mismo lease llega a connect()
ok - connect(host_lease=...) incluye HOST_LEASE en Auth
ok - connect() sin lease NO env├¡a HOST_LEASE (viewer)

=== Presence no invasiva ÔÇö checks est├íticos (P1B-05, AC-F1B-24/25/26) ===
ok - AC-F1B-24: presence.py no ejecuta frame_set ni asigna frame_current
ok - AC-F1B-24: interface/timers/handlers no ejecutan frame_set
ok - AC-F1B-25: ├║nica asignaci├│n de frame_current est├í en SessionSnapTimeOperator
ok - AC-F1B-24: rama UpdateUserMetadata de Session.listen solo actualiza metadata
ok - AC-F1B-26: frame_change_pre publica presencia (UpdateUserMetadata), no grafo

=== Presence no invasiva ÔÇö din├ímico en Blender (P1B-05, VP-21) ===
ok - AC-F1B-24: UpdateUserMetadata remoto (frame 42) no mueve el frame local (7)
ok - AC-F1B-24: la presencia remota s├¡ se guarda para la UI
ok - AC-F1B-24: UpdateClientsState remoto (frame 99) no mueve el frame local (7)
ok - UpdateClientsState reemplaza online_users sin tocar timeline
ok - AC-F1B-25: snap expl├¡cito activo S├ì sigue el frame remoto (42)
ok - AC-F1B-25: desactivar snap detiene el seguimiento (CANCELLED)
ok - AC-F1B-26: update_client_frame emite UpdateUserMetadata
ok - AC-F1B-26: payload de presencia lleva el frame local actual

=== InteractionRegistry (P1B-06, AC-F1B-19..23) ===
ok - AC-F1B-19: R1 declara solo pose y object_transform
ok - AC-F1B-21: en 1c pose y object_transform activos (re-gating autorizado)
ok - AC-F1B-21: object_transform activo con adapters HostObjectStreamer/ClientObjectApplier (D-57)
ok - AC-F1B-20: descriptor pose apunta a las clases existentes
ok - AC-F1B-22: mensaje legacy de pose sin kind se acepta como pose
ok - kind=pose expl├¡cito se acepta
ok - AC-F1B-21/23: object_transform se acepta en 1c (re-gating autorizado)
ok - AC-F1B-23: kind desconocido se ignora
ok - canal incorrecto se ignora
ok - acci├│n no declarada se ignora
ok - non-dict se ignora de forma segura
ok - AC-F1B-20: resolve_adapters devuelve las clases existentes (sin duplicar m├íquina de estados)

=== InteractionRegistry en el engine (P1B-06, din├ímico Blender) ===
ok - AC-F1B-23: engine aplica pose (legacy + expl├¡cita) a su applier; ignora unknown/canal incorrecto
ok - AC-F1B-23/D-57: object_transform se enruta a object_applier (re-gating autorizado), no al de pose
ok - el drenado no rompe el receptor ni deja mensajes prohibidos pendientes
ok - AC-F1B-22: coalescing de pose sin cambio observable (gana el update m├ís reciente)
ok - AC-F1B-22: orden start/update/end preservado

=== VP-17 ┬À captura scripted de pose (P1B-07, AC-F1B-22) ===
ok - VP-17: la captura contiene start/update/end
ok - VP-17: mensajes de pose sin campo kind (wire format legacy intacto)
ok - VP-17: campos obligatorios presentes por acci├│n (sin campos nuevos obligatorios)
ok - VP-17: entidad (armature_uuid, bone_name) constante
ok - VP-17: canal live_sync en todos los mensajes
ok - VP-17: rotation_mode/canales euler XYZ consistentes
ok - VP-17: cambio de frame observable en la captura
ok - VP-17: deselecci├│n con pose aplicada produce end is_cancelled=False
ok - VP-17: cancelaci├│n/restauraci├│n produce end is_cancelled=True

113/113 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_live_sync.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-03\test_live_sync.log

> > blender.exe : C:\Users\israe\AppData\Local\Temp\mu_livesync_47_oguub\multi_user\preferences.py:33: SyntaxWarning:
> > invalid escape sequence '\.'
> > En línea: 1 Carácter: 1

- & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
- ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX = re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-
  9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_livesync_47_oguub\multi_user\preferences.py:34: SyntaxWarning: invalid escape
  sequence '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z
  0-9\-]*[A-Za-z0-9])$")
  ERROR:root:Failed to create default cache directory ({e})
  C:\Users\israe\AppData\Local\Temp\mu_livesync_47_oguub\multi_user\bl_types\bl_material.py:43: SyntaxWarning: invalid
  escape sequence '\['
    NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
  WARNING:root:Animation dep stranded-action is stranded in state 3; forcing it back to UP
  Staged package at C:\Users\israe\AppData\Local\Temp\mu_livesync_47_oguub
  ```

=== Addon registration ===
ok - WindowManager.session exists
ok - DD-50: global_live_sync property removed
ok - pose_live_sync property registered
ok - clients property still registered (not clobbered)
ok - DD-50: wm.session_toggle_live_sync operator removed
ok - wm.session_datablock_commit operator still registered
ok - DD-50: global_live_sync attribute absent
ok - pose_live_sync defaults to on
ok - DD-50: shared_data.session.live_sync_nodes removed
ok - DD-50: session state intact (applied_updates preserved)
ok - LiveSyncTimer defined

=== Wire format ===
ok - single message round-trips
ok - batched messages decode
ok - partial header yields nothing
ok - split delivery reassembles

=== Matrix serialization ===
ok - serializes to 4 rows
ok - each row has 4 components
ok - matrix survives the round-trip
ok - decompose recovers the translation

=== TCP transport ===
ok - viewer connects to the broadcaster
ok - message is delivered intact
ok - receiver reports disconnected after stop

=== Temporary keyframe overlay ===
ok - state moves to INTERACTING on start
ok - temp keyframe written at frame 30
ok - Y channel written
ok - one temp keyframe added to the curve
ok - pre-existing keyframe at frame 1 untouched
ok - pre-existing keyframe at frame 50 untouched
ok - second update rewrites the same keyframe
ok - no duplicate keyframe created
ok - old frame cleared
ok - overlay relocated to the new frame
ok - cancel removes the keyframe
ok - curve back to its original 2 keyframes
ok - state returns to IDLE after end
ok - no orphaned edit tracking left behind
ok - missing rotation/scale curves created
ok - curves we created are removed on confirm
ok - confirm leaves no orphan keyframe

=== Overwriting an existing keyframe (Case A) ===
ok - existing keyframe overwritten with the edit
ok - overwrite did not add a point
ok - cancel restores the original keyframe value
ok - cancel restores the original handle

=== Edge cases ===
ok - unknown armature ignored without tracking
ok - unknown bone ignored without tracking
ok - an update after end does not resurrect the overlay
ok - no overlay tracked after a rejected revival
ok - no-Action armature gets a temporary Action keyframe (D-60)
ok - no-Action temporary Action removed and state restored (D-60)

=== Update without a start ===
ok - an update with no start still opens the overlay
ok - temp keyframe written from the revived overlay

=== Heartbeat re-sends an unchanged pose ===
ok - the first update is broadcast
ok - an unchanged pose is not re-broadcast
ok - a heartbeat re-broadcasts the unchanged pose
ok - a heartbeat does not count as motion

=== Client timeline is never altered ===
ok - viewer frame_current untouched by an overlay
ok - overlay is written at the Host's frame, not the viewer's
ok - viewer frame_current untouched by a Host scrub
ok - overlay followed the Host's scrub
ok - no frame-follow helper exists on the applier

=== Host streamer ===
ok - streamer starts IDLE
ok - no traffic while no transform is running
ok - streamer stays IDLE
ok - reset returns to IDLE

=== Commit control is one-shot after F1 removal (DD-50) ===
ok - is_host() is False by default
ok - no interactive transform detected while idle
ok - streamer uses the shared transform predicate
ok - a selected-but-not-dragged bone does not suppress porcelain
ok - pose_stream_active() is True only during a real drag
ok - DD-50: SessionToggleLiveSync operator class removed
ok - DD-50: global_live_sync setting removed
ok - Host draws the one-shot commit button (DD-50)
ok - Host commit button is not a toggle (DD-50)
ok - viewer draws the one-shot commit button (DD-50)
ok - viewer commit button is not a toggle (DD-50)

=== Failed apply leaves no stale marker ===
ok - a failed apply leaves no marker behind
ok - retrying a failed apply does not accumulate markers

=== Armed push reaches the Action dependency ===
ok - owned Action dependency committed
ok - owned Action dependency published
ok - second owned Action dependency published (DD-51: no COMMON)
ok - Action owned by another user is left alone
ok - non-Action dependencies are left alone
ok - the node itself is not re-published by the helper
ok - only a genuinely stranded Action is force-pushed
ok - committable Actions push as deltas, not full payloads

=== Action delta detects a moved keyframe ===
ok - test scene exposes a location curve
ok - moving a keyframe produces a non-empty delta

=== Action delta chain round-trip ===
ok - test scene exposes a location curve
ok - inserting a keyframe at frame 75 produces a delta
ok - sender node.data matches a fresh dump after the patch at 75
ok - receiver matches a fresh dump after the insert at 75
ok - inserting a keyframe at frame 90 produces a delta
ok - sender node.data matches a fresh dump after the patch at 90
ok - receiver matches a fresh dump after the insert at 90

=== Action delta round-trip: move and delete ===
ok - test scene exposes a location curve
ok - move a keyframe: produces a non-empty delta
ok - move a keyframe: sender node.data matches a fresh dump after patch
ok - move a keyframe: receiver matches a fresh dump after patch
ok - delete a keyframe: produces a non-empty delta
ok - delete a keyframe: sender node.data matches a fresh dump after patch
ok - delete a keyframe: receiver matches a fresh dump after patch

=== Publish rights (owner only, DD-51) ===
ok - the Host may publish a node it owns
ok - a viewer may not publish, not even a node it owns
ok - another peer's node is not publishable, not even by the Host
ok - a missing node is never publishable

=== Host-only explicit publish guards (AC-F1-1..6) ===
ok - AC-F1-1: Host may publish an owned node
ok - AC-F1-1: allowed Host publish emits no warning
ok - AC-F1-1: Client may not publish
ok - AC-F1-1: denied Client publish emits a WARNING
ok - AC-F1-1: missing node is not publishable
ok - AC-F1-1: missing node emits a WARNING
ok - AC-F1-2: Client commit returns CANCELLED
ok - AC-F1-2: Client commit emits a WARNING
ok - AC-F1-2: Client remove returns CANCELLED
ok - AC-F1-2: Client remove emits a WARNING
ok - AC-F1-2: Client explicit routes emit zero porcelain calls
ok - AC-F1-3: Host commit still commits and force-pushes
ok - AC-F1-3: Host remove still calls porcelain.rm
ok - AC-F1-4: SessionCommit.poll stays True
ok - AC-F1-4: SessionPropertyRemoveOperator.poll stays True
ok - DD-50: Host and Client both draw the one-shot commit button
ok - DD-50: global_live_sync setting removed

=== Action reload reuses slots and prunes ===
ok - the reload keeps exactly one slot
ok - the slot was reused rather than recreated (identifier survives)
ok - a curve the dump does not carry is pruned
ok - the reload preserved the dumped keyframes exactly
ok - a dumped curve is still present after reload
ok - the curve keeps the FCurveGroup the dump recorded

=== Modifier object refs survive a reload ===
ok - the Armature modifier was dumped
ok - the modifier exists after the reload
ok - the Armature modifier kept its target object
ok - a non-Armature object reference is resolved too

=== Multi-turn rotation is preserved ===
ok - rotation_euler channel was keyed
ok - 270 degrees is keyed as 270, not normalised to -90
ok - the keyed value is not the matrix-decomposed one
ok - a matrix-only payload still keys the overlay

=== Invalidate overlays without restoring ===
ok - the overlay wrote its temporary keyframe
ok - invalidate drops the overlay bookkeeping
ok - invalidate returns the applier to idle
ok - invalidate leaves the applied curves untouched instead of restoring

=== Unregister ===
ok - addon unregistered cleanly

140/140 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2>
