PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git apply --check patches\FASE-4B-P4B-01.patch

> > PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git apply patches\FASE-4B-P4B-01.patch
> >
> > PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git status --short
> >
> > M operators.py
> > M preferences.py
> > M replication/interface.py
> > M replication/porcelain.py
> > M replication/server.py
> > M tests/test_fase1b.py
> > M ui.py

PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git add .
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git commit -m "FASE-4B-P4B-01 - Eliminacion del admin password; el host es el unico admin por lease; kick host-only; icono de estatus por authoritative; Join limpia escena siempre - preferences.py, operators.py, ui.py, replication\repository.py, replication\interface.py, replication\server.py, replication\porcelain.py, tests\test_fase1b.py, logs\fase4b\FASE-4B-P4B-01\*"
[main d89b3cd] FASE-4B-P4B-01 - Eliminacion del admin password; el host es el unico admin por lease; kick host-only; icono de estatus por authoritative; Join limpia escena siempre - preferences.py, operators.py, ui.py, replication\repository.py, replication\interface.py, replication\server.py, replication\porcelain.py, tests\test_fase1b.py, logs\fase4b\FASE-4B-P4B-01\*
17 files changed, 22 insertions(+), 105 deletions(-)
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase1b.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase1c.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase1d.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase2.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase3.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase4.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_cache.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_repro.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_live_sync.log
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git push
Enumerating objects: 38, done.
Counting objects: 100% (38/38), done.
Delta compression using up to 8 threads
Compressing objects: 100% (24/24), done.
Writing objects: 100% (25/25), 20.43 KiB | 1.57 MiB/s, done.
Total 25 (delta 15), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (15/15), completed with 13 local objects.
To https://github.com/Devangel-gonzalez/blender-sync.git
98c1008..d89b3cd main -> main
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2>

PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> python tools/build_replication_fork.py --builder build --output dist/dev
Builder: python -m build (standard)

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
  creating 'C:\\Users\\israe\\Desktop\\add-on-multi-user-v0.8.2\\dist\\dev\\.tmp-rk7tm1no\\true_level_replication-0.10.4-py3-none-any.whl' and adding 'build\\bdist.win-amd64\\wheel' to it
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
  sha256: 604341fcae835c890c9e03c8d7062db4f6defaa1c363a0c2c29a56a3517e6128
  size: 66414 bytes
  This wheel is NOT published and does NOT replace wheels/.
  PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> copy dist\dev\true_level_replication-0.10.4-py3-none-any.whl wheels\
  PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --command extension build
  Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)
  building: true_level_playblast-1.0.0.zip
  complete
  created: ".\true_level_playblast-1.0.0.zip", 1419537

PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git status
On branch main
Your branch is up to date with 'origin/main'.
Changes not staged for commit:
(use "git add/rm <file>..." to update what will be committed)
(use "git restore <file>..." to discard changes in working directory)
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase1b.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase1c.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase1d.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase2.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase3.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase4.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_cache.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_repro.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_live_sync.log
modified: wheels/true_level_replication-0.10.4-py3-none-any.whl

Untracked files:
(use "git add <file>..." to include in what will be committed)
docs/logs/fase4b/FASE-4B-P4B-01/FASE-4B-P4B-01powershell.md

PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git add .  
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git status
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
(use "git restore --staged <file>..." to unstage)
new file: docs/logs/fase4b/FASE-4B-P4B-01/FASE-4B-P4B-01powershell.md
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase1b.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase1c.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase1d.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase2.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase4.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_cache.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_repro.log
deleted: docs/logs/fase4b/FASE-4B-P4B-01/test_live_sync.log
modified: wheels/true_level_replication-0.10.4-py3-none-any.whl

PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git commit -m "logs deprecados borrados - FASE-4B-P4B-01powershell.md agregado"
[main f6599d8] logs deprecados borrados - FASE-4B-P4B-01powershell.md agregado
11 files changed, 0 insertions(+), 0 deletions(-)
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/FASE-4B-P4B-01powershell.md
delete mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase1b.log
delete mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase1c.log
delete mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase1d.log
delete mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase2.log
delete mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase3.log
delete mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase4.log
delete mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_cache.log
delete mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_repro.log
delete mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_live_sync.log
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git push
Enumerating objects: 16, done.
Counting objects: 100% (16/16), done.
Delta compression using up to 8 threads
Compressing objects: 100% (7/7), done.
Writing objects: 100% (9/9), 22.31 KiB | 2.79 MiB/s, done.
Total 9 (delta 5), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (5/5), completed with 5 local objects.
To https://github.com/Devangel-gonzalez/blender-sync.git
d89b3cd..f6599d8 main -> main
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2>

PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase1b.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-01\test_fase1b.log

> > blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f1b_apu4cc9j\multi_user\preferences.py:34: SyntaxWarning: invalid
> > escape sequence '\.'
> > En línea: 1 Carácter: 1

- & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
- ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX =
  re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_f1b_apu4cc9j\multi_user\preferences.py:35: SyntaxWarning: invalid escape sequence
  '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
  -9\-]*[A-Za-z0-9])$")
  ERROR:root:Failed to create default cache directory ({e})
  WARNING:root:PublicationPolicy: blocked Node from Client (viewers never publish the shared graph)
  WARNING:root:PublicationPolicy: blocked Commit from Client (viewers never publish the shared graph)
  WARNING:root:PublicationPolicy: blocked Delete from Client (viewers never publish the shared graph)
  WARNING:root:PublicationPolicy: blocked Right from Client (viewers never publish the shared graph)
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
  WARNING:root:Rejected Right from non-authoritative peer b'viewer'.
  WARNING:root:Rejected live data update from non-authoritative peer b'viewer'.
  WARNING:root:Authoritative host connection lost; graph is now read-only for all peers (no promotion, no rebind in 1b).
  WARNING:root:Rejected live data update from non-authoritative peer b'viewer'.
  Staged package at C:\Users\israe\AppData\Local\Temp\mu_f1b_apu4cc9j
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
ok - AC-F1B-02: Cliente no env├¡a Node/Commit/Delete/Right/ServerSnapshot (0 sends)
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
ok - AC-F1B-14: Right de viewer no cambia ownership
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

114/114 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_live_sync.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-01\test_live_sync.log

> > blender.exe : C:\Users\israe\AppData\Local\Temp\mu_livesync_8npttrhh\multi_user\preferences.py:34: SyntaxWarning:
> > invalid escape sequence '\.'
> > En línea: 1 Carácter: 1

- & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
- ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX =
  re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_livesync_8npttrhh\multi_user\preferences.py:35: SyntaxWarning: invalid escape
  sequence '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
  -9\-]*[A-Za-z0-9])$")
  ERROR:root:Failed to create default cache directory ({e})
  C:\Users\israe\AppData\Local\Temp\mu_livesync_8npttrhh\multi_user\bl_types\bl_material.py:43: SyntaxWarning: invalid
  escape sequence '\['
    NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
  WARNING:root:Animation dep stranded-action is stranded in state 3; forcing it back to UP
  Staged package at C:\Users\israe\AppData\Local\Temp\mu_livesync_8npttrhh
  ```

=== Addon registration ===
ok - WindowManager.session exists
ok - global_live_sync property registered
ok - pose_live_sync property registered
ok - clients property still registered (not clobbered)
ok - wm.session_toggle_live_sync operator registered
ok - wm.session_datablock_commit operator still registered
ok - global_live_sync defaults to off
ok - pose_live_sync defaults to on
ok - shared_data.session.live_sync_nodes exists
ok - live_sync_nodes is a dict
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

=== Live Sync toggles follow the master toggle ===
ok - is_host() is False by default
ok - no interactive transform detected while idle
ok - streamer uses the shared transform predicate
ok - a selected-but-not-dragged bone does not suppress porcelain
ok - pose_stream_active() is True only during a real drag
ok - toggle operator stays pollable with the master toggle off
ok - toggle operator stays pollable with the master toggle on
ok - Host with Live Sync on draws the armed toggle
ok - Host armed toggle carries a depress state
ok - Host with Live Sync off draws the vanilla commit button
ok - Host vanilla button is not a toggle
ok - viewer with Live Sync on draws the armed toggle
ok - viewer armed toggle carries a depress state
ok - viewer with Live Sync off draws the vanilla commit button
ok - viewer vanilla button is not a toggle

=== Failed apply leaves no stale marker ===
ok - a failed apply leaves no marker behind
ok - retrying a failed apply does not accumulate markers

=== Armed push reaches the Action dependency ===
ok - owned Action dependency committed
ok - owned Action dependency published
ok - common-owned Action dependency published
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

=== Publish rights on COMMON nodes ===
ok - the Host may publish a node it owns
ok - a viewer may not publish, not even a node it owns
ok - the Host may publish a COMMON node
ok - a viewer may not publish a COMMON node
ok - another peer's node is not publishable, not even by the Host
ok - bl_check_common types are publishable by the Host
ok - bl_check_common types are not publishable by a viewer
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
ok - AC-F1-2: Client rights invoke returns CANCELLED
ok - AC-F1-2: Client rights invoke emits a WARNING
ok - AC-F1-2: Client rights execute returns CANCELLED
ok - AC-F1-2: Client rights execute emits a WARNING
ok - AC-F1-2: Client toggle arm returns CANCELLED
ok - AC-F1-2: Client toggle arm emits a WARNING
ok - AC-F1-2: Client explicit routes emit zero porcelain calls
ok - AC-F1-2: Client rights dialog does not open
ok - AC-F1-3: Host commit still commits and force-pushes
ok - AC-F1-3: Host remove still calls porcelain.rm
ok - AC-F1-3: Host rights invoke still opens the dialog
ok - AC-F1-3: Host rights execute still unlocks for COMMON
ok - AC-F1-3: Host rights execute still locks for a named client
ok - AC-F1-3: Host toggle arm still finishes
ok - AC-F1-3: Host toggle arm still commits and force-pushes
ok - AC-F1-3: Host toggle arm still marks the node armed
ok - AC-F1-4: SessionCommit.poll stays True
ok - AC-F1-4: SessionPropertyRemoveOperator.poll stays True
ok - AC-F1-4: SessionPropertyRightOperator.poll stays True
ok - AC-F1-4: SessionToggleLiveSync.poll stays True
ok - AC-F1-6: Client can disarm an armed toggle
ok - AC-F1-6: disarming removes the local armed marker
ok - AC-F1-6: Client disarming publishes nothing and warns nothing
ok - AC-F1-5: Live Sync on draws the same operator for Host and Client
ok - AC-F1-5: Live Sync off draws the same operator for Host and Client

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

166/166 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase1c.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-01\test_fase1c.log

> > blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f1c_1rs8_un4\multi_user\preferences.py:34: SyntaxWarning: invalid
> > escape sequence '\.'
> > En línea: 1 Carácter: 1

- & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
- ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX =
  re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_f1c_1rs8_un4\multi_user\preferences.py:35: SyntaxWarning: invalid escape sequence
  '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
  -9\-]*[A-Za-z0-9])$")
  ERROR:root:Failed to create default cache directory ({e})
  ```

