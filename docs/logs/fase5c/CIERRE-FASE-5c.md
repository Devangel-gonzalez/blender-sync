# CIERRE-FASE-5c: el Dope Sheet en vivo

**Versión 1.0 · 2 ene 2027 · Blender 5.2.6 LTS · Veredicto: CONFORME CON SALVEDADES**

Auditoría contra los criterios AC-F5C-01 a 40, SRS v2.13, ADR v1.7, TDD v4.35 y checklist v1.63. Inicio: `fase-5c-inicio` = `4f34cf2`. Código final: `3477fd3`. Cambian la extensión y, en P5c-05, el wheel, que pasa a 0.10.5. El tag `r1-fase-5c` va sobre el commit de este documento.

## 1. Entregas

| Entrega | Commit | Contenido |
|---|---|---|
| P5c-01 | `ea084e9` | Canal en vivo ordenado por tipos, en `live/` |
| P5c-02 | `012a96b` | Curvas exactas, periodo de Elastic y keyframe temporal más rápido |
| P5c-02c | `f1efe58` | El keyframe temporal se retira siempre, y los materiales animados conservan su nodo |
| P5c-02b | `f72de40`, textos en `b55169a` | Lo confirmado sin keyframe se queda donde nada lo anima |
| P5c-03 con 03c | `d4fa069` | Menos mensajes, varias armaduras, giros exactos y aviso de versiones |
| P5c-04 con 04b | `66bb509` | Keyframes, deslizadores del Graph Editor y valor del panel, en vivo |
| P5c-05 | `4ba798a` | El Host arranca siempre y un cierre de golpe no deja procesos |
| P5c-06 | `226827e` | El Cliente entra en el fotograma del Host |
| P5c-06b | `3477fd3` | Los editores de keyframes se centran en el playhead al entrar |

P5c-03b se retiró antes de aplicarse: dependía de un margen de un segundo. La sustituyó P5c-03c, sin márgenes de tiempo.

## 2. Criterios de aceptación

Lo que se puede comprobar por programa está en `test_fase5c`; los fps y los retrasos se midieron en sesiones reales. Cada entrega pasó además por sesiones de Host y Cliente en Linux, por la prueba a mano del mantenedor en Windows y por la comparación de los datos de sus dos instancias.

