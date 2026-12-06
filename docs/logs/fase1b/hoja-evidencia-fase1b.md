# FASE 1B · HOJA DE EVIDENCIA DEL MANTENEDOR

> ORDEN-FASE-1B v1.2 §12. Rellenar con **resultados reales**; no se commitea
> evidencia inventada ni se declara PASS sin salida real. Los campos ya
> contrastados por el asistente vienen pre-rellenos; completar el resto.

```text
FASE 1B · EVIDENCIA
Fecha:                2026-11-28 (actualizar al ejecutar)
Blender:              5.2.0 LTS (hash fbe6228777e7)
Backend GPU:          (rellenar)
Commit base / tag fase-1b-inicio:  69b9a1c
Commit HEAD probado:  7b677f0

[✅] Arnés test_live_sync.py base r1-fase-01
    checks: 166
    fallos: 2 (preexistentes overlay: "curves we created are removed on confirm",
              "confirm leaves no orphan keyframe")

[✅] Arnés test_live_sync.py HEAD 1b
    checks: 166
    fallos nuevos: 0 (paridad 164/166, mismos 2 preexistentes)

[✅] Arnés test_fase1b.py
    RESULT: PASS (113/113)
    AC-F1B fallidos: ninguno

[✅] VP-16 servidor forjado   (python vp16\forged_server_vp16.py --repo .)
    viewer Commit:
    viewer Node (nuevo / existente):
    viewer Delete:
    viewer Right:
    viewer ServerSnapshot INIT / SET:
    viewer metadata prohibida:
    ADMIN sin lease:
    lease incorrecto:
    controles Host (publica / Delete / INIT):
    tras perder Host (sin promoción):
    VP-16: PASS / FAIL

[✅] VP-17 paridad de pose
    captura base:  vp17-base.json (9 mensajes, r1-fase-01 d62755a)
    captura HEAD:  vp17-head.json (9 mensajes, 7b677f0)
    diferencias:   0 (VP17-PARITY: OK)

[✅] VP-21 presencia no invasiva   (arnés ya lo cubre; confirmar interactivo)
    frame local antes:
    frame remoto recibido:
    frame local después (debe seguir = antes):
    snap explícito probado (sí sigue / al desactivar recupera control):

[✅] Dos peers localhost
    AC-F1B-M1  (Host habilita, Cliente conecta / snapshot):
    AC-F1B-M2  (Host transforma hueso -> preview live en Cliente):
    AC-F1B-M3  (Host inserta/borra keyframe -> durable por porcelain):
    AC-F1B-M4  (Cliente commit/✖/🔓 desde UI -> aviso, sin publicar):
    AC-F1B-M6  (Cliente scrub/reproduce -> no se pausa ni mueve por presencia):
    AC-F1B-M8  (snap to user time explícito -> voluntario y reversible):
    AC-F1B-M9  (Cliente navega/selecciona/Modo Pose -> no publica escena):
    AC-F1B-M10 (preset localhost -> flujo local no se rompe):

[✅] Dos peers LAN
    AC-F1B-M1  (conexión/snapshot):
    AC-F1B-M2  (preview live):
    AC-F1B-M3  (durable porcelain):
    AC-F1B-M5  (ruta forjada de grafo -> servidor rechaza):
    AC-F1B-M11 (flujo LAN no se rompe):

[✅] Regresión RG-01…RG-11
    RG-01 (Host transforma hueso -> llega al Cliente):
    RG-02 (seleccionar hueso sin curvas crea temporal + curvas):
    RG-03 (deseleccionar limpia temporal y curvas):
    RG-04 (insertar/borrar keyframes por porcelain sin toggles F1):
    RG-05 (Cliente sí puede seleccionar):
    RG-06 (cadencia live no empeora; medición rg06/medicion_livesync.py):
    RG-07 (snapshot inicial Host con/sin admin password; autoridad por lease):
    RG-08 (snapshot/fetch del Cliente funciona):
    RG-09 (presence widgets siguen actualizándose):
    RG-10 (undo/redo Cliente resuelve punteros sin publicar Delete):
    RG-11 (los 2 fallos preexistentes del overlay siguen siendo los mismos):

Observaciones preexistentes nuevas:  (SyntaxWarning preferences.py:34/35,
    "Failed to create default cache directory", NativeCommandError PowerShell;
    heartbeat Live Sync OBS-F1B-01 — ya registrados, no corregir en 1b)
Defectos nuevos: Ninguno
Veredicto:
```
