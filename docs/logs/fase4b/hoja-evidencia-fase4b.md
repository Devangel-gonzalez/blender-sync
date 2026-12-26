# Hoja de evidencia — FASE 4b (limpieza heritage DD-49…52)

_v1.0 · 2026-11-29 (19 dic) · Blender 5.2.0 LTS (fbe6228777e7) · Veredicto VP-27: PASS 5/5 · Tag `r1-fase-4b`._

## 1. Arneses por tanda (RESULT: PASS en todos)

| Arnés | base (b48e30d) | P4B-01 | P4B-02+02b | P4B-03+03b+03c | P4B-04 (cierre) |
|---|---|---|---|---|---|
| test_fase1b | 114 | 114 | 114 | **113** | **113** |
| test_live_sync | 166 | 166 | **153** | **140** | **140** |
| test_fase1c | 46 | 46 | 46 | 46 | 46 |
| test_fase1d | 22 | 22 | 22 | 22 | 22 |
| test_fase2 | 46 | 46 | 46 | 46 | 46 |
| test_fase3 | 10 | 10 | 10 | 10 | 10 |
| test_fase4 | 36 | 36 | 36 | 36 | 36 |
| test_fase4_cache | 39 | 39 | 39 | 39 | 39 |
| test_fase4_repro | 16 (real) / 7 (sint.) | 7 | 7 | 7 | 7 |

Notas: live_sync 166→153 (P4B-02 quita 13 checks de F1) →140 (P4B-03: −4 can_publish owner-only, −9 guards rights). 1b 114→113 (P4B-03 quita 1 check de enforcement `Right`). repro real 16 OMITIDO sin ruta `.blend` (7 sintéticos PASS). Ruido conocido sin novedad (SyntaxWarning, cache directory, NativeCommandError, WARNINGs PublicationPolicy/stranded).

## 2. VP-27 interactiva dos peers (`VP-27-4B-04.md`, commit `2bd2592`)

| Bloque | Contenido | Veredicto |
|---|---|---|
| 1 DD-49 | hostear/unir sin admin; corona/kick solo Host; Join limpia escena | PASS |
| 2 DD-50 | sin toggle F1; commit one-shot; F2 (Pose Live Sync) intacto | PASS |
| 3 DD-51 | sin 🔓; ✖ gateado (aviso Cliente); Cliente selecciona/mueve local; revert/apply ambos; presencia fluye | PASS |
| 4 DD-52 | sin «Only show owned»; lista completa ambos peers; filtro nombre + Empty | PASS |
| 5 Desconexión | desconectar peer no rompe servidor; sin promoción/rebind; log correcto | PASS |

## 3. Cadena de commits (verificada por GitHub API)

`b48e30d` (r1-fase-4) → `98c1008` (fase-4b-inicio) → `d89b3cd` (P4B-01) → `f6599d8`/`bf5e778` (wheel swap+logs) → `313fd21` (transcript) → `1b91867` (P4B-02) → `ea4e8b9` (transcript) → `a5da3b8` (02b) → `844932e` (P4B-03) → `d13c7e4` (03b) → `0c0ced9` (03c) → `a6b7840` (log 03c) → `4624902` (P4B-04) → `0082827` (log powershell) → `2bd2592` (VP-27 Todos PASS) → **commit de cierre + tag `r1-fase-4b`**.

## 4. Builds

| Tanda | wheel dev | extension ZIP |
|---|---|---|
| P4B-01 | sha `604341fc…` 66 414 B | 1 419 537 B |
| P4B-02 | (sin wheel) | 1 420 868 B |
| P4B-03 | rebuild + swap | 1 457 453 B |
| 03b | (sin wheel) | 1 457 453 B |
| 03c | rebuild + swap | 1 457 559 B |
| P4B-04 | (sin wheel) | 1 459 529 B |

## 5. Fuera de alcance (persisten)

PRE-01=DD-47 y PRE-02=DD-48 → fase 5. DD-05/DD-17→7, DD-27→13, KI-12→7, DD-42→5. VP-03 diferido. Borrado global automático RECHAZADO; material `real_plus_clean`.