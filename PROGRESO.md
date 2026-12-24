# PROGRESO

Última actualización: Etapa 2 (código hecho; falta ejecutar con Drive real).

## Estado por etapas
| Etapa | Estado |
|---|---|
| 1 Base (Drive + inspección + workflow de prueba) | Código listo. **Pendiente de probar con Drive real** (los workflows solo se pueden lanzar desde `main`). |
| 2 PvZ de punta a punta | Código listo y probado en local con material sintético (9 tests OK). **Falta el Short real desde Drive en un Release.** |
| 3 GTA paso A | Workflow `gta.yml` creado (mismo pipeline que PvZ, canal `gta-comparaciones`). Falta analizar los Shorts de referencia (workflow `analizar-referencias.yml` + `pipeline/analisis_referencias.py`, ya escritos y probados en local) y ajustar la edición a su estilo. |
| 4 GTA paso B | Sin empezar |
| 5 Pulido | Sin empezar |

## Decisiones técnicas
- Drive se lee con `google-auth` + peticiones REST, permiso `drive.readonly`. No se escribe nunca en Drive.
- `GOOGLE_DRIVE_FOLDER_ID` se interpreta como la carpeta `FabricaShorts`; si apuntase a su padre, se desciende sola.
- Descargas en `.cache/drive` (se reutilizan si el archivo no cambió); el trabajo se hace en `trabajo/`.
- Si un guion es un Documento de Google en vez de `.txt`, se exporta como texto.

## Nombres de Drive que no cumplen la convención
(Se rellena con el informe `arbol-drive.md` del workflow "Prueba de Drive". No se renombra nada.)

- Voz: edge-tts `es-ES-AlvaroNeural` (con reintentos); si falla, piper (no probado: necesita modelo). El motor `prueba` (pitidos) solo existe para los tests, porque aquí no hay internet.
- La voz manda: si dura más que la escena, se alarga el corte del clip (nunca se toca la voz). Por eso el total puede pasarse de DURACION: calidad.py lo marca como fallo si se desvía más de 1 s.
- Recursos que faltan: se anotan como error, se usa un fallback (sin meme / sin recorte) y el Short sale como **REVISAR** (se sube como pre-release). Los sonidos automáticos (transiciones, pop, zoom) que falten son solo aviso.
- Fallo de calidad = no se sube, el workflow termina en rojo y el informe queda en PROGRESO.md.
- Zoom: se aplica a escenas cuyo nombre empieza por GANCHO o ZOOM (configurable) y lleva `funny-whoosh-sfx.mp3`.
- Música de fondo: opcional; se usa el primer archivo de `sonidos/` que empiece por `musica`, a volumen bajo y con ducking bajo la voz.
- Reencuadre: recorte central 9:16 (`encuadre_x` por canal para desplazarlo), sin barras negras.
- Subtítulos: ASS quemados, 3 palabras como máximo, palabra activa en amarillo, sincronizados con los tiempos de edge-tts (si no los da, se reparten por longitud de palabra).
- Los scripts se pueden ejecutar por separado; `pipeline/fabrica.py` los encadena y reanuda por etapas (`estado.json`).

## Receta de estilo GTA Comparaciones (medida en 9 Shorts de referencia)
Fuente: workflow `analizar-referencias.yml` (informe en el Release `informes-sistema`). Valores = medianas.
- **Duración** 33-62 s (mediana 39 s). Resolución de referencia 720x1280.
- **Estructura**: gancho de 3-4 s sin logo (frase partida en 3 trozos de 1-3 palabras, un corte por trozo) → una escena por juego en orden cronológico
  (GTA III 2001, Vice City 2002, San Andreas 2004, [LCS 2005, VCS 2006], IV 2008, V 2013) → **GTA VI siempre al final**, más larga (a menudo 2-4 planos).
  La misma acción en cada juego. Algunos arrancan con pantalla partida (dos juegos apilados) y a veces hay un fotograma negro breve con el logo de VI.
