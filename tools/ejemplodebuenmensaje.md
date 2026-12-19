# Qwen chat:

`Visor` hoja-evidencia-fase1b.md  
Revisado. Confirmé el commit **`b3b31e8`** en `origin/main` (14 `.jsonl`, 7 host + 7 client), los descargué y los comparé contra la base de VP-13 (`medicionestemp/`). **RG-06: PASS.**

## Contraste de cadencia (base pre-1b vs HEAD `b3b31e8`)

| Métrica (mediana por segundo)        | Base     | HEAD     | Veredicto       |
| ------------------------------------ | -------- | -------- | --------------- |
| Host `broadcasts`/s                  | 9        | 9        | igual           |
| Cliente `arrivals`/s                 | 9        | 9        | igual           |
| Cliente `feed_gap_ms_max`            | 109.7 ms | 110.7 ms | igual (~110 ms) |
| Cliente `tick_ms`                    | 9.49 ms  | 7.86 ms  | mejor           |
| Cliente `drain_ms`                   | 7.17 ms  | 5.87 ms  | mejor           |
| Cliente `apply_ms`                   | 3.43 ms  | 2.66 ms  | mejor           |
| Cliente `write_pose_ms`              | 2.35 ms  | 2.35 ms  | igual           |
| `outbound_max` / `arrival_burst_max` | 1 / 1    | 1 / 1    | igual           |

- **Sin stalls**: ningún bucket en cero (mínimo host `broadcasts`=1, cliente `arrivals`=5).
- El módulo medido en HEAD es `true_level_playblast.live_sync` → confirma que la medición corrió sobre Playblast, no sobre el `multi_user` original.
- La puerta de publicación / InteractionRegistry **no empeoró la cadencia live**. Contraste completo en `docs/logs/fase1b/RG-06/RG-06-VEREDICTO.md`.

## Veredicto de fase

**Evidencia de fase 1b COMPLETA.** VP-16 (25/25), VP-17 (parity OK), VP-21 (arnés), localhost y LAN (tu confirmación), RG-01…RG-11 (todos PASS, incluido RG-06). **Sin bloqueantes.** La hoja actualizada (presentada y en el ZIP, doc **v1.4**) ya tiene **Veredicto: PASS**.

## Lo que falta (administrativo, no pruebas)

1. **Commitear la hoja actualizada.** La que está en el repo (`690df5c`) sigue en blanco; hay que reemplazarla por la del ZIP:

```powershell
# extrae hoja-evidencia-fase1b.md del ZIP a docs\logs\fase1b\ (sobrescribe)
git add docs/logs/fase1b/hoja-evidencia-fase1b.md docs/logs/fase1b/RG-06/RG-06-VEREDICTO.md
git commit -m "P1B-08: hoja de evidencia completa (PASS) + veredicto RG-06"
git push
```

2. **Cierre administrativo** (ya lo dejé hecho de mi lado): DIARIO entrada **022**, CK **v1.18** (VP-16/17/21 → ✅ ejecutadas; VP pendientes 20→17), ANCLA **v1.7**, `verificar_docs.py` → **TODO CORRECTO**.

3. **Tag `r1-fase-1b`**: lo creo **solo con tu autorización explícita**. Cuando hayas commiteado la hoja y me confirmes, dime si autorizas el tag y te doy el comando exacto.

**Fase 1c no se abre automáticamente.** Cuando cerremos 1b, preparamos `ORDEN-FASE-1C` por separado si lo autorizas.

¿Commiteas la hoja y me confirmas para proceder con el cierre y el tag?

# Usuario:

Listo, podemos crear el tag.

# Qwen chat:

`Visor` FASE-1B-P1B-08.zip  
Confirmado: la hoja quedó commiteada en **`0284347`** ("P1B-08: hoja de evidencia completa (PASS)") y verifiqué por API que es **idéntica a la canónica** del workspace (Veredicto PASS, RG-06 PASS). Evidencia de fase 1b completa y en el repo. **Autorización recibida: vamos con el tag.**

## Crear el tag `r1-fase-1b` (lo ejecutas tú)

Tag **ligero**, apuntando al HEAD que ya tiene la hoja completa:

```powershell
git tag r1-fase-1b
git push origin r1-fase-1b
```

**ESPERADO:** el push crea la referencia `r1-fase-1b` apuntando a `0284347`. Puedes comprobarlo con:

