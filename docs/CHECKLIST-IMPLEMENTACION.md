# Checklist de implementación — True Level: Playblast 1.0.0

**Versión 1.57 · 2026-12-28 · Código de referencia: `a9ac8ef` (tag `r1-fase-1b`; FASE 1b CERRADA) (PKG-01 cerrada; P1B-01/02 en `306fbb8`; P1B-03/04 aplicados con arnés 75/75 PASS; tag funcional `r1-fase-01` = `d62755a`, fase 1 cerrada y verificada) · línea base `r1-base` = `f00d655` · inicio de fase `fase-01-inicio` = `5e05db9` · ADR-ARQUITECTURA-OBJETIVO-001 v1.4 consolidado; D-60 implementada; **FASE 1d CERRADA** = `c52a109`, VP-23 PASS; **FASE 1c CERRADA** = `6349204`, VP-19/VP-20 PASS · **FASE 2 CERRADA** = `9e0232c`, tag `r1-fase-2`, VP-24 PASS (identidad/adopción) · **FASE 3 CERRADA** = `999e593`, tag `r1-fase-3`, VP-25 PASS (DEF-01 corregido) · **FASE 4 CERRADA** = VP-26 PASS con salvedades (19 dic), AC-F4-01…11; producción `af955fc` + cierre `b48e30d` (TDD v4.21 + CIERRE + reporte, pushed), tag `r1-fase-4` = `b48e30d` ejecutado y pusheado (19 dic) · **FASE 4b CERRADA** = VP-27 PASS (19 dic), AC-F4b-01…09 ✅; producción `2bd2592`, tag `r1-fase-4b`; DD-49…52 ✅; P4B-01…04 + erratas 02b/03b/03c · **FASE 5 CERRADA** = VP-28 PASS con salvedades (28 dic 2026), AC-F5-01…09; P5-01…P5-07 y erratas (`25524fa`…`e9c3f4e`), tag `r1-fase-5`)**

---

## 0. Cómo leer este documento

Reúne **todo** lo que está implementado y todo lo que falta, cruzando el SRS v2.7, el TDD v4.28, el mapa de arquitectura, el atlas de UI y el código del repositorio. Cada fila lleva su identificador normativo y la evidencia que la sostiene.

### 0.1 Leyenda de estado

| Marca | Significado |
| --- | --- |
| ✅ **Hecho** | Implementado y verificado en el código |
| 🛡️ **Protegido** | Funciona y **no se toca**. Cambiarlo sería una regresión |
| 🟡 **Parcial** | Implementado, pero incompleto o con defecto conocido |
| ❌ **Falta** | Requerido por R1 y **no implementado** |
| ⛔ **Sin soporte** | F1: se conserva intacto, no se mantiene, sus defectos no se corrigen |
| ⚪ **Aceptado** | Known issue asumido para R1; no se corrige |
| 🔍 **Verificar** | Pendiente de medición o comprobación en Blender, no de decisión |
| 🔵 **PKU** | Posterior a R1 — `Phantom Keyframe Update` |
| 🟣 **FUT** | Posterior a PKU — `Datalink TWS Update` |
| 📄 **Doc** | Trabajo de documentación o proceso, no de código |

### 0.2 De dónde sale cada afirmación

- **Verificado en código**: se cita `archivo:línea` del repositorio en `f00d655`.
- **Registrado en TDD**: se cita la sección. Los hallazgos de §17.J se verificaron contra el código en su momento.
- **Decisión del mantenedor**: se cita el ID `D-xx` / `DD-xx`.

> **Advertencia de alcance.** «Hecho» significa *presente en el código*, no *probado en producción*. Las verificaciones `VP` (§15) son las que convierten «hecho» en «validado». **VP-13 y VP-15 están ejecutadas**; el resto sigue pendiente.

### 0.3 Identificadores locales de este checklist

No todos los identificadores de este documento son normativos. Estos **solo existen aquí**:

| Familia | Ámbito | Nota |
| --- | --- | --- |
| `PR-xx`, `F2-xx`, `F1-xx`, `SE-xx`, `I-xx`, `AP-xx`, `N-xx`, `RB-xx`, `UI-xx`, `PK-xx`, `QA-xx` | Filas de trabajo de este checklist | Cada una cita el ID normativo (`D-xx`, `DD-xx`, `A-xx`…) en su columna de evidencia |
| `VI-01…VI-08` | §8 Visibilidad | Desarrollan **DD-03** en filas comprobables. No existen como IDs en el TDD |
| `KI-10` | §11 | **Ya no es local.** Registrado como fila normativa en **TDD §11** en la v4.5. **Errata de cita corregida en v1.5**: antes decía §14, que es el modelo de amenazas; las filas `KI` viven en §11, «Defectos conocidos aceptados». El flicker de físicas se documenta además en TDD §17.K.8 punto 3 y SRS §3.8 / §9.15 |

**Numeración.** Las familias `AP`, `RB`, `UI`, `PK` y `QA` empiezan en **10** a propósito: los elementos ya protegidos de esas áreas se consolidaron en §2 como `PR-01…PR-18`. No faltan filas 01–09.

**Colisión a tener presente: `A-1` no es `A-01`.** `A-1…A-8` son **acciones de release** (`RELEASE-CHECKLIST.md`, §18 de este documento). `A-01…A-06` son **defectos de auditoría** (TDD §5.1, §23.1 aquí). El cero distingue familias distintas; no son la misma serie.

### 0.4 Corrección de identificador aplicada al construir este documento

`D-42` designaba dos decisiones distintas: la regla de colisión de nombre (TDD §9.2) y la retirada de la purga al conectar (§9.5). **La segunda se ha renombrado a `D-50`** en TDD, atlas y checklist de release. `D-42` queda reservada a la regla de colisión de nombre.

---

## 1. Resumen

Recuento **re-medido fila por fila** sobre este documento el 28 nov 2026, no estimado. Cuenta las filas con identificador de §2–§14, §16–§18 y §20; §15 (`VP`) y los registros históricos de §21–§22 se cuentan aparte.

| Estado | Filas | Qué significa |
| --- | --- | --- |
| ✅ **Hecho** | 118 | Presente en el código y verificado por lectura |
| 🛡️ **Protegido** | 19 | Funciona y no se toca |
| 🟡 **Parcial** | 10 | Mecanismo presente, defecto o cobertura incompleta |
| ❌ **Falta** | **71** | Requerido por R1 y no implementado |
| ⛔ **Sin soporte** | 3 | F1, se conserva intacto |
| ⚪ **Aceptado** | 10 | Known issues y hallazgos asumidos para R1 |
| 🔍 **Verificar** | 3 + **12 `VP` pendientes** de §15 | Mediciones y comprobaciones. **`VP-08`, `VP-10`, `VP-13`, `VP-14`, `VP-15`, `VP-16`, `VP-17`, `VP-19`, `VP-20`, `VP-21`, `VP-23`, `VP-24`, `VP-25`, `VP-26`, `VP-27` y `VP-28` ya ejecutadas**; las otras 12 no |
| 🔵 **PKU** | 7 | Posterior a R1 |
| 🟣 **FUT** | 6 | Posterior a PKU |
| 📄 **Doc** | 11 | Documentación o proceso, no código |
| Registros históricos | 22 | 12 enmiendas (§21) + 10 contradicciones (§22), ya cerradas |
| **Total** | **308** | 258 filas de trabajo + 28 `VP` + 22 históricas. Los mapas de §23 no se cuentan |

**Cobertura comprobada y acotada.** Los **192 identificadores normativos** que están **definidos como fila de tabla** en el SRS v2.7 o el TDD v4.28, dentro de las familias de implementación (`D`, `DD`, `A-0x`, `KI`, `VP`, `P`, `DEF`, `M`, `U`, `E`, `X`, `CT`, `INV`, `H`), aparecen **todos** en este documento. Verificado por búsqueda automática: **0 ausentes**.

La afirmación se limita a esas familias a propósito. Quedan fuera del recuento, porque no son filas de implementación: `AC-xx` (criterios de aceptación), `T-xx` (pruebas), `PV`/`PM`/`VE`/`HI` (verificaciones y hallazgos ya cerrados en el TDD), `R`/`S` (riesgos y seguridad) y `EM`/`C`/`V` (enmiendas y comprobaciones resueltas). Sí están citados donde corresponde, pero no se les abre fila propia.

**Cuatro se añadieron en la consolidación v1.3** por estar definidos en el TDD y no tener fila aquí: **D-01** y **D-40** (§2, principios rectores), **P-03** (§10 RB-24) y **U-02** (citado en RB-17). El paso de 153 a **154** en la v1.4 es **KI-10**, que el TDD v4.5 ya define como fila normativa: la cobertura sigue siendo **0 ausentes**.

### 1.1 Lectura honesta

El producto **ya hace lo que promete en el camino feliz**: el animador anima y el visor lo ve en vivo, con su propio timeline y su propia cámara. Desde la fase 5, además, el Cliente recibe el rig, los pesos y los materiales como están en el Host, y el Host no se frena por tener muchos huesos animados. Son las **137** filas de «hecho» y «protegido» (118 + 19), y es lo que no hay que romper.

Las **71** filas de «falta» se reparten así. El recuento es exacto, solo filas ❌:

| Frente | Filas | Por qué importa |
| --- | --- | --- |
| **Deuda y defectos registrados** (§20) | 22 | Dieciocho se encontraron en la fase 5 y ya tienen fase; los más urgentes antes de publicar son los que impiden hostear o entrar (M-12 y M-20) |
| **Datos y visibilidad** (§7, §8) | 11 | Faltan los interruptores de visibilidad, los borrados y la poda de curvas |
| **Live Sync de pose** (§3) | 8 | Varias armaduras a la vez y keyframes temporales sin rastro |
| **Rendimiento, transporte y robustez** (§10) | 6 | Correcciones puntuales de la fase 9 |
| **Experiencia de conexión** (§5) | 5 | No hay diálogo, y por LAN la escena del revisor se borra sin aviso |
| **Interfaz** (§11) | 5 | Correcciones puntuales |
| **Diagnóstico y pruebas** (§13) | 5 | Fase 13 |
| **Release y empaquetado** (§12, §18) | 7 | Tareas de publicación |
| **Otras** (§14, §25) | 2 | KI-12 y D-59 |


## 2. Lo que ya funciona y está protegido

Verificado en código. **No se modifica.** Cualquier cambio aquí necesita evidencia medida de fallo.

| ID | Elemento | Estado | Evidencia |
| --- | --- | --- | --- |
| PR-01 | El Cliente nunca pausa su timeline: ni `is_animation_playing = False` ni `frame_set()` | 🛡️ Protegido | SRS §3.1, §13.3 |
| PR-02 | Sin `fcurve.mute`; el hueso no se congela ni se desconecta | 🛡️ Protegido | SRS §3.2 |
| PR-03 | Sin Action swapping; no se crea Acción vacía ni se sustituye `animation_data.action` | 🛡️ Protegido | SRS §3.3; `_get_action` es solo lectura, `live_sync.py:1017-1021` |
| PR-04 | Un keyframe temporal por hueso, **actualizado** en lugar de recreado | 🛡️ Protegido | `_set_keyframe`, `live_sync.py:1281-1297` |
| PR-05 | Inserción por `keyframe_points.insert(..., options={'FAST'})` + `fcurve.update()` | 🛡️ Protegido | `live_sync.py:1296`; X-07 satisfecho. **VP-13: coste medido de 0,23 ms por escritura**; P-04 no es el cuello del scrub, pero sigue abierto para multi-hueso y curvas largas |
| PR-06 | Nada de `threading` sobre `bpy.data`: timers y handlers nativos | 🛡️ Protegido | SRS §3.7 |
| PR-07 | Lectura del hueso **evaluado** con `evaluated_get(depsgraph)` | 🛡️ Protegido | `live_sync.py:727-731` |
| PR-08 | Sin commit/push de porcelain durante el arrastre interactivo | 🛡️ Protegido | `handlers.py:170-174`; el gate existe (su defecto es A-01) |
| PR-09 | Cambio de frame a mitad de edición: restaurar el frame anterior y mover el overlay | 🛡️ Protegido | `live_sync.py:1122-1130` |
| PR-10 | Orden `end` → limpiar → aplicar datos del repositorio | 🛡️ Protegido | SRS §6.4, PK-12 |
| PR-11 | El Cliente **sí** puede seleccionar armaduras y huesos | 🛡️ Protegido | SRS §3.8; `timers.py:312-318` |
| PR-12 | Las físicas de terceros se **componen** con el keyframe temporal, no lo sustituyen | 🛡️ Protegido | Aclaración del mantenedor, SRS §3.8 / §9.15 |
| PR-13 | Un Host + N Clientes simultáneos | 🛡️ Protegido | Capacidad heredada, SRS §2.6 |
| PR-14 | Los keyframes llegan al Cliente por porcelain **sin** los toggles de F1 | 🛡️ Protegido | Comportamiento observado como bueno por el mantenedor |
| PR-15 | «snap to user time» se conserva **tal cual** | 🛡️ Protegido | DD-41; elección explícita y reversible del usuario |
| PR-16 | La tabla de peso por datablock es **orientativa**, no un filtro | 🛡️ Protegido | DD-37; el addon no bloquea ningún tipo |
| PR-17 | **Insertar keyframe = intención de conservar. Confirmar R/G/S no compromete** | 🛡️ Protegido | **D-01**, principio rector del mantenedor (TDD §1.4). Gobierna todo el diseño del overlay |
| PR-18 | El overlay de **un solo frame**, en el frame del Host, es el comportamiento deseado | 🛡️ Protegido | **D-40**; satisface SRS §5.5, confirmado por el mantenedor |

---

## 3. F2 · Live Sync de Modo Pose — el núcleo de R1

### 3.1 Transporte y emisión

| ID | Elemento | Estado | Evidencia / qué falta |
| --- | --- | --- | --- |
| F2-01 | Rol decide el transporte: Host → broadcaster, Cliente → receiver | ✅ Hecho | `live_sync.py:1490-1495` |
| F2-02 | Emisión a 60 Hz (`UPDATE_INTERVAL = 1/60`) | 🟡 Parcial | La constante existe (`live_sync.py:61`) pero **la cadencia efectiva no es 60 Hz**. VP-13 midió 8–26 mensajes/s y un techo de **10 apply/s** en el Cliente: el vaciado del socket (P-01, RB-14) y la inanición del Host (P-05, RB-23) lo impiden |
| F2-03 | Latido periódico cuando no hay movimiento (`HEARTBEAT_INTERVAL = 0.1`) | ✅ Hecho | `live_sync.py:104` |
| F2-04 | Rotación como **canales crudos**, no derivada de la matriz (multi-vuelta) | ✅ Hecho | `live_sync.py:748-754`, `_channel_values:1170-1200` |
| F2-05 | `matrix_basis` también enviado como respaldo para builds antiguas | ✅ Hecho | `live_sync.py:781` |
| F2-06 | Detección de movimiento por **payload**, no por matriz (270°→630° cuenta) | ✅ Hecho | `live_sync.py:759-767` |
| F2-07 | Cinco precondiciones de arranque: ARMATURE activo, modo POSE, con uuid, huesos seleccionados, transform modal | ✅ Hecho | `_begin`, `live_sync.py:580-600` |
| F2-08 | `start` por hueso + primer `update` inmediato con `force=True` | ✅ Hecho | `live_sync.py:618-633` |
| F2-09 | Cambio de selección: `end` para los que salen, `start` para los que entran | ✅ Hecho | `_update_selection`, `live_sync.py:635-712` |
| F2-10 | `is_cancelled` por comparación de `matrix_basis` contra la foto inicial | ✅ Hecho | `live_sync.py:656-662` |
| F2-11 | Coalescado de la bandeja: solo el `update` más reciente por hueso; `start`/`end` conservan orden | ✅ Hecho | `_drain_inbox`, `live_sync.py:1546-1570` |
| F2-12 | `pose_live_sync` gatea **ambos** lados | ✅ Hecho | `live_sync.py:1533-1544` |
| F2-13 | **Emisión multi-armadura simultánea** | ❌ Falta | `_active_armature` mira solo `context.active_object`, `live_sync.py:483-490`. Agrupar por propietario. **Sin cambio de protocolo ni de esquema** |
| F2-14 | Detección del cambio de armadura activa a mitad de stream | ❌ Falta | **A-03**: `self.armature_uuid` queda viejo. D-06 revisada |
| F2-15 | El receptor ya indexa por `(armature_uuid, bone_name)` | ✅ Hecho | `live_sync.py:979`; por eso F2-13 no requiere protocolo nuevo |

### 3.2 Overlay del keyframe temporal en el receptor