- **Ritmo**: plano mediano 3,1 s (0,28 cortes/s); entre 1,5 y 4,8 s según el Short. Hay "punch-ins" (mismo clip a distintos zooms) en las escenas de VI.
- **Maquetación**: gameplay nítido en banda central (de 0,20 a 0,80 de la altura, casi cuadrada) y el mismo clip recortado 9:16 y desenfocado de fondo.
  Algunos Shorts usan el clip a pantalla completa.
- **Logo del juego** (con el año) arriba y centrado, ~0,36 del ancho, de 0,03 a 0,22 de la altura. En el gancho, a veces solo el emblema (VI, V, SA).
- **Subtítulos**: blanco, muy gruesos y redondeados, borde negro, **minúsculas sin tildes ni signos** ("que pasa"), 1-3 palabras, centrados a ~0,24 de la altura
  (justo bajo el logo). Sin palabra resaltada. Una variante usa mayúsculas de colores (verde/cian).
- **Audio**: muy alto, **-8,9 LUFS**; efectos de sonido ~0,4 por segundo (la mitad coincide con un corte); voz activa ~28 % del tiempo; música de fondo. Uno de los 9 es solo música.
- Implementado en `config/canales.yaml` (bloque `ajustes` del canal) y `pipeline/editor.py` (modo `banda`, logo por escena con `JUEGO:`, subtítulos sin resalte).
- El año (2001, 2002…) se escribe bajo cada logo con `layout.logo_juego.anio` (los PNG de Drive no lo llevan).
- **Pendiente**: pantalla partida del gancho, punch-ins automáticos, voz con el MP3 del usuario (hoy edge-tts), subtítulos a partir del audio del MP3, 

## Gameplays de GTA (analizados)
Dos vídeos largos (1920x1080, 60 fps): `GTA-comparaciones.webm` (11,5 min) y `GTA-comparaciones-2.webm` (9 min). Son recopilaciones: cada sección es una comparación
con su título quemado arriba ("STEAL CAR", "FIGHT"…) y el logo del juego abajo a la derecha; dentro de cada sección salen los juegos en orden III, Vice City, SA, IV, V, VI
(unos 4-8 s cada uno) y, a veces, una cuadrícula con los 6. El editor recorta el 17 % superior (`clip_recorte_arriba`) y el encuadre central deja fuera logo y minimapa.
- Comparaciones y ventanas de tiempo: `config/comparaciones-gta.yaml` -> `python pipeline/generar_guiones.py` -> `guiones/gta-comparaciones/*.txt` (una comparación = un Short).
- Los guiones se leen de Drive y, si no están, de `guiones/<canal>/` del repositorio (nunca se escribe en Drive).
- Las ventanas marcadas `verificar: true` están por comprobar al segundo: workflow **GTA - verificar clips de los guiones**.

## Shorts diarios de GTA (automático)
- Workflow **GTA Comparaciones - Shorts diarios** (`gta-diario.yml`): cada día a las 04:17 UTC hace los 2 próximos Shorts sin publicar
  (orden de `config/comparaciones-gta.yaml`; salta las de `verificar: true`). Se puede lanzar a mano con otra cantidad.
- Elige con `pipeline/siguientes_gta.py` (mira qué Releases `gta-<id>` existen ya). Avisa cuando quedan 4 o menos.
- Mientras no haya MP3 de voz: gancho de 3 planos rápidos sin voz ni texto (`gancho_con_voz: false`), y la calidad no exige voz (`calidad.exigir_voz: false`).
- Audio GTA: música de `musica-fondo-shorts` (0.30) todo el vídeo, sonido original del gameplay (0.35), whoosh en cada corte,
  pop al salir cada logo y sonidos meme (`sonidos:` por comparación o `memes_por_defecto`) a mitad de escena.
