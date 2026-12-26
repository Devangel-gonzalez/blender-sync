# CIERRE-FASE-4b — Limpieza de features heredadas (DD-49 · DD-50 · DD-51 · DD-52)

**Versión 1.0 · 2026-11-29 (cierre 19 dic) · Blender 5.2.0 LTS (fbe6228777e7) · Veredicto: CONFORME — FASE 4b CERRADA (VP-27 PASS, 5/5 bloques)**

Auditoría de cierre contra `ORDEN-FASE-4b.md` v1.1, SRS v2.6, TDD v4.24 y CK v1.54. Fase **sustractiva / behavior-preserving**, dedicada y anterior a la fase 5. Cadena de producción: `b48e30d` (`r1-fase-4`) → `98c1008` (`fase-4b-inicio`) → P4B-01 `d89b3cd` → P4B-02 `1b91867` (+02b `a5da3b8`) → P4B-03 `844932e` (+03b `d13c7e4`, +03c `0c0ced9`) → P4B-04 `4624902` → logs/VP-27 `2bd2592`. **Tag de cierre `r1-fase-4b`** sobre el commit de cierre (TDD v4.24 + SRS v2.6 + este CIERRE + hoja-evidencia), lo crea y pushea el mantenedor.

---

## 1. Criterios de aceptación — todos cerrados

| Criterio | Qué exige | Evidencia scripted | Evidencia interactiva (VP-27) | Estado |
|---|---|---|---|---|
| AC-F4b-01…04 (DD-49) | sin Admin Password; admin=host por lease; kick host-only; corona/icono sobre `authoritative`; server password y D-52/D-53 intactos; Join `clean_scene` incondicional | `test_fase1b` 113/113 (modelo CLIENT+lease) | bloque 1 PASS | ✅ |
| AC-F4b-05 (DD-51) | sin diálogo 🔓/`owner_set`/`lock`/`unlock`/`Right`/`RP_COMMON`/`recursive`; `porcelain.add` owner=Host; `can_publish` rol+owner | `test_live_sync` 140/140 (owner-only) | bloque 3 PASS | ✅ |
| AC-F4b-06 (DD-51 preservación) | ✖ visible+gateado D-49b (aviso en Cliente); revert/apply ambos; presencia intacta; **Cliente selecciona/mueve local**; sin botones de commit muertos; AnnotationTimer Host sin lock | `test_live_sync` guards + draw | bloque 3 PASS | ✅ |
| AC-F4b-07 (DD-52) | sin prop/toggle/rama `filter_owned`; lista = todos los nodos en ambos peers; `filter_name` y «Empty» intactos | sin residuo `filter_owned`/`owned_nodes` | bloque 4 PASS | ✅ |
| AC-F4b-08 (no regresión) | set completo verde tras cada tanda | 1b 113 / live_sync 140 / 1c 46 / 1d 22 / fase2 46 / fase3 10 / fase4 36 / cache 39 / repro 16(o7) | Host intacto | ✅ |
| AC-F4b-09 (SRS) | F1 marcado eliminado en SRS §4 | SRS v2.6 §4 + §3 (HER-02/DD-50) | — | ✅ |
| DD-50 (F1) | sin toggle F1 ni armado continuo; commit one-shot; **F2 intacto** (stream/overlay/handoff D-60) | `test_live_sync` 140/140 (F2 verde) | bloque 2 PASS | ✅ |
| VP-27 (gate) | dos peers, 5 bloques (DD-49/50/51/52 + desconexión) | set completo | **PASS 5/5** (`VP-27-4B-04.md`) | ✅ |

## 2. Verificación de código que sustenta el veredicto

1. **DD-49:** fuera `admin_password`/`is_admin`/`['admin']`/`A_PWD`/`-apwd`/`auth_type=="ADMIN"`; `Remote.is_host()` devuelve `authoritative`; kick gateado por `is_host()`; `host()` marca `authoritative`. Lease D-53 y PublicationPolicy D-52 intactos.
2. **DD-50:** fuera `global_live_sync`/`live_sync_nodes`/`SessionToggleLiveSync`/rama `is_live`; `draw_commit_control` siempre one-shot. Módulo `live_sync` (F2) intacto: `is_host`/`is_streaming`/`pose_stream_active`/`tick`/`shutdown`/overlays D-60.
3. **DD-51:** fuera `Right`/`RP_COMMON`/`lock`/`unlock`/`owner_set`/`bl_check_common`; `can_publish(node,username,host_peer)=host∧owner==username`; `porcelain.add` owner=`repository.username`. **Selección desvinculada de rights** (03b: `DynamicRightSelectTimer` ya no fuerza `hide_select` por ownership; el Cliente selecciona/mueve local). `disconnect_client` conserva `client_id` para el log (03c) y el aviso D-53.
4. **DD-52:** fuera `filter_owned`/`owned_nodes`; `filtered_node=list(graph.keys())`; `filter_name`/«Empty» intactos.
5. **INV-1:** ninguna tanda amplía la frontera de replicación; PRE-01/PRE-02 no se tocan.

## 3. Erratas integradas (letra siguiente, sin amend)

| Errata | Síntoma | Causa | Fix | Commit |
|---|---|---|---|---|
| 02b | `test_live_sync` 152/153 | `hasattr(bpy.ops.wm,…)` siempre True (proxy perezoso) | sonda `get_rna_type()` | `a5da3b8` |
| 03b | Cliente no selecciona + `test_fase1b` 25/26 | `hide_select` gateado por `is_node_readonly`; `can_publish` 4-arg en test | selección local + 3-arg | `d13c7e4` |
| 03c | `test_fase1b` 37/38 `NameError client_id` | P4B-03 quitó `client_id` con `reset_right` pero lo usa el log | restaurar `client_id` | `0c0ced9` |

## 4. Salvedades / fuera de alcance (no bloquean el cierre)

| Salvedad | Destino |
|---|---|
| PRE-01 (gate de commit por firma del Action) = DD-47 | **fase 5** |
| PRE-02 (BONE_DATA mínimo A+F+G) = DD-48 | **fase 5** |
| DD-05/DD-17 (constraints de hueso) | fase 7 |
| DD-27 (drivers) | fase 13 |
| KI-12 (replicar visibilidad) | fase 7 |
| DD-42 (nodo activo) | fase 5 |
| Enum `clients` registrado sin consumidor (lo vigila `test_registration`) | código muerto inocuo, no botón muerto |

## 5. Veredicto

**CONFORME.** Las cuatro features heredadas (admin password, Live Sync F1, rights/COMMON/lock-unlock, filter_owned) quedan eliminadas; ownership implícito=Host; F2, presencia, revert/apply, ✖ gateado y la selección/movimiento local del Cliente preservados. Arneses verdes y VP-27 PASS 5/5. **FASE 4b SELLADA** con el tag `r1-fase-4b`. La fase 5 (DD-14, DD-28, DD-42, DD-47, DD-48) NO se abre sin autorización explícita.