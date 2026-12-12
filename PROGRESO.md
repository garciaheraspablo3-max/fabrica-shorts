# PROGRESO

Última actualización: Etapa 1 verificada con Drive real; Etapa 2 PARADA esperando decisiones del usuario (ver abajo).

## Estado por etapas
| Etapa | Estado |
|---|---|
| 1 Base (Drive + inspección + workflow de prueba) | ✅ Probada con Drive real (workflow en verde; descargó `ZombisEscaleras.mp4`, 9,36 MB, h264 1920x1080 60 fps, 8,0 s). |
| 2 PvZ de punta a punta | Código listo y probado en local con material sintético (9 tests OK). **Parada**: el guion 001 cita recursos que no existen (ver abajo). Nada renderizado con material real todavía. |
| 3 GTA paso A | Sin empezar |
| 4 GTA paso B | Sin empezar |
| 5 Pulido | Sin empezar |

## Decisiones técnicas
- Drive se lee con `google-auth` + peticiones REST, permiso `drive.readonly`. No se escribe nunca en Drive.
- `GOOGLE_DRIVE_FOLDER_ID` se interpreta como la carpeta `FabricaShorts`; si apuntase a su padre, se desciende sola.
- Descargas en `.cache/drive` (se reutilizan si el archivo no cambió); el trabajo se hace en `trabajo/`.
- Si un guion es un Documento de Google en vez de `.txt`, se exporta como texto.

## Estructura real de Drive (distinta de la descrita; no se ha renombrado nada)
- Carpetas raíz: `pvz` (no `PvZ`) y `GTA-Comparaciones` (no `GTA_Comparaciones`). La config usa los nombres reales.
- Sonidos: `pvz/recursos/efectos-sonido/` (no `sonidos`) y `GTA-Comparaciones/recursos/efectos-sonidos/`.
- Música: `recursos/musica-fondo-shorts/` (9 archivos `.opus`). Se usa `wii-party-soundtrack.opus` (decisión mía, cambiable en `config/canales.yaml`).
- GTA: `recursos/logos/` (no `logo`); no existe carpeta `memes` en GTA. Los 2 vídeos son `GTA-comparaciones.webm` (314 MB) y `GTA-comparaciones-2.webm` (252 MB).
- Carpetas extra `referencias/` (Shorts de ejemplo) en ambos canales: no las usa el sistema.
- Vídeos de `pvz/entrada/` (16) con espacios, mayúsculas o acentos: Gameplay Jalapeño 2, Gameplay Nivel Día, Gameplay Nivel Final, Gameplay Nivel Piscina (+2 y 3), Gameplay Techo, GameplayNivelTecho, Nivel Día Gameplay, Nivel Noche Setas, Nivel Noche setas Parte2, Nivel Noche setas, Nivel.1-4Dia, Plantas Carnívoras, SetasMiedicas, ZombisEscaleras.
- Archivos con acento/mayúsculas fuera de entrada: `jalapeño.png`, `lanzamaíz.png` (imagenes), `señor-cangrejo-dinero.jpg` (memes), `jalapeño.png` (recortes), `FAHHHHH.mp3`, `Piuww.mp3`.

## Guion 001-lanzaguisantes: comprobación (sin renderizar)
Faltan 4 recursos y hay un problema de contenido:
- `CLIP: gameplay-lanzaguisantes` (7 escenas): no existe; no hay ningún vídeo en `entrada/` con ese nombre ni con "lanzaguisantes". Sin extensión además.
- `LOGO: logo-pvz-1.png`: en Drive hay `logo/pvz-1.png` (también pvz-2, pvz-3, pvz-fusion, pvz-ultimate).
- `MEME: lanzaguisantes-troll.png` y `MEME: calamardo-ojos.png`: no existen (hay `calamardo-loco.jpg`, `calamardo-tonto.jpg`, etc. en .jpg).
- El guion contiene notas internas que se leerían en voz alta / saldrían en pantalla: `VOZ: ... Verificar. ...` y `TEXTO: ... (verificar)` en la escena DATO 1.
- Existen: recorte `lanzaguisantes.png` y los 14 sonidos citados.