- Clips largos: cada juego ocupa casi todo su tramo en el gameplay (hasta 9 s; GTA V y VI hasta 12 s) y se aceleran:
  más de 6 s -> x1.3, más de 9 s -> x1.4 (`velocidades` en comparaciones-gta.yaml; en el guion `CLIP: ... velocidad=1.3`).
  El Short dura unos 28-49 s.

## Voz grabada en GTA (MP3 del usuario)
1. El MP3 va a `voces/gta-comparaciones/<id>.mp3` (mismo nombre que la comparación, ej. `001-robar-coche.mp3`).
2. Al subirlo, el workflow **Transcribir voces** lo pasa por Whisper (modelo small, en el runner) y guarda
   `<id>.palabras.json` (cada palabra con su segundo). Se revisa a mano y se corrigen nombres mal oídos
   (Claude, Vice City, Niko, "a por tabaco"...): los subtítulos salen de ese texto.
3. `generar_guiones.py` ve la transcripción y ajusta el guion a la voz: el gancho dura lo que la pregunta del principio,
   cada juego empieza justo cuando se nombra ("En GTA 3...", "En Vice City...", "Y en GTA 6..."), cada clip se acelera
   o frena (x0.8 a x1.6) para llenar su tramo, y el meme por defecto suena en la pausa más larga de la voz en ese juego.
4. En el montaje la voz es una sola toma desde el segundo 0 (se corta en los límites de las escenas y cada trozo va al
   principio de su escena, sin retraso), así que voz, logos y subtítulos van sincronizados.
- Comparaciones 019-027 (16-12-2026): agua, minimapa, paracaídas, tele, tren, armas, disparar, barco y playa; se aceptan comparaciones con 5 juegos.
- Hechos con voz: 001-robar-coche, 002-molotov, 003-moto, 005-apuntar-coche, 006-pelea, 007-derrape, 008-agua, 009-persecucion-policial, 010-conducir, 011-explotar-coche. Si los juegos no se nombran con "En GTA X" se ponen a mano con `voz_cortes` (segundo en que empieza cada juego) y, si la voz de un juego dura más que su clip, se aprovecha el gameplay hasta el siguiente juego y se frena hasta x0.6.

## Volúmenes GTA (nivelados)
Cada sonido se mide (volumen medio) y se ajusta respecto a la voz con `audio.niveles_db` de canales.yaml:
música -4 dB, transición -13, pop del logo -14, meme -3, y ningún pico más de 4 dB por encima de la voz media.
La música baja poco cuando se habla (`ducking_ratio: 2.5`). Hay 8 transiciones distintas (una por corte, ninguna repetida), los memes largos se cortan a 2,2 s con fundido de 0,9 s, y el whoosh del zoom del gancho solo suena en el primer plano.

## Formato del guion GTA (campos nuevos)
`JUEGO: san-andreas` en cada escena (acepta `sa`, `gta-4`, `4`, `gta-vi`… o el nombre del PNG) pone el logo de ese juego arriba. Cabecera opcional `MUSICA: wii-party-soundtrack.opus`.
`SONIDO: vine-boom.mp3 en=2.5 volumen=80` = sonido a los 2,5 s de empezar la escena (en= y volumen= opcionales).

## Qué hago yo a mano
- Fusionar la Pull Request en `main` (una vez) para poder lanzar los workflows.

## Informes automáticos
<!-- INFORMES -->

#### 2026-12-24 12:32 UTC

### gta-008-agua: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 42 s | ✅ | 41.50 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 41.50 s |
| El audio no está en silencio | ✅ | volumen medio -15.2 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 191/255 |
| Sin fotograma negro al final | ✅ | luminosidad 160/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 9 pistas de voz |
| Subtítulos generados | ✅ | 58 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 41.5 s · voz: grabada

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-008-agua


#### 2026-12-24 11:11 UTC

