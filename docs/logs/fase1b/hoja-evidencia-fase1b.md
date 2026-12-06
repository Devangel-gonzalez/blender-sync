# FASE 1B · HOJA DE EVIDENCIA DEL MANTENEDOR

> ORDEN-FASE-1B v1.2 §12. Rellenar con **resultados reales**; no se commitea
> evidencia inventada ni se declara PASS sin salida real. Los campos ya
> contrastados por el asistente vienen pre-rellenos; completar el resto.
>
> **Leyenda:** `[x]` = evidenciado con salida real · `[~]` = parcial (parte
> evidenciada, parte pendiente) · `[ ]` = pendiente de prueba/registro real.

```text
FASE 1B · EVIDENCIA
Fecha:                2026-11-28 (actualizar al ejecutar)
Blender:              5.2.0 LTS (hash fbe6228777e7)
Backend GPU:          (rellenar)
Commit base / tag fase-1b-inicio:  69b9a1c
Commit HEAD probado:  b3b31e8 (RG-06, módulo true_level_playblast); tandas 01-07 = 7b677f0

[x] Arnés test_live_sync.py base r1-fase-01
    checks: 166
    fallos: 2 (preexistentes overlay: "curves we created are removed on confirm",
              "confirm leaves no orphan keyframe")

[x] Arnés test_live_sync.py HEAD 1b
    checks: 166
    fallos nuevos: 0 (paridad 164/166, mismos 2 preexistentes)

[x] Arnés test_fase1b.py
    RESULT: PASS (113/113)
    AC-F1B fallidos: ninguno

[x] VP-16 servidor forjado   (vp16-forged.log, 25/25, commit a6021dd)
    viewer Commit: rechazado antes de commit/broadcast
    viewer Node (nuevo / existente): rechazado; owner intacto
    viewer Delete: rechazado antes de aplicar/reenviar
    viewer Right: no cambia ownership
    viewer ServerSnapshot INIT / SET: REJECTED / descartado sin efecto
    viewer metadata prohibida: descartada; grafo intacto
    ADMIN sin lease: NO autoritativo
    lease incorrecto: NO gana autoridad
    controles Host (publica / Delete / INIT): aplicado/reenviado; INIT ACCEPTED
    tras perder Host (sin promoción): nadie autoritativo; viewer sigue rechazado
    VP-16: PASS

[x] VP-17 paridad de pose
    captura base:  vp17-base.json (9 mensajes, r1-fase-01 d62755a)
    captura HEAD:  vp17-head.json (9 mensajes, 7b677f0)
    diferencias:   0 (VP17-PARITY: OK)

[x] VP-21 presencia no invasiva   (arnes-p1b05.log / arnes-p1b07.log, dinámico)
    frame local antes: 7
    frame remoto recibido: 42 (UpdateUserMetadata) y 99 (UpdateClientsState)
    frame local después (debe seguir = antes): 7 (no se mueve)
    snap explícito probado: activo SÍ sigue 42; al desactivar, CANCELLED

[x] Dos peers localhost   (confirmado por el mantenedor: ejecutado, PASS)
    AC-F1B-M1  (Host habilita, Cliente conecta / snapshot): PASS (mantenedor + servidor-p1b03.log)
    AC-F1B-M2  (Host transforma hueso -> preview live en Cliente): PASS (mantenedor)
    AC-F1B-M3  (Host inserta/borra keyframe -> durable por porcelain): PASS (mantenedor)
    AC-F1B-M4  (Cliente commit/✖/ desde UI -> aviso, sin publicar): PASS (mantenedor)
    AC-F1B-M6  (Cliente scrub/reproduce -> no se pausa ni mueve por presencia): PASS (mantenedor)
    AC-F1B-M8  (snap to user time explícito -> voluntario y reversible): PASS (mantenedor)
    AC-F1B-M9  (Cliente navega/selecciona/Modo Pose -> no publica escena): PASS (mantenedor)
    AC-F1B-M10 (preset localhost -> flujo local no se rompe): PASS (mantenedor)

[x] Dos peers LAN   (confirmado por el mantenedor: ejecutado, PASS)
    AC-F1B-M1  (conexión/snapshot): PASS (mantenedor)
    AC-F1B-M2  (preview live): PASS (mantenedor)
    AC-F1B-M3  (durable porcelain): PASS (mantenedor)
    AC-F1B-M5  (ruta forjada de grafo -> servidor rechaza): PASS (mantenedor; refuerzo VP-16)
    AC-F1B-M11 (flujo LAN no se rompe): PASS (mantenedor)

[x] Regresión RG-01…RG-11   (todo PASS)
    RG-01 (Host transforma hueso -> llega al Cliente): PASS (= M2, mantenedor)
    RG-02 (seleccionar hueso sin curvas crea temporal + curvas): PASS (regresión: temp keyframe / curves created)
    RG-03 (deseleccionar limpia temporal y curvas): PASS (regresión: curve back to original / no orphaned tracking)
    RG-04 (insertar/borrar keyframes por porcelain sin toggles F1): PASS (= M3, mantenedor)
    RG-05 (Cliente sí puede seleccionar): PASS (regresión selección + M9 mantenedor)
    RG-06 (cadencia live no empeora): PASS (medición HEAD b3b31e8 vs base medicionestemp;
        broadcasts/arrivals mediana 9/s en ambos; feed_gap mediana ~110 ms; coste por tick igual o menor;
        14 jsonl en docs/logs/fase1b/RG-06/, módulo true_level_playblast.live_sync)
    RG-07 (snapshot inicial Host con/sin admin password; autoridad por lease): PASS (servidor-p1b03.log + M1 mantenedor)
    RG-08 (snapshot/fetch del Cliente funciona): PASS (servidor-p1b03.log snapshot done)
    RG-09 (presence widgets siguen actualizándose): PASS (VP-21 + M6 mantenedor)
    RG-10 (undo/redo Cliente resuelve punteros sin publicar Delete): PASS (regresión: reload reuse slots / prune)
    RG-11 (los 2 fallos preexistentes del overlay siguen siendo los mismos): PASS (164/166 == base)

Observaciones preexistentes nuevas:  (SyntaxWarning preferences.py:34/35,
    "Failed to create default cache directory", NativeCommandError PowerShell;
    heartbeat Live Sync OBS-F1B-01 — ya registrados, no corregir en 1b;
    durante RG-06, el addon de terceros bone_manager_102 lanza errores de poll en F3
    (Bone.select eliminado / constraints idx) — ajeno a Playblast, no bloquea la medición)
Defectos nuevos: Ninguno
Veredicto: PASS. VP-16, VP-21, localhost, LAN y RG-01…RG-11 todos cubiertos. Fase 1b lista para cierre (DIARIO + CK + tag con autorización).
```