```powershell
git ls-remote --tags origin | Select-String "r1-fase-1b"
```

## Opcional (recomendado): veredicto RG-06 al repo

El análisis `RG-06-VEREDICTO.md` no entró en `0284347` (solo commiteaste la hoja). Lo añadí al ZIP (ahora 5 entradas). Si quieres que el tag lo incluya, commitea ese archivo **antes** de tagear:

```powershell
# extrae RG-06/RG-06-VEREDICTO.md del ZIP a docs\logs\fase1b\RG-06\
git add docs/logs/fase1b/RG-06/RG-06-VEREDICTO.md
git commit -m "RG-06: veredicto de cadencia (analisis)"
git push
git tag r1-fase-1b
git push origin r1-fase-1b
```

Si prefieres no añadirlo, el tag sobre `0284347` es válido igual: la evidencia primaria (14 `.jsonl` + hoja) ya está commiteada. No bloquea.

## Estado del cierre

- DIARIO entrada **023** (cierre autorizado), CK **v1.18**, ANCLA **v1.7**, `verificar_docs.py` → **TODO CORRECTO**.
- En cuanto ejecutes el push del tag y me confirmes (o pegues la salida de `git ls-remote`), lo verifico en GitHub y marco **fase 1b CERRADA**.

**Fase 1c no se abre automáticamente.** Cuando cerremos 1b, si lo autorizas, preparamos `ORDEN-FASE-1C` por separado (D-57, adapter live `object_transform`).

¿Ejecutas el tag y me confirmas?

# Usuario:

PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git tag r1-fase-1b

> > git push origin r1-fase-1b
> > Total 0 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
> > To https://github.com/Devangel-gonzalez/blender-sync.git

- [new tag] r1-fase-1b -> r1-fase-1b
  PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2> git ls-remote --tags origin | Select-String "r1-fase-1b"

a9ac8eff8cb6ab3003b6236671ece804b7cbe3a6 refs/tags/r1-fase-1b

PS C:\Users\israe\Desktop\add-on-multi-user-v0.8.2>
Lo hice bien?

# Qwen chat:

Sí, lo hiciste **perfecto**. Verifiqué todo por API y coincide:

| Comprobación                      | Resultado                                               |
| --------------------------------- | ------------------------------------------------------- |
| Tag `r1-fase-1b` existe en remoto | ✅ `refs/tags/r1-fase-1b`                               |
| Tipo de tag                       | ✅ **ligero** (apunta directo a commit, como acordamos) |
| Commit tageado                    | `a9ac8ef` ("RG-06-VEREDICTO.md")                        |
| Padre del commit tageado          | `0284347` (hoja de evidencia PASS)                      |
| `main` HEAD                       | `a9ac8ef` (igual que el tag)                            |
| Veredicto RG-06 en el repo        | ✅ idéntico al canónico (`RG-06: PASS`)                 |
| Hoja en el repo                   | ✅ `Veredicto: PASS`                                    |

Detalle bien hecho: commiteaste el veredicto RG-06 **antes** de tagear, así que el tag `r1-fase-1b` apunta a `a9ac8ef`, que incluye **hoja + veredicto + los 14 jsonl**. Mejor que tagear solo la hoja. cadena intacta, sin errores.

## 🎉 FASE 1b CERRADA

**Tag funcional `r1-fase-1b` = `a9ac8ef`.** Todo lo de la orden v1.2 quedó cubierto y evidenciado:

- **VP-16** 25/25 · **VP-17** parity OK · **VP-21** arnés no invasivo.
- **Dos peers localhost y LAN** (tu confirmación).
- **RG-01…RG-11** PASS, incluido **RG-06** medido en HEAD (cadencia preservada).
- Arnés final **113/113**, regresión **164/166 paritaria** en todas las tandas.
- Decisiones **D-52/53/54/55/58 ✅**; VP-16/17/21 ejecutadas. No se marcaron D-57 ni D-59.

Cierre administrativo reflejado: DIARIO entrada **024**, CK **v1.19**, ANCLA **v1.8**, `verificar_docs.py` → **TODO CORRECTO**.

## Qué sigue

**Fase 1c no se abre automáticamente.** Cuando quieras, preparamos por separado la **`ORDEN-FASE-1C`** (D-57, adapter live `object_transform`), con el mismo workflow de ZIP + `git apply` + tandas. Solo necesito tu autorización para empezarla.