| ID | Elemento | Estado | Evidencia / qué falta |
| --- | --- | --- | --- |
| F2-20 | Buscar curva, crearla si falta y anotarla en `created_curves` | ✅ Hecho | `_write_pose`, `live_sync.py:1270-1277` |
| F2-21 | Respaldo del estado del canal, una sola vez por canal | ✅ Hecho | `_backup`, `live_sync.py:1299-1315` |
| F2-22 | Cancelación → `_restore` devuelve el canal exactamente a su estado | ✅ Hecho | `live_sync.py:1148-1150`, `1325-1384` |
| F2-23 | Confirmación → **retiene** el temporal y vacía respaldos | 🟡 Parcial | `live_sync.py:1153-1158`. Es el mecanismo de **A-02**; R1 debe restaurar (D-02) |
| F2-24 | Sin Action utilizable → Action temporal + keyframe temporal (D-60) | ✅ Hecho | Implementado en `live_sync.py` (`_ensure_temp_action`/`_release_temp_action`); arnés 22/22 + VP-23 PASS (`c52a109`). Revierte E-09 |
| F2-25 | `invalidate_overlays` descarta **sin** restaurar (el apply reconstruye los slots) | ✅ Hecho | `live_sync.py:1395-1417` |
| F2-26 | `cleanup` restaura y limpia | ✅ Hecho | `live_sync.py:1388-1393` |
| F2-33 | El keyframe temporal **inventado por el overlay** se marca `type = 'BREAKDOWN'` | ❌ Falta | **D-51**. Hoy `live_sync.py:1296` inserta sin tipo → `KEYFRAME` por defecto. Parche: asignar `.type` al punto devuelto, como ya hace `bl_action.py:199`, **antes** del `update()` existente y **solo en la rama de inserción**: el camino rápido (`:1288-1294`) no debe tocar el tipo de un keyframe preexistente. **VP-15 EJECUTADA**: +2,90 µs/inserción = 0,014 % del presupuesto por tick; **aprobada en variante B**. **DIFERIDA, sin fase asignada** (22 nov 2026): su entrada en la fase 1 se intentó y se revirtió el mismo día por coste de diagnóstico —toca `_set_keyframe`, el mecanismo de RG-02/RG-03—. **Precondición dura**: cerrar antes las rutas de publicación del Cliente, porque `update_external_dependencies` puede llevar el azul al Host. Parche y criterios en `ORDEN-FASE-1.md` §8 |
| F2-27 | Escritura en el **slot gobernante**, no en `slots[0]` | ✅ Hecho | **DD-35 / KI-09 cerrada**: sin slot gobernante se crea Action temporal (D-60), nunca `slots[0]`. VP-23 C PASS (`c52a109`) |
| F2-28 | Tolerancia de frame `1e-4` en `_find_point` | ❌ Falta | **D-07 / A-04**: sigue `abs(co.x - frame) < 0.5`, `live_sync.py:905`. Una llave en 10.3 se sobrescribe |
| F2-29 | Constante `PHANTOM_KEYFRAME_MODE = False` como gating de R1 | ❌ Falta | **D-03**: sin coincidencias en el código |
| F2-30 | Registro `_retained` como puente a PKU | ❌ Falta | **D-04**: sin coincidencias en el código |
| F2-31 | R1 sin fantasmas para el usuario | ❌ Falta | **D-02**: depende de F2-23, F2-29, F2-30 |
| F2-32 | La procedencia del overlay sobrevive a las **cuatro** rutas de teardown | ❌ Falta | TDD §10.8: `:1414`, `:1157`, `:1128`, `:1383` |

---

## 4. F1 · Toggle global de commit/push constante

**Decisión del mantenedor: dejar de dar soporte, no retirar.** **Sustituida en la fase 4b (19 dic)**: DD-50 eliminó F1 del producto.

| ID | Elemento | Estado | Evidencia |
| --- | --- | --- | --- |
| F1-01 | Toggle `Live Sync` por datablock (`global_live_sync`, default `False`) | ⛔ Sin soporte | **Eliminado en la fase 4b** (DD-50); la fila se conserva como registro |
| F1-02 | `draw_commit_control` elige toggle F1 o commit vanilla según el flag | ⛔ Sin soporte | **Eliminado en la fase 4b** (DD-50) |
| F1-03 | Avisos de armados continuos y de armados huérfanos | ⛔ Sin soporte | **Eliminado en la fase 4b** (DD-50) |
| F1-04 | Restricción de publicación al Host en `SessionToggleLiveSync` | ✅ Hecho | **D-11**: `SessionToggleLiveSync` se eliminó en la fase 4b (DD-50), y con él esta ruta de publicación |
| F1-05 | Documentación completa de F1 conservada | ✅ Hecho | SRS §4 con banner de fuera de soporte |

> **No confundir con porcelain.** El commit/push/apply del repositorio está **en alcance y es fundamental**. F1 es solo el armado continuo por datablock.

---

## 5. Sesión, conexión e incorporación de escena

| ID | Elemento | Estado | Evidencia / qué falta |
| --- | --- | --- | --- |
| SE-01 | Hostear: `Host` levanta el servidor, `Init` arranca la sesión | ✅ Hecho | `ui.py:305`, `:242` |
| SE-02 | Presets de servidor: alta, baja, edición, refresco de estado | ✅ Hecho | `ui.py:205-222`; `operators.py:1100-1232` |
| SE-03 | Conexión del Cliente por preset | ✅ Hecho | `operators.py:307-360` |
| SE-04 | Lobby, barra de progreso, `Disconnect` | ✅ Hecho | `ui.py:227-257` |
| SE-05 | `init_method` del Host: `current scenes` / `an empty scene` | ✅ Hecho | `preferences.py:239-246` |
| SE-06 | Rango de frames heredado al conectar; después el Cliente lo cambia libremente | ✅ Hecho | `bl_scene.py:509-511`; `handlers.py:319-323`; `porcelain.py:182-203` |
| SE-07 | **Incorporación: default Nueva escena; Combinar oculto en General settings; sin Reemplazar** | ❌ Falta | **D-40a/D-59**. No existe diálogo de conexión; la opción recordada no puede disparar purga |
| SE-08 | `Reemplazar` retirado; no se ofrece purga/reemplazo de escena activa | ⚪ Aceptado | **D-41 RETIRADA** por ADR-001. No se implementa como opción de conexión |
| SE-09 | Reconexión automática: no reejecutar incorporación, adopción ni purga | ❌ Falta | **D-41a** |
| SE-10 | En Nueva escena, excluir objetos ya usados por escenas locales | ❌ Falta | **D-41b** |
| SE-11 | Sin colección de sesión; la jerarquía no se altera | ❌ Falta | **DD-34**. Verificado que no se crea colección, pero la jerarquía remota no se respeta |
| SE-12 | **Retirar la purga automática al conectar** | ❌ Falta | **D-50/D-59**: ninguna contraseña, preset ni ruta de conexión purga contenido local. Auditar `operators.py:345-346` y los demás puntos de `clean_scene()` |
| SE-13 | Política de identidad y adopción visible en el SRS | ✅ Hecho | SRS §2.3 puntos 5-11 |
| SE-14 | `clean_scene()` se invoca en cuatro puntos | 🔍 Verificar | TDD §17.J item 11. **Localizados**: `operators.py:346`, `:412`, `:490`, `:1034` (definición en `utils.py:113`). Hay que auditar los cuatro antes de D-50 |
| SE-15 | Análisis del papel de la contraseña de administrador y de la purga | ✅ Hecho | **DD-38**, TDD §17.K.9. El rol admin solo autoriza expulsar; la purga era un efecto colateral ajeno. Las contraseñas del preset se editan en los diálogos `+` y ✎, no en el sidebar |
| SE-16 | Contraseña por defecto `"admin"` hardcodeada en el preset `localhost` y en el servidor | 📄 Doc | `preferences.py:44`, `replication/server.py`. Riesgo bajo en LAN; registrado para PKU, sin cambio en R1 |

---

## 6. Identidad y adopción

| ID | Elemento | Estado | Evidencia / qué falta |
| --- | --- | --- | --- |
| I-01 | El UUID es la única identidad; el nombre nunca decide | ✅ Hecho | **D-39**. P2-01 · test_fase2 28/28 + regresiones 166/114/46/22 (Blender 5.2.0 LTS): resolve UUID-only (objeto/armadura) + adopción estampa UUID del Host (AC-F2-01) |
| I-02 | Pase de adopción único con informe («X adoptados, Y creados, Z renombrados») | ✅ Hecho | **D-39b**. P2-01 · test_fase2 28/28 + regresiones 166/114/46/22 (Blender 5.2.0 LTS): run_adoption único al conectar + informe (AC-F2-02/03) |
| I-03 | Colecciones y Actions por la misma ruta de adopción que los Objetos | ✅ Hecho | **D-39c**. P2-01 ruta genérica ✓ + P2-02 flags preservados (hide_viewport/render/select, color_tag). P2-02 · test_fase2 39/39 + regresiones 166/114/46/22 (Blender 5.2.0 LTS) (AC-F2-03) |
| I-04 | Guard estructural O(1) (nº vértices, nombres de huesos) + huella de contenido | ✅ Hecho | **D-39d**. P2-01 · test_fase2 28/28 + regresiones 166/114/46/22 (Blender 5.2.0 LTS): guard O(1) + huella 32 coords, homónimos no fusionados (AC-F2-05/06) |
| I-05 | Estampado de UUID obligatorio tras la adopción | ✅ Hecho | **D-43**. P2-01 · test_fase2 28/28 + regresiones 166/114/46/22 (Blender 5.2.0 LTS): UUID del Host estampado tras adopción/construcción (AC-F2-09) |
| I-06 | Dependencias de fichero identificadas por hash de contenido | ✅ Hecho | **D-43**. P2-02: file_content_hash (SHA-256) en el wheel + BlFile.dump con hash de contenido. P2-02 · test_fase2 39/39 + regresiones 166/114/46/22 (Blender 5.2.0 LTS) (AC-F2-05) |
| I-07 | Resolución por nombre **exacto**, sin normalizar espacios | ✅ Hecho | **DD-36**. P2-01 · test_fase2 28/28 + regresiones 166/114/46/22 (Blender 5.2.0 LTS): 'Eyes ' conserva el espacio, sin variante normalizada (AC-F2-07) |
| I-08 | En colisión de nombre cede el remoto (`.001`); nunca se renombra lo local | ✅ Hecho | **D-42**. P2-01 · test_fase2 28/28 + regresiones 166/114/46/22 (Blender 5.2.0 LTS): remoto cede a CubeMesh.001, local/Host intactos (AC-F2-08) |
| I-09 | Orden topológico: padres antes que hijos | ✅ Hecho | **DD-22**. `adoption.topological_order` (DFS post-order) + `initialize_session` Step 1 en orden topológico; AC-F2-08 scripted PASS 3/3 (P2-03, Blender 5.2.0) |
| I-10 | Prohibida la creación de objetos orphanados | ✅ Hecho | **DD-33**. `adoption.orphaned_objects` (bl_rna + master collections) + guard en initialize_session; AC-F2-09 scripted PASS 4/4 (P2-03b, Blender 5.2.0) |
| I-11 | Se rechaza el flujo «hostear, guardar, copiar después» como prescripción | ✅ Hecho | **D-39e**, decisión de alcance |
| I-12 | Mallas escaladas/desplazadas al construir la escena del Cliente | ✅ Hecho | **DEF-01 corregido** (DD-19/DD-20, P3-01…03b; VP-25 PASS numérico A/B). DEF-02 cubierto en fase 2. Consecuencia visible de I-01 resuelta |

---

## 7. Aplicación de datos y fidelidad del payload

| ID | Elemento | Estado | Evidencia / qué falta |
| --- | --- | --- | --- |
| AP-10 | Aplicación por identidad, nunca por posición | ❌ Falta | **D-44** |
| AP-11 | No suprimir contenido que el dump no describe | 🟡 Parcial | **D-44**: la poda de curvas es **incondicional** hoy, `bl_action.py:477-483` |
| AP-12 | Borrados propagados **solo** por señal explícita | 🟡 Parcial | **D-44**: el comando `Delete` existe (`objects.py:152`) pero no está cableado a la detección de borrados del Host |
| AP-13 | Resolución de la tensión poda ↔ D-44 | ❌ Falta | **X-01**, cuestión bloqueante ya resuelta en diseño |
| AP-14 | No podar curvas inventadas mientras el temporal siga vivo | ❌ Falta | **X-01**, SRS §7.10 |
| AP-15 | Aplicación idempotente por comparación de contenido en los loaders | 🟡 Parcial | **DD-14** en P5-04 (`d9d00e4`): objetos, armaduras, mallas, materiales y Actions reescriben solo lo que difiere (`bl_types/unchanged.py`). Faltan luces, cámaras, curvas, lattices, altavoces, sondas de luz, volúmenes, colecciones y escenas (fase 9) |
| AP-16 | Unificación de las rutas create/update: ambas aplican el dump | ✅ Hecho | **DD-20** en la fase 3 (`999e593`, VP-25). La fila no se había actualizado |
| AP-17 | Payload completo de modificadores (`vertex_indices`, `matrix_inverse`, …) | ✅ Hecho | **DD-19** en la fase 3 (`999e593`, VP-25). La fila no se había actualizado. Pendiente aparte: entradas de Geometry Nodes en Blender 5.2 (§20, M-12) |
| AP-18 | Orden de pesos por vértice transportado y reproducido | ✅ Hecho | **DD-28** en P5-03 (`77f19fa`), en mallas y lattices |
| AP-19 | Imágenes empaquetadas transportadas como datos empaquetados | ✅ Hecho | **DD-13 implementado (P4-01…01c)**: dump `packed` inline por UUID de `Image`, load `pack(data,data_len)` sin caché ni ruta externa, `resolve_deps` packed=[] sin save/unpack; scripted **17/17** (Blender 5.2, 29 nov). VP-26 PASS (19 dic): packed correctas en el Cliente, Host intacto ⇒ DEF-03 cerrado |
| DD-44 | `image_user` de nodos de imagen transportado y restaurado | ✅ Hecho | **P4-05d MEDIDO 29 nov**: 6/6 checks de roundtrip (6200/1/5961/✓/✓) + confirmación interactiva del mantenedor («los valores de los nodos sí se transmiten») |
| DEF-05 | Clave de caché derivada del endpoint real | ✅ Hecho | **P4-05d MEDIDO 29 nov**: 4/4 checks de clave con prefs sin ip/port (remote/preset/host_port/stub); AC-F4-10; VP-26 PASS: hash del Cliente `2a40238ff860041b` ≠ constante buggy `19e89348f2a9d5f3`; dos endpoints scripted 4/4 |
| DEF-07 | Clear manual cubre la raíz de la base (logs) y dirs vacíos; mensaje con conservados | ✅ Hecho | **P4-05d MEDIDO 29 nov**: 3/3 checks (logs de raíz purgados, dir vacío limpiado, log vivo conservado y reportado en Windows) |
| DEF-09 | **Grave:** el Cliente conecta sin TypeError en el apply del snapshot (firma del guard de colecciones) | ✅ Hecho | **P4-05d MEDIDO 29 nov**: mantenedor confirma «ya se puede conectar»; `test_fase2` 46/46 (ejercita BlCollection.load); sin TypeError en consola ni logs |
| DEF-08 | El estado local por vista (ojo/exclude) sobrevive al unlink/re-link de colecciones | ✅ Hecho | **P4-05e MEDIDO 29 nov**: 4/4 entre oleadas (ojo, exclude, unhide) + load completo con ojo preservado (`fase4/evidencia/P4-05e-consola.txt`); no replica visibilidad (KI-12 fase 7); VP-26 PASS: ojo local del Cliente preservado tras update (19 dic) |
| DEF-06 | Clear manual sin sesión = toda la base local, locks vivos respetados | ✅ Hecho | **P4-05d MEDIDO 29 nov**: C-lite v1.2/v1.3 scripted + confirmación visual del mantenedor («el botón de borrar caché a primera vista ya parece funcionar») |
| AP-20 | Invalidar la caché de shaders tras el apply (`update_tag` + redraw) | ❌ Falta | **DD-05**: sin `update_tag`/`tag_redraw` en los loaders de objeto/escena/material |
| AP-21 | Corrección del linkado de colecciones en Modo B | ❌ Falta | **DD-08** |
| AP-22 | La jerarquía de colecciones se reconstruye **un solo nivel** | ❌ Falta | TDD §17.J item 8, con `TODO` explícito |
| AP-23 | Cobertura de orden y flags de modificadores y transforms delta | ✅ Hecho | **DD-09**, verificación ya realizada |
| AP-24 | `nodes.active` del árbol de shaders | ✅ Hecho | **DD-42** en P5-02 (`9ee04a7`), junto con el nodo cuya textura muestra Solid. La nota anterior («ya preservado») era falsa |
| AP-25 | `rotation_mode` en el overlay | ✅ Hecho | **DD-07 / D-07 antigua** retirada: descartada por VE-04 |
| AP-26 | Rest pose / roll / B-Bone | ✅ Hecho | **DD-15** reclasificada: no eran campos perdidos |
| AP-27 | Payload type-specific de constraints | ✅ Hecho | **DD-17** en la fase 5: pila de constraints de hueso (P5-01b/c/d), `targets` de Armature y Action de Action (P5-01f), rutas de animación conservadas (P5-01g). 29 tipos comprobados en sesión fresca |
| AP-28 | Mojibake UTF-8 en nombres | ✅ Hecho | **DD-21** descartada: artefacto de consola |

---

## 8. Visibilidad y restricciones

| ID | Elemento | Estado | Evidencia / qué falta |
| --- | --- | --- | --- |
| VI-01 | Serializar y restaurar **los 10** interruptores de restricción/visibilidad | ❌ Falta | **DD-03**. `Object`, `Collection`, `LayerCollection` |
| VI-02 | `hide_render` transportado | ✅ Hecho | `bl_object.py:823`, único presente en el filtro |
| VI-03 | `hide_select` transportado | ❌ Falta | **DD-03**. Ausente del `include_filter` |
| VI-04 | Visibilidad de huesos en la **DATA** de la armadura, no en la pose | ❌ Falta | **DD-03**. Es un bug confirmado por el mantenedor |
| VI-05 | `LayerCollection` (no `ViewLayerCollection`) y los `RESTRICT_*` del outliner | ❌ Falta | **DD-03**, EM-02 |
| VI-06 | **Regla de precedencia** entre restricción del Host y selecionabilidad por propiedad | ❌ Falta | **U-05**: `timers.py:312-318` reescribe `hide_select` cada 0,1 s. **Restricción vinculante para DD-03** |
| VI-07 | No forzar `hide_select` por propiedad o solo-lectura | 🟡 Parcial | SRS §7.11. Hoy el comportamiento es correcto con nodos `COMMON`, y deja de serlo si alguien se apropia del nodo |
| VI-08 | El ojo del outliner (`H`) es por View Layer | 🔍 Verificar | **VP-05**: decide si se añade una undécima propiedad |

---

## 9. Permisos e INV-1

