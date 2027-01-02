# SRS · True Level: Playblast

**Especificación de requisitos de software**

| Campo                                                | Valor                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ---------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Documento                                            | SRS-PLAYBLAST-001                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Versión                                              | **2.14** — línea base estable + enmiendas ADR-001 + enmienda D-60 + alcance v2.4 con encaje decidido (v2.5) + precisiones de cierre de la fase 5 (v2.7) + Blender mínimo 5.2.3 LTS (v2.8) + cierre de la fase 5b (v2.9) + keyframes en vivo (v2.10) + aviso de versiones distintas (v2.11) + lo confirmado sin keyframe (v2.12) + cierre de la fase 5c (v2.13) + qué sigue el Cliente (v2.14)                                                                                |
| Fecha                                                | 2 de enero de 2027 (v2.14)                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Estado                                               | **Revisado y cerrado por el mantenedor.** 21 decisiones aplicadas y aprobadas, más 5 aclaraciones de su revisión final (changelog 36–40). **v2.1.1: dos correcciones factuales posteriores al cierre (changelog 41–42), sin cambio de requisitos ni de decisiones; el SRS sigue cerrado.** Sustituye íntegramente a la v1. **v2.3: enmienda D-60 aprobada por el mantenedor** (Action temporal de pose cuando no hay Action utilizable); revierte E-09 en el caso sin Action |
| Enmiendas ADR-001                                    | **v2.2**: Live Sync de `object_transform`, incorporación no destructiva, presencia/playhead no invasivo y criterios SRS AC-15…AC-19                                                                                                                                                                                                                                                                                                                                          |
| Enmienda D-60                                        | **v2.3**: Action temporal de pose sin Action utilizable; solo keyframe real del Host por porcelain lo vuelve permanente                                                                                                                                                                                                                                                                                                                                                      |
| Alcance v2.4 (encaje decidido v2.5; 4b CERRADA v2.6) | PRE-01/PRE-02 = DD-47/DD-48 en fase 5; HER-01…04 = DD-49…52 en fase 4b (antes de la 5)                                                                                                                                                                                                                                                                                                                                                                                       |
| Producto                                             | True Level: Playblast · versión 1.0.0                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Mantenedor                                           | Soilent                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Release especificada                                 | **R1 = 1.0.0**                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Documento de diseño asociado                         | `TDD-PLAYBLAST-001.md`                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Registro de decisiones                               | `Decisiones_SRS-v2.md` (DEC-01…DEC-21) · `Contradicciones_decisiones.md` (CT-01…CT-10)                                                                                                                                                                                                                                                                                                                                                                                       |
| Código de referencia                                 | `f00d655`                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

---

### 0. NATURALEZA, ALCANCE Y CONVENCIONES

#### 0.1 Qué es normativo y qué es ilustrativo

Este documento especifica **comportamiento observable esperado**. Esa es su parte vinculante.

- **Normativo**: todo enunciado de comportamiento, toda restricción de §3 y §7, todo criterio de aceptación.
- **Ilustrativo**: el pseudocódigo, los nombres de función, los nombres de propiedad y las rutas de fichero. Se incluyen como ayuda de lectura y **pueden quedar desactualizados por un refactor sin que el requisito cambie**. Se han corregido los que se sabía erróneos (§13.3), pero no se garantiza su sincronía con el código.

Esta separación es deliberada y es la corrección estructural más importante de la v2: la v1 mezclaba ambas cosas, y de ahí que sobreviviera durante meses una referencia a ZeroMQ ya sustituida por TCP. **Si el pseudocódigo y el comportamiento descrito difieren, manda el comportamiento descrito.** El diseño técnico vinculante vive en el TDD, no aquí.

#### 0.2 Alcance de la Release 1.0.0

| Área                                                                     | Disposición en R1                                                                                                                                                                                                                                                                             |
| ------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Funcionalidad 2** — Live Sync de pose y transformación de objetos (§5) | **En alcance.** Es el núcleo de la release                                                                                                                                                                                                                                                    |
| **Live Sync de transformación de objetos**                               | **En alcance en R1.** G/R/S de objetos seleccionados se previsualiza en vivo sin commits continuos. Los datos definitivos llegan por porcelain                                                                                                                                                |
| **Live Sync de keyframes** (§5.13)                                       | **En alcance en R1** desde la v2.10. Arrastrar keyframes en el Dope Sheet, el Action Editor, la línea de tiempo y el Graph Editor se ve en el Cliente mientras se arrastran. El resultado definitivo llega por porcelain                                                                      |
| **Funcionalidad 1** — Toggle global de commit/push constante (§4)        | **Implementada, pero FUERA DE SOPORTE.** Se conserva intacta, sigue siendo utilizable y no se retira del producto. No es un requisito de R1: no se garantiza, no se mantiene y no se corrigen sus defectos. Su documentación se conserva completa por si se recupera en una versión posterior |
| **Porcelain** (commit/push/apply del repositorio)                        | **En alcance y fundamental.** No debe confundirse con F1: F1 es el armado continuo por datablock; porcelain es el transporte de datos confirmados y es imprescindible                                                                                                                         |
| **Phantom Keyframe Update (PKU)**                                        | **Posterior a R1.** En R1 no sobrevive ningún keyframe temporal. Las cláusulas condicionales sobre `Phantom Keyframe Mode` que aparecen en §3.5, §6.2 y §7.9 están **reservadas para esa versión** y no alteran el comportamiento de R1, que es incondicional                                 |
| **Auto-keying**                                                          | **Fuera de alcance de R1**, exclusión deliberada. Se corrige como bugfix dentro de la PKU                                                                                                                                                                                                     |
| **Red**                                                                  | **LAN y misma máquina únicamente**, con un Host y N Clientes. Internet descartado para R1; las VPN de terceros no se usarán tampoco después (§2.4)                                                                                                                                            |
| **Multi-hueso**                                                          | **En alcance**, caso normal de trabajo (§5.3, §9.4)                                                                                                                                                                                                                                           |
| **Multi-armadura simultánea**                                            | **En alcance en R1** (§5.11). Promovida desde trabajo diferido por decisión del mantenedor                                                                                                                                                                                                    |
| **Rigs complejos**                                                       | El sistema debe admitir rigs de mayor complejidad por **ampliación declarativa**, no por reescritura                                                                                                                                                                                          |

#### 0.3 Documentos relacionados

| Documento                       | Contenido                                                                             |
| ------------------------------- | ------------------------------------------------------------------------------------- |
| `TDD-PLAYBLAST-001.md`          | Diseño técnico, invariantes, defectos, decisiones D-xx/DD-xx, criterios de aceptación |
| `ROADMAP.md`                    | Fases posteriores a R1 y rationale de naming                                          |
| `MAPA-ARQUITECTURA_v1.0.md`     | Mapa del código real, con rutas y líneas                                              |
| `Decisiones_SRS-v2.md`          | Las 21 decisiones que produjeron esta v2                                              |
| `Contradicciones_decisiones.md` | Revisión de contradicciones del mantenedor y sus resoluciones                         |

#### 0.4 Convenciones

«Host» = instancia editora. «Cliente» = instancia visora. «Overlay» o «keyframe temporal» = el keyframe que el Cliente inserta o sobreescribe en el frame donde el Host trabaja. «R1» = la release 1.0.0. **F1** y **F2** = Funcionalidad 1 y Funcionalidad 2.

### 1. INFORMACIÓN GENERAL DEL PROYECTO

#### 1.1 Identidad del Producto

Datos del manifiesto (`blender_manifest.toml`), verificados en `main`:

| Campo                            | Valor                                                             |
| -------------------------------- | ----------------------------------------------------------------- |
| Nombre                           | **True Level: Playblast**                                         |
| Identificador de extensión       | `true_level_playblast`                                            |
| Versión                          | 1.0.0                                                             |
| Tagline                          | «Zero-render live playblast. Animate while it plays.»             |
| Mantenedor                       | Soilent                                                           |
| Repositorio                      | https://github.com/Devangel-gonzalez/blender-sync                 |
| Licencia                         | GPL-3.0-or-later                                                  |
| Blender mínimo declarado         | **5.2.3 LTS** (en el manifiesto desde P5b-01)                     |
| Plataforma de referencia probada | Blender **5.2.6 LTS** (actual) · antes, **5.2.0 LTS** y **5.2.2** |
| Permiso requerido                | Red (Network)                                                     |

El campo `website` del manifiesto se deja **vacío de forma deliberada**; no es un olvido.

**Arquitectura.** Cliente/Servidor con replicación orientada a datos. Usa TCP (sockets estándar de Python). La sincronización se apoya en un repositorio local con operaciones tipo Git (`commit`, `push`, `apply`, `lock`, `unlock`, `rm`) a través de una capa de abstracción llamada **porcelain**. Sobre esa base, el producto añade un **canal TCP directo separado** para la pose en curso (§5.2).

**Naturaleza del producto.** Es un derivado de Multi-User orientado a un único flujo de trabajo: revisión de animación sin render, con un Host que anima y un Cliente que reproduce en bucle. La atribución del addon base se conserva en §1.5 y en el `LICENSE`.

#### 1.2 Objetivo de la Modificación

Modificar el addon Multi-User para habilitar un flujo de trabajo de animación en tiempo real donde:

- El Host actúa como editor/animador principal.
- El Cliente actúa como un visor/reviewer que reproduce la animación en bucle.
- El Host puede editar poses interactivamente (R, G, S en Modo Pose) y el Cliente ve esos cambios en vivo, integrados dentro de su reproducción en bucle como un keyframe temporal en el frame específico de edición.
- El timeline del Cliente nunca se detiene, pausa ni altera.
- **Host y Cliente pueden ser la misma persona**: dos instancias de Blender en el mismo equipo, típicamente en dos monitores. «Cliente» nombra un rol de la sesión, no a una segunda persona (§1.3).

#### 1.3 Motivación

El valor principal es la **autorrevisión en vivo del propio animador**. Una segunda instancia de Blender —en el mismo equipo, por `127.0.0.1`, y normalmente en un segundo monitor— reproduce la animación en bucle mientras el animador edita en la primera. Desaparece el ciclo detener la reproducción → editar → volver a reproducir → hacer scrub → editar: la edición se ve en contexto, con sus transiciones de entrada y salida, **sin interrumpir el flujo de trabajo**. No hace falta otra persona, ni otro equipo, ni transferir el `.blend`.

Que **otras personas** puedan conectarse como revisores es una característica adicional, no el propósito del producto. El mismo mecanismo sirve para que un segundo animador, un director o un cliente observe la animación en bucle desde otro equipo de la LAN y vea la edición del Host en el frame trabajado, evaluando las transiciones de entrada y salida dentro del flujo completo. Es un caso de uso real y soportado —**un Host y N Clientes**, §2.6—, pero **secundario**: el addon se justifica con una sola persona y un solo equipo.

#### 1.4 Sistema de Permisos: herencia y añadidura

**Lo que se hereda.** El sistema de permisos procede del addon base Multi-User y funciona mediante propiedad y bloqueo de data blocks. Cada data block tiene un propietario (`owner`); la biblioteca de replicación acepta la modificación por parte del propietario o de cualquiera si el nodo es común (`RP_COMMON`). No existe un modo global de «solo lectura» para clientes. **Ese sistema se simplifica en v2.4 (HER-03/HER-04):** ownership implícito = Host; se eliminan `RP_COMMON`, la transferencia de derechos (🔓) y el filtro «only owned». La puerta por rol sigue siendo la garantía de INV-1.

**Lo que este producto añade encima.** La propiedad por sí sola **no basta** para cumplir el requisito de que el Cliente nunca publica: la biblioteca acepta `RP_COMMON` para cualquier peer, y varios tipos pasan la comprobación de común para cualquiera. Por eso el producto añade una **puerta por rol**: solo el Host puede hacer `commit`/`push`. Nuestra implementación de esa puerta es `can_publish()` — el mecanismo de permisos es heredado; `can_publish()` es código propio.

> **Requisito normativo (INV-1).** El Cliente no puede ni debe publicar nada por ninguna vía. El Host es el único que inyecta datos. Esta regla tiene prioridad absoluta sobre cualquier otra consideración de este documento.

**La puerta se aplica en todos los puntos de entrada, no solo en el automático.** Hoy `can_publish()` gobierna el handler del depsgraph, pero el botón manual de commit llama a `porcelain.push` directamente y no pasa por ella. Eso se corrige en R1 (**D-49**, TDD §17.L.6) reutilizando el mismo predicado con los mismos argumentos. La prohibición ya estaba escrita en §7.12; lo que faltaba era implementarla en esa ruta. La misma guarda se extiende a los botones ✖ (dejar de seguir un nodo) y 🔓 (cambiar el propietario), que se saltan la puerta por el mismo motivo (**D-49b**, TDD §17.L.8). El de mayor gravedad es ✖: con un solo clic envía un borrado del nodo **y de todas sus dependencias** que el servidor reemite a todos los peers, de modo que ese nodo deja de sincronizarse en silencio también para el Host. **Ninguno de esos dos botones pertenece a F1.** **Nota v2.4 (HER-03):** el botón 🔓 se elimina con la transferencia de derechos; D-49b queda aplicable solo al ✖.

La v1 afirmaba que la modificación «no altera este sistema de permisos». Era inexacto: **sí añade una regla**, la puerta por rol, y es imprescindible. Corregido por DEC-06.

#### 1.4.1 Alcance v2.4 registrado: defectos preexistentes y limpieza heritage (encaje decidido; 4b CERRADA v2.6)

| ID     | Tipo                 | Resumen de causa / diseño                                                                                                                 | Encaje          |
| ------ | -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | --------------- |
| PRE-01 | Defecto preexistente | Lentitud del Host ∝ huesos con keyframes en pose mode: commit+dump+DeepDiff del Action por update en hilo principal aunque no haya cambio | DD-47 · fase 5  |
| PRE-02 | Defecto preexistente | Malla deformada en Cliente: transferencia incompleta de BONE_DATA (flags de reposo + bloque IK) ⇒ defaults en Cliente                     | DD-48 · fase 5  |
| HER-01 | Limpieza heritage    | Eliminar Admin Password (UI hosting + edit preset + backend); admin = host por lease                                                      | DD-49 · fase 4b |
| HER-02 | Limpieza heritage    | Eliminar Live Sync F1 (toggle maestro + armado continuo); conservar F2 y commit one-shot                                                  | DD-50 · fase 4b |
| HER-03 | Limpieza heritage    | Eliminar Change modification rights / COMMON / lock-unlock; ownership implícito = Host                                                    | DD-51 · fase 4b |
| HER-04 | Limpieza heritage    | Eliminar toggle «Only show owned data blocks» (filter_owned) y su mecánica; conservar filter_name                                         | DD-52 · fase 4b |

Detalle de causa, superficie y criterios: `DEFECTOS-PREEXISTENTES.md` v1.5, `CONTRATO-BONE-DATA.md` v1.0, `ANALISIS-ADMIN-PASSWORD.md` v2.0 y `ANALISIS-FEATURES-HEREDADAS.md` v1.2. Encaje decidido (19 dic): PRE-01/PRE-02 = DD-47/DD-48 en fase 5; HER-01…04 = DD-49…52 en fase 4b, dedicada y anterior a la 5. Ver TDD apartado 10.13.

#### 1.5 Atribución del Addon Base

Este producto deriva de **Multi-User** para Blender. Se conserva el crédito íntegro:

- Nombre: Multi-User
- Autor original: Swann Martinez (Slumber)
- Repositorio: https://gitlab.com/slumber/multi-user
- Extensión Blender: https://extensions.blender.org/add-ons/multi-user/
- Documentación: https://slumber.gitlab.io/multi-user/index.html · https://multi-user.readthedocs.io/
- Copyright upstream: (C) 2019-2026 Swann Martinez (Slumber)
- Copyright del producto: (C) 2026 Soilent

Ambos avisos figuran en el `LICENSE` del repositorio (GPL-3.0). El «estado del addon» que la v1 citaba aquí —«Under development, use it at your own risks. Currently tested on Windows platform»— es el estado del **upstream**, no el de este producto, y por eso se ha retirado de la descripción del producto.

De Multi-User se heredan, sin cambio de titularidad conceptual: el repositorio y porcelain, el protocolo de replicación, el sistema de propiedad y bloqueo, la presencia de usuarios y el panel de sincronización. Son código de terceros que este producto reutiliza y extiende.

### 2. ESCENARIO DE TRABAJO Y CONFIGURACIÓN

#### 2.1 Configuración de Archivos

| Rol             | Archivo                                                                                                             | Comportamiento del Timeline                                                                                                 |
| --------------- | ------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Host (Editor)   | Abre el .blend original                                                                                             | Libre. Puede pausar, hacer scrub, ir a cualquier frame, editar donde quiera. No está en bucle.                              |
| Cliente (Visor) | Abre el archivo que prefiera: copia del .blend, escena propia o archivo recién abierto (§2.3). La copia es opcional | Se usará como reproductor, reproduciendo en bucle constantemente. No se pausa, no se detiene, no es controlado por el Host. |

- Son 2 instancias separadas de Blender, cada una con su propio archivo y su propio timeline independiente.
- El Host tiene control libre de su timeline.
- El Cliente SÍ está en bucle (controlado por el usuario dentro de Blender, el addon no lo controla). El Cliente es el que reproduce la animación continuamente.
- El addon sincroniza la memoria (`bpy.data`), no el archivo en disco. Cuando el Cliente se conecta, el addon descarga los data blocks del servidor y los construye en su escena local mediante porcelain.construct() y porcelain.apply().
- No se debe abrir el mismo archivo físico desde una carpeta compartida de red. Blender bloquea archivos .blend abiertos y puede causar corrupción.
- La copia del .blend es **una** de las tres situaciones de partida admitidas (§2.3, eje 1), no un requisito. Conectarse desde una instancia recién abierta está soportado: el addon descarga y construye la escena del Host. Ningún flujo exige transferirse el archivo.
- **El cache no se comparte entre Host y Cliente**, tampoco en LAN. Cada peer escribe en su propia subcarpeta. Un visor nunca debe leer ni escribir el cache del Host.

#### 2.2 Flujo de Conexión

