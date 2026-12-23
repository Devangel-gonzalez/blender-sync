# CIERRE-FASE-4 — Imágenes empaquetadas y caché por peer (DD-13 + DD-06 · DEF-03)

**Versión 1.0 · 2026-11-29 (cierre 19 dic) · Blender 5.2.0 LTS (fbe6228777e7) · Veredicto: CONFORME — FASE 4 CERRADA (VP-26 PASS con salvedades)**

Auditoría de cierre contra `ORDEN-FASE-4.md` v2.0, SRS v2.3, TDD v4.21 y CK v1.48. Cadena: `999e593` (`r1-fase-3`) → **`af955fc`** (commit de progreso, 95 ficheros, +15 111/−55) → **`<cierre>`** (TDD v4.21 + este CIERRE + reporte VP-26), tag **`r1-fase-4`** sobre el commit de cierre. El commit y el tag los ejecuta el mantenedor.

---

## 1. Criterios de aceptación — todos cerrados

| Criterio | Qué exige | Evidencia scripted | Evidencia interactiva (VP-26 sesión 2) | Estado |
|---|---|---|---|---|
| AC-F4-01 (DD-13) | packed inline por UUID de `Image`, sin caché ni nodo de fichero | `test_fase4` 17/17 (P4-01c) | obs 1: 33/33 empaquetadas, texturas en sus nodos | ✅ |
| AC-F4-02 (DD-13) | packed sin filepath original; sin `WindowsPath` sin UUID, sin espacio final, sin eco | `test_fase4` check 12 | obs 1/12: sin ecos duplicados | ✅ |
| AC-F4-03 (DD-06) | subárbol `<hash_endpoint>/<username>/` sin pid, nombre por hash, escritura atómica | `test_fase4_cache` 39/39 | obs 6: subárbol `2a40238ff860041b/Cliente` | ✅ |
| AC-F4-04 (DD-06, INV-3) | purga al cierre solo de escrituras propias; dos peers no se borran entre sí | `test_fase4_cache` | obs 9: `purged 0 (3 kept)` con peer vivo; ajeno intacto | ✅ |
| AC-F4-05 (repro real) | Host intacto, packed correctas en Cliente, sin mutación del `.blend` | `test_fase4_repro` 16/16 (32 packed inline, bytes idénticos) | obs 1: Host intacto; **código: el add-on nunca guarda el `.blend`** | ✅ |
| AC-F4-06 (no regresión) | Host intacto + set completo | 166/114/46/22/46/10 PASS | obs 12: adopción 1/476/0, sin `.001` nuevos | ✅ |
| AC-F4-07 v1.3 (DEF-06/07) | clear sin sesión = base local + raíz/logs + dirs vacíos; vivos conservados y reportados; con sesión bloqueado | `test_fase4_cache` 39/39 | obs 7: botón deshabilitado con sesión; obs 8: `purged 5`, base vacía; obs 9: `3 kept` | ✅ |
| AC-F4-08 (DD-44) | `image_user` transportado y restaurado (5 campos, guarda por campo) | `test_fase4` 6/6 (6200/1/5961/✓/✓) | obs 3: «valores iguales al Host» | ✅ |
| AC-F4-10 (DEF-05) | clave de endpoint real (remote>preset>host_port); dos endpoints ⇒ dos subárboles | `test_fase4_cache` 4/4 | obs 6: hash `2a40238ff860041b` ≠ constante buggy `19e89348f2a9d5f3`; dos endpoints scripted | ✅ |
| AC-F4-11 (DEF-08) | estado local por vista (ojo/exclude) preservado ante unlink/re-link; no replica visibilidad | `test_fase4` 4/4 entre oleadas + load completo (P4-05e) | obs 5: ojo local del Cliente preservado tras update; unhide no revertido | ✅ |
| VP-26 (gate) | dos peers, `.blend` real + caso limpio; packed, caché por peer, Host intacto, informe | repro 16/16 + set completo | **PASS con salvedades** (12 observaciones, reporte contrastado con logs y código) | ✅ |

**DEF-09** (regresión grave de P4-05c: Cliente no conectaba por TypeError de firma del guard) corregida en P4-05d y confirmada: obs 4, log del Cliente `Adoption complete: 1 adoptados, 476 creados, 0 renombrados`, `connected`, sin TypeError ni «Exiting session».

## 2. Verificación de código que sustenta el veredicto

