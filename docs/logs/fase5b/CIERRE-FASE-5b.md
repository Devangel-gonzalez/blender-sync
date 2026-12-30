# CIERRE-FASE-5b: lo que impedía hostear o entrar, y editar mientras el Cliente reproduce

**Versión 1.0 · 30 dic 2026 · Blender 5.2.6 LTS · Veredicto: CONFORME CON SALVEDADES**

Auditoría contra los criterios AC-F5B-01 a 36, SRS v2.9, TDD v4.31 y checklist v1.60. Inicio: `fase-5b-inicio` = `3d9682b`. Código final: `fdcfb3c`. Solo cambia la extensión; el wheel no se reconstruyó. El tag `r1-fase-5b` va sobre el commit de este documento.

## 1. Entregas

| Entrega | Commit    | Contenido                                                                                                            |
| ------- | --------- | -------------------------------------------------------------------------------------------------------------------- |
| P5b-01  | `535dd72` | Blender mínimo 5.2.3 LTS y retirada del código para Blender 4.x                                                      |
| P5b-02  | `62d9275` | Entradas de Geometry Nodes, grupos anidados, edición de grupos en sesión y nodos con lista de elementos              |
| P5b-03  | `f15111e` | Objetos emparentados a hueso o vértices, y drivers que leen algo que no es un objeto                                 |
| P5b-04  | `9444857` | Texturas externas en Windows, editor de vídeo, sonidos, altavoces, fuentes y archivos perdidos                       |
| P5b-05  | `111ff51` | Varias escenas, armatures sin huesos, copiar y deshacer, y ZIP sin documentos                                        |
| P5b-06  | `d291388` | Editar con el Host reproduciendo, escena al entrar, `Apply delay` a 0 y selección del Cliente tras Ctrl+Z en el Host |
| P5b-07  | `99d9a78` | Ctrl+Z en el Cliente sin cierres y borrado de todos los keyframes                                                    |
| P5b-07b | `ae5effe` | Línea de tiempo del Cliente al día, Ctrl+Z propio del Cliente y arrastre del rango de fotogramas                     |
| P5b-07c | `fdcfb3c` | Keyframe temporal sin parpadeo, fps del Cliente y Ctrl+Z rápido                                                      |

## 2. Criterios de aceptación

Cada entrega pasó además la prueba a mano del mantenedor y, después, la comparación de los datos del Host y del Cliente.