1. Host: Abre su .blend original. Inicia el servidor Multi-User desde el panel del addon.
2. Cliente: Abre su archivo de partida —copia del .blend, escena propia o archivo recién abierto; **la copia no es obligatoria** (§2.3)—. En el panel Multi-User, introduce la IP del Host y se conecta; en el mismo equipo, la dirección local `127.0.0.1`.
3. Al conectarse: El addon en el Cliente descarga todos los data blocks del servidor, construye la escena local, y asigna **los mismos UUIDs que en el Host** para mantener la coherencia de rastreo.

4. Al terminar de entrar, el Cliente **muestra la misma escena que el Host**, sin elegirla a mano. Si le sobraba una escena vacía (sin objetos, colecciones ni tiras), desaparece; en cualquier otro caso se conserva. Ocurre una sola vez: después, cada uno cambia de escena por su cuenta.

> **Requisito firme, no aspiracional.** La identidad de los datablocks debe ser la misma en ambos peers y debe **sobrevivir a guardar y reabrir el .blend**. Hoy no se cumple: el UUID se registra sin persistencia, de modo que al reabrir el archivo la correlación cae en emparejado por nombre. Ese es el origen de los duplicados `.001` y de la armadura que pierde el enlace con su Action. **Se corrige el código; no se relaja el requisito** (DEC-07). Relajarlo a «identidad por nombre o UUID» legitimaría el defecto y dejaría la jerarquía de colecciones sin criterio de aceptación.

#### 2.3 Modos de Incorporación de la Escena del Cliente

Hay **dos ejes distintos** que no deben confundirse: desde qué archivo se conecta el Cliente, y qué elige hacer con su escena.

**Eje 1 — situación de partida.** No es una opción del addon; es el archivo que el usuario abrió:

| Punto de partida                                               | Qué encuentra el sistema                                                       |
| -------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| **Copia del .blend del Host**                                  | Los datablocks ya existen localmente; se adoptan por identidad y se actualizan |
| **Escena poblada** (un paisaje, otros personajes con sus rigs) | Contenido local que el usuario puede querer conservar                          |
| **Archivo recién abierto**                                     | El cubo, la luz y la cámara por defecto                                        |

**Eje 2 — la incorporación de escena.** Es la opción real del usuario, y es la misma en los tres casos anteriores:

| Opción                                      | Qué hace                                                                                                                                                                                                                                          |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nueva escena** _(por defecto)_            | Crea una escena dedicada para el contenido remoto y deja la escena local intacta. La adopción excluye objetos ya usados por escenas locales. Es el flujo recomendado para el usuario novato.                                                      |
| **Combinar** _(oculto en General settings)_ | Conserva lo local y añade contenido del Host en la misma escena. Es un opt-in avanzado explícito, con advertencia visible. Ofrece una casilla única para sincronizar ajustes de tiempo necesarios para que la animación coincida, como FPS/rango. |

No existe la opción **Reemplazar**. Queda retirada porque implicaba una operación destructiva de purga/reemplazo de escena.

Junto a la opción visible, una casilla **«Recordar mi elección»**. La opción recordada jamás dispara una acción destructiva.

**Cuándo aparece el diálogo, y cuándo no.**

- Aparece **solo en el primer connect del par (archivo, sesión)**.
- **Reconexión automática** (caída de red, misma sesión e instancia, escena ya poblada): **no** se reejecuta incorporación, adopción ni purga; solo resincronización.
- **Reconexión manual** (el usuario salió de la sesión o cerró el archivo): se detecta el contenido ya adoptado por UUID y se **reanuda**, no se re-adopta.
- **La opción recordada jamás dispara una acción destructiva.** No existe purga de conexión: ninguna opción, ni recordada ni manual, borra contenido local.

**Restricciones normativas de la incorporación.**

1. **No se crea una «colección de sesión».** El contenido replicado no se agrupa en un contenedor inventado por el addon.
2. **No se altera la jerarquía de colecciones.** La estructura de colecciones del Host se reproduce tal cual, con sus anidamientos.
3. **El addon no ofrece una opción de incorporación que borre o purgue contenido local.** `Reemplazar` queda retirado porque implicaba una operación destructiva.
4. **El sistema no purga contenido por su cuenta, por ningún motivo.** Ninguna ruta de conexión puede vaciar la escena del Cliente. Esto incluye rutas heredadas del addon base que hoy purgan según una condición ajena a esta elección (§13.4).

**Restricciones adicionales de incorporación (ADR-001).**

- El flujo principal recomendado no exige copiar el `.blend` del Host. Conectar desde una copia se soporta como caso límite y ayuda de reconexión, no como recomendación principal.
- La opción `Combinar` vive oculta en General settings para usuarios que saben lo que hacen. Si se activa, debe mostrar advertencia de que puede mezclar contenido local y remoto. La sincronización de FPS/rango u otros ajustes de tiempo se ofrece como una casilla única explícita, no como sobrescritura silenciosa.

**Política de identidad y adopción al conectar.** Aplica a los modos de incorporación y es lo que permite conectarse desde un archivo propio sin necesidad de transferirse el `.blend`:

5. **La identidad entre peers es el UUID, nunca el nombre.** El nombre no decide identidad en régimen normal.
6. **Pase de adopción único al conectar**, con **informe visible para el usuario** del tipo «X adoptados, Y creados, Z renombrados». Empareja por `(tipo, nombre)` **solo sobre datablocks que aún no han sido reclamados** por otro UUID, estampa el UUID del Host y **actualiza el datablock existente en lugar de recrearlo**. El Cliente no estampa UUIDs propios antes de la adopción. Cubre **Objetos, sus datos, Colecciones y Actions** por la misma ruta. Es una heurística **única y visible de onboarding**, no una regla de identidad permanente.
7. **Guard estructural previo al emparejamiento**, para no fusionar homónimos no relacionados: se comparan recuentos ya disponibles (nº de vértices en mallas, nombres de huesos en armaduras) y una huella del contenido. Un «Cube» local no se adopta como el «Cube» del Host si son mallas distintas. Se ejecuta una vez por datablock al conectar y no añade carga al canal de alta frecuencia.
8. **Resolución por nombre exacto, sin normalizar espacios.** Existen nombres legítimos con espacio final (`'Eyes '`); normalizarlos rompería la resolución.
9. **Tras la adopción, el estampado de UUID es obligatorio** y la identidad pasa a ser solo UUID. Las dependencias de fichero se identifican por **hash de contenido**, porque las rutas no admiten estampado.
10. **Aplicación en orden topológico** (padres antes que hijos) y **prohibición de crear datablocks orphanados**: todo lo que se crea queda vinculado y con su animación, o no se crea.
11. **No se prescribe el flujo «hostear, guardar, copiar el archivo después».** La transferencia por un canal externo es fricción y queda rechazada como recomendación de uso.

#### 2.4 Alcance de Red de R1

- **R1 funciona en LAN y entre instancias de la misma máquina.** En ambos casos la topología es **un Host y N Clientes** (§2.6): en un solo equipo pueden convivir el Host y **uno o varios** Clientes, no solo dos instancias. Nada más.
- **Internet queda descartado para R1.** No es un requisito de esta release.
- **Las VPN de terceros no se usarán tampoco después.** Tailscale y ZeroTier quedan descartados **como requisito del producto**, no solo para R1: obligan a crear una cuenta y a instalar y configurar un cliente aparte, que es exactamente la fricción que la filosofía de abajo prohíbe (TDD **D-38** y **DD-10**). La dirección ya registrada para esa actualización es un **relay propio sin cuentas**, condicionado a que haya infraestructura (DD-11, D-15, `ROADMAP.md` §4.1); nombrar Tailscale en este documento no lo adopta como solución.
- El transporte por internet se retoma en una actualización **posterior a la PKU** (§0.2 y `ROADMAP.md`).
- **Filosofía de producto, normativa**: el addon es para animadores 3D y **no debe añadir fricción**. Sin cuentas de usuario, sin configurar el router, sin pasar el .blend por Discord o Drive. Hostear → conectarse → editar.
- **Consecuencia operativa que hay que declarar**: al usar un canal separado para la pose (§5.2), la operación remota requiere **dos puertos abiertos**, el base y el base+1, no uno solo.
- **Hostear no puede fallar en silencio (v2.13).** El Host arranca con cualquier contraseña. Si el puerto está ocupado o el servidor no puede arrancar, lo dice enseguida, y nunca acaba en la sesión de otro.
- **Un cierre de golpe no deja restos (v2.13).** Si se cierra el Blender del Host, su servidor termina con él, los Clientes lo saben al momento y el puerto queda libre. Si se cierra el de un Cliente, el Host deja de verlo en unos segundos y puede volver a entrar con su nombre.

#### 2.5 Opciones de sincronización que el usuario controla

Heredadas del addon base y operativas en R1. Se documentan porque afectan a lo que el revisor ve:

| Opción                | Default                                                 | Efecto                                                                                                                                                                                                           |
| --------------------- | ------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Edit mode updates** | Desactivado                                             | Actualiza objetos en Modo Edición. El propio addon advierte del impacto en rendimiento                                                                                                                           |
| **Pose Live Sync**    | **Activado**                                            | El canal de pose de F2. Es el núcleo de R1 (§5)                                                                                                                                                                  |
| **Live Sync** (F1)    | Desactivado                                             | Armado continuo por datablock. **Eliminado (HER-02, DD-50; fase 4b CERRADA, VP-27 PASS)**; ver nota v2.4 en §4                                                                                                   |
| **Apply delay**       | **0 s** _(cambiado en R1; el default heredado era 1 s)_ | Periodo del bucle que **aplica los datos entrantes** en el receptor. Con el default heredado, una instalación limpia actualizaba una vez por segundo. El valor de R1 es el que el mantenedor verificó como bueno |

**El Cliente sigue al Host hasta que decide por sí mismo (v2.14).** Al entrar toma del Host la escena, el rango, el fotograma y el encuadre. Después, lo que el Cliente cambia es suyo, y vuelve a seguir al Host cuando él lo pide.

| Dato                                             | Al entrar                                    | Después                                                            |
| ------------------------------------------------ | -------------------------------------------- | ------------------------------------------------------------------ |
| **Fotograma**                                    | El del Host (§3.1)                           | Del Cliente                                                        |
| **Rango de fotogramas**                          | El del Host                                  | Sigue al Host hasta que el Cliente lo cambia                       |
| **Rango de previsualización**                    | No viaja                                     | Del Cliente                                                        |
| **Escena**                                       | La del Host                                  | La que elija el Cliente                                            |
| **Vista 3D**                                     | La cámara activa, centrada y entera, una vez | Del Cliente                                                        |
| **Sombreado de la vista 3D**                     | Sólido y plano, una vez                      | Del Cliente                                                        |
| **Cámara activa**                                | La del Host                                  | La decide cada Cliente. Si hay marcadores con cámara, mandan ellos |
| **Motor, ajustes de render, color y resolución** | Los del Host                                 | Siguen al Host hasta que el Cliente cambia uno                     |
| **Simplificar**                                  | Lo del Host, una vez                         | Del Cliente                                                        |
| **Región de render**                             | No viaja                                     | Del Cliente                                                        |
| **Fps**                                          | Los del Host                                 | Siguen al Host hasta que el Cliente los cambia                     |
| **Marcadores**                                   | Los del Host                                 | Siempre los del Host; si los borra, desaparecen                    |

Lo que se sigue se elige con estos controles. Todos se apagan también a mano y empiezan cada sesión con su valor de fábrica:

| Control                  | Qué sigue                                                          | De fábrica  | Qué lo apaga                                                                        | Quién lo ve |
| ------------------------ | ------------------------------------------------------------------ | ----------- | ----------------------------------------------------------------------------------- | ----------- |
| `Follow frame range`     | Inicio, fin y paso del Host                                        | Activado    | El Cliente cambia uno de los tres                                                   | Cliente     |
| `Follow frame rate`      | Los fps del Host                                                   | Activado    | El Cliente cambia los fps                                                           | Cliente     |
| `Follow render settings` | Motor, ajustes de render, color y resolución del Host              | Activado    | El Cliente cambia uno                                                               | Cliente     |
| `Follow scene`           | La escena en la que está el Host                                   | Desactivado | El Cliente elige otra escena, o sigue la vista de alguien que está en otra          | Cliente     |
| `Follow active camera`   | La cámara activa del Host. Sin efecto si hay marcadores con cámara | Desactivado | El Cliente elige otra cámara                                                        | Cliente     |
| `Follow user view`       | La vista 3D del usuario elegido (§2.6)                             | Desactivado | Mover la vista 3D, cambiar de escena a mano, elegir otra cámara, Esc o clic derecho | Todos       |
| `Follow user playhead`   | El fotograma del usuario elegido (§2.6)                            | Desactivado | Mover el propio playhead o reproducir                                               | Todos       |

- **El Host envía siempre lo mismo.** No ve los cinco controles que son solo del Cliente ni sabe quién los tiene activados, y ninguna opción suya deja a un Cliente sin esos datos. Cada Cliente decide qué aplica. Por eso, al activar de nuevo uno, toma en ese momento lo último del Host.
- **Lo que el Cliente ha cambiado se conserva haga lo que haga el Host**, también si añade objetos o edita otra cosa de la escena.
- **`Follow render settings`** abarca todo lo que cambia cómo se ve la imagen: motor, resolución, fondo transparente, desenfoque de movimiento, todos los ajustes de calidad de EEVEE, Cycles y Workbench sea cual sea el motor activo, y la gestión de color con sus curvas y su balance de blancos. Los nombres se toman del Blender que se use, no de una lista fija.
- **Nunca viaja lo que es de cada ordenador o del archivo que genera**: CPU o GPU, hilos, mosaicos, caché y datos persistentes, carpeta y formato de salida, códec de vídeo y datos estampados. Cambiarlo no apaga nada.
- **Simplificar** llega una vez, para que un Cliente no cargue entera una escena que el Host necesita aligerar. Después es de cada Cliente, y cambiarlo no apaga `Follow render settings`.
- **La región de render** no viaja nunca: ni el recuadro, ni su tamaño, ni _Recortar a la región_. Así nadie se encuentra un recuadro que no dibujó.
- **Marcadores con cámara.** Cada ordenador muestra la cámara que toca en su propio fotograma, así que el Host y el Cliente pueden estar en planos distintos. Un cambio de cámara causado por un marcador no apaga `Follow active camera` ni reenvía la escena.
- **Sombreado al entrar.** Las vistas 3D visibles pasan a Sólido, iluminación Plano y estructura Tema antes de aplicar los datos, para que no se compile ningún shader. El objeto se ve primero con el color Material y, cuando las imágenes se han cargado una a una sin congelar Blender, con Textura. Si el Cliente cambia el sombreado antes, se respeta el suyo. Una preferencia, activada de fábrica, permite desactivarlo.
- **Siguen siendo de cada uno, sin ningún control**: la selección, el audio, las herramientas, el cursor 3D, los overlays y lo que cada uno pliega u oculta en el Dope Sheet y el editor de curvas.

`Synchronize active camera` y `Synchronize render settings` desaparecen del Host y del Cliente. Los controles del Cliente van en el panel `Online users`; su sitio definitivo se decide en la fase 11c.

**Corrección de la v2.14.** Hasta aquí este documento decía que el rango del Cliente solo se sobrescribía si el Host cambiaba su rango, el mundo o la cámara. No era así: la escena se carga entera cada vez que llega, y bastaba con que el Host añadiera un objeto para que el Cliente perdiera su rango, sus fps y sus ajustes de render. Sí es cierto que scrubear y animar no reenvían la escena, salvo al pasar por un marcador con cámara, que es un defecto y se corrige en la fase 5d.

**Mientras el Host arrastra un valor de la escena**, como el rango, el Cliente recibe el primer cambio enseguida, después uno por segundo como mucho y el valor final al soltar. Arrastrar no debe frenar la reproducción del Cliente.

Lo que **no** se replica en ningún caso es la posición del playhead: el Cliente controla su propio timeline. Solo la toma del Host una vez, al entrar, o cuando su usuario lo pide (§3.1).

#### 2.6 Opciones heredadas con efectos que el usuario debe conocer

El addon base trae controles que no fueron diseñados para este producto. Se documentan porque **dos de ellos pueden romper la promesa central** o destruir trabajo:

| Control                                                                                      | Qué hace realmente                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Disposición en R1                                                                                                                                                                                                                                                                                                     |
| -------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Contraseña de administrador**                                                              | Los campos de contraseña viven **solo en el panel `Hosting`** (`ui.py:293-302`, propiedades `host_*`). **No existe campo de contraseña de administrador en el flujo de conexión.** Su única función es autorizar a **expulsar usuarios** (`porcelain.kick` comprueba `is_admin()`); no concede derechos de replicación. **Efecto colateral grave y ajeno a su propósito**: la purga del Cliente se decide con un campo del _preset_ de conexión que ninguna UI expone y que vale `False` por defecto ⇒ **al conectar por LAN la escena se purga siempre**; solo se libra el preset `localhost` embarcado, que trae `use_admin_password = True` | **Se retiran `operators.py:345-346`.** La purga queda gobernada únicamente por el diálogo confirmado (§2.3 punto 4). **Sin cambios de UI**: la separación Host/Conectar ya es correcta. Análisis completo en TDD §17.K.9 DD-38                                                                                        |
| **`Follow user view`** (`wm.session_view_snap`; hasta la v2.13, «snap to user»)              | Operador modal a 10 Hz que **sobrescribe la matriz de vista del viewport** con la del usuario elegido. Solo se detiene con `Esc`, clic derecho o desactivándolo a mano. **Por eso, si el revisor orbita, la vista vuelve al Host**: es fricción real                                                                                                                                                                                                                                                                                                                                                                                           | **Cambia en la v2.14; las reglas están debajo de la tabla.** Se apaga solo en cuanto quien lo activó mueve su vista. Requisito de R1                                                                                                                                                                                  |
| **`Follow user playhead`** (`wm.session_timeline_snap`; hasta la v2.13, «snap to user time») | Operador modal a 20 Hz que ejecuta `context.scene.frame_current = <frame del otro usuario>`. Mientras está activo, el Cliente **sigue el tiempo del Host** en lugar de reproducir su propio bucle                                                                                                                                                                                                                                                                                                                                                                                                                                              | **Se conserva, y cambia en la v2.14: se apaga solo si quien lo activó mueve su playhead o empieza a reproducir** (reglas debajo de la tabla). Es una elección explícita y reversible del usuario, no el addon alterando el timeline por su cuenta (§3.1). Al desactivarlo, el Cliente recupera su bucle independiente |

