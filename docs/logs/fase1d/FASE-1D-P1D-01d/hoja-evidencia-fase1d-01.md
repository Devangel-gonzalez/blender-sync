# FASE 1D · HOJA DE EVIDENCIA DEL MANTENEDOR

> ORDEN-FASE-1D v1.0 §3/§4. Rellenar con **resultados reales**; no se commitea
> evidencia inventada ni se declara PASS sin salida real. Lo interactivo se
> registra como `PASS (mantenedor)` con tu confirmación.
>
> **Leyenda:** `[x]` = evidenciado con salida real · `[~]` = parcial · `[ ]` = pendiente.

```text
FASE 1D · EVIDENCIA
Fecha:                2026-11-28 (actualizar al ejecutar VP-23)
Blender:              5.2.0 LTS (hash fbe6228777e7)
Tag fase-1d-inicio:   52ed5cab1de66a503ddf280465efc5d5dd674997 (ligero)
HEAD probado:         worktree con P1D-01 + 01b + 01c + 01d aplicados (sin commitear)

[x] Arnés test_fase1d.py            (docs\logs\fase1d\p1d-01.log, tras 01d)
    RESULT: PASS (20/20)
    AC-F1D-01: ok (Action temporal + slot + keyframe en frame del Host)
    AC-F1D-02: ok (action_slot=None -> NO escribe en slots[0]; original intacto/restaurado)
    AC-F1D-03: ok (con Action utilizable -> idéntico, sin temporal)
    AC-F1D-04: ok (end/cancel/confirm-sin-key -> temporal eliminado, action restaurado)
    AC-F1D-06: ok (cleanup / invalidate_overlays descartan temporal)
    AC-F1D-07: ok (multi-hueso comparte 1 temporal; sobrevive hasta el último)
    AC-F1D-08: ok (temporal fuera del grafo del repositorio)

[x] Arnés test_live_sync.py         (docs\logs\fase1d\p1d-01-regresion.log)
    checks: 166 · PASS 164 (paridad esperada)
    fallos: 2 preexistentes de confirm ("curves we created are removed on confirm",
            "confirm leaves no orphan keyframe"); NO son de D-60
    checks D-60 nuevos: ok (temp keyframe + removed/restored)

[x] Arnés test_fase1b.py            (docs\logs\fase1d\p1d-01-fase1b.log)
    RESULT: PASS (113/113) · sin regresión

[ ] VP-23 dos peers (interactivo)   PENDIENTE — ver protocolo abajo
    Escenario A (sin Action, confirmar sin keyear + deseleccionar): `PASS`.

    Escenario B (sin Action, keyframe real del Host):
    Primer intento: `FAIL`. Explicacion: Esto fue lo que observé; En el Host cuando entras en modo pose en la armadura (en este caso estoy usando un humano de Rigify) `metarig`, en el cliente en el resumen del Dope Sheet aparece [Cliente: Resumen > metarig > TL_pose_overlay_metarig > [thigh.L, hand.L] (El hueso o los huesos seleccionados)] hasta aqui todo correcto. Cuando el Host inserta un keyframe (I → Location/Rotation), en el host el Dope Sheet se genera [Host: Resumen > metarig > metarig_acción > [thigh.L, hand.L]], en el cliente no se inserta el keyframe real, asi que mientras el Host este en modo pose en la armadura el Dope Sheet del cliente permanece [Cliente: Resumen > metarig > TL_pose_overlay_metarig > [thigh.L, hand.L] (El hueso o los huesos seleccionados)] y solo se transmiten los overlays de los huesos seleccionados pero no los reales. Ahora, y aqui es donde se pone mas interesante, si el host sale del modo pose, el action del cliente se limpia y solo queda [Cliente: Resumen], pero si el host vuelve a entrar en modo pose, entonces el Dope Sheet del cliente se convierte en [Cliente: Resumen > metarig > metarig_acción > [thigh.L, hand.L] (Los keyframes reales) + (Los overlays de los huesos seleccionados)] y aqui es donde el addon se comporta bien, y si el host inserta keyframes reales, si se transmiten al cliente.
    Segundo intento: `FAIL`. Explicacion: El comportamiento es exactamente igual que en primer intento, si posas e insertas keyframes reales, estos no aparecen en el cliente, solo aparecen los overlays y se mantiene `TL_pose_overlay_metarig`, si sales del modo pose, en el cliente desaparece el Action, si el host vuelve a entrar en modo pose en la misma armadura, el action del cliente pasa a nombrarse `metarig_acción` (igual que el host) y recibe los keyframes reales, tantos los que ya habian quedado establecidos por el host como los nuevos entrantes. No hay diferencia de comportamiento respecto al primer intento.

    Escenario C (Action con action_slot=None): `FAIL`. Explicacion: Si se transmiten las transformaciones, pero despues de transformar y confirmar (sin insertar keyframe), al seleccionar otro hueso, en el cliente queda el keyframe temporal huerfano del hueso anterior. Solo pasa en este escenario.

    VP-23: FAIL (parcial: A PASS · B FAIL · C pendiente) — mantenedor
```