### gta-018-mapa: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 34 s | ✅ | 34.40 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 34.40 s |
| El audio no está en silencio | ✅ | volumen medio -15.0 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 146/255 |
| Sin fotograma negro al final | ✅ | luminosidad 80/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 9 pistas de voz |
| Subtítulos generados | ✅ | 42 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 34.4 s · voz: grabada

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-018-mapa


#### 2026-12-24 11:07 UTC

### gta-014-tienda: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 25 s | ✅ | 24.60 s |
| Duración entre 33 y 62 s (objetivo del canal) | ⚠️ | 24.60 s |
| El audio no está en silencio | ✅ | volumen medio -15.0 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 116/255 |
| Sin fotograma negro al final | ✅ | luminosidad 116/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 9 pistas de voz |
| Subtítulos generados | ✅ | 35 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 24.6 s · voz: grabada

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-014-tienda


#### 2026-12-23 00:12 UTC

### gta-032-gta1-vs-gta6-disparar: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 12 s | ✅ | 12.00 s |
| Duración entre 33 y 62 s (objetivo del canal) | ⚠️ | 12.00 s |
| El audio no está en silencio | ✅ | volumen medio -12.9 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 80/255 |
| Sin fotograma negro al final | ✅ | luminosidad 61/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 5 · duración montada: 12.0 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-032-gta1-vs-gta6-disparar


#### 2026-12-23 00:09 UTC

### gta-030-gta1-vs-gta6-caminar: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 13 s | ✅ | 13.10 s |
| Duración entre 33 y 62 s (objetivo del canal) | ⚠️ | 13.10 s |
| El audio no está en silencio | ✅ | volumen medio -11.5 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 82/255 |
| Sin fotograma negro al final | ✅ | luminosidad 74/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 5 · duración montada: 13.1 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-030-gta1-vs-gta6-caminar


#### 2026-12-18 16:40 UTC

### gta-028-ciudad: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 15 s | ✅ | 14.80 s |
| Duración entre 33 y 62 s (objetivo del canal) | ⚠️ | 14.80 s |
| El audio no está en silencio | ✅ | volumen medio -12.8 dB, máximo -0.2 dB |
| El audio no satura | ✅ | máximo -0.2 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 80/255 |
| Sin fotograma negro al final | ✅ | luminosidad 80/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 14.8 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-028-ciudad


#### 2026-12-17 20:26 UTC

### gta-006-pelea: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 38 s | ✅ | 38.20 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 38.20 s |
| El audio no está en silencio | ✅ | volumen medio -15.2 dB, máximo -0.0 dB |
| El audio no satura | ⚠️ | máximo -0.0 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 83/255 |
| Sin fotograma negro al final | ✅ | luminosidad 89/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 9 pistas de voz |
| Subtítulos generados | ✅ | 48 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 38.2 s · voz: grabada

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-006-pelea


#### 2026-12-17 17:44 UTC

### gta-007-derrape: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 39 s | ✅ | 39.00 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -12.4 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 93/255 |
| Sin fotograma negro al final | ✅ | luminosidad 98/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 39.0 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-007-derrape


#### 2026-12-16 22:39 UTC

### gta-019-tirarse-al-agua: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 27 s | ✅ | 27.00 s |
| Duración entre 33 y 62 s (objetivo del canal) | ⚠️ | 27.00 s |
| El audio no está en silencio | ✅ | volumen medio -13.0 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 124/255 |
| Sin fotograma negro al final | ✅ | luminosidad 131/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 27.0 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-019-tirarse-al-agua


#### 2026-12-16 16:45 UTC

### gta-013-casa: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 37 s | ✅ | 37.10 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 37.10 s |
| El audio no está en silencio | ✅ | volumen medio -12.0 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 13/255 |
| Sin fotograma negro al final | ✅ | luminosidad 57/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 37.1 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-013-casa


#### 2026-12-16 05:01 UTC

### gta-012-saltar: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 38 s | ✅ | 38.30 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 38.30 s |
| El audio no está en silencio | ✅ | volumen medio -14.7 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 75/255 |
| Sin fotograma negro al final | ✅ | luminosidad 76/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 38.3 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-012-saltar