**Reglas de los dos (v2.14).** Trabajan a 60 Hz en lugar de 10 y 20, para que se vean fluidos. La vista solo se envía a ese ritmo mientras alguien la sigue. El playhead solo se mueve cuando cambia el fotograma del otro. Quien va lento salta a lo más reciente, sin acumular retraso. Los ven todos los usuarios, también el Host, porque siguen a quien se elija en la lista. El botón se ve encendido solo en el usuario al que se sigue. Pulsarlo sobre otro usuario pasa a seguir a ese otro, y si el seguido se desconecta, se apaga.

**`Follow user view`:**

- Actúa en la vista 3D donde se pulsa, y la muestra como la tiene el otro: perspectiva, ortográfica o cámara. En cámara, el encuadre se centra y cabe entero.
- Se apaga al orbitar, desplazar, hacer zoom o cambiar de vista, con cualquier ratón, tecla o dispositivo, también dentro de la cámara. Un clic izquierdo no lo apaga. Esc y el clic derecho, sí.
- Si el otro mira por una cámara, se ve esa cámara en el fotograma propio. **La cámara activa de la escena propia no cambia.**
- Si el otro está en otra escena, lleva a ella en cuanto haya llegado, y sigue con él si cambia. Al apagarse, el usuario se queda en esa escena.
- Si `Follow scene` y `Follow user view` piden escenas distintas, gana el último que se activó y el otro se apaga.

**`Follow user playhead`:**

- Si al pulsarlo se estaba reproduciendo, la reproducción propia se para: lo ha pedido su usuario. No pone a reproducir a nadie.
- Si el otro está en otra escena, espera sin mover nada hasta que los dos estén en la misma.

**Si varios usuarios se siguen en círculo**, uno se queda quieto y los demás van con él. Nunca rebotan.

**Nota.** `Follow user view` no es `Follow active camera`: el primero mueve la vista 3D y el segundo solo cambia qué cámara es la activa. Conviene no confundirlos al diagnosticar.

**Varios revisores.** R1 admite **un Host y N Clientes simultáneos**. Es capacidad heredada del addon base y **sigue funcionando**; se documenta y se protege, no se rediseña.

### 3. RESTRICCIONES FUNDAMENTALES

#### 3.1 NO PAUSAR EL CLIENTE

- Bajo ninguna circunstancia el sistema debe pausar, detener, ni alterar el timeline del Cliente.
- El Cliente reproduce su bucle de animación de forma continua e ininterrumpida.
- Toda la lógica de sincronización debe funcionar alrededor del bucle del Cliente, no en contra de él.
- No se debe ejecutar bpy.context.screen.is_animation_playing = False en el Cliente como parte del flujo de Live Sync.
- No se debe ejecutar bpy.context.scene.frame_set() en el Cliente para forzar un frame específico como parte del flujo de Live Sync.
- **La prohibición cubre cualquier mecanismo equivalente**, no solo la llamada literal: asignar `scene.frame_current` desde un temporizador u operador modal tiene el mismo efecto que `frame_set()`.
- **Única excepción (v2.10): al entrar en la sesión**, el Cliente se coloca una sola vez en el fotograma en el que está el Host, cuando pasa a su escena. Después nada vuelve a mover su playhead, salvo que su usuario lo pida, y entrar no detiene la reproducción. **En ese mismo momento (v2.13)**, el Dope Sheet, la línea de tiempo y el Graph Editor que tenga a la vista se centran una vez en el playhead, sin cambiar el zoom.
- **La vista 3D, solo al entrar (v2.14).** En ese mismo momento, la vista 3D más grande del Cliente entra una vez en la cámara activa, como con `0` en el teclado numérico, con el encuadre centrado y entero, como con `Inicio` (Home). Si la escena no tiene cámara, toma la vista del Host. Sus otras vistas 3D no se mueven. Después nada la mueve, salvo `Follow user view`.
- **Ir a otra escena porque el usuario lo pide (v2.14).** Con `Follow scene` o `Follow user view`, la primera vez que un Cliente llega a una escena entra en el fotograma de aquel a quien sigue; si ya había estado en ella, encuentra el suyo. El Host conserva siempre su propio fotograma. Cambiar de escena **no detiene la reproducción**: continúa en la escena nueva.
- **Alcance exacto de la prohibición: el comportamiento automático del addon.** Lo que nunca puede ocurrir es que el sistema altere el timeline del Cliente **por su cuenta**, como parte del flujo de sincronización. **No** se prohíbe ofrecer al usuario un control **explícito, voluntario y reversible** para seguir el tiempo del Host: eso es el usuario manejando su propio timeline, no el addon imponiéndoselo. Los controles `Follow` (§2.5 y §2.6) son de esa clase. Por lo mismo, `Follow user playhead` puede parar la reproducción de quien lo pulsa (v2.14): es su usuario quien pide ir donde está otro.

**Presencia/playhead (ADR-001).** El playhead de cada peer se transmite como metadato de presencia. Mostrar el frame de otro peer en la UI no autoriza mover automáticamente el timeline local. Ningún receptor ejecuta `frame_set()` ni asigna `frame_current` automáticamente por presencia, salvo esa única vez al entrar. `Follow scene`, `Follow user view` y `Follow user playhead` son acciones explícitas del usuario.

#### 3.2 NO SILENCIAR EL HUESO

- El hueso (o los huesos) que el Host está transformando NO debe ser silenciado. No se debe usar fcurve.mute = True sobre las curvas F del hueso editado.
- El hueso que el Host está editando NO debe ser congelado ni desconectado de la animación.
- El hueso debe continuar animándose normalmente dentro del bucle del Cliente.
- La edición del Host se manifiesta como un keyframe temporal insertado o sobrepuesto en el frame específico donde el Host está trabajando.

#### 3.3 NO USAR ACTION SWAPPING (con excepción D-60)

- NO se debe hacer Action swapping cuando existe un Action utilizable: no intercambiar Acciones (`animation_data.action`), no reemplazar la Acción original del Cliente por otra Acción, no desconectar la Acción original del Armature durante la edición interactiva.
- Los keyframes temporales se insertan o sobreescriben dentro del Action utilizable existente del Cliente.
- **Excepción D-60:** cuando la armadura no tiene animación utilizable (sin Action asignada, o Action/slot que no la anima), el Cliente crea un **Action temporal con keyframes temporales**. No es swapping porque no hay Action original que reemplazar; se elimina en la limpieza y solo se vuelve permanente si el Host inserta un keyframe real que llega por porcelain.
- El Action temporal es local del Cliente, nunca se publica y no debe dejar datablocks huérfanos.

#### 3.4 NO CREAR KEYFRAMES MASIVOS

- NO se deben crear 60 keyframes por segundo ni keyframes en cada frame del bucle.
- Solo se manipula UN keyframe temporal por hueso editado, ubicado en el frame específico del Host.
- Ese keyframe se actualiza (no se recrea) cada vez que el Host mueve el hueso durante la misma transformación interactiva.
- **Excepción, §5.13**: mientras el Host arrastra keyframes, el Cliente mueve esos mismos keyframes en su copia. No crea ninguno que el Host no tenga.
- **Mientras el usuario del Cliente arrastra keyframes en su propio Blender** (v2.11), el keyframe temporal espera. Al soltar, se pone al día con el último estado del Host. Si lo que arrastra es el propio keyframe temporal, al soltarlo vuelve al fotograma del Host sin dejar copia; y si el Host ha deseleccionado entre tanto, se retira en ese momento (v2.13).

#### 3.5 MODIFICACIÓN TEMPORAL DE LA ANIMACIÓN DEL CLIENTE

- La animación del Cliente es modificada temporalmente durante la edición interactiva del Host. Esto es necesario, esperado y aceptable.
- Se insertan o sobreescriben keyframes en el frame específico donde el Host está trabajando.
- Los valores originales de los keyframes afectados se guardan en memoria antes de cualquier sobreescritura.
- Si el Host cancela la edición, los valores originales se restauran completamente, devolviendo la animación a su estado previo a la edición interactiva.
- Si el Host confirma la edición, el commit/push real del repositorio actualiza los datos de la animación. Los datos temporales son reemplazados por los datos confirmados.
- Ninguna modificación temporal debe sobrevivir a la cancelación de la edición ni convertirse en permanente fuera del flujo de commit/push del repositorio. **En R1 esto es incondicional: no sobrevive ningún keyframe temporal.** Al quitarlo, la curva queda como estaba, **incluidas las asas de los keyframes vecinos**. Los keyframes arrastrados en vivo siguen §5.13.
- _[Reservado para la PKU, no aplica a R1]_: el modo `Phantom Keyframe Mode` podrá autorizar la persistencia deliberada de keyframes fantasma. Mientras esa versión no exista, la cláusula anterior no tiene excepciones.

#### 3.6 RENDIMIENTO

- NO usar bone.keyframe_insert() estándar de Blender. Es demasiado lento para operaciones en tiempo real porque recalcula tangentes, actualiza el depsgraph y dispara handlers internos.
- SÍ usar fcurve.keyframe_points.insert(frame, value, options={'FAST'}) para inserción rápida de keyframes.
- El stream de datos de transformación en vivo debe usar un canal TCP directo, evitando pasar por porcelain.commit() y porcelain.push() que son operaciones pesadas de repositorio y generan historial de commits.

#### 3.7 THREADING

- NO usar hilos de Python (threading) para leer/escribir datos de `bpy.data`. Blender no es thread-safe para datos de escena y el acceso desde hilos secundarios causa crashes (Segmentation Fault).
- SÍ usar bpy.app.timers o handlers nativos de Blender (depsgraph_update_post, frame_change_post, etc.) para tareas periódicas o reactivas.

#### 3.8 EL CLIENTE PUEDE SELECCIONAR (restricción afirmativa)

**El Cliente sí puede seleccionar armaduras y huesos, incluidos los que el Host está editando**, para observar en vivo cómo se generan los keyframes. Es un derecho del usuario del visor, no un efecto colateral tolerado.

- La protección del Cliente es sobre sus **datos**, no sobre su **interacción**. INV-3 protege la integridad de la animación; no restringe la selección.
- **La seleccionabilidad del Cliente no se gobierna por propiedad ni por solo-lectura.** Un datablock que el Cliente no puede publicar sigue siendo seleccionable.
- Por tanto, **queda prohibido** cualquier mecanismo que fuerce `hide_select` sobre los objetos del Cliente en función de quién los posee o de si son de solo lectura. Un temporizador que reescriba `obj.hide_select` periódicamente según la propiedad viola este requisito.
- El Cliente puede además activar y desactivar físicas de terceros (por ejemplo Wiggle Bones) para evaluar su resultado. **El resultado de esa evaluación nunca se commitea ni se pushea.**

**Ctrl+Z en el Cliente** devuelve al estado del Host lo último que se cambió en el Cliente. No deshace nada del Host, no publica nada y no quita lo recibido. No hay rehacer. Dentro de Edit Mode no actúa: al salir, un Ctrl+Z devuelve la malla entera. Los valores cambiados en paneles se devuelven con `Revert`. Ctrl+Z detiene la reproducción del Cliente, porque así funciona en Blender.

**Físicas y keyframe temporal: no hay conflicto, por diseño.** Las físicas actúan **sobre** los keyframes ya insertados, no en su lugar. El keyframe temporal es un keyframe real dentro del Action existente o del Action temporal creado cuando no hay Action utilizable (§3.3, D-60), así que la simulación lo toma como objetivo exactamente igual que tomaría un keyframe confirmado. El principio es el mismo que en Blender vanilla: con un hueso padre sin físicas y un hijo con físicas **y con keyframes**, al mover el padre el hijo combina correctamente lo que dicen los keyframes con lo que dice la física. **El overlay hereda ese comportamiento sin necesidad de ningún mecanismo especial.**

**Interacción vanilla conocida, no defecto de este producto.** Si se activan físicas en el **mismo hueso que se está transformando**, hay flickering: la física interfiere con la posición a la que el usuario quiere llevar el hueso. Ocurre igual **sin** el addon instalado. No se corrige aquí y no se considera un fallo de Playblast.

#### 3.9 PRESERVACIÓN DEL ESTADO DE VISTA Y RESTRICCIÓN DEL HOST

**Requisito normativo.** Todo lo que el Host tenga oculto, excluido o no seleccionable debe llegar al Cliente **en el mismo estado** y restaurarse al conectarse. Que un interruptor esté desactivado en el Host y aparezca activado en el Cliente es un **defecto**, no una diferencia aceptable.

El alcance cubre **todas las capas**, no solo los objetos. Enumeración a nivel de propiedad RNA:

| Capa                 | Propiedad                               | Efecto                                       |
| -------------------- | --------------------------------------- | -------------------------------------------- |
| `Object`             | `hide_select`                           | No seleccionable                             |
| `Object`             | `hide_viewport`                         | Oculto global en viewport (icono de monitor) |
| `Object`             | `hide_render`                           | Excluido del render                          |
| `Collection`         | `hide_select`                           | Colección no seleccionable                   |
| `Collection`         | `hide_viewport`                         | Colección oculta global en viewport          |
| `Collection`         | `hide_render`                           | Colección excluida del render                |
| `LayerCollection`    | `exclude`                               | Colección excluida del View Layer            |
| `LayerCollection`    | `hide_viewport`                         | Oculta en este View Layer (icono de ojo)     |
| `LayerCollection`    | `holdout`                               | Holdout                                      |
| `LayerCollection`    | `indirect_only`                         | Solo contribución indirecta                  |
| **DATA de armadura** | `Bone.hide`                             | Visibilidad del hueso                        |
| **DATA de armadura** | Visibilidad de las **bone collections** | Visibilidad de grupos de huesos              |

**Notas normativas de esta enumeración.**

1. **La visibilidad de los huesos vive en la DATA de la armadura, no en la pose.** Serializar la pose no la transporta. Es la causa de que este requisito se pasara por alto.
2. `Collection.hide_viewport` y `LayerCollection.hide_viewport` **son dos interruptores distintos** (global frente a por-View-Layer) y ambos deben preservarse. No son intercambiables.
3. El tipo RNA correcto es **`bpy.types.LayerCollection`**. Los identificadores `RESTRICT_VIEW_OFF` / `RESTRICT_RENDER_OFF` / `RESTRICT_SELECT_OFF` son iconos del outliner, **no propiedades**, y no deben usarse para especificar este requisito.
4. **Candidata pendiente de verificación**: el ojo del outliner (tecla `H`) es por View Layer y se consulta con `Object.hide_get()` / `hide_set()`, no con `Object.hide_viewport`. Si se confirma, se añade a la tabla. Registrada como VP-05 en el TDD; no se afirma como hecho hasta comprobarlo en 5.2.0 LTS.
5. La enumeración es **ampliable de forma declarativa**. Si aparece otra capa de estado de vista, se añade a la tabla sin rediseñar el mecanismo.
6. **Todas** estas propiedades deben serializarse en el volcado del datablock y restaurarse en la carga del Cliente. Hoy la mayoría **no se serializa en absoluto**, que es la causa raíz del defecto.
7. **Serializar no basta: el cambio también tiene que publicarse.** Hasta la fase 5, un hueso seleccionado en Modo Pose bloqueaba los commits de `Object` y `Armature`, y un interruptor de visibilidad cambiado en ese estado no salía del Host. **Desde P5-07 esos cambios se publican en cuanto Blender queda en reposo, sin deseleccionar**; falta que los interruptores se serialicen (punto 6). **El requisito de esta sección incluye que el cambio llegue**, no solo que sepa serializarse; la implementación debe conservar la protección de rendimiento.

### 4. FUNCIONALIDAD 1: TOGGLE GLOBAL DE COMMIT/PUSH CONSTANTE

> ### ⚠ FUERA DE SOPORTE EN R1
>
> **Esta funcionalidad está implementada y sigue siendo utilizable, pero no tiene soporte en la release 1.0.0.** No es un requisito de R1: no se garantiza su comportamiento, no se mantiene y no se corrigen sus defectos.
>
> **Nota v2.4 (HER-02): se retira del producto.** Superada la decisión v2.3 de «no se retira»: el mantenedor encarga eliminar F1 (toggle maestro, armado por datablock, operador de armado y rama de commit continuo). Todos los tests se hicieron con F1 desactivado y la arquitectura nueva (porcelain durable + stream de pose) lo sustituye. Se conservan el commit/push one-shot y F2 (Pose Live Sync). **ELIMINADO en fase 4b (DD-50, P4B-02; VP-27 PASS, `2bd2592`, tag `r1-fase-4b`): el toggle maestro, el armado por datablock, el operador de armado y la rama de commit continuo ya no existen en el código.**
>
> **Por qué.** El objetivo del producto es la **transmisión inteligente de datos**, no la transmisión masiva de commits. F1 es precisamente el mecanismo de commit continuo masivo por datablock. El canal rápido TCP de F2 existe porque los commits constantes de transformación provocaban un lag enorme.
>
> **Nota sobre el nombre.** La etiqueta `Live Sync` para F1 está mal elegida: el «live sync» real es el canal rápido TCP de F2 (`Pose Live Sync`). Se conserva el nombre por no alterar la interfaz, y se documenta la ambigüedad aquí.
>
> **No confundir F1 con porcelain.** El commit/push del repositorio **no** queda fuera de soporte: es fundamental para el producto y es la vía por la que llegan al Cliente los datos confirmados, incluidos los keyframes insertados. Lo que queda sin soporte es el **armado continuo por datablock**.
>
> **Recuperación.** Podría consolidarse en una versión posterior, posiblemente en la `Phantom Keyframe Update`. Por eso esta sección se conserva completa en lugar de borrarse.
>
> **Defaults verificados al conectar**, en ambos peers: `Pose Live Sync` **activado**, `Live Sync` (F1) **desactivado**. El flujo de trabajo esperado y probado es con F1 desarmado.