| Criterio                                                                                              | Evidencia                                                                                                                      | Estado             |
| ----------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------ |
| AC-F5B-01 · mínimo 5.2.3                                                                              | P5b-01: manifiesto, README y código                                                                                            | ✅                 |
| AC-F5B-02, 03 · entradas de Geometry Nodes, con todos sus tipos y al cambiarlas                       | P5b-02, `test_fase5b`                                                                                                          | ✅                 |
| AC-F5B-04 · entradas animadas o con driver, también en grupos anteriores a Blender 4.0                | P5b-02, `test_fase5b`                                                                                                          | ✅                 |
| AC-F5B-05 · grupos de nodos anidados                                                                  | P5b-02, `test_fase5b`                                                                                                          | ✅                 |
| AC-F5B-06 · Snow, Sprite y Rain se hostean sin tocarlos                                               | Snow y Sprite en P5b-02; Rain en P5b-03                                                                                        | ✅                 |
| AC-F5B-07 · tests en 5.2.3, 5.2.6 y 5.3.1                                                             | 11/11 en 5.2.3 y 5.2.6; en 5.3.1 fallan solo las 4 comprobaciones de M-18                                                      | ✅                 |
| AC-F5B-08 · documentos                                                                                | TDD v4.31, SRS v2.9, checklist v1.60                                                                                           | ✅ con este commit |
| AC-F5B-09 · objetos emparentados a hueso o a vértices                                                 | P5b-03, `test_fase5b`                                                                                                          | ✅                 |
| AC-F5B-10, 11 · texturas y vídeos externos con cualquier ruta, archivos perdidos y Find Missing Files | P5b-04, `test_fase5b`                                                                                                          | ✅                 |
| AC-F5B-12, 13 · editar un grupo en sesión y nodos con lista de elementos                              | P5b-02, `test_fase5b`                                                                                                          | ✅                 |
| AC-F5B-14 · drivers que leen escena, shape key, material, armature o malla                            | P5b-03. Los que leen propiedades personalizadas dependen de M-13 (fase 7)                                                      | ✅ con salvedad    |
| AC-F5B-15 · editor de vídeo, altavoces y fuentes                                                      | P5b-04. No llegan las tiras de máscara y de Movie Clip, los modificadores de tira ni los keyframes de velocidad (M-41, fase 7) | ✅ con salvedad    |
| AC-F5B-16, 17 · editar con el Host reproduciendo, y nada pendiente al parar                           | P5b-06: 17 ediciones con los dos reproduciendo, cada una en menos de 1 s                                                       | ✅                 |
| AC-F5B-18 · reproducir sin editar no envía nada                                                       | P5b-06: con 800 huesos, los mismos fps que antes                                                                               | ✅                 |
| AC-F5B-19 · selección del Cliente visible tras Ctrl+Z en el Host                                      | P5b-06, `test_fase5b`                                                                                                          | ✅                 |
| AC-F5B-20 · tests                                                                                     | P5b-06: `test_fase5b` 598                                                                                                      | ✅                 |
| AC-F5B-21, 22, 23 · escena del Host al entrar, y sin la escena vacía que sobraba                      | P5b-06, `test_fase5b`                                                                                                          | ✅                 |
| AC-F5B-24 · `Apply delay` a 0 (VP-12)                                                                 | 0,24–0,33 s hasta verse, 0,9 % de un núcleo en reposo y los mismos fps                                                         | ✅                 |
| AC-F5B-25 · un error se escribe una sola vez                                                          | P5b-06, `test_fase5b`                                                                                                          | ✅                 |
| AC-F5B-26, 27, 28 · Ctrl+Z en el Cliente sin cierres, borrado de todos los keyframes, y tests         | P5b-07: `test_fase5b` y sesiones reales                                                                                        | ✅                 |
| AC-F5B-29 · línea de tiempo del Cliente al día                                                        | P5b-07b: dibuja los 9 datos por segundo que llegan; antes, 16 de cada 56                                                       | ✅                 |
| AC-F5B-30 · Ctrl+Z devuelve lo propio del Cliente                                                     | P5b-07b: objetos, mallas, keyframes, copias, borrados, modificadores y huesos                                                  | ✅                 |
| AC-F5B-31 · tests y sesiones                                                                          | P5b-07b: `test_fase5b` 636; sesiones en Linux y en Windows                                                                     | ✅                 |
| AC-F5B-32 · arrastrar el rango de fotogramas                                                          | P5b-07b: el Cliente mantiene 24 de 24 fps; valor final 0,14 s después de soltar                                                | ✅                 |
| AC-F5B-33 · posar con el Cliente reproduciendo                                                        | P5b-07c: de unos 7 fotogramas repetidos por segundo a 0; de 9 a 19 poses por segundo                                           | ✅                 |
| AC-F5B-34 · fps del Cliente con algo seleccionado en el Host                                          | P5b-07c: de 14 a 29–30 fps con el rig seleccionado. Con sus 238 huesos seleccionados a la vez sigue bajando (M-24)             | ✅ con salvedad    |
| AC-F5B-35 · Ctrl+Z en el Cliente en menos de 0,2 s                                                    | P5b-07c: de 2,3 s a 0,10–0,20 s con el rig de referencia                                                                       | ✅                 |
| AC-F5B-36 · tests y keyframes temporales bien cerrados                                                | P5b-07c: 11/11; `test_fase5b` 669 (701 en 5.3.1); ninguno olvidado al deseleccionar                                            | ✅                 |

P5b-05 no tuvo criterios numerados. Sus puntos están en la descripción de la entrega y en `test_fase5b`.

**Recuentos finales de los arneses**: fase5b 669 · fase5 356 · live_sync 140 · 1b 113 · 1c 46 · 1d 22 · fase2 46 · fase3 10 · fase4 36 · cache 39 · repro 7.

## 3. Salvedades y destino

El detalle está en TDD §10.13 (enmienda v4.31) y en §20 del checklist. Ninguna la introdujo la fase 5b.

| Pendiente                                                                                                                            | Destino                     |
| ------------------------------------------------------------------------------------------------------------------------------------ | --------------------------- |
| Cliente lento con cientos de huesos seleccionados a la vez (M-24, en parte): 13 fps con el Host quieto y 5 con el Host reproduciendo | Fase del Dope Sheet en vivo |
| Asas alteradas (M-25) y arranque del Host que falla una de cada 64 veces (M-45)                                                      | Fase del Dope Sheet en vivo |
| Una escena borrada en el Host sigue en el Cliente (M-43)                                                                             | Fase 6                      |
| Resto del editor de vídeo (M-41), View Layers adicionales (M-42), caras duplicadas (M-46) y nodos del compositor (M-47)              | Fase 7                      |
| Un objeto de una colección instanciada, emparentado al mismo objeto que la instancia, impide hostear (M-44)                          | Fase 13                     |

## 4. Veredicto

**CONFORME CON SALVEDADES.** Se puede posar e insertar keyframes en el Host mientras la animación sigue corriendo en el Cliente, y el keyframe temporal sigue al Host sin parpadeo. Los casos de la fase que impedían hostear o entrar están corregidos. La fase 5b termina con el tag `r1-fase-5b`. La fase del Dope Sheet en vivo empieza con su propio tag de inicio, cuando sus criterios y sus textos estén aprobados.