#### 2026-12-15 17:22 UTC

### gta-007-derrape: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 39 s | ✅ | 39.00 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -12.4 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 97/255 |
| Sin fotograma negro al final | ✅ | luminosidad 101/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 39.0 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-007-derrape


#### 2026-12-15 06:03 UTC

### gta-005-apuntar-coche: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 45 s | ✅ | 45.30 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 45.30 s |
| El audio no está en silencio | ✅ | volumen medio -12.2 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 58/255 |
| Sin fotograma negro al final | ✅ | luminosidad 100/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 45.3 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-005-apuntar-coche


#### 2026-12-14 18:25 UTC

### gta-002-molotov: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 36 s | ✅ | 36.40 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 36.40 s |
| El audio no está en silencio | ✅ | volumen medio -14.6 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 34/255 |
| Sin fotograma negro al final | ✅ | luminosidad 34/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 9 pistas de voz |
| Subtítulos generados | ✅ | 47 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 36.4 s · voz: grabada

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-002-molotov


#### 2026-12-14 14:13 UTC

### gta-004-paseo-nocturno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 28 s | ✅ | 27.80 s |
| Duración entre 33 y 62 s (objetivo del canal) | ⚠️ | 27.80 s |
| El audio no está en silencio | ✅ | volumen medio -12.6 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 23/255 |
| Sin fotograma negro al final | ✅ | luminosidad 24/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 27.8 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-004-paseo-nocturno


#### 2026-12-14 06:15 UTC

### gta-002-molotov: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 42 s | ✅ | 41.60 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 41.60 s |
| El audio no está en silencio | ✅ | volumen medio -12.0 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 34/255 |
| Sin fotograma negro al final | ✅ | luminosidad 34/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 41.6 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-002-molotov


#### 2026-12-13 20:47 UTC

### gta-001-robar-coche: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 42 s | ✅ | 41.70 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 41.70 s |
| El audio no está en silencio | ✅ | volumen medio -15.0 dB, máximo -0.2 dB |
| El audio no satura | ✅ | máximo -0.2 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 89/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 9 pistas de voz |
| Subtítulos generados | ✅ | 51 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 41.7 s · voz: grabada

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-001-robar-coche


#### 2026-12-13 20:15 UTC

### gta-001-robar-coche: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 42 s | ✅ | 41.70 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 41.70 s |
| El audio no está en silencio | ✅ | volumen medio -14.9 dB, máximo -0.2 dB |
| El audio no satura | ✅ | máximo -0.2 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 89/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 9 pistas de voz |
| Subtítulos generados | ✅ | 51 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 41.7 s · voz: grabada

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-001-robar-coche


#### 2026-12-13 20:09 UTC

### gta-001-robar-coche: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 42 s | ✅ | 41.70 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 41.70 s |
| El audio no está en silencio | ✅ | volumen medio -15.4 dB, máximo -0.2 dB |
| El audio no satura | ✅ | máximo -0.2 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 89/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 9 pistas de voz |
| Subtítulos generados | ✅ | 51 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 41.7 s · voz: grabada

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-001-robar-coche


#### 2026-12-13 20:02 UTC

### gta-001-robar-coche: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 42 s | ✅ | 41.70 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 41.70 s |
| El audio no está en silencio | ✅ | volumen medio -15.4 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 89/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 9 pistas de voz |
| Subtítulos generados | ✅ | 51 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 41.7 s · voz: grabada

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-001-robar-coche


#### 2026-12-13 18:56 UTC

### gta-001-robar-coche: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 42 s | ✅ | 41.70 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 41.70 s |
| El audio no está en silencio | ✅ | volumen medio -15.2 dB, máximo 0.0 dB |
| El audio no satura | ⚠️ | máximo 0.0 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 89/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 9 pistas de voz |
| Subtítulos generados | ✅ | 51 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 41.7 s · voz: grabada

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-001-robar-coche