#### 4.1 Comportamiento Actual del Addon (Vanilla)

En el panel Repository del addon (pestaña Multiuser en la barra lateral N de la Vista 3D), cada data block (objeto, material, malla, colección, escena, etc.) tiene un botón individual de commit/push (wm.session_datablock_commit).

Al presionar ese botón, se ejecuta:

```python
porcelain.commit(session.repository, target_uuid)
porcelain.push(session.repository, 'origin', target_uuid, force=True)
```

Esto envía manualmente ese data block específico al servidor. Es una operación de una sola vez.

#### 4.2 Cómo funciona el depsgraph y el handler actual

Blender tiene un sistema llamado Dependency Graph (Depsgraph). Es un registro interno que rastrea todas las relaciones entre los datos de la escena. Cada vez que algo cambia en la escena (mueves un objeto, cambias un material, editas una malla, modificas un hueso, etc.), el depsgraph registra ese cambio y dispara una señal llamada `depsgraph_update_post`.

El addon Multi-User ya tiene un handler que escucha esta señal. Está en el archivo `handlers.py` y se llama `on_scene_update`.

> **El bloque siguiente es una instantánea del addon VANILLA**, no del estado actual del código. Se conserva por su valor didáctico. El handler real añade la puerta por rol (`can_publish`), el gate de arrastre interactivo y filtros por tipo de datablock durante el stream de pose. Ilustrativo (§0.1).

```python
@persistent
def on_scene_update(scene):
    """Forward blender depsgraph update to replication"""
    if session and session.state == STATE_ACTIVE:
        blender_depsgraph = bpy.context.view_layer.depsgraph
        dependency_updates = [u for u in blender_depsgraph.updates]

        for update in reversed(dependency_updates):
            update_uuid = getattr(update.id.original, 'uuid', None)
            if update_uuid:
                node = session.repository.graph.get(update_uuid)
                check_common = session.repository.rdp.get_implementation(update.id).bl_check_common
                if node and (node.owner == session.repository.username or check_common):
                    if node.state == UP:
                        porcelain.commit(session.repository, node.uuid)
                        porcelain.push(session.repository, 'origin', node.uuid)
```

Cada vez que cambia algo en la escena, esta función se ejecuta y recibe una lista de todos los data blocks que fueron modificados. Luego verifica condiciones de ownership y estado antes de hacer commit/push.

#### 4.3 Qué detecta y qué NO detecta el depsgraph

Esto es fundamental para entender el alcance de la Funcionalidad 1:

| Acción del usuario                                                | ¿Se dispara depsgraph_update_post? | ¿La Funcionalidad 1 lo detecta? |
| ----------------------------------------------------------------- | ---------------------------------- | ------------------------------- |
| Mover un objeto en el viewport y soltar (confirmar)               | ✅ Sí                              | ✅ Sí                           |
| Cambiar una propiedad en el panel de propiedades                  | ✅ Sí                              | ✅ Sí                           |
| Cambiar un material (color, rugosidad, etc.)                      | ✅ Sí                              | ✅ Sí                           |
| Añadir o eliminar un keyframe                                     | ✅ Sí                              | ✅ Sí                           |
| Presionar R/G/S y mientras estás arrastrando (antes de confirmar) | ❌ No                              | ❌ No                           |
| Editar una malla en Edit Mode y confirmar                         | ✅ Sí                              | ✅ Sí                           |
| Presionar ESC para cancelar una transformación                    | ❌ No (no hubo cambio)             | ❌ No                           |

Conclusión crítica: La Funcionalidad 1, basada en el depsgraph, es completamente ciega a las transformaciones interactivas (R, G, S) antes de que el usuario confirme la operación. Esto no es un error ni una limitación de nuestra modificación; es el comportamiento nativo de Blender. Las transformaciones interactivas son cubiertas por la Funcionalidad 2 (ver Sección 5).

#### 4.4 Comportamiento Deseado con la Modificación

Se añade un Toggle Global en la interfaz del addon.

**Cuando el Toggle Global está DESACTIVADO:**

- Todo funciona exactamente igual que el addon vanilla.
- Los botones individuales de commit/push siguen siendo botones normales de una sola acción.
- Al presionar un botón, se hace un commit/push manual de una sola vez para ese data block.

**Cuando el Toggle Global está ACTIVADO:**

- Los botones individuales de commit/push se convierten en toggles (botones presionables con estado visual depress=True/False).
- Cada toggle individual controla si ese data block específico hace commit/push constantemente. "Constantemente" significa: cada vez que el depsgraph detecta un cambio en ese data block, se ejecuta commit/push automáticamente. Si no hay cambios, no se envía nada.
- **Matiz importante**: la proporción «un cambio → un commit/push» **no se sostiene durante el arrastre interactivo ni con un stream de pose activo**. El gate de arrastre silencia porcelain mientras el usuario arrastra, y durante el stream, la pose y la transformación de Object y Armature no se publican por porcelain; sus demás cambios sí, en cuanto Blender queda en reposo. Así no se congela la máquina. Ese gate no es un defecto de F1: es lo que evita que los commits masivos bloqueen el equipo.
- Al activar un toggle individual:
  - Se hace un commit/push inmediato de ese data block.
  - Se registra ese data block en un diccionario de seguimiento (shared_data.session.live_sync_nodes) para commit/push automático en cada cambio posterior detectado por el depsgraph.
- Al desactivar un toggle individual:
  - Se detiene el commit/push automático para ese data block.
  - El data block se elimina del diccionario de seguimiento.
  - Vuelve a requerir commit/push manual.
- Al desactivar el Toggle Global:
  - Todos los toggles individuales se desactivan.
  - Se limpia el diccionario de seguimiento.
  - Todos los data blocks dejan de hacer commit/push constante.
  - Los botones vuelven a ser botones normales de commit/push manual de una sola vez.

#### 4.5 Archivos a Modificar para esta Funcionalidad

| Archivo          | Modificación                                                                                                                                                                       |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ui.py`          | `draw_commit_control()` dibuja el toggle o el botón según el estado del toggle global. `draw_property()` dibuja la fila del datablock, no el toggle.                               |
| `operators.py`   | Operador `SessionToggleLiveSync` (`wm.session_toggle_live_sync`).                                                                                                                  |
| `handlers.py`    | `on_scene_update()` ejecuta commit/push automático en los datablocks registrados como «live sync».                                                                                 |
| `preferences.py` | La propiedad booleana vive en `SessionProps` como `WindowManager.session.global_live_sync`. **No existe `properties.py`** y la propiedad no se llama `multiuser_global_live_sync`. |

#### 4.6 Estructura de Datos para el Estado de Live Sync

El estado se inicializa como un diccionario vacío en SessionData. Contiene únicamente los UUID de los nodos activados; las claves desactivadas se eliminan. Si un UUID no está presente, su estado se considera desactivado.

```python
# Ejemplo de estado con dos nodos activos
shared_data.session.live_sync_nodes = {
    "uuid-del-nodo-1": True,
    "uuid-del-nodo-2": True,
}

# Comprobación: un nodo ausente se considera desactivado
is_live = shared_data.session.live_sync_nodes.get("uuid-del-nodo-3", False)
```

#### 4.7 Lógica del Handler Modificado (on_scene_update)

Dentro del handler on_scene_update en handlers.py, se debe añadir una condición adicional:

```python
if node and can_publish(node, session.repository.username, check_common, host_peer):
    is_live = shared_data.session.live_sync_nodes.get(node.uuid, False)

    # Rechazar commits de objeto/armadura durante pose-stream activo
    if live_sync.pose_stream_active() and is_live:
        continue

    # El “live sync” armado no reemplaza el control de publicación,
    # pero sí hace que el nodo se considere de alta prioridad:
    if is_live or node.state == UP:
        try:
            porcelain.commit(session.repository, node.uuid)
            porcelain.push(session.repository, 'origin', node.uuid)
        except Exception as e:
            logging.error(f"Live Sync Push Error: {e}")
```

#### 4.8 Lógica de la Interfaz (`draw_commit_control` en ui.py)

```
SI toggle_global_activo:
    dibujar operador "wm.session_toggle_live_sync" como toggle (depress=True/False)
    el estado visual del toggle refleja si ese nodo está en live_sync_nodes
SI NO:
    dibujar operador "wm.session_datablock_commit" como botón normal (comportamiento vanilla)
```

#### 4.9 Limitación Explícita de la Funcionalidad 1

La Funcionalidad 1 solo detecta cambios confirmados por el usuario, es decir, cambios que ya fueron escritos en `bpy.data`. Esto incluye:

- Mover un objeto y soltar.
- Cambiar una propiedad.
- Confirmar una transformación con click izquierdo o Enter.
- Añadir o eliminar keyframes.

La Funcionalidad 1 NO detecta cambios en curso que aún no han sido confirmados. Esto incluye:

- Estar rotando un hueso con R (sin haber hecho click aún).
- Estar moviendo un objeto con G (sin haber hecho click aún).
- Estar escalando con S (sin haber hecho click aún).

Estos cambios en curso son responsabilidad exclusiva de la Funcionalidad 2 (Live Sync de Modo Pose), descrita en la Sección 5.

### 5. FUNCIONALIDAD 2: LIVE SYNC DE POSE Y TRANSFORMACIÓN DE OBJETOS (Transformaciones Interactivas)

#### 5.1 El Problema

En Blender vanilla, cuando estás en Modo Pose y presionas R (rotar), G (mover) o S (escalar) sobre un hueso:

- El hueso muestra la transformación visualmente en el viewport.
- Blender actualiza la representación visual interna (el depsgraph evaluado).
- Pero Blender NO escribe el cambio en `bpy.data` hasta que confirmas la operación (click izquierdo o Enter).
- El handler depsgraph_update_post NO se dispara durante la transformación interactiva.
- Por lo tanto, el addon Multi-User no detecta el cambio y no hace commit/push.
- El Cliente no ve la transformación hasta que el Host confirma.

#### 5.2 La Solución: Stream TCP Directo + Keyframe Temporal en el Frame del Host

Se implementa un canal de comunicación paralelo al sistema de repositorio (porcelain) del addon. Este canal envía datos de transformación en tiempo real directamente por TCP, sin pasar por el sistema de commits.

**El canal es un socket independiente, no un canal multiplexado dentro del socket de la réplica.** Escucha en el **puerto base + 1**, con su propio entramado de mensajes y sus propios hilos de red. Consecuencia operativa: la operación remota necesita **dos puertos abiertos** (§2.4). El multiplexado en un único socket queda como evolución futura, no como requisito de R1.

En el Cliente, la transformación recibida se manifiesta como un keyframe temporal insertado o sobrepuesto en el frame específico donde el Host está trabajando. El resto de la animación del Cliente sigue reproduciéndose normalmente. El hueso editado sigue animándose en todos los demás frames; solo en el frame específico del Host se muestra la pose editada.

#### 5.3 Flujo del Host (Editor)

> **Disparador: la SELECCIÓN, no el arrastre.** El stream se abre cuando hay huesos seleccionados en Modo Pose, sin exigir que el usuario pulse R, G o S. El arrastre es un caso **dentro** del stream, no su condición de apertura. Esto es lo que permite que el overlay siga al hueso seleccionado y al frame del Host mientras hace scrub, y que el visor vea la pose seleccionada aunque el Host no arrastre nada.
>
> El gate de arrastre existe **aparte** y su única función es silenciar porcelain mientras el usuario arrastra, para que los commits masivos no congelen la máquina. No gobierna el stream de pose.

**Paso 1: Apertura del stream por selección**

1. El Host entra en Modo Pose y selecciona **uno o varios huesos**, de **una o varias armaduras** (§5.11).
2. Se detecta la selección. Se envía por TCP una señal `"start"` **por cada hueso seleccionado**, con:
   - UUID de la armadura **dueña de ese hueso**
   - Nombre del hueso
   - Frame actual del Host (`current_frame`)
3. Se envía de inmediato la pose visual actual, para que el visor no quede esperando un intervalo completo.
4. Si la selección cambia en caliente, los huesos añadidos reciben `"start"` y los retirados reciben `"end"`. El stream no se cierra y se reabre: se ajusta.

**Paso 2: Transformación en curso**

5. Mientras el Host mueve, rota o escala el hueso (sin confirmar aún):

- Se lee la pose visual usando `evaluated_get(depsgraph)`, que es la única forma de obtener la transformación tal como se ve en pantalla antes de confirmar (ver §5.9).
- Se envía por el **canal TCP directo** una señal `"update"` con:
  - UUID de la armadura dueña del hueso
  - Nombre del hueso
  - Frame actual del Host
  - **Canales crudos**: `location`, `rotation`, `scale`
  - **`rotation_mode`** del hueso
- **Los canales crudos son normativos, no un detalle de implementación.** Una matriz no puede representar más de una vuelta completa: un euler de 270° del Host se descompondría en −90° en el visor. Misma pose visible, valor almacenado distinto, y la animación del visor reproduciría mal. Enviar los canales crudos junto al modo de rotación preserva la fidelidad.
- Frecuencia: hasta **60 Hz**, el valor que eligió el mantenedor tras compararlo con 30 y 20 (VP-29). **Solo se envían los huesos que han cambiado.** Todos los huesos de un mismo instante viajan juntos, en un mensaje por armadura. Cuando entra un visor, el Host envía el estado completo enseguida. Además, mientras dura la selección, lo envía una vez por segundo como **latido**.
- Si el Host hace scrub durante la edición, el overlay del visor **se mueve al nuevo frame** y el frame anterior se restaura (§9.3).

**Paso 3a: Confirmación (click izquierdo o Enter)**

6. El Host confirma la transformación.

- Blender escribe el cambio en `bpy.data` y el depsgraph se dispara.
- **La confirmación NO cierra el stream.** El hueso sigue seleccionado, así que el overlay del visor sigue vivo y siguiendo al Host.
- Los datos confirmados viajan al Cliente por **porcelain**, no por este canal (§6).

**Paso 3b: Cancelación (click derecho o ESC)**

7. El Host cancela la transformación.

- Blender NO escribe nada en `bpy.data`; el hueso vuelve a su pose previa.
- El stream sigue abierto mientras el hueso siga seleccionado. Al deseleccionar, la comparación de pose del paso 4 dará «cancelada» y el visor restaurará.

**Paso 4: Cierre del stream por deselección**

8. El Host deselecciona el hueso (o cambia de armadura activa, o sale de Modo Pose).

- Se envía `"end"` **por cada hueso retirado**, con `frame` y con `is_cancelled`.
- **`is_cancelled` se calcula comparando la pose actual del hueso contra la instantánea tomada al abrir el stream**, con una tolerancia. El criterio es **«¿cambió la pose?»**, no «¿se insertó un keyframe?»:

| Situación al deseleccionar                        | `is_cancelled` | Qué debe hacer el Cliente                             |
| ------------------------------------------------- | -------------- | ----------------------------------------------------- |
| Se seleccionó y no se movió el hueso              | `true`         | Restaurar; no queda rastro                            |
| Se canceló la transformación (Esc / clic derecho) | `true`         | Restaurar; no queda rastro                            |
| Se confirmó R/G/S, con o sin keyframe insertado   | `false`        | Aplicar la regla de lo confirmado sin keyframe (§5.4) |

- **Al recibir `"end"`, el Cliente restaura el overlay en ambos casos.** Lo confirmado en un canal que nada anima llega además como dato definitivo (§5.4). La diferencia entre `true` y `false` queda registrada para la PKU, no para R1.

#### 5.4 Flujo del Cliente (Visor)

**Paso 1: Recepción de la señal "start"**

1. El Cliente está reproduciendo su animación en bucle normalmente.
2. Recibe la señal "start".
3. Identifica el hueso y el frame del Host.
4. Guarda en memoria los valores originales del keyframe existente en ese frame (si existe) y anota qué Action/slot/curvas tuvo que crear (§5.6, D-60). Esto es necesario para poder restaurar la animación al cerrarse el stream.
5. Prepara el estado para recibir actualizaciones.

**Paso 2: Recepción de señales "update"**

6. Recibe señales "update" continuamente mientras el Host edita.
7. Inserta o actualiza el keyframe temporal en el frame del Host con los canales recibidos, interpretados según su `rotation_mode` (§5.7). Si la curva F del canal no existe, la crea (§5.6, Caso C).

- Usa fcurve.keyframe_points.insert(frame, value, options={'FAST'}) para rendimiento.
- NO crea un keyframe nuevo cada vez. Si ya existe el keyframe temporal en ese frame, actualiza su valor.

8. La animación del Cliente sigue reproduciéndose. El keyframe temporal afecta únicamente el frame específico del Host.

9. Mientras el Cliente reproduce, la pose recibida se aplica antes de calcular cada fotograma: **cada fotograma se dibuja una sola vez**, sin parpadeo, y la reproducción conserva sus fps. La línea de tiempo y los editores de keyframes del Cliente muestran el keyframe temporal en cuanto se mueve.

**Paso 3: Cuánto vive el keyframe temporal**

10. **Mientras el hueso siga seleccionado en el Host, el keyframe temporal persiste indefinidamente.** No hay cuenta atrás ni caducidad. El usuario puede tomarse todo el tiempo que quiera para decidir si inserta un keyframe, moverse por el Dope Sheet, cambiar de frame o seguir ajustando la pose: el overlay sigue ahí y sigue al Host.

> **La ventana de decisión es la selección misma.** Ésa es la respuesta a «el keyframe temporal debe permanecer hasta que el usuario decida»: permanece mientras el Host mantenga el hueso seleccionado. No necesita un temporizador de gracia.

**Paso 4a: Recepción de `"end"` con cancelación (`is_cancelled = true`)**

11. El Cliente restaura los valores originales respaldados y elimina los keyframes que él insertó. No queda rastro de la edición.
12. Se liberan los respaldos.

**Paso 4b: Recepción de `"end"` con confirmación (`is_cancelled = false`)**

13. **El Cliente restaura el overlay de inmediato.** El orden es: procesar `"end"` → restaurar → aplicar después los datos del repositorio si llegan (§6.4).
14. Se liberan los respaldos.
15. Si el Host insertó un keyframe real, éste llega por porcelain y el Cliente lo aplica como dato definitivo. Si no lo insertó, rige la regla de lo confirmado sin keyframe.

> **Regla de lo confirmado sin keyframe.** Se aplica canal por canal, a huesos y a objetos (§5.12). El keyframe temporal se retira siempre al deseleccionar.
>
> - En un canal que ninguna Action, pista del NLA ni driver anima, lo confirmado es el dato definitivo: se publica por porcelain y se queda.
> - En un canal animado, el Cliente vuelve a la animación al deseleccionar. El Host sigue viendo lo confirmado hasta que cambia de fotograma, que es lo normal en Blender.
> - Lo cancelado y lo que no se movió se restaura siempre.

> **Por qué R1 restaura al deseleccionar.** Si se retiene el temporal esperando un push que puede no llegar —el caso exacto de confirmar sin insertar keyframe, donde el Action no cambia y por tanto no hay commit—, el keyframe queda en el Action del Cliente **sin plazo definido**. No es permanente: lo limpia el siguiente apply de ese Action, porque la carga borra todos los puntos de las curvas del dump y poda las curvas que el dump no trae. **Sobreviven las dos cosas: el keyframe y la curva que lo contiene.** El mecanismo es exacto: `_restore` primero quita los puntos que él insertó (`live_sync.py:1364-1366`) y después elimina las curvas inventadas **solo si se han quedado sin puntos** (`:1375-1381`). Al confirmar se vacían `backups` y `created_curves` (`:1157-1158`), así que no se ejecuta ni la retirada del punto ni la de la curva — y el punto que sobrevive es precisamente lo que impide que la curva se considere vacía. Pero mientras el Host no vuelva a tocar ese Action, el visor muestra **un keyframe real y visible en su Dope Sheet** que nadie insertó, en un hueso que el Host nunca keyeó. **Eso es el keyframe fantasma**, y §3.5 y §7.9 piden que en R1 no exista ninguno, no que desaparezca más tarde. La retención-hasta-reemplazo se implementará como período de gracia acotado en una versión posterior.
>
> **Coste aceptado.** Cuando confirmar, insertar keyframe y deseleccionar ocurren en rápida sucesión, el visor puede mostrar un **parpadeo breve** entre la restauración y la llegada del dato real. Se acepta y se registra como known issue (KI-01). Es preferible un parpadeo a un fantasma permanente.

#### 5.5 Resultado Visual en el Cliente

- El Cliente ve la animación corriendo en bucle normalmente.
- Todos los huesos se animan según la animación original.
- El hueso que el Host está editando también se anima normalmente en todos los frames.
- El hueso que el Host está editando también tiene el mismo comportamiento que vanilla.
- PERO, cuando el playhead del Cliente pasa por el frame específico donde el Host está trabajando, ese hueso muestra la pose editada por el Host en lugar de la pose original de ese frame.
- El reviewer puede ver cómo se ve la edición en contexto con las transiciones de entrada y salida de esa pose.

```
Cliente reproduce bucle:
Frame 1 → 2 → ... → 29 → [Frame 30: mano muestra la edición del Host] → 31 → ... → 100 → loop
                           ↑
                    Keyframe temporal insertado/sobrepuesto
                    con la pose que el Host está editando en vivo