| ID | Elemento | Estado | Evidencia / qué falta |
| --- | --- | --- | --- |
| N-01 | INV-1…INV-5 adoptadas como propiedades normativas | ✅ Hecho | **DD-01** |
| N-02 | Puerta por rol `can_publish()` en el handler automático | ✅ Hecho | `handlers.py:127-160`, llamada en `:257-258` |
| N-03 | El Cliente no tiene broadcaster: no puede emitir por el canal live | ✅ Hecho | `live_sync.py:1490-1495` |
| N-04 | `_get_action` de solo lectura: el overlay no crea Actions | ✅ Hecho | `live_sync.py:1017-1021` |
| N-05 | **Auditar y cerrar TODAS las rutas de publicación del Cliente** | ✅ Hecho | **DD-02**. **Fase 1 aplicada y verificada el 25 nov 2026** en `0a0e511`: arnés `164/166` (base `129/131`, mismos 2 fallos preexistentes del overlay) y dos peers AC-F1-7…11 + RG-01…06 + P11 + control Host, todos PASS |
| N-06 | `update_external_dependencies()` fuera de todo guard | ✅ Hecho | **P7**: llamada guarded por `if host_peer:`. DEF-03 cerrado en la ruta del Cliente. AC-F1-11 PASS |
| N-07 | Rama de escena sin puerta por rol | ✅ Hecho | **P6**: bloque `add`/`commit`/`push` dentro de `if host_peer:`. AC-F1-10 PASS |
| N-08 | Guarda de rol en el **commit explícito** | ✅ Hecho | **D-49 / U-03**: `SessionCommit.execute`, `operators.py:812-816`, llama a `push(force=True)` sin pasar por `can_publish`. Guarda en `execute`. **P4 aplicado**; AC-F1-2/3 PASS |
| N-09 | Guarda de rol en ✖ `datablock_ignore` | ✅ Hecho | **D-49b**: `SessionPropertyRemoveOperator.execute`; `porcelain.rm` envía `Delete` del nodo y su subárbol; el servidor lo reemite a todos. **P2 aplicado** en `execute`; AC-F1-8 PASS |
| N-10 | Guarda de rol en 🔓 `datablock_owner_set` | ✅ Hecho | **D-49b reconciliada al TDD**: `SessionPropertyRightOperator.invoke`, antes de `invoke_props_dialog`, y `.execute` como blindaje; `porcelain.lock/unlock` cambia el propietario en todos los peers. El Cliente recibe aviso y el diálogo no se abre. **P3 aplicado** en `invoke` y `execute`; AC-F1-9 PASS |
| N-11 | Timer de anotación: `commit`/`push` sin puerta por rol | ✅ Hecho | **DD-02 / P8**, fase 1: `timers.py:252-266`. Cerrar la publicación no declara las anotaciones como flujo soportado de R1. **P8 aplicado** |
| N-12 | Ayudante único `_host_may_publish()` | ✅ Hecho | **D-49 / D-49b**, especificación consolidada en TDD §17.L.6/§17.L.8: envuelve `can_publish(...)` y emite aviso. **P0/P1 aplicados**: `from .handlers import can_publish, on_scene_update`. AC-F1-1 PASS |
| N-13 | El rol admin solo autoriza expulsar; no concede derechos de replicación | ✅ Hecho | `porcelain.py:380`, `repository.py:167` |
| N-14 | Prohibición explícita en el SRS de publicar por botones manuales | ✅ Hecho | SRS §7.12 — el requisito ya existía; falta implementarlo |

---

## 10. Rendimiento, transporte y robustez

| ID | Elemento | Estado | Evidencia / qué falta |
| --- | --- | --- | --- |
| RB-10 | Gate de publicación tras confirmar transformación | ✅ Hecho | **A-01 / D-28a**: P5-06 (`c1581c9`) consulta los operadores en curso, no el historial |
| RB-11 | La publicación de lo confirmado no depende de otro operador | 🟡 Parcial | **D-28a**, SRS §6.6: el Host publica al soltar desde P5-06, comprobado con ratón. Falta comprobar auto-key (fase 9b) |
| RB-12 | Transporte muerto no reiniciado (`.is_alive()`) | ❌ Falta | **A-05 / D-08**: sin coincidencias de `is_alive()`; solo `_thread is not None`, `live_sync.py:1504` |
| RB-13 | Backoff de 5 s ante puerto ocupado | ❌ Falta | **A-06 / D-09**: no existe; `RECONNECT_INTERVAL` es otra cosa |
| RB-14 | Vaciado del socket a ~100 Hz (`settimeout(0.01)`) | ❌ Falta · **prioridad alta** | **D-10**: el listener usa `settimeout(0.1)`, `live_sync.py:270`. **VP-13 midió el techo: 10 apply/s, 0 excepciones en 258 s.** Causa dominante del retardo del keyframe temporal (TDD §5.2.1) |
| RB-15 | Eliminar `ContinuousActionPushTimer` y `_last_hashes` | ❌ Falta | **D-12**: presentes en `timers.py:441`, `:447` |
| RB-16 | Sustituir `bpy.data.window_managers["WinMan"]` por `bpy.context.window_manager` | ❌ Falta | **D-13**: **5 sitios**, no 4 — `live_sync.py:121`, `:1595`, `timers.py:296`, `operators.py:320`, **`operators.py:386`**. Recuento reverificado por búsqueda exhaustiva |
| RB-17 | `Apply delay` de fábrica `1` → `0` | ❌ Falta | **D-48 / U-02**: `preferences.py:263-267`. Con `1` el receptor aplica una vez por segundo. El mantenedor ya lo tiene en `0.00`, que es la configuración con la que verificó el comportamiento |
| RB-18 | Filtro por tipo que retiene ediciones de `Object` durante el stream | ✅ Hecho | **H-04 / VP-10** en P5-07 (`e9c3f4e`): los cambios se publican en reposo aunque haya algo seleccionado |
| RB-19 | `push_animation_dependencies` condicionada a `is_live` | ✅ Hecho | **KI-08 / VP-08**: la condición `is_live` se eliminó en la fase 4b; los keyframes llegan siempre |
| RB-20 | Carreras de cierre de receiver, resurrección de overlay, desconexión por excepción | 🟣 FUT | **D-33**, diferido |
| RB-21 | `sanitize_deps_graph`: el test `node is None` es inalcanzable | 📄 Doc | **P9 excluido de fase 1** (25 nov 2026). TDD §17.J item 9, deuda registrada; candidato futuro con criterio propio |
| RB-22 | `on_scene_update` se registra dinámicamente, no en `handlers.register()` | ✅ Hecho | TDD §17.J item 5, comportamiento verificado |
| RB-23 | Inanición del hilo principal del Host durante el scrub | 🟡 Parcial | **P-05** atribuido con VP-14: al hacer scrub con algo seleccionado, `_update` hace que Blender calcule la escena dos veces. Cuesta 0,006 s por fotograma en la escena de referencia y 0,047 s con una malla subdividida. Corrección en la fase 9 |
| RB-24 | Log INFO por lote y por tick | ⚪ Aceptado | **P-03 / D-24**: registros de ~600 KB. Se conserva el nivel INFO por decisión explícita |

---

## 11. Interfaz de usuario

| ID | Elemento | Estado | Evidencia / qué falta |
| --- | --- | --- | --- |
| UI-10 | Atlas de UI derivado del código | ✅ Hecho | `MAPA-UI_v1.0.md`, 674 L |
| UI-11 | Paneles, presets, lista de usuarios, presencia, overlays | ✅ Hecho | `ui.py` completo, inventariado en el atlas |
| UI-12 | `sync_active_camera` de fábrica `True` → `False` | ❌ Falta | **DD-39** (no `D-39`, que es identidad por UUID): cambiar el `default` **y el getter**, `preferences.py:153`, `:167-170`. Verificado: ambos siguen en `True` |
| UI-13 | «snap to user» se autodesactiva al navegar | ❌ Falta | **DD-40**: hoy solo se sale con `Esc`/clic derecho. Fricción real al orbitar |
| UI-14 | «snap to user time» tal cual | 🛡️ Protegido | **DD-41** |
| UI-15 | Paréntesis ausentes en dos `poll` | ❌ Falta | **U-06**: `ui.py:269-274`, `:317-322`. Hosting y General Settings se ven en el primer arranque |
| UI-16 | «Clear cache (0 PB)» | ❌ Falta | **U-07**: `utils.py:199-204`, el formateador cae en la última unidad |
| UI-17 | `filter_owned` activado + nodos `COMMON` ⇒ lista «Empty» | ✅ Hecho | **U-04**: `filter_owned` se eliminó en la fase 4b (DD-52) |
| UI-18 | Nombres de flag de snap cruzados | 📄 Doc | **M-11**: la UI es coherente, no es defecto funcional |
| UI-19 | `is_node_readonly` / `is_selectable` con sentido invertido | 📄 Doc | **U-05**: doble inversión que se cancela. El comportamiento es correcto |
| UI-20 | Nomenclatura heredada `MULTIUSER_*` y orden cruzado de casillas | 📄 Doc | **U-09** |
| UI-21 | Traducción parcial de la interfaz por el catálogo de Blender | 📄 Doc | **U-08**: afecta al manual, no es defecto |
| UI-22 | Migración de la ruta de caché al cambiar el id del paquete | ❌ Falta | **U-01 derivado**: preferencia guardada apunta a `...\multi_user\cache`. **Sin cambio en R1**, pendiente de decidir |
| UI-24 | Ausencias verificadas en la UI: sin diálogo de combinación, sin UI de fantasmas, sin rama «soy Host», sin salida del snap salvo `Esc`/clic derecho | ✅ Hecho | **U-10 del atlas**, inventario de lo que falta. El control de rango propio no hace falta: se cambia con Blender vanilla |
| UI-23 | La instalación del mantenedor es anterior al renombrado | 📄 Doc | **U-01**: el código del repo es vigente; reinstalar antes de probar |

---

## 12. Empaquetado, identidad y licencia

| ID | Elemento | Estado | Evidencia |
| --- | --- | --- | --- |
| PK-10 | Nombre `True Level: Playblast`, id `true_level_playblast` **en el manifiesto** | ✅ Hecho | **D-18**; `blender_manifest.toml:2-3`. **Acotado al manifiesto**: el nombre visible en la UI no está renombrado, ver PK-29 |
| PK-11 | Versión `1.0.0` | ✅ Hecho | **D-19**; `blender_manifest.toml:4` |
| PK-12 | Maintainer `Soilent` | ✅ Hecho | **D-20**; manifiesto |
| PK-13 | Tagline propio | ✅ Hecho | «Zero-render live playblast. Animate while it plays.» |
| PK-14 | `LICENSE` GPL-3.0 completo con aviso propio y upstream | ✅ Hecho | **D-21**; 35 770 B, ambos copyright |
| PK-15 | Rango de versiones de Blender sin modificar (min 4.5.0), validación en 5.2.0 LTS y 5.2.2 | ✅ Hecho | **D-35**. Mínimo decidido el 28 dic 2026: **5.2.3 LTS**; se aplica en la fase 5b |
| PK-16 | Exclusión de build de vendorizados, documentación y reportes | 🟡 Parcial | **D-25**: `*.md`, `*.MD`, `*.txt`, `replication/`, `deepdiff/`, `orderly_set/` excluidos. **Falta `docs/`** |
| PK-17 | Reportes de sesión fuera de la release | ✅ Hecho | **D-22**, excluidos por `*.txt` |
| PK-18 | `README2.MD` y `test.MD` sin valor normativo y excluidos | ✅ Hecho | **D-23** |
| PK-19 | Nivel de log INFO conservado | ✅ Hecho | **D-24** |
| PK-20 | Vendorizados de uso exclusivo del entorno de desarrollo | ✅ Hecho | **D-27** |
| PK-21 | Eliminar `net.py` de la fuente del wheel y corregir `__version__` a `0.10.3` | ❌ Falta | **D-26**: `replication/net.py` **presente** |
| PK-22 | Base de caché `extension_path_user` conservada | ✅ Hecho | **DD-06**; `preferences.py:49-53` |
| PK-23 | Purga de caché por propietario, sin compartir entre peers | ✅ Hecho | **DD-06 implementado (P4-02)**: subárbol por peer sin pid, hash, atómica, registro+`purge_own`, clear manual acotado, conectar/reconectar no purga; scripted **20/20** (29 nov). VP-26 PASS: clear con peer vivo `purged 0 (3 kept)`, subárbol ajeno intacto |
| PK-24 | Renombrado a `SRS.md` y retirada de `README.MD` | ✅ Hecho | DEC-17a. **Verificado en el remoto `27b812b`**: la raíz tiene 15 archivos, `README.MD` ausente y `README.md` presente |
| PK-25 | README de GitHub bilingüe con huecos de medios | ✅ Hecho | `README.md`, `README.es.md`, `docs/media/README.md` |
| PK-26 | Manual de usuario real | ❌ Falta | **D-45**: se emite cuando la release esté completa |
| PK-27 | Commits separados por área de responsabilidad | 📄 Doc | **D-36**, proceso |
| PK-28 | El TDD incorpora código ilustrativo y funcional | ✅ Hecho | **D-37** |
| PK-29 | Nombre del producto en la **interfaz**, no solo en el manifiesto | ❌ Falta | **D-18**, cobertura incompleta. El literal `"Multi-user"` sigue en **cuatro sitios**: `ui.py:141` (cabecera `f"Multi-user - v{get_version()}"`), `ui.py:756` y `operators.py:913` (`bl_label`), `operators.py:1283` (`"Multi-user's doc"`). La versión **sí** es correcta: `get_version()` lee el manifiesto (`utils.py:157-166`), fuente única. Al instalar HEAD la cabecera dice **«Multi-user - v1.0.0»**. **U-01 explicaba el `v0.8.2` como instalación desactualizada — correcto — pero no cubría el literal del nombre.** Hallazgo del 20 nov 2026. **Entra en R1, fase 12** (decisión del mantenedor, 20 nov 2026): cae bajo **D-18**, que ya está en esa fase. No adelanta trabajo ni abre fase nueva |

---

## 13. Diagnóstico, cobertura y pruebas

| ID | Elemento | Estado | Evidencia / qué falta |
| --- | --- | --- | --- |
| QA-10 | Operador de diagnóstico con comparación Host↔Cliente y JSON por categorías | ❌ Falta | **DD-24**: no existe; solo comentarios con la palabra «diagnostic» |
| QA-11 | Registro de cobertura del serializador por tipo, con lista de no cubiertas | ❌ Falta | **DD-25** |
| QA-12 | Detección e informe de archivos dañados por versiones anteriores + reparación | ❌ Falta | **DD-27** |
| QA-13 | Extensión del arnés de tests para los fixes de R1 (regresiones T-xx) | ❌ Falta | **D-34**, TDD §15.3 |
| QA-14 | Matriz {Modo A, B, C} × {ligera, pesada, real} + determinismo por N conexiones + homónimos | ❌ Falta | **D-46** |
| QA-15 | Arnés de tests existente | ✅ Hecho | carpeta `tests/`, excluida de la build |

---

## 14. Known issues aceptados para R1

| ID | Elemento | Estado | Nota |
| --- | --- | --- | --- |
| KI-01 | Flicker breve al confirmar, keyear y deseleccionar en rápida sucesión | ⚪ Aceptado | **D-05**. Coste de restaurar en `end` antes del push real |
| KI-02 | Publicación demorada con auto-key o ediciones de panel | 🟡 Parcial | Corregido el bloqueo al soltar en P5-06 (RB-10). Falta comprobar auto-key en la fase 9b (RB-11) |
| KI-03 | Sesión sin contraseña: canal live sin autenticación | ⚪ Aceptado | **D-16**, fricción nula en LAN |
| KI-04 | Un cliente lento puede bloquear la emisión hasta 1 s | ⚪ Aceptado | TDD P-02 |
| KI-05 | Transmisión en claro en LAN | ⚪ Aceptado | TDD S-02 |
| KI-06 | Carreras de cierre, resurrección de overlay, desconexión por excepción | ⚪ Aceptado | TDD R-01…R-03, diferido por D-33 |
| KI-07 | Operación por internet no soportada ni validada | ⚪ Aceptado | **DD-10** |
| KI-08 | Con toggles desarmados el Action puede no publicarse al confirmar | ✅ Hecho | **Cerrado con VP-08**: sin toggles desde la fase 4b, los keyframes insertados, movidos y borrados llegan |
| KI-09 | Action con slots pero `action_slot=None`: escritura en `slots[0]` no gobernante | ✅ Hecho | **Cerrada por D-60** (`c52a109`): sin contenedor utilizable → Action temporal; VP-23 C PASS, sin escritura en `slots[0]` ni huérfanos |
| KI-10 | Flicker con físicas en el mismo hueso que se transforma | ⚪ Aceptado | Comportamiento de vanilla, ocurre sin el addon. **Normativo desde TDD v4.5**, fila `KI-10` de **§11**. El hecho se documenta además en TDD §17.K.8 punto 3 y SRS §3.8 / §9.15. Físicas y keyframes **se componen**; esto no excluye la capacidad |
| KI-12 | Objeto oculto con ojo (`hide_set`) se desoculta en el Cliente al aplicar el update del Host | ❌ Falta | Visibilidad por vista no replicada (schema `legacy_phase7`); **fase 7** (DD-03); H10 unlink/re-link recrea el Base. Errata: el análisis lo llamó KI-04, número ya ocupado |
| KI-11 | Sesión mixta 4.5 ↔ 5.x: el `load` de escena escribe `Scene.grease_pencil`, renombrada en 5.0 | ⚪ Aceptado | **TDD §11, fila `KI-11`.** El dump está acotado por versión (`bl_scene.py:569`, `:587`), el load no (`:441-443`). Con ambos peers en 5.2 la rama es inalcanzable. Latente, no observado; se asume en R1 |

---

## 15. Verificaciones pendientes

**VP-13, VP-15, VP-16, VP-17 y VP-21 ejecutadas**; el resto pendiente. Son comprobaciones contra Blender, no decisiones.

