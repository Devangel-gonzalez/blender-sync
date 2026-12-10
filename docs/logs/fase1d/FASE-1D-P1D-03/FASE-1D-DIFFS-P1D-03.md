# FASE 1D · Diffs P1D-03 para revisión

**Versión:** v1.3  
**Fecha:** 2026-11-28  
**Orden:** `ORDEN-FASE-1D.md` v1.0. Base: **`f009c8a`** (P1D-02b commiteado: fix C + arnés 22 checks).  
**Estado:** ABIERTA — pendiente aplicar + rebuild + arneses + VP-23 interactivo (**B decide**).

## Qué contienen

| Patch                  | Archivo       | Qué hace                                                                                                                                                                                                                                                                                                        |
| ---------------------- | ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `FASE-1D-P1D-03.patch` | `handlers.py` | OBS-F1D-01 / VP-23 B: cache `_stream_action_cache` por objeto. Durante streaming, commitea y publica el objeto + sus deps Action **solo cuando cambia la referencia al Action** (el 1er keyframe real crea un Action nuevo); si no cambia, `continue` (sin coste por frame). No toca `live_sync.py` ni el arnés |

## Contrato y restricciones respetadas

- Escenario A (sin Action): la referencia es siempre `None` → nunca se commitea durante streaming → **A intacto**.
- Scrub no cambia la referencia → sin commits extra → **no empeora OBS-F1D-02** (perf preexistente).
- `push_animation_dependencies` permite owner `COMMON` en Host → publica el Action nuevo.
- Fix C (`_on_end` siempre `_restore`) y arnés de 22 checks **intactos**.
- Toca raíz ⇒ **rebuild/reinstall del ZIP**.

## Verificación ya hecha (asistente)

- `py_compile handlers.py` → OK.
- `git apply --check` sobre base 02b → exit 0; el diff reproduce el archivo de trabajo.
- Ground-truth de logs debug 02b (DIARIO 042): en modo pose el Action nuevo no se stamp/registra porque el objeto no se commitea; al salir de pose el commit del objeto sí lo publica. Confirma el mecanismo que replica 03 dentro de pose.

## Cómo aplicarlos y probarlos (mantenedor)

**Re-extrae el patch de este ZIP** y sobrescribe el de `patches\`: el de la entrega anterior
(v1.2) tiene una línea de contexto de más y falla con `patch failed: handlers.py:31`.

```powershell
cd C:\Users\israe\Desktop\add-on-multi-user-v0.8.2
# tras extraer el ZIP a una carpeta temporal, sobrescribe el patch stale:
Copy-Item <carpeta-extraida>\patches\FASE-1D-P1D-03.patch patches\ -Force
git apply --check patches\FASE-1D-P1D-03.patch   # exit 0
git apply patches\FASE-1D-P1D-03.patch
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --factory-startup --command extension build
```

Arneses (esperado **22/22 · 166/166 · 113/113**, sin cambios):

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase1d.py 2>&1 | Tee-Object -FilePath docs\logs\fase1d\p1d-03.log
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_live_sync.py 2>&1 | Tee-Object -FilePath docs\logs\fase1d\p1d-03-regresion.log
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase1b.py 2>&1 | Tee-Object -FilePath docs\logs\fase1d\p1d-03-fase1b.log
```

```python
import bpy
obj = bpy.context.active_object
ad = obj.animation_data or obj.animation_data_create()
act = ad.action or bpy.data.actions.new("TestAction")
ad.action = act
if bpy.app.version >= (5, 0, 0):
    if not len(act.slots):
        act.slots.new("OBJECT", obj.name)
    ad.action_slot = None   # condición KI-09
```

Plan B (solo si `git apply` fallara): sobrescribir `handlers.py` con `archivos/handlers.py` del ZIP.

## Prueba interactiva VP-23 (mantenedor)

Preparación: dos Blender 5.2.0 LTS, mismo `.blend` (Rigify `metarig`), Host + Cliente conectados, Live Sync ON en ambos, extensión = build con 03. En el **Cliente**, Dope Sheet → **Action Editor** para leer el Action activo y sus keyframes; Consola del Sistema visible en ambos.

- **A (sin Action, confirmar sin keyear):** Host en pose sin Action; `G` → confirmar **sin** `I`; deseleccionar. Esperado en Cliente: `TL_pose_overlay_metarig` durante el drag y limpio al deseleccionar; sin parpadeo al salir/reentrar a pose. **PASS** si eso.
- **B (sin Action, keyframe real):** Host en pose sin Action; `G` → confirmar → `I` (Location). Esperado: **sin salir de pose**, el Cliente pasa a `metarig_acción` con el keyframe real y el temporal desaparece; el Host loguea `Live Sync: Action reference changed … publishing object + Action deps`. Al scrubear, los reales se mantienen. **PASS** si llega en pose y persiste; **FAIL** si el Cliente sigue con el temporal hasta salir de pose.
- **C (`action_slot=None`):** receta de siempre en Host; repetir A y cambiar de hueso. Esperado en Cliente: temporal creado, sin escritura en `slots[0]` de `TestAction`, sin huérfano del hueso anterior, limpieza al deseleccionar. **PASS** si eso. (OBS-F1D-02 perf no se evalúa aquí.)

**VP-23 = PASS** solo si A + B + C pasan. Devolver `PASS`/`FAIL` por escenario + qué se vio en el Action Editor del Cliente; para B, el fragmento de consola Host con la línea `Action reference changed …`.

Commit (solo cuando VP-23 quede verde):

```powershell
git add handlers.py docs/logs/fase1d/p1d-03*.log
git commit -m "P1D-03: handoff del Action nuevo durante streaming (VP-23 B)"
git push
```

## Evidencia pendiente de contrastar

- [ ] Scripted 22/22 · 166/166 · 113/113 (`p1d-03*.log`).
- [ ] A PASS · B PASS (Action real en pose + persiste al scrub) + log Host · C PASS.
- [ ] Commit 03 y propuesta de cierre 1d + tag (solo con autorización del mantenedor).

## Errata

- **v1.1:** §4 como paso a paso demasiado extenso; descartado por el mantenedor (undo).
- **v1.2:** reformateado al estilo de `FASE-1B-DIFFS-P1B-06/07/08` (compacto y sin ambigüedad). Sin cambios de código.
- **v1.3:** el patch v1.2 fallaba (`patch failed: handlers.py:31`) porque se generó contra una base con una línea en blanco de más respecto al blob real de `f009c8a`. **Patch regenerado contra el blob exacto de `f009c8a`**; `git apply --check` → exit 0 y el aplicado reproduce el archivo de trabajo. Re-extraer el patch de este ZIP (sobrescribe el stale). Sin cambios de lógica.