```

#### 5.6 Detalle sobre la Modificación Temporal de la Animación del Cliente

La animación del Cliente sí se modifica temporalmente durante la edición interactiva. Esto es necesario y esperado. La modificación ocurre de la siguiente manera:

**Caso A: Ya existe un keyframe en el frame del Host (ej. frame 30)**

1. Se lee el valor actual del keyframe en el frame 30.
2. Se guarda ese valor en memoria como respaldo.
3. Se sobreescribe el keyframe en el frame 30 con el valor de la edición del Host.
4. La animación del Cliente queda temporalmente alterada en ese frame.

**Caso B: NO existe un keyframe en el frame del Host (ej. frame 30)**

1. Se inserta un keyframe nuevo en el frame 30 con el valor de la edición del Host.
2. La animación del Cliente queda temporalmente alterada (se añadió un dato que no existía).

**Caso C: NO existe la curva F del canal (requisito explícito de R1)**

Éste es el caso que la v1 no contemplaba y es **característica núcleo del producto**, no un caso límite.

1. El hueso puede tener keyframes en algunos canales y en otros no (por ejemplo solo `location` keyeado), o no tener ninguno.
2. Cuando la curva F del canal no existe, **el sistema la crea**. La creación es **explícita**: se busca la curva por ruta de datos e índice, y si no existe se crea y se inserta el punto. No se delega a Blender: la inserción rápida sobre una curva exige que la curva exista previamente.
3. **Se registra la procedencia** de cada curva creada, para poder distinguirla de las curvas legítimas del animador.
4. Una vez creada, Blender la evalúa por sí solo. No hace falta asignar un slot por curva.

> **Regla de protección, normativa e irrenunciable.** **No se poda ninguna curva inventada por el keyframe temporal mientras ese keyframe temporal siga vivo.** La poda de curvas solo puede ocurrir _después_ de que una recarga del repositorio haya invalidado el overlay, y **acotada por procedencia**: únicamente curvas que el overlay creó y que no figuran en los datos recibidos. **Nunca curvas legítimas del animador.**
>
> Esta característica ya funcionaba antes de que existiera el TDD. Se escribe como requisito precisamente para que una futura «limpieza» no la elimine creyendo que mejora algo.

**Caso D: NO existe Action utilizable (D-60)**

1. Si la armadura no tiene Action asignada, o la Action/slot asignada no anima la armadura, el sistema crea un Action temporal para esa armadura, con un slot y channelbag utilizables.
2. Crea las curvas F necesarias e inserta/actualiza un keyframe temporal por hueso seleccionado en el frame del Host.
3. Registra la procedencia del Action temporal, slot y curvas creadas.
4. Mientras el hueso siga seleccionado, el overlay persiste. Al deseleccionar/cancelar/desconectar sin keyframe real, se elimina el Action temporal y se restaura `animation_data.action` a su estado previo.
5. Si el Host inserta un keyframe real, el dato durable llega por porcelain y reemplaza al temporal; el keyframe queda permanente. Confirmar G/R/S sin keyear no lo vuelve permanente: el Action temporal se elimina y la transformación confirmada queda como dato definitivo, sin keyframe (§5.4).

**Restauración:**

- Si el Host cancela: en el Caso A se restaura el valor respaldado; en el Caso B se elimina el punto insertado; en el Caso C se elimina además la curva creada **si queda vacía**; en el Caso D se elimina el Action temporal completo.
- Si el Host confirma y deselecciona: rige la regla de lo confirmado sin keyframe (§5.4). Si llega un commit/push real, sus datos se aplican como definitivos. En el Caso D, si llegó un keyframe real por porcelain, se conserva el dato durable.
- Los respaldos guardan **solo datos simples** (valores, fotogramas, handles), nunca referencias vivas a curvas o keyframes: esas referencias quedan inválidas en cuanto el repositorio reconstruye el Action.

#### 5.7 Formato del Mensaje TCP (Canal Live Sync)

Esquema plano. `"start"` y `"end"` llevan un hueso por mensaje; `"update"` lleva **todos los huesos que cambiaron en ese instante** (v2.10). **Los nombres de campo son ilustrativos (§0.1); la obligatoriedad y el contenido son normativos.**

**Campos obligatorios en los tres tipos de mensaje**: `channel`, `action`, `armature_uuid`, `frame`, y `bone_name` de cada hueso. Lo que llegue sin `armature_uuid` o sin `bone_name` **se descarta**: sin ellos no hay forma de saber a qué hueso de qué armadura pertenece.

`"start"` — apertura por selección:

```json
{
  "channel": "live_sync",
  "action": "start",
  "armature_uuid": "uuid-de-la-armadura-duena",
  "bone_name": "DEF-Shaft_01",
  "frame": 30
}
```

`"update"` — pose en curso:

```json
{
  "channel": "live_sync",
  "action": "update",
  "armature_uuid": "uuid-de-la-armadura-duena",
  "frame": 30,
  "bones": [
    {
      "bone_name": "DEF-Shaft_01",
      "location": [0.0, 0.0, 0.0],
      "rotation_mode": "QUATERNION",
      "rotation": [1.0, 0.0, 0.0, 0.0],
      "scale": [1.0, 1.0, 1.0]
    }
  ]
}
```

`"end"` — cierre por deselección:

```json
{
  "channel": "live_sync",
  "action": "end",
  "armature_uuid": "uuid-de-la-armadura-duena",
  "bone_name": "DEF-Shaft_01",
  "frame": 30,
  "is_cancelled": false
}
```

**Notas normativas del contrato.**

- `rotation` se interpreta según `rotation_mode`. **`rotation_mode` es obligatorio en `"update"`**: sin él, un cuaternión y un euler son indistinguibles y el visor escribiría en la ruta de datos equivocada.
- **Los giros llegan con su valor exacto**, en huesos y en objetos (v2.13): 180°, 270°, −270° o varias vueltas se guardan igual en el Cliente que en el Host. Vale también para los datos definitivos que llegan por porcelain.
- `matrix_basis` **ya no se envía** (v2.10). Solo la leían visores de compilación anterior, y Host y Cliente deben usar la misma versión del add-on.
- **Saludo (v2.11).** Lo primero que envía el Host a cada visor que se conecta al canal es la versión de su add-on y el número de formato de los mensajes, que sube cada vez que el formato cambia. Si algo no coincide con lo del Cliente, o llega otro mensaje antes que el saludo, el Cliente **muestra un aviso con las dos versiones** y sigue en la sesión. Si lo que no coincide es el formato, no aplica nada del canal en vivo; los datos definitivos siguen llegando por porcelain.
- **`end` incluye siempre `frame`.** La v1 decía que «puede» incluirlo; es obligatorio.
- `armature_uuid` identifica a la **armadura dueña del hueso**, no a la armadura activa del Host. Es lo que hace posible el multi-armadura (§5.11).
- Un `"update"` que llegue sin `"start"` previo —visor que se conectó a mitad de la selección— **reconstruye el overlay**: trae toda la información que un `"start"` aporta. Pero si ese visor ya vio el `"end"` de ese hueso, el `"update"` es un resto en vuelo y **no debe resucitar el overlay**.

#### 5.8 Máquina de Estados del Live Sync

```
IDLE
  ↓ (Host SELECCIONA uno o varios huesos en Modo Pose → señal "start" por hueso)
INTERACTING
  ↓ (Host DESELECCIONA el hueso → señal "end" con is_cancelled por comparación de pose)
RESOLVING
  ↓ (el Cliente restaura el overlay y libera los respaldos)