| ID | Qué se comprueba | Qué decide |
| --- | --- | --- |
| VP-01 | Propiedades de visibilidad de `Bone` frente a `EditBone` en 4.5 y 5.2; visibilidad de bone collections | Forma del bloque de visibilidad de DD-03 |
| VP-02 | Que la visibilidad de armadura aplicada fuera de modo EDIT persiste tras el apply | Si hay que reordenar el load |
| VP-03 | `bpy.utils.extension_path_user` en el mínimo 4.5.0, incluido el camino de `ValueError` | Validez de la base de caché de DD-06 |
| VP-04 | Que ampliar el `include_filter` basta para que el valor llegue y se escriba | Premisa del trabajo mínimo de DD-03 |
| VP-05 | Que el ojo del outliner (`H`) es por View Layer y se lee con `hide_get()`/`hide_set()` | Si se añade una undécima propiedad |
| VP-06 | Que `PoseBone.id_data` devuelve el **Object**, no el `Armature` | Corrección de `_resolve_armature` |
| VP-07 | Que `selected_pose_bones` abarca huesos de varias armaduras en Modo Pose multi-objeto | Forma del agrupamiento del emisor (F2-13) |
| VP-08 | ✅ **EJECUTADA** (28 dic, con P5-05: llega siempre) · Con todos los toggles desarmados, si el Action en estado `UP` llega al Cliente | **KI-08** |
| VP-09 | Si las físicas del Host escriben en los canales animables y viajan en el stream | Posible doble composición en el Cliente |
| VP-10 | ✅ **EJECUTADA** (28 dic: unos 0,5 s por publicación en el Host, rig de 704 huesos; resuelto en P5-07) · Coste real de publicar un `Object` durante el stream, rig de ~500 huesos | **H-04**. Sin resultado no se toca nada |
| VP-11 | Asimetría de purga: LAN borra, `localhost` no | **D-50** |
| VP-12 | Instalación limpia: el Cliente aplica en el mismo tick con `Apply delay = 0` | **D-48** |
| **VP-13** | ✅ **EJECUTADA** · cadencia real del canal durante el scrub (7 fases, 7 pares, 258 s) | **P-01 confirmada** como causa dominante; **P-05 confirmada** como secundaria; **P-04 descartada** para el caso medido. `INFORME-VP13.md`, TDD §5.2.1 |
| VP-15 | Coste y efecto en la curva de asignar el tipo de keyframe en el overlay | ✅ **EJECUTADA** (22 nov 2026). **D-51**. Cliente con scrub en el Host, 53,7 s. **+2,90 µs por inserción** = **17,6 µs/tick sobre 121,7 ms (0,014 %)**. Control negativo (rama `fast`) en +0,21 µs. ~~430 inserciones/s~~ → **55,5/s medidas**: P-01 fija el ritmo del Cliente. **Variante C no corrida** (sonda omitida). **DECIDIDO**: umbral revisado a términos absolutos y **D-51 aprobada en variante B**, pero **DIFERIDA**: su entrada en la fase 1 se intentó y se revirtió el 22 nov. Material en `ORDEN-FASE-1.md` §8. `INFORME-VP15.md` |
| VP-14 | ✅ **EJECUTADA** (28 dic: es el acceso al grafo evaluado) · Medición por línea dentro de `HostPoseStreamer._update` | **P-05**. El candidato es el acceso al grafo evaluado (`:727-728`), sin verificar. Sin resultado no se toca el emisor |
| VP-16 | ✅ **EJECUTADA** · servidor rechaza mutación compartida de viewer forjado (**25/25 PASS**, log real `a6021dd`) | D-53, TDD AC-15 |
| VP-17 | ✅ **EJECUTADA** · paridad del adapter de pose contra `r1-fase-01` (9+9 mensajes, `VP17-PARITY: OK`, arnés 113/113; `7b677f0`). Carve-out D-60 para el caso sin Action utilizable | D-55, TDD AC-17 |
| VP-18 | Schema DD-03 round-trip por capa | D-54, AC-06 |
| VP-19 | ✅ **EJECUTADA** · `object_transform` sin porcelain continuo: contadores=0 durante G/R/S (dos peers, `6349204`) | D-57, TDD AC-18 |
| VP-20 | ✅ **EJECUTADA** · `object_transform` multi-objeto y reversibilidad: A cancel / B confirm / C deselect PASS (dos peers, `6349204`) | D-57, TDD AC-18 |
| VP-21 | ✅ **EJECUTADA** · presence/playhead no invasivo (arnés 88/88: frame 7 inmóvil ante 42/99, snap explícito sigue y se cancela; `arnes-p1b05.log`) | D-58, TDD AC-19 |
| VP-22 | Incorporación no destructiva | D-59, TDD AC-20 |
| VP-23 | ✅ **EJECUTADA** · D-60 dos peers: A/B/C PASS con P1D-04 (`c52a109`); arneses 22/22·166/166·113/113 | D-60, TDD AC-21 |
| VP-24 | Adopción/identidad dos peers (Modos A/B/C): pase de adopción único con informe, sin `.001` ni orphanados, Host intacto — **✅ EJECUTADA (PASS transferencia/identidad/orden/sin `.001`/Host intacto; alcance aclarado: reemplazo de lo local aceptado, adopción/merge = opción avanzada/fase 10)** | D-39…D-42, TDD AC-03 |
| VP-25 | DEF-01 dos peers con `.blend` real Horse/Lilia: payload de modificadores + create/update unificados; sin escalado/deformación anómala; Host intacto — **✅ EJECUTADA (PASS numérico Modos A/B: escala XZ sin 5.5/10, curva no degenerada, Host intacto; 28 nov)** | DD-19/DD-20, TDD §6.1 |
| VP-26 | DEF-03 dos peers con `.blend` real + caso sintético limpio: packed inline por UUID de `Image`, caché por peer (hash/atómica/purga propia), Host intacto — **✅ EJECUTADA (PASS con salvedades, 19 dic: packed/texturas correctas, vídeo+image_user, conexión sin TypeError, ojo local preservado, caché por peer con clave real, clear con/sin sesión y con peer vivo correctos; salvedades DD-42 fase 5 / KI-12 fase 7; reporte `VP-26-REPORTE-P4-05e.md`)** | DD-13/DD-06, TDD §6.3 |
| VP-27 | Limpieza heritage dos peers (DD-49…52): hostear/unir sin admin password; icono de estatus del host por `authoritative` (FAKE_USER_ON) + Init/kick host-only; commit one-shot funciona; F2 (stream/overlay/handoff D-60) verde; Cliente selecciona/mueve local; ✖ con aviso en Cliente y no ejecuta; lista completa filtrable por nombre; sin botones muertos; Host intacto — **✅ EJECUTADA (PASS 5 bloques dos peers, `2bd2592`; `VP-27-4B-04.md`)** | DD-49/DD-50/DD-51/DD-52, ORDEN-FASE-4b AC-F4b-01…09 |
| VP-28 | Fase 5 dos peers (DD-14/28/42/47/48) con `.blend` real cervitauro + rig 13 + escena sintetica: PRE-02 sin deform (pata der==izq) + flags/IK coinciden; DD-42 Solid correcto; DD-28/14 pesos estables tras N reconexiones (Modo A/B); PRE-01 CPU Host plana escalando huesos con keys + keys en tiempo real; preservacion F2/presencia/revert-apply/seleccion local/ownership — **PASS con salvedades (28 dic 2026)** | DD-14/DD-28/DD-42/DD-47/DD-48, ORDEN-FASE-5 AC-F5-01…09 |

---

## 16. PKU · Phantom Keyframe Update — fuera de R1

| ID | Elemento | Estado |
| --- | --- | --- |
| D-28b | Auto-keying como capacidad declarada con soporte y verificación | 🔵 PKU |
| D-29 | Persistencia de fantasmas del Host por **ID Properties** serializadas con el `.blend`; carrier fuera del payload replicado | 🔵 PKU |
| D-30 | Cliente efímero: los fantasmas desaparecen al desconectar; reaparecen al reconectar solo con el toggle del Host activo | 🔵 PKU |
| D-31 | Replay al conectar por handshake gateado por el toggle del Host | 🔵 PKU |
| D-32 | Preguntas de diseño de ID Properties guardadas | 🔵 PKU |
| PKU-UI | Toggle `Phantom Keyframe Mode` activable; botones borrar/confirmar → Dope Sheet del Host | 🔵 PKU |
| PKU-02 | Control fino de la generación de fantasmas; herramienta consolidada, no un bug | 🔵 PKU |

---

## 17. FUT · Datalink TWS Update — posterior a PKU

| ID | Elemento | Estado |
| --- | --- | --- |
| DD-10 | Internet descartado para R1; LAN y misma máquina únicamente | 🟣 FUT |
| DD-11 | Multiplexado del canal live en la conexión de replicación (elimina el segundo puerto) | 🟣 FUT |
| D-15 | Relay/rendezvous propio con código de sesión, sin cuentas ni configuración | 🟣 FUT |
| D-33 | Carreras de receiver, `_ended` y endurecimiento de `Timer.main` | 🟣 FUT |
| D-38 | VPN de terceros descartada como requisito | ✅ Decidido |
| — | Nombre propuesto `Datalink TWS Update`; la analogía de War Thunder es del mantenedor | 📄 Doc |

---

## 18. Release

| ID | Elemento | Estado | Cuándo |
| --- | --- | --- | --- |
| A-1 | Añadir `"docs/"` a `paths_exclude_pattern` | ❌ Falta | **Antes** de la release |
| B-1 | Limpiar la raíz del repo: 4 reportes `.txt`, `README2.MD`, `test.MD`, `Discrepancias.md`, `Arquitectura.md`, `DesicionesDeDiseno.md` | ✅ Hecho | Verificado en `27b812b`: raíz con 15 archivos, todos legítimos |
| B-2 | Borrar `README.MD` **antes** de añadir `README.md` (colisión en Windows/macOS) | ✅ Hecho | DEC-17a, ejecutado por el mantenedor. Verificado en `27b812b` |
| B-3 | Retirar el aviso de borrado de escena del README cuando D-40a/D-50 estén | ❌ Falta | El día de la release |
| B-4 | Comprobar la tabla de opciones del README contra los defaults reales | ❌ Falta | El día de la release |
| B-5 | Rellenar los 5 huecos de medios + banner opcional | ❌ Falta | Antes de publicar |
| B-6 | Verificar identidad y licencia en el paquete construido | 🔍 Verificar | El día de la release |
| — | **La release no está declarada.** El mantenedor avisará explícitamente | 📄 Doc | — |

Detalle en `RELEASE-CHECKLIST.md`, que además contiene **A-2…A-8** (implementaciones previas a la release, diario de desarrollo y visibilidad) y la sección **U**. Aquí solo se replica `A-1` por ser la única acción de empaquetado pendiente.

> **`A-1` ≠ `A-01`.** Ver §0.3: la serie sin cero son acciones de release; la serie con cero son defectos de auditoría (§23.1).

---

## 19. Orden de implementación

> **Autorizado: solo la fase 1** (20 nov 2026) — DD-02, D-49, D-49b, D-11. **Cierre previo (25 nov 2026): P11 aprobado, P9 excluido, D-49b reconciliada al TDD (`invoke` + `can_publish`). FASE 1 EJECUTADA Y VERIFICADA el 25 nov 2026 en `0a0e511` con P1–P8 + P11: arnés y dos peers en verde, sin regresión.** El resto de las fases **no está aprobado**; se decide al cerrar la fase 1. La reordenación de `P-01` sigue sin aprobar. Orden de trabajo: `ORDEN-FASE-1.md`.

Fases del TDD **§10.10** (no §12, que es el diseño de PKU). El orden no es arbitrario: cada una desenmascara o habilita la siguiente.

> **Divergencia con el TDD: CERRADA en v4.5.** Esta tabla era más completa que §10.10 del TDD v4.4. El TDD **v4.23 ya incorpora** **D-49/D-49b y D-11** en la fase 1, **D-42** en la 2, la precedencia de **U-05** en la 7, **D-48** en la 9 y **D-50** en la 10. **Verificado por comparación automática de las 18 fases (1–13 más 1b/1c/1d/4b/9b): 0 diferencias** en la colocación de decisiones, expandiendo la notación abreviada `D-39b/c/d` y `D-41a/b`. **VI-01…VI-08 siguen siendo filas locales de este checklist**: desarrollan DD-03 en comprobaciones y no existen como IDs en el TDD, así que su presencia aquí no es una divergencia.
>
> **Sin resolver, y es lo único que queda:** `P-01` (RB-14) sigue en la **fase 9** en ambos documentos, cuando VP-13 midió que es la **causa dominante** del retardo del keyframe temporal y se corrige con una línea. El TDD v4.23 lo registra como **decisión de orden pendiente** en la nota de §10.10. Adelantar el lote barato sigue **sin aprobar**: lo decide el mantenedor.

| Fase | Contenido | IDs |
| --- | --- | --- |
| 1 | Cierre de todas las rutas de publicación del Cliente — **CERRADA el 25 nov 2026** | DD-02, D-49, D-49b, D-11 |
| 1b | Puerta única, enforcement servidor, schema/registry mínimo, contrato de adapters, pose parity, presence/playhead no invasivo — **CERRADA: diffs P1B-01…07 aplicados, evidencia completa (VP-16/17/21, localhost/LAN, RG-01…11), tag `r1-fase-1b` = `a9ac8ef` confirmado** | D-52, D-53, D-54, D-55, D-58 |
| 1d | Action temporal de pose sin Action utilizable (D-60), regla de slot gobernante, VP-23 — **CERRADA (VP-23 PASS, `c52a109`)** | D-60 |
| 1c | Adapter live `object_transform` — **CERRADA (VP-19/VP-20 PASS, `6349204`; ORDEN-FASE-1C v1.1)** | D-57 |
| 2 | Identidad, adopción, orden, orphanados, nombres exactos, colisión de nombre — **CERRADA** = `9e0232c`, tag `r1-fase-2` (ORDEN-FASE-2 v1.9; AC-03/AC-02/AC-04). **P2-01+P2-02+P2-03+03b scripted PASS 46/46** (I-01…10 ✅) + **VP-24 interactiva PASS** (transferencia, alcance aclarado). Auditoría de conformidad `CIERRE-FASE-2.md`: CONFORME al plan y a SRS/TDD/ADR; preservación de lo local diferida a fase 10 (aprobada). I-12 (DEF-01 visual) defecto conocido fuera del gate | D-39, D-39b/c/d, D-43, DD-22, DD-33, DD-36, D-42 |
| 3 | Payload de modificadores y unificación create/update — **CERRADA** = `999e593`, tag `r1-fase-3` (ORDEN-FASE-3 v2.1; AC-F3-01…06 + VP-25 PASS numérico A/B; repro rig real 6/6; test_fase3 10/10; I-12 ✅; TDD v4.14 = `29704e8`) | DD-19, DD-20 |
| 4 | Imágenes empaquetadas y caché — **CERRADA** (VP-26 PASS con salvedades 19 dic; AC-F4-01…11 ✅; producción `af955fc` + cierre `b48e30d`, tag `r1-fase-4` = `b48e30d`; ORDEN-FASE-4 v2.1; `CIERRE-FASE-4.md` v1.1) | DD-13, DD-06, DD-44 |
| 4b | Limpieza de features heredadas (admin password, Live Sync F1, rights/COMMON/lock-unlock, filter_owned); ownership implícito=Host — **CERRADA** = `2bd2592`, tag `r1-fase-4b`, VP-27 PASS (19 dic; AC-F4b-01…09 ✅; P4B-01…04 + erratas 02b/03b/03c; ORDEN-FASE-4b v1.1) | DD-49, DD-50, DD-51, DD-52 |
| 5 | Idempotencia por contenido, orden de pesos, nodo activo del árbol de sombreado, gate de commit por firma (PRE-01), schema BONE_DATA mínimo (PRE-02) y constraints de hueso (DD-17, desde la fase 7) — **CERRADA** (VP-28 PASS con salvedades (28 dic 2026), tag `r1-fase-5`; P5-01 y erratas b…g, P5-02, P5-03, P5-04, P5-05, P5-05b, P5-06, P5-07 = `e9c3f4e`) | DD-14, DD-28, DD-42, DD-47, DD-48, DD-17 |
| 5b | Blender mínimo 5.2.3 LTS (PK-15), Geometry Nodes con entradas expuestas (M-12), grupos de nodos anidados (M-20), objetos emparentados a un hueso (M-21) y texturas externas en Windows (M-28). Empieza con el tag `fase-5b-inicio` | D-35 |
| 6 | Propagación explícita de borrados + OBS-F1-09 (robustez apply/presencia ante borrado local) | D-44 |
| 7 | Flags/visibilidad (incl. KI-12, desocultado en update), linkado, invalidación de shaders. Incluye colecciones y colores de hueso (DD-03) y M-13, M-14, M-15, M-17, M-19, M-22 y M-29 (§20) | DD-03, DD-08, DD-05, VI-06 |
| 8 | Eliminación de fantasmas y poda acotada + OBS-F1-05 (crash FCurve; fix como apertura) + objeto sin animación que no vuelve a su sitio al deseleccionar | D-02, D-03, D-04, X-01 |
| 9 | Correcciones puntuales + resto de DD-14 (AP-15), segundo cálculo de la escena durante el scrub (RB-23), M-16 y M-26 (§20) | D-06…D-13, D-48 |
| **9b** | **Gate de publicación** — debe ir **después** de la 8 | D-28a |
| 10 | Incorporación de escena no destructiva | D-40a, D-41, D-41a/b, DD-34, D-50, D-59 |
| 11 | Handshake | D-14, D-16, D-17 |
| 12 | Empaquetado | D-18…D-26 |
| 13 | Diagnóstico, cobertura, reparación, pruebas + M-18, M-23 y M-27 (§20) | DD-24, DD-25, DD-27, D-46, D-34 |