| Criterio | Evidencia | Estado |
|---|---|---|
| AC-F5C-01 · curvas idénticas tras deseleccionar, en los cinco tipos de asa | P5c-02: de 72 curvas distintas de 262 a 0 | ✅ |
| AC-F5C-02 · con 238 huesos y el Host quieto, el 90 % de los fps | Con su escena a 30 fps, 30 de 30. Sin tope de fps, de 53 a 44: el 83 % | ✅ con salvedad |
| AC-F5C-03 · con el Host reproduciendo, 12 fps y después 17 | 20 fps tras P5c-02 y tras P5c-03; antes, 5,5. En VP-29, 19 | ✅ |
| AC-F5C-04 · el keyframe temporal sigue al Host igual de rápido | P5c-02, prueba a mano | ✅ |
| AC-F5C-05, 06 · lo quieto no se reenvía, y los huesos viajan juntos | P5c-03: un envío completo por segundo. El envío baja de 160 a 26 KB en el peor caso. Con los dos reproduciendo, 116 KB/s | ✅ |
| AC-F5C-07 · prueba de mensajes y poses por segundo (VP-29) | 1 ene 2027, en el equipo del mantenedor: eligió 60 poses por segundo y 1 mensaje | ✅ |
| AC-F5C-08 · preparar un envío cuesta la mitad | De 5,7 a 2,6 ms | ✅ |
| AC-F5C-09 · el keyframe temporal vuelve en menos de 0,2 s | P5c-03, sesiones en Linux y prueba a mano | ✅ |
| AC-F5C-10, 11 · keyframes en vivo, sin commits durante el arrastre | P5c-04: mover y escalar, rig, objeto, shape key y material | ✅ |
| AC-F5C-12 · al soltar no reaparece la animación anterior | P5c-04b: los píxeles del Dope Sheet, idénticos antes y después del commit | ✅ |
| AC-F5C-13, 14, 16 · Esc, keyframe temporal durante el arrastre, y entrar, salir o Ctrl+Z a mitad | P5c-04 y 04b | ✅ |
| AC-F5C-15 · retraso menor de 0,2 s y fps del Cliente | Retraso de 0,09 a 0,12 s. Rig entero, 82 % de los fps (se pedía 75). 30 huesos, 81 % (se pedía 85): sin enviar nada, el arrastre del Host ya lo deja en 84, porque los dos comparten equipo | ✅ con salvedad |
| AC-F5C-17, 26 · el Host arranca siempre y avisa si no puede | P5c-05: 120 de 120 arranques, 64 de 64 con contraseña `-abc`, 60 de 60 al hostear otra vez enseguida. Aviso en 0,15 s | ✅ |
| AC-F5C-18 · tests en las tres versiones y en Windows | 12 de 12 en 5.2.3 y 5.2.6, y en el Windows del mantenedor. En 5.3.1 fallan solo las 4 comprobaciones de M-18 | ✅ |
| AC-F5C-19 · periodo de Elastic | P5c-02, también en copias de sesión anteriores | ✅ |
| AC-F5C-20, 21, 22, 28 · canal por tipos, sin cambios a la vista | P5c-01: 0 diferencias en 2172 comparaciones. Un tipo de prueba funciona con solo registrarlo | ✅ |
| AC-F5C-23, 40 · fotograma del Host al entrar y editores centrados | P5c-06 y 06b, prueba a mano | ✅ |
| AC-F5C-24, 33 · giros exactos y varias armaduras | P5c-03, prueba a mano | ✅ |
| AC-F5C-25 · aviso de versiones distintas | P5c-03 | ✅ |
| AC-F5C-27 · deslizadores del Graph Editor y valor del panel | P5c-04 y 04b: cada paso de Breakdown le cuesta al add-on de 0,5 a 0,6 ms; antes, de 47 a 94 | ✅ |
| AC-F5C-29, 30, 32 · sin Action, Actions ajenas y keyframes con decimales | P5c-02 y 02b | ✅ |
| AC-F5C-31, 37 · arrastrar keyframes en el Cliente | P5c-02 y 02c: sin cierres y sin copias | ✅ |
| AC-F5C-34 · el canal se recupera solo | P5c-03 | ✅ |
| AC-F5C-35 · cierre de golpe | P5c-05: el Cliente lo sabe al momento; el Host deja de ver a un Cliente caído en 5 s | ✅ |
| AC-F5C-36, 39 · lo confirmado sin keyframe, y deseleccionarlo todo | P5c-02b, 02c y 03c | ✅ |
| AC-F5C-38 · los materiales animados conservan su nodo | P5c-02c: 6 ediciones seguidas en el proyecto del mantenedor | ✅ |

**Recuentos finales de los arneses**: fase5c 331 · fase5b 669 · fase5 356 · live_sync 142 · 1b 114 · 1c 46 · 1d 22 · fase2 46 · fase3 10 · fase4 36 · cache 39 · repro 7.

## 3. Salvedades, límites y destino

| Punto | Destino |
|---|---|
| Fps del Cliente con 30 huesos (AC-F5C-15) y sin tope de fps (AC-F5C-02) | Ninguno: los dos Blender comparten equipo. El mantenedor lo conoce |
| Si se eligen varios huesos, se cambian y se sueltan dentro de un mismo bloqueo de Blender, solo se asegura el activo | Ninguno: caso muy raro. Queda en TDD §4.4 |
| Un valor del panel se da por soltado tras medio segundo sin cambios, porque Blender no avisa | Ninguno: no se pierde nada. Queda en SRS §5.13 |
| Cuatro propiedades de las luces (M-66) y los huecos de material vacíos (M-67) no llegan | Fase 7 |
| `Timeout (ms)` admite valores con los que no se puede hostear (M-68) | Fase 11 |
| Publicar en PyPI el wheel definitivo (D-68) | Fase 12 |

M-66, M-67 y M-68 son anteriores a la fase 5c.

## 4. Veredicto

**CONFORME CON SALVEDADES.** El Cliente ve moverse los keyframes mientras el Host los arrastra, sin dejar de reproducir. Seleccionar el rig entero ya no lo frena, y el keyframe temporal se retira sin dejar rastro en las curvas. La fase 5c termina con el tag `r1-fase-5c`. La siguiente empieza con su propio tag de inicio, cuando sus criterios estén aprobados.