1. **El add-on nunca guarda el `.blend`**: no hay `save_mainfile`/`save_as_mainfile`/`wm.save` en producción. El evento `blend.writefile` (clipboard flag) del log del Host es **externo** (save/autosave del mantenedor, que usó el original en vez de la copia), **no** mutación por replicación ⇒ INV-1/AC-F4-05 se mantiene.
2. **El log `multiuser_*.log` se crea solo al iniciar sesión** (`setup_logging()` llamado únicamente en `SessionHostOperator.execute` y `SessionJoinOperator.execute`). Por eso el momento C (cerrar todo, reabrir solo el Cliente **sin sesión**, pulsar clear) da `purged 5` con **0 kept** y base vacía: no hay log vivo que conservar. Es **correcto**; la expectativa «1 kept» de la guía asumía una sesión iniciada.
3. **El mecanismo `kept` sí se ejercita** en obs 7/9: tercera instancia desconectada con Host+Cliente vivos ⇒ `purged 0 (3 kept: open in a live process)` (DEF-07, `operators.py:953-956`, `cache.py:390-406`).

## 3. Salvedades (no bloquean el cierre)

| Salvedad | Clasificación | Destino |
|---|---|---|
| Solid>Plano>Textura pinta el nodo activo, no el correcto | DD-42 (nodo activo no replicado) | **fase 5** |
| Objeto oculto con ojo en el Host llega visible al Cliente | KI-12 (replicar visibilidad por vista) | **fase 7** |
| Tabla `image_user` §4 sin números concretos del Cliente (___) | evidencia incompleta, cubierta scripted 6/6 | anotar; opcional registrar valores |
| Dos endpoints sin subárboles visibles en el interactivo | proyecto packed sin escrituras externas en esa corrida; scripted 4/4 lo cubre | anotar; opcional re-check dirigido |
| Sonda §1.5 ejecutada sin commit/publish | el Host no exportó a caché; la dep del mp4 ya ejercitó la transferencia al Cliente | anotar |
| 33 packed (mantenedor) vs 32 (repro); fecha 19 dic vs logs 21 dic | discrepancias menores de conteo/fecha | anotar, no bloquea |
| Host usó el original + evento de escritura | externo al add-on (nunca guarda); confirmar save/autosave propio | usar la copia en futuras pruebas |

## 4. Conformidad con el plan

- **Alcance respetado**: solo DD-13/DD-06 (+DD-43/DD-44, DEF-05/06/07/08/09). DD-42→fase 5, KI-12/DD-05/DD-17→fase 7, DD-27→fase 13, VP-03 diferido. Sin ampliar la frontera de replicación.
- **INV-3 intacto**: ningún peer remoto escribe en la base local; borrado global automático **rechazado**; clear manual acotado (C-lite v1.3).
- **Transferencia legítima intacta**: objetos nuevos del Host llegan al Cliente sin duplicados (adopción 1/476/0).
- **Convenciones**: criterios antes del parche; patch corregido ⇒ letra siguiente (d→e); apply con `patches\<nombre>.patch`; sin volteos sin evidencia; commit de progreso autorizado explícitamente antes de VP-26 (DIARIO 146), tag solo con VP PASS.
- **Desviaciones aprobadas**: commit de progreso antes de VP-26 (autorización explícita del mantenedor); expectativa «ojo del Host preservado» corregida a «estado local del Cliente» (DIARIO 148); expectativa «1 kept» del momento C matizada por el código (DIARIO 149).

## 5. Tandas de la fase 4

P4-01/01b/01c (DD-13) · P4-02 (DD-06) · P4-03/03b/03c (repro + guía) · P4-04/04b (C-lite + DD-43) · P4-05/05b/05c/05d/05e (DD-44, DEF-05/06/07/08/09). Medición final P4-05e: imagen **36/36**, caché **39/39**, set **166/114/46/22/46/10**, repro **16/16**. Build de producción P4-05d **1 348 199 B** (e solo tests).

## 6. Cierre administrativo

- TDD **v4.21** (fase 4 CERRADA, DEF-03 cerrado, VP-26 ejecutada, §10.10).
- CK **v1.48** (VP-26 ❌→✅, §19 fase 4 CERRADA, VP pendientes 16→15; trabajo ✅101/🟡8/❌62/⚪10, 234+26+22=282).
- ORDEN-FASE-4 **v2.0**, hoja-evidencia-fase4 **v2.0**, ANCLA **v1.134**, DIARIO **149**.
- `verificar_docs.py` → **TODO CORRECTO**.
- Commit de cierre (TDD v4.21 + este CIERRE + reporte VP-26) + tag **`r1-fase-4`**: los ejecuta el mantenedor (`FASE-4-DIFFS-CIERRE.md`).

**FASE 4 CERRADA.** Siguiente fase solo con autorización explícita del mantenedor (roadmap: fase 5 = DD-14/DD-28/DD-42).