=== AC-F1C-01/08: InteractionRegistry activo (AC-16) y pose legacy ===
ok - AC-F1C-01/AC-16: R1 declara solo pose y object_transform
ok - AC-F1C-01: object_transform activo en 1c
ok - AC-F1C-01: descriptor object_transform apunta a las clases y entity_key object_uuid
ok - AC-F1C-01: schema LIVE_INTERACTION_ENTRIES object_transform active
ok - AC-F1C-08: mensaje legacy de pose sin kind se sigue aceptando (VP-17)
ok - AC-F1C-01: object_transform se acepta
ok - AC-F1C-08: kind desconocido se ignora
ok - AC-F1C-08: canal incorrecto se ignora
ok - AC-F1C-08: acci├│n no declarada se ignora
ok - AC-F1C-01: resolve_adapters_for devuelve las clases existentes

=== AC-F1C-02: HostObjectStreamer start/update/end + multi-objeto ===
ok - AC-F1C-02: streamer entra en INTERACTING
ok - AC-F1C-02: start con kind/object_uuid
ok - AC-F1C-02: update lleva canales de objeto
ok - AC-F1C-02: transform_active cierto durante el drag
ok - AC-F1C-02: end con is_cancelled=False al confirmar
ok - AC-F1C-02: streamer vuelve a IDLE
ok - AC-F1C-02: multi-objeto emite un start por object_uuid
ok - AC-F1C-02: end por objeto; cancelado si no hubo cambio durable

=== AC-F1C-03/VP-19: is_streaming cubre el drag de objeto ===
ok - VP-19: sin stream -> is_streaming False
ok - VP-19: drag de objeto -> is_streaming True (handlers suprime porcelain)
ok - VP-19: drag de pose sigue reportando streaming (sin regresi├│n)
ok - VP-19: reset -> False

=== AC-F1C-04/07: overlay en Action utilizable; cancel restaura; timeline intacto ===
ok - AC-F1C-06: sin Action temporal cuando hay Action utilizable
ok - AC-F1C-07: Action gobernante intacta
ok - AC-F1C-04: keyframe temporal de location al frame del Host con su valor
ok - AC-F1C-07: el timeline del Cliente no se mueve (overlay al frame del Host)
ok - AC-F1C-04: cancel elimina el keyframe temporal (sin hu├®rfano)

=== AC-F1C-04: confirmar sin key real limpia el overlay (permanencia solo por porcelain) ===
ok - AC-F1C-04: confirmar sin keyframe real del Host no deja key permanente
ok - AC-F1C-04: applier vuelve a IDLE

=== AC-F1C-06: sin Action -> Action temporal de objeto + limpieza ===
ok - AC-F1C-06: exactamente un Action temporal de objeto
ok - AC-F1C-06: Action temporal asignado al objeto
ok - AC-F1C-06: keyframe temporal al frame del Host
ok - AC-F1C-06: Action temporal eliminado al terminar
ok - AC-F1C-06: Action previo (None) restaurado

=== AC-F1C-06: Action con slots pero action_slot=None -> NO slots[0] ===
ok - precond: action_slot None
ok - AC-F1C-06: Action temporal creado (no escribe en slots[0])
ok - AC-F1C-06: el Action original no gobernante queda intacto
ok - AC-F1C-06: Action original restaurado
ok - AC-F1C-06: slot original (None) restaurado

=== AC-F1C-02: multi-objeto independiente en el Cliente ===
ok - AC-F1C-02: dos overlays independientes
ok - AC-F1C-02: terminar un objeto no afecta al otro