IDLE
```

- **IDLE**: no hay huesos seleccionados en Modo Pose. El sistema está en reposo.
- **INTERACTING**: hay huesos seleccionados. El Cliente recibe `"update"` y actualiza su keyframe temporal. **Este estado abarca el arrastre, la confirmación, la cancelación y el scrub**: confirmar o cancelar no lo abandona.
- **RESOLVING**: el Cliente está restaurando el overlay de un hueso cuyo stream se cerró.
- La transición de salida de INTERACTING es la **deselección**, no la confirmación. Es la diferencia estructural respecto a la v1.

#### 5.9 evaluated_get() Explicado

Durante una transformación interactiva (modal operator), `bpy.data` no se actualiza hasta confirmar. Para leer la transformación visual real, se debe usar el depsgraph evaluado:

```python
depsgraph = bpy.context.evaluated_depsgraph_get()
evaluated_bone = pose_bone.evaluated_get(depsgraph)
matrix = evaluated_bone.matrix_basis
```

- `evaluated_get(depsgraph)` devuelve una copia temporal y evaluada del objeto/hueso, tal como se ve en pantalla en ese momento.
- Esto incluye transformaciones interactivas no confirmadas, modificadores aplicados visualmente, y cualquier otro cambio que sea visible en el viewport pero que aún no se haya escrito en `bpy.data`.
- **Importante**: `porcelain.commit()` lee de `bpy.data` (los datos originales), no del depsgraph evaluado. Por eso las transformaciones interactivas deben ir por el canal TCP directo y no por `porcelain`.

#### 5.10 Archivos a Crear/Modificar para esta Funcionalidad

| Archivo                         | Modificación                                                                                                                                                         |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `live_sync.py` (raíz del addon) | Motor del Live Sync. Desde la fase 5c (v2.13) cada tipo en vivo, la conexión y el keyframe temporal tienen su archivo en `live/`. **No está en `libs/replication/`** |
| `timers.py`                     | Temporizador que hace avanzar el stream y el applying. La detección es por selección, no por operador modal                                                          |
| `handlers.py`                   | Gate de arrastre que silencia porcelain; filtros por tipo durante el stream; puerta por rol                                                                          |
| `preferences.py`                | Propiedades `pose_live_sync` y `global_live_sync` en `SessionProps`                                                                                                  |

**Corrección respecto a la v1**: no existe `libs/replication/`, no existe `replication/session.py` y el canal **no** se inyecta en el socket TCP existente. Son un socket y unos hilos propios.

#### 5.11 MULTI-ARMADURA SIMULTÁNEA (requisito de R1)

**El usuario puede seleccionar huesos de varias armaduras a la vez y todas deben transmitirse.** No solo la armadura activa.

**Comportamiento requerido.**

1. Cada hueso seleccionado se transmite con el UUID de **su propia** armadura, no con el de la armadura activa del Host.
2. La pose de cada hueso se lee del depsgraph evaluado de **su propia** armadura.
3. Los `"start"`, `"update"` y `"end"` se emiten por hueso, agrupados por armadura.
4. El Cliente mantiene un overlay independiente por par **(armadura, hueso)**. Dos huesos con el mismo nombre en armaduras distintas **no colisionan**.
5. Cambiar de armadura activa no cancela los streams de las demás.

**Hecho en la fase 5c (v2.13).** Se ven a la vez los huesos de todas las armaduras seleccionadas, aunque se llamen igual, y cambiar de armadura activa no corta las demás. Lo que sigue describe el código anterior.

**Estado actual y alcance del arreglo.** El defecto está **solo en el emisor**: el Host toma únicamente el objeto activo y etiqueta todos los huesos seleccionados con ese único UUID, de modo que los huesos de las demás armaduras se descartan en silencio. El **receptor ya es multi-armadura**: indexa por `(armature_uuid, bone_name)` y resuelve cada armadura por su UUID.

**Consecuencia importante**: el campo `armature_uuid` **ya existe y ya es por mensaje y por hueso**. Por tanto **no hace falta cambiar el esquema del protocolo, ni subir su versión, ni romper la compatibilidad** entre un Host nuevo y un Cliente anterior. El arreglo consiste en rellenar correctamente el campo que ya existe y leer cada hueso de su propia armadura.

_Verificaciones previas registradas en el TDD_: que la propiedad de identidad del hueso apunte al **objeto** dueño de la pose (VP-06), y que la selección de huesos del contexto abarque varias armaduras en Modo Pose multi-objeto (VP-07). Si la segunda no se cumpliera, el agrupamiento se haría recorriendo los objetos en Modo Pose.

#### 5.12 LIVE SYNC DE TRANSFORMACIÓN DE OBJETOS

R1 soporta previsualización live de transformaciones interactivas de objetos:

- G/R/S sobre objeto(s) seleccionados.
- Multi-objeto.
- Preview reversible en el Cliente.
- Sin porcelain.commit/push continuo durante el arrastre real.
- Keyframes reales y datos definitivos por porcelain.
- El timeline del Cliente no se pausa ni se altera automáticamente.

La entidad live es `object_uuid`.

Reglas observables:

1. Seleccionar objeto(s) transformable(s) abre o actualiza la previsualización en el frame del Host.
2. Arrastrar G/R/S actualiza la previsualización en vivo.
3. Cancelar restaura el estado original.
4. Confirmar sin insertar keyframe sigue la regla de lo confirmado sin keyframe (§5.4). No deja keyframes temporales ni una transformación que el Host ya no tiene.
5. Insertar un keyframe real produce dato durable por porcelain.
6. Scrub con objeto seleccionado sigue al frame del Host sin mover el playhead del Cliente.
7. Desconexión limpia/restaura previews.
8. Un apply durable durante preview vivo invalida el preview obsoleto sin restaurar valores viejos.
9. La transformación de objeto respeta padres, constraints y animación existente; no hace action swapping ni mute de curvas.
10. Si no hay animación gobernante, el preview no crea Actions ni keyframes permanentes por accidente, y cancelar lo revierte.

#### 5.13 LIVE SYNC DE KEYFRAMES

Mientras el Host arrastra keyframes, el Cliente ve cómo cambia la animación en su propia reproducción, sin esperar a que el Host suelte.

**Qué cubre.** Mover y escalar keyframes en el Dope Sheet, el Action Editor, la línea de tiempo y el Graph Editor. En el Graph Editor, también cambiar su valor, girarlos y mover sus asas. **Desde la v2.13**, también los deslizadores del Graph Editor (Breakdown, Blend to Neighbor y similares) y el valor de un keyframe en su panel. Vale para cualquier Action de la sesión: rigs, objetos, shape keys, cámaras y materiales.

**Qué no cubre.** Insertar, borrar o pegar keyframes sin arrastrarlos, que llega por porcelain como hasta ahora. Tampoco las tiras de NLA, los marcadores, Grease Pencil ni las máscaras.

**Reglas.**

1. No hay commit ni push durante el arrastre.
2. **Al soltar**, el Cliente conserva lo que está viendo hasta que llega el dato definitivo por porcelain, y entonces lo sustituye. La animación anterior no vuelve a aparecer entre medias. Si el dato no llega en 10 segundos, el Cliente restaura la animación anterior.
3. **Al cancelar** (Esc o clic derecho), el Cliente vuelve exactamente a lo que tenía.
4. Si hay huesos u objetos seleccionados, su keyframe temporal (§5.4) sigue funcionando durante el arrastre, en las mismas curvas.
5. Un keyframe que cae encima de otro lo sustituye al soltar, igual que en el Host.
6. Si el Cliente se desconecta, o entra a mitad del arrastre, no queda ningún keyframe a medias.
7. El timeline del Cliente no se mueve ni se detiene.
8. Cada keyframe conserva su interpolación, su aceleración, sus asas y los valores de Back y Elastic, también cuando pasa por encima de otro.
9. Blender no avisa de cuándo se suelta un valor del panel, así que se da por terminado tras medio segundo sin cambios. Si el Host sigue arrastrando, la previsualización continúa (v2.13).
10. Depende de `Pose Live Sync`. Apagado, los keyframes llegan al soltar.

**Por qué al soltar no se restaura, al revés que con la pose (§5.4).** Confirmar una pose no la guarda: hace falta un keyframe. Soltar un keyframe sí cambia la animación del Host, así que el dato definitivo llega siempre.

### 6. INTERACCIÓN ENTRE FUNCIONALIDAD 1 Y FUNCIONALIDAD 2

#### 6.1 Principio General

Las dos vías operan de forma complementaria sobre fases distintas de la edición: el **canal de pose** (F2) cubre la transformación en curso, antes de confirmar; **porcelain** cubre los datos ya confirmados y escritos en `bpy.data`.

**Reformulación respecto a la v1.** La v1 afirmaba que ambas «nunca actúan simultáneamente». Eso es inexacto con el disparador por selección: F2 puede estar abierta mientras porcelain publica otra cosa —por ejemplo el Host cambia una propiedad con un hueso seleccionado—. **Lo que no coexiste es publicar la misma transformación por las dos vías.** Durante el arrastre, porcelain está silenciado por el gate; durante el stream, la pose y la transformación de Object y Armature no se publican por porcelain; sus demás cambios sí, en cuanto Blender queda en reposo. Los commits de Action sí se permiten, porque son los keyframes.

**Nota de alcance, y distinción que importa.** En R1, F1 está fuera de soporte (§4) y sus toggles están desarmados por defecto. **La publicación de datos confirmados la hace porcelain por la vía normal, no F1: son dos rutas de código distintas.** Con el toggle desarmado, el nodo se publica porque está en estado «modificado», que es el comportamiento heredado del addon base; con el toggle armado se publica además por el armado continuo. Esta sección describe la **vía normal**. Las menciones al «toggle activo» se conservan solo por fidelidad histórica y porque F1 sigue siendo utilizable.

#### 6.2 Fases de una Transformación Interactiva

**Fase 1: Selección del hueso**

- El Host selecciona uno o varios huesos en Modo Pose (§5.3).
- `depsgraph_update_post` NO se dispara por la selección. Blender no ha escrito nada en `bpy.data`.
- **Canal de pose (F2)**: se abre. Envía `"start"` por hueso y la pose visual inmediata.
- **Porcelain**: inactivo para esta selección. No hay cambio de datos que publicar.

**Fase 2: Transformación en curso (antes de confirmar)**

- El Host está rotando/moviendo/escalando el hueso. El cambio es solo visual.
- `depsgraph_update_post` NO se dispara.
- **Funcionalidad 1**: Inactiva. No hay cambios en `bpy.data` que detectar. Los toggles de Live Sync no tienen efecto en esta fase.
- **Funcionalidad 2**: Activa. Lee `evaluated_get(depsgraph)` y envía señales `"update"` con la matriz visual del hueso por el canal TCP directo. El Cliente actualiza el keyframe temporal.

**Fase 3a: Confirmación (click izquierdo o Enter)**

- El Host confirma la transformación. Blender escribe el cambio en `bpy.data`.
- `depsgraph_update_post` SE DISPARA.
- **Canal de pose (F2)**: **no envía `"end"`**. El hueso sigue seleccionado, el stream sigue abierto y el overlay del Cliente sigue vivo.
- **Porcelain**: el depsgraph detecta el cambio escrito y publica el nodo por la vía normal. **No hace falta que ningún toggle esté armado.** Si el usuario insertó un keyframe, el dato viaja por aquí.
- _[Reservado para la PKU, no aplica a R1]_: `Phantom Keyframe Mode` podrá modificar qué se conserva en esta fase.
- **Coordinación**: si el Host además deselecciona en rápida sucesión, el `"end"` y el commit/push pueden coincidir. El orden obligatorio es el de §6.4.

**Fase 3b: Cancelación (click derecho o ESC)**

- El Host cancela la transformación. Blender NO escribe nada en `bpy.data`.
- `depsgraph_update_post` NO se dispara.
- **Funcionalidad 1**: Inactiva. No hay cambios en `bpy.data` que detectar. No se ejecuta commit/push.
- **Canal de pose (F2)**: el stream sigue abierto mientras el hueso siga seleccionado. Al deseleccionar, la pose coincide con la instantánea inicial, `is_cancelled` resulta `true` y el Cliente restaura los valores originales y elimina el keyframe temporal.

#### 6.3 Tabla Resumen de Actividad por Fase

| Fase                                         | ¿depsgraph se dispara? | Porcelain (vía normal)                    | Canal de pose (F2)                                                       |
| -------------------------------------------- | ---------------------- | ----------------------------------------- | ------------------------------------------------------------------------ |
| **Selección del hueso**                      | ❌ No                  | Inactivo                                  | **Abre el stream**: `"start"` por hueso                                  |
| Transformación en curso (arrastrando)        | ❌ No                  | **Silenciado por el gate de arrastre**    | Activo: `"update"` a 60 Hz                                               |
| Confirmación (clic izquierdo / Enter)        | ✅ Sí                  | **Publica por la vía normal, sin toggle** | **Sigue abierto**; no envía `"end"`                                      |
| Cancelación (Esc / clic derecho)             | ❌ No                  | Inactivo                                  | Sigue abierto                                                            |
| Scrub del timeline con el hueso seleccionado | ✅ Sí                  | Publica lo que cambie                     | Activo: mueve el overlay al nuevo frame                                  |
| **Deselección del hueso**                    | ❌ No                  | Inactivo                                  | **Cierra el stream**: `"end"` con `is_cancelled` por comparación de pose |

#### 6.4 Coordinación en la Fase de Confirmación

En la fase de confirmación (Fase 3a), ambas funcionalidades actúan brevemente al mismo tiempo. Es importante que no haya conflicto entre ellas:

**Orden normativo de R1: `end` → restaurar → aplicar.**

1. El canal de pose envía `"end"` cuando el Host **deselecciona** el hueso.
2. Porcelain publica los datos confirmados por el canal del repositorio, si los hay.
3. **El Cliente procesa primero `"end"` y restaura el overlay; después aplica los datos del repositorio.** Este orden es obligatorio en R1 y prevalece sobre la redacción de retención que la v1 tenía en §5.4, ya corregida.
4. **Caso de invalidación**: si los datos del repositorio llegan y reconstruyen el Action _mientras_ el overlay está vivo, los respaldos del overlay quedan obsoletos. En ese caso el Cliente **descarta el overlay sin restaurarlo** —restaurar escribiría valores obsoletos sobre curvas recién aplicadas, que es como desaparecía un keyframe que el Host acababa de confirmar—. No se pierde nada: el Cliente recuerda la última pose recibida y reconstruye el overlay con ella **dentro de la misma operación, antes de que Blender dibuje** (v2.13): no hay parpadeo. La contabilidad de procedencia de las curvas creadas (§5.6 Caso C) **debe sobrevivir a ese descarte**, para que la poda posterior pueda acotarse.

#### 6.5 Qué llega al Cliente con los toggles desarmados

**Éste es el flujo normal y esperado de R1**, no un caso degradado. Con `Pose Live Sync` activado y `Live Sync` (F1) desactivado en ambos peers —los valores por defecto—:

- La transformación en curso llega al Cliente por el canal de pose. **Verificado en prueba del mantenedor.**
- Al seleccionar un hueso que aún no tiene curvas keyeadas, el Cliente crea el keyframe temporal y las curvas que falten (§5.6 Caso C). **Verificado.**
- Al deseleccionar sin haber movido el hueso, el Cliente lo limpia. **Verificado.**
- **Insertar y eliminar keyframes en el Host se transmite al Cliente por porcelain, sin necesidad de ningún toggle de F1.** Ése es el comportamiento esperado e ideal.

**Matiz técnico que hay que declarar, no ocultar.** Insertar un keyframe hace que el depsgraph reporte el **Object**, no el **Action**. Un Action que se queda en estado «modificado» con keyframes nuevos puede no publicarse por sí solo. Existe una función que publica explícitamente esos Actions, y hoy **solo se invoca cuando el toggle está armado**. Con F1 fuera de soporte y desarmado por defecto, ese camino no se ejecuta.

- **No se modifica ese comportamiento en R1**: la ruta está declarada funcionando y no hay fallo medido que justifique tocarla. Cambiarlo sin evidencia violaría la regla de no alterar rutas que funcionan.
- Se registra como **known issue KI-08**, con una medición asociada (VP-08): con ambos toggles desarmados, insertar un keyframe en un hueso cuyo Action ya esté modificado y comprobar si llega al Cliente. Si llega siempre, KI-08 se cierra como no reproducible. Si falla, se corrige con la evidencia en la mano.

**Vacío visual breve.** Si el Host confirma, inserta keyframe y deselecciona en rápida sucesión, el Cliente puede mostrar un parpadeo entre la restauración y la llegada del dato real. Se acepta y se registra como **KI-01** (§5.4).

#### 6.6 La publicación de lo confirmado no puede depender de otro operador

**Requisito normativo de R1.** Cuando el Host confirma una edición, el dato debe publicarse **sin esperar a que el usuario ejecute otro operador**. El gate que silencia porcelain durante el arrastre debe distinguir un arrastre **en curso** de uno **ya finalizado**. Hasta la fase 5 no lo hacía, porque inspeccionaba el último operador del historial, que es acumulativo. **Desde P5-06 consulta los operadores en curso.**

**Por qué es requisito y no un detalle interno.** Al eliminar los fantasmas en R1 (§5.4), desaparece el efecto que **enmascaraba** este fallo: antes el Cliente conservaba el overlay y seguía mostrando la pose editada aunque el push no llegara. Con la restauración al deseleccionar, un push bloqueado deja al revisor mirando la **pose antigua** durante un tiempo indefinido. El parpadeo aceptado en KI-01 presupone que el dato llega pronto; este requisito es lo que lo garantiza.

**Preservación obligatoria.** El gate **debe seguir cerrando durante el arrastre real**: arrastrar actualiza el depsgraph continuamente y publicar en ese momento congela la máquina. Ese rationale no se toca. Lo único que cambia es que un arrastre terminado deja de bloquear.

_Auto-keying sigue fuera del alcance de R1 (§0.2); este requisito no lo incorpora como capacidad soportada._

**Editar mientras el Host reproduce.** Los keyframes insertados, movidos o borrados y los cambios de una malla al salir de Edit Mode llegan al Cliente en menos de 1 segundo, sin que ninguno de los dos deje de reproducir. Borrar todos los keyframes de una animación en el Host los borra también en el Cliente.

### 7. LO QUE ESTRICTAMENTE NO SE DEBE IMPLEMENTAR

1. NO pausar el timeline del Cliente. El Cliente siempre controla la reproducción de su propio timeline, normalmente en bucle. No ejecutar `is_animation_playing = False` ni `frame_set()` en el Cliente como parte del flujo de Live Sync.
2. NO silenciar (`mute`) las Curvas F del hueso editado. No usar `fcurve.mute = True`. El hueso debe seguir animándose.
3. NO congelar ni desconectar el hueso editado de la animación del Cliente.
4. NO usar Action Swapping cuando existe un Action utilizable. No intercambiar `animation_data.action` ni reemplazar la Acción original del Cliente. **Excepción D-60:** sin Action utilizable, crear Action temporal con keyframes temporales, local y limpiable; solo un keyframe real del Host por porcelain lo vuelve permanente.
5. NO crear keyframes en cada frame del bucle del Cliente. Solo se manipula UN keyframe temporal por hueso editado, ubicado en el frame específico del Host. Los keyframes que el Host arrastra se rigen por §5.13.
6. NO usar `bone.keyframe_insert()` estándar. Usar `fcurve.keyframe_points.insert()` con `options={'FAST'}`.
7. NO usar hilos de Python (`threading`) para acceder a datos de `bpy.data`. Usar `bpy.app.timers` o handlers nativos de Blender.
8. NO hacer commit/push por `porcelain` durante la transformación interactiva (antes de confirmar). Usar el canal TCP directo para las actualizaciones en vivo.
9. NO dejar keyframes temporales huérfanos. Toda modificación temporal debe limpiarse al cerrarse el stream, tanto si la transformación se canceló como si se confirmó. **En R1 esto es incondicional.** Los keyframes arrastrados en vivo esperan al dato definitivo, con un plazo (§5.13). _[Reservado para la PKU]_: `Phantom Keyframe Mode` podrá autorizar excepciones deliberadas; no existe en R1.
10. **NO podar ninguna curva F inventada por el overlay mientras el keyframe temporal siga vivo** (§5.6, Caso C). La poda solo se admite tras la invalidación del overlay y acotada por procedencia. Nunca sobre curvas legítimas del animador.
11. **NO forzar `hide_select` sobre los objetos del Cliente** en función de la propiedad o de la condición de solo-lectura (§3.8). El Cliente puede seleccionar siempre.
12. **El Cliente NO publica nada, por ninguna vía** (§1.4, INV-1). Esto incluye las rutas auxiliares: dependencias externas de imagen y rutas de fichero, la rama de escena, los temporizadores de anotación y los botones manuales de commit/push. Un visor que daña el trabajo del animador es el fallo de mayor gravedad del producto.
13. **NO compartir el cache entre Host y Cliente**, tampoco en LAN (§2.1). Cada peer tiene su propia subcarpeta y purga únicamente lo que él escribió.
14. **NO crear una colección de sesión ni alterar la jerarquía de colecciones** (§2.3).
15. Las restricciones de no pausar el Cliente, no silenciar curvas, no action swapping, no keyframes masivos y no dejar overlays fantasma aplican también a `object_transform`.
16. Durante G/R/S real de objeto no se usa `porcelain.commit`/`push` como canal continuo.

### 8. CONSIDERACIONES DE RENDIMIENTO

1. **Inserción de keyframes**: Usar siempre `options={'FAST'}` para evitar recálculo de tangentes y actualizaciones pesadas del depsgraph. Esto hace la inserción casi instantánea.
2. **Frecuencia de actualización**: el stream de pose emite hasta a **60 Hz** (intervalo de 1/60 s) y **solo envía lo que cambia**, con un latido de 1 segundo como respaldo. Con 60 poses por segundo y un mensaje por instante y armadura, los valores elegidos en VP-29, todos los huesos del rig de referencia llegan en el mismo fotograma. Lo que el Host produce se envía al momento, sin esperar a un ciclo. No saturar la red ni el socket. La v1 decía «30-60 FPS»; el valor real y normativo es 60 Hz.
3. **Recomendación de uso sobre qué datablocks armar** _(ORIENTATIVA — no normativa)_.

> **Estatus de esta tabla: recomendación de uso, no restricción.** El addon **no bloquea ningún tipo de datablock**: el usuario arma lo que quiera, incluidos `mesh`, `image` y `volume`. No existe ni debe existir un filtro por peso que le quite esa elección. La tabla orienta; no obliga. Se marca así porque la v1 la redactaba como prohibición («NO enviar…») y se contradecía a media frase al admitir que «el toggle es el que le permite al usuario elegir». Resuelto por DEC-13.
>
> **Nota de alcance**: F1 está fuera de soporte en R1 (§4), de modo que esta tabla es orientación para quien decida usarla, no un requisito de la release.

Cuando se hace commit/push constante, conviene priorizar datablocks ligeros y relevantes para animación:

| Data Block                       | Peso         | ¿Conviene Live Sync? |
| -------------------------------- | ------------ | -------------------- |
| `object` (transformación)        | Ligero       | ✅ Sí                |
| `scene` (frame actual, settings) | Ligero       | ✅ Sí                |
| `camera`                         | Ligero       | ✅ Sí                |
| `armature` (huesos)              | Ligero-Medio | ✅ Sí                |
| `action` (animación)             | Medio        | ✅ Sí                |
| `material`                       | Ligero       | ✅ Sí                |
| `mesh` (vértices, caras)         | Muy pesado   | ❌ No                |
| `image` (texturas)               | Muy pesado   | ❌ No                |
| `volume`                         | Muy pesado   | ❌ No                |

4. **Canal TCP directo**: Las transformaciones interactivas deben ir por un canal separado que no pase por el sistema de repositorio (`porcelain`). Esto evita generar commits basura en el historial del repositorio y no bloquea la interfaz del Host.
5. **Un solo keyframe temporal por cada hueso transformado**: En el Cliente, solo se mantiene UN keyframe temporal por hueso en edición. Se actualiza su valor, no se recrea el keyframe en cada update.
6. **Limpieza de memoria**: Los valores originales guardados para restauración deben liberarse inmediatamente después de que la edición se confirma o se cancela. No acumular datos en memoria.

### 9. EDGE CASES Y CASOS LÍMITE A CONSIDERAR

1. **Host cancela la transformación (click derecho / ESC)**: El Cliente debe restaurar los valores originales del keyframe en el frame del Host. Si no existía keyframe previo, el keyframe temporal se elimina completamente. No debe quedar rastro de la edición cancelada.
2. **Host confirma la transformación (clic izquierdo / Enter)**: la confirmación **no cierra el stream**; el overlay sigue vivo mientras el hueso siga seleccionado. Al deseleccionar rige la regla de lo confirmado sin keyframe (§5.4). Si el Host insertó un keyframe, el commit/push real por porcelain trae el dato definitivo y el Cliente lo aplica.
3. **Host cambia de frame mientras edita**: Si el Host se mueve a otro frame durante la edición interactiva, el keyframe temporal en el Cliente debe moverse al nuevo frame. Se debe eliminar el keyframe del frame anterior y crear/actualizar uno en el nuevo frame. Los valores originales del frame anterior deben restaurarse.
4. **Múltiples huesos seleccionados simultáneamente**: **caso normal de trabajo, requisito normativo de R1**, no robustez hipotética. Se mantiene un overlay independiente por hueso, con su propio respaldo y su propio ciclo de `"start"`/`"update"`/`"end"`. La selección puede cambiar en caliente sin cerrar el stream. Que Blender solo permita una transformación interactiva a la vez no reduce el número de huesos que pueden estar transmitiéndose.
5. **Cliente sin Acción utilizable (D-60)**: si la armadura del Cliente no tiene Acción asignada, o la Acción/slot asignada no anima la armadura, el sistema **crea un Action temporal** con un slot utilizable, las curvas F necesarias y **keyframes temporales** en el frame del Host. El comportamiento es coherente con el caso en que sí existe Action: el overlay vive mientras el hueso siga seleccionado.

   **Ciclo de vida:** al deseleccionar/cancelar/desconectar sin keyframe real, el Action temporal se elimina y se restaura `animation_data.action` a su estado previo. Solo se vuelve permanente cuando el Host inserta un keyframe real y ese dato llega por porcelain. Confirmar G/R/S sin keyear no lo vuelve permanente: el Action temporal se elimina y la transformación confirmada queda como dato definitivo, sin keyframe (§5.4). El Action temporal es local del Cliente, nunca se publica y no deja huérfanos.

   **Precisión para el diagnóstico:** el overlay **sí crea un Action temporal** cuando no hay Action utilizable (D-60). Si en el Cliente «aparece un Action» al seleccionar el Host un hueso, puede ser el Action temporal del overlay o un Action replicado desde el Host; se distingue por procedencia. Si no hay Action utilizable, **sí aparece keyframe temporal** dentro del Action temporal.

6. **Host edita un frame donde no existe keyframe previo, o un canal sin curva F**: comportamiento esperado y normal. Ver §5.6, Casos B y C. El Caso C —la curva no existe— es requisito explícito de R1 y está protegido contra la poda.
7. **Host edita un frame donde SÍ existe keyframe previo**: El Cliente debe guardar el valor original del keyframe existente antes de sobrescribirlo con el valor temporal. Al cancelar, restaura el valor original. Al confirmar, el commit/push real reemplaza el dato.
8. **Desconexión del Cliente durante una edición**: no debe haber errores en el Host. Al reconectarse, el Cliente recibe el estado completo del repositorio y **no debe tener keyframes temporales huérfanos**. Un visor que se reconecta a mitad de una selección debe poder reconstruir el overlay a partir de los `"update"` (§5.7). _Recrear una copia del .blend y reconectarse es un último recurso del usuario, no el comportamiento esperado del sistema._
9. **Desconexión del Host durante una edición**: el Cliente detecta la pérdida de conexión, limpia cualquier keyframe temporal pendiente y restaura los valores originales. _Recrear una copia del .blend es último recurso, no comportamiento esperado._
10. **Host edita un hueso que no existe en el Cliente**: el sistema **ignora las señales sin fallar** y sin crashear. Debe quedar constancia en el log. Con el requisito de identidad firme de §2.2 cumplido, esta situación no debería darse; _volver a copiar el .blend es último recurso, no el remedio especificado_.
11. **Toggles de F1 desarmados al confirmar**: es el caso **normal** de R1, no una excepción. Los datos confirmados llegan por porcelain sin necesidad de toggles. Puede haber un parpadeo breve (KI-01) y queda registrado el matiz de publicación del Action (KI-08). Ver §6.5.

12. **Huesos de varias armaduras seleccionados a la vez**: requisito de R1, cada uno con el UUID de su propia armadura. Dos huesos homónimos en armaduras distintas no colisionan. Ver §5.11.

13. **El Host tiene objetos, colecciones o huesos ocultos al conectarse el Cliente**: el Cliente debe reproducir ese estado exactamente, incluida la visibilidad que vive en la DATA de la armadura. Ver §3.9.

14. **Flicker menor al confirmar, insertar y deseleccionar en rápida sucesión**: aceptado y registrado como KI-01. No es un defecto a corregir en R1; es el coste deliberado de no dejar fantasmas.

15. **Físicas activadas en el Cliente sobre un hueso que el Host edita**: la simulación se compone con el keyframe temporal, no lo sustituye (§3.8). El único flickering esperado es el de vanilla cuando las físicas están en el mismo hueso que se transforma, con o sin addon.

### 10. ESTRUCTURA DE ARCHIVOS DEL ADDON (ilustrativa)

Árbol real verificado en `f00d655`. **Ilustrativo (§0.1)**: la ubicación de los ficheros puede cambiar en un refactor sin que ningún requisito de este documento cambie. Se corrige respecto a la v1, que describía un `libs/replication/` inexistente y omitía la mitad de los módulos propios.

```
true_level_playblast/
├── __init__.py            # registro del addon; propiedades de ID (uuid)
├── blender_manifest.toml  # identidad, versión, permisos, build
├── preferences.py         # SessionProps: pose_live_sync, global_live_sync, cache
├── shared_data.py         # SessionData: estado de sesión, live_sync_nodes
├── ui.py                  # paneles; draw_commit_control() dibuja el toggle,
│                          #   draw_property() la fila del datablock
├── operators.py           # SessionCommit, SessionToggleLiveSync, SessionApply,
│                          #   conexión/hosteo, clean_scene()
├── handlers.py            # on_scene_update (gate de arrastre, can_publish,
│                          #   filtros por tipo), update_external_dependencies,
│                          #   sanitize/resolve_deps_graph, load_pre_handler
├── timers.py              # temporizadores: stream de pose, apply, presencia,
│                          #   selección dinámica, sincronización de usuarios
├── live/                  # un archivo por tipo en vivo (pose, objetos, keyframes),
│                          #   la conexión y el keyframe temporal (v2.13)
├── live_sync.py           # MOTOR de F2: socket propio en puerto base+1,
│                          #   broadcaster del Host y applier del Cliente,
│                          #   overlay de keyframes temporales y respaldos
├── presence.py            # presencia de usuarios
├── environment.py         # entorno y rutas
├── utils.py               # utilidades
├── bl_types/              # un módulo por tipo de datablock replicado
│   ├── bl_datablock.py    #   base común, resolución por UUID
│   ├── bl_object.py       #   volcado/carga de Object
│   ├── bl_armature.py     #   volcado/carga de Armature
│   ├── bl_action.py       #   volcado/carga de Action, slots y channelbags
│   ├── bl_collection.py   #   volcado/carga de Collection
│   ├── bl_image.py, bl_material.py, bl_mesh.py, bl_scene.py, …
│   └── dump_anything.py   #   serializador genérico
├── replication/           # biblioteca de replicación (heredada de Multi-User)
│   ├── interface.py       #   interfaz de sesión
│   ├── porcelain.py       #   commit, push, apply, add, rm, lock, unlock,
│   │                      #   purge_orphan_nodes
│   ├── protocol.py        #   protocolo de replicación
│   ├── repository.py      #   grafo de nodos y estados
│   ├── server.py          #   servidor
│   ├── net/               #   transporte de red
│   ├── objects.py, constants.py, exception.py, ttl.py, utils.py
├── deepdiff/, orderly_set/  # dependencias vendorizadas
├── wheels/                # ruedas de dependencias
├── icons/                 # iconos
└── tests/                 # pruebas, incluido test_live_sync.py
```

**Correcciones respecto a la v1**: no existe `libs/replication/`; no existen `replication/session.py` ni `replication/rdp.py` (son `interface.py` y `protocol.py`); `live_sync.py` está en la **raíz**; faltaban `timers.py`, `shared_data.py`, `preferences.py`, `utils.py`, `environment.py`, `bl_types/`, `wheels/` y `tests/`.

**Fuera de la release**: los informes de escena (`*_reporte_*.txt`), `README2.MD`, `test.MD` y los documentos de trabajo se conservan en el repositorio pero se excluyen del paquete distribuible. El manual de usuario real se escribirá cuando la release esté lista.

### 11. DEPENDENCIAS Y HERRAMIENTAS

- **TCP (sockets estándar)**: protocolo de toda la comunicación entre Host y Cliente. **Dos sockets**: el de replicación en el puerto base y el de pose en el puerto base+1 (§5.2). El addon requiere permiso de Red.
- **Cache local por peer**: cada instancia escribe en su propio subdirectorio de cache, resuelto por la vía de extensiones de usuario de Blender. **No se comparte entre Host y Cliente**, tampoco en LAN. Los ficheros se nombran por hash de contenido, se escriben de forma atómica y cada peer purga solo lo que él escribió.
- **Porcelain**: Capa de abstracción sobre el sistema de replicación. Provee operaciones tipo Git: `commit`, `push`, `apply`, `lock`, `unlock`, `rm`, `add`, `purge_orphan_nodes`.
- **Depsgraph**: Blender Dependency Graph. Usado para detectar cambios en la escena mediante el handler `depsgraph_update_post`.
- **Blender Python API (bpy)**: Acceso a datos de la escena, operadores, handlers, keyframes, F-Curves, depsgraph evaluado, etc.
- **Timers de Blender**: `bpy.app.timers.register()` para tareas periódicas no bloqueantes.
- **Handlers de Blender**: `bpy.app.handlers.depsgraph_update_post`, `frame_change_pre`, `undo_post`, `redo_post`, `load_pre`.
- **Depsgraph evaluado**: `evaluated_get(depsgraph)` para leer la pose visible antes de confirmar (§5.9). Es la única vía posible: porcelain lee de `bpy.data`, no del depsgraph evaluado.

### 12. RESUMEN EJECUTIVO

**True Level: Playblast** es un derivado de Multi-User para Blender orientado a un único flujo de trabajo: **revisión de animación sin render**. El Host anima; el Cliente reproduce en bucle y ve la edición del Host en contexto, en el frame exacto en que se está trabajando.

**El núcleo de R1 es la Funcionalidad 2 — Live Sync de Modo Pose.**

- El stream se abre por **selección** de huesos en Modo Pose, no por arrastre. Admite **varios huesos de varias armaduras** a la vez.
- La pose en curso se lee con `evaluated_get(depsgraph)` y viaja por un **canal TCP propio** en el puerto base+1, a 60 Hz, como **canales crudos más el modo de rotación** — no como matriz, para no perder vueltas completas.
- En el Cliente se manifiesta como **un keyframe temporal por hueso**, en el frame del Host, insertado o sobreescrito **dentro del Action existente o del Action temporal creado cuando no hay Action utilizable (D-60)**. Si la curva F del canal no existe, **se crea** y se registra su procedencia.
- El overlay **persiste mientras el hueso siga seleccionado**: la ventana de decisión del usuario es la selección misma. Al deseleccionar, R1 **quita siempre el keyframe temporal**; lo confirmado en un canal que nada anima queda como dato definitivo (§5.4). No quedan fantasmas.
- El hueso **no** se silencia, **no** se congela, **no** se desconecta de su Action, y el timeline del Cliente **no** se pausa.

**Porcelain es la vía de los datos confirmados y es fundamental.** Insertar un keyframe en el Host lo transmite al Cliente **sin necesidad de ningún toggle**. F1 —el armado continuo por datablock— está **implementada pero fuera de soporte** en R1: se conserva intacta, no se retira, y no es un requisito de la release. El objetivo del producto es la transmisión inteligente de datos, no la transmisión masiva de commits.

**Las dos reglas de oro.**

1. **El Cliente es un visor que nunca se detiene y nunca publica.** Puede seleccionar cuanto quiera —la protección es sobre sus datos, no sobre su interacción— pero no inyecta nada por ninguna vía.
2. **Insertar un keyframe expresa intención de conservar la pose en la animación; confirmar R/G/S, no.** De ahí que R1 quite el temporal al deseleccionar y los canales animados vuelvan a su animación. En un canal que nada anima no hay curva a la que volver, y lo confirmado es el dato definitivo (§5.4).

**Lo que R1 añade como requisito nuevo y verificable**: la preservación del estado de vista y restricción del Host en todas sus capas (§3.9), el derecho de selección del Cliente (§3.8), la invención de curvas protegida contra la poda (§5.6) y el multi-armadura (§5.11).

**Alcance**: LAN y misma máquina. Sin cuentas, sin configurar el router, sin pasar el .blend por terceros. Internet llega después de la `Phantom Keyframe Update`.

---

#### 12.1 Criterios de aceptación añadidos por ADR-001

Serie documental del SRS. No confundir con los criterios técnicos `TDD AC-15…AC-20` del TDD §16; las referencias cruzadas deben prefijarse con `SRS` o `TDD`.

| ID    | Criterio                                                                                                                                                                                               |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| AC-15 | G/R/S de objeto en Host produce preview live en Cliente sin commits continuos                                                                                                                          |
| AC-16 | Cancelar o desconectar no deja transformación de objeto fantasma. Deseleccionar deja lo confirmado en los canales que nada anima, y la animación en los demás                                          |
| AC-17 | Keyframes reales de objeto llegan por porcelain                                                                                                                                                        |
| AC-18 | Playheads/presencia no fuerzan timeline remoto, salvo una vez al entrar o porque su usuario lo pide (§3.1)                                                                                             |
| AC-19 | Default de conexión es Nueva escena; Combinar está oculto en General settings y es opt-in avanzado; no existe Reemplazar ni purga automática                                                           |
| AC-20 | Arrastrar keyframes en el Host se ve en el Cliente mientras se arrastran, sin commits continuos; al soltar no reaparece la animación anterior y al cancelar vuelve exactamente la que había            |
| AC-21 | Lo que elige el Cliente (rango, fps, ajustes de render, cámara activa, escena, vista 3D y sombreado) se conserva haga lo que haga el Host, y vuelve a ser lo del Host cuando el Cliente lo pide (§2.5) |
| AC-22 | `Follow user view` y `Follow user playhead` dejan de actuar en cuanto su usuario mueve la vista o el playhead. Nunca compiten con él, ni entre sí (§2.6)                                               |

### 13. TRAZABILIDAD Y CONTROL DE CAMBIOS

#### 13.1 Changelog v1 → v2.3

Las filas **1–35** corresponden a la v2.0 (16 nov 2026). Las filas **36–40** son la v2.1: aclaraciones de la revisión final del mantenedor, sin cambio de comportamiento ni decisiones nuevas. Las filas **41–42** son la **v2.1.1**: correcciones factuales, no requisitos. Las filas **43–47** son la **v2.2**: enmiendas aprobadas del ADR-ARQUITECTURA-OBJETIVO-001. La fila **48** es la **v2.3**: enmienda D-60 (Action temporal de pose sin Action utilizable).

| #   | Cambio                                                                                                                                                                                                                                                                                                                                                                                                                                  | Decisión                                     |
| --- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| 1   | Cabecera: un solo título de SRS, versión, fecha y estado. Retirado «Documento de Diseño Técnico y Arquitectura» — el diseño es el TDD                                                                                                                                                                                                                                                                                                   | DEC-19                                       |
| 2   | Nueva §0: naturaleza normativa frente a ilustrativa, alcance de R1, documentos relacionados                                                                                                                                                                                                                                                                                                                                             | DEC-20, DEC-16                               |
| 3   | §1.1 pasa a ser la **identidad del producto**; la atribución de Multi-User se traslada a §1.5 sin perder crédito                                                                                                                                                                                                                                                                                                                        | **DEC-21c**                                  |
| 4   | §1.4 reformulado: el sistema de permisos se hereda de Multi-User y **se le añade** la puerta por rol; `can_publish()` es implementación propia. INV-1 explícita                                                                                                                                                                                                                                                                         | DEC-06                                       |
| 5   | §2.2: identidad de UUID declarada **requisito firme** que el código debe cumplir, no aspiración                                                                                                                                                                                                                                                                                                                                         | DEC-07                                       |
| 6   | Nueva §2.3: los **tres modos** de incorporación de escena y la elección del usuario; sin colección de sesión, sin alterar la jerarquía; «Reemplazar» afecta solo a la escena activa                                                                                                                                                                                                                                                     | DEC-08                                       |
| 7   | Nueva §2.4: alcance de red **LAN + misma máquina**; dos puertos; filosofía sin fricción                                                                                                                                                                                                                                                                                                                                                 | DEC-16, DEC-05                               |
| 8   | Nueva §3.8: **el Cliente puede seleccionar** (INV-3); prohibido forzar `hide_select` por propiedad                                                                                                                                                                                                                                                                                                                                      | DEC-11                                       |
| 9   | Nueva §3.9: **preservación del estado de vista** en objeto, colección, View Layer y **DATA de armadura**, con enumeración a nivel de propiedad RNA                                                                                                                                                                                                                                                                                      | DEC-12                                       |
| 10  | §4 marcada **FUERA DE SOPORTE**, conservada íntegra; aclarado que porcelain no queda fuera de soporte y que el nombre `Live Sync` está mal elegido                                                                                                                                                                                                                                                                                      | Decisión del mantenedor (CT-02)              |
| 11  | §5.3: disparador por **selección**; multi-hueso y multi-armadura; canales crudos + `rotation_mode`; `end` por deselección con `is_cancelled` por comparación de pose                                                                                                                                                                                                                                                                    | DEC-01, DEC-03, DEC-04                       |
| 12  | §5.4 reescrito: el overlay vive mientras el hueso esté seleccionado; al deseleccionar R1 restaura siempre; orden `end` → restaurar → aplicar; KI-01 declarado                                                                                                                                                                                                                                                                           | DEC-02 + CT-01                               |
| 13  | §5.6: nuevo **Caso C** (la curva F no existe) como característica núcleo, con regla de protección contra la poda                                                                                                                                                                                                                                                                                                                        | DEC-10                                       |
| 14  | §5.7: esquema real con campos obligatorios, `rotation_mode`, `end.frame` obligatorio, matriz solo por compatibilidad, resurrección de overlay y guard de `"end"` ya visto                                                                                                                                                                                                                                                               | DEC-04                                       |
| 15  | §5.8: máquina de estados con salida por deselección                                                                                                                                                                                                                                                                                                                                                                                     | DEC-01                                       |
| 16  | §5.2 y §5.10: **socket propio en puerto base+1**, no multiplexado; rutas corregidas                                                                                                                                                                                                                                                                                                                                                     | DEC-05                                       |
| 17  | Nueva §5.11: **multi-armadura en R1**, arreglo solo del emisor, sin cambio de protocolo                                                                                                                                                                                                                                                                                                                                                 | CT-03                                        |
| 18  | §6.1: reformulado «nunca actúan simultáneamente»; §6.2 y §6.3 por fases de selección; §6.4 orden normativo y caso de invalidación; §6.5 reescrito como el flujo normal sin toggles, con KI-08 y su medición                                                                                                                                                                                                                             | DEC-01, DEC-02                               |
| 19  | §7: cláusula PKU marcada como reservada; nuevas prohibiciones 10-14 (no podar con overlay vivo, no forzar `hide_select`, el Cliente no publica por ninguna vía, cache no compartido, sin colección de sesión)                                                                                                                                                                                                                           | DEC-14, DEC-10, DEC-11                       |
| 20  | §8.2: **60 Hz**; §8.3 marcada **orientativa** y corregido el paréntesis contradictorio                                                                                                                                                                                                                                                                                                                                                  | DEC-13                                       |
| 21  | §9.4 multi-hueso normativo; §9.5 **solo conducción directa**, sin crear Action, con la precisión de que el overlay nunca crea datablocks Action; §9.6 enlaza el Caso C; §9.8-9.10 el «volver a copiar el .blend» pasa a último recurso; §9.11 reescrito; nuevos §9.12-9.14                                                                                                                                                              | DEC-03, DEC-09, DEC-10, DEC-07               |
| 22  | §10 y §11: árbol y dependencias reales                                                                                                                                                                                                                                                                                                                                                                                                  | DEC-20                                       |
| 23  | §12 reescrito sobre el alcance real de R1                                                                                                                                                                                                                                                                                                                                                                                               | DEC-19                                       |
| 24  | **Apéndice no normativo retirado** (≈15% del documento): roadmap duplicado, chat en crudo. El roadmap y el rationale de naming se trasladan a `ROADMAP.md`. La confirmación de INV-3 se rescata antes de borrar y queda como §3.8                                                                                                                                                                                                       | DEC-18 + EM-01                               |
| 25  | Notas de alcance: PKU posterior a R1, auto-keying excluido deliberadamente y previsto como bugfix de la PKU                                                                                                                                                                                                                                                                                                                             | DEC-14, DEC-15                               |
| 26  | Versionado, changelog y esta tabla de trazabilidad                                                                                                                                                                                                                                                                                                                                                                                      | DEC-17                                       |
| 27  | §2.3: **política de identidad y adopción** propagada desde el TDD §9.2 — pase único con informe visible, guard estructural contra homónimos no relacionados, nombre exacto, UUID obligatorio tras la adopción, orden topológico, sin orphanados, sin prescribir transferencia del archivo                                                                                                                                               | D-39, D-39b/c/d/e, D-43, DD-22, DD-33, DD-36 |
| 28  | Nueva **§6.6**: la publicación de lo confirmado no puede depender de que el usuario ejecute otro operador. Requisito de R1, con preservación explícita del gate durante el arrastre real                                                                                                                                                                                                                                                | **D-28a** (promovida desde la PKU)           |
| 29  | §3.8 y §9.15: **físicas de terceros** — se componen con el keyframe temporal, no lo sustituyen; el flickering con físicas en el mismo hueso que se transforma es comportamiento de vanilla, no defecto del producto                                                                                                                                                                                                                     | Aclaración del mantenedor                    |
| 30  | §2.5: nueva fila **Apply delay** con valor de R1 `0 s`. El default heredado de `1 s` hacía que una instalación limpia aplicara los datos entrantes una vez por segundo                                                                                                                                                                                                                                                                  | **D-48**                                     |
| 31  | §1.4: la puerta por rol debe aplicarse en **todos** los puntos de publicación, incluido el botón manual de commit. Requisito ya presente en §7.12, ahora con punto de intervención                                                                                                                                                                                                                                                      | **D-49**                                     |
| 32  | §2.6: corregido el mecanismo de la purga al conectar. Las contraseñas del preset **sí** son editables, en los diálogos `+` y ✎ (`operators.py:1151-1154`, `:1216-1220`), no en el sidebar. La disposición no cambia                                                                                                                                                                                                                     | Corrección factual                           |
| 33  | §1.4: la puerta por rol se extiende a ✖ y 🔓 con aviso al usuario y **sin cambios de UI**. Verificado que ninguno de los dos depende de `Live Sync` y que ✖ corta la replicación del nodo y su subárbol para todos los peers                                                                                                                                                                                                            | **D-49b**                                    |
| 34  | §2.5: el rango de fotogramas **se hereda al conectar**, no se impone de forma continua. Después el Cliente lo cambia con Blender vanilla y su cambio persiste; solo se sobrescribe si el Host modifica un campo que viaja en el volcado de escena                                                                                                                                                                                       | Corrección del mantenedor, verificada        |
| 35  | §5.4: del keyframe fantasma **sobreviven el keyframe y la curva que lo contiene**, no solo la curva. El punto superviviente es lo que impide que la curva se considere vacía. Es una llave visible en el Dope Sheet del Cliente                                                                                                                                                                                                         | Corrección del mantenedor, verificada        |
| 36  | §1.3 reescrita: el valor principal es la **autorrevisión en vivo del propio animador**; los revisores externos pasan a característica secundaria                                                                                                                                                                                                                                                                                        | Feedback del mantenedor                      |
| 37  | §1.2: Host y Cliente pueden ser la misma persona en dos instancias del mismo equipo; «Cliente» es un rol, no una segunda persona                                                                                                                                                                                                                                                                                                        | Feedback del mantenedor                      |
| 38  | §2.1 y §2.2: la copia del .blend es **opcional**, no un requisito. Alineado con §2.3 eje 1 (copia, escena propia, archivo recién abierto)                                                                                                                                                                                                                                                                                               | Feedback del mantenedor                      |
| 39  | §2.4: en la misma máquina caben el Host y **uno o varios** Clientes (1 Host + N Clientes), no solo dos instancias                                                                                                                                                                                                                                                                                                                       | Feedback del mantenedor                      |
| 40  | §2.4 y §0.2: las VPN de terceros se descartan **como requisito del producto**, no solo para R1. El transporte por internet se retoma **después de la PKU** con relay propio sin cuentas (§2.4, `ROADMAP.md` §4.1)                                                                                                                                                                                                                       | D-38, DD-10, DD-11, D-15                     |
| 41  | **Corrección factual.** Plataformas probadas: **5.2.0 LTS** (actual) y **5.2.2** (anterior). El mantenedor confirmó el 20 nov que probó primero en 5.2.2 —su mensaje 15 de la auditoría— y después en 5.2.0 LTS, que es la versión que reportó `bpy.app.version_string` durante VP-13. La fila no sustituye a la anterior: **las dos quedan declaradas**. El mínimo sigue en 4.5.0 y las verificaciones nuevas se hacen sobre 5.2.0 LTS | Mantenedor · VP-13                           |
| 42  | **Corrección de redacción propia.** La fila 40 decía «el transporte por internet queda sin decidir», en contradicción con §2.4 y §0.2, que sí lo deciden: relay propio sin cuentas, posterior a la PKU. Redacción retractada y corregida                                                                                                                                                                                                | Error del redactor                           |

| 43 | §0.2 y §5.12: **Live Sync de transformación de objetos** entra en R1 como adapter live (`object_transform`), con preview reversible y durable por porcelain | ADR-001, D-57 |
| 44 | §2.3: incorporación no destructiva. Default **Nueva escena**; **Combinar** oculto en General settings con advertencia y casilla única de ajustes de tiempo; **Reemplazar** retirado; sin purga automática | ADR-001, D-59, D-40a, D-41, D-50 |
| 45 | §3.1: presencia/playhead como metadata no invasiva; mostrar frame remoto no autoriza mover el timeline local | ADR-001, D-58 |
| 46 | §12.1: criterios de aceptación SRS AC-15…AC-19 | ADR-001 |
| 47 | §7: restricciones extendidas a `object_transform`; porcelain no es canal de arrastre continuo | ADR-001, D-52/D-56/D-57 |
| 48 | §3.3, §5.4, §5.6, §7.4, §9.5, §12 y §13.3: **D-60**. Sin Action utilizable, el overlay crea Action temporal + slot + curvas F + keyframe temporal; solo keyframe real del Host por porcelain lo vuelve permanente. Revierte E-09 en el caso sin Action. Solo pose; `object_transform` queda fuera de esta enmienda | D-60 |
| 49 | §3.9 punto 7, §4.4, §6.1 y §6.6: puestos al día con lo implementado en P5-06 y P5-07. Con algo seleccionado, los cambios de `Object` y `Armature` se publican en reposo, sin la pose ni la transformación; el gate distingue un arrastre en curso de uno terminado. Sin cambio de requisitos | Cierre de la fase 5 |
| 50 | Ficha del producto: el Blender mínimo pasa de 4.5.0 a **5.2.3 LTS** (D-35, decisión del mantenedor, 28 dic 2026). Se aplica en el código y en el manifiesto en la fase 5b. La plataforma de referencia probada pasa a 5.2.6 LTS, donde se ejecutó VP-28. La fila 41 queda como registro | Mantenedor · D-35 |
| 51 | Cierre de la fase 5b (v2.9, 30 dic 2026). §2.2: el Cliente entra en la escena del Host. §2.5: arrastre de valores de la escena. §3.8: Ctrl+Z en el Cliente. §5.4: cada fotograma se dibuja una sola vez mientras el Cliente reproduce. §6: edición con el Host reproduciendo. §8: envío inmediato | Criterios AC-F5B-16 a 36, aprobados por el mantenedor |
| 52 | **Keyframes en vivo** (v2.10, 30 dic 2026). §5.13 nuevo; §0.2, §3.4, §3.5, §7 y §12.1 lo recogen. §5.3, §5.7, §6.4 y §8: los huesos de un mismo instante viajan juntos, solo se envía lo que cambia, el latido pasa a 1 segundo y `matrix_basis` deja de enviarse. §3.1 y §2.6: al entrar, el Cliente va una sola vez al fotograma del Host | Fase 5c, D-61 a D-63 y D-65 |
| 53 | **Aviso de versiones distintas** (v2.11, 30 dic 2026). §5.7: el Host se presenta al conectar un visor, y el Cliente avisa si no llevan el mismo add-on. §3.4: el keyframe temporal espera mientras el Cliente arrastra los suyos | Fase 5c, D-62, D-66, M-51, M-60 |
| 54 | **Lo confirmado sin keyframe** (v2.12, 31 dic 2026). §5.4: en un canal que nada anima, lo confirmado es el dato definitivo y se queda; los canales animados vuelven a su animación al deseleccionar. §5.3, §5.6, §5.12, §9, §12 y AC-16, puestos de acuerdo. El keyframe temporal se quita siempre: lo reservado para la PKU no cambia | Decisión del mantenedor, 31 dic 2026; fase 5c, D-67 |
| 55 | **Cierre de la fase 5c** (v2.13, 2 ene 2027). §2.4: el Host arranca con cualquier contraseña, avisa si no puede, y un cierre de golpe no deja restos. §3.1: los editores de keyframes se centran una vez al entrar. §3.4: qué pasa si el Cliente arrastra el keyframe temporal. §5.3 y §8: frecuencia y agrupación elegidas en VP-29. §5.7: giros exactos. §5.11: varias armaduras, hecho. §5.13: deslizadores y valor del panel. §6.4: sin parpadeo al recargar | Criterios AC-F5C-17, 24, 26, 27, 33, 35, 37 y 40, aprobados por el mantenedor; VP-29 |
| 56 | **Qué sigue el Cliente** (v2.14, 2 ene 2027). §2.5: el Cliente sigue al Host hasta que decide por sí mismo, con siete controles `Follow`; desaparecen `Synchronize active camera` y `Synchronize render settings`, y se corrige cuándo se sobrescribía el rango. §2.6: «snap to user» y «snap to user time» pasan a llamarse `Follow user view` y `Follow user playhead`, se apagan solos y pasan a 60 Hz. §3.1: vista 3D al entrar, y fotograma al ir a otra escena. AC-21 y AC-22 nuevos, y AC-18 precisado | Criterios AC-F5D-01 a 36, aprobados por el mantenedor; D-69 a D-74, DD-39 a DD-41 |

#### 13.2 Correcciones factuales aplicadas

Erratas y datos desactualizados verificados contra el código. No requirieron decisión.

| Ubicación         | Corregido                                                                                                                             |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| Todo el documento | «True Level: **Playback**» → «True Level: **Playblast**» en los cuatro sitios donde el SRS del repositorio tenía el nombre equivocado |
| §5.3              | «canal **TPC**» → TCP                                                                                                                 |
| §2.1              | «por el **usario**» → usuario; «Se **usara**» → usará                                                                                 |
| §5.7              | «Formato **de** ilustrativo» → formato ilustrativo                                                                                    |
| §8.3              | «el **quele** permite» → el que le permite                                                                                            |
| §9.10             | «El usuario **tendra**» → tendrá                                                                                                      |
| §4.5              | `**init**.py o properties.py` → `preferences.py`; `multiuser_global_live_sync` → `WindowManager.session.global_live_sync`             |
| §4.5, §4.8, §10   | `draw_property()` → `draw_commit_control()` para el toggle                                                                            |
| §5.10, §10        | `libs/replication/live_sync.py` → `live_sync.py` en la raíz; `replication/session.py` y `rdp.py` → `interface.py` y `protocol.py`     |
| §5.7              | `end` «puede incluir frame» → **obligatorio**                                                                                         |
| §8.2              | «30-60 FPS» → **60 Hz**                                                                                                               |
| §4.4              | «10 cambios → 10 commit/push» matizado por el gate de arrastre y los filtros del stream                                               |
| §4.2              | pseudocódigo marcado como **instantánea del addon vanilla**                                                                           |
| §3.9              | `ViewLayerCollection` → **`bpy.types.LayerCollection`**; los `RESTRICT_*` son iconos del outliner, no propiedades                     |
| Todo el fichero   | finales de línea normalizados a **LF**                                                                                                |

**Verificación previa**: no queda ningún residuo de ZMQ/ZeroMQ en el documento. El precedente que motivó esta limpieza —una decisión ya tomada que el SRS no reflejaba— queda cubierto por §0.1 y por esta tabla.

#### 13.3 Restricciones protegidas (actualizadas por D-60)

Se verificaron en el código y se conservan **intactas**, salvo la excepción explícita D-60 en §3.3. La limpieza no las ha debilitado:

| Sección | Restricción                                                                                                                        |
| ------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| §3.1    | No pausar el timeline del Cliente; ni `is_animation_playing = False` ni `frame_set()`                                              |
| §3.2    | No `fcurve.mute`; no congelar ni desconectar el hueso                                                                              |
| §3.3    | No Action swapping con Action utilizable; excepción D-60: Action temporal sin Action utilizable; no desconectar el Action original |
| §3.4    | Un keyframe temporal por hueso; se actualiza, no se recrea                                                                         |
| §3.6    | `insert(..., options={'FAST'})`; canal directo sin porcelain                                                                       |
| §3.7    | Nada de `threading` sobre `bpy.data`; timers y handlers nativos                                                                    |
| §5.9    | Lectura por `evaluated_get(depsgraph)`                                                                                             |
| §7.8    | No commit/push por porcelain durante el arrastre                                                                                   |
| §9.3    | Cambio de frame a mitad de edición: mover el overlay y restaurar el frame anterior                                                 |
| §6.4    | Orden `end` → limpiar → aplicar datos del repositorio                                                                              |

#### 13.4 Pendientes que este SRS no cierra

| Punto                                                                             | Dónde se resuelve                                                                                                                             |
| --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `README.MD` es un archivo de legado y se retira del repositorio                   | Lo ejecuta el mantenedor (DEC-17)                                                                                                             |
| VP-05: el ojo del outliner (`H`) es por View Layer                                | Verificación en Blender 5.2.0 LTS, TDD §15.4                                                                                                  |
| VP-06 / VP-07: identidad del hueso y selección multi-objeto                       | ✅ Comprobadas el 30 dic 2026: la identidad es la del objeto, y la selección abarca varias armaduras. §5.11 hecho en la fase 5c               |
| VP-08: llegada del Action con los toggles desarmados                              | Medición que decide si KI-08 se corrige o se cierra                                                                                           |
| **D-28a** · gate de publicación en R1                                             | TDD §12.4, promovido desde la PKU. Requisito en §6.6                                                                                          |
| **Rutas de purga heredadas que contradicen §2.3**                                 | **Decidido**: se retiran `operators.py:345-346` al implantar D-40a. Sin cambios de UI. TDD §17.K.8 H-01 y §17.K.9 DD-38                       |
| **VP-11** · asimetría de purga `localhost` frente a LAN                           | Verificación en Blender 5.2.0 LTS, TDD §15.4                                                                                                  |
| **VP-09** · físicas del Host y canales transmitidos                               | Verificación en TDD §15.4                                                                                                                     |
| **VP-10** · coste real de publicar un `Object` durante el stream                  | Medición pedida por el mantenedor antes de resolver H-04 (TDD §17.K.8)                                                                        |
| **Timer de anotación**: `commit`/`push` del lápiz de anotación sin puerta por rol | Violación de INV-1 acotada a las anotaciones. Fuera de D-49/D-49b. TDD §17.L.8. Decidir si las anotaciones entran en el flujo soportado de R1 |
| **Migración de la ruta de caché**                                                 | Quien ya tenía el addon conserva la preferencia apuntando a `...\multi_user\cache`. TDD §17.L.7. Sin cambio en R1                             |
| **Precedencia DD-03 ↔ selecionabilidad por propiedad**                            | `timers.py:312-318` reescribe `hide_select` cada 0,1 s. Regla obligatoria al implantar DD-03. TDD §17.L.4                                     |
| Manual de usuario                                                                 | Cuando la release esté lista                                                                                                                  |

---

_Fin del SRS v2.14. Documento aprobado por el mantenedor tras las 21 decisiones de `Decisiones_SRS-v2.md` y las 10 contradicciones resueltas en `Contradicciones_decisiones.md`. El apéndice no normativo de la v1 se ha trasladado a `ROADMAP.md`._
