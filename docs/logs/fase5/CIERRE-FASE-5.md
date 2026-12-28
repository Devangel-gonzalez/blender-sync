# CIERRE-FASE-5: idempotencia, datos de hueso y rendimiento del Host

**Versión 1.0 · 28 dic 2026 · Blender 5.2.6 LTS · Veredicto: CONFORME CON SALVEDADES (VP-28 PASS con salvedades)**

Auditoría contra `ORDEN-FASE-5.md`, SRS v2.7, TDD v4.28 y checklist v1.57. Inicio: `fase-5-inicio` = `de15ac8`. Código final: `e9c3f4e`. Solo cambia la extensión; el wheel no se reconstruyó. El tag `r1-fase-5` va sobre el commit de este documento.

## 1. Entregas

| Entrega | Commit | Contenido |
|---|---|---|
| P5-01 | `25524fa` | Datos mínimos de hueso (DD-48) |
| P5-01b, c, d | `303a5bb`, `db731b4` | Constraints de hueso con sus targets (DD-17) |
| P5-01e | `805c2dd` | Propiedades personalizadas de hueso y orden de los drivers |
| P5-01f, g | `c07a221`, `8a35803` | Targets de Armature, Action de Action y curvas de influencia |
| P5-02 | `9ee04a7` | Nodo activo y textura que muestra Solid (DD-42) |
| P5-03 | `77f19fa` | Orden de los pesos (DD-28) |
| P5-04 | `d9d00e4` | El Cliente no reescribe lo que ya es igual (DD-14) |
| P5-05, P5-05b | `6dac919`, `939e071` | El Host solo compara y envía lo que cambió, y no publica mientras cambia el fotograma (DD-47) |
| P5-06 | `c1581c9` | Forma de los huesos, asas Bézier, envío al soltar y keyframes temporales |
| P5-07 | `e9c3f4e` | Cambios de objeto y armadura con algo seleccionado (H-04) |

## 2. Criterios de aceptación

| Criterio | Evidencia | Estado |
|---|---|---|
| AC-F5-01 · datos de hueso y constraints | VP-28 A, B, E y G; `test_fase5` | ✅ |
| AC-F5-02 · nodo activo en Solid | VP-28 A, B y F | ✅ |
| AC-F5-03 · orden de pesos | VP-28 A, B, F y G, después de tres reconexiones en A y B | ✅ |
| AC-F5-04 · no reescribir lo idéntico | `test_fase5`. Cubre objetos, armaduras, mallas, materiales y Actions; el resto de tipos pasa a la fase 9 | 🟡 Parcial, aceptado el 28 dic |
| AC-F5-05 · Host fluido con muchos huesos animados | 0,057 s por fotograma con 238 huesos y 0,040 s con 500; keyframes en vivo en VP-28 C1. El filtro va en `compute_delta` y no en `needs_update` | ✅ con desviación aprobada |
| AC-F5-06 · una sola noción de contenido igual | `bl_types/unchanged.py` | ✅ |
| AC-F5-07 · no romper lo anterior | VP-28 C y D | ✅ |
| AC-F5-08 · tests | 1b 113, live_sync 140, 1c 46, 1d 22, fase2 46, fase3 10, fase4 36, cache 39, repro 7 y 16, fase5 356 | ✅ |
| AC-F5-09 · documentos | TDD v4.28, SRS v2.7, checklist v1.57 | ✅ con este commit |

## 3. Salvedades y destino

Ninguna la introdujo la fase 5. El detalle está en TDD §10.13 (enmienda v4.28) y en §20 del checklist.

| Defecto | Destino |
|---|---|
| Geometry Nodes con entradas expuestas impide hostear (M-12) | Fase 5b |
| Grupos de nodos anidados impiden entrar al Cliente (M-20) | Fase 5b |
| Objetos emparentados a un hueso (M-21) | Fase 5b |
| Texturas externas con ruta relativa en Windows (M-28) | Fase 5b |
| Retraso del Cliente con muchos huesos seleccionados (M-24) y asas alteradas (M-25) | Inicio de la fase del Dope Sheet en vivo |
| M-13, M-14, M-15, M-17, M-19, M-22, M-29 y colecciones y colores de hueso | Fase 7 |
| Objeto sin animación que se queda movido | Fase 8 |
| Resto de DD-14, segundo cálculo durante el scrub (P-05), M-16 y M-26 | Fase 9 |
| Comprobar auto-key (RB-11) | Fase 9b |
| M-18, M-23 y M-27 | Fase 13 |

## 4. Veredicto

**CONFORME CON SALVEDADES.** El rig, los pesos y la animación llegan iguales al Cliente, los materiales también salvo los casos de la tabla, y el Host se mantiene fluido con cientos de huesos animados. La fase 5 termina con el tag `r1-fase-5`. La fase 5b empieza con el tag `fase-5b-inicio`, que pone el mantenedor.