=== AC-F1C-05: invalidate_overlays descarta sin restaurar (handoff durable) ===
ok - precond: temporal presente
ok - AC-F1C-05: temporal descartado sin restaurar
ok - AC-F1C-05: overlays limpiados, applier IDLE

=== AC-F1C-08: el applier de objeto no toca pose; mensajes sin object_uuid se ignoran ===
ok - AC-F1C-08: mensaje de pose legacy no crea overlay de objeto

=== AC-F1C-05: el Action temporal de objeto nunca se publica ===
ok - AC-F1C-05: Action temporal de objeto ausente del grafo del repositorio

46/46 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase1d.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-01\test_fase1d.log

> > blender.exe : C:\Users\israe\AppData\Local\Temp\mu*f1d_msn3117*\multi_user\preferences.py:34: SyntaxWarning: invalid
> > escape sequence '\.'
> > En línea: 1 Carácter: 1

- & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
- ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX =
  re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_f1d_msn3117_\multi_user\preferences.py:35: SyntaxWarning: invalid escape sequence
  '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
  -9\-]*[A-Za-z0-9])$")
  ERROR:root:Failed to create default cache directory ({e})
  ```

=== AC-F1D-01/04: sin Action -> Action temporal + keyframe, limpieza ===
ok - AC-F1D-01: exactly one temporary Action created
ok - AC-F1D-01: temporary Action assigned to the armature
ok - AC-F1D-01: temporary keyframe at Host frame with Host value
ok - AC-F1D-04: temporary Action removed on end
ok - AC-F1D-04: previous (None) Action restored

=== AC-F1D-02: Action con slots pero action_slot=None -> NO slots[0] ===
ok - precond: action_slot None
ok - AC-F1D-02: temporary Action created (no slots[0] write)
ok - AC-F1D-02: original non-governing Action untouched
ok - AC-F1D-02: original Action restored
ok - AC-F1D-02: original slot (None) restored

=== AC-F1D-03: con Action utilizable -> comportamiento actual ===
ok - AC-F1D-03: no temporary Action when usable
ok - AC-F1D-03: governing Action kept
ok - AC-F1D-03: overlay keyframe in governing slot

=== AC-F1D-07: multi-hueso comparte un Action temporal ===
ok - AC-F1D-07: one shared temporary Action
ok - AC-F1D-07: survives while one user remains
ok - AC-F1D-07: removed when last user ends

=== AC-F1D-04/05: confirmar sin keyframe no persiste el temporal ===
ok - AC-F1D-04: confirmed-without-keyframe still cleans the temporary Action

=== VP-23 C / A-02: confirmar sin keyframe no deja hu├®rfano al cambiar hueso ===
ok - confirm without keyframe cleans the overlay (no retained keyframe)
ok - switching bone leaves no orphan keyframe of the previous bone

=== AC-F1D-06: cleanup / invalidate_overlays descartan el temporal ===
ok - AC-F1D-06: cleanup removes temporary Action
ok - AC-F1D-06: invalidate drops temporary Action

=== AC-F1D-08: el Action temporal nunca se publica ===
ok - AC-F1D-08: temporary Action absent from repository graph

22/22 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase2.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-01\test_fase2.log

> > blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f2_4siumskc\multi_user\preferences.py:34: SyntaxWarning: invalid
> > escape sequence '\.'
> > En línea: 1 Carácter: 1

- & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
- ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX =
  re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_f2_4siumskc\multi_user\preferences.py:35: SyntaxWarning: invalid escape sequence
  '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
  -9\-]*[A-Za-z0-9])$")
  ERROR:root:Failed to create default cache directory ({e})
  C:\Users\israe\AppData\Local\Temp\mu_f2_4siumskc\multi_user\bl_types\bl_material.py:43: SyntaxWarning: invalid escape
  sequence '\['
    NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
  ```

=== AC-F2-01: UUID es la ├║nica identidad (D-39) ===
ok - AC-F2-01: resolve por UUID encuentra el datablock
ok - AC-F2-01: sin fallback de nombre, un UUID distinto no resuelve (D-39)
ok - AC-F2-01: BlObject.resolve es UUID-only
ok - AC-F2-01: BlArmature.resolve es UUID-only

=== AC-F2-02/03/05 + AC-03: Modo A adopta todo, sin duplicados ===
ok - AC-F2-02: informe de adopci├│n (adopted=7)
ok - AC-F2-02: Modo A sin hom├│nimos rechazados
ok - AC-F2-05: UUID del Host estampado en los locales (6)
ok - AC-03: sin duplicados tras apply (before={'objects': 2, 'meshes': 1, 'armatures': 1, 'collections': 1, 'actions': 1}, after={'objects': 2, 'meshes': 1, 'armatures': 1, 'collections': 1, 'actions': 1})
ok - AC-F2-02: Modo A actualiza in situ, 0 creados / 0 renombrados
ok - AC-03: el objeto conserva su malla adoptada (puntero intacto)
ok - AC-F2-03: colecci├│n adoptada, sin Collection.001 (D-39c)
ok - AC-F2-03: Action adoptada, sin Action.001 (D-39c)