#### 2026-12-13 18:10 UTC

### gta-001-robar-coche: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 42 s | ✅ | 42.50 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 42.50 s |
| El audio no está en silencio | ✅ | volumen medio -15.5 dB, máximo -0.2 dB |
| El audio no satura | ✅ | máximo -0.2 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 89/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 42.5 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-001-robar-coche


#### 2026-12-13 17:44 UTC

### gta-001-robar-coche: ⚠️ REVISAR

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 52 s | ✅ | 51.90 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 51.90 s |
| El audio no está en silencio | ✅ | volumen medio -15.3 dB, máximo -0.3 dB |
| El audio no satura | ✅ | máximo -0.3 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 88/255 |
| Sin fotograma negro al final | ✅ | luminosidad 108/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ⚠️ | 0 pistas de voz |
| Subtítulos generados | ⚠️ | 0 subtítulos |

**Recursos que faltaban (se usó un fallback):**
- Falta LOGO 'gta-vice-city-logo.png' (escena VICE CITY); se usa el fallback.

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas: 9 · duración montada: 51.9 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-001-robar-coche


#### 2026-12-13 17:08 UTC

### gta-001-robar-coche: ⚠️ REVISAR

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±2.5 s de 36 s | ✅ | 37.27 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 37.27 s |
| El audio no está en silencio | ✅ | volumen medio -20.1 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 88/255 |
| Sin fotograma negro al final | ✅ | luminosidad 87/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 3 pistas de voz |
| Subtítulos generados | ✅ | 3 subtítulos |

**Recursos que faltaban (se usó un fallback):**
- Falta LOGO 'gta-vice-city-logo.png' (escena VICE CITY); se usa el fallback.

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas alargadas porque la voz no cabía: GANCHO 1 (+0.3 s), GANCHO 2 (+0.5 s), GANCHO 3 (+0.4 s)

- Escenas: 9 · duración montada: 37.3 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/gta-001-robar-coche


#### 2026-12-13 17:01 UTC

### gta-001-robar-coche: ❌ FALLO (no se sube)

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/gta/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 36 s | ❌ | 37.27 s |
| Duración entre 33 y 62 s (objetivo del canal) | ✅ | 37.27 s |
| El audio no está en silencio | ✅ | volumen medio -20.1 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 88/255 |
| Sin fotograma negro al final | ✅ | luminosidad 87/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 3 pistas de voz |
| Subtítulos generados | ✅ | 3 subtítulos |

**Recursos que faltaban (se usó un fallback):**
- Falta LOGO 'gta-vice-city-logo.png' (escena VICE CITY); se usa el fallback.

**Avisos:**
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'
- Carpeta con nombre distinto: pedido 'GTA_Comparaciones', en Drive 'GTA-Comparaciones'

- Escenas alargadas porque la voz no cabía: GANCHO 1 (+0.3 s), GANCHO 2 (+0.5 s), GANCHO 3 (+0.4 s)

- Escenas: 9 · duración montada: 37.3 s · voz: edge

No se sube al Release porque falló la calidad.


## Gameplays nuevos (23-12-2026)
- `GTA 1 VS GTA 6 (30 YEARS COMPARISON).webm` → 18 duelos 030-047 (`formato: duelo`, 2 juegos; gancho VI, 1, VI). Logo de GTA 1 sacado del propio vídeo: `recursos/logos/gta-1-logo.png` (recursos.py lo usa si no está en Drive).
- `Every GTA Game Has Something Creeppy In It.webm` → 048-sitios-turbios (5 juegos, sin VI; tramos sin los textos en inglés).
- `GTA-Comparaciones-3.webm` es el mismo vídeo que `GTA-comparaciones.webm` en 720p: no aporta nada.
- analizar-gameplays tiene un campo `fotogramas` (segundos sueltos en PNG a resolución completa).