Buen trabajo con el tag. ¿Abrimos la fase 1c, o prefieres hacer una pausa aquí?

# Usuario:

Perfecto.
Primero quiero discutir un par de cosas antes de abrir la siguiente fase.

1. Que hicimos en la fase 1, fase 1b?
2. Que haremos en la siguiente fase?
3. Quiero corregir una feature que habian quedado en los archivos SRS ADR y TDD.

# Qwen chat:

Perfecto, discutamos antes de abrir nada. Te respondo las dos primeras y luego necesito que me detalles la tercera.

## 1. Qué hicimos en Fase 1 y Fase 1b

**Fase 1 — "el Cliente no publica" (permisos).** Tag `r1-fase-01` = `d62755a`.

- Cerramos **todas las rutas de publicación del Cliente**: ya no publica pose, ni actions, ni objetos, ni metadata por ninguna ruta auditada. El Host conserva exactamente sus llamadas.
- Decisiones **DD-02, D-11, D-49, D-49b** implementadas y verificadas; **P11** (undo/redo en Cliente) en verde.
- Solo tocamos `operators.py`, `handlers.py`, `timers.py`, tests. **Nada de `live_sync.py`, `replication/` ni UI.**
- Evidencia: arnés + dos peers en verde, sin regresión. Registramos defectos **preexistentes** (OBS-F1-01…08) y atribuimos el crash OBS-F1-05 como preexistente (use-after-free de FCurve, no lo causa fase 1).

**Fase 1b — la arquitectura/seguridad del live sync.** Tag `r1-fase-1b` = `a9ac8ef`.

- **D-52** `PublicationPolicy`: puerta **única** de salida local.
- **D-53** enforcement de autoridad en **servidor**: lease de Host + el servidor rechaza mutaciones de viewers no autoritarios (VP-16, servidor forjado 25/25).
- **D-54** `ReplicationSchema`: schema/registry declarativo mínimo.
- **D-55** `InteractionRegistry` + contrato de adapter; **paridad de pose** contra `r1-fase-01` (VP-17).
- **D-58** presence/playhead como **metadata no invasiva** (no fuerza el timeline remoto, VP-21).
- Evidencia completa: VP-16/17/21, dos peers localhost/LAN, RG-01…11 (incluido RG-06, cadencia preservada).

**En resumen:** Fase 1 = _quién puede publicar_ (permisos). Fase 1b = _puerta única + enforcement del servidor + contrato live limpio (pose) + presencia no invasiva_ (arquitectura). Ambas dejan el canal live seguro y con cimientos, pero **solo pose** viaja en vivo.

## 2. Qué haremos en la siguiente fase (1c)

**Fase 1c — adapter live `object_transform` (D-57).** Registrada, **no abierta**.

- Hoy los **objetos** solo llegan por **porcelain** (después, como commit durable). Fase 1c hace que la **transformación de objeto** (G/R/S: mover/rotar/escalar) viaje **en vivo**, igual que la pose.
- Requisitos: **multi-objeto**, **preview reversible** (cancel/confirm/deselect), **sin commits continuos** durante el arrastre, y **handoff durable** por porcelain al confirmar.
- Verificaciones: **VP-19** (no porcelain continuo durante G/R/S) y **VP-20** (multi-objeto + reversibilidad).
- Con esto queda completo el **alcance live de R1: pose + object_transform**.

Después de 1c, el roadmap sigue con fase 2 (identidad/adopción, D-42), etc., pero **lo inmediato es 1c**. Nada se abre sin tu orden aprobada.

## 3. La feature que quieres corregir en SRS / ADR / TDD

Aquí necesito que me des el detalle, porque no quiero adivinar:

- **¿Qué feature es?** (nombre, ID si lo conoces — p. ej. D-xx, DD-xx, U-xx, AC-xx — o descríbela).
- **¿Qué tiene de incorrecto y cómo debería quedar?** (qué dice hoy vs. qué debería decir).

Con eso la localizo en `SRS.md`, `TDD-PLAYBLAST-001.md` y `CONSOLIDACION-ADR-001.md`, te muestro el texto actual exacto y te propongo la **enmienda** (cambio normativo con versión subida + changelog, como hicimos con ADR-001). Si el cambio toca alcance de fases, lo registramos también en el checklist/diario.

¿Cuál es la feature y qué quieres cambiar?