=== AC-F2-04: guard estructural O(1) + huella de 32 coords (D-39d) ===
ok - AC-F2-04: huella acotada a 32 coordenadas
ok - AC-F2-04: malla grande muestrea exactamente 32
ok - AC-04: huella tolera ruido < 1e-4
ok - AC-04: huella rechaza diferencia > 1e-4
ok - AC-F2-04: guard O(1) rechaza distinto n┬║ de v├®rtices
ok - AC-F2-04: guard de armadura por nombres de huesos

=== AC-F2-04/07: Modo C hom├│nimos no se fusionan; el remoto cede (D-42) ===
ok - AC-F2-04: hom├│nimo estructuralmente distinto NO adoptado (D-39d)
ok - AC-F2-04: informe cuenta el hom├│nimo rechazado (1)
ok - AC-F2-07/D-42: el local conserva su nombre exacto
ok - AC-F2-07/D-42: el remoto cede a CubeMesh.001
ok - AC-F2-05/D-43: el remoto construido lleva el UUID del Host

=== AC-F2-06: nombre exacto sin normalizar espacios (DD-36) ===
ok - AC-F2-06: 'Eyes ' conserva el espacio final
ok - AC-F2-06: el objeto 'Eyes ' se adopta por nombre exacto
ok - AC-F2-06: no se crea una variante normalizada 'Eyes'

=== AC-02: la adopci├│n no altera los datos del Host ===
ok - AC-02: los datos del Host permanecen intactos tras la adopci├│n
ok - AC-02: el Host nunca se renombra ni re-UUID (INV-2/3)

=== AC-F2-03: flags de colecci├│n preservados (D-39c) ===
ok - AC-F2-03: el dump vuelca hide_viewport
ok - AC-F2-03: el dump vuelca hide_render
ok - AC-F2-03: el dump vuelca hide_select
ok - AC-F2-03: el dump vuelca color_tag
ok - AC-F2-03: load preserva hide_viewport/hide_render
ok - AC-F2-03: load preserva hide_select/color_tag

=== AC-F2-05: ficheros identificados por hash de contenido (D-43) ===
ok - AC-F2-05: mismo contenido -> mismo hash
ok - AC-F2-05: contenido distinto -> hash distinto
ok - AC-F2-05: hash SHA-256 hex de 64 caracteres
ok - AC-F2-05: BlFile.dump incluye el hash de contenido
ok - AC-F2-05: el hash cambia al cambiar el contenido

=== AC-F2-08: orden topol├│gico padres antes que hijos (DD-22) ===
ok - AC-F2-08: el padre precede al hijo en el orden topol├│gico
ok - AC-F2-08: la dependencia (malla) precede al dependiente
ok - AC-F2-08: en la escena real, Parent se aplica antes que Child

=== AC-F2-09: prohibido orphanados (DD-33) ===
ok - AC-F2-09: el orphanado Rig est├í en el grafo del Host (parent de Child)
ok - AC-F2-09: el orphanado Rig no queda creado (DD-33)
ok - AC-F2-09: el objeto vinculado Child s├¡ existe
ok - AC-F2-09: orphaned_objects detecta el no vinculado, no el vinculado

46/46 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase3.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-01\test_fase3.log

> > blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f3_7_ffpypt\multi_user\preferences.py:34: SyntaxWarning: invalid
> > escape sequence '\.'
> > En línea: 1 Carácter: 1

- & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
- ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX =
  re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_f3_7_ffpypt\multi_user\preferences.py:35: SyntaxWarning: invalid escape sequence
  '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
  -9\-]*[A-Za-z0-9])$")
  ERROR:root:Failed to create default cache directory ({e})
  C:\Users\israe\AppData\Local\Temp\mu_f3_7_ffpypt\multi_user\bl_types\bl_material.py:43: SyntaxWarning: invalid escape
  sequence '\['
    NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
  ```

=== AC-F3-01: Hook conserva vertex_indices (DD-19) ===
ok - AC-F3-01: vertex_indices preservados (got [0, 1, 2])

=== AC-F3-02: matrix_inverse en espacio de reposo (DD-19) ===
ok - AC-F3-02: matrix_inverse igual al reposo dumpeado (no pose)
ok - AC-F3-02: ├¡ndices intactos tras re-aserci├│n de matriz

=== AC-F3-03: payload Mirror/Displace/Shrinkwrap/Lattice (DD-19) ===
ok - AC-F3-03: Mirror (mirror_object, eje, merge) preservado
ok - AC-F3-03: Displace (strength, vertex_group) preservado
ok - AC-F3-03: Shrinkwrap target preservado
ok - AC-F3-03: Lattice object preservado

=== AC-F3-04: create y update aplican el mismo dump (DD-20) ===
ok - AC-F3-04: update no sobrescribe matrix_inverse con pose
ok - AC-F3-04: update conserva vertex_indices
ok - AC-F3-04: create y update producen el mismo rest

10/10 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase4.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-01\test_fase4.log

> > blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f4_u0rysmbv\multi_user\preferences.py:34: SyntaxWarning: invalid
> > escape sequence '\.'
> > En línea: 1 Carácter: 1

- & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
- ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX =
  re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_f4_u0rysmbv\multi_user\preferences.py:35: SyntaxWarning: invalid escape sequence
  '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
  -9\-]*[A-Za-z0-9])$")
  ERROR:root:Failed to create default cache directory ({e})
  00:03.062  render           | Video append frame 1
  00:03.062  render           | Video append frame 2
  C:\Users\israe\AppData\Local\Temp\mu_f4_u0rysmbv\multi_user\bl_types\bl_material.py:43: SyntaxWarning: invalid escape
  sequence '\['
    NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
  ```