## Veredicto del asistente sobre VP-23 (28 nov 2026)

- **A: PASS.** El ciclo temporal→limpieza funciona en interactivo.
- **B: FAIL (observado).** El primer keyframe real que **crea** un Action nuevo en el
  Host no llega al Cliente mientras el Host permanece en modo pose; el handoff durable
  solo ocurre al salir/reentrar de modo pose. **Causa raíz (hipótesis contrastada con
  código):** la canalización de publicación existente suprime/retrasa el commit del
  objeto/armadura y el registro de la dependencia Action nueva durante streaming/modo
  pose (`handlers.on_scene_update`, filtro `is_armature/is_object` durante streaming y
  `push_animation_dependencies` solo si `is_live`). El nodo Action nuevo no existe en el
  grafo hasta un commit no-streaming (cambio de modo). **Es una limitación preexistente
  de la cadencia de publicación, NO una regresión de D-60:** el lado Cliente de D-60
  (invalidar overlay al recibir el apply durable) sí funciona (se ve al reentrar).
  Registrado como **OBS-F1D-01**. Decisión de alcance pendiente del mantenedor.
- **C: pendiente.** Receta para generar `action_slot=None` en el Host (consola Python de
  Blender, con la armadura activa):
  ```python
  import bpy
  obj = bpy.context.active_object           # la armadura (metarig)
  ad = obj.animation_data or obj.animation_data_create()
  act = ad.action or bpy.data.actions.new("TestAction")
  ad.action = act
  if bpy.app.version >= (5, 0, 0):
      if not len(act.slots):
          act.slots.new("OBJECT", obj.name)
      ad.action_slot = None                 # <- condición KI-09
  ```
  Con eso, repite el escenario A: el Cliente debe crear su temporal y **no** escribir en
  `slots[0]` del Action original.

## Cómo llenar VP-23 (campo por campo)

Prepara dos instancias Blender 5.2.0 LTS (Host + Cliente) con la extensión rebuilt
(tras 01d). Conecta el Cliente al Host.

- **Escenario A:** en el Host, armadura **sin Action**. Selecciona un hueso, G/R/S,
  **confirma sin insertar keyframe**, deselecciona. En el Cliente observa: durante el
  drag aparece la pose (Action temporal `TL_pose_overlay_*`); al deseleccionar el
  temporal **desaparece** y la armadura vuelve a su estado previo. Anota `PASS`/`FAIL`.
- **Escenario B:** igual pero el Host **inserta un keyframe real** (I → Location/Rotation).
  El Cliente debe recibirlo por porcelain y la pose queda **permanente** (ya no es
  temporal). Anota `PASS`/`FAIL`.
- **Escenario C:** Host con Action existente pero `action_slot=None` (p.ej. Action
  duplicada sin slot asignado). Repite A. El Cliente debe crear su temporal y **no**
  escribir en `slots[0]` del Action original. Anota `PASS`/`FAIL`.
- **VP-23:** `PASS` solo si A, B y C son `PASS`; si alguno falla, `FAIL` + descripción.

Tu confirmación textual de A/B/C cuenta como evidencia (`PASS (mantenedor)`); no hace
falta captura de pantalla, pero sí los valores observados (aparece/desaparece/permanente).

## Re-prueba B (decisión «retest», sin código)

1. Host+Cliente conectados (extensión rebuilt tras 01d). Host en modo pose, armadura sin Action.
2. Selecciona hueso, G/R/S, confirma sin keyear. Cliente muestra temporal.
3. Inserta keyframe real (I → Location/Rotation). Host muestra Action real.
4. **Deselecciona el hueso** (fin de overlay). Observa el Cliente:
   - ¿aparece el Action real con el keyframe y desaparece `TL_pose_overlay_*`? ¿queda permanente?
   - Si SÍ → B `PASS` con nota: «la permanencia llega en el commit de deselección, no durante el drag».
   - Si NO → anota qué ves; B sigue `FAIL` y se evalúa fix (P1D-02) o documentar+carve-out.
5. (Opcional) si con deselección no basta, prueba salir de modo pose y anota el contraste.

## Traza de erratas (todas aplicadas y re-verificadas)

| Tanda            | Defecto                                            | Fix                                               |
| ---------------- | -------------------------------------------------- | ------------------------------------------------- |
| P1D-01 v1.0→v1.1 | layout/comandos sin convención                     | `patches/`+`archivos/`, comandos `comandos.md`    |
| P1D-01b          | arnés sin `ID.uuid`; `action_slot` con action=None | declarar uuid; restaurar slot solo con Action     |
| P1D-01c          | `.find(path, 0)` posicional (Blender 5.x)          | `index=0` keyword                                 |
| P1D-01d          | conteo refs multi-hueso (2º hueso no registrado)   | registrar usuario si `action is record["action"]` |