> **Después de la fase 5b**: arrastre de keyframes del Dope Sheet en vivo, como fase corta propia (decisión del mantenedor, 28 dic 2026). Empieza por el retraso del Cliente (M-24) y las asas alteradas (M-25). Se añadirá su fila cuando se aprueben sus criterios y las enmiendas de ADR, TDD y SRS.
>
> **Por qué 9b va después de 8.** Es la eliminación de fantasmas la que desenmascara A-01: mientras el temporal se retenía, enmascaraba el bloqueo de publicación. Arreglar el gate antes haría imposible verificar el arreglo de los fantasmas.

---

## 20. Deuda de mantenimiento registrada

Hallazgos del mapa de arquitectura. No son requisitos de R1 por sí mismos; los que tienen fix asignado aparecen también en su sección funcional.

| ID | Hallazgo | Estado | Sección / fix |
| --- | --- | --- | --- |
| M-01 | Coexistencia de `net.py` y `net/`; el paquete sombrea al módulo, en repo y wheel | ❌ Falta | §12 PK-21 · D-26 |
| M-02 | Los vendorizados duplican los wheels; el runtime resuelve al wheel | ✅ Hecho | §12 PK-20 · D-27, uso exclusivo de desarrollo |
| M-03 | Wheel `0.10.3` con `__version__ = "0.10.2"` | ❌ Falta | §12 PK-21 · D-26 |
| M-04 | `ContinuousActionPushTimer` no registrado; si se activara, commit y force-push de todos los Actions cada 0,4 s | ❌ Falta | §10 RB-15 · D-12 |
| M-05 | `SessionToggleLiveSync` elude `can_publish` | ✅ Hecho | §4 F1-04 · D-11: el operador se eliminó en la fase 4b |
| M-06 | Acceso literal `"WinMan"` en **cinco** sitios | ❌ Falta | §10 RB-16 · D-13. Recuento corregido: faltaba `operators.py:386` |
| M-07 | Manipulación de `sys.path` en `server.py:30` y `ttl.py:28-29` | 📄 Doc | Deuda del vendorizado, sin fix en R1 |
| M-08 | Identidad del manifiesto heredada y ausencia de `LICENSE` | ✅ Hecho | §12 PK-10…PK-14 · D-18…D-21, ya resuelto |
| M-09 | Higiene del repositorio: reportes de sesión, documentación duplicada | ✅ Hecho | §18 B-1. Raíz limpia en `27b812b` (15 archivos). `docs/logs/` se conserva deliberadamente: el mantenedor aceptó que el repo de ingeniería sea público |
| M-10 | Colisión de puerto con dos sesiones en la misma máquina (5555/5556) | 🟣 FUT | §17 · DD-11, multiplexado del canal live |
| M-11 | Nombres de flag de snap cruzados (`time_snap_running` en el operador de vista) | 📄 Doc | §11 UI-18 · la UI es coherente, no es defecto funcional |
| M-12 | Geometry Nodes con entradas expuestas en Blender 5.2 o posterior: el Host no puede hostear. Basta un objeto con Shade Auto Smooth. **Lo más urgente antes de publicar** | ❌ Falta | Encontrado en la fase 5. **Fase 5b** |
| M-13 | Propiedades personalizadas de objeto y tiras NLA no viajan | ❌ Falta | Encontrado en la fase 5. **Fase 7** |
| M-14 | Un rig no carga si su armadura la comparte un objeto que no está en ninguna escena | ❌ Falta | Encontrado en la fase 5. **Fase 7** |
| M-15 | Rigs enlazados desde otro archivo: error en la primera carga y pose distinta | ❌ Falta | Encontrado en la fase 5. **Fase 7** |
| M-16 | Con miles de objetos, leer una armadura en el Host cuesta segundos (`get_datablock_users`, 5,6 s con 3000) | ❌ Falta | Encontrado en la fase 5. **Fase 9** |
| M-17 | Surface Deform y Corrective Smooth llegan sin vincular al Cliente | ❌ Falta | Encontrado en la fase 5. **Fase 7** |
| M-18 | Blender 5.3: el primer envío de un objeto con cuerpo rígido falla y el segundo funciona | ❌ Falta | Encontrado en la fase 5. **Fase 13** |
| M-19 | Un hueso borrado o renombrado en el Host se queda en el Cliente: la carga de la armadura no retira huesos | ❌ Falta | Encontrado en la fase 5. **Fase 7** |
| M-20 | Un grupo de nodos usado en un material y también dentro de otro de sus grupos: el Cliente no puede entrar en la sesión | ❌ Falta | Encontrado en la fase 5. **Fase 5b** |
| M-21 | Un objeto emparentado a un hueso llega emparentado al armature entero y no sigue al hueso. También los emparentados a vértice | ❌ Falta | Encontrado en la fase 5. **Fase 5b** |
| M-22 | Los materiales asignados al objeto, y no a la malla, no llegan | ❌ Falta | Encontrado en la fase 5. **Fase 7** |
| M-23 | Un solo bloque que falla al leerse o al cargarse impide hostear o entrar | ❌ Falta | Encontrado en la fase 5. **Fase 13** |
| M-24 | Con muchos huesos seleccionados y el Cliente reproduciendo, el Cliente se retrasa y baja a unos 3 fotogramas por segundo (cola de 76 645 mensajes con 238 huesos) | ❌ Falta | Encontrado en la fase 5. **Fase del Dope Sheet en vivo** |
| M-25 | Un keyframe temporal deja más cortas las asas de los keyframes vecinos en el Cliente, hasta que se recarga la Action o se reconecta | ❌ Falta | Encontrado en la fase 5. **Fase del Dope Sheet en vivo** |
| M-26 | Un Cliente que se reconecta antes de unos 5 s es rechazado («client already logged in»); con reintentar entra | ❌ Falta | Encontrado en la fase 5. **Fase 9** |
| M-27 | Avisos de Python por secuencias de escape en `bl_material.py` y `preferences.py`, y un mensaje de error sin su causa en `preferences.py` | ❌ Falta | Encontrado en la fase 5. **Fase 13** |
| M-28 | En Windows, una textura externa guardada junto al `.blend` o en una carpeta contigua llega sin mostrarse: el Cliente recibe el fichero, pero lo busca sin su extensión. Se evita empaquetándola | ❌ Falta | Encontrado en la fase 5. **Fase 5b** |
| M-29 | Las texturas UDIM externas no viajan: no se envía ninguno de sus ficheros | ❌ Falta | Encontrado en la fase 5. **Fase 7** |

---

## 21. Enmiendas al SRS absorbidas

Correcciones de la auditoría ya incorporadas al SRS vigente (**v2.1.1**) y al TDD. Se listan para que ninguna quede sin traza.

| ID | Qué decía el SRS v1 | Resolución | Estado |
| --- | --- | --- | --- |
| E-01 | §2.1 describe solo el modo copia | Los tres modos están soportados y deben operar correctamente | ✅ Absorbida |
| E-02 | `RESOLVING` especificado y no implementado | El código define y usa `IDLE`/`INTERACTING`/`RESOLVING`; hecho verificado | ✅ Absorbida |
| E-03 | El motor se sitúa en `libs/replication/live_sync.py` | Ruta real corregida; registrado en `Discrepancias.md` | ✅ Absorbida |
| E-04 | Ante fallo, «crear otra copia y reconectarse» | Fricción incompatible con §1.4; rechazada por D-39e | ✅ Absorbida |
| E-05 | Denominación «True Level: Reviewer» | Sustituida por D-18 | ✅ Absorbida |
| E-06 | §5.7 especifica transporte de `matrix_basis` | Los canales crudos se **añaden**, no sustituyen; preservación multi-vuelta | ✅ Absorbida |
| E-07 | Transporte original ZMQ | Ya sustituido por TCP; hecho verificado | ✅ Absorbida |
| E-08 | «Hueso editado» en singular | El código abre stream sobre `selected_pose_bones` completo; multi-hueso es el caso normal | ✅ Absorbida |
| E-09 | «Crear una Acción» para el Cliente sin animación | Contradice SRS-3.3 y §7.4; el fallback directo ya está implementado | ✅ Absorbida |
| E-10 | Liberar los respaldos inmediatamente tras confirmar o cancelar | Requiere PKU; acotado a fantasmas bajo el toggle | 🔵 PKU |
| E-11 | `start` al inicio del transform y `end` en la confirmación | El stream se abre por **selección** y `end` se emite por **deselección**; divergencia deliberada | ✅ Absorbida |
| E-12 | §5.4 retener el temporal vs §6.4 limpiar en `end` | Resuelta a favor de §6.4; el flicker resultante es KI-01 | ✅ Absorbida |

---

## 22. Contradicciones de las decisiones, resueltas

Las diez contradicciones detectadas en las 21 respuestas del mantenedor, con su cierre. Detalle completo en `Contradicciones_decisiones.md`.

| ID | Contradicción | Cierre | Estado |
| --- | --- | --- | --- |
| CT-01 | «R1 sin fantasmas» vs «el temporal permanece hasta que decida» | **No era contradicción**: retención **acotada por selección**. Al deseleccionar, R1 restaura | ✅ Cerrada |
| CT-02 | Retirar F1 desconecta la publicación del Action | **«Más que retirar, dejar de darle soporte»**: código y UI intactos | ✅ Cerrada |
| CT-03 | Multi-armadura estaba en FUT | **Entra en R1**; arreglo solo del emisor, sin cambio de protocolo | ✅ Cerrada |
| CT-04 | «Se limpian al deseleccionar si no hubo keyframe» | Criterio real invertido: `is_cancelled` compara matrices, no la existencia de keyframe | ✅ Corregida |
| CT-05 | «En el Cliente se crea un Action» | Falso: `_get_action` es de solo lectura; el overlay no crea Actions | ✅ Corregida |
| CT-06 | ¿Quién crea las curvas? | El overlay del receptor, explícitamente; requerido por §3.6 FAST | ✅ Aclarada |
| CT-07 | Propiedad mal atribuida y omisión en la enumeración | Son 3 propiedades de Object, no 4; corregido en DD-03 | ✅ Corregida |
| CT-08 | DEC-13 no respondía a la pregunta | Tras reexplicar: **orientativa**, sin filtro de peso (DD-37) | ✅ Cerrada |
| CT-09 | La opción «c» de DEC-21 no estaba ofertada | Válida como decisión nueva | ✅ Aceptada |
| CT-10 | Retirar F1 invalida §4 del SRS y §0.3 del TDD | Reescritos con el banner de fuera de soporte | ✅ Cerrada |

**Errores propios retractados durante el trabajo**, registrados para que no se reintroduzcan:

| Error | Corrección |
| --- | --- |
| «Los fantasmas son huérfanos permanentes» | Se podan al siguiente apply del mismo Action. **Sobreviven el keyframe y la curva**, no solo la curva |
| «El texto de War Thunder es ajeno al usuario» | La analogía es **del mantenedor** (EM-01) |
| «Ninguna UI expone las contraseñas del preset» | Sí se exponen, en los diálogos `+` y ✎ de `operators.py` |
| «El botón peligroso es 🔓» | Es **✖**: un clic, sin diálogo, corta la replicación del nodo y su subárbol para todos |
| «El Cliente no puede cambiar su rango de frames» | Lo hereda al conectar y **después es suyo** |
| «Ocultar el campo de admin en el panel del Cliente» | Tal campo **no existe** en el flujo de conexión; la UI ya es correcta |
| «`is_node_readonly` está invertido, es un bug» | Doble inversión que **se cancela**; el comportamiento es correcto |
| Colisión de ID `D-42` | La decisión de purga se renombró a **D-50** |
| «El orden de correcciones de R1 no está escrito en ningún archivo» | **Falso.** Está en el TDD **§10.10** y en **§19** de este checklist. Lo que faltaba era colocar cuatro decisiones recientes en el TDD, no el orden entero |
| «D-48, D-49/D-49b y D-50 no están en ninguna fase» | Cierto **solo** para el TDD §10.10. **§19 de este checklist sí las coloca** (fases 1, 9 y 10). Afirmarlo sin comprobar este documento fue un error |
| «`sync_active_camera` es D-39» | Es **DD-39**. `D-39` es la identidad por UUID. El error estaba en UI-12 y en A-2 del checklist de release; ambos corregidos |
| «El manifiesto declaraba probada la 5.2.2» | El manifiesto **no declara versión probada**; solo `blender_version_min = "4.5.0"`. Rectificado también en `INFORME-VP13.md` §9 |
| «Los sitios con acceso literal a `WinMan` son cuatro» | Son **cinco**: faltaba `operators.py:386`. Corregido en RB-16, M-06 y el mapa de arquitectura |

---

## 23. Índice de trazabilidad

Todos los identificadores normativos y dónde encontrarlos en este documento.

| Familia | IDs | Sección |
| --- | --- | --- |
| Protegidos | PR-01…PR-18 | §2 |
| F2 | F2-01…F2-32 | §3 |
| F1 | F1-01…F1-05 | §4 |
| Sesión | SE-01…SE-16 | §5 |
| Identidad | I-01…I-12 | §6 |
| Aplicación | AP-10…AP-28 | §7 |
| Visibilidad | VI-01…VI-08 | §8 |
| Permisos | N-01…N-14 | §9 |
| Robustez | RB-10…RB-22 | §10 |
| UI | UI-10…UI-24 | §11 |
| Empaquetado | PK-10…PK-28 | §12 |
| Pruebas | QA-10…QA-15 | §13 |
| Known issues | KI-01…KI-12, todos normativos | §11 |
| Verificaciones | VP-01…VP-14 (VP-13 ejecutada) | §15 |
| Rendimiento | P-01…P-05 (P-05 solo en TDD §5.2 hasta ahora) | §10 RB-14, RB-23, RB-24 |
| IDs locales | VI-01…VI-08 (KI-10 dejó de ser local en TDD v4.5) | §0.3, §8 |
| PKU | D-28b, D-29…D-32 | §16 |
| Futuro | DD-10, DD-11, D-15, D-33, D-38 | §17 |
| Release | A-1, B-1…B-6 (A-2…A-8 en `RELEASE-CHECKLIST.md`) | §18 |
| Defectos de auditoría | A-01…A-06 | §3, §10 (mapeados abajo) |
| Defectos de datos | DEF-01, DEF-02, DEF-03, DEF-05, DEF-06 | §6 I-12, §9 N-06 |
| Hallazgos de UI | U-01…U-10 del atlas | §11 |
| Hallazgos de flujo | H-01…H-04 | §5 SE-12, §10 RB-18/RB-19, §8 |
| Enmiendas | E-01…E-12 | §21; absorbidas en TDD §2.6 y §17.K.4 |
| Erratas del TDD | 4 pendientes de reconciliar | §24 |

### 23.1 Mapa de los defectos de auditoría

| Defecto | Descripción | Dónde está en esta checklist | Fix |
| --- | --- | --- | --- |
| A-01 | Bloqueo de publicación tras confirmar | §10 RB-10, RB-11 | P5-06 (fase 5); auto-key en D-28a, fase 9b |
| A-02 | Persistencia de keyframes fantasma | §3 F2-23, F2-31 | D-02/03/04, fase 8 |
| A-03 | Cambio de armadura activa no detectado | §3 F2-14 | D-06 revisada, fase 9 |
| A-04 | Captura de keyframes fraccionarios | §3 F2-28 | D-07, fase 9 |
| A-05 | Transporte muerto no reiniciado | §10 RB-12 | D-08, fase 9 |
| A-06 | Sin backoff ante puerto ocupado | §10 RB-13 | D-09, fase 9 |

### 23.2 Mapa de los hallazgos de flujo

| Hallazgo | Descripción | Dónde está | Estado |
| --- | --- | --- | --- |
| H-01 | Purga al conectar contra D-40a | §5 SE-12 | D-50, ❌ falta |
| H-02 | Toggles de sincronización no documentados | §11 UI-11, §12 PK-25 | ✅ documentados |
| H-03 | El rango de frames se hereda, no se impone | §5 SE-06 | ✅ corregido |
| H-04 | El filtro por tipo retiene ediciones de Object | §10 RB-18 | ✅ resuelto en P5-07 |

---

## 23.aq Nota de versión — v1.57

Este checklist pasa a **v1.57** por el **CIERRE de la fase 5 (28 dic 2026)** y pasa a vivir en el repositorio, en `docs/`, como copia única. **VP-28**: PASS con salvedades (28 dic 2026); los datos llegan iguales en el `.blend` de referencia, el rig de 13 huesos y la escena sintética, y las salvedades son defectos anteriores, cada uno con su fila en §20 y su fase. Pasan a ✅ AP-18, AP-27, RB-10, RB-18, DD-47 y DD-48. VP-08, VP-10 y VP-14 quedan ejecutadas; cierran KI-08, RB-19 y H-04 y atribuyen P-05 (RB-23 pasa a 🟡). RB-11 y KI-02 pasan a 🟡: falta auto-key. AP-15 pasa a 🟡: el resto de DD-14 va a la fase 9. **Filas que ya estaban atrasadas antes de la fase 5**: AP-16 y AP-17 (fase 3), F1-04, UI-17 y M-05 (fase 4b), y la nota de AP-24. Se añaden M-12…M-29, dieciocho defectos encontrados durante la fase, con su fase, y la fila 5b en §19. El Blender mínimo queda decidido en 5.2.3 LTS (PK-15). **TDD v4.28 / SRS v2.7 vigentes**.

---

## 23.ap Nota de versión — v1.49 a v1.56

Este checklist pasa a **v1.54** por el **CIERRE de la fase 4b (19 dic)**: DD-49…52 ❌→✅ (P4B-01…04 + erratas 02b/03b/03c); **VP-27 ✅ EJECUTADA (PASS 5 bloques dos peers)**; §19 fila 4b CERRADA = `2bd2592`, tag **`r1-fase-4b`**; §26 cuatro filas ✅. Recuento ✅101→**105**, ❌68→**64** (240 trabajo sin cambio; 289 total); VP pendientes 16→**15**. Producción = `b48e30d` + P4B-01 + P4B-02(+02b) + P4B-03(+03b+03c) + P4B-04 = `2bd2592`. Arneses: 1b 113 / live_sync 140 / 1c 46 / 1d 22 / fase2 46 / fase3 10 / fase4 36 / cache 39 / repro 16(o7). **TDD v4.24 / SRS v2.6 vigentes**. PRE-01/PRE-02 (DD-47/48) siguen ❌ para fase 5.