=== DIAGN├ôSTICO (informativo): Image.pack en este Blender ===
info - GENERATED.pack() -> packed_file=NO
info - GENERATED.pack(data=..) -> packed_file=s├¡

=== AC-F4-01: dump transporta los datos empaquetados inline ===
ok - precond: pack() produjo packed_file en el Host sint├®tico (FILE)
ok - AC-F4-01: payload lleva 'packed' como bytes no vac├¡os
ok - AC-F4-01: name/size presentes en el payload

=== AC-F4-01: load restaura packed sin cach├® ni fichero externo ===
ok - AC-F4-01: el receptor queda empaquetado
ok - AC-F4-01: bytes empaquetados id├®nticos tras el roundtrip
ok - AC-F4-01: size preservado
ok - AC-F4-01: sin referencia a fichero externo (inmune a mover el .blend)
ok - AC-F4-01: colorspace preservado

=== AC-F4-01/05: sin nodo de fichero y Host intacto ===
ok - AC-F4-01: resolve_deps(packed) no declara dependencia (got [])
ok - AC-F4-05: el Host conserva sus datos empaquetados (sin unpack)
ok - AC-F4-05: el Host no ve mutada su ruta

=== AC-F4-02: packed sin filepath original ===
ok - AC-F4-02: viaja inline y sin nodo WindowsPath sin UUID

=== Frontera: imagen externa real sigue como dependencia de fichero ===
ok - Frontera: externa real no lleva 'packed'
ok - Frontera: externa real declara su fichero (got [WindowsPath('C:/Users/israe/AppData/Local/Temp/mu_f4_data_hi2d6ocd/ext_real.png')])

=== Frontera: GENERATED sin pack sigue exportando al cach├® (P4-02) ===
ok - Frontera: generated exporta al cach├® como hoy (got [WindowsPath('C:/Users/israe/AppData/Local/Temp/6460677a198b1872/israe/e6840a9ae0d477ef6dfaff3aca3e666213046164acbb7265e6ebc25a8a9b7e25.png')])

=== AC-F4-05: needs_update(packed) no escribe a disco ===
ok - AC-F4-05: packed no genera fichero en el cach├® al evaluar update

=== AC-F4-01: ruta update repack sobre datablock existente ===
ok - AC-F4-01: load sobre existente reemplaza los datos empaquetados

=== DD-43: source preservado (MOVIE real, FILE, GENERATED->FILE) ===
ok - precond: medio de v├¡deo carga como MOVIE
ok - DD-43: dump transporta source MOVIE
ok - DD-43: receptor conserva MOVIE
ok - DD-43: MOVIE aterriza por hash en el sub├írbol propio
ok - DD-43: MOVIE del receptor decodifica (size > 0)
ok - DD-43: GENERATED viaja como fichero y el receptor queda FILE
ok - DD-43: externa FILE conserva FILE

=== AC-F4-08/DD-44: image_user viaja en el nodo de imagen ===
ok - DD-44: dump_node transporta image_user
ok - DD-44: frame_duration roundtrip
ok - DD-44: frame_start roundtrip
ok - DD-44: frame_offset roundtrip
ok - DD-44: use_cyclic roundtrip
ok - DD-44: use_auto_refresh roundtrip

=== AC-F4-11/DEF-08: el ojo local sobrevive al unlink/re-link ===
ok - DEF-08: unlink de prueba ejecutado (uuid ausente del dump)
ok - DEF-08: tras re-link el ojo local sigue oculto

=== AC-F4-11/DEF-08: exclude local sobrevive al re-link de hija ===
ok - DEF-08: tras re-link de la hija el exclude local se preserva

=== AC-F4-11/DEF-08: unhide local entre oleadas no se revierte ===
ok - DEF-08: el unhide local del usuario entre oleadas se respeta

=== DEF-09: BlCollection.load completo (firma del guard exercised) ===
ok - DEF-09: load de coleccion restaura objetos e hijas sin TypeError
ok - DEF-09: el ojo local sobrevive al load completo de coleccion