- Voz: edge-tts `es-ES-AlvaroNeural` (con reintentos); si falla, piper (no probado: necesita modelo). El motor `prueba` (pitidos) solo existe para los tests, porque aquí no hay internet.
- La voz manda: si dura más que la escena, se alarga el corte del clip (nunca se toca la voz). Por eso el total puede pasarse de DURACION: calidad.py lo marca como fallo si se desvía más de 1 s.
- Recursos que faltan: se anotan como error, se usa un fallback (sin meme / sin recorte) y el Short sale como **REVISAR** (se sube como pre-release). Los sonidos automáticos (transiciones, pop, zoom) que falten son solo aviso.
- Fallo de calidad = no se sube, el workflow termina en rojo y el informe queda en PROGRESO.md.
- Zoom: se aplica a escenas cuyo nombre empieza por GANCHO o ZOOM (configurable) y lleva `funny-whoosh-sfx.mp3`.
- Música de fondo: opcional; se usa el primer archivo de `sonidos/` que empiece por `musica`, a volumen bajo y con ducking bajo la voz.
- Reencuadre: recorte central 9:16 (`encuadre_x` por canal para desplazarlo), sin barras negras.
- Subtítulos: ASS quemados, 3 palabras como máximo, palabra activa en amarillo, sincronizados con los tiempos de edge-tts (si no los da, se reparten por longitud de palabra).
- Los scripts se pueden ejecutar por separado; `pipeline/fabrica.py` los encadena y reanuda por etapas (`estado.json`).

## Búsqueda del lanzaguisantes en pvz/entrada (hecha, sin renderizar)
- Informe: `informe-lanzaguisantes.txt` en el Release `informes-sistema` (más `diagnostico-` y `tramos-lanzaguisantes.png`).
- Con umbral 0.70 solo 5 de los 16 vídeos tienen tramo válido (Nivel Día, Nivel.1-4Dia, Piscina, Piscina3, Piscina2). No se llega a 7 y no se baja el umbral para rellenar (a 0.6 entran falsos positivos: setas del nivel de noche).
- Límite del método: la plantilla es arte limpio y el sprite del juego es distinto; la puntuación separa bien niveles con lanzaguisantes (≥0.72) de los que no (≤0.65), pero hay que mirar la hoja de evidencia. Puede haber falsos negativos (p. ej. niveles de techo).

## Qué hago yo a mano
- Decidir qué hacer con los recursos que faltan del guion 001 (ver arriba).

## Informes automáticos
<!-- INFORMES -->

#### 2026-12-12 21:27 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 38.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 38.00 s |
| El audio no está en silencio | ✅ | volumen medio -18.1 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 109/255 |
| Sin fotograma negro al final | ✅ | luminosidad 98/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 73 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| Máximo 2 golpes de zoom | ✅ | 1 golpes |
| Sin movimiento de cámara repetido en escenas seguidas | ✅ | golpe; paneo; zoom-entrada; zoom-salida; quieta |
| Sin transición repetida en cortes seguidos | ✅ | deslizar-izquierda; circulo; pixelar; barrido |
| Encuadres alternados (no siempre el mismo) | ✅ | acercamiento; general; lateral; acercamiento; general |
| Texto principal arriba y subtítulos abajo (nada en el centro) | ✅ | texto principal desde y=192, banda de subtítulos y=[1480, 1790] |
| Cada sonido tiene su hora exacta | ✅ | 14 sonidos con hora |
| Los efectos no tapan la voz | ✅ | pico efectos -15.6 dB, pico voz -7.1 dB |

**Edición aplicada por escena:**

| Escena | Clip (entrada/) y tramo | Encuadre | Movimiento | Zoom (inicio–fin, escala, centro) | Transición de entrada |
|---|---|---|---|---|---|
| GANCHO | `Gameplay Nivel Día.mp4` 7.0–14.3 s | acercamiento | golpe | 0.3–1.3 s ×1.20 planta (golpe) · planta en lienzo 0.50,0.54 | — |
| DATO 1 | `Nivel.1-4Dia.mp4` 104.0–112.3 s | general | paneo | — · planta en lienzo 0.27,0.45 | deslizar-izquierda |
| HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–12.3 s | lateral | zoom-entrada | — · planta en lienzo 0.30,0.90 | circulo |
| DATO 2 | `Gameplay Nivel Piscina3.mp4` 0.0–8.3 s | acercamiento | zoom-salida | — · planta en lienzo 0.50,0.35 | pixelar |
| CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s | general | quieta | — · planta en lienzo 0.26,0.68 | barrido |