Este checklist pasa a **v1.55** por el **ENCAJE OBS-F1 aprobado (19 dic)**: OBS-F1-05 (crash FCurve, preexistente) a **fase 8** (fix como apertura, junto a X-01/D-02/03/04); OBS-F1-09 (perdida de sesion ante borrado local) a **fase 6** (D-44 + guardas de vida), re-medicion previa. §19 filas 6/8 y §26 actualizados; nota de crash corregida (ya atribuido preexistente). **Sin cambio de conteos** (encaje en prosa, no filas nuevas): ✅105/❌64, 240 trabajo, 289 total, 15 VP pendientes. **TDD v4.25 / SRS v2.6 vigentes**. Sin parche; ninguna fase abierta.

Este checklist pasa a **v1.56** por la **APERTURA de la FASE 5 (19 dic)** con autorizacion explicita del mantenedor y criterios **AC-F5-01…09 + VP-28 aprobados** (`ORDEN-FASE-5.md` v1.1). Tag **`fase-5-inicio` = `de15ac8`** (verificado API). Se registra **VP-28** en §15 (dos peers, `.blend` real cervitauro + rig 13 + sintetica); §19 fila 5 **ABIERTA**. Recuento: VP 27→**28**, total 289→**290** (240 trabajo + 28 VP + 22 historicas); VP pendientes 15→**16**. Trabajo sin cambio (✅105/❌64). **TDD v4.25 / SRS v2.6 vigentes**. Alcance: DD-14/28/42/47=PRE-01/48=PRE-02; firma compartida DD-47↔DD-14; solo-extension (sin wheel). OBS-F1-05→8/OBS-F1-09→6 fuera. Sin parche aun; P5-01 (DD-48) en preparacion.

Este checklist pasa a **v1.53** por el **refresco de coherencia de versiones** (auditoría del mantenedor, 19 dic): §0 («Cómo leer») y §1 (cobertura) citaban SRS v2.2 / TDD v4.8; se actualizan a **SRS v2.5 / TDD v4.23**. La cobertura medida por `verificar_docs.py` es hoy **192 identificadores normativos, 0 ausentes** (antes 172); la nota de §19 pasa de «14 fases» a **18 fases** (1–13 más 1b/1c/1d/4b/9b). **Sin cambio de estados ni de recuento de trabajo** (✅101/🟡8/❌68/⚪10; 240 trabajo). El historial de notas de versión conserva las versiones de su momento (no se reescribe). Versiones intermedias: **v1.49** registro inicial del alcance PRE/HER; **v1.50** encaje decidido (DD-47/48→fase 5, DD-49…52→fase 4b; §19 fila 4b, §26 seis filas ❌; 240 trabajo/288 total); **v1.51** auditoría de cobertura del CK (celdas de evidencia ampliadas con campos del schema mínimo y preservaciones por feature + bloque de racional del orden); **v1.52** apertura de FASE 4b (tag `fase-4b-inicio`=`98c1008`; criterios AC-F4b-01…09 + **VP-27** aprobados; §19 4b ABIERTA; 27 VP/289 total/16 VP pendientes). **TDD v4.23 / SRS v2.5 vigentes**.

---

## 23.ao Nota de versión — v1.48

Este checklist pasa a **v1.48** por el **CIERRE de la fase 4 (19 dic)**: **VP-26 ❌→✅ EJECUTADA (PASS con salvedades)** tras la re-sesión interactiva dos peers (reporte `VP-26-REPORTE-P4-05e.md`, contrastado con los logs de Host y Cliente y con el código). §19 fase 4 **CERRADA**; AC-F4-01…11 ✅. **DEF-03 cerrado**. Producción = `af955fc` (commit de progreso) + commit de cierre (TDD v4.21 + `CIERRE-FASE-4.md` + reporte); tag **`r1-fase-4`** sobre el commit de cierre. Verificación de código que sustenta el veredicto: el add-on **nunca guarda** el `.blend` (sin `save_mainfile`/`wm.save`) ⇒ el evento `blend.writefile` del Host es externo, no mutación por replicación (INV-1); el log `multiuser_*.log` se crea **solo al iniciar sesión** (`SessionHostOperator`/`SessionJoinOperator`) ⇒ el momento C `purged 5` con 0 kept y base vacía es **correcto** (sin sesión no hay log vivo que conservar). Salvedades fuera de alcance: **DD-42** (nodo activo, fase 5), **KI-12** (replicar visibilidad, fase 7); notas de evidencia: tabla `image_user` sin números concretos del Cliente (cubierto scripted 6/6) y dos endpoints verificado scripted 4/4 (interactivo sin escrituras externas visibles). Recuento de trabajo sin cambio (✅101/🟡8/❌62/⚪10; 234 trabajo, 26 VP, 22 históricas, total 282); VP pendientes 16→**15**. **TDD v4.23 vigente**. Tag `r1-fase-4` = `b48e30d4706ca1a7dbcbde70aca969707a6e3329` creado y pusheado (19 dic, DIARIO 151); **fase 4 SELLADA**.

## 23.an Nota de versión — v1.47

Este checklist pasa a **v1.47** por la **medición de P4-05e (29 nov): TODO PASS** — apply rc 0; imagen **36/36** (DEF-08 4/4 entre oleadas con uuids estampados, DEF-09 2/2 load completo, DD-43 7/7, DD-44 6/6); caché **39/39**; set **166/114/46/22/46/10**; repro **16/16** (packed=32, otras=2); sin build (e solo toca tests). **Volteo con evidencia**: DEF-08 ❌→✅ scripted; los **11 criterios AC-F4-01…11 quedan ✅ scripted**; la confirmación interactiva del ojo y del clear queda en **VP-26 re-sesión**, única puerta de cierre. Recuento: ✅100→**101**, ❌63→**62** (🟡8/⚪10 sin cambio); trabajo 234, total 282. **TDD v4.20 vigente**. VP-26 y commit/tag diferidos.

## 23.am Nota de versión — v1.46

Este checklist pasa a **v1.46** por la **medición de P4-05d (29 nov)**: caché **39/39 PASS**, imagen **33/36** (3 FAIL con causa única de arnés: los tests nuevos de DEF-08/DEF-09 no estampaban UUID y el resolve por uuid no encontraba los datablocks), set **166/114/46/22/46/10** PASS, repro **16/16** PASS, build **1 348 199 B**; el mantenedor confirma **connect del Cliente OK** y **clear funcional a primera vista**. **Volteos con evidencia**: DD-44, DEF-05, DEF-06, DEF-07 y DEF-09 ❌→✅ (scripted + confirmación interactiva parcial). **DEF-08 sigue ❌** hasta que P4-05e (solo arnés: estampado de UUID en 4 tests) mida 36/36; la preservación interactiva del ojo se confirma en VP-26. Recuento: ✅95→**100**, ❌68→**63**, 🟡8 y ⚪10 sin cambio; trabajo 234, total 282. **TDD v4.20 vigente**. VP-26 y commit/tag diferidos.

## 23.al Nota de versión — v1.45

Este checklist pasa a **v1.45** por la **regresión grave de P4-05c (el Cliente no conecta: TypeError de firma en `BlCollection.load` durante el apply del snapshot) y la emisión de P4-05d**: call sites del guard a 1 argumento + check end-to-end de `BlCollection.load` (36 checks imagen); errata de arnés de c (`Material.node_tree` read-only) corregida con guarda `if not mat.node_tree`. **DEF-09** registrado en **TDD v4.20**. Medición de c: caché 39/39 PASS; imagen 23/24 FAIL (arnés); fase2 31/32 FAIL (DEF-09); resto del set y repro 16/16 PASS. Recuento: trabajo 233→**234** (❌67→**68**), total 281→**282**. **Sin volteos** hasta medición de d; VP-26 sigue pendiente. **TDD v4.20 vigente**. Commit y tag diferidos.

## 23.ak Nota de versión — v1.44

Este checklist pasa a **v1.44** por la **medición de P4-05b (39/39 caché PASS; 31/33 imagen FAIL en los 2 checks de DEF-08; set 166/114/46/22/46/10 y repro 16/16 PASS; build 1 303 421 B) y la emisión de P4-05c**: causa raíz = guard de DEF-08 dentro de la misma llamada frente a unlink/re-link en oleadas distintas; c persiste el estado local entre oleadas (`_pending_view_state`) y añade el check de unhide local no revertido (34 imagen). **DEF-07, DEF-05 y el ciclo de vida del par quedan verificados scripted** (39/39 en b). Recuentos sin cambio (233 trabajo, ❌67, 281). **Sin volteos** hasta medición de c; VP-26 sigue pendiente. **TDD v4.19 vigente**. Commit y tag diferidos.

## 23.aj Nota de versión — v1.43

Este checklist pasa a **v1.43** por la **medición de P4-05 (33/36 FAIL en caché; 30/30 imagen; set 166/114/46/22/46/10 y repro 16/16 PASS; build 1 296 837 B) y la emisión de P4-05b**: un bug de producción (rutas del par olvidadas tras `keep_manifest`) y dos de arnés (stub de prefs que saltaba las ramas de clave real) corregidos; **DEF-07** (clear de raíz/logs/dirs vacíos + mensaje, AC-F4-07 v1.3) y **DEF-08** (preservación del ojo/exclude local ante unlink/re-link, AC-F4-11; regresión observada de P4-05 con mecanismo H10 amplificado) registrados en **TDD v4.18**. Recuento: trabajo 231→**233** (❌65→**67**), total 279→**281**. **Sin volteos**: P4-05b pendiente de medición (39 checks caché + 33 imagen); VP-26 sigue pendiente. **TDD v4.18 vigente**. Commit y tag diferidos.

## 23.ai Nota de versión — v1.42

Este checklist pasa a **v1.42** por la **aprobación y emisión de P4-05** (29 nov): se registran **DD-44** (`image_user`), **DEF-05** (clave de endpoint real) y **DEF-06** (clear de base local sin sesión) en **TDD v4.17**, con enmienda **AC-F4-07 v1.2** (par hasta cierre de proceso + reintento de unlink), criterios **AC-F4-08/AC-F4-10** y enmienda **VP-26 obs 5**. **KI-12** (desocultado de objeto oculto con ojo al aplicar update del Host) entra como ❌ con corrección en **fase 7**; **errata de numeración**: el análisis pre-sesión 2 lo llamó KI-04, número ya ocupado por el cliente lento (P-02). DD-45/DD-46 del análisis retirados como no-defectos (contenido del fichero del mantenedor). Recuento: trabajo 227→**231** (❌61→**65**), total 275→**279** (231+26+22). **Sin volteos**: P4-05 emitido pendiente de medición (36 checks caché + 30 imagen); VP-26 sigue pendiente. **TDD v4.17 vigente**. Commit y tag `r1-fase-4` diferidos.

## 23.ah Nota de versión — v1.41

Este checklist pasa a **v1.41** por el **análisis de la sesión 1 de VP-26 y la aprobación de P4-04** (29 nov): `ANALISIS-VP-26.md` v1.2 confirma H3 (MOVIE llega como FILE; el update de Image sí se propagó) y el fallo de clear manual tras reinicio (registro en memoria). Se registran **DD-42** (nodo activo, diferido a fase 5) y **DD-43** (`source` de Image) en **TDD v4.16**, con enmienda **AC-F4-07 v1.1** (C-lite: manifiestos por proceso con lock; clear manual = registro vivo + muertos + no reclamados propios; poll sin sesión activa) y enmienda de **VP-26 obs 1** (transporte se juzga en Preview/Rendered). Corrección del registro: TDD §9.10 afirmaba «nodes.active, ya preservado» = falso. **Sin volteos de estado**: P4-04 emitido pendiente de medición (26 checks cache + 24 checks imagen); VP-26 sigue ❌ hasta re-sesión PASS. Recuentos sin cambio (✅95·🟡8·❌61; 227+26+22=275). **TDD v4.16 vigente**. Commit y tag `r1-fase-4` diferidos.

## 23.ag Nota de versión — v1.40

Este checklist pasa a **v1.40** por la **medición scripted de P4-02 (DD-06)**: `test_fase4_cache` **20/20 PASS** (Blender 5.2.0 LTS, build 1 233 687 B), `test_fase4` 17/17 (DD-13 sin regresión) y set completo 166/114/46/22/46/10 con producción final. Se voltea **PK-23 ❌→✅** (purga por propietario, peer homónimo sobrevive, clear manual acotado, sin purga de conexión). Recuento ✅94→95, ❌62→61 (trabajo 227, total 275). Errata: el DIFFS v1.0 anunciaba 14 checks; el arnés tiene 20 (DIFFS v1.1, ZIP reconstruido). **VP-26 sigue pendiente** (gate interactivo); AC-F4-05 repro real en P4-03. **TDD v4.15 vigente**. Commit diferido hasta VP-26 PASS.

## 23.af Nota de versión — v1.39

Este checklist pasa a **v1.39** por la **medición scripted de P4-01c (DD-13)**: `test_fase4` **17/17 PASS** en Blender 5.2.0 LTS con producción (build 1 219 021 B), `test_live_sync` 166/166 y `test_fase3` 10/10. El DIAGNÓSTICO del arnés confirma la causa raíz de los FAIL previos: `GENERATED.pack()` no produce `packed_file` en background en 5.2; `pack(data=…)` sí. Se voltea **AP-19 🟡→✅** (mecanismo packed inline verificado; resolución por UUID ya existente). Recuento ✅93→94, 🟡9→8 (trabajo 227, total 275). **VP-26 sigue pendiente** (gate interactivo dos peers para el cierre de DEF-03); AC-F4-05 repro real y AC-F4-06 set completo se completan en P4-02/P4-03. **TDD v4.15 vigente**. Commit diferido hasta VP-26 PASS.

## 23.ae Nota de versión — v1.38

Este checklist pasa a **v1.38** por la **apertura de la fase 4 (DD-13 imágenes empaquetadas + DD-06 caché, DEF-03)** con autorización explícita del mantenedor (29 nov) y criterios **AC-F4-01…07 + VP-26** aprobados (`ORDEN-FASE-4.md` v1.0). Se registra **VP-26** en §15 (dos peers con `.blend` real Horse/Lilia + caso sintético limpio). Recuento: VP 25→26, total 274→**275** (227 trabajo + 26 VP + 22 históricas); VP pendientes 15→16. Trabajo sin cambio (✅93·❌62). **TDD v4.15 vigente**. Diseño DD-06 ratificado por delegación del mantenedor: esencial = packed inline + hash + atómica; separación + purga de escrituras propias = INV-3 sin IPC; **AC-F4-07** acota el borrado manual `wm.session_cache_clear` (hoy borra todo el dir compartido, `operators.py:937-941`) a lo propio; nunca borrado global automático; reconexión no re-purga. Frontera: solo DD-13/DD-06; DD-05 fase 7, DD-27 (reparación) fase 13 (known issue bytes ya dañados), VP-03 diferido (5.2). Commit diferido hasta VP-26 PASS.

## 23.ad Nota de versión — v1.37