36/36 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase4_cache.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-01\test_fase4_cache.log

> > blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f4c_kqcvt6bd\multi_user\preferences.py:34: SyntaxWarning: invalid
> > escape sequence '\.'
> > En línea: 1 Carácter: 1

- & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
- ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX =
  re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_f4c_kqcvt6bd\multi_user\preferences.py:35: SyntaxWarning: invalid escape sequence
  '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
  -9\-]*[A-Za-z0-9])$")
  ERROR:root:Failed to create default cache directory ({e})
  ```

=== AC-F4-03: sub├írbol por peer sin pid ===
ok - AC-F4-03: <hash_endpoint>/<username>/ creado (got C:\Users\israe\AppData\Local\Temp\mu_f4c_data_u2tkyd28\cachebase\6460677a198b1872\tester)
ok - AC-F4-03: dos niveles bajo la base, sin componente pid

=== AC-F4-03: nombre por hash de contenido ===
ok - AC-F4-03: mismo contenido mismo nombre; distinto contenido distinto
ok - AC-F4-03: sha256 hex de 64 + extensi├│n

=== AC-F4-03: escritura at├│mica + registro propio ===
ok - AC-F4-03: bytes finales exactos
ok - AC-F4-03: sin temporales residuales
ok - AC-F4-03: escritura registrada como propia

=== AC-F4-03/D-43: BlFile destino por hash y load at├│mico ===
ok - AC-F4-03: construct/resolve usan <sha256>.<ext> en el sub├írbol propio
ok - Frontera: payload legacy sin hash cae al nombre dentro del sub├írbol
ok - AC-F4-03: BlFile.load escribe at├│mico y registra lo propio

=== AC-F4-04/INV-3: purga solo de lo propio ante peer hom├│nimo ===
ok - AC-F4-04: lo propio se purga al cierre limpio
ok - AC-F4-04/INV-3: el fichero del peer hom├│nimo sobrevive

=== AC-F4-07 v1.1: borrado manual acotado y sin sesi├│n activa ===
ok - AC-F4-07: wm.session_cache_clear usa purge_manual (sin os.walk global)
ok - AC-F4-07 v1.1: clear manual bloqueado con sesi├│n activa

=== AC-F4-07 v1.1/C-lite: clear manual tras reinicio simulado ===
ok - C-lite: par de proceso muerto purgado (fichero + manifiesto + lock)
ok - C-lite/INV-3: par vivo y su fichero respetados
ok - AC-F4-07 v1.2: no reclamado de otro username/endpoint tambien purgado (base local completa)
ok - AC-F4-07 v1.2/INV-3: manifiesto vivo de otro username respetado
ok - C-lite: fichero legacy no reclamado purgado
ok - C-lite: directorios vac├¡os propios limpiados

=== DD-06/DD-27: abandonados se reportan, nunca se borran ===
ok - DD-06: sub├írbol abandonado listado y NO borrado

=== AC-F4-03: imagen externa apunta al destino por hash ===
ok - AC-F4-03: dump de externa real lleva file_hash
ok - AC-F4-03: load de externa apunta a <sha256>.png del sub├írbol propio

=== AC-F4-03: GENERATED exportado con nombre por hash ===
ok - AC-F4-03: generated queda como <sha256>.png propio (got [WindowsPath('C:/Users/israe/AppData/Local/Temp/mu_f4c_data_u2tkyd28/cachebase/6460677a198b1872/tester/e6840a9ae0d477ef6dfaff3aca3e666213046164acbb7265e6ebc25a8a9b7e25.png')])

=== AC-F4-03: ensure_unpacked (font/sound) con nombre por hash ===
ok - AC-F4-03: unpack at├│mico con nombre por hash (got C:\Users\israe\AppData\Local\Temp\mu_f4c_data_u2tkyd28\cachebase\6460677a198b1872\tester\e6840a9ae0d477ef6dfaff3aca3e666213046164acbb7265e6ebc25a8a9b7e25.png)

=== AC-F4-04/07: cableado de cierre limpio y de no-purga al conectar ===
ok - AC-F4-04: on_exit y unregister purgan lo propio (cierre limpio)
ok - AC-F4-07: la ruta de conexi├│n/reconexi├│n NO purga
ok - AC-F4-07 v1.2: al desconectar el par manifiesto+lock sobrevive (keep_manifest)
ok - AC-F4-07 v1.2: unregister reintenta los unlink fallidos

=== AC-F4-07 v1.2: el par vive hasta el cierre del proceso ===
ok - AC-F4-07 v1.2: disconnect purga escrituras pero conserva el par
ok - AC-F4-07 v1.2: unregister cierra y borra el par

=== AC-F4-07 v1.2: reintento de unlink fallido ===
ok - AC-F4-07 v1.2: retry_pending_unlinks borra y descarga el pendiente

=== AC-F4-10/DEF-05: clave del endpoint real, no constante ===
ok - AC-F4-10: con sesion viva la clave sigue al remote (dos endpoints, dos claves)
ok - AC-F4-10: sin sesion la clave usa el preset activo
ok - AC-F4-10: fallback documentado sin preset = host_port
ok - AC-F4-10: el stub de prefs con ip/port sigue siendo valido (arneses)

=== AC-F4-07 v1.3/DEF-07: ficheros sueltos de la raiz y dirs vacios ===
ok - AC-F4-07 v1.3: logs sueltos de la raiz (procesos muertos) purgados
ok - AC-F4-07 v1.3: directorio de endpoint vacio limpiado
ok - AC-F4-07 v1.3: log abierto por proceso vivo conservado y reportado (Windows) / unlink permitido (posix)

39/39 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase4_repro.py 2>&1 | Tee-Object -FilePath docs\logs\fase4b\FASE-4B-P4B-01\test_fase4_repro.log

> > blender.exe : C:\Users\israe\AppData\Local\Temp\mu_f4r_pafns4z2\multi_user\preferences.py:34: SyntaxWarning: invalid
> > escape sequence '\.'
> > En línea: 1 Carácter: 1

- & "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --bac ...
- ```
      + CategoryInfo          : NotSpecified: (C:\Users\israe\...e sequence '\.':String) [], RemoteException
      + FullyQualifiedErrorId : NativeCommandError

    IP_REGEX =
  re.compile("^(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])$")
  C:\Users\israe\AppData\Local\Temp\mu_f4r_pafns4z2\multi_user\preferences.py:35: SyntaxWarning: invalid escape sequence
  '\-'
    HOSTNAME_REGEX = re.compile("^(([a-zA-Z0-9]|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]|[A-Za-z0-9][A-Za-z0
  -9\-]*[A-Za-z0-9])$")
  ERROR:root:Failed to create default cache directory ({e})
  C:\Users\israe\AppData\Local\Temp\mu_f4r_pafns4z2\multi_user\bl_types\bl_material.py:43: SyntaxWarning: invalid escape
  sequence '\['
    NODE_SOCKET_INDEX = re.compile("\[(\d*)\]")
  WARNING:root:Live Sync: image 'CleanExternal.png.002' points to a missing file:
  C:\Users\israe\AppData\Local\Temp\mu_f4r_fix_aq56p6r4\no_existe.png
  ```

=== VP-26 sint├®tico limpio: packed + externa real + GENERATED ===
ok - sint├®tico: packed roundtrip con bytes id├®nticos
ok - sint├®tico: Host packed intacto (datos y ruta)
ok - sint├®tico: externa real con file_hash y dep de fichero
ok - sint├®tico: externa aterriza en <sha256>.png del sub├írbol propio
ok - sint├®tico: GENERATED exporta al sub├írbol propio por hash
ok - sint├®tico: ruta perdida no viaja packed ni declara dep (DD-27)
ok - sint├®tico: sin temporales residuales en la base

=== AC-F4-05: repro real OMITIDO (sin ruta .blend) ===
info - pasa la ruta tras '--' o MU_REPRO_BLEND para medir el .blend real (usa la copia, nunca el original)

7/7 checks passed
RESULT: PASS
Blender 5.2.0 LTS (hash fbe6228777e7 built 2026-07-14 01:35:40)

Blender quit
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2>

PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git status
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
(use "git add <file>..." to include in what will be committed)
docs/logs/fase4b/FASE-4B-P4B-01/test_fase1b.log
docs/logs/fase4b/FASE-4B-P4B-01/test_fase1c.log
docs/logs/fase4b/FASE-4B-P4B-01/test_fase1d.log
docs/logs/fase4b/FASE-4B-P4B-01/test_fase2.log
docs/logs/fase4b/FASE-4B-P4B-01/test_fase4.log
docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_cache.log
docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_repro.log
docs/logs/fase4b/FASE-4B-P4B-01/test_live_sync.log

nothing added to commit but untracked files present (use "git add" to track)
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git add .
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git commit -m "FASE-4B-P4B-01 - logs de los tests"  
[main bf5e778] FASE-4B-P4B-01 - logs de los tests  
 9 files changed, 0 insertions(+), 0 deletions(-)  
 create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase1b.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase1c.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase1d.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase2.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase3.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase4.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_cache.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_fase4_repro.log
create mode 100644 docs/logs/fase4b/FASE-4B-P4B-01/test_live_sync.log
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git push
Enumerating objects: 20, done.
Counting objects: 100% (20/20), done.
Delta compression using up to 8 threads
Compressing objects: 100% (14/14), done.
Writing objects: 100% (15/15), 20.92 KiB | 1.49 MiB/s, done.
Total 15 (delta 5), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (5/5), completed with 3 local objects.
To https://github.com/Devangel-gonzalez/blender-sync.git
f6599d8..bf5e778 main -> main
PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2>
