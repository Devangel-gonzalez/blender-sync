# RG-06 · Veredicto de cadencia live (fase 1b)

**Fecha de análisis:** 2026-11-28 (mediciones del mantenedor: 2026-12-06)
**HEAD medido:** `b3b31e8` · módulo `bl_ext.user_default.true_level_playblast.live_sync`
**Base de comparación:** `docs/logs/medicionestemp/` (pre-1b, 2026-11-20) · módulo `bl_ext.user_default.multi_user.live_sync`
**Evidencia:** 14 `.jsonl` en este directorio (7 host + 7 client), commiteados en `b3b31e8`.
**Herramienta:** `rg06/medicion_livesync.py` (ZIP P1B-08; solo observación, no runtime).

> Análisis derivado por el asistente a partir de los `.jsonl` reales del mantenedor.
> Los `.jsonl` son la evidencia primaria; este documento es el contraste.

## Método

Se agregaron los buckets por segundo (`"n"`) de todos los `.jsonl`, separando host y
cliente, y se compararon medianas (robustas ante pausas/scrub) entre base y HEAD.
Criterio RG-06: la puerta de publicación / InteractionRegistry no debe empeorar de
forma medible la cadencia del canal live.

## Resultado

| Métrica (mediana por segundo) | Base pre-1b | HEAD `b3b31e8` | Veredicto |
|---|---|---|---|
| Host `broadcasts`/s | 9 | 9 | igual |
| Cliente `arrivals`/s | 9 | 9 | igual |
| Cliente `feed_gap_ms_max` | 109.7 ms | 110.7 ms | igual (~110 ms) |
| Cliente `tick_ms` | 9.49 ms | 7.86 ms | mejor |
| Cliente `drain_ms` | 7.17 ms | 5.87 ms | mejor |
| Cliente `apply_ms` | 3.43 ms | 2.66 ms | mejor |
| Cliente `write_pose_ms` | 2.35 ms | 2.35 ms | igual |
| Host `tick_ms` | 17.50 ms | 12.16 ms | mejor |
| `outbound_max` (mediana) | 1 | 1 | igual |
| `arrival_burst_max` (mediana) | 1 | 1 | igual |

- Sin buckets en cero (sin stalls): mínimo host `broadcasts`=1, cliente `arrivals`=5.
- Los costes por tick en el cliente son iguales o menores en HEAD.
- El nombre de módulo confirma que la medición HEAD corrió sobre Playblast
  (`true_level_playblast`), no sobre el `multi_user` original.

## Veredicto

**RG-06: PASS.** Cadencia live preservada; sin regresión medible atribuible a 1b.