Este checklist pasa a **v1.37** por el **commit de cierre de la fase 3**: el mantenedor commiteó el TDD v4.14 = **`29704e8`** y el conjunto P3-01/02/03(+b/c) = **`999e593`** (16 archivos: bl_types/bl_object.py + tests/test_fase3.py + tests/test_fase3_repro.py + tests/medir_shaft.py + docs/logs/fase3/*), pusheó `main` (`eb299b2..999e593`) y creó/pusheó el tag **`r1-fase-3`**. §19 fila 3 CERRADA = `999e593`. Cadena: `9e0232c`(r1-fase-2) → `eb299b2`(TDD v4.13) → `29704e8`(TDD v4.14) → **`999e593`(r1-fase-3)**. Recuento de trabajo sin cambio (✅93·❌62). **TDD v4.14 vigente**. La siguiente fase NO se abre sin autorización explícita.

## 23.ac Nota de versión — v1.36

Este checklist pasa a **v1.36** por el **CIERRE de la fase 3 (DEF-01 resuelto)**: DD-19/DD-20 implementados (P3-01…03b) y **VP-25 PASS numérico** en Modos A y B (escala XZ de DEF-Shaft sin 5.5/10; curva 5 puntos radios [1,10×4]; Host intacto; informe visible). Repro rig real 6/6; test_fase3 10/10; regresiones 166/114/46/22. Se voltea **I-12 ❌→✅** (DEF-01 corregido; DEF-02 ya cubierto en fase 2). Recuento ✅92→93, ❌63→62 (trabajo 227, total 274). VP-25 pasa a ejecutada (pendientes 16→15). §19 fila 3 CERRADA (verificada). **TDD v4.14 vigente**. El commit conjunto P3-01/02/03(+b/c) + tag r1-fase-3 lo ejecuta el mantenedor (interactivas ya PASS). Modo A dio 1 adoptado/476 creados (conteo de adopción fuera del criterio VP-25; mecanismo validado en VP-24).

## 23.ab Nota de versión — v1.35

Este checklist pasa a **v1.35** por el **hallazgo 091 y la decisión del mantenedor de ubicar el arreglo en fase 7**: las constraints de **hueso** (`PoseBone.constraints`) no se transmiten (`bl_armature` sin payload de pose); las de objeto sí (`bl_object:883/:781`). **DD-17 REABIERTA** y asignada a **fase 7** (TDD v4.13); la retirada original (HI-13) se apoyó en una medición sobre datablock compartido (§6.2) y el Modo A copia enmascara el hueco. **AP-27 pasa de ✅ a 🟡 Parcial** (objeto sí, hueso no). Recuento ✅93→92, 🟡8→9 (trabajo 227, total 274). §19 fila 7 amplía IDs con DD-17. TDD v4.13 vigente. Fase 3 sigue solo DD-19/20 (frontera intacta).

## 23.aa Nota de versión — v1.34

Este checklist pasa a **v1.34** por la **apertura de la fase 3 (DD-19 payload de modificadores + DD-20 unificación create/update, corrige DEF-01)** con autorización explícita del mantenedor (28 nov) y criterios AC-F3-01…06 + **VP-25** aprobados (`ORDEN-FASE-3.md` v1.0). Se registra **VP-25** en §15 (dos peers con `.blend` real Horse/Lilia). Recuento: VP 24→25, total 273→**274** (227 trabajo + 25 VP + 22 históricas); VP pendientes 15→16; VP-24 añadida a la lista de ejecutadas. Trabajo sin cambio (✅93·❌63). TDD v4.12 vigente. Frontera: solo DD-19/20; DD-14 fase 5, imágenes fase 4, escena fase 10. Repro con `.blend` real (evidencia base en `docs/logs/horse|lilliatests|arboles/testsqwen`). I-12 (DEF-01) sigue ❌ hasta VP-25 verde. Commit diferido hasta VP-25 PASS.

## 23.z Nota de versión — v1.33

Este checklist pasa a **v1.33** por el **CIERRE de la fase 2**: el mantenedor commiteó el conjunto P2-01/02/03(+b) = **`9e0232c`**, pusheó `main` (`c00d231..9e0232c`) y creó/pusheó el tag **`r1-fase-2`**. §19 marca 2 **CERRADA**. Auditoría de conformidad (`CIERRE-FASE-2.md` v1.0): **CONFORME** al plan ORDEN-FASE-2 §4 (criterios 01–11 + VP-24) y a los documentos normativos (SRS v2.3, TDD v4.11, ADR v1.4); desviaciones registradas y aprobadas (reemplazo de lo local aceptado + README; preservación diferida a fase 10; I-12 fuera del gate). Recuento de trabajo sin cambio (✅93·❌63). La siguiente fase NO se abre sin autorización explícita.

## 23.y Nota de versión — v1.32

Este checklist pasa a **v1.32** por la **VP-24 interactiva EJECUTADA / PASS** (dos peers, evidencia `FASE-2-P2-03b-reporte.md`): transferencia correcta por UUID, pase único con informe, **0 renombrados ⇒ sin `.001`**, orden topológico observable y **Host intacto** en los tres escenarios. El mantenedor aclaró el alcance: acepta el reemplazo/borrado de lo local en esta fase; la preservación (adopción/merge con local intacto y homónimo que cede) es **opción avanzada / fase 10**. VP-24 pasa de pendiente a ✅ EJECUTADA. Con scripted 46/46 + regresiones 166/114/46/22, **fase 2 lista para cierre**; el commit del conjunto P2-01/02/03(+b) + tag `r1-fase-2` los ejecuta el mantenedor con autorización explícita. **I-12** (DEF-01 visual) no reproducido en el reporte; permanece ❌ como defecto conocido fuera del gate. Recuento de trabajo sin cambio (✅93·❌63).

## 23.x Nota de versión — v1.31

Este checklist pasa a **v1.31** por el **scripted PASS de P2-03b (DD-33)**: `test_fase2` **46/46** (AC-F2-09 los 4 ok tras la errata `orphaned_objects`) y regresiones 166/114/46/22 (Blender 5.2.0 LTS; wheel sha256 `6d2eda98…`, 66490 B). Se voltea a ✅ **I-10** (DD-33: orphaned_objects + guard en initialize_session). Con I-09 ya ✅ (v1.30), **todo el criterio scripted de fase 2 (01–11) está verde**. Recuento ✅92→93, ❌64→63 (trabajo 227, total 273). Queda ❌ **I-12** (DEF-01 visual) y la **VP-24 interactiva de cierre** (guía v2.0). Commit del conjunto P2-01/02/03(+b) diferido hasta VP-24 completa PASS.

## 23.w Nota de versión — v1.30

Este checklist pasa a **v1.30** por el **scripted PASS de DD-22 (P2-03)** y la **errata P2-03b (DD-33)**: `test_fase2` P2-03 dio **44/46** — AC-F2-08 (orden topológico) **3/3 ok** y regresiones 166/114/46/22 verdes, pero AC-F2-09 (DD-33) **2 FAIL** porque `orphaned_objects` devolvía `[]` en Blender (isinstance RNA no fiable + master collection fuera de `bpy.data.collections`). Se voltea a ✅ **I-09** (DD-22: `topological_order` + Step 1 topológico, evidencia Blender). **I-10** (DD-33) sigue ❌ hasta el re-run de la errata P2-03b (`bl_rna.identifier` + escaneo de master collections; sim CPython 48/48). Recuento ✅91→92, ❌65→64 (trabajo 227, total 273). Quedan ❌ **I-10** (DD-33, re-run P2-03b) e **I-12** (DEF-01 visual, VP-24 interactiva). Commit diferido hasta VP-24 completa PASS.

## 23.v Nota de versión — v1.29

Este checklist pasa a **v1.29** por el **scripted PASS de P2-02** (fase 2): `test_fase2` **39/39** (etiquetas canónicas ORDEN §4 + flags AC-F2-03 + hash AC-F2-05) y regresiones live_sync 166/166 · 1b 114/114 · 1c 46/46 · 1d 22/22 (Blender 5.2.0 LTS; wheel sha256 `e573de5e…`, 65693 B). Se voltean a ✅ **I-03** (D-39c: ruta P2-01 + flags de colección preservados P2-02) e **I-06** (D-43: dependencias de fichero por hash de contenido). Recuento ✅89→91, 🟡9→8, ❌66→65 (trabajo 227, total 273). Quedan ❌ **I-09** (DD-22 orden topológico, P2-03), **I-10** (DD-33 no orphanados, P2-03), **I-12** (DEF-01 visual, VP-24 interactiva). Commit diferido por regla del mantenedor hasta VP-24 completa PASS (cierre P2-03).

---

## 23.u Nota de versión — v1.28

Este checklist pasa a **v1.28** por dos ajustes de rigor tras el scripted PASS de P2-01: (1) **I-03 vuelve a 🟡 Parcial** — la ruta de adopción genérica ya cubre colecciones/Actions (P2-01), pero **D-39c exige además preservar los flags de colección** (hide_viewport/render/select, color_tag), que `BlCollection.dump` aún no vuelca (solo name+instance_offset); llega en **P2-02**. Recuento ✅90→89, 🟡8→9 (trabajo 227, total 273). (2) **Regla de workflow del mantenedor (28 nov):** no se commitea nada hasta que las pruebas interactivas (**VP-24**) estén todas en PASS; el commit de fase 2 se difiere al cierre (P2-03). P2-02 alineará además las etiquetas del arnés `test_fase2` a la numeración canónica de ORDEN-FASE-2 §4 y añadirá los casos de flags/hash.

---

## 23.t Nota de versión — v1.27

Este checklist pasa a **v1.27** por el **scripted PASS de P2-01** (fase 2): `test_fase2` **28/28** (AC-F2-01…09 + AC-03/02/04) y regresiones live_sync 166/166 · 1b 114/114 · 1c 46/46 · 1d 22/22 (Blender 5.2.0 LTS, erratas P2-01b/c aplicadas). Se voltean a ✅ **I-01, I-02, I-03, I-04, I-05, I-07, I-08** (D-39, D-39b, D-39c, D-39d, D-43 estampado, DD-36, D-42). Recuento: ✅83→90, ❌73→66 (trabajo 227, total 273 sin cambio). Quedan ❌ **I-06** (hash de ficheros D-43, P2-02), **I-09** (DD-22 orden topológico, P2-03), **I-10** (DD-33 no orphanados, P2-03), **I-12** (DEF-01 visual, VP-24 interactiva). Commit de P2-01 pendiente del mantenedor; VP-24 dos peers en P2-03.

---

## 23.s Nota de versión — v1.26

Este checklist pasa a **v1.26** por la **aprobación de los criterios de la fase 2** y el **registro de VP-24** (adopción/identidad dos peers, Modos A/B/C; D-39…D-42/AC-03) en §15, con el TDD vigente en **v4.11**. Recuento: VP 23→24, total 272→273 (227 trabajo + 24 VP + 22 históricas); VP pendientes 15→16. No se voltean estados de decisiones (la implementación llega con P2-01…03). `ORDEN-FASE-2.md` pasa a v1.1 (criterios AC-F2-01…11 + AC-03/02/04 aprobados; plan P2-01/02/03 aprobado).

---

## 23.r Nota de versión — v1.25

Este checklist pasa a **v1.25** por la **apertura de la fase 2 (identidad/adopción, D-39…D-42)** con autorización del mantenedor («lo apruebo»): §19 marca 2 ABIERTA; se emite `ORDEN-FASE-2.md` v1.0 con los criterios AC-F2-01…11 + AC-03/AC-02/AC-04 ANTES del parche. No se modifica código ni se voltean estados en esta revisión; la implementación llega con las tandas P2-01…03. Se propone registrar **VP-24** (adopción/identidad dos peers, Modos A/B/C) en TDD §15.4 + CK §15, pendiente de aprobación. Línea base `c00d231` (tag `r1-fase-1c`).

---

## 23.q Nota de versión — v1.24

Este checklist pasa a **v1.24** por el **CIERRE de la micro-fase 1c (D-57)**: D-57 pasa a ✅ Hecho; VP-19 y VP-20 ✅ EJECUTADAS (dos peers, `6349204`); §19 marca 1c CERRADA. Recuento: Hecho 82→83, Falta 74→73. Arneses 46/46·114/114·166/166·22/22 PASS. OBS-F1C-01 (warnings de recuento de curvas en el reload porcelain del Action real, familia OBS-F1D-03) queda como follow-up preexistente → Fase 6/8. Tag de cierre `r1-fase-1c` = `6349204` (lo crea el mantenedor). La siguiente fase (2, identidad/adopción) NO se abre sin autorización explícita. Evidencia: `CIERRE-FASE-1C.md` v1.0, `VEREDICTO-INTERACTIVO-1C.md` v1.0, diario entrada 069.

---

## 23.p Nota de versión — v1.19

Este checklist pasa a **v1.19** por el **CIERRE de la fase 1b**: el mantenedor creó y pusheó el tag ligero **`r1-fase-1b` = `a9ac8ef`** (veredicto RG-06; parent `0284347` con la hoja PASS), confirmado por API y `ls-remote`. La fila de fase 1b en §19 pasa a **CERRADA**. No cambian estados de decisiones (D-52…D-58 ya ✅) ni el recuento de §1. Código de referencia actualizado a `a9ac8ef`. El TDD vigente sigue en **v4.8** y el SRS en **v2.2**. Evidencia: diario entrada 024. Fase 1c no se abre automáticamente.

---

## 23.o Nota de versión — v1.18

Este checklist pasa a **v1.23** por la **apertura de la micro-fase 1c (D-57)** (`open_1c`): §19 marca 1c ABIERTA; se emite `ORDEN-FASE-1C.md` v1.0 con los criterios AC-18/VP-19/VP-20 y los locales AC-F1C-01…09 ANTES del parche. No se modifica código ni se voltean estados en esta revisión; la implementación llega con las tandas P1C-01…03. Se documenta el re-gating obligatorio del arnés 1b (object_transform activo).

Este checklist pasa a **v1.22** por el **cierre de la micro-fase 1d (D-60)**: F2-24, F2-27, KI-09 y D-60 pasan a ✅ Hecho; VP-23 ✅ EJECUTADA (A/B/C PASS, `c52a109`); §19 marca 1d CERRADA. Recuento: Hecho 78→82, Parcial 10→8, Falta 76→74. OBS-F1D-02 (perf) y OBS-F1D-03 (borrados D-44→Fase 6; huérfano X-01→Fase 8) quedan como follow-ups preexistentes fuera del núcleo D-60. La siguiente fase (1c, D-57) NO se abre sin autorización explícita.

Este checklist pasa a **v1.21** por la apertura de la **micro-fase 1d (D-60)**: se coloca D-60 en §19, se asigna **VP-23** en §15 (VP pendientes 17→18; total 271→272) y se cita la regla operativa de slot gobernante (TDD v4.10 §4.5). No se modifica código en esta revisión; la implementación llega con la orden de fase 1d.

Este checklist pasa a **v1.20** por la aprobación y consolidación de la enmienda **D-60** (Action temporal de pose sin Action utilizable). Se añade la fila D-60 ❌ Falta, se reformula F2-24 (de ✅ Hecho a ❌ Falta porque el código aún conduce directamente), se actualizan KI-09, AC-17/AC-21 y VP-17 con el carve-out explícito. Recuento: Hecho 79→78, Falta 74→76, Total 270→271. El TDD vigente pasa a **v4.9**, el SRS a **v2.3** y el ADR a **v1.4**. No se abre fase ni se modifica código; la implementación de D-60 requiere orden explícita.

Este checklist pasa a **v1.18** por el cierre de la evidencia de fase 1b: **RG-06 medido en HEAD `b3b31e8`** (14 `.jsonl` del mantenedor) contra la base VP-13 → **PASS**, cadencia preservada (mediana broadcasts/arrivals 9/s, feed_gap ~110 ms, costes por tick iguales o menores). **VP-16, VP-17 y VP-21 pasan a ✅ EJECUTADA** en §15 (VP pendientes: 20 → 17). localhost/LAN aceptados por confirmación del mantenedor (ORDEN §5.6: para pruebas manuales la confirmación ES la evidencia). No cambian estados de decisiones D-52…D-58 (ya ✅). Código de referencia actualizado a `b3b31e8`. Pendiente: reemplazar la hoja commiteada en `690df5c` por la del ZIP, entrada de cierre de fase en DIARIO y tag `r1-fase-1b` solo con autorización explícita. El TDD vigente sigue en **v4.8** y el SRS en **v2.2**. Evidencia: `FASE-1B-DIFFS-P1B-08.md` v1.4, diario entrada 022, `docs/logs/fase1b/RG-06/RG-06-VEREDICTO.md`.

---

## 23.n Nota de versión — v1.17

Este checklist pasa a **v1.17** solo por confirmación remota del commit **`7b677f0`** (P1B-07: arnés VP-17 + captura scripted + paridad base/HEAD, arnés 113/113 PASS, `VP17-PARITY: OK`, regresión 164/166 paritaria). No cambian estados de decisiones: D-55 ya estaba ✅ en v1.16. Código de referencia actualizado a `7b677f0`. El TDD vigente sigue en **v4.8** y el SRS en **v2.2**.

---

## 23.m Nota de versión — v1.16

Este checklist pasa a **v1.16** por el cierre de **VP-17**: capturas standalone de pose en Blender 5.2.0 LTS contra `r1-fase-01` (`d62755a`) y HEAD (`f29aee7` + P1B-07), 9 mensajes por lado, `compare_vp17.py` con **0 fallos** y `VP17-PARITY: OK`. **D-55 pasa a ✅** (InteractionRegistry + contrato de adapter + pose parity). Arnés P1B-07 **113/113 PASS**, regresión **164/166 paritaria**. Pendiente commit/push de P1B-07. El TDD vigente sigue en **v4.8** y el SRS en **v2.2**.

---

## 23.l Nota de versión — v1.15

Este checklist pasa a **v1.15** por el contraste del arnés P1B-07: **113/113 PASS** tras la errata P1B-07b (compatibilidad Blender 5.2 sin `Bone.select`), regresión **164/166 paritaria**. No cambian estados de decisiones: D-55 sigue 🟡 Parcial hasta que VP-17 cierre con las capturas standalone base/HEAD (`VP17-PARITY: OK`). El TDD vigente sigue en **v4.8** y el SRS en **v2.2**.

---

## 23.k Nota de versión — v1.14

Este checklist pasa a **v1.14** solo por confirmación remota de los commits `b3f7469` y `f29aee7` (P1B-06 + errata P1B-06d). No cambian estados: D-55 sigue 🟡 Parcial hasta que VP-17 cierre con la captura scripted determinista (P1B-07). El TDD vigente sigue en **v4.8** y el SRS en **v2.2**.

---

## 23.j Nota de versión — v1.13

Este checklist pasa a **v1.13** por el contraste de P1B-06 (InteractionRegistry + gate en `live_sync.py`): arnés final **104/104 PASS** tras errata P1B-06d (defecto de test por coalescing correcto), regresión **164/166 paritaria** en Blender 5.2.0 LTS. **D-55 pasa a 🟡 Parcial**: registry y contrato de adapter implementados y verificados; la paridad VP-17 queda pendiente de la captura scripted determinista (P1B-07). El TDD vigente sigue en **v4.8** y el SRS en **v2.2**.

---

## 23.i Nota de versión — v1.12

Este checklist pasa a **v1.12** solo por confirmación remota del commit `554f491` (P1B-05: presence/playhead no invasivo, arnés 88/88 PASS, regresión paritaria). No cambian estados de decisiones: D-55 sigue ❌ Falta hasta que P1B-06 (InteractionRegistry) se aplique y verifique. P1B-06 queda preparado en `FASE-1B-DIFFS-P1B-06.md` v1.0. El TDD vigente sigue en **v4.8** y el SRS en **v2.2**.

---

## 23.h Nota de versión — v1.11

Este checklist pasa a **v1.11** por la evidencia contrastada de **P1B-05** (presence/playhead no invasivo): arnés Blender **88/88 PASS**, regresión **164/166 paritaria**, VP-21 cubierta. D-58 pasa a ✅ Hecho. D-53 pasa a ✅ Hecho (autoridad servidor verificada en P1B-03/04, commit `231231f`). No es cierre de fase 1b: faltan P1B-06 (InteractionRegistry + paridad pose), P1B-07/08 (evidencia) y el commit/push de P1B-05. El TDD vigente sigue en **v4.8** y el SRS en **v2.2**. Evidencia: `FASE-1B-DIFFS-P1B-05.md` v1.2, diario entrada 014.

---

## 23.g Nota de versión — v1.10

Este checklist pasa a **v1.10** por la aplicación y evidencia automatizada de **P1B-03/04** (lease de Host + enforcement de grafo en servidor + filtro de presencia en servidor). El mantenedor aplicó los patches, reconstruyó el wheel de dev (sha256 `504c1901…`, 60463 B) y verificó el swap. Arnés Blender 5.2.0 LTS: **75/75 PASS**. Regresión: **164/166**, mismos 2 fallos preexistentes del overlay que base/PKG-01, **0 nuevos**. D-52 y D-54 pasan a ✅ (ya verificados en P1B-01/02); D-53 y D-58 pasan a 🟡 Parcial: implementación aplicada y arnés PASS, pero faltan VP-16/VP-21 interactivas, prueba localhost con lease, commit/push y P1B-05. No es cierre de fase 1b. El TDD vigente sigue en **v4.8** y el SRS en **v2.2**. Evidencia: `FASE-1B-DIFFS-P1B-03-04.md` v1.2, diario entrada 011.

---

## 23.f Nota de versión — v1.9

Este checklist pasa a **v1.9** por el **cierre de PKG-01** (fork PyPI `true-level-replication 0.10.4`, import `replication`, wheel intacto bundleado y runtime verificado en Blender 5.2.0 LTS). Evidencia: `PKG-01-VERIFICACION-PUBLICACION.md` v1.8, diario entrada 007, commits `76f6820`/`06e0e6a`/`69b9a1c`, logs `docs/logs/pkg01/`. Arnés: 164/166 base == HEAD, mismos 2 fallos preexistentes, 0 nuevos. La fase **1b** pasa de «registrada, no abierta» a «orden aprobada, desbloqueada; diffs pendientes». No cambia ningún estado ✅/❌ de decisiones D-52…D-58: siguen ❌ hasta aplicarse y verificarse los diffs P1B. El TDD vigente sigue en **v4.8** y el SRS en **v2.2**.

---

## 23.e Nota de versión — v1.8

Este checklist pasa a **v1.8** por la consolidación del **ADR-ARQUITECTURA-OBJETIVO-001 v1.3** y la propuesta de enmiendas v1.3 aprobada. No se implementa código. Se añaden las decisiones D-52…D-59, las fases separadas **1b** y **1c** (registradas, no abiertas), las verificaciones VP-16…VP-22 y los criterios TDD AC-15…AC-20. D-41 queda retirada como opción destructiva; D-40a/D-50/D-59 fijan la incorporación no destructiva. El TDD vigente pasa a **v4.8** y el SRS a **v2.2**.

---

## 23.d Nota de versión — v1.7

Este checklist pasa a **v1.7** por el **cierre de la fase 1**. Ocho filas de §9 pasan de ❌ a ✅: **N-05…N-12**. El recuento se re-mide: ✅ 66 → **74**, ❌ 81 → **73**; el total de filas no cambia.

**Evidencia del cierre:**

- Código: `0a0e511`, tres commits sobre `fase-01-inicio` (`5e05db9`). Archivos tocados: `operators.py`, `handlers.py`, `timers.py`, `tests/test_live_sync.py`. **`live_sync.py` no aparece.**
- Arnés en Blender 5.2.0 LTS con `--factory-startup`: base `f00d655` → `129/131`; HEAD → `164/166`. Los **mismos dos fallos** en ambos, y las 35 etiquetas nuevas son todas `AC-F1-…`. **Sin regresión automática.**
- Dos peers: AC-F1-7…11, RG-01…06, P11-a/b/c y control positivo del Host, **todos PASS** según hoja del mantenedor.

**Los dos fallos del arnés son deuda preexistente del overlay al confirmar** (`live_sync.py::_on_end`, `is_cancelled=False`), medida en la línea base. No bloquean el cierre de fase 1 y no se corrigen aquí.

**Observaciones preexistentes registradas durante la prueba** (no son regresiones; ver `DEFECTOS-PREEXISTENTES-R1.md`): transferencia de pose incompleta en `.blend` pesado, limpieza del overlay diferida al insertar keyframe, lag del Host solo en `.blend` pesado, log `rejected - owner is 'COMMON' ... and not common` engañoso, y **un crash `EXCEPTION_ACCESS_VIOLATION` al mover el keyframe temporal en el hueso que el Host estaba trabajando**. El crash esta **atribuido: preexistente** (reproducido en `r1-base` y con OpenGL); **encaje aprobado: fase 8**, correccion como primer paso junto a X-01/D-02/03/04. OBS-F1-09 (perdida de sesion ante borrado local) va a fase 6 (D-44), con re-medicion previa.

---

## 23.c Nota de versión — v1.6

Este checklist pasa a **v1.6** por el cierre previo de fase 1: P11 aprobado, P9 excluido y D-49b reconciliada a favor del TDD. No cambia el recuento de estados porque no se implementa código ni se añaden filas nuevas; solo se actualiza la evidencia de filas existentes. El TDD vigente pasa a **v4.7**.

**Cambios aplicados en v1.6:**

- N-08/N-09/N-10: clases reales y punto de guarda consolidados; 🔓 en `invoke`, no en `execute`.
- N-11: el timer de anotación se cierra por DD-02/P8 en fase 1; la decisión de soporte de anotaciones queda separada.
- N-12: el ayudante único envuelve `can_publish(...)`; se registra la excepción de import.
- RB-21: P9 excluido explícitamente.
- §19: fase 1 lista para implementación con P1–P8 + P11.

---

## 23.b Nota de versión — v1.5

Este checklist pasa a **v1.5** por la misma razón que el TDD a **v4.6**: su contenido cambió después de haberse declarado v1.4 (fila `KI-11`, `VP-15` ejecutada, `F2-33` diferida, cita del TDD vigente) y **dos documentos distintos con el mismo número** es el defecto que se está eliminando. El remoto no tenía checklist, así que no hay colisión publicada; la subida es por coherencia con el TDD.

**Erratas de cita corregidas en v1.5.** Las filas `KI` del TDD están en **§11** («Defectos conocidos aceptados en la release 1.0.0»), no en §14 («Modelo de amenazas y seguridad»). Tres citas de este documento apuntaban a §14: el mapa de §23, la fila `KI-10` de §14-bis y el registro de erratas. Corregidas. **Los recuentos de estado se verificaron y son correctos**: 218 filas de trabajo, ❌81, ✅66, ⚪9. Dos intentos de recuento automáticos dieron falsos fallos —uno incluía §15, otro excluía `PKU-UI` por no terminar en dígitos—; el criterio queda fijado y comprobado por `verificar_docs.py`.

---

## 24. Erratas del TDD — aplicadas en v4.5

Detectadas al consolidar este checklist en la v1.3, cuando el TDD estaba en revisión y no se tocaba. El mantenedor autorizó después la consolidación, y **las tres erratas de hecho ya están aplicadas en el TDD v4.5**. La cuarta no era una errata: es una decisión de orden que sigue siendo suya.

| # | Dónde | Qué decía | Estado en TDD v4.5 |
| --- | --- | --- | --- |
| 1 | TDD **§10.10**, fases 1–13 | No colocaba **D-48**, **D-49/D-49b** ni **D-50** en ninguna fase | ✅ **Aplicada.** Fase 1 incorpora D-49/D-49b + D-11; fase 2, D-42; fase 7, la precedencia de U-05; fase 9, D-48; fase 10, D-50. Coincide con §19 de este checklist |
| 2 | TDD **§15.4**, fila `VP-09` | Remitía a «§17.K.8 **H-03**» para las físicas, y `H-03` es el rango de fotogramas heredado | ✅ **Aplicada.** Ahora cita «§17.K.8 **punto 3**, Físicas: planteamiento corregido» |
| 3 | TDD **§11** | Registraba `KI-01…KI-09`; el flicker de físicas no tenía número `KI` | ✅ **Aplicada.** `KI-10` es fila normativa del TDD. Dejó de ser ID local de este checklist |
| 4 | TDD **§10.10** fase 9 | `P-01` se corrige después de quitar fantasmas | 🟡 **Sigue pendiente, y no es una errata.** VP-13 midió que es la causa dominante del retardo y se arregla con una línea. El TDD v4.5 lo deja como **decisión de orden pendiente explícita**. La propone el asistente; **la aprueba el mantenedor** |

**Además, la consolidación v4.5 cerró defectos de coherencia interna del TDD que este checklist no había detectado**: `DD-04`/`DD-07` estaban definidas a la vez como vigentes (§9.4) y como retiradas (§9.10); `D-28a`/`D-28b` se definían dos veces, contra la regla de fuente única de §0.5; y `T-03` designaba dos cosas distintas (prueba de regresión y chequeo nocturno). Todo ello queda con **una sola definición por ID**.

**Ninguna de estas correcciones cambia el diseño.** Son errores de cita, de colocación o de duplicidad documental. El comportamiento especificado no se ha movido.

---

## 25. Enmiendas ADR-001 consolidadas y D-60 (v1.20)

Filas añadidas por la aprobación del ADR-ARQUITECTURA-OBJETIVO-001. Estados pendientes hasta evidencia del mantenedor; no se declara nada funcionando por esta consolidación.

| ID | Elemento | Estado | Referencia |
| --- | --- | --- | --- |
| D-52 | `PublicationPolicy` central como puerta única de salida | ✅ Hecho (P1B-02, arnés 27/27 + localhost) | TDD §18.3, fase 1b; `306fbb8` |
| D-53 | Enforcement de autoridad en servidor | ✅ Hecho (P1B-03/04, arnés 75/75 + autoridad localhost; `231231f`) | TDD §18.4, fase 1b, VP-16 |
| D-54 | `ReplicationSchema`/registry declarativo mínimo | ✅ Hecho (P1B-01 schema, arnés PASS) | TDD §18.5, fase 1b; `306fbb8` |
| D-55 | `InteractionRegistry` + contrato de adapter; pose parity | ✅ | TDD §18.6; registry+gate (arnés 104/104) + VP-17 parity OK (arnés 113/113; base/HEAD 9 mensajes, 0 fallos); regresión 164/166 paritaria; `7b677f0` |
| D-56 | Frontera R1/R2+ para continuos excluidos | 📄 Doc | TDD §18.1; no abre adapters live de shaders/sliders |
| D-57 | Adapter live `object_transform` | ✅ Hecho | TDD §18.6, fase 1c. **Fase 1c CERRADA (`6349204`)**: registry/schema activo + HostObjectStreamer + ClientObjectApplier; arneses 46/46·114/114·166/166·22/22 + VP-19/VP-20 PASS. OBS-F1C-01 (porcelain) → Fase 6/8 |
| D-58 | Presence/playhead como metadata no invasiva | ✅ Hecho (P1B-05, arnés 88/88 PASS, VP-21) | TDD §18.7, fase 1b, VP-21 |
| D-59 | Incorporación no destructiva: Nueva escena default, Combinar oculto, Reemplazar retirado | ❌ Falta | TDD §18.8, fase 10, VP-22 |
| D-60 | Action temporal de pose sin Action utilizable; solo keyframe real por porcelain lo vuelve permanente | ✅ Hecho | SRS §3.3/§5.6/§9.5, TDD §4.5/§9.3, ADR §8.2; revierte E-09. Solo pose. **Fase 1d CERRADA, VP-23 PASS (`c52a109`)** |

### 25.1 Criterios técnicos TDD añadidos

| ID | Criterio | Documento |
| --- | --- | --- |
| AC-15 | Servidor rechaza mutaciones compartidas de viewers aunque mensaje forjado | TDD §16 |
| AC-16 | Registry live R1 contiene solo pose y object_transform | TDD §16 |
| AC-17 | Pose adapter pasa paridad contra r1-fase-01, salvo carve-out D-60 | TDD §16 |
| AC-18 | object_transform live no produce commits continuos y es reversible | TDD §16 |
| AC-19 | Playheads/presencia no fuerzan timeline remoto | TDD §16 |
| AC-20 | Default Nueva escena; Combinar oculto/opt-in; no Reemplazar; no purga automática | TDD §16 |
| AC-21 | D-60: Action temporal + keyframe temporal sin Action utilizable; permanencia solo por keyframe real por porcelain | TDD §16 |

### 25.2 Criterios de requisito SRS añadidos

Serie documental del SRS; no confundir con la tabla anterior.

| ID | Criterio | Documento |
| --- | --- | --- |
| SRS AC-15 | G/R/S de objeto en Host produce preview live en Cliente sin commits continuos | SRS §12.1 |
| SRS AC-16 | Cancelar/deseleccionar/desconectar no deja transformación de objeto fantasma | SRS §12.1 |
| SRS AC-17 | Keyframes reales de objeto llegan por porcelain | SRS §12.1 |
| SRS AC-18 | Playheads/presencia no fuerzan timeline remoto | SRS §12.1 |
| SRS AC-19 | Default Nueva escena; Combinar oculto/opt-in; no Reemplazar ni purga automática | SRS §12.1 |

---

## 26. Alcance con encaje decidido (SRS v2.7 / TDD v4.28, checklist v1.57)

Registrado el 19 dic; **encaje decidido**: bugs en fase 5 (DD-47/48), heritage en fase 4b dedicada antes de la 5 (DD-49…52). DD-47/48 ✅ (fase 5, CERRADA); **DD-49…52 ✅ Hecho (fase 4b CERRADA, VP-27 PASS, `2bd2592`)**. Detalle en TDD apartado 10.13.

| ID | Contenido | Estado | Evidencia / nota |
| --- | --- | --- | --- |
| DD-47 | Gate de commit por firma de contenido del Action (PRE-01), fase 5 | ✅ Hecho | P5-05 (`6dac919`) y P5-05b (`939e071`). El filtro va en `compute_delta`, no en `needs_update` (desviación de AC-F5-05, TDD v4.28). Queda para la fase 9 el segundo cálculo de la escena durante el scrub (RB-23) |
| DD-48 | Schema-completeness BONE_DATA mínimo A+F+G (PRE-02), fase 5 | ✅ Hecho | P5-01 y P5-01b…g; forma visible y ocultación de huesos en P5-06. Diferido: resto de B-Bone, propiedades personalizadas de armadura, de hueso de reposo y de objeto |
| DD-49 | Eliminación Admin Password (HER-01), fase 4b | ✅ Hecho | ANALISIS-ADMIN-PASSWORD.md v2.0. Preserva: kick host-only, corona/badges sobre authoritative, server password, D-52/D-53, Join clean_scene incondicional, init_method de host |
| DD-50 | Eliminación Live Sync F1 (HER-02), fase 4b | ✅ Hecho | ANALISIS-FEATURES-HEREDADAS.md v1.2. Preserva: F2 (pose_live_sync, stream, overlay, handoff D-60) y commit/push one-shot por datablock |
| DD-51 | Eliminación rights/COMMON/lock-unlock; owner=Host (HER-03), fase 4b | ✅ Hecho | Ibid. Preserva: D-49b sobre ✖, revert/apply, presencia, select/move local del Cliente; sin botones de commit muertos en Cliente |
| DD-52 | Eliminación filter_owned; conservar filter_name (HER-04), fase 4b | ✅ Hecho | Ibid. Preserva: filter_name y «Empty»; lista = todos los nodos en Host y Cliente |

- **PRE-01** · lentitud del Host ∝ huesos con keyframes (pose mode): commit+dump+DeepDiff del Action por update en hilo principal. Diseño: gate por firma de contenido. `DEFECTOS-PREEXISTENTES.md` v1.5.
- **PRE-02** · malla deformada en Cliente: BONE_DATA incompleto (flags reposo + IK). Diseño: schema-completeness. `CONTRATO-BONE-DATA.md` v1.0.
- **HER-01** · eliminar Admin Password. `ANALISIS-ADMIN-PASSWORD.md` v2.0.
- **HER-02** · eliminar Live Sync F1 (no F2). `ANALISIS-FEATURES-HEREDADAS.md` v1.2.
- **HER-03** · eliminar change modification rights / COMMON / lock-unlock; ownership=Host. Ibid.
- **HER-04** · eliminar toggle filter_owned; conservar filter_name. Ibid.
- **OBS-F1-05** · crash FCurve (preexistente) a **fase 8**, correccion como primer paso junto a X-01/D-02/03/04. `DEFECTOS-PREEXISTENTES-R1.md`.
- **OBS-F1-09** · perdida de sesion ante borrado local a **fase 6** (D-44 + guardas de vida), re-medicion previa sobre produccion. Ibid.

**Preservaciones transversales y racional del orden (v1.51).** (1) La fase 4b es **sustractiva** (borrar código muerto, behavior-preserving) y va **antes** de la 5 porque HER-02 elimina la rama `is_live` y HER-03 simplifica `can_publish` en `on_scene_update`, donde DD-47 coloca su gate ⇒ evita retrabajo. (2) La fase 5 es **aditiva** (schema + idempotencia + gate); PRE-02 **no** se corrige en la 4b. (3) Nada de esto amplía la frontera de replicación: DD-48 completa campos de tipos ya en R1; los diferidos vigentes (KI-12, DD-42, DD-05/DD-17, DD-27) intactos. (4) Regresiones esperadas al cierre de 4b: live_sync 166, 1b 114, 1c 46, 1d 22, fase2 46, fase3 10, fase4 36, fase4_cache 39, repro 16+7; tests que asserted features eliminadas se actualizan en el parche. (5) Verificación interactiva dos peers de la 4b = **VP-27 registrada** al abrir la fase (19 dic; tag `fase-4b-inicio`=`98c1008`).

_Fin del checklist v1.57. Construido cruzando SRS v2.7, TDD v4.28, `MAPA-ARQUITECTURA_v1.0.md`, `MAPA-UI_v1.0.md`, `ROADMAP.md`, `Contradicciones_decisiones.md`, `RELEASE-CHECKLIST.md` y el código en `f00d655`. Los estados «hecho» y «falta» se verificaron por búsqueda en el código, no por memoria. Corrección aplicada durante la construcción: colisión de ID `D-42` resuelta renombrando la decisión de purga a `D-50`._