**Sonidos (hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | t vídeo | Vol. guion | Motivo |
|---|---|---|---|---|---|
| GANCHO | funny-whoosh-sfx.mp3 | 0.25 s | 0.25 s | auto | coincide con el golpe de zoom (t=0.30 s de la escena) |
| GANCHO | pop-sfx.mp3 | 0.48 s | 0.48 s | 100.0 | coincide con el golpe de zoom (t=0.30 s de la escena) (desplazado 0,18 s para no solaparse con otro efecto) |
| DATO 1 | transition.mp3 | -0.05 s | 6.95 s | auto | arranca justo antes del corte (transición) |
| DATO 1 | pop-sfx.mp3 | 0.50 s | 7.50 s | auto | coincide con la aparición del recorte/ficha/meme |
| DATO 1 | minecraft-hit.mp3 | 0.20 s | 7.20 s | 60.0 | coincide con la aparición del texto principal |
| DATO 1 | whoosh.mp3 | 0.68 s | 7.68 s | 70.0 | coincide con la aparición del recorte/ficha/meme (desplazado 0,18 s para no solaparse con otro efecto) |
| HUMOR | transition-sfx.mp3 | -0.05 s | 14.95 s | auto | arranca justo antes del corte (transición) |
| HUMOR | vine-boom.mp3 | 0.20 s | 15.20 s | 80.0 | coincide con la aparición del texto principal |
| DATO 2 | whoosh.mp3 | -0.05 s | 22.95 s | auto | arranca justo antes del corte (transición) |
| DATO 2 | money-sound-effect.mp3 | 0.20 s | 23.20 s | 50.0 | coincide con la aparición del texto principal |
| DATO 2 | minecraft-eat.mp3 | 6.80 s | 29.80 s | 50.0 | cerca del final de la escena |
| CIERRE | whoosh-sfx-2.mp3 | -0.05 s | 30.95 s | auto | arranca justo antes del corte (transición) |
| CIERRE | roblox-dead-ohhh.mp3 | 0.20 s | 31.20 s | 60.0 | coincide con la aparición del texto principal |
| CIERRE | bruh.mp3 | 5.80 s | 36.80 s | 50.0 | cerca del final de la escena |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–14.7 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.7 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.7 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.7 s: pausa detectada en t=[9.5]; tramo cambiado a 0-9 s (sin comprobar que se vea la planta)
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -15.6 dB.

- Escenas: 5 · duración montada: 38.0 s · voz: edge

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-12 21:20 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 38.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 38.00 s |
| El audio no está en silencio | ✅ | volumen medio -18.1 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 109/255 |
| Sin fotograma negro al final | ✅ | luminosidad 98/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 73 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| Máximo 2 golpes de zoom | ✅ | 1 golpes |
| Sin movimiento de cámara repetido en escenas seguidas | ✅ | golpe; paneo; zoom-entrada; zoom-salida; quieta |
| Sin transición repetida en cortes seguidos | ✅ | deslizar-izquierda; circulo; pixelar; barrido |
| Encuadres alternados (no siempre el mismo) | ✅ | acercamiento; general; lateral; acercamiento; general |
| Texto principal arriba y subtítulos abajo (nada en el centro) | ✅ | texto principal desde y=192, banda de subtítulos y=[1480, 1790] |
| Cada sonido tiene su hora exacta | ✅ | 14 sonidos con hora |
| Los efectos no tapan la voz | ✅ | pico efectos -15.6 dB, pico voz -7.1 dB |

**Edición aplicada por escena:**

| Escena | Clip (entrada/) y tramo | Encuadre | Movimiento | Zoom (inicio–fin, escala, centro) | Transición de entrada |
|---|---|---|---|---|---|
| GANCHO | `Gameplay Nivel Día.mp4` 7.0–14.3 s | acercamiento | golpe | 0.3–1.3 s ×1.20 planta (golpe) · planta en lienzo 0.50,0.54 | — |
| DATO 1 | `Nivel.1-4Dia.mp4` 104.0–112.3 s | general | paneo | — · planta en lienzo 0.27,0.45 | deslizar-izquierda |
| HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–12.3 s | lateral | zoom-entrada | — · planta en lienzo 0.30,0.90 | circulo |
| DATO 2 | `Gameplay Nivel Piscina3.mp4` 0.0–8.3 s | acercamiento | zoom-salida | — · planta en lienzo 0.50,0.35 | pixelar |
| CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s | general | quieta | — · planta en lienzo 0.26,0.68 | barrido |

**Sonidos (hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | t vídeo | Vol. guion | Motivo |
|---|---|---|---|---|---|
| GANCHO | funny-whoosh-sfx.mp3 | 0.25 s | 0.25 s | auto | coincide con el golpe de zoom (t=0.30 s de la escena) |
| GANCHO | pop-sfx.mp3 | 0.48 s | 0.48 s | 100.0 | coincide con el golpe de zoom (t=0.30 s de la escena) (desplazado 0,18 s para no solaparse con otro efecto) |
| DATO 1 | transition.mp3 | -0.05 s | 6.95 s | auto | arranca justo antes del corte (transición) |
| DATO 1 | pop-sfx.mp3 | 0.50 s | 7.50 s | auto | coincide con la aparición del recorte/ficha/meme |
| DATO 1 | minecraft-hit.mp3 | 0.20 s | 7.20 s | 60.0 | coincide con la aparición del texto principal |
| DATO 1 | whoosh.mp3 | 0.68 s | 7.68 s | 70.0 | coincide con la aparición del recorte/ficha/meme (desplazado 0,18 s para no solaparse con otro efecto) |
| HUMOR | transition-sfx.mp3 | -0.05 s | 14.95 s | auto | arranca justo antes del corte (transición) |
| HUMOR | vine-boom.mp3 | 0.20 s | 15.20 s | 80.0 | coincide con la aparición del texto principal |
| DATO 2 | whoosh.mp3 | -0.05 s | 22.95 s | auto | arranca justo antes del corte (transición) |
| DATO 2 | money-sound-effect.mp3 | 0.20 s | 23.20 s | 50.0 | coincide con la aparición del texto principal |
| DATO 2 | minecraft-eat.mp3 | 6.80 s | 29.80 s | 50.0 | cerca del final de la escena |
| CIERRE | whoosh-sfx-2.mp3 | -0.05 s | 30.95 s | auto | arranca justo antes del corte (transición) |
| CIERRE | roblox-dead-ohhh.mp3 | 0.20 s | 31.20 s | 60.0 | coincide con la aparición del texto principal |
| CIERRE | bruh.mp3 | 5.80 s | 36.80 s | 50.0 | cerca del final de la escena |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–14.7 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.7 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.7 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.7 s: pausa detectada en t=[9.5]; tramo cambiado a 0-9 s (sin comprobar que se vea la planta)
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -15.6 dB.

- Escenas: 5 · duración montada: 38.0 s · voz: edge

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-12 21:12 UTC

### pvz-001-lanzaguisantes: ❌ FALLO (no se sube)

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 38.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 38.00 s |
| El audio no está en silencio | ✅ | volumen medio -18.1 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 109/255 |
| Sin fotograma negro al final | ✅ | luminosidad 98/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 73 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ❌ | DATO 2 |
| Máximo 2 golpes de zoom | ✅ | 1 golpes |
| Sin movimiento de cámara repetido en escenas seguidas | ✅ | golpe; paneo; zoom-entrada; zoom-salida; quieta |
| Sin transición repetida en cortes seguidos | ✅ | deslizar-izquierda; circulo; pixelar; barrido |
| Encuadres alternados (no siempre el mismo) | ✅ | acercamiento; general; lateral; acercamiento; general |
| Texto principal arriba y subtítulos abajo (nada en el centro) | ✅ | texto principal desde y=192, banda de subtítulos y=[1480, 1790] |
| Cada sonido tiene su hora exacta | ✅ | 14 sonidos con hora |
| Los efectos no tapan la voz | ⚠️ | pico efectos -4.3 dB, pico voz -7.1 dB |

**Recursos que faltaban (se usó un fallback):**
- Escena DATO 2: el tramo de Gameplay Nivel Piscina3.mp4 tiene pantalla de pausa y no se encontró otro limpio.

**Edición aplicada por escena:**

| Escena | Clip (entrada/) y tramo | Encuadre | Movimiento | Zoom (inicio–fin, escala, centro) | Transición de entrada |
|---|---|---|---|---|---|
| GANCHO | `Gameplay Nivel Día.mp4` 7.0–14.3 s | acercamiento | golpe | 0.3–1.3 s ×1.20 planta (golpe) · planta en lienzo 0.50,0.54 | — |
| DATO 1 | `Nivel.1-4Dia.mp4` 104.0–112.3 s | general | paneo | — · planta en lienzo 0.27,0.45 | deslizar-izquierda |
| HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–12.3 s | lateral | zoom-entrada | — · planta en lienzo 0.30,0.90 | circulo |
| DATO 2 | `Gameplay Nivel Piscina3.mp4` 2.0–10.3 s | acercamiento | zoom-salida | — · planta en lienzo 0.50,0.35 | pixelar |
| CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s | general | quieta | — · planta en lienzo 0.26,0.68 | barrido |

**Sonidos (hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | t vídeo | Vol. guion | Motivo |
|---|---|---|---|---|---|
| GANCHO | funny-whoosh-sfx.mp3 | 0.25 s | 0.25 s | auto | coincide con el golpe de zoom (t=0.30 s de la escena) |
| GANCHO | pop-sfx.mp3 | 0.30 s | 0.30 s | 100.0 | coincide con el golpe de zoom (t=0.30 s de la escena) |
| DATO 1 | transition.mp3 | -0.05 s | 6.95 s | auto | arranca justo antes del corte (transición) |
| DATO 1 | pop-sfx.mp3 | 0.50 s | 7.50 s | auto | coincide con la aparición del recorte/ficha/meme |
| DATO 1 | minecraft-hit.mp3 | 0.20 s | 7.20 s | 60.0 | coincide con la aparición del texto principal |
| DATO 1 | whoosh.mp3 | 0.50 s | 7.50 s | 70.0 | coincide con la aparición del recorte/ficha/meme |
| HUMOR | transition-sfx.mp3 | -0.05 s | 14.95 s | auto | arranca justo antes del corte (transición) |
| HUMOR | vine-boom.mp3 | 0.20 s | 15.20 s | 80.0 | coincide con la aparición del texto principal |
| DATO 2 | whoosh.mp3 | -0.05 s | 22.95 s | auto | arranca justo antes del corte (transición) |
| DATO 2 | money-sound-effect.mp3 | 0.20 s | 23.20 s | 50.0 | coincide con la aparición del texto principal |
| DATO 2 | minecraft-eat.mp3 | 6.80 s | 29.80 s | 50.0 | cerca del final de la escena |
| CIERRE | whoosh-sfx-2.mp3 | -0.05 s | 30.95 s | auto | arranca justo antes del corte (transición) |
| CIERRE | roblox-dead-ohhh.mp3 | 0.20 s | 31.20 s | 60.0 | coincide con la aparición del texto principal |
| CIERRE | bruh.mp3 | 5.80 s | 36.80 s | 50.0 | cerca del final de la escena |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–14.7 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.7 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.7 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.7 s: pausa detectada y NO se encontró otro tramo limpio
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -4.3 dB.

- Escenas: 5 · duración montada: 38.0 s · voz: edge

No se sube al Release porque falló la calidad.


#### 2026-12-12 20:44 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 38.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 38.00 s |
| El audio no está en silencio | ✅ | volumen medio -18.6 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 125/255 |
| Sin fotograma negro al final | ✅ | luminosidad 124/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 73 subtítulos |

**Clips de entrada/ usados:**
- GANCHO: `Gameplay Nivel Día.mp4` 7.0–14.0 s (área de juego sin barras negras: [1920, 864, 0, 108])
- DATO 1: `Nivel.1-4Dia.mp4` 104.0–112.0 s (área de juego sin barras negras: [1920, 864, 0, 0])
- HUMOR: `Gameplay Nivel Piscina.mp4` 4.0–12.0 s (área de juego sin barras negras: [1920, 864, 0, 108])
- DATO 2: `Gameplay Nivel Piscina3.mp4` 2.0–10.0 s (área de juego sin barras negras: [1920, 864, 0, 108])
- CIERRE: `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s (área de juego sin barras negras: [1920, 864, 0, 108])

- Escenas: 5 · duración montada: 38.0 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/pvz-001-lanzaguisantes


#### 2026-12-12 20:31 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 38.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 38.00 s |
| El audio no está en silencio | ✅ | volumen medio -18.6 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 125/255 |
| Sin fotograma negro al final | ✅ | luminosidad 124/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 73 subtítulos |

**Clips de entrada/ usados:**
- GANCHO: `Gameplay Nivel Día.mp4` 7.0–14.0 s (área de juego sin barras negras: [1920, 864, 0, 108])
- DATO 1: `Nivel.1-4Dia.mp4` 104.0–112.0 s (área de juego sin barras negras: [1920, 864, 0, 0])
- HUMOR: `Gameplay Nivel Piscina.mp4` 4.0–12.0 s (área de juego sin barras negras: [1920, 864, 0, 108])
- DATO 2: `Gameplay Nivel Piscina3.mp4` 2.0–10.0 s (área de juego sin barras negras: [1920, 864, 0, 108])
- CIERRE: `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s (área de juego sin barras negras: [1920, 864, 0, 108])

- Escenas: 5 · duración montada: 38.0 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/pvz-001-lanzaguisantes

