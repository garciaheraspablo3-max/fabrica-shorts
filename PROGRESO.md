# PROGRESO

Última actualización: Etapa 1 verificada con Drive real; Etapa 2 PARADA esperando decisiones del usuario (ver abajo).


## Short 019-zombis-siguen-sin-sentido (28-12): BORRADOR hecho, esperando el visto bueno

- Audio del chat «sin-sentido-2.mp3» entero; una pausa de 0,3 s antes de «y se da la vuelta» (MP3 en 19,20 s). Sin publicar.
- Clips nuevos en Drive: `nivel-niebla(con minero).mp4`, `nivel-noche.mp4`, `nivel-ultimo-noche.mp4`.
- Puerta en el tejado de noche, bailón y plantorcha en el jardín de noche (no hay otro clip), cactus de día, minero en la piscina con niebla.
- En la grabación el minero se gira hacia la derecha pero no llega a andar: tiene una seta delante y se la empieza a comer.

## Short 018-plantas-sin-sentido (F3): BORRADOR hecho, esperando el visto bueno (27-12-2026)
- 21,9 s, voz entera con 5 pausas de 0,3 s en puntos comprobados; todos los controles bien. Palabra absurda en verde, remate `coconut-sfx.mp3` en «olla». Sin publicar.
- Voz: `voces/pvz/018-plantas-sin-sentido.mp3` (llegó por el chat, 20,85 s). Dice «de noche por la cara» y «un vecino loco»; manda el audio.
- Normas nuevas (REFERENCIAS del 27-12): 4 chistes y 3 escenarios como mínimo, primer fotograma sin contar el final, subtítulos «limpia», palabra absurda en verde, otro remate.
- Clips encontrados: girasol de noche `Girasol-soles-noche.mp4` 22-23,5 s y 27-27,75 s; café `seta-solar-grano-cafe-dia.mp4` 9,5-11,75 s y 20,5-23 s (abre los ojos); comepiedras `SetasMiedicas.mp4` 10,5-13 s (y `Girasol-soles-noche.mp4` 3,25-8,25 s); carnívora `Plantas Carnívoras.mp4` bocado 14,25-14,75 s, encuadre más a la izquierda.
- Dave: el usuario subió `tienda-dave(no-recortado).mp4` (compra 14,6-15,6 s; Dave hablando 17-19 s; sin globo 15,65-16,9 s) y `girasol/girasol-sin-palabras.png`.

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
## Rediseño según los Shorts de referencia (borrador, sin publicar)

- Analizados los 13 vídeos de `pvz/referencias/shorts-ejemplo/` (`pipeline/analisis_video.py`, workflow `prueba-drive.yml` con `analisis_referencias=true`): cortes, golpes de audio, movimiento, texto. Resultados en el Release `informes-sistema`.
- Límite conocido: el detector de cortes de ffmpeg da ~6,6 s entre cortes con umbral 0,28 (se pierden cortes entre escenas parecidas; en nuestro borrador solo detecta 5 de 21 cortes reales) y ~0,9 s con umbral 0,05 (cuenta también animaciones de subtítulos). La cadencia real de las referencias está entre ambos.
- Intro 0-3 s (campo `assets/campo-2300.png` aportado por el usuario, almanaque, título, recorte con pop y balanceo), plano largo 0-8 s, planos de 1-2 s, 30 transiciones distintas (una por corte), un sonido en cada corte / golpe de zoom / entrada de planta, relleno si hay >2,5 s sin sonido, 2 memes, subtítulos sin caja con Luckiest Guy (`assets/LuckiestGuy-Regular.ttf`, Google Fonts, Apache 2.0).
- Los cortes se ajustan (±0,3 s) a los golpes fuertes de audio de `shorts-ejemplo-2` (`config/onsets_referencia.json`); en el borrador 5 de 20 cortes caen exactamente (±0,06 s) en un golpe y 10 a ±0,3 s.
- Nota: el archivo `5871.jpg` (captura de la fuente) no está en Drive; se usa Luckiest Guy, que es la fuente que el usuario nombró.
- Pendiente: el usuario debe aprobar el borrador antes de publicar en `pvz-001-lanzaguisantes` (no se ha tocado ese Release).

## Short 001 publicado y segundo Short (002) en marcha

- **001-lanzaguisantes**: aprobado por el usuario y publicado (Release `pvz-001-lanzaguisantes`, 13-12-2026). Últimos cambios pedidos:
  solo 2 zooms lentos que duran todo el plano y no vuelven atrás; desplazamientos lentos alternados con rápidos; efectos y
  música más altos (música desde el segundo 0, sin hundirse con la voz); sin `roblox-dead-ohhh.mp3` (excluido en
  `config/ajustes.yaml`, el guion de Drive no se ha tocado); subtítulos a mitad de pantalla tras la intro.
- **002-lanzaguisantes-nuez**: el usuario pasó el guion por el chat (no está en Drive). Se guarda en
  `guiones/pvz/002-lanzaguisantes-nuez.txt`; el programa lo lee de ahí solo si no está en Drive. Cambios respecto al texto
  del usuario (anotados también en el propio archivo): ARCHIVO pasa de `001-lanzaguisantes` a `002-lanzaguisantes-nuez`
  para no sobrescribir el Release del primero, y las líneas CLIP se eligieron (a petición suya) para que se vean el
  lanzaguisantes, la nuez y el zombistein. VOZ, SONIDO y MEME están tal cual.
- Clips elegidos mirando hojas de 1 fotograma por segundo (`detalle-*.png` en `informes-sistema`) y la búsqueda automática
  de la nuez (`informe-nuez.txt`): el zombistein solo aparece en `Gameplay Nivel Final.mp4` (≈2:16–2:34, con el diablillo y la
  señal); en ese nivel no hay lanzaguisantes ni nueces. Lanzaguisantes + nueces: `Gameplay Nivel Día.mp4`.
- Nuevo en el programa: `CLIP: ... foco=x,y` (dónde centrar el zoom cuando lo importante no es la planta del tema);
  `MEME: archivo t=5.2` (hora exacta del meme); el meme extra no repite uno del guion y sale con un sonido meme del guion;
  si la voz no cabe en DURACION se acelera toda por igual (hasta +35 %; en el 002 quedó a +20 %) y las escenas con aire
  compensan a las alargadas.

## Voz grabada por el usuario (desde el Short 002)

- Si en el repo existe `voces/<canal>/<ARCHIVO>.mp3` (o .wav/.m4a), el Short usa esa voz en vez de la voz sintética.
- La voz se transcribe con Whisper (gratis y local, modelo `small`, en GitHub Actions) y se alinea palabra a palabra con el guion: así salen los subtítulos sincronizados y se corta la voz por escenas. Si se reconoce menos del 60 % de las palabras del guion, el Short se para con un error (probablemente el audio no corresponde a ese guion).
- El vídeo dura lo que dura la voz (más 0,6 s al final). Las horas `t=` del guion (sonidos y memes) se escalan a la nueva duración de cada escena; lo que cae dentro de la intro (primeros 3 s) no se mueve.
- Sonidos de meme: arrancan saltándose el silencio inicial del archivo, para oírse justo cuando aparece el meme, y suenan 4 dB más fuertes (`audio.ganancia_memes_db`).
- Con planos más cortos: desplazamientos de cámara cada 1,6 s (antes 2) y, si el plano del segundo zoom dura menos de 2,5 s, el zoom pasa al plano más largo del medio.
- Nuevo en el guion: `palabra=` en MEME y SONIDO (p. ej. `MEME: calamardo-gigachad.jpg t=4.0 palabra=bestia`). Con voz grabada, el meme y su sonido salen justo cuando la voz dice esa palabra; si no se encuentra, se usa t=. En el 002 se añadió palabra= a los memes (mirar, bestia) y al bruh (jefe), porque con la hora escalada salían una frase antes.
- Ronda de ajustes del 002 (pedido del usuario: efectos casi inaudibles, menos desplazamientos):
  - Efectos más fuertes: `pico_sfx_db` -3 (antes -6), `volumen_sfx` 1.4, `escala_sfx_guion` 1.5, `ganancia_memes_db` 6.
  - Los efectos bajan con la voz mucho menos (`bajar_efectos_con_voz`: umbral 0.12, ratio 2; antes 0.015 y 8). Los sonidos de meme ya no bajan nunca con la voz.
  - Medido en el borrador: en los momentos de meme la mezcla sube 6-10 dB sobre la voz sola (antes apenas 1-2 dB).
  - `ritmo.zooms_extra: 2`: los 2 planos más largos (sin ser seguidos) cambian sus desplazamientos por un zoom lento hasta la planta, muy de cerca (x2, o x3,8 en encuadre general), sin volver atrás. En el 002 son el plano 1 (lanzaguisantes, nivel de día) y el plano 6 (piscina). La comprobación de calidad pasa a "entre 2 y 4 zooms" y la de desplazamientos a ≥0,12 por segundo.
- Otra ronda (usuario): «dun dun duuu» un poco más bajo (-4 dB) y «siuuu» algo más bajo (-2,5 dB) con `audio.ajuste_por_sonido_db` (vale para todos los Shorts); música de fondo más alta (`volumen_musica` 0.50, antes 0.30) y baja menos con la voz (ratio 2, antes 2.5).
- Otra ronda (usuario): «dun dun duuu» con fundido de salida (`audio.fundido_por_sonido`: se corta a 2,2 s apagándose en el último 1,2 s); «siuuu» -4,5 dB en total; el último clip cambia sus desplazamientos por un zoom lento hasta una planta (`ritmo.zoom_ultimo_plano`). Los planos con zoom extra ya no llevan paneo de base, solo el zoom.
- Detalle conocido del 002: la voz de DATO 1 («Dispara un guisante cada…») empieza a los 5,9 s, pero el primer corte está fijado a los 8 s, así que esos 2 s de voz suenan aún sobre el plano del zombistein.
- Voz del Short 002: el MP3 que mandó el usuario por el chat (`guión-1.mp3`), guardado como `voces/pvz/002-lanzaguisantes-nuez.mp3` (el nombre original no se cambia en ningún otro sitio).

## Short 002 del lanzaguisantes publicado · nuevo guion 002-jalapeno

- El usuario dio el visto bueno al Short 002 (lanzaguisantes y nuez) y lo subió a su canal: publicado en el Release `pvz-002-lanzaguisantes-nuez` (pvz.yml con publicar=true).
- Nuevo guion `002-jalapeno.txt` (está en Drive; copia en `guiones/pvz/`). Su ARCHIVO también empieza por 002, como el anterior: no se cambia (el Release es distinto, `pvz-002-jalapeno`).
- Voz: `voces/pvz/002-jalapeno.mp3` (el MP3 que mandó el usuario, «jalapeño.mp3», 27,2 s).
- RECORTE pide `jalapeno.png`; en Drive se llama `jalapeño.png`: se usa tal cual (no se renombra), el buscador lo encuentra por nombre normalizado.
- `CLIP: BUSCAR planta=jalapeno` (nuevo): el tramo de cada escena sale de `tramos/<canal>/<ARCHIVO>.json`, que se guarda tras enseñar la lista al usuario.
- Búsqueda (`prueba-drive.yml` con `buscar_planta=jalapeño.png`, `archivo=Gameplay Jalapeño 2.mp4`): recorte del jalapeño + explosión (fila en llamas, nuevo detector por color), 1 fotograma cada 0,5 s, descartando GAME PAUSED con OCR.
  - El jalapeño solo aparece en 3 vídeos: `Gameplay Jalapeño 2.mp4` (explosiones a los 4, 14 y 32 s), `Gameplay Nivel Final.mp4` (100 s, y 72 s) y `Gameplay Techo.mp4` (13-14 s; GAME PAUSED a los 17 s).
  - No se pueden 5 vídeos distintos: se reparten sin repetir vídeo en escenas seguidas (ver `tramos/pvz/002-jalapeno.json`).
- Borrador 002-jalapeno (✅ OK, 27,6 s; 96 % de las palabras de la voz encontradas). Mejoras hechas por el camino:
  - `eventos` en tramos (segundo de la explosión en el vídeo de origen) y `audio.sonidos_al_evento`: los SONIDO de explosión suenan cuando se ve la explosión, y ya no se mueven (se apartan los demás sonidos).
  - DATO 1 empieza en 96,5 s porque el plano largo del gancho (8 s) tapa sus primeros ~3 s; la explosión del Zomboss es a los 100,8 s (comprobado en el borrador).
  - `palabra_por_archivo` en estilos.yaml: memes y sonidos en una palabra de la voz sin tocar el guion de Drive (calamardo-loco y oh-my-god en «arde», señor-cangrejo y money en «soles», FAHHH en «luego» con el meme extra patricio-tonto).
  - Memes extra de este Short: patricio-tonto y bobesponja-tonto (el anterior usó calamardo-gigachad y bobesponja-fracasado).
- Ronda de audio del jalapeño (usuario: música inaudible, voz más alta): la voz se normaliza a -16 LUFS (`voz_lufs`) y la música a -17 LUFS antes de `volumen_musica` (`musica_lufs`), así no depende de lo alto que venga cada MP3 o canción; la música baja menos con la voz (ratio 1.5) y los efectos normales algo más bajos (`volumen_sfx` 1.1, `escala_sfx_guion` 1.2; los de meme igual).
- Medición nueva en el informe (volumen medio de voz, efectos y música por separado): con los ajustes anteriores los efectos (media -14,6 dB) sonaban más que la voz (-19 dB) y la música quedaba a -26,5 dB, enterrada. Se bajan los efectos (`pico_sfx_db` -8, `volumen_sfx` 0.9, `escala_sfx_guion` 1.0; los memes siguen +6 dB sobre el resto) y se sube la música (`volumen_musica` 0.85).
- Estilo parecido pero no igual (`config/estilos.yaml`): música `nintendo-dsi-shop-theme.opus`, resalte de subtítulos naranja, otro orden de transiciones y de desplazamientos.

<!-- INFORMES -->

#### 2026-12-28 18:02 UTC

### pvz-019-zombis-siguen-sin-sentido (montaje nuevo): ✅ OK, falta mirarlo

Duración 21.03 s · voz original 20.98 s, entera, sin acelerar, con pausas añadidas (segundo, duración): [(19.2, 0.3)]

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Los zombis de PvZ siguen sin tener sentido | Zombis raros avanzando, con los de la puerta a la vista | `nivel-ultimo-noche.mp4` 70.90–71.43 s | 0.00–0.53 s | — |
| Los zombis de PvZ siguen sin tener sentido | Un zombi conduciendo una máquina de hielo | `Gameplay Nivel Piscina.mp4` 0.22–0.95 s | 0.53–1.27 s | — |
| Los zombis de PvZ siguen sin tener sentido | Un zombi con una escalera por el tejado | `GameplayNivelTecho.mp4` 6.40–8.13 s | 1.27–3.00 s | — |
| uno viene a tu casa con su propia puerta | El robot deja en el tejado a un zombi con una puerta mosquitera | `Gameplay Nivel Final.mp4` 91.93–92.54 s | 3.00–3.87 s | — |
| uno viene a tu casa con su propia puerta | De cerca: el zombi avanza detrás de su puerta | `Gameplay Nivel Final.mp4` 92.57–93.90 s | 3.87–5.20 s | «propia» +0.00 s |
| por si la tuya no le gusta XD | La puerta de tu casa, con dos zombis delante | `partida-perdida-alfinal.mp4` 10.02–12.05 s | 5.20–7.23 s | — |
| otro llega bailando con varios bailarines | El bailón entra y saca a sus cuatro bailarines de la tierra | `nivel-ultimo-noche.mp4` 57.39–59.96 s | 7.23–9.80 s | «bailarines» +0.00 s |
| a una invasión | El bailón y los cuatro bailarines, más de cerca | `nivel-ultimo-noche.mp4` 60.05–61.15 s | 9.80–10.90 s | — |
| se come un cactus con pinchos y todo | Un zombi se come un cactus a mordiscos | `Gameplay Nivel Día 2 (distinto al otro).mp4` 218.90–221.07 s | 10.90–13.07 s | «cactus» +0.00 s |
| y un tronco ardiendo sin soplar | Un zombi muerde una plantorcha encendida | `nivel-noche.mp4` 9.17–11.13 s | 13.07–15.03 s | «ardiendo» +0.00 s |
| pero el peor es el minero | La piscina con niebla: se empieza a mover la tierra | `nivel-niebla(con minero).mp4` 0.05–1.28 s | 15.03–16.27 s | — |
| cava un túnel entero | La tierra avanza por el jardín hacia la casa | `nivel-niebla(con minero).mp4` 1.40–2.73 s | 16.27–17.60 s | — |
| sale justo al lado de tu casa | El minero sale de la tierra pegado a la casa | `nivel-niebla(con minero).mp4` 4.18–5.98 s | 17.60–19.40 s | «casa» +0.00 s |
| y se da la vuelta XD | El minero se gira y anda hacia la derecha, de espaldas a la casa | `nivel-niebla(con minero).mp4` 5.98–7.61 s | 19.40–21.03 s | — |

Memes: girasol-sin-palabras.png (14.80–15.80 s)
Sonidos: whoosh.mp3 0.53 s, vine-boom.mp3 2.24 s, whoosh.mp3 3.0 s, thud.mp3 4.58 s, wrong-answer.mp3 6.2 s, michaeljackson-heee.mp3 7.72 s, bruh.mp3 10.12 s, minecraft-eat.mp3 11.5 s, minecraft-hit.mp3 13.7 s, whoosh.mp3 15.03 s, pop-sfx.mp3 18.92 s, slip-sfx.mp3 19.92 s · música wii-party-soundtrack-3.opus

Dudas y tomas que faltan:
- El bailón y la plantorcha son los dos en el jardín de noche: no hay otro clip de ninguno de los dos.

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 20 y 26 s (21.03 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 42)
- ✅ Cambio fuerte antes de 0,7 s (cambios medidos: [0.4, 0.53, 0.57, 0.6, 0.63, 0.67, 0.7, 1.2, 1.23, 1.27, 1.3, 1.33])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ✅ Cada acción cae en su palabra (±0,3 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- ✅ Ningún plano borroso (mínimo 238.0)
- ✅ Sin menús ni GAME PAUSED
- ✅ Clips sin repetir (ni de los últimos 5 Shorts)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (girasol-sin-palabras.png)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.1 LUFS)
- ✅ Pico máximo -1 dBTP (-1.4 dBTP)
- ✅ Termina ≤ 0,3 s tras la última palabra (0.23 s)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «y se da la vuelta XD»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (zombis-con-puerta (antes: animacion-nuez-sobre-zombi, jardin-de-noche))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-28 17:58 UTC

### pvz-019-zombis-siguen-sin-sentido (montaje nuevo): ❌ FALLO

Duración 21.03 s · voz original 20.98 s, entera, sin acelerar, con pausas añadidas (segundo, duración): [(19.2, 0.3)]

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Los zombis de PvZ siguen sin tener sentido | Zombis raros avanzando, con los de la puerta a la vista | `nivel-ultimo-noche.mp4` 69.90–70.43 s | 0.00–0.53 s | — |
| Los zombis de PvZ siguen sin tener sentido | Un zombi conduciendo una máquina de hielo | `Gameplay Nivel Piscina.mp4` 3.05–3.78 s | 0.53–1.27 s | — |
| Los zombis de PvZ siguen sin tener sentido | Un zombi con una escalera por el tejado | `GameplayNivelTecho.mp4` 6.40–8.13 s | 1.27–3.00 s | — |
| uno viene a tu casa con su propia puerta | El robot deja en el tejado a un zombi con una puerta mosquitera | `Gameplay Nivel Final.mp4` 91.68–92.55 s | 3.00–3.87 s | — |
| uno viene a tu casa con su propia puerta | De cerca: el zombi avanza detrás de su puerta | `Gameplay Nivel Final.mp4` 92.57–93.90 s | 3.87–5.20 s | «propia» +0.00 s |
| por si la tuya no le gusta XD | La puerta de tu casa, con dos zombis delante | `partida-perdida-alfinal.mp4` 10.02–12.05 s | 5.20–7.23 s | — |
| otro llega bailando con varios bailarines | El bailón entra y saca a sus cuatro bailarines de la tierra | `nivel-ultimo-noche.mp4` 57.39–59.96 s | 7.23–9.80 s | «bailarines» +0.00 s |
| a una invasión | El bailón y los cuatro bailarines, más de cerca | `nivel-ultimo-noche.mp4` 60.05–61.15 s | 9.80–10.90 s | — |
| se come un cactus con pinchos y todo | Un zombi se come un cactus a mordiscos | `Gameplay Nivel Día 2 (distinto al otro).mp4` 218.90–221.07 s | 10.90–13.07 s | «cactus» +0.00 s |
| y un tronco ardiendo sin soplar | Un zombi muerde una plantorcha encendida | `nivel-noche.mp4` 9.17–11.13 s | 13.07–15.03 s | «ardiendo» +0.00 s |
| pero el peor es el minero | La piscina con niebla: se empieza a mover la tierra | `nivel-niebla(con minero).mp4` 0.05–1.28 s | 15.03–16.27 s | — |
| cava un túnel entero | La tierra avanza por el jardín hacia la casa | `nivel-niebla(con minero).mp4` 1.40–2.73 s | 16.27–17.60 s | — |
| sale justo al lado de tu casa | El minero sale de la tierra pegado a la casa | `nivel-niebla(con minero).mp4` 4.18–5.98 s | 17.60–19.40 s | «casa» +0.00 s |
| y se da la vuelta XD | El minero se gira y anda hacia la derecha, de espaldas a la casa | `nivel-niebla(con minero).mp4` 5.98–7.61 s | 19.40–21.03 s | — |

Memes: girasol-sin-palabras.png (14.40–15.40 s)
Sonidos: whoosh.mp3 0.53 s, vine-boom.mp3 2.24 s, whoosh.mp3 3.0 s, thud.mp3 4.58 s, wrong-answer.mp3 6.2 s, michaeljackson-heee.mp3 7.72 s, bruh.mp3 10.12 s, minecraft-eat.mp3 11.5 s, minecraft-hit.mp3 13.7 s, whoosh.mp3 15.03 s, pop-sfx.mp3 18.92 s, slip-sfx.mp3 19.92 s · música wii-party-soundtrack-3.opus

Dudas y tomas que faltan:
- El bailón y la plantorcha son los dos en el jardín de noche: no hay otro clip de ninguno de los dos.

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 20 y 26 s (21.03 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 47)
- ✅ Cambio fuerte antes de 0,7 s (cambios medidos: [0.53, 0.57, 0.6, 0.63, 0.67, 0.7, 1.2, 1.23, 1.27, 1.3, 1.33, 1.37])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ✅ Cada acción cae en su palabra (±0,3 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- ✅ Ningún plano borroso (mínimo 238.0)
- ✅ Sin menús ni GAME PAUSED
- ❌ Clips sin repetir (ni de los últimos 5 Shorts) (plano 2: Gameplay Nivel Piscina.mp4 3.0-3.8 s ya salió en 014-test-que-planta-eres)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (girasol-sin-palabras.png)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.1 LUFS)
- ✅ Pico máximo -1 dBTP (-1.4 dBTP)
- ✅ Termina ≤ 0,3 s tras la última palabra (0.23 s)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «y se da la vuelta XD»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (zombis-con-puerta (antes: animacion-nuez-sobre-zombi, jardin-de-noche))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-27 17:36 UTC

### pvz-018-plantas-sin-sentido (montaje nuevo): ✅ OK, falta mirarlo

Duración 21.90 s · voz original 20.8 s, entera, sin acelerar, con pausas añadidas (segundo, duración): [(4.23, 0.3), (8.15, 0.3), (11.845, 0.3), (16.08, 0.3), (19.03, 0.3)]

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Las plantas de PvZ no tienen ningún sentido | El jardín de noche lleno de plantas | `Nivel Noche setas Parte2.mp4` 9.55–10.12 s | 0.00–0.57 s | — |
| Las plantas de PvZ no tienen ningún sentido | Girasoles moviéndose de noche | `Girasol-soles-noche.mp4` 33.10–34.23 s | 0.57–1.70 s | — |
| Las plantas de PvZ no tienen ningún sentido | Setas y calabazas de noche | `Nivel Noche setas.mp4` 17.10–18.27 s | 1.70–2.87 s | — |
| el girasol fabrica soles | Un girasol se ilumina y suelta un sol | `Girasol-soles-noche.mp4` 20.93–22.49 s | 2.87–4.43 s | «soles» +0.00 s |
| de noche por la cara | Plano abierto: es de noche y siguen saliendo soles | `Girasol-soles-noche.mp4` 35.81–37.05 s | 4.43–5.67 s | «noche» +0.00 s |
| las setas se duermen de día | Setas dormidas a pleno sol, con sus Z | `seta-solar-grano-cafe-dia.mp4` 18.20–19.57 s | 5.67–7.03 s | — |
| y las levantas con un café | Le cae un grano de café encima a la seta dormida | `seta-solar-grano-cafe-dia.mp4` 8.59–9.89 s | 7.03–8.33 s | «café» +0.00 s |
| como a tu padre XD | El café hace efecto y la seta abre los ojos | `seta-solar-grano-cafe-dia.mp4` 10.49–12.33 s | 8.33–10.17 s | «padre» +0.00 s |
| una se come una tumba entera | La comepiedras cae sobre una tumba y se la empieza a tragar | `SetasMiedicas.mp4` 17.31–18.87 s | 10.17–11.73 s | «come» +0.00 s |
| y no pregunta de quién era | Se la acaba entera y no queda nada | `SetasMiedicas.mp4` 18.91–20.65 s | 11.73–13.47 s | «era» +0.00 s |
| otra se traga un zombi de un buen bocado | La carnívora se come un zombi de un bocado | `Plantas Carnívoras.mp4` 12.69–14.85 s | 13.47–15.63 s | «bocado» +0.00 s |
| y se queda un buen rato masticando | Sigue masticando con el brazo del zombi colgando | `Plantas Carnívoras.mp4` 15.05–17.55 s | 15.63–18.13 s | — |
| y todo se lo compras | La tienda de Dave: aparece la ventana de comprar | `tienda-dave(no-recortado).mp4` 14.33–15.47 s | 18.13–19.27 s | «se» +0.00 s |
| a un vecino loco | Dave hablando en su tienda | `tienda-dave(no-recortado).mp4` 17.05–18.22 s | 19.27–20.43 s | — |
| con una olla en la cabeza | Zoom a Dave y su olla | `tienda-dave(no-recortado).mp4` 15.68–16.93 s | 20.43–21.90 s | — |

Memes: girasol-sin-palabras.png (12.07–13.07 s)
Sonidos: whoosh.mp3 0.57 s, dun-dun-duuuunnnn.mp3 2.14 s, pop-sfx.mp3 3.94 s, wrong-answer.mp3 4.62 s, whoosh.mp3 5.67 s, pop-sfx.mp3 8.14 s, cartoon-boing.mp3 9.14 s, thud.mp3 10.56 s, bruh.mp3 13.02 s, slap-hard.mp3 15.2 s, minecraft-eat.mp3 17.24 s, money-sound-effect.mp3 18.52 s, coconut-sfx.mp3 20.88 s · música lost-woods-zelda.opus

Dudas y tomas que faltan:
- La voz añade «por la cara», «XD», «buen» y «loco» respecto al guion: manda el audio.

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 20 y 26 s (21.90 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 56)
- ✅ Cambio fuerte antes de 0,7 s (cambios medidos: [0.57, 0.63, 0.67, 0.7, 1.63, 1.67, 1.7, 1.73, 1.77, 1.8, 2.4, 2.43])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ✅ Cada acción cae en su palabra (±0,3 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- 👀 Ningún plano borroso (plano 10 (130.1))
- ✅ Sin menús ni GAME PAUSED
- ✅ Clips sin repetir (ni de los últimos 5 Shorts)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (girasol-sin-palabras.png)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.2 LUFS)
- ✅ Pico máximo -1 dBTP (-1.3 dBTP)
- ✅ Termina ≤ 0,3 s tras la última palabra (0.22 s)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «con una olla en la cabeza»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (jardin-de-noche (antes: zombi-flotador-de-cerca, animacion-nuez-sobre-zombi))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-27 17:33 UTC

### pvz-018-plantas-sin-sentido (montaje nuevo): ✅ OK, falta mirarlo

Duración 21.93 s · voz original 20.8 s, entera, sin acelerar, con pausas añadidas (segundo, duración): [(4.23, 0.3), (8.15, 0.3), (11.845, 0.3), (16.08, 0.3), (19.03, 0.3)]

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Las plantas de PvZ no tienen ningún sentido | El jardín de noche lleno de plantas | `Nivel Noche setas Parte2.mp4` 9.55–10.12 s | 0.00–0.57 s | — |
| Las plantas de PvZ no tienen ningún sentido | Girasoles moviéndose de noche | `Girasol-soles-noche.mp4` 24.00–25.13 s | 0.57–1.70 s | — |
| Las plantas de PvZ no tienen ningún sentido | Setas y calabazas de noche | `Nivel Noche setas.mp4` 17.10–18.27 s | 1.70–2.87 s | — |
| el girasol fabrica soles | Un girasol se ilumina y suelta un sol | `Girasol-soles-noche.mp4` 20.93–22.49 s | 2.87–4.43 s | «soles» +0.00 s |
| de noche por la cara | Plano abierto: es de noche y siguen saliendo soles | `Girasol-soles-noche.mp4` 35.81–37.05 s | 4.43–5.67 s | «noche» +0.00 s |
| las setas se duermen de día | Setas dormidas a pleno sol, con sus Z | `seta-solar-grano-cafe-dia.mp4` 18.20–19.57 s | 5.67–7.03 s | — |
| y las levantas con un café | Le cae un grano de café encima a la seta dormida | `seta-solar-grano-cafe-dia.mp4` 8.59–9.89 s | 7.03–8.33 s | «café» +0.00 s |
| como a tu padre XD | El café hace efecto y la seta abre los ojos | `seta-solar-grano-cafe-dia.mp4` 10.49–12.33 s | 8.33–10.17 s | «padre» +0.00 s |
| una se come una tumba entera | La comepiedras cae sobre una tumba y se la empieza a tragar | `SetasMiedicas.mp4` 17.31–18.87 s | 10.17–11.73 s | «come» +0.00 s |
| y no pregunta de quién era | Se la acaba entera y no queda nada | `SetasMiedicas.mp4` 18.91–20.65 s | 11.73–13.47 s | «era» +0.00 s |
| otra se traga un zombi de un buen bocado | La carnívora se come un zombi de un bocado | `Plantas Carnívoras.mp4` 12.69–14.85 s | 13.47–15.63 s | «bocado» +0.00 s |
| y se queda un buen rato masticando | Sigue masticando con el brazo del zombi colgando | `Plantas Carnívoras.mp4` 15.05–17.55 s | 15.63–18.13 s | — |
| y todo se lo compras | La tienda de Dave: aparece la ventana de comprar | `tienda-dave(no-recortado).mp4` 14.33–15.47 s | 18.13–19.27 s | «se» +0.00 s |
| a un vecino loco | Dave hablando en su tienda | `tienda-dave(no-recortado).mp4` 17.05–18.22 s | 19.27–20.43 s | — |
| con una olla en la cabeza | Zoom a Dave y su olla | `tienda-dave(no-recortado).mp4` 15.68–16.95 s | 20.43–21.93 s | — |

Memes: girasol-sin-palabras.png (12.07–13.07 s)
Sonidos: whoosh.mp3 0.57 s, dun-dun-duuuunnnn.mp3 2.14 s, pop-sfx.mp3 3.94 s, wrong-answer.mp3 4.62 s, whoosh.mp3 5.67 s, pop-sfx.mp3 8.14 s, cartoon-boing.mp3 9.14 s, thud.mp3 10.56 s, bruh.mp3 13.02 s, slap-hard.mp3 15.2 s, minecraft-eat.mp3 17.24 s, money-sound-effect.mp3 18.52 s, coconut-sfx.mp3 20.88 s · música lost-woods-zelda.opus

Dudas y tomas que faltan:
- La voz añade «por la cara», «XD», «buen» y «loco» respecto al guion: manda el audio.

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 20 y 26 s (21.93 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 56)
- ✅ Cambio fuerte antes de 0,7 s (cambios medidos: [0.57, 0.63, 0.67, 0.7, 1.63, 1.67, 1.7, 1.73, 1.77, 1.8, 2.4, 2.43])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ✅ Cada acción cae en su palabra (±0,3 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- 👀 Ningún plano borroso (plano 10 (130.1))
- ✅ Sin menús ni GAME PAUSED
- ✅ Clips sin repetir (ni de los últimos 5 Shorts)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (girasol-sin-palabras.png)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.2 LUFS)
- ✅ Pico máximo -1 dBTP (-1.3 dBTP)
- ✅ Termina ≤ 0,3 s tras la última palabra (0.23 s)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «con una olla en la cabeza»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (jardin-de-noche (antes: zombi-flotador-de-cerca, animacion-nuez-sobre-zombi))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-27 17:29 UTC

### pvz-018-plantas-sin-sentido (montaje nuevo): ❌ FALLO

Duración 21.93 s · voz original 20.8 s, entera, sin acelerar, con pausas añadidas (segundo, duración): [(4.23, 0.3), (8.15, 0.3), (11.845, 0.3), (16.08, 0.3), (19.03, 0.3)]

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Las plantas de PvZ no tienen ningún sentido | El jardín de noche lleno de plantas | `Nivel Noche setas Parte2.mp4` 8.70–9.93 s | 0.00–1.23 s | — |
| Las plantas de PvZ no tienen ningún sentido | Girasoles moviéndose de noche | `Girasol-soles-noche.mp4` 24.00–24.47 s | 1.23–1.70 s | — |
| Las plantas de PvZ no tienen ningún sentido | Setas y calabazas de noche | `Nivel Noche setas.mp4` 12.90–14.07 s | 1.70–2.87 s | — |
| el girasol fabrica soles | Un girasol se ilumina y suelta un sol | `Girasol-soles-noche.mp4` 20.93–22.49 s | 2.87–4.43 s | «soles» +0.00 s |
| de noche por la cara | Plano abierto: es de noche y siguen saliendo soles | `Girasol-soles-noche.mp4` 35.81–37.08 s | 4.43–5.70 s | «noche» +0.00 s |
| las setas se duermen de día | Setas dormidas a pleno sol, con sus Z | `seta-solar-grano-cafe-dia.mp4` 7.75–9.08 s | 5.70–7.03 s | — |
| y las levantas con un café | Le cae un grano de café encima a la seta dormida | `seta-solar-grano-cafe-dia.mp4` 8.59–9.89 s | 7.03–8.33 s | «café» +0.00 s |
| como a tu padre XD | El café hace efecto y la seta abre los ojos | `seta-solar-grano-cafe-dia.mp4` 10.49–12.33 s | 8.33–10.17 s | «padre» +0.00 s |
| una se come una tumba entera | La comepiedras cae sobre una tumba y se la empieza a tragar | `SetasMiedicas.mp4` 17.56–19.12 s | 10.17–11.73 s | «come» +0.00 s |
| y no pregunta de quién era | Se la acaba entera y no queda nada | `SetasMiedicas.mp4` 18.91–20.65 s | 11.73–13.47 s | «era» +0.00 s |
| otra se traga un zombi de un buen bocado | La carnívora se come un zombi de un bocado | `Plantas Carnívoras.mp4` 12.69–14.85 s | 13.47–15.63 s | «bocado» +0.00 s |
| y se queda un buen rato masticando | Sigue masticando con el brazo del zombi colgando | `Plantas Carnívoras.mp4` 15.05–17.55 s | 15.63–18.13 s | — |
| y todo se lo compras | La tienda de Dave: aparece la ventana de comprar | `tienda-dave(no-recortado).mp4` 13.89–15.03 s | 18.13–19.27 s | «compras» +0.00 s |
| a un vecino loco | Dave hablando en su tienda | `tienda-dave(no-recortado).mp4` 17.05–18.22 s | 19.27–20.43 s | — |
| con una olla en la cabeza | Zoom a Dave y su olla | `tienda-dave(no-recortado).mp4` 15.68–16.95 s | 20.43–21.93 s | — |

Memes: girasol-sin-palabras.png (12.07–13.07 s)
Sonidos: whoosh.mp3 1.23 s, dun-dun-duuuunnnn.mp3 2.14 s, pop-sfx.mp3 3.94 s, wrong-answer.mp3 4.62 s, whoosh.mp3 5.7 s, pop-sfx.mp3 8.14 s, cartoon-boing.mp3 9.14 s, thud.mp3 10.56 s, bruh.mp3 13.02 s, slap-hard.mp3 15.2 s, minecraft-eat.mp3 17.24 s, money-sound-effect.mp3 18.92 s, coconut-sfx.mp3 20.88 s · música lost-woods-zelda.opus

Dudas y tomas que faltan:
- La voz añade «por la cara», «XD», «buen» y «loco» respecto al guion: manda el audio.

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 20 y 26 s (21.93 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 57)
- ❌ Cambio fuerte antes de 0,7 s (cambios medidos: [1.23, 1.33, 1.63, 1.67, 1.7, 1.73, 1.77, 1.8, 2.87, 4.43, 4.5, 4.53])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ✅ Cada acción cae en su palabra (±0,3 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- 👀 Ningún plano borroso (plano 10 (130.1))
- ✅ Sin menús ni GAME PAUSED
- ❌ Clips sin repetir (ni de los últimos 5 Shorts) (plano 1: Nivel Noche setas Parte2.mp4 8.7-9.9 s ya salió en 013-dia-seta-miedica; plano 3: Nivel Noche setas.mp4 12.9-14.1 s ya salió en 013-dia-seta-miedica; planos 6 y 7 repiten seta-solar-grano-cafe-dia.mp4; planos 9 y 10 repiten SetasMiedicas.mp4)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (girasol-sin-palabras.png)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.2 LUFS)
- ✅ Pico máximo -1 dBTP (-1.4 dBTP)
- ✅ Termina ≤ 0,3 s tras la última palabra (0.23 s)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «con una olla en la cabeza»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (jardin-de-noche (antes: zombi-flotador-de-cerca, animacion-nuez-sobre-zombi))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-26 14:13 UTC

### pvz-017-nuez-lista (montaje nuevo): ✅ OK, falta mirarlo

Duración 19.60 s · voz original 19.88 s, entera, sin acelerar, con pausas añadidas (segundo, duración): []

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Si la nuez de PvZ fuera más lista | La nuez, sentada encima del zombi, da un bote | `animación` 0.00–1.17 s | 0.00–1.17 s | — |
| Si la nuez de PvZ fuera más lista | Primer plano: la nuez sonríe con cara de lista | `animación` 1.17–2.33 s | 1.17–2.33 s | «lista» +0.00 s |
| ahora se pasa la vida dejándose comer | El zombi se come la nuez a mordiscos y ella no hace nada | `animación` 2.33–4.33 s | 2.33–4.33 s | «comer» +0.00 s |
| y ni se queja | Primer plano: la nuez mordida parpadea sin quejarse | `animación` 4.33–5.17 s | 4.33–5.17 s | — |
| una nuez lista haría otra cosa | A otra nuez se le enciende la bombilla mientras llega un zombi | `animación` 5.17–7.33 s | 5.17–7.33 s | «lista» +0.00 s |
| espera a que el zombi abra la boca | El zombi abre la boca del todo y, en el último momento, la nuez salta a un lado | `animación` 7.33–9.90 s | 7.33–9.90 s | «boca» +0.00 s |
| el zombi muerde el aire | El zombi cierra la boca dos veces y no hay nada | `animación` 9.90–11.07 s | 9.90–11.07 s | «aire» +0.00 s |
| y se cae de cara | Pierde el equilibrio y se estampa de cara | `animación` 11.07–12.27 s | 11.07–12.27 s | «cara» +0.00 s |
| entonces la nuez vuelve | La nuez vuelve dando botes y mira al zombi tumbado | `animación` 12.27–13.53 s | 12.27–13.53 s | «vuelve» +0.00 s |
| y se le sienta encima | La nuez pega un salto enorme y cae sentada encima del zombi | `animación` 13.53–14.97 s | 13.53–14.97 s | «encima» +0.00 s |
| ni un mordisco | La nuez se da la vuelta para enseñar que está entera | `animación` 14.97–16.00 s | 14.97–16.00 s | «mordisco» +0.00 s |
| ni un guisante gastado | El lanzaguisantes, aburrido delante: no ha tenido que disparar | `animación` 16.00–17.70 s | 16.00–17.70 s | «guisante» +0.00 s |
| y encima | La nuez se acomoda sobre el zombi como en un sofá | `animación` 17.70–19.60 s | 17.70–19.60 s | «encima» +0.18 s |

Memes: girasol-pulgares-hacia-arriba.png (18.57–19.57 s)
Sonidos: cartoon-boing.mp3 0.12 s, pop-sfx.mp3 1.74 s, whoosh.mp3 2.33 s, minecraft-eat.mp3 3.98 s, whoosh.mp3 5.17 s, pop-sfx.mp3 5.72 s, whoosh.mp3 9.27 s, coconut-sfx.mp3 10.52 s, coconut-sfx.mp3 11.0 s, slip-sfx.mp3 11.4 s, thud.mp3 11.8 s, whoosh.mp3 12.27 s, pop-sfx.mp3 13.4 s, cartoon-boing.mp3 13.92 s, vine-boom.mp3 14.33 s, whoosh.mp3 16.0 s, pop-sfx.mp3 19.04 s · música mii-channel-light-music-remix.opus

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 18 y 24 s (19.60 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 31)
- ✅ Cambio fuerte antes de 0,7 s (cambios medidos: [0.53, 0.57, 0.6, 1.17, 2.27, 2.3, 2.33, 2.37, 2.4, 2.43, 4.33, 5.1])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ✅ Cada acción cae en su palabra (±0,3 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- ✅ Ningún plano borroso (mínimo 1072.4)
- ✅ Sin menús ni GAME PAUSED
- ✅ Clips sin repetir (ni de los últimos 5 Shorts)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (girasol-pulgares-hacia-arriba.png)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.1 LUFS)
- ✅ Pico máximo -1 dBTP (-1.4 dBTP)
- ✅ Termina ≤ 0,3 s tras la última palabra (0.24 s)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «ha encontrado sofá»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (animacion-nuez-sobre-zombi (antes: campo-vacio-con-dibujo, zombi-flotador-de-cerca))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-26 14:10 UTC

### pvz-017-nuez-lista (montaje nuevo): ✅ OK, falta mirarlo

Duración 19.60 s · voz original 19.88 s, entera, sin acelerar, con pausas añadidas (segundo, duración): []

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Si la nuez de PvZ fuera más lista | La nuez, sentada encima del zombi, da un bote | `animación` 0.00–1.17 s | 0.00–1.17 s | — |
| Si la nuez de PvZ fuera más lista | Primer plano: la nuez sonríe con cara de lista | `animación` 1.17–2.33 s | 1.17–2.33 s | «lista» +0.00 s |
| ahora se pasa la vida dejándose comer | El zombi se come la nuez a mordiscos y ella no hace nada | `animación` 2.33–4.33 s | 2.33–4.33 s | «comer» +0.00 s |
| y ni se queja | Primer plano: la nuez mordida parpadea sin quejarse | `animación` 4.33–5.17 s | 4.33–5.17 s | — |
| una nuez lista haría otra cosa | A otra nuez se le enciende la bombilla mientras llega un zombi | `animación` 5.17–7.33 s | 5.17–7.33 s | «lista» +0.00 s |
| espera a que el zombi abra la boca | El zombi abre la boca del todo y, en el último momento, la nuez salta a un lado | `animación` 7.33–9.90 s | 7.33–9.90 s | «boca» +0.00 s |
| el zombi muerde el aire | El zombi cierra la boca dos veces y no hay nada | `animación` 9.90–11.07 s | 9.90–11.07 s | «aire» +0.00 s |
| y se cae de cara | Pierde el equilibrio y se estampa de cara | `animación` 11.07–12.27 s | 11.07–12.27 s | «cara» +0.00 s |
| entonces la nuez vuelve | La nuez vuelve dando botes y mira al zombi tumbado | `animación` 12.27–13.53 s | 12.27–13.53 s | «vuelve» +0.00 s |
| y se le sienta encima | La nuez pega un salto enorme y cae sentada encima del zombi | `animación` 13.53–14.97 s | 13.53–14.97 s | «encima» +0.00 s |
| ni un mordisco | La nuez se da la vuelta para enseñar que está entera | `animación` 14.97–16.00 s | 14.97–16.00 s | «mordisco» +0.00 s |
| ni un guisante gastado | El lanzaguisantes, aburrido delante: no ha tenido que disparar | `animación` 16.00–17.70 s | 16.00–17.70 s | «guisante» +0.00 s |
| y encima | La nuez se acomoda sobre el zombi como en un sofá | `animación` 17.70–19.60 s | 17.70–19.60 s | «encima» +0.18 s |

Memes: girasol-pulgares-hacia-arriba.png (18.57–19.57 s)
Sonidos: cartoon-boing.mp3 0.12 s, pop-sfx.mp3 1.74 s, whoosh.mp3 2.33 s, minecraft-eat.mp3 3.96 s, whoosh.mp3 5.17 s, pop-sfx.mp3 5.72 s, whoosh.mp3 9.27 s, coconut-sfx.mp3 10.52 s, coconut-sfx.mp3 11.0 s, slip-sfx.mp3 11.4 s, thud.mp3 11.8 s, whoosh.mp3 12.27 s, pop-sfx.mp3 13.4 s, cartoon-boing.mp3 13.92 s, vine-boom.mp3 14.33 s, whoosh.mp3 16.0 s, pop-sfx.mp3 19.06 s · música mii-channel-light-music-remix.opus

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 18 y 24 s (19.60 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 31)
- ✅ Cambio fuerte antes de 0,7 s (cambios medidos: [0.53, 0.57, 1.17, 2.27, 2.3, 2.33, 2.37, 2.4, 2.43, 4.33, 4.43, 5.1])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ✅ Cada acción cae en su palabra (±0,3 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- ✅ Ningún plano borroso (mínimo 1072.4)
- ✅ Sin menús ni GAME PAUSED
- ✅ Clips sin repetir (ni de los últimos 5 Shorts)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (girasol-pulgares-hacia-arriba.png)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.1 LUFS)
- ✅ Pico máximo -1 dBTP (-1.4 dBTP)
- ✅ Termina ≤ 0,3 s tras la última palabra (0.24 s)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «ha encontrado sofá»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (animacion-nuez-sobre-zombi (antes: campo-vacio-con-dibujo, zombi-flotador-de-cerca))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-24 22:38 UTC

### pvz-015-zombis-sin-sentido (montaje nuevo): ✅ OK, falta mirarlo

Duración 22.60 s · voz original 20.8 s, entera, sin acelerar, con pausas añadidas (segundo, duración): [(5.4115, 0.038), (10.34, 0.3), (13.612, 0.3), (17.168, 0.3), (19.3313, 0.191)]

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Los zombis de PvZ no tienen ningún sentido | Zombi con flotador de patito, grande y centrado | `gameplay nivel piscina 3.mp4` 81.15–81.68 s | 0.00–0.53 s | — |
| Los zombis de PvZ no tienen ningún sentido | Dos zombis con flotador, uno encima del otro | `gameplay nivel piscina 3.mp4` 0.20–1.43 s | 0.53–1.77 s | — |
| Los zombis de PvZ no tienen ningún sentido | Zombi con cubo en la cabeza y flotador | `gameplay nivel piscina 3.mp4` 23.00–24.17 s | 1.77–2.93 s | — |
| no saben hablar | Zombis con la boca abierta, sin decir nada; aparece la carta encima | `Nivel Día Gameplay.mp4` 12.95–15.52 s | 2.93–5.50 s | — |
| con faltas | La carta de cerca, con «kasa» y «molestiaz» rodeadas en rojo | `Nivel Día Gameplay.mp4` 15.60–17.67 s | 5.50–7.57 s | — |
| están muertos | A un zombi con flotador se le cae la cabeza | `gameplay nivel piscina 3.mp4` 78.87–79.74 s | 7.57–8.43 s | «muertos» +0.00 s |
| y se traen un flotador de patito | Zombi montado en su flotador; la cámara baja hasta el patito | `gameplay nivel piscina 3.mp4` 81.75–84.02 s | 8.43–10.70 s | — |
| por si se ahogan | El zombi sin cabeza se hunde con patito y todo | `gameplay nivel piscina 3.mp4` 21.82–22.89 s | 10.70–11.77 s | «ahogan» +0.00 s |
| a uno le rompes el periódico | Al zombi del periódico se lo rompen y le sale un «?» | `gameplay nivel piscina 3.mp4` 69.73–71.23 s | 11.77–13.27 s | «rompes» +0.00 s |
| y se enfada como si le quedara algo por leer | Se le ponen los ojos rojos y sale corriendo furioso | `gameplay nivel piscina 3.mp4` 71.34–73.92 s | 13.27–16.13 s | «enfada» +0.00 s |
| vienen a comerse tu cerebro | Un zombi entra por la puerta de tu casa | `partida-perdida-alfinal.mp4` 12.20–13.72 s | 16.13–18.03 s | — |
| y se paran a merendar una nuez | Un zombi se come una nuez; zoom al mordisco | `Nivel.1-4Dia.mp4` 256.38–258.84 s | 18.03–20.50 s | «merendar» +0.00 s |
| te ganan la partida | Pantalla de derrota: The zombies ate your brains! | `partida-perdida-alfinal.mp4` 19.43–21.53 s | 20.50–22.60 s | «partida» +0.00 s |

Memes: girasol-pensativo.png (19.23–20.23 s)
Sonidos: whoosh.mp3 0.53 s, vine-boom.mp3 2.2 s, pop-sfx.mp3 4.3 s, wrong-answer.mp3 5.7 s, whoosh.mp3 7.57 s, quack-cartoon.mp3 10.04 s, slap-hard.mp3 12.24 s, thunder.mp3 13.58 s, whoosh.mp3 16.13 s, minecraft-eat.mp3 18.46 s, windows-xp-critical-error.mp3 20.99 s, FAHHHHH.mp3 21.55 s · música yoshi-island.opus

Dudas y tomas que faltan:
- No hay girasol «sin palabras» en Drive: se usa el pensativo con el «?».

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 20 y 26 s (22.60 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 49)
- ✅ Cambio fuerte antes de 0,7 s (cambios medidos: [0.53, 1.7, 1.73, 1.77, 1.8, 1.83, 2.93, 4.4, 5.5, 7.5, 7.53, 7.57])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ✅ Cada acción cae en su palabra (±0,3 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- ✅ Ningún plano borroso (mínimo 239.8)
- ✅ Sin menús ni GAME PAUSED
- ✅ Clips sin repetir (ni de los últimos 5 Shorts)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (girasol-pensativo.png)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.1 LUFS)
- ✅ Pico máximo -1 dBTP (-1.5 dBTP)
- ✅ Se corta en seco al acabar el sonido final (FAHHHHH.mp3, 1.17 s tras la última palabra)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «te ganan la partida»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (zombi-flotador-de-cerca (antes: campo-vacio-con-dibujo, campo-vacio-con-dibujo))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-24 22:32 UTC

### pvz-015-zombis-sin-sentido (montaje nuevo): ✅ OK, falta mirarlo

Duración 22.60 s · voz original 20.8 s, entera, sin acelerar, con pausas añadidas (segundo, duración): [(5.4115, 0.038), (10.34, 0.3), (13.612, 0.3), (16.884, 0.3), (19.3313, 0.191)]

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Los zombis de PvZ no tienen ningún sentido | Zombi con flotador de patito, grande y centrado | `gameplay nivel piscina 3.mp4` 81.15–81.68 s | 0.00–0.53 s | — |
| Los zombis de PvZ no tienen ningún sentido | Dos zombis con flotador, uno encima del otro | `gameplay nivel piscina 3.mp4` 0.20–1.43 s | 0.53–1.77 s | — |
| Los zombis de PvZ no tienen ningún sentido | Zombi con cubo en la cabeza y flotador | `gameplay nivel piscina 3.mp4` 23.00–24.17 s | 1.77–2.93 s | — |
| no saben hablar | Zombis con la boca abierta, sin decir nada; aparece la carta encima | `Nivel Día Gameplay.mp4` 12.95–15.52 s | 2.93–5.50 s | — |
| con faltas | La carta de cerca, con «kasa» y «molestiaz» rodeadas en rojo | `Nivel Día Gameplay.mp4` 15.60–17.67 s | 5.50–7.57 s | — |
| están muertos | A un zombi con flotador se le cae la cabeza | `gameplay nivel piscina 3.mp4` 78.87–79.74 s | 7.57–8.43 s | «muertos» +0.00 s |
| y se traen un flotador de patito | Zombi montado en su flotador; la cámara baja hasta el patito | `gameplay nivel piscina 3.mp4` 81.75–84.02 s | 8.43–10.70 s | — |
| por si se ahogan | El zombi sin cabeza se hunde con patito y todo | `gameplay nivel piscina 3.mp4` 21.82–22.89 s | 10.70–11.77 s | «ahogan» +0.00 s |
| a uno le rompes el periódico | Al zombi del periódico se lo rompen y le sale un «?» | `gameplay nivel piscina 3.mp4` 69.73–71.23 s | 11.77–13.27 s | «rompes» +0.00 s |
| y se enfada como si le quedara algo por leer | Se le ponen los ojos rojos y sale corriendo furioso | `gameplay nivel piscina 3.mp4` 71.34–73.92 s | 13.27–16.13 s | «enfada» +0.00 s |
| vienen a comerse tu cerebro | Un zombi entra por la puerta de tu casa | `partida-perdida-alfinal.mp4` 12.20–13.90 s | 16.13–17.83 s | — |
| y se paran a merendar una nuez | Un zombi se come una nuez; zoom al mordisco | `Nivel.1-4Dia.mp4` 256.18–258.84 s | 17.83–20.50 s | «merendar» +0.00 s |
| te ganan la partida | Pantalla de derrota: The zombies ate your brains! | `partida-perdida-alfinal.mp4` 19.43–21.53 s | 20.50–22.60 s | «partida» +0.00 s |

Memes: girasol-pensativo.png (19.23–20.23 s)
Sonidos: whoosh.mp3 0.53 s, vine-boom.mp3 2.2 s, pop-sfx.mp3 4.3 s, wrong-answer.mp3 5.7 s, whoosh.mp3 7.57 s, quack-cartoon.mp3 10.04 s, slap-hard.mp3 12.24 s, thunder.mp3 13.58 s, whoosh.mp3 16.13 s, minecraft-eat.mp3 18.46 s, windows-xp-critical-error.mp3 20.99 s, FAHHHHH.mp3 21.55 s · música yoshi-island.opus

Dudas y tomas que faltan:
- No hay girasol «sin palabras» en Drive: se usa el pensativo con el «?».

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 20 y 26 s (22.60 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 49)
- ✅ Cambio fuerte antes de 0,7 s (cambios medidos: [0.53, 1.7, 1.73, 1.77, 1.8, 1.83, 2.93, 4.4, 5.5, 7.5, 7.53, 7.57])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ✅ Cada acción cae en su palabra (±0,3 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- ✅ Ningún plano borroso (mínimo 234.4)
- ✅ Sin menús ni GAME PAUSED
- ✅ Clips sin repetir (ni de los últimos 5 Shorts)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (girasol-pensativo.png)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.1 LUFS)
- ✅ Pico máximo -1 dBTP (-1.5 dBTP)
- ✅ Se corta en seco al acabar el sonido final (FAHHHHH.mp3, 1.17 s tras la última palabra)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «te ganan la partida»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (zombi-flotador-de-cerca (antes: campo-vacio-con-dibujo, campo-vacio-con-dibujo))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-24 20:44 UTC

### pvz-007-lanzamaiz (montaje nuevo): ✅ OK, falta mirarlo

Duración 18.60 s · voz original 21.39 s, recortada a 18.375 s

Quitado del final de la voz: ¿Qué planta explico ahora?

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Esta planta paraliza a todos los zombis. | Lanzamaíces de cerca lanzando mantequilla | `Gameplay Techo.mp4` 14.72–15.19 s | 0.00–0.47 s | — |
| Esta planta paraliza a todos los zombis. | La mantequilla le cae en la cabeza al Gargantúa y se queda quieto | `Gameplay Nivel Final.mp4` 137.35–138.95 s | 0.47–2.07 s | «paraliza» +0.00 s |
| Es el lanzamaíz. | Un lanzamaíz señalado con flecha | `Gameplay Techo.mp4` 10.00–11.17 s | 2.07–3.23 s | — |
| Tira granos de maíz a los zombis, | Los lanzamaíces tiran granos | `Gameplay Techo.mp4` 11.22–11.85 s | 3.23–3.87 s | — |
| Tira granos de maíz a los zombis, | Un grano le da a un zombi | `GameplayNivelTecho.mp4` 13.45–14.55 s | 3.87–4.97 s | «zombis» +0.00 s |
| pero a veces se le escapa otra cosa. | Un trozo de mantequilla sale volando y la cámara lo sigue hasta el zombi del cono | `GameplayNivelTecho.mp4` 15.32–17.75 s | 4.97–7.40 s | «escapa» +0.00 s |
| Un pegote en toda la cara. | El pegote le cae en la cara a un zombi | `Gameplay Nivel Final.mp4` 115.22–116.69 s | 7.40–8.87 s | «pegote» +0.00 s |
| El zombi se queda como tú cuando te pregunta el profe. | El zombi del cono, tieso, con la mantequilla en la cabeza | `GameplayNivelTecho.mp4` 17.80–20.43 s | 8.87–11.50 s | — |
| Y mientras está pringado, ni anda ni muerde. | Zombi pringado que no se mueve del sitio | `Gameplay Nivel Final.mp4` 90.60–92.90 s | 11.50–13.80 s | — |
| Tus otras plantas aprovechan y le dan sin parar. | Al Gargantúa pringado le cae la línea de fuego del jalapeño | `Gameplay Nivel Final.mp4` 138.95–140.52 s | 13.80–15.37 s | «plantas» -0.04 s |
| Tus otras plantas aprovechan y le dan sin parar. | Los melones le dan en la cara al Dr. Zombi | `Gameplay Nivel Final.mp4` 118.05–118.95 s | 15.37–16.27 s | «parar» +0.00 s |
| ¿Tú eres de maíz o prefieres algo que explote? | Lanzamaíces de cerca | `Gameplay Techo.mp4` 15.30–16.07 s | 16.27–17.03 s | — |
| ¿Tú eres de maíz o prefieres algo que explote? | El jalapeño explota y quema toda la fila | `Gameplay Techo.mp4` 13.11–14.68 s | 17.03–18.60 s | «explote» +0.00 s |

Memes: bobesponja-tonto.jpg (11.07–11.92 s)
Sonidos: thud.mp3 0.54 s, sonido de la partida 0.54 s, pop-sfx.mp3 2.31 s, whoosh.mp3 3.87 s, minecraft-hit.mp3 4.39 s, slip-sfx.mp3 5.65 s, sonido de la partida 5.65 s, slap-hard.mp3 7.63 s, sonido de la partida 7.63 s, whoosh.mp3 13.8 s, sonido de la partida 14.25 s, minecraft-hit.mp3 15.71 s, explosion.mp3 17.87 s, sonido de la partida 17.87 s, windows-xp-critical-error.mp3 11.07 s · música nintendo-dsi-shop-theme.opus

Dudas y tomas que faltan:
- La frase «Esta planta paraliza a todos los zombis» es falsa: hay que regrabarla antes de publicar.

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 18 y 24 s (18.60 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 55)
- ✅ Cambio fuerte antes de 0,7 s (cambios medidos: [0.1, 0.13, 0.17, 0.2, 0.23, 0.27, 0.3, 0.33, 0.37, 0.4, 0.47, 0.57])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ✅ Cada acción cae en su palabra (±0,3 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- ✅ Ningún plano borroso (mínimo 603.5)
- ✅ Sin menús ni GAME PAUSED
- ✅ Clips sin repetir (ni de los últimos 5 Shorts)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (bobesponja-tonto.jpg)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.1 LUFS)
- ✅ Pico máximo -1 dBTP (-1.4 dBTP)
- ✅ Termina ≤ 0,3 s tras la última palabra (0.23 s)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «¿Tú eres de maíz o prefieres algo que explote?»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (mantequilla-volando (antes: campo-vacio-con-dibujo, campo-vacio-con-dibujo))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-24 20:15 UTC

### pvz-007-lanzamaiz (montaje nuevo): ❌ FALLO

Duración 18.60 s · voz original 21.39 s, recortada a 18.375 s

Quitado del final de la voz: ¿Qué planta explico ahora?

| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |
|---|---|---|---|---|
| Esta planta paraliza a todos los zombis. | Lanzamaíces de cerca lanzando mantequilla | `Gameplay Nivel Final.mp4` 136.42–136.89 s | 0.00–0.47 s | — |
| Esta planta paraliza a todos los zombis. | La mantequilla le cae en la cabeza al Gargantúa y se queda quieto | `Gameplay Nivel Final.mp4` 137.35–138.95 s | 0.47–2.07 s | «paraliza» +0.00 s |
| Es el lanzamaíz. | Un lanzamaíz señalado con flecha | `Gameplay Techo.mp4` 10.00–11.17 s | 2.07–3.23 s | — |
| Tira granos de maíz a los zombis, | Los lanzamaíces tiran granos | `Gameplay Nivel Final.mp4` 44.00–44.63 s | 3.23–3.87 s | — |
| Tira granos de maíz a los zombis, | Los disparos le dan en la cara al robot del Dr. Zombi | `Gameplay Nivel Final.mp4` 49.18–50.28 s | 3.87–4.97 s | «zombis» +0.00 s |
| pero a veces se le escapa otra cosa. | Un trozo de mantequilla sale volando y la cámara lo sigue hasta el zombi del cono | `GameplayNivelTecho.mp4` 15.32–17.75 s | 4.97–7.40 s | «escapa» +0.00 s |
| Un pegote en toda la cara. | El pegote le cae en la cara a un zombi | `Gameplay Nivel Final.mp4` 115.22–116.69 s | 7.40–8.87 s | «pegote» +0.00 s |
| El zombi se queda como tú cuando te pregunta el profe. | El zombi del cono, tieso, con la mantequilla en la cabeza | `GameplayNivelTecho.mp4` 17.80–20.43 s | 8.87–11.50 s | — |
| Y mientras está pringado, ni anda ni muerde. | Zombi pringado que no se mueve del sitio | `Gameplay Nivel Final.mp4` 90.60–92.90 s | 11.50–13.80 s | — |
| Tus otras plantas aprovechan y le dan sin parar. | Al Gargantúa pringado le cae la línea de fuego del jalapeño | `Gameplay Nivel Final.mp4` 138.95–140.52 s | 13.80–15.37 s | «aprovechan» -0.39 s |
| Tus otras plantas aprovechan y le dan sin parar. | Los melones le dan en la cara al Dr. Zombi | `Gameplay Nivel Final.mp4` 118.05–118.95 s | 15.37–16.27 s | «parar» +0.00 s |
| ¿Tú eres de maíz o prefieres algo que explote? | Lanzamaíces de cerca | `Gameplay Techo.mp4` 15.00–15.77 s | 16.27–17.03 s | — |
| ¿Tú eres de maíz o prefieres algo que explote? | El jalapeño explota y quema toda la fila | `Gameplay Techo.mp4` 13.11–14.68 s | 17.03–18.60 s | «explote» +0.00 s |

Memes: bobesponja-tonto.jpg (11.27–12.22 s)
Sonidos: thud.mp3 0.54 s, sonido de la partida 0.54 s, pop-sfx.mp3 2.31 s, whoosh.mp3 3.87 s, slip-sfx.mp3 5.65 s, sonido de la partida 5.65 s, slap-hard.mp3 7.63 s, sonido de la partida 7.63 s, whoosh.mp3 13.8 s, sonido de la partida 14.3 s, minecraft-hit.mp3 15.71 s, explosion.mp3 17.87 s, sonido de la partida 17.87 s, windows-xp-critical-error.mp3 11.27 s · música nintendo-dsi-shop-theme.opus

Dudas y tomas que faltan:
- La frase «Esta planta paraliza a todos los zombis» es falsa: hay que regrabarla antes de publicar.

- ✅ 1080x1920 a 30 fps
- ✅ Duración entre 18 y 24 s (18.60 s)
- ✅ La voz empieza antes de 0,3 s (0.00 s)
- ✅ Fotograma 0 con partida (ni vacío ni negro) (contraste 50)
- ✅ Cambio fuerte antes de 0,7 s (cambios medidos: [0.07, 0.1, 0.13, 0.17, 0.2, 0.23, 0.27, 0.3, 0.33, 0.37, 0.4, 0.43])
- ✅ Segundo plano antes de 2 s
- ✅ Cambio llamativo entre 3,5 y 5 s
- ❌ Cada acción cae en su palabra (±0,3 s) (plano 10 («aprovechan») -0.39 s)
- ✅ Fotogramas de cada clip mirados antes de elegirlo
- ✅ Planos ≤ 4 s (≤ 1,5 s sin acción)
- ✅ Ningún plano borroso (mínimo 603.5)
- ✅ Sin menús ni GAME PAUSED
- ✅ Clips sin repetir (ni de los últimos 5 Shorts)
- ✅ Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura
- ✅ 15 % derecho libre
- ✅ Memes: máximo 2, cortos y sin repetir (bobesponja-tonto.jpg)
- ✅ Voz sin silencios de más de 0,25 s
- ✅ Música entre 18 y 22 dB por debajo de la voz (20.0 dB)
- ✅ Volumen final ≈ -14 LUFS (-14.1 LUFS)
- ✅ Pico máximo -1 dBTP (-1.4 dBTP)
- ✅ Termina ≤ 0,3 s tras la última palabra (0.23 s)
- ✅ Sin pregunta pidiendo comentarios al final (última frase: «¿Tú eres de maíz o prefieres algo que explote?»)
- ✅ Apertura distinta a la de los dos Shorts anteriores (mantequilla-volando (antes: campo-vacio-con-dibujo, campo-vacio-con-dibujo))
- 👀 Contenido de cada plano y parecido con los dos anteriores (se revisa a ojo con inicio.png y completo.png)

BORRADOR (no publicado): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-23 00:07 UTC

### pvz-012-rapida-contra-lenta: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 23.83 s, total 23.83 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 23.83 s | ✅ | 23.83 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 23.83 s |
| El audio no está en silencio | ✅ | volumen medio -15.6 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 104/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 69 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 6 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 3.98 s |
| Solo 4 cortes en todo el Short | ✅ | 4 cortes en t=3.98, 9.12, 14.52, 19.14 s |
| Entre 2 y 3 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 2 zooms: plano 0 de 2.3 a 3.93 s hasta x1.5; plano 4 de 0.2 a 4.64 s hasta x1.5 |
| Cada plano con movimiento distinto del anterior | ✅ | 5 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 4 distintas (circulo-cierra, deslizar-izquierda, persiana, puerta-vertical) en 4 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 2 zooms y 7 desplazamientos (4 lentos; 4 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 4 cortes; sin sonido en planos [4] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 15 sonidos; separación mínima 0.88 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 15 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| Gráficos del estilo (opciones, contadores, podios...): cada uno entra con pop y su sonido | ✅ | 3 tarjetas/insignias: grafico-02-texto.png 1.5 s, grafico-03-cronometro.png 4.13 s, grafico-04-cronometro.png 9.27 s |
| 2 o 3 memes por Short | ✅ | 2 memes: calamardo-tonto.jpg 18.64-21.14 s, bobesponja-meme.jpg 22.52-23.73 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; bobesponja-meme.jpg: centro [540, 410] (0, -550), tamaño [673, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → bruh.mp3 a 18.64 s; bobesponja-meme.jpg → vine-boom.mp3 a 22.517 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 15 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -3.9 dB, pico voz -1.5 dB |

**Avisos:**
- Extensión distinta en Drive: pedido 'petacereza.png', se usa 'petacereza.webp' de pvz/recursos/recortes (sin renombrar)
- Extensión distinta en Drive: pedido 'mazorcañon.png', se usa 'mazorcañon.webp' de pvz/recursos/recortes (sin renombrar)
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=2.8 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena RAPIDA: el sonido pop-sfx.mp3 con t=1.028 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena LENTA: el sonido whoosh.mp3 con t=1.9 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido pop-sfx.mp3 con t=1.688 no coincide con ningún corte, zoom, desplazamiento o meme.
- 12 efectos descartados por quedar a menos de 0.7 s de otro: transition-sfx.mp3 a 0.10 s (entra el gráfico planta (INTRO)); whoosh.mp3 a 0.80 s (entra el gráfico planta (INTRO)); whoosh-sfx-2.mp3 a 3.98 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh.mp3 a 9.12 s (corte a plano 2 (persiana), en el instante del corte); whoosh.mp3 a 19.14 s (corte a plano 4 (circulo-cierra), en el instante del corte); transition.mp3 a 2.30 s (fin de la intro: aparece el gameplay); whoosh-wind-sfx.mp3 a 4.68 s (desplazamiento rápido a la izquierda (plano 1)); transition.mp3 a 6.28 s (desplazamiento rápido a la derecha (plano 1)); whoosh-sfx-2.mp3 a 9.82 s (desplazamiento rápido a la derecha (plano 2)); whoosh-wind-sfx.mp3 a 11.42 s (desplazamiento rápido a la izquierda (plano 2)); transition.mp3 a 13.02 s (desplazamiento rápido a la derecha (plano 2)); whoosh-sfx-2.mp3 a 19.34 s (desplazamiento rápido a la izquierda (plano 4))

- Voz: la grabada por el usuario (`voces/pvz/012-rapida-contra-lenta.mp3`), cortada por escenas; se encontró el 91% de las palabras del guion en el audio. El Short dura lo que la voz (23.83 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Una explota al instante y la otra tarda una eternidad. ¿Cuál mola más? Primera, la petacereza. La planta si pum. Los zombies ni se enteran de que existe. Segunda, el mazor cañón. Misil enorme y luego a esperar. Los zombies ya han merendado. La petacereza es el amigo que contesta al momento. El mazor cañón te deja en visto. ¿Tú con cuál te quedas? Rápida o lenta. ¿Qué planta explico ahora?»
- La voz se aceleró x1.006 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (5; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 3.98 | GANCHO | `gameplay nivel piscina 3.mp4` 43.2–47.6 s | general | quieta | zoom 2.3 | — |
| 1 | 3.98 | 5.14 | RAPIDA | `Gameplay Nivel Día 2 (distinto al otro).mp4` 87.7–93.2 s | acercamiento | paneo-izq | desplazamiento izq. 0.7; desplazamiento der. 2.3; desplazamiento izq. 3.9 | deslizar-izquierda |
| 2 | 9.12 | 5.40 | LENTA | `gameplay mazorcañon.mp4` 9.1–14.9 s | general | quieta | desplazamiento der. 0.7; desplazamiento izq. 2.3; desplazamiento der. 3.9 | persiana |
| 3 | 14.52 | 4.62 | HUMOR | `Gameplay Nivel Día 2 (distinto al otro).mp4 | Gameplay Nivel Día 2.mp4 (de 103.9 a 108.92 s)` 17.0–22.0 s | partida | partida | — | puerta-vertical |
| 4 | 19.14 | 4.69 | CIERRE | `Gameplay Nivel Día 2.mp4` 12.4–17.1 s | acercamiento | quieta | zoom 0.2; desplazamiento izq. 0.2 | circulo-cierra |

Transiciones distintas usadas: **4** (circulo-cierra, deslizar-izquierda, persiana, puerta-vertical).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 2.30 s |  |
| grafico | grafico-00-planta.png | 0.10 s | 2.30 s |  |
| grafico | grafico-01-planta.png | 0.80 s | 2.30 s |  |
| grafico | grafico-02-texto.png | 1.50 s | 2.30 s |  |
| grafico | grafico-05-chat.png | 14.52 s | 19.14 s |  |
| grafico | grafico-06-chat.png | 14.52 s | 19.14 s |  |
| grafico | grafico-07-burbuja.png | 14.92 s | 19.14 s |  |
| grafico | grafico-08-burbuja.png | 16.04 s | 19.14 s |  |
| grafico | grafico-09-burbuja.png | 16.60 s | 19.14 s |  |
| grafico | grafico-10-burbuja.png | 14.92 s | 19.14 s |  |
| grafico | grafico-11-burbuja.png | 17.58 s | 19.14 s |  |
| grafico | grafico-12-texto.png | 18.64 s | 19.14 s |  |
| meme | calamardo-tonto.jpg | 18.64 s | 21.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | bobesponja-meme.jpg | 22.52 s | 23.73 s | centro [540, 410] = (0, -550) desde el centro; tamaño [673, 519]; esquina sup. izq. [204, 151] |
| grafico | grafico-03-cronometro.png | 4.13 s | 9.12 s |  |
| grafico | grafico-04-cronometro.png | 9.27 s | 14.52 s |  |

**Sonidos (15; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | cartoon-boing.mp3 | 0.20 s | 0.20 s | 0.20 s | 0.00 s (seco) | 80.0 | hora fijada en el guion (t=0.2); coincide con entrada de intro-campo |
| INTRO | pop-sfx.mp3 | 1.50 s | 1.50 s | 1.45 s | 0.05 s (seco) | auto | entra el gráfico texto (INTRO) |
| GANCHO | dun-dun-duuuunnnn.mp3 | 2.80 s | 2.80 s | 2.10 s | 0.70 s (whoosh) | 70.0 | en la palabra «cuál» de la voz (t=2.8); NO coincide con ninguna acción |
| RAPIDA | pop-sfx.mp3 | 0.15 s | 4.13 s | 4.08 s | 0.05 s (seco) | auto | entra el gráfico cronometro (RAPIDA) |
| RAPIDA | pop-sfx.mp3 | 1.03 s | 5.01 s | 4.96 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=1.028); NO coincide con ninguna acción |
| RAPIDA | explosion.mp3 | 2.50 s | 6.48 s | 6.44 s | 0.04 s (seco) | 90.0 | con la explosión que se ve en el vídeo (t=2.5) |
| RAPIDA | transition-sfx.mp3 | 3.90 s | 7.88 s | 7.48 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 1) |
| LENTA | pop-sfx.mp3 | 0.15 s | 9.27 s | 9.22 s | 0.05 s (seco) | auto | entra el gráfico cronometro (LENTA) |
| LENTA | whoosh.mp3 | 1.90 s | 11.02 s | 10.77 s | 0.25 s (seco) | 75.0 | en la palabra «misil» de la voz (t=1.9); NO coincide con ninguna acción |
| LENTA | explosion-2.mp3 | 3.90 s | 13.02 s | 12.99 s | 0.03 s (seco) | 85.0 | con la explosión que se ve en el vídeo (t=3.9) |
| HUMOR | transition-sfx.mp3 | 0.00 s | 14.52 s | 14.12 s | 0.40 s (seco) | auto | corte a plano 3 (puerta-vertical), en el instante del corte |
| HUMOR | iphone-notificacion.mp3 | 1.52 s | 16.04 s | 16.01 s | 0.03 s (seco) | 75.0 | en la palabra «contesta» de la voz (t=1.52); coincide con entrada de grafico |
| HUMOR | bruh.mp3 | 4.12 s | 18.64 s | 18.53 s | 0.11 s (seco) | 80.0 | en la palabra «visto» de la voz (t=4.12); coincide con entrada de grafico · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | pop-sfx.mp3 | 1.69 s | 20.83 s | 20.78 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=1.688); NO coincide con ninguna acción |
| CIERRE | vine-boom.mp3 | 3.38 s | 22.52 s | 22.43 s | 0.09 s (whoosh) | 80.0 | hora fijada en el guion (t=3.377); coincide con entrada de meme · sonido meme de bobesponja-meme.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `gameplay nivel piscina 3.mp4` 43.2–47.8 s: sin pausa
- RAPIDA · `Gameplay Nivel Día 2 (distinto al otro).mp4` 87.7–93.4 s: sin pausa
- LENTA · `gameplay mazorcañon.mp4` 9.1–15.1 s: sin pausa
- HUMOR · `Gameplay Nivel Día 2 (distinto al otro).mp4` 17.0–22.2 s: sin pausa
- HUMOR (mitad derecha) · `Gameplay Nivel Día 2.mp4` 103.9–109.1 s: sin pausa
- CIERRE · `Gameplay Nivel Día 2.mp4` 12.4–17.4 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -3.9 dB · volumen medio: voz -19.0 dB, efectos -22.2 dB, música -25.0 dB.

- Escenas: 5 · duración montada: 23.8 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-23 00:01 UTC

### pvz-012-rapida-contra-lenta: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 23.83 s, total 23.83 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 23.83 s | ✅ | 23.83 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 23.83 s |
| El audio no está en silencio | ✅ | volumen medio -15.6 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 104/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 69 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 6 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 3.98 s |
| Solo 4 cortes en todo el Short | ✅ | 4 cortes en t=3.98, 9.12, 14.52, 19.14 s |
| Entre 2 y 3 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 2 zooms: plano 0 de 2.3 a 3.93 s hasta x1.5; plano 4 de 0.2 a 4.64 s hasta x1.5 |
| Cada plano con movimiento distinto del anterior | ✅ | 5 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 4 distintas (circulo-cierra, deslizar-izquierda, persiana, puerta-vertical) en 4 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 2 zooms y 7 desplazamientos (4 lentos; 4 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 4 cortes; sin sonido en planos [4] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 15 sonidos; separación mínima 0.88 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 15 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| Gráficos del estilo (opciones, contadores, podios...): cada uno entra con pop y su sonido | ✅ | 3 tarjetas/insignias: grafico-02-texto.png 1.5 s, grafico-03-cronometro.png 4.13 s, grafico-04-cronometro.png 9.27 s |
| 2 o 3 memes por Short | ✅ | 2 memes: calamardo-tonto.jpg 18.64-21.14 s, bobesponja-meme.jpg 22.52-23.73 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; bobesponja-meme.jpg: centro [540, 410] (0, -550), tamaño [673, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → bruh.mp3 a 18.64 s; bobesponja-meme.jpg → vine-boom.mp3 a 22.517 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 15 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -3.9 dB, pico voz -1.5 dB |

**Avisos:**
- Extensión distinta en Drive: pedido 'petacereza.png', se usa 'petacereza.webp' de pvz/recursos/recortes (sin renombrar)
- Extensión distinta en Drive: pedido 'mazorcañon.png', se usa 'mazorcañon.webp' de pvz/recursos/recortes (sin renombrar)
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=2.8 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena RAPIDA: el sonido pop-sfx.mp3 con t=1.028 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena LENTA: el sonido whoosh.mp3 con t=1.88 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido pop-sfx.mp3 con t=1.688 no coincide con ningún corte, zoom, desplazamiento o meme.
- 12 efectos descartados por quedar a menos de 0.7 s de otro: transition-sfx.mp3 a 0.10 s (entra el gráfico planta (INTRO)); whoosh.mp3 a 0.80 s (entra el gráfico planta (INTRO)); whoosh-sfx-2.mp3 a 3.98 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh.mp3 a 9.12 s (corte a plano 2 (persiana), en el instante del corte); whoosh.mp3 a 19.14 s (corte a plano 4 (circulo-cierra), en el instante del corte); transition.mp3 a 2.30 s (fin de la intro: aparece el gameplay); whoosh-wind-sfx.mp3 a 4.68 s (desplazamiento rápido a la izquierda (plano 1)); transition.mp3 a 6.28 s (desplazamiento rápido a la derecha (plano 1)); whoosh-sfx-2.mp3 a 9.82 s (desplazamiento rápido a la derecha (plano 2)); whoosh-wind-sfx.mp3 a 11.42 s (desplazamiento rápido a la izquierda (plano 2)); transition.mp3 a 13.02 s (desplazamiento rápido a la derecha (plano 2)); whoosh-sfx-2.mp3 a 19.34 s (desplazamiento rápido a la izquierda (plano 4))

- Voz: la grabada por el usuario (`voces/pvz/012-rapida-contra-lenta.mp3`), cortada por escenas; se encontró el 91% de las palabras del guion en el audio. El Short dura lo que la voz (23.83 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Una explota al instante y la otra tarda una eternidad. ¿Cuál mola más? Primera, la petacereza. La planta si pum. Los zombies ni se enteran de que existe. Segunda, el mazor cañón. Misil enorme y luego a esperar. Los zombies ya han merendado. La petacereza es el amigo que contesta al momento. El mazor cañón te deja en visto. ¿Tú con cuál te quedas? Rápida o lenta. ¿Qué planta explico ahora?»
- La voz se aceleró x1.006 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (5; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 3.98 | GANCHO | `gameplay nivel piscina 3.mp4` 43.2–47.6 s | general | quieta | zoom 2.3 | — |
| 1 | 3.98 | 5.14 | RAPIDA | `Gameplay Nivel Día 2 (distinto al otro).mp4` 87.7–93.2 s | acercamiento | paneo-izq | desplazamiento izq. 0.7; desplazamiento der. 2.3; desplazamiento izq. 3.9 | deslizar-izquierda |
| 2 | 9.12 | 5.40 | LENTA | `gameplay mazorcañon.mp4` 9.1–14.9 s | general | quieta | desplazamiento der. 0.7; desplazamiento izq. 2.3; desplazamiento der. 3.9 | persiana |
| 3 | 14.52 | 4.62 | HUMOR | `Gameplay Nivel Día 2 (distinto al otro).mp4 | Gameplay Nivel Día 2.mp4 (de 103.9 a 108.92 s)` 17.0–22.0 s | partida | partida | — | puerta-vertical |
| 4 | 19.14 | 4.69 | CIERRE | `Gameplay Nivel Día 2.mp4` 12.4–17.1 s | acercamiento | quieta | zoom 0.2; desplazamiento izq. 0.2 | circulo-cierra |

Transiciones distintas usadas: **4** (circulo-cierra, deslizar-izquierda, persiana, puerta-vertical).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 2.30 s |  |
| grafico | grafico-00-planta.png | 0.10 s | 2.30 s |  |
| grafico | grafico-01-planta.png | 0.80 s | 2.30 s |  |
| grafico | grafico-02-texto.png | 1.50 s | 2.30 s |  |
| grafico | grafico-05-chat.png | 14.52 s | 19.14 s |  |
| grafico | grafico-06-chat.png | 14.52 s | 19.14 s |  |
| grafico | grafico-07-burbuja.png | 14.92 s | 19.14 s |  |
| grafico | grafico-08-burbuja.png | 16.04 s | 19.14 s |  |
| grafico | grafico-09-burbuja.png | 16.60 s | 19.14 s |  |
| grafico | grafico-10-burbuja.png | 14.92 s | 19.14 s |  |
| grafico | grafico-11-burbuja.png | 17.58 s | 19.14 s |  |
| grafico | grafico-12-texto.png | 18.64 s | 19.14 s |  |
| meme | calamardo-tonto.jpg | 18.64 s | 21.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | bobesponja-meme.jpg | 22.52 s | 23.73 s | centro [540, 410] = (0, -550) desde el centro; tamaño [673, 519]; esquina sup. izq. [204, 151] |
| grafico | grafico-03-cronometro.png | 4.13 s | 9.12 s |  |
| grafico | grafico-04-cronometro.png | 9.27 s | 14.52 s |  |

**Sonidos (15; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | cartoon-boing.mp3 | 0.20 s | 0.20 s | 0.20 s | 0.00 s (seco) | 80.0 | hora fijada en el guion (t=0.2); coincide con entrada de intro-campo |
| INTRO | pop-sfx.mp3 | 1.50 s | 1.50 s | 1.45 s | 0.05 s (seco) | auto | entra el gráfico texto (INTRO) |
| GANCHO | dun-dun-duuuunnnn.mp3 | 2.80 s | 2.80 s | 2.10 s | 0.70 s (whoosh) | 70.0 | en la palabra «cuál» de la voz (t=2.8); NO coincide con ninguna acción |
| RAPIDA | pop-sfx.mp3 | 0.15 s | 4.13 s | 4.08 s | 0.05 s (seco) | auto | entra el gráfico cronometro (RAPIDA) |
| RAPIDA | pop-sfx.mp3 | 1.03 s | 5.01 s | 4.96 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=1.028); NO coincide con ninguna acción |
| RAPIDA | explosion.mp3 | 2.50 s | 6.48 s | 6.44 s | 0.04 s (seco) | 90.0 | con la explosión que se ve en el vídeo (t=2.5) |
| RAPIDA | transition-sfx.mp3 | 3.90 s | 7.88 s | 7.48 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 1) |
| LENTA | pop-sfx.mp3 | 0.15 s | 9.27 s | 9.22 s | 0.05 s (seco) | auto | entra el gráfico cronometro (LENTA) |
| LENTA | whoosh.mp3 | 1.88 s | 11.00 s | 10.75 s | 0.25 s (seco) | 75.0 | en la palabra «misil» de la voz (t=1.88); NO coincide con ninguna acción |
| LENTA | explosion-2.mp3 | 3.90 s | 13.02 s | 12.99 s | 0.03 s (seco) | 85.0 | con la explosión que se ve en el vídeo (t=3.9) |
| HUMOR | transition-sfx.mp3 | 0.00 s | 14.52 s | 14.12 s | 0.40 s (seco) | auto | corte a plano 3 (puerta-vertical), en el instante del corte |
| HUMOR | iphone-notificacion.mp3 | 1.52 s | 16.04 s | 16.01 s | 0.03 s (seco) | 75.0 | en la palabra «contesta» de la voz (t=1.52); coincide con entrada de grafico |
| HUMOR | bruh.mp3 | 4.12 s | 18.64 s | 18.53 s | 0.11 s (seco) | 80.0 | en la palabra «visto» de la voz (t=4.12); coincide con entrada de grafico · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | pop-sfx.mp3 | 1.69 s | 20.83 s | 20.78 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=1.688); NO coincide con ninguna acción |
| CIERRE | vine-boom.mp3 | 3.38 s | 22.52 s | 22.43 s | 0.09 s (whoosh) | 80.0 | hora fijada en el guion (t=3.377); coincide con entrada de meme · sonido meme de bobesponja-meme.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `gameplay nivel piscina 3.mp4` 43.2–47.8 s: sin pausa
- RAPIDA · `Gameplay Nivel Día 2 (distinto al otro).mp4` 87.7–93.4 s: sin pausa
- LENTA · `gameplay mazorcañon.mp4` 9.1–15.1 s: sin pausa
- HUMOR · `Gameplay Nivel Día 2 (distinto al otro).mp4` 17.0–22.2 s: sin pausa
- HUMOR (mitad derecha) · `Gameplay Nivel Día 2.mp4` 103.9–109.1 s: sin pausa
- CIERRE · `Gameplay Nivel Día 2.mp4` 12.4–17.4 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -3.9 dB · volumen medio: voz -19.0 dB, efectos -22.2 dB, música -25.0 dB.

- Escenas: 5 · duración montada: 23.8 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-22 23:53 UTC

### pvz-012-rapida-contra-lenta: ❌ FALLO (no se sube)

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 23.83 s, total 23.83 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 23.83 s | ✅ | 23.83 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 23.83 s |
| El audio no está en silencio | ✅ | volumen medio -15.6 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 104/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 69 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 6 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ❌ | 1 fotogramas con pausa en t=[13.5] |
| Primer corte a los 8 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 3.98 s |
| Solo 4 cortes en todo el Short | ✅ | 4 cortes en t=3.98, 9.12, 14.52, 19.14 s |
| Entre 2 y 3 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 2 zooms: plano 0 de 2.3 a 3.93 s hasta x1.5; plano 4 de 0.2 a 4.64 s hasta x1.5 |
| Cada plano con movimiento distinto del anterior | ✅ | 5 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 4 distintas (circulo-cierra, deslizar-izquierda, persiana, puerta-vertical) en 4 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 2 zooms y 7 desplazamientos (4 lentos; 4 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 4 cortes; sin sonido en planos [4] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 15 sonidos; separación mínima 0.88 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 15 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| Gráficos del estilo (opciones, contadores, podios...): cada uno entra con pop y su sonido | ✅ | 3 tarjetas/insignias: grafico-02-texto.png 1.5 s, grafico-03-cronometro.png 4.13 s, grafico-04-cronometro.png 9.27 s |
| 2 o 3 memes por Short | ✅ | 2 memes: calamardo-tonto.jpg 18.64-21.14 s, bobesponja-meme.jpg 22.52-23.73 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; bobesponja-meme.jpg: centro [540, 410] (0, -550), tamaño [673, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → bruh.mp3 a 18.64 s; bobesponja-meme.jpg → vine-boom.mp3 a 22.517 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 15 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -3.9 dB, pico voz -1.5 dB |

**Avisos:**
- Extensión distinta en Drive: pedido 'petacereza.png', se usa 'petacereza.webp' de pvz/recursos/recortes (sin renombrar)
- Extensión distinta en Drive: pedido 'mazorcañon.png', se usa 'mazorcañon.webp' de pvz/recursos/recortes (sin renombrar)
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=2.8 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena RAPIDA: el sonido pop-sfx.mp3 con t=1.028 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena LENTA: el sonido whoosh.mp3 con t=1.9 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido pop-sfx.mp3 con t=1.688 no coincide con ningún corte, zoom, desplazamiento o meme.
- 12 efectos descartados por quedar a menos de 0.7 s de otro: transition-sfx.mp3 a 0.10 s (entra el gráfico planta (INTRO)); whoosh.mp3 a 0.80 s (entra el gráfico planta (INTRO)); whoosh-sfx-2.mp3 a 3.98 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh.mp3 a 9.12 s (corte a plano 2 (persiana), en el instante del corte); whoosh.mp3 a 19.14 s (corte a plano 4 (circulo-cierra), en el instante del corte); transition.mp3 a 2.30 s (fin de la intro: aparece el gameplay); whoosh-wind-sfx.mp3 a 4.68 s (desplazamiento rápido a la izquierda (plano 1)); transition.mp3 a 6.28 s (desplazamiento rápido a la derecha (plano 1)); whoosh-sfx-2.mp3 a 9.82 s (desplazamiento rápido a la derecha (plano 2)); whoosh-wind-sfx.mp3 a 11.42 s (desplazamiento rápido a la izquierda (plano 2)); transition.mp3 a 13.02 s (desplazamiento rápido a la derecha (plano 2)); whoosh-sfx-2.mp3 a 19.34 s (desplazamiento rápido a la izquierda (plano 4))

- Voz: la grabada por el usuario (`voces/pvz/012-rapida-contra-lenta.mp3`), cortada por escenas; se encontró el 91% de las palabras del guion en el audio. El Short dura lo que la voz (23.83 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Una explota al instante y la otra tarda una eternidad. ¿Cuál mola más? Primera, la petacereza. La planta si pum. Los zombies ni se enteran de que existe. Segunda, el mazor cañón. Misil enorme y luego a esperar. Los zombies ya han merendado. La petacereza es el amigo que contesta al momento. El mazor cañón te deja en visto. ¿Tú con cuál te quedas? Rápida o lenta. ¿Qué planta explico ahora?»
- La voz se aceleró x1.006 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (5; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 3.98 | GANCHO | `gameplay nivel piscina 3.mp4` 43.2–47.6 s | general | quieta | zoom 2.3 | — |
| 1 | 3.98 | 5.14 | RAPIDA | `Gameplay Nivel Día 2 (distinto al otro).mp4` 87.7–93.2 s | acercamiento | paneo-izq | desplazamiento izq. 0.7; desplazamiento der. 2.3; desplazamiento izq. 3.9 | deslizar-izquierda |
| 2 | 9.12 | 5.40 | LENTA | `gameplay mazorcañon.mp4` 9.1–14.9 s | general | quieta | desplazamiento der. 0.7; desplazamiento izq. 2.3; desplazamiento der. 3.9 | persiana |
| 3 | 14.52 | 4.62 | HUMOR | `Gameplay Nivel Día 2 (distinto al otro).mp4 | Gameplay Nivel Día 2.mp4 (de 103.9 a 108.92 s)` 17.0–22.0 s | partida | partida | — | puerta-vertical |
| 4 | 19.14 | 4.69 | CIERRE | `Gameplay Nivel Día 2.mp4` 12.4–17.1 s | acercamiento | quieta | zoom 0.2; desplazamiento izq. 0.2 | circulo-cierra |

Transiciones distintas usadas: **4** (circulo-cierra, deslizar-izquierda, persiana, puerta-vertical).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 2.30 s |  |
| grafico | grafico-00-planta.png | 0.10 s | 2.30 s |  |
| grafico | grafico-01-planta.png | 0.80 s | 2.30 s |  |
| grafico | grafico-02-texto.png | 1.50 s | 2.30 s |  |
| grafico | grafico-05-chat.png | 14.52 s | 19.14 s |  |
| grafico | grafico-06-chat.png | 14.52 s | 19.14 s |  |
| grafico | grafico-07-burbuja.png | 14.92 s | 19.14 s |  |
| grafico | grafico-08-burbuja.png | 16.04 s | 19.14 s |  |
| grafico | grafico-09-burbuja.png | 16.60 s | 19.14 s |  |
| grafico | grafico-10-burbuja.png | 14.92 s | 19.14 s |  |
| grafico | grafico-11-burbuja.png | 17.58 s | 19.14 s |  |
| grafico | grafico-12-texto.png | 18.64 s | 19.14 s |  |
| meme | calamardo-tonto.jpg | 18.64 s | 21.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | bobesponja-meme.jpg | 22.52 s | 23.73 s | centro [540, 410] = (0, -550) desde el centro; tamaño [673, 519]; esquina sup. izq. [204, 151] |
| grafico | grafico-03-cronometro.png | 4.13 s | 9.12 s |  |
| grafico | grafico-04-cronometro.png | 9.27 s | 14.52 s |  |

**Sonidos (15; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | cartoon-boing.mp3 | 0.20 s | 0.20 s | 0.20 s | 0.00 s (seco) | 80.0 | hora fijada en el guion (t=0.2); coincide con entrada de intro-campo |
| INTRO | pop-sfx.mp3 | 1.50 s | 1.50 s | 1.45 s | 0.05 s (seco) | auto | entra el gráfico texto (INTRO) |
| GANCHO | dun-dun-duuuunnnn.mp3 | 2.80 s | 2.80 s | 2.10 s | 0.70 s (whoosh) | 70.0 | en la palabra «cuál» de la voz (t=2.8); NO coincide con ninguna acción |
| RAPIDA | pop-sfx.mp3 | 0.15 s | 4.13 s | 4.08 s | 0.05 s (seco) | auto | entra el gráfico cronometro (RAPIDA) |
| RAPIDA | pop-sfx.mp3 | 1.03 s | 5.01 s | 4.96 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=1.028); NO coincide con ninguna acción |
| RAPIDA | explosion.mp3 | 2.50 s | 6.48 s | 6.44 s | 0.04 s (seco) | 90.0 | con la explosión que se ve en el vídeo (t=2.5) |
| RAPIDA | transition-sfx.mp3 | 3.90 s | 7.88 s | 7.48 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 1) |
| LENTA | pop-sfx.mp3 | 0.15 s | 9.27 s | 9.22 s | 0.05 s (seco) | auto | entra el gráfico cronometro (LENTA) |
| LENTA | whoosh.mp3 | 1.90 s | 11.02 s | 10.77 s | 0.25 s (seco) | 75.0 | en la palabra «misil» de la voz (t=1.9); NO coincide con ninguna acción |
| LENTA | explosion-2.mp3 | 3.90 s | 13.02 s | 12.99 s | 0.03 s (seco) | 85.0 | con la explosión que se ve en el vídeo (t=3.9) |
| HUMOR | transition-sfx.mp3 | 0.00 s | 14.52 s | 14.12 s | 0.40 s (seco) | auto | corte a plano 3 (puerta-vertical), en el instante del corte |
| HUMOR | iphone-notificacion.mp3 | 1.52 s | 16.04 s | 16.01 s | 0.03 s (seco) | 75.0 | en la palabra «contesta» de la voz (t=1.52); coincide con entrada de grafico |
| HUMOR | bruh.mp3 | 4.12 s | 18.64 s | 18.53 s | 0.11 s (seco) | 80.0 | en la palabra «visto» de la voz (t=4.12); coincide con entrada de grafico · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | pop-sfx.mp3 | 1.69 s | 20.83 s | 20.78 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=1.688); NO coincide con ninguna acción |
| CIERRE | vine-boom.mp3 | 3.38 s | 22.52 s | 22.43 s | 0.09 s (whoosh) | 80.0 | hora fijada en el guion (t=3.377); coincide con entrada de meme · sonido meme de bobesponja-meme.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `gameplay nivel piscina 3.mp4` 43.2–47.8 s: sin pausa
- RAPIDA · `Gameplay Nivel Día 2 (distinto al otro).mp4` 87.7–93.4 s: sin pausa
- LENTA · `gameplay mazorcañon.mp4` 9.1–15.1 s: sin pausa
- HUMOR · `Gameplay Nivel Día 2 (distinto al otro).mp4` 17.0–22.2 s: sin pausa
- HUMOR (mitad derecha) · `Gameplay Nivel Día 2.mp4` 103.9–109.1 s: sin pausa
- CIERRE · `Gameplay Nivel Día 2.mp4` 12.4–17.4 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -3.9 dB · volumen medio: voz -19.0 dB, efectos -22.2 dB, música -25.0 dB.

- Escenas: 5 · duración montada: 23.8 s · voz: usuario

No se sube al Release porque falló la calidad.


#### 2026-12-19 10:35 UTC

### pvz-010-error-girasol: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 21.83 s, total 21.83 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 21.83 s | ✅ | 21.83 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 21.83 s |
| El audio no está en silencio | ✅ | volumen medio -15.3 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 67 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 7.18 s |
| Solo 5 cortes en todo el Short | ✅ | 5 cortes en t=7.18, 8.98, 12.96, 16.74, 19.285 s |
| Entre 2 y 4 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 4 zooms: plano 0 de 3 a 7.13 s hasta x1.5; plano 2 de 0.2 a 3.93 s hasta x1.5; plano 4 de 0.15 a 2.5 s hasta x2; plano 5 de 0.15 a 2.5 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 6 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 5 distintas (barrido, circulo, deslizar-izquierda, disolver, zoom) en 5 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 4 zooms y 4 desplazamientos (2 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 5 cortes; sin sonido en planos [4] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 14 sonidos; separación mínima 0.22 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 14 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| Gráficos del estilo (opciones, contadores, podios...): cada uno entra con pop y su sonido | ⚠️ | 4 tarjetas/insignias: grafico-00-planta.png 0.1 s, grafico-01-marca.png 0.7 s, grafico-02-marca.png 3 s, grafico-03-marca.png 12.96 s |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 12.18-14.68 s, calamardo-gigachad.jpg 17.98-20.48 s, dave-sin-trabajo.jpg 15.08-17.58 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; dave-sin-trabajo.jpg: centro [540, 410] (0, -550), tamaño [756, 516] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-loco.jpg → what-the-hell-meme.mp3 a 12.18 s; dave-sin-trabajo.jpg → bruh.mp3 a 15.08 s; calamardo-gigachad.jpg → oh-my-gooood.mp3 a 17.98 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 14 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ⚠️ | pico efectos 0.0 dB, pico voz -1.5 dB |

**Avisos:**
- Escena GANCHO: el sonido vine-boom.mp3 con t=3.98 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena SOLUCION: el sonido money-sound-effect.mp3 con t=3.18 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido pop-sfx.mp3 con t=3.58 no coincide con ningún corte, zoom, desplazamiento o meme.
- 9 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (entra el gráfico planta (INTRO)); pop-sfx.mp3 a 0.70 s (entra el gráfico marca (INTRO)); transition.mp3 a 12.96 s (corte a plano 3 (circulo), en el instante del corte); whoosh-sfx-2.mp3 a 16.74 s (corte a plano 4 (deslizar-izquierda), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 7.88 s (desplazamiento rápido a la izquierda (plano 1)); whoosh-wind-sfx.mp3 a 9.18 s (desplazamiento rápido a la izquierda (plano 2)); transition-sfx.mp3 a 13.66 s (desplazamiento rápido a la derecha (plano 3)); whoosh.mp3 a 15.26 s (desplazamiento rápido a la izquierda (plano 3))

- Voz: la grabada por el usuario (`voces/pvz/010-error-girasol.mp3`), cortada por escenas; se encontró el 98% de las palabras del guion en el audio. El Short dura lo que la voz (21.83 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Si haces esto así, es que eres subnormal. Así pierdes la partida sin darte cuenta, pones los girasoles justo delante. Los zombies llegan y se los comen los primeros, es como dejar la cartera en la puerta de casa. Alguien se la lleva seguro, arreglalo así, girasoles al fondo y delante, las plantas que atacan, así te sobran soles. ¿Tú cometías este error? ¿Qué planta explicó ahora?»
- La voz se aceleró x1.016 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (6; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 7.18 | GANCHO | `Gameplay Nivel Día 2 (distinto al otro).mp4` 1.0–8.6 s | acercamiento | quieta | zoom 3 | — |
| 1 | 7.18 | 1.80 | ERROR | `GameplayNivelTecho.mp4` 4.7–6.9 s | general | paneo-izq | desplazamiento izq. 0.7 | disolver |
| 2 | 8.98 | 3.98 | HUMOR | `gameplay nivel piscina 3.mp4` 30.0–34.4 s | lateral | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 3 | 12.96 | 3.78 | SOLUCION | `Gameplay Techo.mp4` 1.0–5.2 s | acercamiento | paneo | desplazamiento der. 0.7; desplazamiento izq. 2.3 | circulo |
| 4 | 16.74 | 2.54 | CIERRE | `Gameplay Nivel Día 2.mp4` 26.0–28.9 s | lateral | quieta | zoom 0.15 | deslizar-izquierda |
| 5 | 19.29 | 2.54 | CIERRE | `Gameplay Nivel Día 2.mp4` 28.5–31.1 s | acercamiento | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **5** (barrido, circulo, deslizar-izquierda, disolver, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| grafico | grafico-00-planta.png | 0.10 s | 3.00 s |  |
| grafico | grafico-01-marca.png | 0.70 s | 3.00 s |  |
| grafico | grafico-02-marca.png | 3.00 s | 8.98 s |  |
| grafico | grafico-03-marca.png | 12.96 s | 16.74 s |  |
| meme | calamardo-loco.jpg | 12.18 s | 14.68 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | calamardo-gigachad.jpg | 17.98 s | 20.48 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | dave-sin-trabajo.jpg | 15.08 s | 17.58 s | centro [540, 410] = (0, -550) desde el centro; tamaño [756, 516]; esquina sup. izq. [162, 152] |

**Sonidos (14; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | wrong-answer.mp3 | 0.30 s | 0.30 s | 0.00 s | 0.50 s (whoosh) | 80.0 | hora fijada en el guion (t=0.3); coincide con entrada de intro-campo |
| GANCHO | pop-sfx.mp3 | 3.00 s | 3.00 s | 2.95 s | 0.05 s (seco) | auto | entra el gráfico marca (GANCHO) |
| GANCHO | vine-boom.mp3 | 3.98 s | 3.98 s | 3.46 s | 0.52 s (whoosh) | 85.0 | en la palabra «cuenta» de la voz (t=3.98); NO coincide con ninguna acción |
| ERROR | transition-sfx.mp3 | 2.68 s | 7.18 s | 6.78 s | 0.40 s (seco) | auto | corte a plano 1 (disolver), en el instante del corte |
| ERROR | minecraft-eat.mp3 | 3.42 s | 7.92 s | 7.22 s | 0.70 s (whoosh) | 80.0 | en la palabra «comen» de la voz (t=3.42); coincide con desplazamiento |
| HUMOR | whoosh-sfx-2.mp3 | 0.00 s | 8.98 s | 8.97 s | 0.01 s (seco) | auto | corte a plano 2 (barrido), en el instante del corte |
| HUMOR | what-the-hell-meme.mp3 | 3.20 s | 12.18 s | 12.03 s | 0.15 s (whoosh) | 80.0 | en la palabra «lleva» de la voz (t=3.2); coincide con entrada de meme · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.15 s saltado) y +6 dB |
| SOLUCION | pop-sfx.mp3 | 0.00 s | 12.96 s | 12.91 s | 0.05 s (seco) | auto | entra el gráfico marca (SOLUCION) |
| extra | bruh.mp3 | 15.08 s | 15.08 s | 14.97 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme dave-sin-trabajo.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| SOLUCION | money-sound-effect.mp3 | 3.18 s | 16.14 s | 15.44 s | 0.70 s (whoosh) | 80.0 | en la palabra «atacan» de la voz (t=3.18); NO coincide con ninguna acción |
| CIERRE | vine-boom.mp3 | 1.02 s | 17.76 s | 17.24 s | 0.52 s (whoosh) | 85.0 | hora fijada en el guion (t=1.018); coincide con entrada de meme |
| CIERRE | oh-my-gooood.mp3 | 1.24 s | 17.98 s | 17.97 s | 0.01 s (whoosh) | auto | sonido meme: empieza justo cuando aparece el meme calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| CIERRE | whoosh-wind-sfx.mp3 | 2.54 s | 19.29 s | 19.18 s | 0.11 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| CIERRE | pop-sfx.mp3 | 3.58 s | 20.32 s | 20.27 s | 0.05 s (seco) | 80.0 | en la palabra «explico» de la voz (t=3.58); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día 2 (distinto al otro).mp4` 0.0–5.1 s: pausa detectada en t=[0.0]; tramo cambiado a 1-6 s (sin comprobar que se vea la planta)
- ERROR · `GameplayNivelTecho.mp4` 2.0–7.1 s: sin pausa
- HUMOR · `gameplay nivel piscina 3.mp4` 30.0–34.6 s: sin pausa
- SOLUCION · `Gameplay Techo.mp4` 1.0–5.4 s: sin pausa
- CIERRE · `Gameplay Nivel Día 2.mp4` 26.0–31.4 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz 0.0 dB · volumen medio: voz -18.9 dB, efectos -18.3 dB, música -24.6 dB.

- Escenas: 5 · duración montada: 21.8 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-19 10:13 UTC

### pvz-009-adivina-jalapeno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 22.87 s, total 22.87 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 22.87 s | ✅ | 22.87 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 22.87 s |
| El audio no está en silencio | ✅ | volumen medio -15.8 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 104/255 |
| Sin fotograma negro al final | ✅ | luminosidad 64/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 66 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 5.16 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=5.16, 6.96, 9.288, 11.8, 14.071, 16.94, 19.905 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 4 zooms: plano 0 de 3 a 5.11 s hasta x1.5; plano 3 de 0.2 a 2.46 s hasta x1.5; plano 6 de 0.15 a 2.92 s hasta x2; plano 7 de 0.15 a 2.92 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 4 zooms y 5 desplazamientos (2 lentos; 3 a la izquierda, 2 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [4] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 16 sonidos; separación mínima 0.05 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 16 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| Gráficos del estilo (opciones, contadores, podios...): cada uno entra con pop y su sonido | ⚠️ | 4 tarjetas/insignias: grafico-00-silueta.png 0.1 s, grafico-01-contador.png 3.02 s, grafico-02-contador.png 6.96 s, grafico-03-contador.png 11.8 s |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 6.7-9.2 s, calamardo-gigachad.jpg 18.13-20.63 s, gato-sentado-mesa.jpg 11.21-13.71 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; gato-sentado-mesa.jpg: centro [540, 410] (0, -550), tamaño [422, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → bruh.mp3 a 6.7 s; gato-sentado-mesa.jpg → bruh.mp3 a 11.21 s; calamardo-gigachad.jpg → vine-boom.mp3 a 18.126 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 16 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -1.6 dB, pico voz -1.5 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=2.54 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena RESPUESTA: el sonido pop-sfx.mp3 con t=4.44 no coincide con ningún corte, zoom, desplazamiento o meme.
- 11 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (entra el gráfico silueta (INTRO)); pop-sfx.mp3 a 3.02 s (entra el gráfico contador (PISTA 1)); pop-sfx.mp3 a 6.96 s (entra el gráfico contador (PISTA 2)); pop-sfx.mp3 a 11.80 s (entra el gráfico contador (PISTA 3)); whoosh-sfx-2.mp3 a 6.96 s (corte a plano 2 (pixelar), en el instante del corte); whoosh.mp3 a 11.80 s (corte a plano 4 (deslizar-derecha), en el instante del corte); transition-sfx.mp3 a 16.94 s (corte a plano 6 (deslizar-izquierda), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh-wind-sfx.mp3 a 7.66 s (desplazamiento rápido a la derecha (plano 2)); transition-sfx.mp3 a 9.49 s (desplazamiento rápido a la izquierda (plano 3)); whoosh-sfx-2.mp3 a 12.50 s (desplazamiento rápido a la izquierda (plano 4))

- Voz: la grabada por el usuario (`voces/pvz/009-adivina-jalapeno.mp3`), cortada por escenas; se encontró el 89% de las palabras del guion en el audio. El Short dura lo que la voz (22.87 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «adivinas que plantas hoy si fallas te falta cerebro pista 1 me comparan con una pizza picante y no no llevo piña pista 2 llego me hinchó y quemó una fila entera de zombies todos a la barbacoa pista 3 soy rojo pico muchísimo y parezco un pimiento muy enfadado ya lo sabes el javapeño si no lo sabías eres puro retrasado qué planta adivino ahora»
- La voz se aceleró x1.041 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 5.16 | GANCHO | `Gameplay Nivel Piscina2.mp4` 1.0–6.6 s | acercamiento | quieta | zoom 3 | — |
| 1 | 5.16 | 1.80 | PISTA 1 | `Gameplay Techo.mp4` 12.1–14.3 s | general | paneo-izq | desplazamiento izq. 0.7 | barrido |
| 2 | 6.96 | 2.33 | PISTA 2 | `Gameplay Nivel Final.mp4` 96.5–99.2 s | lateral | quieta | desplazamiento der. 0.7 | pixelar |
| 3 | 9.29 | 2.51 | PISTA 2 | `Gameplay Nivel Final.mp4` 98.8–101.7 s | acercamiento | paneo | zoom 0.2; desplazamiento izq. 0.2 | circulo |
| 4 | 11.80 | 2.27 | PISTA 3 | `Gameplay Nivel Piscina.mp4` 10.5–13.2 s | general | quieta | desplazamiento izq. 0.7 | deslizar-derecha |
| 5 | 14.07 | 2.87 | PISTA 3 | `Gameplay Nivel Piscina.mp4` 12.8–16.0 s | lateral | paneo-izq | desplazamiento der. 0.7 | disolver |
| 6 | 16.94 | 2.96 | RESPUESTA | `Gameplay Jalapeño 2.mp4` 13.3–16.7 s | acercamiento | quieta | zoom 0.15 | deslizar-izquierda |
| 7 | 19.91 | 2.96 | RESPUESTA | `Gameplay Jalapeño 2.mp4` 16.3–19.2 s | lateral | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| grafico | grafico-00-silueta.png | 0.10 s | 3.00 s |  |
| grafico | grafico-01-contador.png | 3.02 s | 6.96 s |  |
| grafico | grafico-02-contador.png | 6.96 s | 11.80 s |  |
| grafico | grafico-03-contador.png | 11.80 s | 16.94 s |  |
| meme | calamardo-tonto.jpg | 6.70 s | 9.20 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 18.13 s | 20.63 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | gato-sentado-mesa.jpg | 11.21 s | 13.71 s | centro [540, 410] = (0, -550) desde el centro; tamaño [422, 519]; esquina sup. izq. [329, 151] |

**Sonidos (16; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | cartoon-boing.mp3 | 0.15 s | 0.15 s | 0.15 s | 0.00 s (seco) | 80.0 | hora fijada en el guion (t=0.151); coincide con entrada de intro-campo |
| GANCHO | dun-dun-duuuunnnn.mp3 | 2.54 s | 2.54 s | 1.84 s | 0.70 s (whoosh) | 70.0 | en la palabra «cerebro» de la voz (t=2.54); NO coincide con ninguna acción |
| PISTA 1 | transition-sfx.mp3 | 2.14 s | 5.16 s | 4.76 s | 0.40 s (seco) | auto | corte a plano 1 (barrido), en el instante del corte |
| PISTA 1 | whoosh.mp3 | 2.84 s | 5.86 s | 5.61 s | 0.25 s (seco) | auto | desplazamiento rápido a la izquierda (plano 1) |
| PISTA 1 | bruh.mp3 | 3.68 s | 6.70 s | 6.59 s | 0.11 s (seco) | 80.0 | en la palabra «piña» de la voz (t=3.68); coincide con corte · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| PISTA 2 | pop-sfx.mp3 | 0.48 s | 7.44 s | 7.39 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=0.484); coincide con desplazamiento |
| PISTA 2 | transition.mp3 | 2.33 s | 9.29 s | 9.00 s | 0.29 s (seco) | auto | corte a plano 3 (circulo), en el instante del corte |
| extra | bruh.mp3 | 11.21 s | 11.21 s | 11.10 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme gato-sentado-mesa.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| PISTA 2 | explosion.mp3 | 4.30 s | 11.26 s | 11.22 s | 0.04 s (seco) | 85.0 | con la explosión que se ve en el vídeo (t=4.3) |
| PISTA 3 | pop-sfx.mp3 | 0.51 s | 12.31 s | 12.26 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=0.514); coincide con desplazamiento |
| PISTA 3 | whoosh-wind-sfx.mp3 | 2.27 s | 14.07 s | 13.96 s | 0.11 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| PISTA 3 | transition.mp3 | 2.97 s | 14.77 s | 14.48 s | 0.29 s (seco) | auto | desplazamiento rápido a la derecha (plano 5) |
| PISTA 3 | whoosh.mp3 | 4.94 s | 16.74 s | 16.49 s | 0.25 s (seco) | 75.0 | en la palabra «sabes» de la voz (t=4.94); coincide con corte |
| RESPUESTA | vine-boom.mp3 | 1.19 s | 18.13 s | 18.04 s | 0.09 s (whoosh) | 85.0 | hora fijada en el guion (t=1.186); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |
| RESPUESTA | whoosh.mp3 | 2.96 s | 19.91 s | 19.66 s | 0.25 s (seco) | auto | corte a plano 7 (zoom), en el instante del corte |
| RESPUESTA | pop-sfx.mp3 | 4.44 s | 21.38 s | 21.33 s | 0.05 s (seco) | 80.0 | en la palabra «adivino» de la voz (t=4.44); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Piscina2.mp4` 1.0–4.6 s: sin pausa
- PISTA 1 · `Gameplay Techo.mp4` 10.0–14.5 s: sin pausa
- PISTA 2 · `Gameplay Nivel Final.mp4` 96.5–101.9 s: sin pausa
- PISTA 3 · `Gameplay Nivel Piscina.mp4` 10.5–16.2 s: sin pausa
- RESPUESTA · `Gameplay Jalapeño 2.mp4` 13.3–19.5 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -1.6 dB · volumen medio: voz -18.9 dB, efectos -21.2 dB, música -24.2 dB.

- Escenas: 5 · duración montada: 22.9 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-19 10:00 UTC

### pvz-011-ranking-vagas: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 21.93 s, total 21.93 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 21.91 s | ✅ | 21.93 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 21.93 s |
| El audio no está en silencio | ✅ | volumen medio -15.6 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 104/255 |
| Sin fotograma negro al final | ✅ | luminosidad 141/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 66 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 2.76 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=2.76, 5.39, 8.02, 10.588, 12.88, 15.302, 18.18 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 1.11 a 2.71 s hasta x1.5; plano 1 de 0.15 a 2.58 s hasta x2; plano 3 de 0.15 a 2.52 s hasta x2; plano 6 de 0.2 a 2.83 s hasta x1.5; plano 7 de 0.15 a 3.68 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (circulo, deslizar-abajo, deslizar-izquierda, disolver, radial, suave-derecha, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 2 a la izquierda, 2 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [2, 7] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 13 sonidos; separación mínima 0.44 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 13 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| Gráficos del estilo (opciones, contadores, podios...): cada uno entra con pop y su sonido | ⚠️ | 4 tarjetas/insignias: grafico-00-tarjeta.png 0.2 s, grafico-01-tarjeta.png 0.8 s, grafico-02-tarjeta.png 1.4 s, grafico-04-podio.png 8.02 s |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 13.64-16.14 s, calamardo-gigachad.jpg 17.8-20.3 s, dinero-rico-ok.jpg 10.74-13.24 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; dinero-rico-ok.jpg: centro [540, 410] (0, -550), tamaño [520, 520] |
| Cada meme dispara su sonido en el mismo instante | ✅ | dinero-rico-ok.jpg → bruh.mp3 a 10.74 s; calamardo-tonto.jpg → oh-my-gooood.mp3 a 13.64 s; calamardo-gigachad.jpg → vine-boom.mp3 a 17.8 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a la altura que pide el estilo del Short | ✅ | subtítulos centrados en y=1730 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 13 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -2.9 dB, pico voz -1.5 dB |

**Avisos:**
- Extensión distinta en Drive: pedido 'mazorcañon.png', se usa 'mazorcañon.webp' de pvz/recursos/recortes (sin renombrar)
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=2.024 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena PUESTO 2: el sonido bruh.mp3 con t=4.36 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena PUESTO 1: el sonido whoosh.mp3 con t=0.318 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=1.9 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido pop-sfx.mp3 con t=3.171 no coincide con ningún corte, zoom, desplazamiento o meme.
- 20 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.20 s (entra el gráfico tarjeta (INTRO)); pop-sfx.mp3 a 0.80 s (entra el gráfico tarjeta (INTRO)); pop-sfx.mp3 a 1.40 s (entra el gráfico tarjeta (INTRO)); transition-sfx.mp3 a 2.80 s (entra el gráfico podio (PUESTO 3)); whoosh-sfx-2.mp3 a 2.80 s (entra el gráfico barra (PUESTO 3)); pop-sfx.mp3 a 8.02 s (entra el gráfico podio (PUESTO 2)); whoosh-wind-sfx.mp3 a 8.02 s (entra el gráfico barra (PUESTO 2)); whoosh.mp3 a 12.88 s (entra el gráfico podio (PUESTO 1)); transition.mp3 a 12.88 s (entra el gráfico barra (PUESTO 1)); transition-sfx.mp3 a 2.76 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh.mp3 a 5.39 s (corte a plano 2 (circulo), en el instante del corte); whoosh-wind-sfx.mp3 a 8.02 s (corte a plano 3 (zoom), en el instante del corte)

- Voz: la grabada por el usuario (`voces/pvz/011-ranking-vagas.mp3`), cortada por escenas; se encontró el 92% de las palabras del guion en el audio. El Short dura lo que la voz (21.91 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Rankin de plantas de la más vaga, la más chambeadora. Tres, el mazor cañón. Dispara un misil enorme, pero tarda tanto en recargar que se echa la siesta. Dos, la seta miedica. Si ve un zombi, se esconde. Como tú cuando toca fregar. Uno, el lanza guisantes. Rabaja sin descanso, sin sueldo y sin quejarse. ¿Qué crack? ¿Estás de acuerdo con mi ranking? Dime tu favorita.»
- La voz se aceleró x1.047 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 2.76 | GANCHO | `Gameplay Nivel Día 2.mp4` 1.0–4.2 s | acercamiento | quieta | zoom 1.11 | — |
| 1 | 2.76 | 2.63 | PUESTO 3 | `gameplay mazorcañon.mp4` 2.0–5.0 s | lateral | quieta | zoom 0.15 | deslizar-izquierda |
| 2 | 5.39 | 2.63 | PUESTO 3 | `gameplay mazorcañon.mp4` 4.6–7.7 s | acercamiento | paneo | desplazamiento der. 0.7 | circulo |
| 3 | 8.02 | 2.57 | PUESTO 2 | `SetasMiedicas.mp4` 26.0–29.0 s | lateral | quieta | zoom 0.15 | zoom |
| 4 | 10.59 | 2.29 | PUESTO 2 | `SetasMiedicas.mp4` 28.6–31.3 s | general | paneo-izq | desplazamiento izq. 0.7 | disolver |
| 5 | 12.88 | 2.42 | PUESTO 1 | `Gameplay Nivel Día.mp4` 18.0–20.8 s | lateral | quieta | desplazamiento der. 0.7 | radial |
| 6 | 15.30 | 2.88 | PUESTO 1 | `Gameplay Nivel Día.mp4` 20.4–23.7 s | acercamiento | paneo | zoom 0.2; desplazamiento izq. 0.2 | deslizar-abajo |
| 7 | 18.18 | 3.73 | CIERRE | `Gameplay Nivel Piscina3.mp4` 1.0–4.7 s | lateral | quieta | zoom 0.15 | suave-derecha |

Transiciones distintas usadas: **7** (circulo, deslizar-abajo, deslizar-izquierda, disolver, radial, suave-derecha, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 2.80 s |  |
| grafico | grafico-00-tarjeta.png | 0.20 s | 2.80 s |  |
| grafico | grafico-01-tarjeta.png | 0.80 s | 2.80 s |  |
| grafico | grafico-02-tarjeta.png | 1.40 s | 2.80 s |  |
| grafico | grafico-03-podio.png | 2.80 s | 8.02 s |  |
| grafico | grafico-04-podio.png | 8.02 s | 12.88 s |  |
| grafico | grafico-05-podio.png | 12.88 s | 18.18 s |  |
| grafico | grafico-06-barra.png | 2.80 s | 21.87 s |  |
| grafico | grafico-07-barra.png | 2.80 s | 21.87 s |  |
| grafico | grafico-08-barra.png | 8.02 s | 21.87 s |  |
| grafico | grafico-09-barra.png | 12.88 s | 21.87 s |  |
| meme | calamardo-tonto.jpg | 13.64 s | 16.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 17.80 s | 20.30 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | dinero-rico-ok.jpg | 10.74 s | 13.24 s | centro [540, 410] = (0, -550) desde el centro; tamaño [520, 520]; esquina sup. izq. [280, 150] |

**Sonidos (13; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | transition-sfx.mp3 | 0.18 s | 0.18 s | 0.00 s | 0.40 s (seco) | 75.0 | hora fijada en el guion (t=0.184); coincide con entrada de intro-campo |
| GANCHO | dun-dun-duuuunnnn.mp3 | 2.02 s | 2.02 s | 1.32 s | 0.70 s (whoosh) | 70.0 | hora fijada en el guion (t=2.024); NO coincide con ninguna acción |
| PUESTO 3 | whoosh.mp3 | 0.32 s | 3.08 s | 2.83 s | 0.25 s (seco) | 75.0 | hora fijada en el guion (t=0.316); coincide con zoom |
| PUESTO 3 | explosion-2.mp3 | 3.00 s | 5.76 s | 5.73 s | 0.03 s (seco) | 85.0 | con la explosión que se ve en el vídeo (t=3) |
| PUESTO 2 | whoosh.mp3 | 0.29 s | 8.31 s | 8.06 s | 0.25 s (seco) | 75.0 | hora fijada en el guion (t=0.292); coincide con corte |
| extra | bruh.mp3 | 10.74 s | 10.74 s | 10.63 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme dinero-rico-ok.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| PUESTO 2 | bruh.mp3 | 4.36 s | 12.38 s | 12.27 s | 0.11 s (seco) | 80.0 | en la palabra «fregar» de la voz (t=4.36); NO coincide con ninguna acción |
| PUESTO 1 | whoosh.mp3 | 0.32 s | 13.20 s | 12.95 s | 0.25 s (seco) | 75.0 | hora fijada en el guion (t=0.318); NO coincide con ninguna acción |
| PUESTO 2 | oh-my-gooood.mp3 | 5.62 s | 13.64 s | 13.63 s | 0.01 s (whoosh) | auto | sonido meme: empieza justo cuando aparece el meme calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| PUESTO 1 | whoosh-wind-sfx.mp3 | 2.42 s | 15.30 s | 15.19 s | 0.11 s (seco) | auto | corte a plano 6 (deslizar-abajo), en el instante del corte |
| PUESTO 1 | vine-boom.mp3 | 4.92 s | 17.80 s | 17.71 s | 0.09 s (whoosh) | 85.0 | en la palabra «crack» de la voz (t=4.92); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |
| CIERRE | iphone-notificacion.mp3 | 1.90 s | 20.08 s | 20.05 s | 0.03 s (seco) | 75.0 | en la palabra «dime» de la voz (t=1.9); NO coincide con ninguna acción |
| CIERRE | pop-sfx.mp3 | 3.17 s | 21.35 s | 21.30 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=3.171); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día 2.mp4` 0.5–3.9 s: pausa detectada en t=[0.5]; tramo cambiado a 1-4 s (sin comprobar que se vea la planta)
- PUESTO 3 · `gameplay mazorcañon.mp4` 2.0–7.9 s: sin pausa
- PUESTO 2 · `SetasMiedicas.mp4` 26.0–31.5 s: sin pausa
- PUESTO 1 · `Gameplay Nivel Día.mp4` 18.0–23.9 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina3.mp4` 1.0–5.0 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -2.9 dB · volumen medio: voz -19.3 dB, efectos -18.5 dB, música -23.4 dB.

- Escenas: 5 · duración montada: 21.9 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-17 17:53 UTC

### pvz-009-duelo-explosivos: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 23.90 s, total 23.90 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 23.89 s | ✅ | 23.90 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 23.90 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 103/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 75 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 4.4 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 4.4 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=4.4, 7.02, 9.64, 13.96, 16.35, 18.74, 21.315 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 2.75 a 4.35 s hasta x1.5; plano 1 de 0.15 a 2.57 s hasta x2; plano 3 de 0.2 a 4.27 s hasta x1.5; plano 6 de 0.15 a 2.53 s hasta x2; plano 7 de 0.15 a 2.53 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 2 a la izquierda, 2 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [1, 2, 7] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 12 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 12 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| Duelo: cada opción entra con pop y su sonido | ⚠️ | 9 tarjetas/insignias: duelo-tarjeta-1.png 0.25 s, duelo-tarjeta-2.png 0.95 s, duelo-tarjeta-3.png 1.65 s, duelo-insignia-1.png 3.99 s, duelo-insignia-2.png 9.69 s, duelo-insignia-3.png 14.01 s, duelo-tarjeta-1.png 18.8 s, duelo-tarjeta-2.png 19.2 s, duelo-tarjeta-3.png 19.5 s |
| 2 o 3 memes por Short | ✅ | 2 memes: calamardo-loco.jpg 16.64-19.14 s, dave-y-zomboss-inteligentes.jpg 21.76-23.79 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; dave-y-zomboss-inteligentes.jpg: centro [540, 410] (0, -550), tamaño [680, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-loco.jpg → vine-boom.mp3 a 16.637 s; dave-y-zomboss-inteligentes.jpg → dun-dun-duuuunnnn.mp3 a 21.76 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 12 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -3.4 dB, pico voz -1.5 dB |

**Avisos:**
- Extensión distinta en Drive: pedido 'petacereza.png', se usa 'petacereza.webp' de pvz/recursos/recortes (sin renombrar)
- Extensión distinta en Drive: pedido 'mazorcañon.png', se usa 'mazorcañon.webp' de pvz/recursos/recortes (sin renombrar)
- Escena OPCION 2: el sonido FAHHHHH.mp3 con t=3.1 no coincide con ningún corte, zoom, desplazamiento o meme.
- 14 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.25 s (entra la opción duelo-tarjeta-1.png con un pop); pop-sfx.mp3 a 19.20 s (entra la opción duelo-tarjeta-2.png con un pop); pop-sfx.mp3 a 19.50 s (entra la opción duelo-tarjeta-3.png con un pop); whoosh-wind-sfx.mp3 a 4.40 s (corte a plano 1 (zoom), en el instante del corte); transition.mp3 a 7.02 s (corte a plano 2 (barrido), en el instante del corte); whoosh.mp3 a 9.64 s (corte a plano 3 (circulo), en el instante del corte); whoosh-wind-sfx.mp3 a 13.96 s (corte a plano 4 (deslizar-izquierda), en el instante del corte); transition-sfx.mp3 a 16.35 s (corte a plano 5 (pixelar), en el instante del corte); whoosh-sfx-2.mp3 a 18.74 s (corte a plano 6 (deslizar-derecha), en el instante del corte); whoosh-wind-sfx.mp3 a 21.32 s (corte a plano 7 (disolver), en el instante del corte); transition-sfx.mp3 a 7.72 s (desplazamiento rápido a la derecha (plano 2)); whoosh-sfx-2.mp3 a 9.84 s (desplazamiento rápido a la izquierda (plano 3))

- Voz: la grabada por el usuario (`voces/pvz/009-duelo-explosivos.mp3`), cortada por escenas; se encontró el 95% de las palabras del guion en el audio. El Short dura lo que la voz (23.89 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Solo puedes salvarte con una de estas tres plantas. Piénsalo bien y elige, uno, la petacereza. La pones en medio de los zombies y revienta a todos los que pille cerca sin preguntar. El segundo, el java peño. Te deja una fila entera echa barbacoa en un segundo, tres, el mazor cañón. Lanza un misil brutal, pero tarda una eternidad en recargar, uno, dos o tres. Ponlo en comentarios que el que falle se queda sin cerebro.»
- La voz se aceleró x1.033 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 4.40 | GANCHO | `Gameplay Nivel Día 2.mp4` 11.0–15.8 s | acercamiento | quieta | zoom 2.75 | — |
| 1 | 4.40 | 2.62 | OPCION 1 | `Gameplay Nivel Día 2 (distinto al otro).mp4` 133.5–136.5 s | lateral | quieta | zoom 0.15 | zoom |
| 2 | 7.02 | 2.62 | OPCION 1 | `Gameplay Nivel Día 2 (distinto al otro).mp4` 136.1–139.1 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 9.64 | 4.32 | OPCION 2 | `Gameplay Jalapeño 2.mp4` 29.4–34.1 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | circulo |
| 4 | 13.96 | 2.39 | OPCION 3 | `gameplay mazorcañon.mp4` 10.5–13.3 s | lateral | paneo-izq | desplazamiento izq. 0.7 | deslizar-izquierda |
| 5 | 16.35 | 2.39 | OPCION 3 | `gameplay mazorcañon.mp4` 12.9–15.7 s | acercamiento | quieta | desplazamiento der. 0.7 | pixelar |
| 6 | 18.74 | 2.58 | CIERRE | `Gameplay Techo.mp4` 10.0–13.0 s | lateral | quieta | zoom 0.15 | deslizar-derecha |
| 7 | 21.32 | 2.58 | CIERRE | `Gameplay Techo.mp4` 12.6–15.2 s | acercamiento | quieta | zoom 0.15 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| duelo-tarjeta | duelo-tarjeta-1.png | 0.25 s | 3.00 s |  |
| duelo-tarjeta | duelo-tarjeta-2.png | 0.95 s | 3.00 s |  |
| duelo-tarjeta | duelo-tarjeta-3.png | 1.65 s | 3.00 s |  |
| duelo-insignia | duelo-insignia-1.png | 3.99 s | 9.64 s |  |
| duelo-insignia | duelo-insignia-2.png | 9.69 s | 13.96 s |  |
| duelo-insignia | duelo-insignia-3.png | 14.01 s | 18.74 s |  |
| duelo-tarjeta | duelo-tarjeta-1.png | 18.80 s | 23.84 s |  |
| duelo-tarjeta | duelo-tarjeta-2.png | 19.20 s | 23.84 s |  |
| duelo-tarjeta | duelo-tarjeta-3.png | 19.50 s | 23.84 s |  |
| meme | calamardo-loco.jpg | 16.64 s | 19.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | dave-y-zomboss-inteligentes.jpg | 21.76 s | 23.79 s | centro [540, 410] = (0, -550) desde el centro; tamaño [680, 519]; esquina sup. izq. [200, 151] |

**Sonidos (12; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | reload-gun-sound.mp3 | 0.10 s | 0.10 s | 0.00 s | 0.25 s (seco) | 80.0 | hora fijada en el guion (t=0.1); coincide con entrada de intro-campo |
| INTRO | pop-sfx.mp3 | 0.95 s | 0.95 s | 0.90 s | 0.05 s (seco) | auto | entra la opción duelo-tarjeta-2.png con un pop |
| INTRO | pop-sfx.mp3 | 1.65 s | 1.65 s | 1.60 s | 0.05 s (seco) | auto | entra la opción duelo-tarjeta-3.png con un pop |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| OPCION 1 | transition-sfx.mp3 | 0.05 s | 3.99 s | 3.59 s | 0.40 s (seco) | auto | entra la insignia duelo-insignia-1.png |
| OPCION 1 | explosion.mp3 | 3.75 s | 7.69 s | 7.65 s | 0.04 s (seco) | 90.0 | con la explosión que se ve en el vídeo (t=3.75) |
| OPCION 2 | whoosh.mp3 | 0.05 s | 9.69 s | 9.44 s | 0.25 s (seco) | auto | entra la insignia duelo-insignia-2.png |
| OPCION 2 | FAHHHHH.mp3 | 3.10 s | 12.74 s | 12.50 s | 0.24 s (seco) | 80.0 | en la palabra «barbacoa» de la voz (t=3.1); NO coincide con ninguna acción |
| OPCION 3 | whoosh-sfx-2.mp3 | 0.05 s | 14.01 s | 14.00 s | 0.01 s (seco) | auto | entra la insignia duelo-insignia-3.png |
| OPCION 3 | vine-boom.mp3 | 2.68 s | 16.64 s | 16.55 s | 0.09 s (whoosh) | 85.0 | hora fijada en el guion (t=2.677); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |
| CIERRE | pop-sfx.mp3 | 0.06 s | 18.80 s | 18.75 s | 0.05 s (seco) | auto | entra la opción duelo-tarjeta-1.png con un pop |
| CIERRE | dun-dun-duuuunnnn.mp3 | 3.02 s | 21.76 s | 21.67 s | 0.09 s (whoosh) | 70.0 | en la palabra «falle» de la voz (t=3.02); coincide con zoom · sonido meme de dave-y-zomboss-inteligentes.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día 2.mp4` 11.0–15.5 s: sin pausa
- OPCION 1 · `Gameplay Nivel Día 2 (distinto al otro).mp4` 133.0–139.3 s: sin pausa
- OPCION 2 · `Gameplay Jalapeño 2.mp4` 29.4–34.3 s: sin pausa
- OPCION 3 · `gameplay mazorcañon.mp4` 10.5–15.9 s: sin pausa
- CIERRE · `Gameplay Techo.mp4` 12.0–17.4 s: pausa detectada en t=[17.0, 17.25]; tramo cambiado a 10-15 s (sin comprobar que se vea la planta)

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -3.4 dB · volumen medio: voz -19.0 dB, efectos -23.2 dB, música -24.3 dB.

- Escenas: 5 · duración montada: 23.9 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-17 17:47 UTC

### pvz-009-duelo-explosivos: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 23.90 s, total 23.90 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 23.89 s | ✅ | 23.90 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 23.90 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 103/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 75 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 4.4 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 4.4 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=4.4, 7.03, 9.66, 13.96, 16.35, 18.74, 21.315 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 2.75 a 4.35 s hasta x1.5; plano 1 de 0.15 a 2.58 s hasta x2; plano 3 de 0.2 a 4.25 s hasta x1.5; plano 6 de 0.15 a 2.53 s hasta x2; plano 7 de 0.15 a 2.53 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 2 a la izquierda, 2 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [1, 2, 7] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 12 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 12 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| Duelo: cada opción entra con pop y su sonido | ⚠️ | 9 tarjetas/insignias: duelo-tarjeta-1.png 0.25 s, duelo-tarjeta-2.png 0.95 s, duelo-tarjeta-3.png 1.65 s, duelo-insignia-1.png 3.99 s, duelo-insignia-2.png 9.71 s, duelo-insignia-3.png 14.01 s, duelo-tarjeta-1.png 18.8 s, duelo-tarjeta-2.png 19.2 s, duelo-tarjeta-3.png 19.5 s |
| 2 o 3 memes por Short | ✅ | 2 memes: calamardo-loco.jpg 16.64-19.14 s, dave-y-zomboss-inteligentes.jpg 21.76-23.79 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; dave-y-zomboss-inteligentes.jpg: centro [540, 410] (0, -550), tamaño [680, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-loco.jpg → vine-boom.mp3 a 16.637 s; dave-y-zomboss-inteligentes.jpg → dun-dun-duuuunnnn.mp3 a 21.76 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 12 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -3.4 dB, pico voz -1.5 dB |

**Avisos:**
- Extensión distinta en Drive: pedido 'petacereza.png', se usa 'petacereza.webp' de pvz/recursos/recortes (sin renombrar)
- Extensión distinta en Drive: pedido 'mazorcañon.png', se usa 'mazorcañon.webp' de pvz/recursos/recortes (sin renombrar)
- Escena OPCION 2: el sonido FAHHHHH.mp3 con t=3.08 no coincide con ningún corte, zoom, desplazamiento o meme.
- 14 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.25 s (entra la opción duelo-tarjeta-1.png con un pop); pop-sfx.mp3 a 19.20 s (entra la opción duelo-tarjeta-2.png con un pop); pop-sfx.mp3 a 19.50 s (entra la opción duelo-tarjeta-3.png con un pop); whoosh-wind-sfx.mp3 a 4.40 s (corte a plano 1 (zoom), en el instante del corte); transition.mp3 a 7.03 s (corte a plano 2 (barrido), en el instante del corte); whoosh.mp3 a 9.66 s (corte a plano 3 (circulo), en el instante del corte); whoosh-wind-sfx.mp3 a 13.96 s (corte a plano 4 (deslizar-izquierda), en el instante del corte); transition-sfx.mp3 a 16.35 s (corte a plano 5 (pixelar), en el instante del corte); whoosh-sfx-2.mp3 a 18.74 s (corte a plano 6 (deslizar-derecha), en el instante del corte); whoosh-wind-sfx.mp3 a 21.32 s (corte a plano 7 (disolver), en el instante del corte); transition-sfx.mp3 a 7.73 s (desplazamiento rápido a la derecha (plano 2)); whoosh-sfx-2.mp3 a 9.86 s (desplazamiento rápido a la izquierda (plano 3))

- Voz: la grabada por el usuario (`voces/pvz/009-duelo-explosivos.mp3`), cortada por escenas; se encontró el 95% de las palabras del guion en el audio. El Short dura lo que la voz (23.89 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Solo puedes salvarte con una de estas tres plantas. Piénsalo bien y elige, uno, la petacereza. La pones en medio de los zombies y revienta a todos los que pille cerca sin preguntar. El segundo, el java peño. Te deja una fila entera echa barbacoa en un segundo, tres, el mazor cañón. Lanza un misil brutal, pero tarda una eternidad en recargar, uno, dos o tres. Ponlo en comentarios que el que falle se queda sin cerebro.»
- La voz se aceleró x1.033 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 4.40 | GANCHO | `Gameplay Nivel Día 2.mp4` 11.0–15.8 s | acercamiento | quieta | zoom 2.75 | — |
| 1 | 4.40 | 2.63 | OPCION 1 | `Gameplay Nivel Día 2 (distinto al otro).mp4` 133.5–136.5 s | lateral | quieta | zoom 0.15 | zoom |
| 2 | 7.03 | 2.63 | OPCION 1 | `Gameplay Nivel Día 2 (distinto al otro).mp4` 136.1–139.1 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 9.66 | 4.30 | OPCION 2 | `Gameplay Jalapeño 2.mp4` 29.4–34.1 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | circulo |
| 4 | 13.96 | 2.39 | OPCION 3 | `gameplay mazorcañon.mp4` 2.5–5.3 s | lateral | paneo-izq | desplazamiento izq. 0.7 | deslizar-izquierda |
| 5 | 16.35 | 2.39 | OPCION 3 | `gameplay mazorcañon.mp4` 4.9–7.7 s | acercamiento | quieta | desplazamiento der. 0.7 | pixelar |
| 6 | 18.74 | 2.58 | CIERRE | `Gameplay Techo.mp4` 10.0–13.0 s | lateral | quieta | zoom 0.15 | deslizar-derecha |
| 7 | 21.32 | 2.58 | CIERRE | `Gameplay Techo.mp4` 12.6–15.2 s | acercamiento | quieta | zoom 0.15 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| duelo-tarjeta | duelo-tarjeta-1.png | 0.25 s | 3.00 s |  |
| duelo-tarjeta | duelo-tarjeta-2.png | 0.95 s | 3.00 s |  |
| duelo-tarjeta | duelo-tarjeta-3.png | 1.65 s | 3.00 s |  |
| duelo-insignia | duelo-insignia-1.png | 3.99 s | 9.66 s |  |
| duelo-insignia | duelo-insignia-2.png | 9.71 s | 13.96 s |  |
| duelo-insignia | duelo-insignia-3.png | 14.01 s | 18.74 s |  |
| duelo-tarjeta | duelo-tarjeta-1.png | 18.80 s | 23.84 s |  |
| duelo-tarjeta | duelo-tarjeta-2.png | 19.20 s | 23.84 s |  |
| duelo-tarjeta | duelo-tarjeta-3.png | 19.50 s | 23.84 s |  |
| meme | calamardo-loco.jpg | 16.64 s | 19.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | dave-y-zomboss-inteligentes.jpg | 21.76 s | 23.79 s | centro [540, 410] = (0, -550) desde el centro; tamaño [680, 519]; esquina sup. izq. [200, 151] |

**Sonidos (12; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | reload-gun-sound.mp3 | 0.10 s | 0.10 s | 0.00 s | 0.25 s (seco) | 80.0 | hora fijada en el guion (t=0.1); coincide con entrada de intro-campo |
| INTRO | pop-sfx.mp3 | 0.95 s | 0.95 s | 0.90 s | 0.05 s (seco) | auto | entra la opción duelo-tarjeta-2.png con un pop |
| INTRO | pop-sfx.mp3 | 1.65 s | 1.65 s | 1.60 s | 0.05 s (seco) | auto | entra la opción duelo-tarjeta-3.png con un pop |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| OPCION 1 | transition-sfx.mp3 | 0.05 s | 3.99 s | 3.59 s | 0.40 s (seco) | auto | entra la insignia duelo-insignia-1.png |
| OPCION 1 | explosion.mp3 | 3.75 s | 7.69 s | 7.65 s | 0.04 s (seco) | 90.0 | con la explosión que se ve en el vídeo (t=3.75) |
| OPCION 2 | whoosh.mp3 | 0.05 s | 9.71 s | 9.46 s | 0.25 s (seco) | auto | entra la insignia duelo-insignia-2.png |
| OPCION 2 | FAHHHHH.mp3 | 3.08 s | 12.74 s | 12.50 s | 0.24 s (seco) | 80.0 | en la palabra «barbacoa» de la voz (t=3.08); NO coincide con ninguna acción |
| OPCION 3 | whoosh-sfx-2.mp3 | 0.05 s | 14.01 s | 14.00 s | 0.01 s (seco) | auto | entra la insignia duelo-insignia-3.png |
| OPCION 3 | vine-boom.mp3 | 2.68 s | 16.64 s | 16.55 s | 0.09 s (whoosh) | 85.0 | hora fijada en el guion (t=2.677); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |
| CIERRE | pop-sfx.mp3 | 0.06 s | 18.80 s | 18.75 s | 0.05 s (seco) | auto | entra la opción duelo-tarjeta-1.png con un pop |
| CIERRE | dun-dun-duuuunnnn.mp3 | 3.02 s | 21.76 s | 21.67 s | 0.09 s (whoosh) | 70.0 | en la palabra «falle» de la voz (t=3.02); coincide con zoom · sonido meme de dave-y-zomboss-inteligentes.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día 2.mp4` 11.0–15.5 s: sin pausa
- OPCION 1 · `Gameplay Nivel Día 2 (distinto al otro).mp4` 133.0–139.3 s: sin pausa
- OPCION 2 · `Gameplay Jalapeño 2.mp4` 29.4–34.3 s: sin pausa
- OPCION 3 · `gameplay mazorcañon.mp4` 2.5–7.9 s: sin pausa
- CIERRE · `Gameplay Techo.mp4` 12.0–17.4 s: pausa detectada en t=[17.0, 17.25]; tramo cambiado a 10-15 s (sin comprobar que se vea la planta)

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -3.4 dB · volumen medio: voz -19.0 dB, efectos -23.2 dB, música -24.3 dB.

- Escenas: 5 · duración montada: 23.9 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-17 17:40 UTC

### pvz-009-duelo-explosivos: ❌ FALLO (no se sube)

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 23.90 s, total 23.90 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 23.89 s | ✅ | 23.90 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 23.90 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 103/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 75 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 4.4 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 4.4 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=4.4, 7.02, 9.64, 13.96, 16.35, 18.74, 21.315 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ❌ | 5 zooms: plano 0 de 3 a 4.35 s hasta x1.5; plano 1 de 0.15 a 2.57 s hasta x2; plano 3 de 0.2 a 4.27 s hasta x1.5; plano 6 de 0.15 a 2.53 s hasta x2; plano 7 de 0.15 a 2.53 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 2 a la izquierda, 2 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [1, 2, 7] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 12 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 12 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| Duelo: cada opción entra con pop y su sonido | ⚠️ | 9 tarjetas/insignias: duelo-tarjeta-1.png 0.25 s, duelo-tarjeta-2.png 0.95 s, duelo-tarjeta-3.png 1.65 s, duelo-insignia-1.png 3.99 s, duelo-insignia-2.png 9.69 s, duelo-insignia-3.png 14.01 s, duelo-tarjeta-1.png 18.8 s, duelo-tarjeta-2.png 19.2 s, duelo-tarjeta-3.png 19.5 s |
| 2 o 3 memes por Short | ✅ | 2 memes: calamardo-loco.jpg 16.64-19.14 s, dave-y-zomboss-inteligentes.jpg 21.76-23.79 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; dave-y-zomboss-inteligentes.jpg: centro [540, 410] (0, -550), tamaño [680, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-loco.jpg → vine-boom.mp3 a 16.637 s; dave-y-zomboss-inteligentes.jpg → dun-dun-duuuunnnn.mp3 a 21.76 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 12 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -3.4 dB, pico voz -1.5 dB |

**Avisos:**
- Extensión distinta en Drive: pedido 'petacereza.png', se usa 'petacereza.webp' de pvz/recursos/recortes (sin renombrar)
- Extensión distinta en Drive: pedido 'mazorcañon.png', se usa 'mazorcañon.webp' de pvz/recursos/recortes (sin renombrar)
- Escena OPCION 2: el sonido FAHHHHH.mp3 con t=3.1 no coincide con ningún corte, zoom, desplazamiento o meme.
- 14 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.25 s (entra la opción duelo-tarjeta-1.png con un pop); pop-sfx.mp3 a 19.20 s (entra la opción duelo-tarjeta-2.png con un pop); pop-sfx.mp3 a 19.50 s (entra la opción duelo-tarjeta-3.png con un pop); whoosh-wind-sfx.mp3 a 4.40 s (corte a plano 1 (zoom), en el instante del corte); transition.mp3 a 7.02 s (corte a plano 2 (barrido), en el instante del corte); whoosh.mp3 a 9.64 s (corte a plano 3 (circulo), en el instante del corte); whoosh-wind-sfx.mp3 a 13.96 s (corte a plano 4 (deslizar-izquierda), en el instante del corte); transition-sfx.mp3 a 16.35 s (corte a plano 5 (pixelar), en el instante del corte); whoosh-sfx-2.mp3 a 18.74 s (corte a plano 6 (deslizar-derecha), en el instante del corte); whoosh-wind-sfx.mp3 a 21.32 s (corte a plano 7 (disolver), en el instante del corte); transition-sfx.mp3 a 7.72 s (desplazamiento rápido a la derecha (plano 2)); whoosh-sfx-2.mp3 a 9.84 s (desplazamiento rápido a la izquierda (plano 3))

- Voz: la grabada por el usuario (`voces/pvz/009-duelo-explosivos.mp3`), cortada por escenas; se encontró el 95% de las palabras del guion en el audio. El Short dura lo que la voz (23.89 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Solo puedes salvarte con una de estas tres plantas. Piénsalo bien y elige, uno, la petacereza. La pones en medio de los zombies y revienta a todos los que pille cerca sin preguntar. El segundo, el java peño. Te deja una fila entera echa barbacoa en un segundo, tres, el mazor cañón. Lanza un misil brutal, pero tarda una eternidad en recargar, uno, dos o tres. Ponlo en comentarios que el que falle se queda sin cerebro.»
- La voz se aceleró x1.033 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 4.40 | GANCHO | `Gameplay Nivel Día 2.mp4` 11.0–15.8 s | acercamiento | quieta | zoom 3 | — |
| 1 | 4.40 | 2.62 | OPCION 1 | `Gameplay Nivel Día 2 (distinto al otro).mp4` 133.5–136.5 s | lateral | quieta | zoom 0.15 | zoom |
| 2 | 7.02 | 2.62 | OPCION 1 | `Gameplay Nivel Día 2 (distinto al otro).mp4` 136.1–139.1 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 9.64 | 4.32 | OPCION 2 | `Gameplay Jalapeño 2.mp4` 29.4–34.1 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | circulo |
| 4 | 13.96 | 2.39 | OPCION 3 | `gameplay mazorcañon.mp4` 2.5–5.3 s | lateral | paneo-izq | desplazamiento izq. 0.7 | deslizar-izquierda |
| 5 | 16.35 | 2.39 | OPCION 3 | `gameplay mazorcañon.mp4` 4.9–7.7 s | acercamiento | quieta | desplazamiento der. 0.7 | pixelar |
| 6 | 18.74 | 2.58 | CIERRE | `Gameplay Techo.mp4` 10.0–13.0 s | lateral | quieta | zoom 0.15 | deslizar-derecha |
| 7 | 21.32 | 2.58 | CIERRE | `Gameplay Techo.mp4` 12.6–15.2 s | acercamiento | quieta | zoom 0.15 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| duelo-tarjeta | duelo-tarjeta-1.png | 0.25 s | 3.00 s |  |
| duelo-tarjeta | duelo-tarjeta-2.png | 0.95 s | 3.00 s |  |
| duelo-tarjeta | duelo-tarjeta-3.png | 1.65 s | 3.00 s |  |
| duelo-insignia | duelo-insignia-1.png | 3.99 s | 9.64 s |  |
| duelo-insignia | duelo-insignia-2.png | 9.69 s | 13.96 s |  |
| duelo-insignia | duelo-insignia-3.png | 14.01 s | 18.74 s |  |
| duelo-tarjeta | duelo-tarjeta-1.png | 18.80 s | 23.84 s |  |
| duelo-tarjeta | duelo-tarjeta-2.png | 19.20 s | 23.84 s |  |
| duelo-tarjeta | duelo-tarjeta-3.png | 19.50 s | 23.84 s |  |
| meme | calamardo-loco.jpg | 16.64 s | 19.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | dave-y-zomboss-inteligentes.jpg | 21.76 s | 23.79 s | centro [540, 410] = (0, -550) desde el centro; tamaño [680, 519]; esquina sup. izq. [200, 151] |

**Sonidos (12; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | reload-gun-sound.mp3 | 0.10 s | 0.10 s | 0.00 s | 0.25 s (seco) | 80.0 | hora fijada en el guion (t=0.1); coincide con entrada de intro-campo |
| INTRO | pop-sfx.mp3 | 0.95 s | 0.95 s | 0.90 s | 0.05 s (seco) | auto | entra la opción duelo-tarjeta-2.png con un pop |
| INTRO | pop-sfx.mp3 | 1.65 s | 1.65 s | 1.60 s | 0.05 s (seco) | auto | entra la opción duelo-tarjeta-3.png con un pop |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| OPCION 1 | transition-sfx.mp3 | 0.05 s | 3.99 s | 3.59 s | 0.40 s (seco) | auto | entra la insignia duelo-insignia-1.png |
| OPCION 1 | explosion.mp3 | 3.75 s | 7.69 s | 7.65 s | 0.04 s (seco) | 90.0 | con la explosión que se ve en el vídeo (t=3.75) |
| OPCION 2 | whoosh.mp3 | 0.05 s | 9.69 s | 9.44 s | 0.25 s (seco) | auto | entra la insignia duelo-insignia-2.png |
| OPCION 2 | FAHHHHH.mp3 | 3.10 s | 12.74 s | 12.50 s | 0.24 s (seco) | 80.0 | en la palabra «barbacoa» de la voz (t=3.1); NO coincide con ninguna acción |
| OPCION 3 | whoosh-sfx-2.mp3 | 0.05 s | 14.01 s | 14.00 s | 0.01 s (seco) | auto | entra la insignia duelo-insignia-3.png |
| OPCION 3 | vine-boom.mp3 | 2.68 s | 16.64 s | 16.55 s | 0.09 s (whoosh) | 85.0 | hora fijada en el guion (t=2.677); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |
| CIERRE | pop-sfx.mp3 | 0.06 s | 18.80 s | 18.75 s | 0.05 s (seco) | auto | entra la opción duelo-tarjeta-1.png con un pop |
| CIERRE | dun-dun-duuuunnnn.mp3 | 3.02 s | 21.76 s | 21.67 s | 0.09 s (whoosh) | 70.0 | en la palabra «falle» de la voz (t=3.02); coincide con zoom · sonido meme de dave-y-zomboss-inteligentes.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día 2.mp4` 11.0–15.5 s: sin pausa
- OPCION 1 · `Gameplay Nivel Día 2 (distinto al otro).mp4` 133.0–139.3 s: sin pausa
- OPCION 2 · `Gameplay Jalapeño 2.mp4` 29.4–34.3 s: sin pausa
- OPCION 3 · `gameplay mazorcañon.mp4` 2.5–7.9 s: sin pausa
- CIERRE · `Gameplay Techo.mp4` 12.0–17.4 s: pausa detectada en t=[17.0, 17.25]; tramo cambiado a 10-15 s (sin comprobar que se vea la planta)

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -3.4 dB · volumen medio: voz -19.0 dB, efectos -23.2 dB, música -24.3 dB.

- Escenas: 5 · duración montada: 23.9 s · voz: usuario

No se sube al Release porque falló la calidad.


#### 2026-12-17 17:23 UTC

### pvz-008-girasol: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 21.87 s, total 21.87 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 21.87 s | ✅ | 21.87 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 21.87 s |
| El audio no está en silencio | ✅ | volumen medio -16.0 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 70 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 5.24 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=5.24, 7.04, 9.288, 11.1, 13.48, 15.86, 18.865 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 3 zooms: plano 0 de 3 a 5.19 s hasta x1.5; plano 6 de 0.2 a 2.96 s hasta x1.5; plano 7 de 0.15 a 2.96 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 3 zooms y 6 desplazamientos (2 lentos; 4 a la izquierda, 2 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [4, 7] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 16 sonidos; separación mínima 0.37 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 16 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: señor-cangrejo-dinero.jpg 8.12-10.62 s, calamardo-gigachad.jpg 18.34-20.84 s, nuez-fusionada-girasol.jpg 13.78-16.28 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | señor-cangrejo-dinero.jpg: centro [540, 410] (0, -550), tamaño [566, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; nuez-fusionada-girasol.jpg: centro [540, 410] (0, -550), tamaño [588, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | señor-cangrejo-dinero.jpg → money-sound-effect.mp3 a 8.12 s; nuez-fusionada-girasol.jpg → bruh.mp3 a 13.78 s; calamardo-gigachad.jpg → vine-boom.mp3 a 18.34 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 16 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -2.8 dB, pico voz -1.5 dB |

**Avisos:**
- Escena GANCHO: el sonido vine-boom.mp3 con t=2.045 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-xp.mp3 con t=1.32 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido wrong-answer.mp3 con t=3.62 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena TRUCO Y CIERRE: el sonido iphone-notificacion.mp3 con t=3.92 no coincide con ningún corte, zoom, desplazamiento o meme.
- 10 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (la planta entra con un pop grande (intro)); whoosh.mp3 a 11.10 s (corte a plano 4 (circulo), en el instante del corte); whoosh-wind-sfx.mp3 a 13.48 s (corte a plano 5 (barrido), en el instante del corte); whoosh-sfx-2.mp3 a 18.86 s (corte a plano 7 (deslizar-izquierda), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh-wind-sfx.mp3 a 7.74 s (desplazamiento rápido a la derecha (plano 2)); transition-sfx.mp3 a 9.99 s (desplazamiento rápido a la derecha (plano 3)); whoosh-sfx-2.mp3 a 11.80 s (desplazamiento rápido a la izquierda (plano 4)); transition.mp3 a 14.18 s (desplazamiento rápido a la izquierda (plano 5)); whoosh.mp3 a 16.06 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/008-girasol.mp3`), cortada por escenas; se encontró el 99% de las palabras del guion en el audio. El Short dura lo que la voz (21.87 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Esta planta no ataca pero sin ella no puedes ganar, es el girasol. Te fabricas soles y sin soles no puedes plantar absolutamente nada, es como tu madre con la paga, siempre sonriente, pero sin ella no compras nada. Da 25 soles cada 25 segundos, aunque va lento, renta mucho usar esta planta. El truco, planta varios al principio y luego te sobran soles para todo. ¿Qué planta explico ahora?»
- La voz se aceleró x1.038 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 5.24 | GANCHO | `Gameplay Nivel Piscina3.mp4` 1.0–6.6 s | acercamiento | quieta | zoom 3 | — |
| 1 | 5.24 | 1.80 | DATO 1 | `Gameplay Nivel Día.mp4` 5.9–8.1 s | general | paneo-izq | desplazamiento izq. 0.7 | deslizar-derecha |
| 2 | 7.04 | 2.25 | HUMOR | `Gameplay Nivel Piscina.mp4` 7.5–10.2 s | lateral | quieta | desplazamiento der. 0.7 | zoom |
| 3 | 9.29 | 1.81 | HUMOR | `Gameplay Nivel Piscina.mp4` 9.7–12.0 s | acercamiento | paneo | desplazamiento der. 0.7 | pixelar |
| 4 | 11.10 | 2.38 | DATO 2 | `Gameplay Nivel Piscina2.mp4` 8.5–11.3 s | general | quieta | desplazamiento izq. 0.7 | circulo |
| 5 | 13.48 | 2.38 | DATO 2 | `Gameplay Nivel Piscina2.mp4` 10.9–13.7 s | lateral | paneo-izq | desplazamiento izq. 0.7 | barrido |
| 6 | 15.86 | 3.00 | TRUCO Y CIERRE | `Gameplay Nivel Día 2.mp4` 1.0–4.4 s | acercamiento | quieta | zoom 0.2; desplazamiento izq. 0.2 | disolver |
| 7 | 18.86 | 3.00 | TRUCO Y CIERRE | `Gameplay Nivel Día 2.mp4` 4.0–7.0 s | lateral | quieta | zoom 0.15 | deslizar-izquierda |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | girasol.png | 0.10 s | 3.00 s |  |
| meme | señor-cangrejo-dinero.jpg | 8.12 s | 10.62 s | centro [540, 410] = (0, -550) desde el centro; tamaño [566, 519]; esquina sup. izq. [257, 151] |
| meme | calamardo-gigachad.jpg | 18.34 s | 20.84 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | nuez-fusionada-girasol.jpg | 13.78 s | 16.28 s | centro [540, 410] = (0, -550) desde el centro; tamaño [588, 519]; esquina sup. izq. [246, 151] |

**Sonidos (16; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | cartoon-boing.mp3 | 0.16 s | 0.16 s | 0.16 s | 0.00 s (seco) | 80.0 | hora fijada en el guion (t=0.157); coincide con entrada de intro-campo |
| GANCHO | vine-boom.mp3 | 2.04 s | 2.04 s | 1.52 s | 0.52 s (whoosh) | 85.0 | hora fijada en el guion (t=2.045); NO coincide con ninguna acción |
| DATO 1 | pop-sfx.mp3 | 0.47 s | 2.83 s | 2.78 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=0.468); coincide con zoom |
| DATO 1 | minecraft-xp.mp3 | 1.32 s | 3.68 s | 3.17 s | 0.51 s (whoosh) | 80.0 | en la palabra «fabrica» de la voz (t=1.32); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 5.24 s | 4.84 s | 0.40 s (seco) | auto | corte a plano 1 (deslizar-derecha), en el instante del corte |
| DATO 1 | whoosh.mp3 | 3.58 s | 5.94 s | 5.69 s | 0.25 s (seco) | auto | desplazamiento rápido a la izquierda (plano 1) |
| HUMOR | whoosh-sfx-2.mp3 | 0.00 s | 7.04 s | 7.03 s | 0.01 s (seco) | auto | corte a plano 2 (zoom), en el instante del corte |
| HUMOR | money-sound-effect.mp3 | 1.08 s | 8.12 s | 8.05 s | 0.07 s (whoosh) | 85.0 | en la palabra «paga» de la voz (t=1.08); coincide con entrada de meme · sonido meme de señor-cangrejo-dinero.jpg · se oye justo al aparecer (silencio inicial de 0.07 s saltado) y +6 dB |
| HUMOR | transition.mp3 | 2.25 s | 9.29 s | 9.00 s | 0.29 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | wrong-answer.mp3 | 3.62 s | 10.66 s | 10.16 s | 0.50 s (whoosh) | 75.0 | en la palabra «nada» de la voz (t=3.62); NO coincide con ninguna acción |
| DATO 2 | pop-sfx.mp3 | 0.48 s | 11.58 s | 11.53 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=0.476); coincide con desplazamiento |
| extra | bruh.mp3 | 13.78 s | 13.78 s | 13.67 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme nuez-fusionada-girasol.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| DATO 2 | minecraft-xp.mp3 | 3.05 s | 14.15 s | 13.64 s | 0.51 s (whoosh) | 80.0 | hora fijada en el guion (t=3.046); coincide con desplazamiento |
| TRUCO Y CIERRE | transition-sfx.mp3 | 0.00 s | 15.86 s | 15.46 s | 0.40 s (seco) | auto | corte a plano 6 (disolver), en el instante del corte |
| TRUCO Y CIERRE | vine-boom.mp3 | 2.48 s | 18.34 s | 18.25 s | 0.09 s (whoosh) | 85.0 | en la palabra «sobran» de la voz (t=2.48); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |
| TRUCO Y CIERRE | iphone-notificacion.mp3 | 3.92 s | 19.78 s | 19.75 s | 0.03 s (seco) | 75.0 | en la palabra «qué» de la voz (t=3.92); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Piscina3.mp4` 1.0–4.0 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 3.0–8.3 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 7.5–12.2 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina2.mp4` 8.5–13.9 s: sin pausa
- TRUCO Y CIERRE · `Gameplay Nivel Día 2.mp4` 0.5–6.8 s: pausa detectada en t=[0.5]; tramo cambiado a 1-7 s (sin comprobar que se vea la planta)

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -2.8 dB · volumen medio: voz -18.8 dB, efectos -21.3 dB, música -26.4 dB.

- Escenas: 5 · duración montada: 21.9 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-16 17:02 UTC

### pvz-007-lanzamaiz: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 20.87 s, total 20.87 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 20.87 s | ✅ | 20.87 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 20.87 s |
| El audio no está en silencio | ✅ | volumen medio -15.5 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 103/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 74 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 4.98 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=4.98, 6.78, 9.288, 11.74, 14.071, 16.46, 18.665 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 3 zooms: plano 0 de 3 a 4.93 s hasta x1.5; plano 2 de 0.2 a 2.46 s hasta x1.5; plano 7 de 0.15 a 2.16 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 3 zooms y 6 desplazamientos (3 lentos; 3 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [4, 6, 7] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 16 sonidos; separación mínima 0.12 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 16 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 11.2-13.7 s, calamardo-gigachad.jpg 15.02-17.52 s, patricio-tonto.jpg 17.92-20.42 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → bruh.mp3 a 11.2 s; calamardo-gigachad.jpg → vine-boom.mp3 a 15.02 s; patricio-tonto.jpg → bruh.mp3 a 17.92 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 16 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -2.3 dB, pico voz -1.5 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=2.475 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido pop-sfx.mp3 con t=0.557 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido minecraft-hit.mp3 con t=4.26 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido pop-sfx.mp3 con t=2.9 no coincide con ningún corte, zoom, desplazamiento o meme.
- 10 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (la planta entra con un pop grande (intro)); whoosh-sfx-2.mp3 a 6.78 s (corte a plano 2 (pixelar), en el instante del corte); whoosh.mp3 a 11.74 s (corte a plano 4 (zoom), en el instante del corte); transition-sfx.mp3 a 16.46 s (corte a plano 6 (barrido), en el instante del corte); whoosh-sfx-2.mp3 a 18.66 s (corte a plano 7 (deslizar-derecha), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 5.68 s (desplazamiento rápido a la derecha (plano 1)); whoosh-wind-sfx.mp3 a 6.98 s (desplazamiento rápido a la izquierda (plano 2)); transition-sfx.mp3 a 9.99 s (desplazamiento rápido a la izquierda (plano 3)); transition.mp3 a 14.77 s (desplazamiento rápido a la derecha (plano 5))

- Voz: la grabada por el usuario (`voces/pvz/007-lanzamaiz.mp3`), cortada por escenas; se encontró el 73% de las palabras del guion en el audio. El Short dura lo que la voz (20.87 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Esta planta paraliza a todos los zombies. Es el lanza maíz. Tira granos de maíz a los zombies, pero a veces se le escapa otra cosa. Mantequilla. Un begote en toda la cara. El zombie se queda como tú cuando te pregunta el profe, y mientras está brincado, ni anda ni muerde. Tus otras plantas aprovechan y le dan sin parar. ¿Tú eres de maíz o prefieres algo que explote? ¿Qué planta explico ahora?»
- La voz se aceleró x1.048 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 4.98 | GANCHO | `GameplayNivelTecho.mp4` 3.0–8.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 4.98 | 1.80 | DATO 1 | `Gameplay Nivel Final.mp4` 58.2–60.4 s | general | paneo-izq | desplazamiento der. 0.7 | circulo |
| 2 | 6.78 | 2.51 | HUMOR | `Gameplay Techo.mp4` 4.5–7.4 s | lateral | quieta | zoom 0.2; desplazamiento izq. 0.2 | pixelar |
| 3 | 9.29 | 2.45 | HUMOR | `Gameplay Techo.mp4` 7.0–9.9 s | acercamiento | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 4 | 11.74 | 2.33 | DATO 2 | `Gameplay Nivel Final.mp4` 98.5–101.2 s | general | quieta | desplazamiento izq. 0.7 | zoom |
| 5 | 14.07 | 2.39 | DATO 2 | `Gameplay Nivel Final.mp4` 100.8–103.6 s | lateral | paneo-izq | desplazamiento der. 0.7 | disolver |
| 6 | 16.46 | 2.21 | CIERRE | `GameplayNivelTecho.mp4` 12.0–14.6 s | acercamiento | quieta | desplazamiento der. 0.7 | barrido |
| 7 | 18.66 | 2.21 | CIERRE | `GameplayNivelTecho.mp4` 14.2–16.4 s | lateral | quieta | zoom 0.15 | deslizar-derecha |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzamaiz.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 11.20 s | 13.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 15.02 s | 17.52 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | patricio-tonto.jpg | 17.92 s | 20.42 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (16; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | cartoon-boing.mp3 | 0.17 s | 0.17 s | 0.17 s | 0.00 s (seco) | 80.0 | hora fijada en el guion (t=0.165); coincide con entrada de intro-campo |
| GANCHO | dun-dun-duuuunnnn.mp3 | 2.48 s | 2.48 s | 1.77 s | 0.70 s (whoosh) | 70.0 | en la palabra «mucho» de la voz (t=2.475); NO coincide con ninguna acción |
| DATO 1 | pop-sfx.mp3 | 0.56 s | 3.86 s | 3.81 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=0.557); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 1.68 s | 4.98 s | 4.58 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| DATO 1 | cartoon-boing.mp3 | 2.68 s | 5.98 s | 5.98 s | 0.00 s (seco) | 75.0 | en la palabra «otra» de la voz (t=2.68); coincide con desplazamiento |
| HUMOR | slap-hard.mp3 | 0.06 s | 6.84 s | 6.69 s | 0.15 s (seco) | 85.0 | en la palabra «mantequilla» de la voz (t=0.06); coincide con corte |
| HUMOR | transition.mp3 | 2.51 s | 9.29 s | 9.00 s | 0.29 s (seco) | auto | corte a plano 3 (deslizar-izquierda), en el instante del corte |
| HUMOR | bruh.mp3 | 4.42 s | 11.20 s | 11.09 s | 0.11 s (seco) | 80.0 | en la palabra «profe» de la voz (t=4.42); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| DATO 2 | whoosh-sfx-2.mp3 | 0.70 s | 12.44 s | 12.43 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 4) |
| DATO 2 | whoosh-wind-sfx.mp3 | 2.33 s | 14.07 s | 13.96 s | 0.11 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | vine-boom.mp3 | 3.28 s | 15.02 s | 14.93 s | 0.09 s (whoosh) | 85.0 | en la palabra «aprovechan» de la voz (t=3.28); coincide con desplazamiento · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |
| DATO 2 | minecraft-hit.mp3 | 4.26 s | 16.00 s | 15.88 s | 0.12 s (seco) | 80.0 | en la palabra «parar» de la voz (t=4.26); NO coincide con ninguna acción |
| CIERRE | whoosh.mp3 | 0.70 s | 17.16 s | 16.91 s | 0.25 s (seco) | auto | desplazamiento rápido a la derecha (plano 6) |
| extra | bruh.mp3 | 17.92 s | 17.92 s | 17.81 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | explosion.mp3 | 1.58 s | 18.04 s | 18.00 s | 0.04 s (seco) | 80.0 | en la palabra «explote» de la voz (t=1.58); coincide con entrada de meme |
| CIERRE | pop-sfx.mp3 | 2.90 s | 19.36 s | 19.31 s | 0.05 s (seco) | 80.0 | en la palabra «explico» de la voz (t=2.9); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `GameplayNivelTecho.mp4` 3.0–6.9 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 56.5–60.6 s: sin pausa
- HUMOR · `Gameplay Techo.mp4` 4.5–10.1 s: sin pausa
- DATO 2 · `Gameplay Nivel Final.mp4` 98.5–103.8 s: sin pausa
- CIERRE · `GameplayNivelTecho.mp4` 12.0–16.7 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -2.3 dB · volumen medio: voz -18.7 dB, efectos -21.0 dB, música -24.0 dB.

- Escenas: 5 · duración montada: 20.9 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-16 16:48 UTC

### pvz-007-lanzamaiz: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 20.87 s, total 20.87 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 20.87 s | ✅ | 20.87 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 20.87 s |
| El audio no está en silencio | ✅ | volumen medio -15.7 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 103/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 82 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1) | ✅ | primer corte en 4.98 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=4.98, 6.78, 9.288, 11.74, 14.071, 16.46, 18.665 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 3 zooms: plano 0 de 3 a 4.93 s hasta x1.5; plano 2 de 0.2 a 2.46 s hasta x1.5; plano 7 de 0.15 a 2.16 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 3 zooms y 6 desplazamientos (3 lentos; 3 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [4, 6, 7] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 16 sonidos; separación mínima 0.14 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 16 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 11.2-13.7 s, calamardo-gigachad.jpg 15-17.5 s, patricio-tonto.jpg 17.9-20.4 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → bruh.mp3 a 11.2 s; calamardo-gigachad.jpg → vine-boom.mp3 a 15 s; patricio-tonto.jpg → bruh.mp3 a 17.9 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 16 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -2.1 dB, pico voz -1.5 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=2.673 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido pop-sfx.mp3 con t=0.64 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido cartoon-boing.mp3 con t=3.218 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido minecraft-hit.mp3 con t=4.26 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido pop-sfx.mp3 con t=2.9 no coincide con ningún corte, zoom, desplazamiento o meme.
- 10 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (la planta entra con un pop grande (intro)); whoosh-sfx-2.mp3 a 6.78 s (corte a plano 2 (pixelar), en el instante del corte); whoosh.mp3 a 11.74 s (corte a plano 4 (zoom), en el instante del corte); transition-sfx.mp3 a 16.46 s (corte a plano 6 (barrido), en el instante del corte); whoosh-sfx-2.mp3 a 18.66 s (corte a plano 7 (deslizar-derecha), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 5.68 s (desplazamiento rápido a la derecha (plano 1)); whoosh-wind-sfx.mp3 a 6.98 s (desplazamiento rápido a la izquierda (plano 2)); transition-sfx.mp3 a 9.99 s (desplazamiento rápido a la izquierda (plano 3)); transition.mp3 a 14.77 s (desplazamiento rápido a la derecha (plano 5))

- Voz: la grabada por el usuario (`voces/pvz/007-lanzamaiz.mp3`), cortada por escenas; se encontró el 73% de las palabras del guion en el audio. El Short dura lo que la voz (20.87 s).
- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «Esta planta paraliza a todos los zombies. Es el lanza maíz. Tira granos de maíz a los zombies, pero a veces se le escapa otra cosa. Mantequilla. Un begote en toda la cara. El zombie se queda como tú cuando te pregunta el profe, y mientras está brincado, ni anda ni muerde. Tus otras plantas aprovechan y le dan sin parar. ¿Tú eres de maíz o prefieres algo que explote? ¿Qué planta explico ahora?»
- La voz se aceleró x1.048 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 4.98 | GANCHO | `GameplayNivelTecho.mp4` 3.0–8.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 4.98 | 1.80 | DATO 1 | `Gameplay Nivel Final.mp4` 58.7–60.9 s | general | paneo-izq | desplazamiento der. 0.7 | circulo |
| 2 | 6.78 | 2.51 | HUMOR | `Gameplay Techo.mp4` 4.5–7.4 s | lateral | quieta | zoom 0.2; desplazamiento izq. 0.2 | pixelar |
| 3 | 9.29 | 2.45 | HUMOR | `Gameplay Techo.mp4` 7.0–9.9 s | acercamiento | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 4 | 11.74 | 2.33 | DATO 2 | `Gameplay Nivel Final.mp4` 98.5–101.2 s | general | quieta | desplazamiento izq. 0.7 | zoom |
| 5 | 14.07 | 2.39 | DATO 2 | `Gameplay Nivel Final.mp4` 100.8–103.6 s | lateral | paneo-izq | desplazamiento der. 0.7 | disolver |
| 6 | 16.46 | 2.21 | CIERRE | `GameplayNivelTecho.mp4` 12.0–14.6 s | acercamiento | quieta | desplazamiento der. 0.7 | barrido |
| 7 | 18.66 | 2.21 | CIERRE | `GameplayNivelTecho.mp4` 14.2–16.4 s | lateral | quieta | zoom 0.15 | deslizar-derecha |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzamaiz.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 11.20 s | 13.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 15.00 s | 17.50 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | patricio-tonto.jpg | 17.90 s | 20.40 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (16; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | cartoon-boing.mp3 | 0.14 s | 0.14 s | 0.14 s | 0.00 s (seco) | 80.0 | hora fijada en el guion (t=0.139); coincide con entrada de intro-campo |
| GANCHO | dun-dun-duuuunnnn.mp3 | 2.67 s | 2.67 s | 1.97 s | 0.70 s (whoosh) | 70.0 | en la palabra «mucho» de la voz (t=2.673); NO coincide con ninguna acción |
| DATO 1 | pop-sfx.mp3 | 0.64 s | 3.42 s | 3.37 s | 0.05 s (seco) | 80.0 | hora fijada en el guion (t=0.64); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.20 s | 4.98 s | 4.58 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| DATO 1 | cartoon-boing.mp3 | 3.22 s | 6.00 s | 6.00 s | 0.00 s (seco) | 75.0 | en la palabra «otra» de la voz (t=3.218); NO coincide con ninguna acción |
| HUMOR | slap-hard.mp3 | 0.06 s | 6.84 s | 6.69 s | 0.15 s (seco) | 85.0 | en la palabra «mantequilla» de la voz (t=0.06); coincide con corte |
| HUMOR | transition.mp3 | 2.51 s | 9.29 s | 9.00 s | 0.29 s (seco) | auto | corte a plano 3 (deslizar-izquierda), en el instante del corte |
| HUMOR | bruh.mp3 | 4.42 s | 11.20 s | 11.09 s | 0.11 s (seco) | 80.0 | en la palabra «profe» de la voz (t=4.42); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| DATO 2 | whoosh-sfx-2.mp3 | 0.70 s | 12.44 s | 12.43 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 4) |
| DATO 2 | whoosh-wind-sfx.mp3 | 2.33 s | 14.07 s | 13.96 s | 0.11 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | vine-boom.mp3 | 3.26 s | 15.00 s | 14.91 s | 0.09 s (whoosh) | 85.0 | en la palabra «aprovechan» de la voz (t=3.26); coincide con desplazamiento · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |
| DATO 2 | minecraft-hit.mp3 | 4.26 s | 16.00 s | 15.88 s | 0.12 s (seco) | 80.0 | en la palabra «parar» de la voz (t=4.26); NO coincide con ninguna acción |
| CIERRE | whoosh.mp3 | 0.70 s | 17.16 s | 16.91 s | 0.25 s (seco) | auto | desplazamiento rápido a la derecha (plano 6) |
| extra | bruh.mp3 | 17.90 s | 17.90 s | 17.79 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | explosion.mp3 | 1.58 s | 18.04 s | 18.00 s | 0.04 s (seco) | 80.0 | en la palabra «explote» de la voz (t=1.58); coincide con entrada de meme |
| CIERRE | pop-sfx.mp3 | 2.90 s | 19.36 s | 19.31 s | 0.05 s (seco) | 80.0 | en la palabra «explico» de la voz (t=2.9); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `GameplayNivelTecho.mp4` 3.0–6.4 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 56.5–61.1 s: sin pausa
- HUMOR · `Gameplay Techo.mp4` 4.5–10.1 s: sin pausa
- DATO 2 · `Gameplay Nivel Final.mp4` 98.5–103.8 s: sin pausa
- CIERRE · `GameplayNivelTecho.mp4` 12.0–16.7 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -2.1 dB · volumen medio: voz -18.7 dB, efectos -21.0 dB, música -24.0 dB.

- Escenas: 5 · duración montada: 20.9 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-16 16:41 UTC

### pvz-007-lanzamaiz: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 20.87 s, total 20.87 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 20.87 s | ✅ | 20.87 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 20.87 s |
| El audio no está en silencio | ✅ | volumen medio -15.5 dB, máximo -0.5 dB |
| El audio no satura | ✅ | máximo -0.5 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 104/255 |
| Sin fotograma negro al final | ✅ | luminosidad 103/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 96 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 9.87, 11.74, 14.071, 15.302, 16.46, 18.665 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 3 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 3 de 0.2 a 2.28 s hasta x1.5; plano 7 de 0.15 a 2.16 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 3 zooms y 4 desplazamientos (2 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [6, 7] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 16 sonidos; separación mínima 0.12 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 16 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 11.2-13.7 s, calamardo-gigachad.jpg 15.02-17.52 s, patricio-tonto.jpg 17.92-20.42 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → bruh.mp3 a 11.2 s; calamardo-gigachad.jpg → vine-boom.mp3 a 15.02 s; patricio-tonto.jpg → bruh.mp3 a 17.92 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 16 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -1.8 dB, pico voz -1.5 dB |

**Avisos:**
- Escena DATO 1: el sonido pop-sfx.mp3 con t=0.622 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido cartoon-boing.mp3 con t=3.129 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido slap-hard.mp3 con t=0.06 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido minecraft-hit.mp3 con t=4.26 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido pop-sfx.mp3 con t=2.9 no coincide con ningún corte, zoom, desplazamiento o meme.
- 8 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (la planta entra con un pop grande (intro)); transition.mp3 a 11.74 s (corte a plano 3 (deslizar-izquierda), en el instante del corte); whoosh-sfx-2.mp3 a 15.30 s (corte a plano 5 (disolver), en el instante del corte); whoosh-wind-sfx.mp3 a 16.46 s (corte a plano 6 (barrido), en el instante del corte); transition-sfx.mp3 a 18.66 s (corte a plano 7 (deslizar-derecha), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 8.70 s (desplazamiento rápido a la derecha (plano 1)); whoosh-wind-sfx.mp3 a 10.57 s (desplazamiento rápido a la izquierda (plano 2))

- Voz: la grabada por el usuario (`voces/pvz/007-lanzamaiz.mp3`), cortada por escenas; se encontró el 73% de las palabras del guion en el audio. El Short dura lo que la voz (20.87 s).
- La voz se aceleró x1.048 (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `GameplayNivelTecho.mp4` 3.0–11.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 1.87 | HUMOR | `Gameplay Techo.mp4` 5.7–8.0 s | general | paneo-izq | desplazamiento der. 0.7 | circulo |
| 2 | 9.87 | 1.87 | HUMOR | `Gameplay Techo.mp4` 7.6–9.9 s | lateral | quieta | desplazamiento izq. 0.7 | pixelar |
| 3 | 11.74 | 2.33 | DATO 2 | `Gameplay Nivel Final.mp4` 98.5–101.2 s | acercamiento | paneo | zoom 0.2; desplazamiento izq. 0.2 | deslizar-izquierda |
| 4 | 14.07 | 1.23 | DATO 2 | `Gameplay Nivel Final.mp4` 100.8–102.5 s | general | quieta | — | zoom |
| 5 | 15.30 | 1.16 | DATO 2 | `Gameplay Nivel Final.mp4` 102.1–103.6 s | lateral | paneo-izq | — | disolver |
| 6 | 16.46 | 2.21 | CIERRE | `GameplayNivelTecho.mp4` 12.0–14.6 s | acercamiento | quieta | desplazamiento izq. 0.7 | barrido |
| 7 | 18.66 | 2.21 | CIERRE | `GameplayNivelTecho.mp4` 14.2–16.4 s | lateral | quieta | zoom 0.15 | deslizar-derecha |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzamaiz.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 11.20 s | 13.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 15.02 s | 17.52 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | patricio-tonto.jpg | 17.92 s | 20.42 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (16; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | cartoon-boing.mp3 | 0.14 s | 0.14 s | 0.14 s | 0.00 s (seco) | 80.0 | en la palabra «otra» de la voz (t=0.144); coincide con entrada de intro-campo |
| GANCHO | dun-dun-duuuunnnn.mp3 | 2.73 s | 2.73 s | 2.03 s | 0.70 s (whoosh) | 70.0 | en la palabra «mucho» de la voz (t=2.727); coincide con zoom |
| DATO 1 | pop-sfx.mp3 | 0.62 s | 3.49 s | 3.44 s | 0.05 s (seco) | 80.0 | en la palabra «explico» de la voz (t=0.622); NO coincide con ninguna acción |
| DATO 1 | cartoon-boing.mp3 | 3.13 s | 6.00 s | 6.00 s | 0.00 s (seco) | 75.0 | en la palabra «otra» de la voz (t=3.129); NO coincide con ninguna acción |
| HUMOR | slap-hard.mp3 | 0.06 s | 6.82 s | 6.67 s | 0.15 s (seco) | 85.0 | en la palabra «mantequilla» de la voz (t=0.06); NO coincide con ninguna acción |
| HUMOR | transition-sfx.mp3 | 1.24 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 3.11 s | 9.87 s | 9.86 s | 0.01 s (seco) | auto | corte a plano 2 (pixelar), en el instante del corte |
| HUMOR | bruh.mp3 | 4.44 s | 11.20 s | 11.09 s | 0.11 s (seco) | 80.0 | en la palabra «profe» de la voz (t=4.44); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| DATO 2 | transition-sfx.mp3 | 0.20 s | 11.94 s | 11.54 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| DATO 2 | whoosh.mp3 | 2.33 s | 14.07 s | 13.82 s | 0.25 s (seco) | auto | corte a plano 4 (zoom), en el instante del corte |
| DATO 2 | vine-boom.mp3 | 3.28 s | 15.02 s | 14.93 s | 0.09 s (whoosh) | 85.0 | en la palabra «aprovechan» de la voz (t=3.28); coincide con corte · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.09 s saltado) y +6 dB |
| DATO 2 | minecraft-hit.mp3 | 4.26 s | 16.00 s | 15.88 s | 0.12 s (seco) | 80.0 | en la palabra «parar» de la voz (t=4.26); NO coincide con ninguna acción |
| CIERRE | transition.mp3 | 0.70 s | 17.16 s | 16.87 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 6) |
| extra | bruh.mp3 | 17.92 s | 17.92 s | 17.81 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | explosion.mp3 | 1.58 s | 18.04 s | 18.00 s | 0.04 s (seco) | 80.0 | en la palabra «explote» de la voz (t=1.58); coincide con entrada de meme |
| CIERRE | pop-sfx.mp3 | 2.90 s | 19.36 s | 19.31 s | 0.05 s (seco) | 80.0 | en la palabra «explico» de la voz (t=2.9); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `GameplayNivelTecho.mp4` 3.0–6.5 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 56.5–61.0 s: sin pausa
- HUMOR · `Gameplay Techo.mp4` 4.5–10.1 s: sin pausa
- DATO 2 · `Gameplay Nivel Final.mp4` 98.5–103.8 s: sin pausa
- CIERRE · `GameplayNivelTecho.mp4` 12.0–16.7 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -1.8 dB · volumen medio: voz -18.7 dB, efectos -21.0 dB, música -24.0 dB.

- Escenas: 5 · duración montada: 20.9 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-15 18:58 UTC

### pvz-004-mazorcanon: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 29.90 s, total 29.90 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 29.89 s | ✅ | 29.90 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 29.90 s |
| El audio no está en silencio | ✅ | volumen medio -16.2 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 119/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 87 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 10.588, 13.52, 16.99, 20.46, 23.661, 27.44 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 2 de 0.2 a 2.88 s hasta x1.5; plano 4 de 0.15 a 3.42 s hasta x2; plano 6 de 0.15 a 3.73 s hasta x2; plano 7 de 0.15 a 2.4 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 5 desplazamientos (2 lentos; 3 a la izquierda, 2 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [3] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 18 sonidos; separación mínima 0.74 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 18 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 18.68-21.18 s, calamardo-gigachad.jpg 25.48-27.98 s, mazorcañon-meme.jpg 12.86-15.36 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; mazorcañon-meme.jpg: centro [540, 410] (0, -550), tamaño [390, 520] |
| Cada meme dispara su sonido en el mismo instante | ✅ | mazorcañon-meme.jpg → FAHHHHH.mp3 a 12.86 s; calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 18.68 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 25.48 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 18 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -3.1 dB, pico voz -1.5 dB |

**Avisos:**
- Extensión distinta en Drive: pedido 'mazorcañon.png', se usa 'mazorcañon.webp' de pvz/recursos/recortes (sin renombrar)
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4.4 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.315 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=0.92 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=1.68 no coincide con ningún corte, zoom, desplazamiento o meme.
- 6 efectos descartados por quedar a menos de 0.7 s de otro: transition.mp3 a 13.52 s (corte a plano 3 (barrido), en el instante del corte); whoosh-wind-sfx.mp3 a 20.46 s (corte a plano 5 (circulo), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 8.70 s (desplazamiento rápido a la derecha (plano 1)); whoosh-wind-sfx.mp3 a 10.79 s (desplazamiento rápido a la izquierda (plano 2)); transition.mp3 a 21.16 s (desplazamiento rápido a la izquierda (plano 5))

- Voz: la grabada por el usuario (`voces/pvz/004-mazorcañon.mp3`), cortada por escenas; se encontró el 98% de las palabras del guion en el audio. El Short dura lo que la voz (29.89 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `gameplay mazorcañon.mp4` 2.0–10.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 2.59 | DATO 1 | `Gameplay Nivel Día 2 (distinto al otro).mp4` 258.9–261.9 s | general | paneo-izq | desplazamiento der. 0.7 | pixelar |
| 2 | 10.59 | 2.93 | DATO 1 | `Gameplay Nivel Día 2 (distinto al otro).mp4` 261.5–264.8 s | lateral | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 3 | 13.52 | 3.47 | HUMOR | `gameplay mazorcañon.mp4` 13.0–16.9 s | acercamiento | paneo | desplazamiento izq. 0.7; desplazamiento der. 2.3 | barrido |
| 4 | 16.99 | 3.47 | HUMOR | `gameplay mazorcañon.mp4` 16.5–20.3 s | lateral | quieta | zoom 0.15 | disolver |
| 5 | 20.46 | 3.20 | DATO 2 | `Gameplay Nivel Día 2.mp4` 105.5–109.1 s | acercamiento | paneo-izq | desplazamiento izq. 0.7 | circulo |
| 6 | 23.66 | 3.78 | DATO 2 | `Gameplay Nivel Día 2.mp4` 108.7–112.9 s | lateral | quieta | zoom 0.15 | zoom |
| 7 | 27.44 | 2.45 | CIERRE | `Gameplay Nivel Día 2 (distinto al otro).mp4` 200.5–202.9 s | acercamiento | quieta | zoom 0.15 | deslizar-izquierda |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | mazorcañon.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 18.68 s | 21.18 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 25.48 s | 27.98 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | mazorcañon-meme.jpg | 12.86 s | 15.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [390, 520]; esquina sup. izq. [345, 150] |

**Sonidos (18; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | explosion-2.mp3 | 3.00 s | 3.00 s | 2.97 s | 0.03 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=3) |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.40 s | 4.40 s | 3.70 s | 0.70 s (whoosh) | 80.0 | en la palabra «trampa» de la voz (t=4.4); NO coincide con ninguna acción |
| DATO 1 | whoosh.mp3 | 0.32 s | 5.43 s | 5.18 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.315); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (pixelar), en el instante del corte |
| DATO 1 | whoosh-sfx-2.mp3 | 5.47 s | 10.59 s | 10.58 s | 0.01 s (seco) | auto | corte a plano 2 (deslizar-derecha), en el instante del corte |
| DATO 1 | explosion.mp3 | 7.00 s | 12.12 s | 12.08 s | 0.04 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=7) |
| DATO 1 | FAHHHHH.mp3 | 7.74 s | 12.86 s | 12.62 s | 0.24 s (seco) | 80.0 | en la palabra «xd» de la voz (t=7.74); coincide con entrada de meme · sonido meme de mazorcañon-meme.jpg · se oye justo al aparecer (silencio inicial de 0.24 s saltado) y +6 dB |
| HUMOR | transition-sfx.mp3 | 0.70 s | 14.22 s | 13.82 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | whoosh.mp3 | 2.30 s | 15.82 s | 15.57 s | 0.25 s (seco) | auto | desplazamiento rápido a la derecha (plano 3) |
| HUMOR | whoosh-sfx-2.mp3 | 3.47 s | 16.99 s | 16.98 s | 0.01 s (seco) | auto | corte a plano 4 (disolver), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 5.16 s | 18.68 s | 18.67 s | 0.01 s (seco) | 80.0 | en la palabra «nunca» de la voz (t=5.16); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| DATO 2 | ddlc-select-sfx.mp3 | 0.26 s | 20.72 s | 20.72 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=0.262); coincide con corte |
| DATO 2 | transition-sfx.mp3 | 3.20 s | 23.66 s | 23.26 s | 0.40 s (seco) | auto | corte a plano 6 (zoom), en el instante del corte |
| DATO 2 | siuuuu-cr7.mp3 | 5.02 s | 25.48 s | 25.47 s | 0.01 s (seco) | 80.0 | en la palabra «nuclear» de la voz (t=5.02); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| CIERRE | whoosh.mp3 | 0.00 s | 27.44 s | 27.19 s | 0.25 s (seco) | auto | corte a plano 7 (deslizar-izquierda), en el instante del corte |
| CIERRE | minecraft-xp.mp3 | 0.92 s | 28.36 s | 27.85 s | 0.51 s (whoosh) | 70.0 | en la palabra «explique» de la voz (t=0.92); NO coincide con ninguna acción |
| CIERRE | iphone-notificacion.mp3 | 1.68 s | 29.12 s | 29.09 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.68); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `gameplay mazorcañon.mp4` 2.0–7.7 s: sin pausa
- DATO 1 · `Gameplay Nivel Día 2 (distinto al otro).mp4` 256.0–265.0 s: sin pausa
- HUMOR · `gameplay mazorcañon.mp4` 13.0–20.5 s: sin pausa
- DATO 2 · `Gameplay Nivel Día 2.mp4` 105.5–113.1 s: sin pausa
- CIERRE · `Gameplay Nivel Día 2 (distinto al otro).mp4` 200.5–203.2 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -3.1 dB · volumen medio: voz -18.9 dB, efectos -24.5 dB, música -24.8 dB.

- Escenas: 5 · duración montada: 29.9 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-15 18:43 UTC

### pvz-004-mazorcanon: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 29.90 s, total 29.90 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 29.89 s | ✅ | 29.90 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 29.90 s |
| El audio no está en silencio | ✅ | volumen medio -16.3 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 119/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 87 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 10.588, 13.5, 16.98, 20.46, 23.661, 27.44 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 2 de 0.2 a 2.86 s hasta x1.5; plano 4 de 0.15 a 3.43 s hasta x2; plano 6 de 0.15 a 3.73 s hasta x2; plano 7 de 0.15 a 2.4 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 5 desplazamientos (2 lentos; 3 a la izquierda, 2 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [3] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 18 sonidos; separación mínima 0.74 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 18 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 18.68-21.18 s, calamardo-gigachad.jpg 25.48-27.98 s, mazorcañon-meme.jpg 12.86-15.36 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; mazorcañon-meme.jpg: centro [540, 410] (0, -550), tamaño [390, 520] |
| Cada meme dispara su sonido en el mismo instante | ✅ | mazorcañon-meme.jpg → FAHHHHH.mp3 a 12.86 s; calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 18.68 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 25.48 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 18 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -3.1 dB, pico voz -1.5 dB |

**Avisos:**
- Extensión distinta en Drive: pedido 'mazorcañon.png', se usa 'mazorcañon.webp' de pvz/recursos/recortes (sin renombrar)
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4.4 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.314 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=0.92 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=1.68 no coincide con ningún corte, zoom, desplazamiento o meme.
- 6 efectos descartados por quedar a menos de 0.7 s de otro: transition.mp3 a 13.50 s (corte a plano 3 (barrido), en el instante del corte); whoosh-wind-sfx.mp3 a 20.46 s (corte a plano 5 (circulo), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 8.70 s (desplazamiento rápido a la derecha (plano 1)); whoosh-wind-sfx.mp3 a 10.79 s (desplazamiento rápido a la izquierda (plano 2)); transition.mp3 a 21.16 s (desplazamiento rápido a la izquierda (plano 5))

- Voz: la grabada por el usuario (`voces/pvz/004-mazorcañon.mp3`), cortada por escenas; se encontró el 98% de las palabras del guion en el audio. El Short dura lo que la voz (29.89 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `gameplay mazorcañon.mp4` 2.5–10.9 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 2.59 | DATO 1 | `Gameplay Nivel Día 2 (distinto al otro).mp4` 258.9–261.9 s | general | paneo-izq | desplazamiento der. 0.7 | pixelar |
| 2 | 10.59 | 2.91 | DATO 1 | `Gameplay Nivel Día 2 (distinto al otro).mp4` 261.5–264.8 s | lateral | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 3 | 13.50 | 3.48 | HUMOR | `gameplay mazorcañon.mp4` 13.0–16.9 s | acercamiento | paneo | desplazamiento izq. 0.7; desplazamiento der. 2.3 | barrido |
| 4 | 16.98 | 3.48 | HUMOR | `gameplay mazorcañon.mp4` 16.5–20.4 s | lateral | quieta | zoom 0.15 | disolver |
| 5 | 20.46 | 3.20 | DATO 2 | `Gameplay Nivel Día 2.mp4` 104.0–107.6 s | acercamiento | paneo-izq | desplazamiento izq. 0.7 | circulo |
| 6 | 23.66 | 3.78 | DATO 2 | `Gameplay Nivel Día 2.mp4` 107.2–111.4 s | lateral | quieta | zoom 0.15 | zoom |
| 7 | 27.44 | 2.45 | CIERRE | `Gameplay Nivel Día 2 (distinto al otro).mp4` 200.5–202.9 s | acercamiento | quieta | zoom 0.15 | deslizar-izquierda |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | mazorcañon.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 18.68 s | 21.18 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 25.48 s | 27.98 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | mazorcañon-meme.jpg | 12.86 s | 15.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [390, 520]; esquina sup. izq. [345, 150] |

**Sonidos (18; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | explosion-2.mp3 | 2.50 s | 2.50 s | 2.47 s | 0.03 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=2.5) |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.40 s | 4.40 s | 3.70 s | 0.70 s (whoosh) | 80.0 | en la palabra «trampa» de la voz (t=4.4); NO coincide con ninguna acción |
| DATO 1 | whoosh.mp3 | 0.31 s | 5.43 s | 5.18 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.314); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (pixelar), en el instante del corte |
| DATO 1 | whoosh-sfx-2.mp3 | 5.47 s | 10.59 s | 10.58 s | 0.01 s (seco) | auto | corte a plano 2 (deslizar-derecha), en el instante del corte |
| DATO 1 | explosion.mp3 | 7.00 s | 12.12 s | 12.08 s | 0.04 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=7) |
| DATO 1 | FAHHHHH.mp3 | 7.74 s | 12.86 s | 12.62 s | 0.24 s (seco) | 80.0 | en la palabra «xd» de la voz (t=7.74); coincide con entrada de meme · sonido meme de mazorcañon-meme.jpg · se oye justo al aparecer (silencio inicial de 0.24 s saltado) y +6 dB |
| HUMOR | transition-sfx.mp3 | 0.70 s | 14.20 s | 13.80 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | whoosh.mp3 | 2.30 s | 15.80 s | 15.55 s | 0.25 s (seco) | auto | desplazamiento rápido a la derecha (plano 3) |
| HUMOR | whoosh-sfx-2.mp3 | 3.48 s | 16.98 s | 16.97 s | 0.01 s (seco) | auto | corte a plano 4 (disolver), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 5.18 s | 18.68 s | 18.67 s | 0.01 s (seco) | 80.0 | en la palabra «nunca» de la voz (t=5.18); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| DATO 2 | ddlc-select-sfx.mp3 | 0.26 s | 20.72 s | 20.72 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=0.262); coincide con corte |
| DATO 2 | transition-sfx.mp3 | 3.20 s | 23.66 s | 23.26 s | 0.40 s (seco) | auto | corte a plano 6 (zoom), en el instante del corte |
| DATO 2 | siuuuu-cr7.mp3 | 5.02 s | 25.48 s | 25.47 s | 0.01 s (seco) | 80.0 | en la palabra «nuclear» de la voz (t=5.02); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| CIERRE | whoosh.mp3 | 0.00 s | 27.44 s | 27.19 s | 0.25 s (seco) | auto | corte a plano 7 (deslizar-izquierda), en el instante del corte |
| CIERRE | minecraft-xp.mp3 | 0.92 s | 28.36 s | 27.85 s | 0.51 s (whoosh) | 70.0 | en la palabra «explique» de la voz (t=0.92); NO coincide con ninguna acción |
| CIERRE | iphone-notificacion.mp3 | 1.68 s | 29.12 s | 29.09 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.68); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `gameplay mazorcañon.mp4` 2.5–8.2 s: sin pausa
- DATO 1 · `Gameplay Nivel Día 2 (distinto al otro).mp4` 256.0–265.0 s: sin pausa
- HUMOR · `gameplay mazorcañon.mp4` 13.0–20.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Día 2.mp4` 104.0–111.6 s: sin pausa
- CIERRE · `Gameplay Nivel Día 2 (distinto al otro).mp4` 200.5–203.2 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -3.1 dB · volumen medio: voz -18.9 dB, efectos -25.3 dB, música -24.8 dB.

- Escenas: 5 · duración montada: 29.9 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-14 20:17 UTC

### pvz-003-seta-miedica: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.07 s, total 27.07 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.07 s | ✅ | 27.07 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.07 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 63/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 85 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 9.84, 12.725, 15.3, 17.903, 21.04, 24.055 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 4 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 2 de 0.15 a 2.83 s hasta x2; plano 5 de 0.2 a 3.09 s hasta x1.5; plano 7 de 0.15 a 2.97 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 4 zooms y 5 desplazamientos (2 lentos; 4 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [1] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 18 sonidos; separación mínima 0.63 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 18 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 14.82-17.32 s, miedo.jpg 23.86-26.36 s, bobesponja-meme.jpg 17.72-20.22 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; miedo.jpg: centro [540, 410] (0, -550), tamaño [443, 519]; bobesponja-meme.jpg: centro [540, 410] (0, -550), tamaño [673, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-loco.jpg → awkward.mp3 a 14.82 s; bobesponja-meme.jpg → bruh.mp3 a 17.72 s; miedo.jpg → bruh.mp3 a 23.86 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 18 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -2.9 dB, pico voz -1.5 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.191 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=1.587 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.794 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido minecraft-xp.mp3 con t=3.588 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido cartoon-boing.mp3 con t=1.292 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.79 no coincide con ningún corte, zoom, desplazamiento o meme.
- 9 efectos descartados por quedar a menos de 0.7 s de otro: transition-sfx.mp3 a 8.00 s (corte a plano 1 (barrido), en el instante del corte); transition-sfx.mp3 a 15.30 s (corte a plano 4 (circulo), en el instante del corte); whoosh-sfx-2.mp3 a 17.90 s (corte a plano 5 (deslizar-derecha), en el instante del corte); whoosh.mp3 a 24.05 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 8.70 s (desplazamiento rápido a la izquierda (plano 1)); whoosh.mp3 a 16.00 s (desplazamiento rápido a la derecha (plano 4)); whoosh-wind-sfx.mp3 a 18.10 s (desplazamiento rápido a la izquierda (plano 5)); transition-sfx.mp3 a 21.74 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/003-seta-miedica.mp3`), cortada por escenas; se encontró el 99% de las palabras del guion en el audio. El Short dura lo que la voz (27.07 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `SetasMiedicas.mp4` 26.0–34.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 1.84 | DATO 1 | `Nivel Noche setas Parte2.mp4` 4.2–6.5 s | general | paneo-izq | desplazamiento izq. 0.7 | barrido |
| 2 | 9.84 | 2.88 | HUMOR | `Nivel Noche Setas.mp4` 4.0–7.3 s | lateral | quieta | zoom 0.15 | deslizar-izquierda |
| 3 | 12.72 | 2.58 | HUMOR | `Nivel Noche Setas.mp4` 6.9–9.9 s | acercamiento | paneo | desplazamiento izq. 0.7 | zoom |
| 4 | 15.30 | 2.60 | DATO 2 | `Nivel Noche setas.mp4` 0.0–3.0 s | general | quieta | desplazamiento der. 0.7 | circulo |
| 5 | 17.90 | 3.14 | DATO 2 | `Nivel Noche setas.mp4` 2.6–6.1 s | lateral | paneo-izq | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 6 | 21.04 | 3.02 | CIERRE | `SetasMiedicas.mp4` 8.0–11.4 s | acercamiento | quieta | desplazamiento izq. 0.7 | pixelar |
| 7 | 24.05 | 3.02 | CIERRE | `SetasMiedicas.mp4` 11.0–14.0 s | lateral | quieta | zoom 0.15 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | seta-miedica.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 14.82 s | 17.32 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | miedo.jpg | 23.86 s | 26.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [443, 519]; esquina sup. izq. [319, 151] |
| meme | bobesponja-meme.jpg | 17.72 s | 20.22 s | centro [540, 410] = (0, -550) desde el centro; tamaño [673, 519]; esquina sup. izq. [204, 151] |

**Sonidos (18; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | slip-sfx.mp3 | 2.80 s | 2.80 s | 2.74 s | 0.06 s (seco) | 80.0 | hora fijada en el guion (t=2.8); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.00 s | 4.00 s | 3.30 s | 0.70 s (whoosh) | 80.0 | en la palabra «por» de la voz (t=4); NO coincide con ninguna acción |
| DATO 1 | whoosh.mp3 | 0.19 s | 4.95 s | 4.70 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.191); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 1.59 s | 6.35 s | 6.23 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=1.587); NO coincide con ninguna acción |
| DATO 1 | money-sound-effect.mp3 | 3.70 s | 8.46 s | 7.76 s | 0.70 s (whoosh) | 70.0 | en la palabra «dinero» de la voz (t=3.7); coincide con desplazamiento |
| HUMOR | whoosh-sfx-2.mp3 | 0.00 s | 9.84 s | 9.83 s | 0.01 s (seco) | auto | corte a plano 2 (deslizar-izquierda), en el instante del corte |
| HUMOR | whoosh-wind-sfx.mp3 | 2.88 s | 12.72 s | 12.62 s | 0.11 s (seco) | auto | corte a plano 3 (zoom), en el instante del corte |
| HUMOR | transition.mp3 | 3.58 s | 13.43 s | 13.13 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | awkward.mp3 | 4.98 s | 14.82 s | 14.80 s | 0.02 s (seco) | 80.0 | en la palabra «nadie» de la voz (t=4.98); coincide con entrada de meme · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.02 s saltado) y +6 dB |
| DATO 2 | ddlc-select-sfx.mp3 | 0.21 s | 15.52 s | 15.52 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=0.215); coincide con corte |
| DATO 2 | thud.mp3 | 1.79 s | 17.09 s | 17.06 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.794); NO coincide con ninguna acción |
| extra | bruh.mp3 | 17.72 s | 17.72 s | 17.61 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme bobesponja-meme.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| DATO 2 | minecraft-xp.mp3 | 3.59 s | 18.89 s | 18.38 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=3.588); NO coincide con ninguna acción |
| CIERRE | transition.mp3 | 0.00 s | 21.04 s | 20.75 s | 0.29 s (seco) | auto | corte a plano 6 (pixelar), en el instante del corte |
| CIERRE | cartoon-boing.mp3 | 1.29 s | 22.33 s | 22.33 s | 0.00 s (seco) | 80.0 | hora fijada en el guion (t=1.292); NO coincide con ninguna acción |
| CIERRE | bruh.mp3 | 2.82 s | 23.86 s | 23.75 s | 0.11 s (seco) | 90.0 | en la palabra «lunes» de la voz (t=2.82); coincide con corte · sonido meme de miedo.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | iphone-notificacion.mp3 | 3.79 s | 24.83 s | 24.80 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.79); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `SetasMiedicas.mp4` 26.0–31.4 s: sin pausa
- DATO 1 · `Nivel Noche setas Parte2.mp4` 1.0–6.7 s: sin pausa
- HUMOR · `Nivel Noche Setas.mp4` 4.0–10.1 s: sin pausa
- DATO 2 · `Nivel Noche setas.mp4` 0.0–6.3 s: sin pausa
- CIERRE · `SetasMiedicas.mp4` 8.0–14.3 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -2.9 dB · volumen medio: voz -19.0 dB, efectos -24.9 dB, música -24.5 dB.

- Escenas: 5 · duración montada: 27.1 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-14 20:05 UTC

### pvz-003-seta-miedica: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.07 s, total 27.07 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.07 s | ✅ | 27.07 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.07 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 63/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 85 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 9.84, 12.725, 15.28, 17.903, 21.04, 24.055 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 4 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 2 de 0.15 a 2.83 s hasta x2; plano 5 de 0.2 a 3.09 s hasta x1.5; plano 7 de 0.15 a 2.97 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 4 zooms y 5 desplazamientos (2 lentos; 4 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [1] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 18 sonidos; separación mínima 0.64 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 18 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 14.82-17.32 s, miedo.jpg 23.86-26.36 s, bobesponja-meme.jpg 17.72-20.22 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; miedo.jpg: centro [540, 410] (0, -550), tamaño [443, 519]; bobesponja-meme.jpg: centro [540, 410] (0, -550), tamaño [673, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-loco.jpg → awkward.mp3 a 14.82 s; bobesponja-meme.jpg → bruh.mp3 a 17.72 s; miedo.jpg → bruh.mp3 a 23.86 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1600); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 18 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -2.9 dB, pico voz -1.5 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.191 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=1.587 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.8 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido minecraft-xp.mp3 con t=3.6 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido cartoon-boing.mp3 con t=1.292 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.79 no coincide con ningún corte, zoom, desplazamiento o meme.
- 9 efectos descartados por quedar a menos de 0.7 s de otro: transition-sfx.mp3 a 8.00 s (corte a plano 1 (barrido), en el instante del corte); transition-sfx.mp3 a 15.28 s (corte a plano 4 (circulo), en el instante del corte); whoosh-sfx-2.mp3 a 17.90 s (corte a plano 5 (deslizar-derecha), en el instante del corte); whoosh.mp3 a 24.05 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 8.70 s (desplazamiento rápido a la izquierda (plano 1)); whoosh.mp3 a 15.98 s (desplazamiento rápido a la derecha (plano 4)); whoosh-wind-sfx.mp3 a 18.10 s (desplazamiento rápido a la izquierda (plano 5)); transition-sfx.mp3 a 21.74 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/003-seta-miedica.mp3`), cortada por escenas; se encontró el 99% de las palabras del guion en el audio. El Short dura lo que la voz (27.07 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `SetasMiedicas.mp4` 26.0–34.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 1.84 | DATO 1 | `Nivel Noche setas Parte2.mp4` 4.2–6.5 s | general | paneo-izq | desplazamiento izq. 0.7 | barrido |
| 2 | 9.84 | 2.88 | HUMOR | `Nivel Noche Setas.mp4` 4.0–7.3 s | lateral | quieta | zoom 0.15 | deslizar-izquierda |
| 3 | 12.72 | 2.56 | HUMOR | `Nivel Noche Setas.mp4` 6.9–9.8 s | acercamiento | paneo | desplazamiento izq. 0.7 | zoom |
| 4 | 15.28 | 2.62 | DATO 2 | `Nivel Noche setas.mp4` 0.0–3.0 s | general | quieta | desplazamiento der. 0.7 | circulo |
| 5 | 17.90 | 3.14 | DATO 2 | `Nivel Noche setas.mp4` 2.6–6.2 s | lateral | paneo-izq | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 6 | 21.04 | 3.02 | CIERRE | `SetasMiedicas.mp4` 8.0–11.4 s | acercamiento | quieta | desplazamiento izq. 0.7 | pixelar |
| 7 | 24.05 | 3.02 | CIERRE | `SetasMiedicas.mp4` 11.0–14.0 s | lateral | quieta | zoom 0.15 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | seta-miedica.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 14.82 s | 17.32 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | miedo.jpg | 23.86 s | 26.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [443, 519]; esquina sup. izq. [319, 151] |
| meme | bobesponja-meme.jpg | 17.72 s | 20.22 s | centro [540, 410] = (0, -550) desde el centro; tamaño [673, 519]; esquina sup. izq. [204, 151] |

**Sonidos (18; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | slip-sfx.mp3 | 2.80 s | 2.80 s | 2.74 s | 0.06 s (seco) | 80.0 | hora fijada en el guion (t=2.8); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.00 s | 4.00 s | 3.30 s | 0.70 s (whoosh) | 80.0 | en la palabra «por» de la voz (t=4); NO coincide con ninguna acción |
| DATO 1 | whoosh.mp3 | 0.19 s | 4.95 s | 4.70 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.191); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 1.59 s | 6.35 s | 6.23 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=1.587); NO coincide con ninguna acción |
| DATO 1 | money-sound-effect.mp3 | 3.70 s | 8.46 s | 7.76 s | 0.70 s (whoosh) | 70.0 | en la palabra «dinero» de la voz (t=3.7); coincide con desplazamiento |
| HUMOR | whoosh-sfx-2.mp3 | 0.00 s | 9.84 s | 9.83 s | 0.01 s (seco) | auto | corte a plano 2 (deslizar-izquierda), en el instante del corte |
| HUMOR | whoosh-wind-sfx.mp3 | 2.88 s | 12.72 s | 12.62 s | 0.11 s (seco) | auto | corte a plano 3 (zoom), en el instante del corte |
| HUMOR | transition.mp3 | 3.58 s | 13.43 s | 13.13 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | awkward.mp3 | 4.98 s | 14.82 s | 14.80 s | 0.02 s (seco) | 80.0 | en la palabra «nadie» de la voz (t=4.98); coincide con entrada de meme · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.02 s saltado) y +6 dB |
| DATO 2 | ddlc-select-sfx.mp3 | 0.24 s | 15.52 s | 15.52 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=0.216); coincide con corte · retrasado 0.02 s para no pisar a awkward.mp3 |
| DATO 2 | thud.mp3 | 1.80 s | 17.08 s | 17.05 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.8); NO coincide con ninguna acción |
| extra | bruh.mp3 | 17.72 s | 17.72 s | 17.61 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme bobesponja-meme.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| DATO 2 | minecraft-xp.mp3 | 3.60 s | 18.88 s | 18.37 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=3.6); NO coincide con ninguna acción |
| CIERRE | transition.mp3 | 0.00 s | 21.04 s | 20.75 s | 0.29 s (seco) | auto | corte a plano 6 (pixelar), en el instante del corte |
| CIERRE | cartoon-boing.mp3 | 1.29 s | 22.33 s | 22.33 s | 0.00 s (seco) | 80.0 | hora fijada en el guion (t=1.292); NO coincide con ninguna acción |
| CIERRE | bruh.mp3 | 2.82 s | 23.86 s | 23.75 s | 0.11 s (seco) | 90.0 | en la palabra «lunes» de la voz (t=2.82); coincide con corte · sonido meme de miedo.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | iphone-notificacion.mp3 | 3.79 s | 24.83 s | 24.80 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.79); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `SetasMiedicas.mp4` 26.0–31.4 s: sin pausa
- DATO 1 · `Nivel Noche setas Parte2.mp4` 1.0–6.7 s: sin pausa
- HUMOR · `Nivel Noche Setas.mp4` 4.0–10.0 s: sin pausa
- DATO 2 · `Nivel Noche setas.mp4` 0.0–6.4 s: sin pausa
- CIERRE · `SetasMiedicas.mp4` 8.0–14.3 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -2.9 dB · volumen medio: voz -19.0 dB, efectos -24.9 dB, música -24.5 dB.

- Escenas: 5 · duración montada: 27.1 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-14 19:20 UTC

### pvz-003-seta-miedica: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.07 s, total 27.07 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.07 s | ✅ | 27.07 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.07 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 63/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 82 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 9.84, 12.725, 15.3, 17.903, 21.04, 24.055 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 4 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 2 de 0.15 a 2.83 s hasta x2; plano 5 de 0.2 a 3.09 s hasta x1.5; plano 7 de 0.15 a 2.97 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 4 zooms y 5 desplazamientos (2 lentos; 4 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [1] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 18 sonidos; separación mínima 0.63 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 18 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 14.82-17.32 s, miedo.jpg 23.86-26.36 s, bobesponja-meme.jpg 17.72-20.22 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; miedo.jpg: centro [540, 410] (0, -550), tamaño [443, 519]; bobesponja-meme.jpg: centro [540, 410] (0, -550), tamaño [673, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-loco.jpg → awkward.mp3 a 14.82 s; bobesponja-meme.jpg → bruh.mp3 a 17.72 s; miedo.jpg → bruh.mp3 a 23.86 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 18 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -2.9 dB, pico voz -1.5 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.191 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=1.587 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.794 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido minecraft-xp.mp3 con t=3.588 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido cartoon-boing.mp3 con t=1.292 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.79 no coincide con ningún corte, zoom, desplazamiento o meme.
- 9 efectos descartados por quedar a menos de 0.7 s de otro: transition-sfx.mp3 a 8.00 s (corte a plano 1 (barrido), en el instante del corte); transition-sfx.mp3 a 15.30 s (corte a plano 4 (circulo), en el instante del corte); whoosh-sfx-2.mp3 a 17.90 s (corte a plano 5 (deslizar-derecha), en el instante del corte); whoosh.mp3 a 24.05 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 8.70 s (desplazamiento rápido a la izquierda (plano 1)); whoosh.mp3 a 16.00 s (desplazamiento rápido a la derecha (plano 4)); whoosh-wind-sfx.mp3 a 18.10 s (desplazamiento rápido a la izquierda (plano 5)); transition-sfx.mp3 a 21.74 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/003-seta-miedica.mp3`), cortada por escenas; se encontró el 99% de las palabras del guion en el audio. El Short dura lo que la voz (27.07 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `SetasMiedicas.mp4` 26.0–34.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 1.84 | DATO 1 | `Nivel Noche setas Parte2.mp4` 4.2–6.5 s | general | paneo-izq | desplazamiento izq. 0.7 | barrido |
| 2 | 9.84 | 2.88 | HUMOR | `Nivel Noche Setas.mp4` 4.0–7.3 s | lateral | quieta | zoom 0.15 | deslizar-izquierda |
| 3 | 12.72 | 2.58 | HUMOR | `Nivel Noche Setas.mp4` 6.9–9.9 s | acercamiento | paneo | desplazamiento izq. 0.7 | zoom |
| 4 | 15.30 | 2.60 | DATO 2 | `Nivel Noche setas.mp4` 0.0–3.0 s | general | quieta | desplazamiento der. 0.7 | circulo |
| 5 | 17.90 | 3.14 | DATO 2 | `Nivel Noche setas.mp4` 2.6–6.1 s | lateral | paneo-izq | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 6 | 21.04 | 3.02 | CIERRE | `SetasMiedicas.mp4` 8.0–11.4 s | acercamiento | quieta | desplazamiento izq. 0.7 | pixelar |
| 7 | 24.05 | 3.02 | CIERRE | `SetasMiedicas.mp4` 11.0–14.0 s | lateral | quieta | zoom 0.15 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | seta-miedica.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 14.82 s | 17.32 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | miedo.jpg | 23.86 s | 26.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [443, 519]; esquina sup. izq. [319, 151] |
| meme | bobesponja-meme.jpg | 17.72 s | 20.22 s | centro [540, 410] = (0, -550) desde el centro; tamaño [673, 519]; esquina sup. izq. [204, 151] |

**Sonidos (18; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | slip-sfx.mp3 | 2.80 s | 2.80 s | 2.74 s | 0.06 s (seco) | 80.0 | hora fijada en el guion (t=2.8); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.00 s | 4.00 s | 3.30 s | 0.70 s (whoosh) | 80.0 | en la palabra «por» de la voz (t=4); NO coincide con ninguna acción |
| DATO 1 | whoosh.mp3 | 0.19 s | 4.95 s | 4.70 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.191); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 1.59 s | 6.35 s | 6.23 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=1.587); NO coincide con ninguna acción |
| DATO 1 | money-sound-effect.mp3 | 3.70 s | 8.46 s | 7.76 s | 0.70 s (whoosh) | 70.0 | en la palabra «dinero» de la voz (t=3.7); coincide con desplazamiento |
| HUMOR | whoosh-sfx-2.mp3 | 0.00 s | 9.84 s | 9.83 s | 0.01 s (seco) | auto | corte a plano 2 (deslizar-izquierda), en el instante del corte |
| HUMOR | whoosh-wind-sfx.mp3 | 2.88 s | 12.72 s | 12.62 s | 0.11 s (seco) | auto | corte a plano 3 (zoom), en el instante del corte |
| HUMOR | transition.mp3 | 3.58 s | 13.43 s | 13.13 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | awkward.mp3 | 4.98 s | 14.82 s | 14.80 s | 0.02 s (seco) | 80.0 | en la palabra «nadie» de la voz (t=4.98); coincide con entrada de meme · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.02 s saltado) y +6 dB |
| DATO 2 | ddlc-select-sfx.mp3 | 0.21 s | 15.52 s | 15.52 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=0.215); coincide con corte |
| DATO 2 | thud.mp3 | 1.79 s | 17.09 s | 17.06 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.794); NO coincide con ninguna acción |
| extra | bruh.mp3 | 17.72 s | 17.72 s | 17.61 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme bobesponja-meme.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| DATO 2 | minecraft-xp.mp3 | 3.59 s | 18.89 s | 18.38 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=3.588); NO coincide con ninguna acción |
| CIERRE | transition.mp3 | 0.00 s | 21.04 s | 20.75 s | 0.29 s (seco) | auto | corte a plano 6 (pixelar), en el instante del corte |
| CIERRE | cartoon-boing.mp3 | 1.29 s | 22.33 s | 22.33 s | 0.00 s (seco) | 80.0 | hora fijada en el guion (t=1.292); NO coincide con ninguna acción |
| CIERRE | bruh.mp3 | 2.82 s | 23.86 s | 23.75 s | 0.11 s (seco) | 90.0 | en la palabra «lunes» de la voz (t=2.82); coincide con corte · sonido meme de miedo.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | iphone-notificacion.mp3 | 3.79 s | 24.83 s | 24.80 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.79); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `SetasMiedicas.mp4` 26.0–31.4 s: sin pausa
- DATO 1 · `Nivel Noche setas Parte2.mp4` 1.0–6.7 s: sin pausa
- HUMOR · `Nivel Noche Setas.mp4` 4.0–10.1 s: sin pausa
- DATO 2 · `Nivel Noche setas.mp4` 0.0–6.3 s: sin pausa
- CIERRE · `SetasMiedicas.mp4` 8.0–14.3 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -2.9 dB · volumen medio: voz -19.0 dB, efectos -24.9 dB, música -24.5 dB.

- Escenas: 5 · duración montada: 27.1 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-14 18:29 UTC

### pvz-002-jalapeno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.63 s, total 27.63 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.61 s | ✅ | 27.63 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.63 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 71/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 92 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 11.12, 13.74, 16.36, 19.48, 22.6, 25.105 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 3.07 s hasta x2; plano 3 de 0.2 a 2.57 s hasta x1.5; plano 5 de 0.15 a 3.07 s hasta x2; plano 7 de 0.15 a 2.46 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 21 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 21 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 13.64-16.14 s, señor-cangrejo-dinero.jpg 24.32-26.82 s, patricio-tonto.jpg 10.18-12.68 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; señor-cangrejo-dinero.jpg: centro [540, 410] (0, -550), tamaño [566, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | patricio-tonto.jpg → FAHHHHH.mp3 a 10.18 s; calamardo-loco.jpg → oh-my-gooood.mp3 a 13.64 s; señor-cangrejo-dinero.jpg → money-sound-effect.mp3 a 24.32 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 21 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -1.9 dB, pico voz -1.5 dB |

**Avisos:**
- Nombre distinto en Drive: pedido 'jalapeno.png', encontrado 'jalapeño.png' en pvz/recursos/recortes
- Plano 0 (GANCHO): el clip solo tiene 8.0s desde 28.3 y hacen falta 8.4s; se congela el último fotograma.
- Escena GANCHO: el sonido flash-bang-meme.mp3 con t=3.594 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena GANCHO: el sonido wrong-answer.mp3 con t=3.933 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.3 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido bobesponja-fail.mp3 con t=4.061 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido ddlc-select-sfx.mp3 con t=1.17 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido michaeljackson-heee.mp3 con t=4.836 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.221 no coincide con ningún corte, zoom, desplazamiento o meme.
- 4 efectos descartados por quedar a menos de 0.7 s de otro: whoosh-wind-sfx.mp3 a 13.74 s (corte a plano 3 (deslizar-derecha), en el instante del corte); transition.mp3 a 13.94 s (desplazamiento rápido a la izquierda (plano 3)); whoosh.mp3 a 17.06 s (desplazamiento rápido a la izquierda (plano 4)); transition.mp3 a 23.30 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/002-jalapeno.mp3`), cortada por escenas; se encontró el 96% de las palabras del guion en el audio. El Short dura lo que la voz (27.61 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Jalapeño 2.mp4` 28.3–36.7 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 3.12 | DATO 1 | `Gameplay Nivel Final.mp4` 99.4–102.9 s | lateral | quieta | zoom 0.15 | circulo |
| 2 | 11.12 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 11.0–14.0 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 13.74 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 13.6–16.6 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 4 | 16.36 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 9.5–13.0 s | lateral | paneo-izq | desplazamiento izq. 0.7 | pixelar |
| 5 | 19.48 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 12.6–16.1 s | acercamiento | quieta | zoom 0.15 | disolver |
| 6 | 22.60 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 0.5–3.4 s | general | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 7 | 25.11 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 3.0–5.5 s | lateral | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | jalapeno.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 13.64 s | 16.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | señor-cangrejo-dinero.jpg | 24.32 s | 26.82 s | centro [540, 410] = (0, -550) desde el centro; tamaño [566, 519]; esquina sup. izq. [257, 151] |
| meme | patricio-tonto.jpg | 10.18 s | 12.68 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (21; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| GANCHO | explosion.mp3 | 3.70 s | 3.70 s | 3.66 s | 0.04 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=3.7) |
| GANCHO | flash-bang-meme.mp3 | 4.40 s | 4.40 s | 3.70 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=3.594); NO coincide con ninguna acción · retrasado 0.81 s para no pisar a explosion.mp3 |
| GANCHO | wrong-answer.mp3 | 5.10 s | 5.10 s | 4.60 s | 0.50 s (whoosh) | 70.0 | hora fijada en el guion (t=3.933); NO coincide con ninguna acción · retrasado 0.47 s para no pisar a explosion.mp3 · retrasado 0.70 s para no pisar a flash-bang-meme.mp3 |
| DATO 1 | whoosh.mp3 | 0.68 s | 5.80 s | 5.55 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.3); NO coincide con ninguna acción · retrasado 0.38 s para no pisar a wrong-answer.mp3 |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| DATO 1 | explosion-2.mp3 | 4.30 s | 9.42 s | 9.39 s | 0.03 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=4.3) |
| DATO 1 | FAHHHHH.mp3 | 5.06 s | 10.18 s | 9.94 s | 0.24 s (seco) | 80.0 | en la palabra «luego» de la voz (t=5.06); coincide con entrada de meme · sonido meme de patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.24 s saltado) y +6 dB |
| HUMOR | whoosh.mp3 | 0.00 s | 11.12 s | 10.87 s | 0.25 s (seco) | auto | corte a plano 2 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 11.82 s | 11.81 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| HUMOR | oh-my-gooood.mp3 | 2.52 s | 13.64 s | 13.63 s | 0.01 s (whoosh) | 80.0 | en la palabra «arde» de la voz (t=2.52); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| HUMOR | bobesponja-fail.mp3 | 4.06 s | 15.18 s | 15.17 s | 0.01 s (seco) | 70.0 | hora fijada en el guion (t=4.061); NO coincide con ninguna acción |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 16.36 s | 15.96 s | 0.40 s (seco) | auto | corte a plano 4 (pixelar), en el instante del corte |
| DATO 2 | ddlc-select-sfx.mp3 | 1.17 s | 17.53 s | 17.53 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=1.17); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 3.12 s | 19.48 s | 19.47 s | 0.01 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | michaeljackson-heee.mp3 | 4.84 s | 21.20 s | 20.69 s | 0.51 s (seco) | 80.0 | hora fijada en el guion (t=4.836); NO coincide con ninguna acción |
| CIERRE | whoosh-wind-sfx.mp3 | 0.00 s | 22.60 s | 22.49 s | 0.11 s (seco) | auto | corte a plano 6 (deslizar-izquierda), en el instante del corte |
| CIERRE | money-sound-effect.mp3 | 1.72 s | 24.32 s | 24.25 s | 0.07 s (whoosh) | 70.0 | en la palabra «soles» de la voz (t=1.72); coincide con entrada de meme · sonido meme de señor-cangrejo-dinero.jpg · se oye justo al aparecer (silencio inicial de 0.07 s saltado) y +6 dB |
| CIERRE | transition-sfx.mp3 | 2.50 s | 25.11 s | 24.70 s | 0.40 s (seco) | auto | corte a plano 7 (zoom), en el instante del corte |
| CIERRE | iphone-notificacion.mp3 | 3.22 s | 25.82 s | 25.79 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.221); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Jalapeño 2.mp4` 28.3–34.0 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 96.5–103.1 s: sin pausa
- HUMOR · `Gameplay Jalapeño 2.mp4` 11.0–16.8 s: sin pausa
- DATO 2 · `Gameplay Techo.mp4` 9.5–16.3 s: sin pausa
- CIERRE · `Gameplay Jalapeño 2.mp4` 0.5–5.8 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -1.9 dB · volumen medio: voz -19.0 dB, efectos -20.7 dB, música -24.2 dB.

- Escenas: 5 · duración montada: 27.6 s · voz: usuario

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/pvz-002-jalapeno


#### 2026-12-13 21:52 UTC

### pvz-002-jalapeno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.63 s, total 27.63 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.61 s | ✅ | 27.63 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.63 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 71/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 92 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 11.12, 13.74, 16.36, 19.48, 22.6, 25.105 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 3.07 s hasta x2; plano 3 de 0.2 a 2.57 s hasta x1.5; plano 5 de 0.15 a 3.07 s hasta x2; plano 7 de 0.15 a 2.46 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 21 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 21 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 13.64-16.14 s, señor-cangrejo-dinero.jpg 24.32-26.82 s, patricio-tonto.jpg 10.18-12.68 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; señor-cangrejo-dinero.jpg: centro [540, 410] (0, -550), tamaño [566, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | patricio-tonto.jpg → FAHHHHH.mp3 a 10.18 s; calamardo-loco.jpg → oh-my-gooood.mp3 a 13.64 s; señor-cangrejo-dinero.jpg → money-sound-effect.mp3 a 24.32 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 21 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.85) |
| Los efectos no tapan la voz | ✅ | pico efectos -1.9 dB, pico voz -1.5 dB |

**Avisos:**
- Nombre distinto en Drive: pedido 'jalapeno.png', encontrado 'jalapeño.png' en pvz/recursos/recortes
- Plano 0 (GANCHO): el clip solo tiene 8.0s desde 28.3 y hacen falta 8.4s; se congela el último fotograma.
- Escena GANCHO: el sonido flash-bang-meme.mp3 con t=3.594 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena GANCHO: el sonido wrong-answer.mp3 con t=3.933 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.3 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido bobesponja-fail.mp3 con t=4.061 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido ddlc-select-sfx.mp3 con t=1.17 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido michaeljackson-heee.mp3 con t=4.836 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.221 no coincide con ningún corte, zoom, desplazamiento o meme.
- 4 efectos descartados por quedar a menos de 0.7 s de otro: whoosh-wind-sfx.mp3 a 13.74 s (corte a plano 3 (deslizar-derecha), en el instante del corte); transition.mp3 a 13.94 s (desplazamiento rápido a la izquierda (plano 3)); whoosh.mp3 a 17.06 s (desplazamiento rápido a la izquierda (plano 4)); transition.mp3 a 23.30 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/002-jalapeno.mp3`), cortada por escenas; se encontró el 96% de las palabras del guion en el audio. El Short dura lo que la voz (27.61 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Jalapeño 2.mp4` 28.3–36.7 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 3.12 | DATO 1 | `Gameplay Nivel Final.mp4` 99.4–102.9 s | lateral | quieta | zoom 0.15 | circulo |
| 2 | 11.12 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 11.0–14.0 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 13.74 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 13.6–16.6 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 4 | 16.36 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 9.5–13.0 s | lateral | paneo-izq | desplazamiento izq. 0.7 | pixelar |
| 5 | 19.48 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 12.6–16.1 s | acercamiento | quieta | zoom 0.15 | disolver |
| 6 | 22.60 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 0.5–3.4 s | general | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 7 | 25.11 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 3.0–5.5 s | lateral | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | jalapeno.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 13.64 s | 16.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | señor-cangrejo-dinero.jpg | 24.32 s | 26.82 s | centro [540, 410] = (0, -550) desde el centro; tamaño [566, 519]; esquina sup. izq. [257, 151] |
| meme | patricio-tonto.jpg | 10.18 s | 12.68 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (21; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| GANCHO | explosion.mp3 | 3.70 s | 3.70 s | 3.66 s | 0.04 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=3.7) |
| GANCHO | flash-bang-meme.mp3 | 4.40 s | 4.40 s | 3.70 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=3.594); NO coincide con ninguna acción · retrasado 0.81 s para no pisar a explosion.mp3 |
| GANCHO | wrong-answer.mp3 | 5.10 s | 5.10 s | 4.60 s | 0.50 s (whoosh) | 70.0 | hora fijada en el guion (t=3.933); NO coincide con ninguna acción · retrasado 0.47 s para no pisar a explosion.mp3 · retrasado 0.70 s para no pisar a flash-bang-meme.mp3 |
| DATO 1 | whoosh.mp3 | 0.68 s | 5.80 s | 5.55 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.3); NO coincide con ninguna acción · retrasado 0.38 s para no pisar a wrong-answer.mp3 |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| DATO 1 | explosion-2.mp3 | 4.30 s | 9.42 s | 9.39 s | 0.03 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=4.3) |
| DATO 1 | FAHHHHH.mp3 | 5.06 s | 10.18 s | 9.94 s | 0.24 s (seco) | 80.0 | en la palabra «luego» de la voz (t=5.06); coincide con entrada de meme · sonido meme de patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.24 s saltado) y +6 dB |
| HUMOR | whoosh.mp3 | 0.00 s | 11.12 s | 10.87 s | 0.25 s (seco) | auto | corte a plano 2 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 11.82 s | 11.81 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| HUMOR | oh-my-gooood.mp3 | 2.52 s | 13.64 s | 13.63 s | 0.01 s (whoosh) | 80.0 | en la palabra «arde» de la voz (t=2.52); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| HUMOR | bobesponja-fail.mp3 | 4.06 s | 15.18 s | 15.17 s | 0.01 s (seco) | 70.0 | hora fijada en el guion (t=4.061); NO coincide con ninguna acción |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 16.36 s | 15.96 s | 0.40 s (seco) | auto | corte a plano 4 (pixelar), en el instante del corte |
| DATO 2 | ddlc-select-sfx.mp3 | 1.17 s | 17.53 s | 17.53 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=1.17); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 3.12 s | 19.48 s | 19.47 s | 0.01 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | michaeljackson-heee.mp3 | 4.84 s | 21.20 s | 20.69 s | 0.51 s (seco) | 80.0 | hora fijada en el guion (t=4.836); NO coincide con ninguna acción |
| CIERRE | whoosh-wind-sfx.mp3 | 0.00 s | 22.60 s | 22.49 s | 0.11 s (seco) | auto | corte a plano 6 (deslizar-izquierda), en el instante del corte |
| CIERRE | money-sound-effect.mp3 | 1.72 s | 24.32 s | 24.25 s | 0.07 s (whoosh) | 70.0 | en la palabra «soles» de la voz (t=1.72); coincide con entrada de meme · sonido meme de señor-cangrejo-dinero.jpg · se oye justo al aparecer (silencio inicial de 0.07 s saltado) y +6 dB |
| CIERRE | transition-sfx.mp3 | 2.50 s | 25.11 s | 24.70 s | 0.40 s (seco) | auto | corte a plano 7 (zoom), en el instante del corte |
| CIERRE | iphone-notificacion.mp3 | 3.22 s | 25.82 s | 25.79 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.221); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Jalapeño 2.mp4` 28.3–34.0 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 96.5–103.1 s: sin pausa
- HUMOR · `Gameplay Jalapeño 2.mp4` 11.0–16.8 s: sin pausa
- DATO 2 · `Gameplay Techo.mp4` 9.5–16.3 s: sin pausa
- CIERRE · `Gameplay Jalapeño 2.mp4` 0.5–5.8 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz -1.9 dB · volumen medio: voz -19.0 dB, efectos -20.7 dB, música -24.2 dB.

- Escenas: 5 · duración montada: 27.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 21:44 UTC

### pvz-002-jalapeno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.63 s, total 27.63 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.61 s | ✅ | 27.63 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.63 s |
| El audio no está en silencio | ✅ | volumen medio -16.2 dB, máximo -0.6 dB |
| El audio no satura | ✅ | máximo -0.6 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 71/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 92 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 11.12, 13.74, 16.36, 19.48, 22.6, 25.105 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 3.07 s hasta x2; plano 3 de 0.2 a 2.57 s hasta x1.5; plano 5 de 0.15 a 3.07 s hasta x2; plano 7 de 0.15 a 2.46 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 21 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 21 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 13.64-16.14 s, señor-cangrejo-dinero.jpg 24.32-26.82 s, patricio-tonto.jpg 10.18-12.68 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; señor-cangrejo-dinero.jpg: centro [540, 410] (0, -550), tamaño [566, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | patricio-tonto.jpg → FAHHHHH.mp3 a 10.18 s; calamardo-loco.jpg → oh-my-gooood.mp3 a 13.64 s; señor-cangrejo-dinero.jpg → money-sound-effect.mp3 a 24.32 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 21 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.65) |
| Los efectos no tapan la voz | ⚠️ | pico efectos 0.0 dB, pico voz -1.5 dB |

**Avisos:**
- Nombre distinto en Drive: pedido 'jalapeno.png', encontrado 'jalapeño.png' en pvz/recursos/recortes
- Plano 0 (GANCHO): el clip solo tiene 8.0s desde 28.3 y hacen falta 8.4s; se congela el último fotograma.
- Escena GANCHO: el sonido flash-bang-meme.mp3 con t=3.594 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena GANCHO: el sonido wrong-answer.mp3 con t=3.933 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.3 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido bobesponja-fail.mp3 con t=4.061 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido ddlc-select-sfx.mp3 con t=1.17 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido michaeljackson-heee.mp3 con t=4.836 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.221 no coincide con ningún corte, zoom, desplazamiento o meme.
- 4 efectos descartados por quedar a menos de 0.7 s de otro: whoosh-wind-sfx.mp3 a 13.74 s (corte a plano 3 (deslizar-derecha), en el instante del corte); transition.mp3 a 13.94 s (desplazamiento rápido a la izquierda (plano 3)); whoosh.mp3 a 17.06 s (desplazamiento rápido a la izquierda (plano 4)); transition.mp3 a 23.30 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/002-jalapeno.mp3`), cortada por escenas; se encontró el 96% de las palabras del guion en el audio. El Short dura lo que la voz (27.61 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Jalapeño 2.mp4` 28.3–36.7 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 3.12 | DATO 1 | `Gameplay Nivel Final.mp4` 99.4–102.9 s | lateral | quieta | zoom 0.15 | circulo |
| 2 | 11.12 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 11.0–14.0 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 13.74 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 13.6–16.6 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 4 | 16.36 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 9.5–13.0 s | lateral | paneo-izq | desplazamiento izq. 0.7 | pixelar |
| 5 | 19.48 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 12.6–16.1 s | acercamiento | quieta | zoom 0.15 | disolver |
| 6 | 22.60 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 0.5–3.4 s | general | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 7 | 25.11 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 3.0–5.5 s | lateral | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | jalapeno.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 13.64 s | 16.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | señor-cangrejo-dinero.jpg | 24.32 s | 26.82 s | centro [540, 410] = (0, -550) desde el centro; tamaño [566, 519]; esquina sup. izq. [257, 151] |
| meme | patricio-tonto.jpg | 10.18 s | 12.68 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (21; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| GANCHO | explosion.mp3 | 3.70 s | 3.70 s | 3.66 s | 0.04 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=3.7) |
| GANCHO | flash-bang-meme.mp3 | 4.40 s | 4.40 s | 3.70 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=3.594); NO coincide con ninguna acción · retrasado 0.81 s para no pisar a explosion.mp3 |
| GANCHO | wrong-answer.mp3 | 5.10 s | 5.10 s | 4.60 s | 0.50 s (whoosh) | 70.0 | hora fijada en el guion (t=3.933); NO coincide con ninguna acción · retrasado 0.47 s para no pisar a explosion.mp3 · retrasado 0.70 s para no pisar a flash-bang-meme.mp3 |
| DATO 1 | whoosh.mp3 | 0.68 s | 5.80 s | 5.55 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.3); NO coincide con ninguna acción · retrasado 0.38 s para no pisar a wrong-answer.mp3 |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| DATO 1 | explosion-2.mp3 | 4.30 s | 9.42 s | 9.39 s | 0.03 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=4.3) |
| DATO 1 | FAHHHHH.mp3 | 5.06 s | 10.18 s | 9.94 s | 0.24 s (seco) | 80.0 | en la palabra «luego» de la voz (t=5.06); coincide con entrada de meme · sonido meme de patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.24 s saltado) y +6 dB |
| HUMOR | whoosh.mp3 | 0.00 s | 11.12 s | 10.87 s | 0.25 s (seco) | auto | corte a plano 2 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 11.82 s | 11.81 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| HUMOR | oh-my-gooood.mp3 | 2.52 s | 13.64 s | 13.63 s | 0.01 s (whoosh) | 80.0 | en la palabra «arde» de la voz (t=2.52); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| HUMOR | bobesponja-fail.mp3 | 4.06 s | 15.18 s | 15.17 s | 0.01 s (seco) | 70.0 | hora fijada en el guion (t=4.061); NO coincide con ninguna acción |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 16.36 s | 15.96 s | 0.40 s (seco) | auto | corte a plano 4 (pixelar), en el instante del corte |
| DATO 2 | ddlc-select-sfx.mp3 | 1.17 s | 17.53 s | 17.53 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=1.17); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 3.12 s | 19.48 s | 19.47 s | 0.01 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | michaeljackson-heee.mp3 | 4.84 s | 21.20 s | 20.69 s | 0.51 s (seco) | 80.0 | hora fijada en el guion (t=4.836); NO coincide con ninguna acción |
| CIERRE | whoosh-wind-sfx.mp3 | 0.00 s | 22.60 s | 22.49 s | 0.11 s (seco) | auto | corte a plano 6 (deslizar-izquierda), en el instante del corte |
| CIERRE | money-sound-effect.mp3 | 1.72 s | 24.32 s | 24.25 s | 0.07 s (whoosh) | 70.0 | en la palabra «soles» de la voz (t=1.72); coincide con entrada de meme · sonido meme de señor-cangrejo-dinero.jpg · se oye justo al aparecer (silencio inicial de 0.07 s saltado) y +6 dB |
| CIERRE | transition-sfx.mp3 | 2.50 s | 25.11 s | 24.70 s | 0.40 s (seco) | auto | corte a plano 7 (zoom), en el instante del corte |
| CIERRE | iphone-notificacion.mp3 | 3.22 s | 25.82 s | 25.79 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.221); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Jalapeño 2.mp4` 28.3–34.0 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 96.5–103.1 s: sin pausa
- HUMOR · `Gameplay Jalapeño 2.mp4` 11.0–16.8 s: sin pausa
- DATO 2 · `Gameplay Techo.mp4` 9.5–16.3 s: sin pausa
- CIERRE · `Gameplay Jalapeño 2.mp4` 0.5–5.8 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz 0.0 dB · volumen medio: voz -19.0 dB, efectos -14.6 dB, música -26.5 dB.

- Escenas: 5 · duración montada: 27.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 21:35 UTC

### pvz-002-jalapeno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.63 s, total 27.63 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.61 s | ✅ | 27.63 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.63 s |
| El audio no está en silencio | ✅ | volumen medio -16.3 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 71/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 92 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 11.12, 13.74, 16.36, 19.48, 22.6, 25.105 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 3.07 s hasta x2; plano 3 de 0.2 a 2.57 s hasta x1.5; plano 5 de 0.15 a 3.07 s hasta x2; plano 7 de 0.15 a 2.46 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 21 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 21 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 13.64-16.14 s, señor-cangrejo-dinero.jpg 24.32-26.82 s, patricio-tonto.jpg 10.18-12.68 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; señor-cangrejo-dinero.jpg: centro [540, 410] (0, -550), tamaño [566, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | patricio-tonto.jpg → FAHHHHH.mp3 a 10.18 s; calamardo-loco.jpg → oh-my-gooood.mp3 a 13.64 s; señor-cangrejo-dinero.jpg → money-sound-effect.mp3 a 24.32 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 21 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.5) |
| Los efectos no tapan la voz | ⚠️ | pico efectos 0.0 dB, pico voz -1.5 dB |

**Avisos:**
- Nombre distinto en Drive: pedido 'jalapeno.png', encontrado 'jalapeño.png' en pvz/recursos/recortes
- Plano 0 (GANCHO): el clip solo tiene 8.0s desde 28.3 y hacen falta 8.4s; se congela el último fotograma.
- Escena GANCHO: el sonido flash-bang-meme.mp3 con t=3.594 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena GANCHO: el sonido wrong-answer.mp3 con t=3.933 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.3 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido bobesponja-fail.mp3 con t=4.061 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido ddlc-select-sfx.mp3 con t=1.17 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido michaeljackson-heee.mp3 con t=4.836 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.221 no coincide con ningún corte, zoom, desplazamiento o meme.
- 4 efectos descartados por quedar a menos de 0.7 s de otro: whoosh-wind-sfx.mp3 a 13.74 s (corte a plano 3 (deslizar-derecha), en el instante del corte); transition.mp3 a 13.94 s (desplazamiento rápido a la izquierda (plano 3)); whoosh.mp3 a 17.06 s (desplazamiento rápido a la izquierda (plano 4)); transition.mp3 a 23.30 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/002-jalapeno.mp3`), cortada por escenas; se encontró el 96% de las palabras del guion en el audio. El Short dura lo que la voz (27.61 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Jalapeño 2.mp4` 28.3–36.7 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 3.12 | DATO 1 | `Gameplay Nivel Final.mp4` 99.4–102.9 s | lateral | quieta | zoom 0.15 | circulo |
| 2 | 11.12 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 11.0–14.0 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 13.74 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 13.6–16.6 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 4 | 16.36 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 9.5–13.0 s | lateral | paneo-izq | desplazamiento izq. 0.7 | pixelar |
| 5 | 19.48 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 12.6–16.1 s | acercamiento | quieta | zoom 0.15 | disolver |
| 6 | 22.60 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 0.5–3.4 s | general | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 7 | 25.11 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 3.0–5.5 s | lateral | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | jalapeno.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 13.64 s | 16.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | señor-cangrejo-dinero.jpg | 24.32 s | 26.82 s | centro [540, 410] = (0, -550) desde el centro; tamaño [566, 519]; esquina sup. izq. [257, 151] |
| meme | patricio-tonto.jpg | 10.18 s | 12.68 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (21; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| GANCHO | explosion.mp3 | 3.70 s | 3.70 s | 3.66 s | 0.04 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=3.7) |
| GANCHO | flash-bang-meme.mp3 | 4.40 s | 4.40 s | 3.70 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=3.594); NO coincide con ninguna acción · retrasado 0.81 s para no pisar a explosion.mp3 |
| GANCHO | wrong-answer.mp3 | 5.10 s | 5.10 s | 4.60 s | 0.50 s (whoosh) | 70.0 | hora fijada en el guion (t=3.933); NO coincide con ninguna acción · retrasado 0.47 s para no pisar a explosion.mp3 · retrasado 0.70 s para no pisar a flash-bang-meme.mp3 |
| DATO 1 | whoosh.mp3 | 0.68 s | 5.80 s | 5.55 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.3); NO coincide con ninguna acción · retrasado 0.38 s para no pisar a wrong-answer.mp3 |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| DATO 1 | explosion-2.mp3 | 4.30 s | 9.42 s | 9.39 s | 0.03 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=4.3) |
| DATO 1 | FAHHHHH.mp3 | 5.06 s | 10.18 s | 9.94 s | 0.24 s (seco) | 80.0 | en la palabra «luego» de la voz (t=5.06); coincide con entrada de meme · sonido meme de patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.24 s saltado) y +6 dB |
| HUMOR | whoosh.mp3 | 0.00 s | 11.12 s | 10.87 s | 0.25 s (seco) | auto | corte a plano 2 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 11.82 s | 11.81 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| HUMOR | oh-my-gooood.mp3 | 2.52 s | 13.64 s | 13.63 s | 0.01 s (whoosh) | 80.0 | en la palabra «arde» de la voz (t=2.52); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| HUMOR | bobesponja-fail.mp3 | 4.06 s | 15.18 s | 15.17 s | 0.01 s (seco) | 70.0 | hora fijada en el guion (t=4.061); NO coincide con ninguna acción |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 16.36 s | 15.96 s | 0.40 s (seco) | auto | corte a plano 4 (pixelar), en el instante del corte |
| DATO 2 | ddlc-select-sfx.mp3 | 1.17 s | 17.53 s | 17.53 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=1.17); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 3.12 s | 19.48 s | 19.47 s | 0.01 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | michaeljackson-heee.mp3 | 4.84 s | 21.20 s | 20.69 s | 0.51 s (seco) | 80.0 | hora fijada en el guion (t=4.836); NO coincide con ninguna acción |
| CIERRE | whoosh-wind-sfx.mp3 | 0.00 s | 22.60 s | 22.49 s | 0.11 s (seco) | auto | corte a plano 6 (deslizar-izquierda), en el instante del corte |
| CIERRE | money-sound-effect.mp3 | 1.72 s | 24.32 s | 24.25 s | 0.07 s (whoosh) | 70.0 | en la palabra «soles» de la voz (t=1.72); coincide con entrada de meme · sonido meme de señor-cangrejo-dinero.jpg · se oye justo al aparecer (silencio inicial de 0.07 s saltado) y +6 dB |
| CIERRE | transition-sfx.mp3 | 2.50 s | 25.11 s | 24.70 s | 0.40 s (seco) | auto | corte a plano 7 (zoom), en el instante del corte |
| CIERRE | iphone-notificacion.mp3 | 3.22 s | 25.82 s | 25.79 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.221); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Jalapeño 2.mp4` 28.3–34.0 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 96.5–103.1 s: sin pausa
- HUMOR · `Gameplay Jalapeño 2.mp4` 11.0–16.8 s: sin pausa
- DATO 2 · `Gameplay Techo.mp4` 9.5–16.3 s: sin pausa
- CIERRE · `Gameplay Jalapeño 2.mp4` 0.5–5.8 s: sin pausa

Mezcla: pico de voz -1.5 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 27.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 21:20 UTC

### pvz-002-jalapeno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.63 s, total 27.63 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.61 s | ✅ | 27.63 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.63 s |
| El audio no está en silencio | ✅ | volumen medio -16.3 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 71/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 92 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 11.12, 13.74, 16.36, 19.48, 22.6, 25.105 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 3.07 s hasta x2; plano 3 de 0.2 a 2.57 s hasta x1.5; plano 5 de 0.15 a 3.07 s hasta x2; plano 7 de 0.15 a 2.46 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 21 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 21 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 13.64-16.14 s, señor-cangrejo-dinero.jpg 24.3-26.8 s, patricio-tonto.jpg 10.18-12.68 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; señor-cangrejo-dinero.jpg: centro [540, 410] (0, -550), tamaño [566, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | patricio-tonto.jpg → FAHHHHH.mp3 a 10.18 s; calamardo-loco.jpg → oh-my-gooood.mp3 a 13.64 s; señor-cangrejo-dinero.jpg → money-sound-effect.mp3 a 24.3 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 21 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.5) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Nombre distinto en Drive: pedido 'jalapeno.png', encontrado 'jalapeño.png' en pvz/recursos/recortes
- Plano 0 (GANCHO): el clip solo tiene 8.0s desde 28.3 y hacen falta 8.4s; se congela el último fotograma.
- Escena GANCHO: el sonido flash-bang-meme.mp3 con t=3.594 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena GANCHO: el sonido wrong-answer.mp3 con t=3.933 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.3 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido bobesponja-fail.mp3 con t=4.061 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido ddlc-select-sfx.mp3 con t=1.17 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido michaeljackson-heee.mp3 con t=4.836 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.221 no coincide con ningún corte, zoom, desplazamiento o meme.
- 4 efectos descartados por quedar a menos de 0.7 s de otro: whoosh-wind-sfx.mp3 a 13.74 s (corte a plano 3 (deslizar-derecha), en el instante del corte); transition.mp3 a 13.94 s (desplazamiento rápido a la izquierda (plano 3)); whoosh.mp3 a 17.06 s (desplazamiento rápido a la izquierda (plano 4)); transition.mp3 a 23.30 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/002-jalapeno.mp3`), cortada por escenas; se encontró el 96% de las palabras del guion en el audio. El Short dura lo que la voz (27.61 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Jalapeño 2.mp4` 28.3–36.7 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 3.12 | DATO 1 | `Gameplay Nivel Final.mp4` 99.4–102.9 s | lateral | quieta | zoom 0.15 | circulo |
| 2 | 11.12 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 11.0–14.0 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 13.74 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 13.6–16.6 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 4 | 16.36 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 9.5–13.0 s | lateral | paneo-izq | desplazamiento izq. 0.7 | pixelar |
| 5 | 19.48 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 12.6–16.1 s | acercamiento | quieta | zoom 0.15 | disolver |
| 6 | 22.60 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 0.5–3.4 s | general | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 7 | 25.11 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 3.0–5.5 s | lateral | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | jalapeno.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 13.64 s | 16.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | señor-cangrejo-dinero.jpg | 24.30 s | 26.80 s | centro [540, 410] = (0, -550) desde el centro; tamaño [566, 519]; esquina sup. izq. [257, 151] |
| meme | patricio-tonto.jpg | 10.18 s | 12.68 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (21; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| GANCHO | explosion.mp3 | 3.70 s | 3.70 s | 3.66 s | 0.04 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=3.7) |
| GANCHO | flash-bang-meme.mp3 | 4.40 s | 4.40 s | 3.70 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=3.594); NO coincide con ninguna acción · retrasado 0.81 s para no pisar a explosion.mp3 |
| GANCHO | wrong-answer.mp3 | 5.10 s | 5.10 s | 4.60 s | 0.50 s (whoosh) | 70.0 | hora fijada en el guion (t=3.933); NO coincide con ninguna acción · retrasado 0.47 s para no pisar a explosion.mp3 · retrasado 0.70 s para no pisar a flash-bang-meme.mp3 |
| DATO 1 | whoosh.mp3 | 0.68 s | 5.80 s | 5.55 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.3); NO coincide con ninguna acción · retrasado 0.38 s para no pisar a wrong-answer.mp3 |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| DATO 1 | explosion-2.mp3 | 4.30 s | 9.42 s | 9.39 s | 0.03 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=4.3) |
| DATO 1 | FAHHHHH.mp3 | 5.06 s | 10.18 s | 9.94 s | 0.24 s (seco) | 80.0 | en la palabra «luego» de la voz (t=5.06); coincide con entrada de meme · sonido meme de patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.24 s saltado) y +6 dB |
| HUMOR | whoosh.mp3 | 0.00 s | 11.12 s | 10.87 s | 0.25 s (seco) | auto | corte a plano 2 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 11.82 s | 11.81 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| HUMOR | oh-my-gooood.mp3 | 2.52 s | 13.64 s | 13.63 s | 0.01 s (whoosh) | 80.0 | en la palabra «arde» de la voz (t=2.52); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| HUMOR | bobesponja-fail.mp3 | 4.06 s | 15.18 s | 15.17 s | 0.01 s (seco) | 70.0 | hora fijada en el guion (t=4.061); NO coincide con ninguna acción |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 16.36 s | 15.96 s | 0.40 s (seco) | auto | corte a plano 4 (pixelar), en el instante del corte |
| DATO 2 | ddlc-select-sfx.mp3 | 1.17 s | 17.53 s | 17.53 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=1.17); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 3.12 s | 19.48 s | 19.47 s | 0.01 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | michaeljackson-heee.mp3 | 4.84 s | 21.20 s | 20.69 s | 0.51 s (seco) | 80.0 | hora fijada en el guion (t=4.836); NO coincide con ninguna acción |
| CIERRE | whoosh-wind-sfx.mp3 | 0.00 s | 22.60 s | 22.49 s | 0.11 s (seco) | auto | corte a plano 6 (deslizar-izquierda), en el instante del corte |
| CIERRE | money-sound-effect.mp3 | 1.70 s | 24.30 s | 24.23 s | 0.07 s (whoosh) | 70.0 | en la palabra «soles» de la voz (t=1.7); coincide con entrada de meme · sonido meme de señor-cangrejo-dinero.jpg · se oye justo al aparecer (silencio inicial de 0.07 s saltado) y +6 dB |
| CIERRE | transition-sfx.mp3 | 2.50 s | 25.11 s | 24.70 s | 0.40 s (seco) | auto | corte a plano 7 (zoom), en el instante del corte |
| CIERRE | iphone-notificacion.mp3 | 3.22 s | 25.82 s | 25.79 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.221); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Jalapeño 2.mp4` 28.3–34.0 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 96.5–103.1 s: sin pausa
- HUMOR · `Gameplay Jalapeño 2.mp4` 11.0–16.8 s: sin pausa
- DATO 2 · `Gameplay Techo.mp4` 9.5–16.3 s: sin pausa
- CIERRE · `Gameplay Jalapeño 2.mp4` 0.5–5.8 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 27.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 21:08 UTC

### pvz-002-jalapeno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.63 s, total 27.63 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.61 s | ✅ | 27.63 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.63 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 71/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 92 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 11.12, 13.74, 16.36, 19.48, 22.6, 25.105 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 3.07 s hasta x2; plano 3 de 0.2 a 2.57 s hasta x1.5; plano 5 de 0.15 a 3.07 s hasta x2; plano 7 de 0.15 a 2.46 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 22 sonidos; separación mínima 0.14 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 22 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 13.64-16.14 s, señor-cangrejo-dinero.jpg 24.32-26.82 s, patricio-tonto.jpg 17.39-19.89 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; señor-cangrejo-dinero.jpg: centro [540, 410] (0, -550), tamaño [566, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-loco.jpg → oh-my-gooood.mp3 a 13.64 s; patricio-tonto.jpg → bruh.mp3 a 17.39 s; señor-cangrejo-dinero.jpg → money-sound-effect.mp3 a 24.32 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 22 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.5) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Nombre distinto en Drive: pedido 'jalapeno.png', encontrado 'jalapeño.png' en pvz/recursos/recortes
- Plano 0 (GANCHO): el clip solo tiene 8.0s desde 28.3 y hacen falta 8.4s; se congela el último fotograma.
- Escena GANCHO: el sonido flash-bang-meme.mp3 con t=3.594 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena GANCHO: el sonido wrong-answer.mp3 con t=3.933 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.3 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido FAHHHHH.mp3 con t=5.06 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido bobesponja-fail.mp3 con t=4.061 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido michaeljackson-heee.mp3 con t=4.836 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.221 no coincide con ningún corte, zoom, desplazamiento o meme.
- 4 efectos descartados por quedar a menos de 0.7 s de otro: whoosh-wind-sfx.mp3 a 13.74 s (corte a plano 3 (deslizar-derecha), en el instante del corte); transition.mp3 a 13.94 s (desplazamiento rápido a la izquierda (plano 3)); whoosh.mp3 a 17.06 s (desplazamiento rápido a la izquierda (plano 4)); transition.mp3 a 23.30 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/002-jalapeno.mp3`), cortada por escenas; se encontró el 96% de las palabras del guion en el audio. El Short dura lo que la voz (27.61 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Jalapeño 2.mp4` 28.3–36.7 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 3.12 | DATO 1 | `Gameplay Nivel Final.mp4` 99.4–102.9 s | lateral | quieta | zoom 0.15 | circulo |
| 2 | 11.12 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 11.0–14.0 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 13.74 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 13.6–16.6 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 4 | 16.36 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 9.5–13.0 s | lateral | paneo-izq | desplazamiento izq. 0.7 | pixelar |
| 5 | 19.48 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 12.6–16.1 s | acercamiento | quieta | zoom 0.15 | disolver |
| 6 | 22.60 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 0.5–3.4 s | general | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 7 | 25.11 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 3.0–5.5 s | lateral | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | jalapeno.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 13.64 s | 16.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | señor-cangrejo-dinero.jpg | 24.32 s | 26.82 s | centro [540, 410] = (0, -550) desde el centro; tamaño [566, 519]; esquina sup. izq. [257, 151] |
| meme | patricio-tonto.jpg | 17.39 s | 19.89 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (22; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| GANCHO | explosion.mp3 | 3.70 s | 3.70 s | 3.66 s | 0.04 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=3.7) |
| GANCHO | flash-bang-meme.mp3 | 4.40 s | 4.40 s | 3.70 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=3.594); NO coincide con ninguna acción · retrasado 0.81 s para no pisar a explosion.mp3 |
| GANCHO | wrong-answer.mp3 | 5.10 s | 5.10 s | 4.60 s | 0.50 s (whoosh) | 70.0 | hora fijada en el guion (t=3.933); NO coincide con ninguna acción · retrasado 0.47 s para no pisar a explosion.mp3 · retrasado 0.70 s para no pisar a flash-bang-meme.mp3 |
| DATO 1 | whoosh.mp3 | 0.68 s | 5.80 s | 5.55 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.3); NO coincide con ninguna acción · retrasado 0.38 s para no pisar a wrong-answer.mp3 |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| DATO 1 | explosion-2.mp3 | 4.30 s | 9.42 s | 9.39 s | 0.03 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=4.3) |
| DATO 1 | FAHHHHH.mp3 | 5.06 s | 10.18 s | 9.94 s | 0.24 s (seco) | 80.0 | en la palabra «luego» de la voz (t=5.06); NO coincide con ninguna acción |
| HUMOR | whoosh.mp3 | 0.00 s | 11.12 s | 10.87 s | 0.25 s (seco) | auto | corte a plano 2 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 11.82 s | 11.81 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| HUMOR | oh-my-gooood.mp3 | 2.52 s | 13.64 s | 13.63 s | 0.01 s (whoosh) | 80.0 | en la palabra «arde» de la voz (t=2.52); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| HUMOR | bobesponja-fail.mp3 | 4.06 s | 15.18 s | 15.17 s | 0.01 s (seco) | 70.0 | hora fijada en el guion (t=4.061); NO coincide con ninguna acción |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 16.36 s | 15.96 s | 0.40 s (seco) | auto | corte a plano 4 (pixelar), en el instante del corte |
| extra | bruh.mp3 | 17.39 s | 17.39 s | 17.28 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| DATO 2 | ddlc-select-sfx.mp3 | 1.17 s | 17.53 s | 17.53 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=1.17); coincide con entrada de meme |
| DATO 2 | whoosh-sfx-2.mp3 | 3.12 s | 19.48 s | 19.47 s | 0.01 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | michaeljackson-heee.mp3 | 4.84 s | 21.20 s | 20.69 s | 0.51 s (seco) | 80.0 | hora fijada en el guion (t=4.836); NO coincide con ninguna acción |
| CIERRE | whoosh-wind-sfx.mp3 | 0.00 s | 22.60 s | 22.49 s | 0.11 s (seco) | auto | corte a plano 6 (deslizar-izquierda), en el instante del corte |
| CIERRE | money-sound-effect.mp3 | 1.72 s | 24.32 s | 24.25 s | 0.07 s (whoosh) | 70.0 | en la palabra «soles» de la voz (t=1.72); coincide con entrada de meme · sonido meme de señor-cangrejo-dinero.jpg · se oye justo al aparecer (silencio inicial de 0.07 s saltado) y +6 dB |
| CIERRE | transition-sfx.mp3 | 2.50 s | 25.11 s | 24.70 s | 0.40 s (seco) | auto | corte a plano 7 (zoom), en el instante del corte |
| CIERRE | iphone-notificacion.mp3 | 3.22 s | 25.82 s | 25.79 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.221); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Jalapeño 2.mp4` 28.3–34.0 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 96.5–103.1 s: sin pausa
- HUMOR · `Gameplay Jalapeño 2.mp4` 11.0–16.8 s: sin pausa
- DATO 2 · `Gameplay Techo.mp4` 9.5–16.3 s: sin pausa
- CIERRE · `Gameplay Jalapeño 2.mp4` 0.5–5.8 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 27.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 21:00 UTC

### pvz-002-jalapeno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.63 s, total 27.63 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.61 s | ✅ | 27.63 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.63 s |
| El audio no está en silencio | ✅ | volumen medio -16.4 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 71/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 92 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 11.12, 13.74, 16.36, 19.48, 22.6, 25.105 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 3.07 s hasta x2; plano 3 de 0.2 a 2.57 s hasta x1.5; plano 5 de 0.15 a 3.07 s hasta x2; plano 7 de 0.15 a 2.46 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 21 sonidos; separación mínima 0.18 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 21 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 13.64-16.14 s, señor-cangrejo-dinero.jpg 24.3-26.8 s, patricio-tonto.jpg 9.25-11.75 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; señor-cangrejo-dinero.jpg: centro [540, 410] (0, -550), tamaño [566, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | patricio-tonto.jpg → FAHHHHH.mp3 a 9.245 s; calamardo-loco.jpg → oh-my-gooood.mp3 a 13.64 s; señor-cangrejo-dinero.jpg → money-sound-effect.mp3 a 24.3 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 21 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.5) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Nombre distinto en Drive: pedido 'jalapeno.png', encontrado 'jalapeño.png' en pvz/recursos/recortes
- Plano 0 (GANCHO): el clip solo tiene 8.0s desde 28.3 y hacen falta 8.4s; se congela el último fotograma.
- Escena GANCHO: el sonido flash-bang-meme.mp3 con t=3.594 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena GANCHO: el sonido wrong-answer.mp3 con t=3.933 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.3 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido bobesponja-fail.mp3 con t=4.061 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido ddlc-select-sfx.mp3 con t=1.17 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido michaeljackson-heee.mp3 con t=4.836 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.221 no coincide con ningún corte, zoom, desplazamiento o meme.
- 4 efectos descartados por quedar a menos de 0.7 s de otro: whoosh-wind-sfx.mp3 a 13.74 s (corte a plano 3 (deslizar-derecha), en el instante del corte); transition.mp3 a 13.94 s (desplazamiento rápido a la izquierda (plano 3)); whoosh.mp3 a 17.06 s (desplazamiento rápido a la izquierda (plano 4)); transition.mp3 a 23.30 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/002-jalapeno.mp3`), cortada por escenas; se encontró el 96% de las palabras del guion en el audio. El Short dura lo que la voz (27.61 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Jalapeño 2.mp4` 28.3–36.7 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 3.12 | DATO 1 | `Gameplay Nivel Final.mp4` 99.4–102.9 s | lateral | quieta | zoom 0.15 | circulo |
| 2 | 11.12 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 11.0–14.0 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 13.74 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 13.6–16.6 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 4 | 16.36 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 9.5–13.0 s | lateral | paneo-izq | desplazamiento izq. 0.7 | pixelar |
| 5 | 19.48 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 12.6–16.1 s | acercamiento | quieta | zoom 0.15 | disolver |
| 6 | 22.60 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 0.5–3.4 s | general | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 7 | 25.11 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 3.0–5.5 s | lateral | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | jalapeno.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 13.64 s | 16.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | señor-cangrejo-dinero.jpg | 24.30 s | 26.80 s | centro [540, 410] = (0, -550) desde el centro; tamaño [566, 519]; esquina sup. izq. [257, 151] |
| meme | patricio-tonto.jpg | 9.25 s | 11.75 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (21; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| GANCHO | explosion.mp3 | 3.70 s | 3.70 s | 3.66 s | 0.04 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=3.7) |
| GANCHO | flash-bang-meme.mp3 | 4.40 s | 4.40 s | 3.70 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=3.594); NO coincide con ninguna acción · retrasado 0.81 s para no pisar a explosion.mp3 |
| GANCHO | wrong-answer.mp3 | 5.10 s | 5.10 s | 4.60 s | 0.50 s (whoosh) | 70.0 | hora fijada en el guion (t=3.933); NO coincide con ninguna acción · retrasado 0.47 s para no pisar a explosion.mp3 · retrasado 0.70 s para no pisar a flash-bang-meme.mp3 |
| DATO 1 | whoosh.mp3 | 0.68 s | 5.80 s | 5.55 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.3); NO coincide con ninguna acción · retrasado 0.38 s para no pisar a wrong-answer.mp3 |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| DATO 1 | FAHHHHH.mp3 | 4.12 s | 9.24 s | 9.01 s | 0.24 s (seco) | 80.0 | hora fijada en el guion (t=4.125); coincide con entrada de meme · sonido meme de patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.24 s saltado) y +6 dB |
| DATO 1 | explosion-2.mp3 | 4.30 s | 9.42 s | 9.39 s | 0.03 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=4.3) |
| HUMOR | whoosh.mp3 | 0.00 s | 11.12 s | 10.87 s | 0.25 s (seco) | auto | corte a plano 2 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 11.82 s | 11.81 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| HUMOR | oh-my-gooood.mp3 | 2.52 s | 13.64 s | 13.63 s | 0.01 s (whoosh) | 80.0 | en la palabra «arde» de la voz (t=2.52); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| HUMOR | bobesponja-fail.mp3 | 4.06 s | 15.18 s | 15.17 s | 0.01 s (seco) | 70.0 | hora fijada en el guion (t=4.061); NO coincide con ninguna acción |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 16.36 s | 15.96 s | 0.40 s (seco) | auto | corte a plano 4 (pixelar), en el instante del corte |
| DATO 2 | ddlc-select-sfx.mp3 | 1.17 s | 17.53 s | 17.53 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=1.17); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 3.12 s | 19.48 s | 19.47 s | 0.01 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | michaeljackson-heee.mp3 | 4.84 s | 21.20 s | 20.69 s | 0.51 s (seco) | 80.0 | hora fijada en el guion (t=4.836); NO coincide con ninguna acción |
| CIERRE | whoosh-wind-sfx.mp3 | 0.00 s | 22.60 s | 22.49 s | 0.11 s (seco) | auto | corte a plano 6 (deslizar-izquierda), en el instante del corte |
| CIERRE | money-sound-effect.mp3 | 1.70 s | 24.30 s | 24.23 s | 0.07 s (whoosh) | 70.0 | en la palabra «soles» de la voz (t=1.7); coincide con entrada de meme · sonido meme de señor-cangrejo-dinero.jpg · se oye justo al aparecer (silencio inicial de 0.07 s saltado) y +6 dB |
| CIERRE | transition-sfx.mp3 | 2.50 s | 25.11 s | 24.70 s | 0.40 s (seco) | auto | corte a plano 7 (zoom), en el instante del corte |
| CIERRE | iphone-notificacion.mp3 | 3.22 s | 25.82 s | 25.79 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.221); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Jalapeño 2.mp4` 28.3–34.0 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 96.5–103.1 s: sin pausa
- HUMOR · `Gameplay Jalapeño 2.mp4` 11.0–16.8 s: sin pausa
- DATO 2 · `Gameplay Techo.mp4` 9.5–16.3 s: sin pausa
- CIERRE · `Gameplay Jalapeño 2.mp4` 0.5–5.8 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 27.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 20:49 UTC

### pvz-002-jalapeno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.63 s, total 27.63 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.61 s | ✅ | 27.63 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.63 s |
| El audio no está en silencio | ✅ | volumen medio -16.6 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 71/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 92 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 11.12, 13.74, 16.36, 19.48, 22.6, 25.105 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 3.07 s hasta x2; plano 3 de 0.2 a 2.57 s hasta x1.5; plano 5 de 0.15 a 3.07 s hasta x2; plano 7 de 0.15 a 2.46 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [1] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 19 sonidos; separación mínima 0.62 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 19 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 13.64-16.14 s, señor-cangrejo-dinero.jpg 24.3-26.8 s, patricio-tonto.jpg 9.25-11.75 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; señor-cangrejo-dinero.jpg: centro [540, 410] (0, -550), tamaño [566, 519]; patricio-tonto.jpg: centro [540, 410] (0, -550), tamaño [429, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | patricio-tonto.jpg → FAHHHHH.mp3 a 9.245 s; calamardo-loco.jpg → oh-my-gooood.mp3 a 13.64 s; señor-cangrejo-dinero.jpg → money-sound-effect.mp3 a 24.3 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 19 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.5) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Nombre distinto en Drive: pedido 'jalapeno.png', encontrado 'jalapeño.png' en pvz/recursos/recortes
- Plano 0 (GANCHO): el clip solo tiene 8.0s desde 28.3 y hacen falta 8.4s; se congela el último fotograma.
- Escena GANCHO: el sonido flash-bang-meme.mp3 con t=3.594 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena GANCHO: el sonido wrong-answer.mp3 con t=3.933 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.3 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido bobesponja-fail.mp3 con t=4.061 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido ddlc-select-sfx.mp3 con t=1.17 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido michaeljackson-heee.mp3 con t=4.836 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.221 no coincide con ningún corte, zoom, desplazamiento o meme.
- 6 efectos descartados por quedar a menos de 0.7 s de otro: transition-sfx.mp3 a 8.00 s (corte a plano 1 (circulo), en el instante del corte); whoosh-wind-sfx.mp3 a 13.74 s (corte a plano 3 (deslizar-derecha), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); transition.mp3 a 13.94 s (desplazamiento rápido a la izquierda (plano 3)); whoosh.mp3 a 17.06 s (desplazamiento rápido a la izquierda (plano 4)); transition.mp3 a 23.30 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/002-jalapeno.mp3`), cortada por escenas; se encontró el 96% de las palabras del guion en el audio. El Short dura lo que la voz (27.61 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Jalapeño 2.mp4` 28.3–36.7 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 3.12 | DATO 1 | `Gameplay Nivel Final.mp4` 99.4–102.9 s | lateral | quieta | zoom 0.15 | circulo |
| 2 | 11.12 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 11.0–14.0 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 13.74 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 13.6–16.6 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 4 | 16.36 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 9.5–13.0 s | lateral | paneo-izq | desplazamiento izq. 0.7 | pixelar |
| 5 | 19.48 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 12.6–16.1 s | acercamiento | quieta | zoom 0.15 | disolver |
| 6 | 22.60 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 0.5–3.4 s | general | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 7 | 25.11 | 2.50 | CIERRE | `Gameplay Jalapeño 2.mp4` 3.0–5.5 s | lateral | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | jalapeno.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 13.64 s | 16.14 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | señor-cangrejo-dinero.jpg | 24.30 s | 26.80 s | centro [540, 410] = (0, -550) desde el centro; tamaño [566, 519]; esquina sup. izq. [257, 151] |
| meme | patricio-tonto.jpg | 9.25 s | 11.75 s | centro [540, 410] = (0, -550) desde el centro; tamaño [429, 519]; esquina sup. izq. [326, 151] |

**Sonidos (19; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | flash-bang-meme.mp3 | 3.59 s | 3.59 s | 2.89 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=3.594); NO coincide con ninguna acción |
| GANCHO | explosion.mp3 | 4.29 s | 4.29 s | 4.25 s | 0.04 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=3.7) · retrasado 0.59 s para no pisar a flash-bang-meme.mp3 |
| GANCHO | wrong-answer.mp3 | 4.99 s | 4.99 s | 4.49 s | 0.50 s (whoosh) | 70.0 | hora fijada en el guion (t=3.933); NO coincide con ninguna acción · retrasado 1.06 s para no pisar a explosion.mp3 |
| DATO 1 | whoosh.mp3 | 0.57 s | 5.69 s | 5.44 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.3); NO coincide con ninguna acción · retrasado 0.27 s para no pisar a wrong-answer.mp3 |
| DATO 1 | explosion-2.mp3 | 3.50 s | 8.62 s | 8.59 s | 0.03 s (seco) | 80.0 | con la explosión que se ve en el vídeo (t=3.5) |
| DATO 1 | FAHHHHH.mp3 | 4.12 s | 9.24 s | 9.01 s | 0.24 s (seco) | 80.0 | hora fijada en el guion (t=4.125); coincide con entrada de meme · sonido meme de patricio-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.24 s saltado) y +6 dB |
| HUMOR | whoosh.mp3 | 0.00 s | 11.12 s | 10.87 s | 0.25 s (seco) | auto | corte a plano 2 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 11.82 s | 11.81 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| HUMOR | oh-my-gooood.mp3 | 2.52 s | 13.64 s | 13.63 s | 0.01 s (whoosh) | 80.0 | en la palabra «arde» de la voz (t=2.52); coincide con corte · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| HUMOR | bobesponja-fail.mp3 | 4.06 s | 15.18 s | 15.17 s | 0.01 s (seco) | 70.0 | hora fijada en el guion (t=4.061); NO coincide con ninguna acción |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 16.36 s | 15.96 s | 0.40 s (seco) | auto | corte a plano 4 (pixelar), en el instante del corte |
| DATO 2 | ddlc-select-sfx.mp3 | 1.17 s | 17.53 s | 17.53 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=1.17); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 3.12 s | 19.48 s | 19.47 s | 0.01 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | michaeljackson-heee.mp3 | 4.84 s | 21.20 s | 20.69 s | 0.51 s (seco) | 80.0 | hora fijada en el guion (t=4.836); NO coincide con ninguna acción |
| CIERRE | whoosh-wind-sfx.mp3 | 0.00 s | 22.60 s | 22.49 s | 0.11 s (seco) | auto | corte a plano 6 (deslizar-izquierda), en el instante del corte |
| CIERRE | money-sound-effect.mp3 | 1.70 s | 24.30 s | 24.23 s | 0.07 s (whoosh) | 70.0 | en la palabra «soles» de la voz (t=1.7); coincide con entrada de meme · sonido meme de señor-cangrejo-dinero.jpg · se oye justo al aparecer (silencio inicial de 0.07 s saltado) y +6 dB |
| CIERRE | transition-sfx.mp3 | 2.50 s | 25.11 s | 24.70 s | 0.40 s (seco) | auto | corte a plano 7 (zoom), en el instante del corte |
| CIERRE | iphone-notificacion.mp3 | 3.22 s | 25.82 s | 25.79 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.221); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Jalapeño 2.mp4` 28.3–34.0 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 96.5–103.1 s: sin pausa
- HUMOR · `Gameplay Jalapeño 2.mp4` 11.0–16.8 s: sin pausa
- DATO 2 · `Gameplay Techo.mp4` 9.5–16.3 s: sin pausa
- CIERRE · `Gameplay Jalapeño 2.mp4` 0.5–5.8 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 27.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 20:37 UTC

### pvz-002-jalapeno: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 27.63 s, total 27.63 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 27.63 s | ✅ | 27.63 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 27.63 s |
| El audio no está en silencio | ✅ | volumen medio -16.2 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 71/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 92 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 11.12, 13.74, 16.36, 19.48, 22.6, 25.115 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 3.07 s hasta x2; plano 3 de 0.2 a 2.57 s hasta x1.5; plano 5 de 0.15 a 3.07 s hasta x2; plano 7 de 0.15 a 2.47 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 21 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 21 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-loco.jpg 13.08-15.58 s, señor-cangrejo-dinero.jpg 23.68-26.18 s, calamardo-gigachad.jpg 9.25-11.75 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-loco.jpg: centro [540, 410] (0, -550), tamaño [693, 519]; señor-cangrejo-dinero.jpg: centro [540, 410] (0, -550), tamaño [566, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-gigachad.jpg → FAHHHHH.mp3 a 9.245 s; calamardo-loco.jpg → oh-my-gooood.mp3 a 13.085 s; señor-cangrejo-dinero.jpg → money-sound-effect.mp3 a 23.678 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 21 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.5) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Nombre distinto en Drive: pedido 'jalapeno.png', encontrado 'jalapeño.png' en pvz/recursos/recortes
- Plano 0 (GANCHO): el clip solo tiene 8.0s desde 28.3 y hacen falta 8.4s; se congela el último fotograma.
- Escena GANCHO: el sonido flash-bang-meme.mp3 con t=3.594 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena GANCHO: el sonido wrong-answer.mp3 con t=3.933 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido whoosh.mp3 con t=0.3 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido explosion-2.mp3 con t=1.65 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena HUMOR: el sonido bobesponja-fail.mp3 con t=4.061 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido ddlc-select-sfx.mp3 con t=1.17 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido michaeljackson-heee.mp3 con t=4.836 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=3.234 no coincide con ningún corte, zoom, desplazamiento o meme.
- 4 efectos descartados por quedar a menos de 0.7 s de otro: whoosh-wind-sfx.mp3 a 13.74 s (corte a plano 3 (deslizar-derecha), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 17.06 s (desplazamiento rápido a la izquierda (plano 4)); transition.mp3 a 23.30 s (desplazamiento rápido a la izquierda (plano 6))

- Voz: la grabada por el usuario (`voces/pvz/002-jalapeno.mp3`), cortada por escenas; se encontró el 96% de las palabras del guion en el audio. El Short dura lo que la voz (27.63 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Jalapeño 2.mp4` 28.3–36.7 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 3.12 | DATO 1 | `Gameplay Nivel Final.mp4` 100.9–104.4 s | lateral | quieta | zoom 0.15 | circulo |
| 2 | 11.12 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 11.0–14.0 s | acercamiento | paneo | desplazamiento der. 0.7 | barrido |
| 3 | 13.74 | 2.62 | HUMOR | `Gameplay Jalapeño 2.mp4` 13.6–16.6 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | deslizar-derecha |
| 4 | 16.36 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 9.5–13.0 s | lateral | paneo-izq | desplazamiento izq. 0.7 | pixelar |
| 5 | 19.48 | 3.12 | DATO 2 | `Gameplay Techo.mp4` 12.6–16.1 s | acercamiento | quieta | zoom 0.15 | disolver |
| 6 | 22.60 | 2.52 | CIERRE | `Gameplay Jalapeño 2.mp4` 0.5–3.4 s | general | paneo | desplazamiento izq. 0.7 | deslizar-izquierda |
| 7 | 25.11 | 2.52 | CIERRE | `Gameplay Jalapeño 2.mp4` 3.0–5.5 s | lateral | quieta | zoom 0.15 | zoom |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | jalapeno.png | 0.10 s | 3.00 s |  |
| meme | calamardo-loco.jpg | 13.08 s | 15.58 s | centro [540, 410] = (0, -550) desde el centro; tamaño [693, 519]; esquina sup. izq. [194, 151] |
| meme | señor-cangrejo-dinero.jpg | 23.68 s | 26.18 s | centro [540, 410] = (0, -550) desde el centro; tamaño [566, 519]; esquina sup. izq. [257, 151] |
| meme | calamardo-gigachad.jpg | 9.25 s | 11.75 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |

**Sonidos (21; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | explosion.mp3 | 3.13 s | 3.13 s | 3.09 s | 0.04 s (seco) | 80.0 | hora fijada en el guion (t=3.127); coincide con zoom |
| GANCHO | flash-bang-meme.mp3 | 3.83 s | 3.83 s | 3.13 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=3.594); NO coincide con ninguna acción · retrasado 0.23 s para no pisar a explosion.mp3 |
| GANCHO | wrong-answer.mp3 | 4.53 s | 4.53 s | 4.03 s | 0.50 s (whoosh) | 70.0 | hora fijada en el guion (t=3.933); NO coincide con ninguna acción · retrasado 0.59 s para no pisar a flash-bang-meme.mp3 |
| DATO 1 | whoosh.mp3 | 0.30 s | 5.42 s | 5.17 s | 0.25 s (seco) | 70.0 | hora fijada en el guion (t=0.3); NO coincide con ninguna acción |
| DATO 1 | explosion-2.mp3 | 1.65 s | 6.77 s | 6.74 s | 0.03 s (seco) | 80.0 | hora fijada en el guion (t=1.65); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.88 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (circulo), en el instante del corte |
| DATO 1 | FAHHHHH.mp3 | 4.12 s | 9.24 s | 9.01 s | 0.24 s (seco) | 80.0 | hora fijada en el guion (t=4.125); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.24 s saltado) y +6 dB |
| HUMOR | whoosh.mp3 | 0.00 s | 11.12 s | 10.87 s | 0.25 s (seco) | auto | corte a plano 2 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 11.82 s | 11.81 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| HUMOR | oh-my-gooood.mp3 | 1.97 s | 13.09 s | 13.07 s | 0.01 s (whoosh) | 80.0 | hora fijada en el guion (t=1.965); coincide con entrada de meme · sonido meme de calamardo-loco.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| HUMOR | transition.mp3 | 2.82 s | 13.94 s | 13.65 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | bobesponja-fail.mp3 | 4.06 s | 15.18 s | 15.17 s | 0.01 s (seco) | 70.0 | hora fijada en el guion (t=4.061); NO coincide con ninguna acción |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 16.36 s | 15.96 s | 0.40 s (seco) | auto | corte a plano 4 (pixelar), en el instante del corte |
| DATO 2 | ddlc-select-sfx.mp3 | 1.17 s | 17.53 s | 17.53 s | 0.00 s (seco) | 70.0 | hora fijada en el guion (t=1.17); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 3.12 s | 19.48 s | 19.47 s | 0.01 s (seco) | auto | corte a plano 5 (disolver), en el instante del corte |
| DATO 2 | michaeljackson-heee.mp3 | 4.84 s | 21.20 s | 20.69 s | 0.51 s (seco) | 80.0 | hora fijada en el guion (t=4.836); NO coincide con ninguna acción |
| CIERRE | whoosh-wind-sfx.mp3 | 0.00 s | 22.60 s | 22.49 s | 0.11 s (seco) | auto | corte a plano 6 (deslizar-izquierda), en el instante del corte |
| CIERRE | money-sound-effect.mp3 | 1.08 s | 23.68 s | 23.61 s | 0.07 s (whoosh) | 70.0 | hora fijada en el guion (t=1.078); coincide con entrada de meme · sonido meme de señor-cangrejo-dinero.jpg · se oye justo al aparecer (silencio inicial de 0.07 s saltado) y +6 dB |
| CIERRE | transition-sfx.mp3 | 2.52 s | 25.11 s | 24.71 s | 0.40 s (seco) | auto | corte a plano 7 (zoom), en el instante del corte |
| CIERRE | iphone-notificacion.mp3 | 3.23 s | 25.83 s | 25.80 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=3.234); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Jalapeño 2.mp4` 28.3–34.0 s: sin pausa
- DATO 1 · `Gameplay Nivel Final.mp4` 98.0–104.6 s: sin pausa
- HUMOR · `Gameplay Jalapeño 2.mp4` 11.0–16.8 s: sin pausa
- DATO 2 · `Gameplay Techo.mp4` 9.5–16.3 s: sin pausa
- CIERRE · `Gameplay Jalapeño 2.mp4` 0.5–5.8 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 27.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 20:06 UTC

### pvz-002-lanzaguisantes-nuez: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 30.57 s, total 30.57 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 30.57 s | ✅ | 30.57 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 30.57 s |
| El audio no está en silencio | ✅ | volumen medio -15.9 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 124/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12.7, 15.302, 18.08, 20.81, 23.54, 27.055 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 4.65 s hasta x2; plano 4 de 0.2 a 2.68 s hasta x1.5; plano 6 de 0.15 a 3.47 s hasta x2; plano 7 de 0.15 a 3.47 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [6] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 18 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 18 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 17.12-19.62 s, calamardo-gigachad.jpg 22.86-25.36 s, bobesponja-fracasado.jpg 26.92-29.42 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 17.12 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 22.86 s; bobesponja-fracasado.jpg → bruh.mp3 a 26.92 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 18 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.5) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4.529 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=0.507 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido slap-hard.mp3 con t=4.056 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.706 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=2.41 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=6.026 no coincide con ningún corte, zoom, desplazamiento o meme.
- 5 efectos descartados por quedar a menos de 0.7 s de otro: transition.mp3 a 23.54 s (corte a plano 6 (deslizar-derecha), en el instante del corte); transition-sfx.mp3 a 27.05 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); transition.mp3 a 16.00 s (desplazamiento rápido a la derecha (plano 3)); whoosh.mp3 a 18.28 s (desplazamiento rápido a la izquierda (plano 4))

- Voz: la grabada por el usuario (`voces/pvz/002-lanzaguisantes-nuez.mp3`), cortada por escenas; se encontró el 99% de las palabras del guion en el audio. El Short dura lo que la voz (30.57 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 136.0–144.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.70 | DATO 1 | `Gameplay Nivel Día.mp4` 3.1–8.2 s | lateral | quieta | zoom 0.15 | deslizar-izquierda |
| 2 | 12.70 | 2.60 | HUMOR | `Gameplay Nivel Final.mp4` 144.5–147.5 s | acercamiento | paneo | desplazamiento izq. 0.7 | circulo |
| 3 | 15.30 | 2.78 | HUMOR | `Gameplay Nivel Final.mp4` 147.1–150.3 s | general | quieta | desplazamiento der. 0.7 | pixelar |
| 4 | 18.08 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–19.1 s | lateral | paneo-izq | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 20.81 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 18.7–21.9 s | acercamiento | quieta | desplazamiento izq. 0.7 | zoom |
| 6 | 23.54 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–13.9 s | lateral | quieta | zoom 0.15 | deslizar-derecha |
| 7 | 27.05 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 13.5–17.0 s | acercamiento | quieta | zoom 0.15 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 17.12 s | 19.62 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 22.86 s | 25.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 26.92 s | 29.42 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (18; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.53 s | 4.53 s | 3.83 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=4.529); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 0.51 s | 6.45 s | 6.33 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.507); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.06 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (deslizar-izquierda), en el instante del corte |
| DATO 1 | slap-hard.mp3 | 4.06 s | 10.00 s | 9.85 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.056); NO coincide con ninguna acción |
| HUMOR | whoosh.mp3 | 0.00 s | 12.70 s | 12.45 s | 0.25 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 13.40 s | 13.39 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh-wind-sfx.mp3 | 2.60 s | 15.30 s | 15.19 s | 0.11 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 4.42 s | 17.12 s | 17.11 s | 0.01 s (seco) | 80.0 | en la palabra «mirar» de la voz (t=4.42); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 18.08 s | 17.68 s | 0.40 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| DATO 2 | thud.mp3 | 1.71 s | 19.79 s | 19.76 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.706); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 2.73 s | 20.81 s | 20.80 s | 0.01 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.43 s | 21.51 s | 21.40 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | siuuuu-cr7.mp3 | 4.78 s | 22.86 s | 22.85 s | 0.01 s (seco) | 80.0 | en la palabra «bestia» de la voz (t=4.78); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| CIERRE | minecraft-xp.mp3 | 2.41 s | 25.95 s | 25.44 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.41); NO coincide con ninguna acción |
| CIERRE | bruh.mp3 | 3.38 s | 26.92 s | 26.81 s | 0.11 s (seco) | 90.0 | en la palabra «jefe» de la voz (t=3.38); coincide con corte · sonido meme de bobesponja-fracasado.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | iphone-notificacion.mp3 | 6.03 s | 29.57 s | 29.54 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6.026); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 136.0–142.5 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–8.4 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 144.5–150.5 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–22.1 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 30.6 s · voz: usuario

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/pvz-002-lanzaguisantes-nuez


#### 2026-12-13 18:31 UTC

### pvz-002-lanzaguisantes-nuez: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 30.57 s, total 30.57 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 30.57 s | ✅ | 30.57 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 30.57 s |
| El audio no está en silencio | ✅ | volumen medio -15.9 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 124/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12.7, 15.302, 18.08, 20.81, 23.54, 27.055 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 4.65 s hasta x2; plano 4 de 0.2 a 2.68 s hasta x1.5; plano 6 de 0.15 a 3.47 s hasta x2; plano 7 de 0.15 a 3.47 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [6] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 18 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 18 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 17.12-19.62 s, calamardo-gigachad.jpg 22.86-25.36 s, bobesponja-fracasado.jpg 26.92-29.42 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 17.12 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 22.86 s; bobesponja-fracasado.jpg → bruh.mp3 a 26.92 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 18 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.5) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4.529 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=0.507 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido slap-hard.mp3 con t=4.056 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.706 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=2.41 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=6.026 no coincide con ningún corte, zoom, desplazamiento o meme.
- 5 efectos descartados por quedar a menos de 0.7 s de otro: transition.mp3 a 23.54 s (corte a plano 6 (deslizar-derecha), en el instante del corte); transition-sfx.mp3 a 27.05 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); transition.mp3 a 16.00 s (desplazamiento rápido a la derecha (plano 3)); whoosh.mp3 a 18.28 s (desplazamiento rápido a la izquierda (plano 4))

- Voz: la grabada por el usuario (`voces/pvz/002-lanzaguisantes-nuez.mp3`), cortada por escenas; se encontró el 99% de las palabras del guion en el audio. El Short dura lo que la voz (30.57 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 136.0–144.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.70 | DATO 1 | `Gameplay Nivel Día.mp4` 3.1–8.2 s | lateral | quieta | zoom 0.15 | deslizar-izquierda |
| 2 | 12.70 | 2.60 | HUMOR | `Gameplay Nivel Final.mp4` 144.5–147.5 s | acercamiento | paneo | desplazamiento izq. 0.7 | circulo |
| 3 | 15.30 | 2.78 | HUMOR | `Gameplay Nivel Final.mp4` 147.1–150.3 s | general | quieta | desplazamiento der. 0.7 | pixelar |
| 4 | 18.08 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–19.1 s | lateral | paneo-izq | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 20.81 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 18.7–21.9 s | acercamiento | quieta | desplazamiento izq. 0.7 | zoom |
| 6 | 23.54 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–13.9 s | lateral | quieta | zoom 0.15 | deslizar-derecha |
| 7 | 27.05 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 13.5–17.0 s | acercamiento | quieta | zoom 0.15 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 17.12 s | 19.62 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 22.86 s | 25.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 26.92 s | 29.42 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (18; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.53 s | 4.53 s | 3.83 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=4.529); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 0.51 s | 6.45 s | 6.33 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.507); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.06 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (deslizar-izquierda), en el instante del corte |
| DATO 1 | slap-hard.mp3 | 4.06 s | 10.00 s | 9.85 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.056); NO coincide con ninguna acción |
| HUMOR | whoosh.mp3 | 0.00 s | 12.70 s | 12.45 s | 0.25 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 13.40 s | 13.39 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh-wind-sfx.mp3 | 2.60 s | 15.30 s | 15.19 s | 0.11 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 4.42 s | 17.12 s | 17.11 s | 0.01 s (seco) | 80.0 | en la palabra «mirar» de la voz (t=4.42); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 18.08 s | 17.68 s | 0.40 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| DATO 2 | thud.mp3 | 1.71 s | 19.79 s | 19.76 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.706); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 2.73 s | 20.81 s | 20.80 s | 0.01 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.43 s | 21.51 s | 21.40 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | siuuuu-cr7.mp3 | 4.78 s | 22.86 s | 22.85 s | 0.01 s (seco) | 80.0 | en la palabra «bestia» de la voz (t=4.78); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| CIERRE | minecraft-xp.mp3 | 2.41 s | 25.95 s | 25.44 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.41); NO coincide con ninguna acción |
| CIERRE | bruh.mp3 | 3.38 s | 26.92 s | 26.81 s | 0.11 s (seco) | 90.0 | en la palabra «jefe» de la voz (t=3.38); coincide con corte · sonido meme de bobesponja-fracasado.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | iphone-notificacion.mp3 | 6.03 s | 29.57 s | 29.54 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6.026); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 136.0–142.5 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–8.4 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 144.5–150.5 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–22.1 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 30.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 18:17 UTC

### pvz-002-lanzaguisantes-nuez: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 30.57 s, total 30.57 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 30.57 s | ✅ | 30.57 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 30.57 s |
| El audio no está en silencio | ✅ | volumen medio -15.9 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12.7, 15.302, 18.08, 20.81, 23.54, 27.055 s |
| Entre 2 y 5 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 5 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 4.65 s hasta x3.8; plano 4 de 0.2 a 2.68 s hasta x1.5; plano 6 de 0.15 a 3.47 s hasta x2; plano 7 de 0.15 a 3.47 s hasta x3.8 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 5 zooms y 4 desplazamientos (3 lentos; 3 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [6] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 18 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 18 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 17.12-19.62 s, calamardo-gigachad.jpg 22.86-25.36 s, bobesponja-fracasado.jpg 26.92-29.42 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 17.12 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 22.86 s; bobesponja-fracasado.jpg → bruh.mp3 a 26.92 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 18 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.5) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4.529 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=0.507 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido slap-hard.mp3 con t=4.056 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.706 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=2.41 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=6.026 no coincide con ningún corte, zoom, desplazamiento o meme.
- 5 efectos descartados por quedar a menos de 0.7 s de otro: transition.mp3 a 23.54 s (corte a plano 6 (deslizar-derecha), en el instante del corte); transition-sfx.mp3 a 27.05 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); transition.mp3 a 16.00 s (desplazamiento rápido a la derecha (plano 3)); whoosh.mp3 a 18.28 s (desplazamiento rápido a la izquierda (plano 4))

- Voz: la grabada por el usuario (`voces/pvz/002-lanzaguisantes-nuez.mp3`), cortada por escenas; se encontró el 99% de las palabras del guion en el audio. El Short dura lo que la voz (30.57 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 136.0–144.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.70 | DATO 1 | `Gameplay Nivel Día.mp4` 3.1–8.2 s | general | quieta | zoom 0.15 | deslizar-izquierda |
| 2 | 12.70 | 2.60 | HUMOR | `Gameplay Nivel Final.mp4` 144.5–147.5 s | lateral | paneo | desplazamiento izq. 0.7 | circulo |
| 3 | 15.30 | 2.78 | HUMOR | `Gameplay Nivel Final.mp4` 147.1–150.3 s | acercamiento | quieta | desplazamiento der. 0.7 | pixelar |
| 4 | 18.08 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–19.1 s | general | paneo-izq | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 20.81 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 18.7–21.9 s | lateral | quieta | desplazamiento izq. 0.7 | zoom |
| 6 | 23.54 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–13.9 s | acercamiento | quieta | zoom 0.15 | deslizar-derecha |
| 7 | 27.05 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 13.5–17.0 s | general | quieta | zoom 0.15 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 17.12 s | 19.62 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 22.86 s | 25.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 26.92 s | 29.42 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (18; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.53 s | 4.53 s | 3.83 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=4.529); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 0.51 s | 6.45 s | 6.33 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.507); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.06 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (deslizar-izquierda), en el instante del corte |
| DATO 1 | slap-hard.mp3 | 4.06 s | 10.00 s | 9.85 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.056); NO coincide con ninguna acción |
| HUMOR | whoosh.mp3 | 0.00 s | 12.70 s | 12.45 s | 0.25 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 13.40 s | 13.39 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh-wind-sfx.mp3 | 2.60 s | 15.30 s | 15.19 s | 0.11 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 4.42 s | 17.12 s | 17.11 s | 0.01 s (seco) | 80.0 | en la palabra «mirar» de la voz (t=4.42); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 18.08 s | 17.68 s | 0.40 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| DATO 2 | thud.mp3 | 1.71 s | 19.79 s | 19.76 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.706); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 2.73 s | 20.81 s | 20.80 s | 0.01 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.43 s | 21.51 s | 21.40 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | siuuuu-cr7.mp3 | 4.78 s | 22.86 s | 22.85 s | 0.01 s (seco) | 80.0 | en la palabra «bestia» de la voz (t=4.78); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| CIERRE | minecraft-xp.mp3 | 2.41 s | 25.95 s | 25.44 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.41); NO coincide con ninguna acción |
| CIERRE | bruh.mp3 | 3.38 s | 26.92 s | 26.81 s | 0.11 s (seco) | 90.0 | en la palabra «jefe» de la voz (t=3.38); coincide con corte · sonido meme de bobesponja-fracasado.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | iphone-notificacion.mp3 | 6.03 s | 29.57 s | 29.54 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6.026); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 136.0–142.5 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–8.4 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 144.5–150.5 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–22.1 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 30.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 17:32 UTC

### pvz-002-lanzaguisantes-nuez: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 30.57 s, total 30.57 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 30.57 s | ✅ | 30.57 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 30.57 s |
| El audio no está en silencio | ✅ | volumen medio -15.8 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 108/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12.7, 15.302, 18.08, 20.81, 23.54, 27.055 s |
| Entre 2 y 4 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 4 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 4.65 s hasta x3.8; plano 4 de 0.2 a 2.68 s hasta x1.5; plano 6 de 0.15 a 3.47 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 4 zooms y 6 desplazamientos (4 lentos; 5 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [6] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 19 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 19 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 17.12-19.62 s, calamardo-gigachad.jpg 22.86-25.36 s, bobesponja-fracasado.jpg 26.92-29.42 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 17.12 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 22.86 s; bobesponja-fracasado.jpg → bruh.mp3 a 26.92 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 19 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.5) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4.529 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=0.507 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido slap-hard.mp3 con t=4.056 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.706 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=2.41 no coincide con ningún corte, zoom, desplazamiento o meme.
- 6 efectos descartados por quedar a menos de 0.7 s de otro: transition.mp3 a 23.54 s (corte a plano 6 (deslizar-derecha), en el instante del corte); transition-sfx.mp3 a 27.05 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); transition.mp3 a 16.00 s (desplazamiento rápido a la derecha (plano 3)); whoosh.mp3 a 18.28 s (desplazamiento rápido a la izquierda (plano 4)); whoosh-sfx-2.mp3 a 29.36 s (desplazamiento rápido a la izquierda (plano 7))

- Voz: la grabada por el usuario (`voces/pvz/002-lanzaguisantes-nuez.mp3`), cortada por escenas; se encontró el 99% de las palabras del guion en el audio. El Short dura lo que la voz (30.57 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 136.0–144.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.70 | DATO 1 | `Gameplay Nivel Día.mp4` 3.1–8.2 s | general | paneo-izq | zoom 0.15 | deslizar-izquierda |
| 2 | 12.70 | 2.60 | HUMOR | `Gameplay Nivel Final.mp4` 144.5–147.5 s | lateral | quieta | desplazamiento izq. 0.7 | circulo |
| 3 | 15.30 | 2.78 | HUMOR | `Gameplay Nivel Final.mp4` 147.1–150.3 s | acercamiento | paneo | desplazamiento der. 0.7 | pixelar |
| 4 | 18.08 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–19.1 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 20.81 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 18.7–21.9 s | lateral | paneo-izq | desplazamiento izq. 0.7 | zoom |
| 6 | 23.54 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–13.9 s | acercamiento | quieta | zoom 0.15 | deslizar-derecha |
| 7 | 27.05 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 13.5–17.0 s | general | paneo | desplazamiento izq. 0.7; desplazamiento izq. 2.3 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 17.12 s | 19.62 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 22.86 s | 25.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 26.92 s | 29.42 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (19; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.53 s | 4.53 s | 3.83 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=4.529); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 0.51 s | 6.45 s | 6.33 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.507); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.06 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (deslizar-izquierda), en el instante del corte |
| DATO 1 | slap-hard.mp3 | 4.06 s | 10.00 s | 9.85 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.056); NO coincide con ninguna acción |
| HUMOR | whoosh.mp3 | 0.00 s | 12.70 s | 12.45 s | 0.25 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 13.40 s | 13.39 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh-wind-sfx.mp3 | 2.60 s | 15.30 s | 15.19 s | 0.11 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 4.42 s | 17.12 s | 17.11 s | 0.01 s (seco) | 80.0 | en la palabra «mirar» de la voz (t=4.42); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 18.08 s | 17.68 s | 0.40 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| DATO 2 | thud.mp3 | 1.71 s | 19.79 s | 19.76 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.706); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 2.73 s | 20.81 s | 20.80 s | 0.01 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.43 s | 21.51 s | 21.40 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | siuuuu-cr7.mp3 | 4.78 s | 22.86 s | 22.85 s | 0.01 s (seco) | 80.0 | en la palabra «bestia» de la voz (t=4.78); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| CIERRE | minecraft-xp.mp3 | 2.41 s | 25.95 s | 25.44 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.41); NO coincide con ninguna acción |
| CIERRE | bruh.mp3 | 3.38 s | 26.92 s | 26.81 s | 0.11 s (seco) | 90.0 | en la palabra «jefe» de la voz (t=3.38); coincide con corte · sonido meme de bobesponja-fracasado.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | whoosh.mp3 | 4.21 s | 27.75 s | 27.50 s | 0.25 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |
| CIERRE | iphone-notificacion.mp3 | 6.03 s | 29.57 s | 29.54 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6.026); coincide con desplazamiento |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 136.0–142.5 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–8.4 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 144.5–150.5 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–22.1 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 30.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 17:09 UTC

### pvz-002-lanzaguisantes-nuez: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 30.60 s, total 30.60 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 30.57 s | ✅ | 30.60 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 30.60 s |
| El audio no está en silencio | ✅ | volumen medio -16.0 dB, máximo -0.4 dB |
| El audio no satura | ✅ | máximo -0.4 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12.68, 15.302, 18.1, 20.81, 23.52, 27.045 s |
| Entre 2 y 4 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 4 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 4.63 s hasta x3.8; plano 4 de 0.2 a 2.66 s hasta x1.5; plano 6 de 0.15 a 3.48 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 4 zooms y 6 desplazamientos (4 lentos; 5 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [6] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 19 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 19 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 17.12-19.62 s, calamardo-gigachad.jpg 22.86-25.36 s, bobesponja-fracasado.jpg 26.9-29.4 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 17.12 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 22.86 s; bobesponja-fracasado.jpg → bruh.mp3 a 26.9 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 19 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.3) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4.529 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=0.505 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido slap-hard.mp3 con t=4.044 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.694 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=2.417 no coincide con ningún corte, zoom, desplazamiento o meme.
- 6 efectos descartados por quedar a menos de 0.7 s de otro: transition.mp3 a 23.52 s (corte a plano 6 (deslizar-derecha), en el instante del corte); transition-sfx.mp3 a 27.05 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); transition.mp3 a 16.00 s (desplazamiento rápido a la derecha (plano 3)); whoosh.mp3 a 18.30 s (desplazamiento rápido a la izquierda (plano 4)); whoosh-sfx-2.mp3 a 29.34 s (desplazamiento rápido a la izquierda (plano 7))

- Voz: la grabada por el usuario (`voces/pvz/002-lanzaguisantes-nuez.mp3`), cortada por escenas; se encontró el 100% de las palabras del guion en el audio. El Short dura lo que la voz (30.57 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 136.0–144.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.68 | DATO 1 | `Gameplay Nivel Día.mp4` 3.1–8.1 s | general | paneo-izq | zoom 0.15 | deslizar-izquierda |
| 2 | 12.68 | 2.62 | HUMOR | `Gameplay Nivel Final.mp4` 144.5–147.5 s | lateral | quieta | desplazamiento izq. 0.7 | circulo |
| 3 | 15.30 | 2.80 | HUMOR | `Gameplay Nivel Final.mp4` 147.1–150.3 s | acercamiento | paneo | desplazamiento der. 0.7 | pixelar |
| 4 | 18.10 | 2.71 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–19.1 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 20.81 | 2.71 | DATO 2 | `Gameplay Nivel Día.mp4` 18.7–21.8 s | lateral | paneo-izq | desplazamiento izq. 0.7 | zoom |
| 6 | 23.52 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–13.9 s | acercamiento | quieta | zoom 0.15 | deslizar-derecha |
| 7 | 27.05 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 13.5–17.1 s | general | paneo | desplazamiento izq. 0.7; desplazamiento izq. 2.3 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 17.12 s | 19.62 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 22.86 s | 25.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 26.90 s | 29.40 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (19; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.53 s | 4.53 s | 3.83 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=4.529); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 0.51 s | 6.45 s | 6.33 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.505); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.06 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (deslizar-izquierda), en el instante del corte |
| DATO 1 | slap-hard.mp3 | 4.04 s | 9.98 s | 9.83 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.044); NO coincide con ninguna acción |
| HUMOR | whoosh.mp3 | 0.00 s | 12.68 s | 12.43 s | 0.25 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 13.38 s | 13.37 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh-wind-sfx.mp3 | 2.62 s | 15.30 s | 15.19 s | 0.11 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 4.44 s | 17.12 s | 17.11 s | 0.01 s (seco) | 80.0 | en la palabra «mirar» de la voz (t=4.44); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 18.10 s | 17.70 s | 0.40 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| DATO 2 | thud.mp3 | 1.69 s | 19.79 s | 19.76 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.694); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 2.71 s | 20.81 s | 20.80 s | 0.01 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.41 s | 21.51 s | 21.40 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | siuuuu-cr7.mp3 | 4.76 s | 22.86 s | 22.85 s | 0.01 s (seco) | 80.0 | en la palabra «bestia» de la voz (t=4.76); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| CIERRE | minecraft-xp.mp3 | 2.42 s | 25.94 s | 25.43 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.417); NO coincide con ninguna acción |
| CIERRE | bruh.mp3 | 3.38 s | 26.90 s | 26.79 s | 0.11 s (seco) | 90.0 | en la palabra «jefe» de la voz (t=3.38); coincide con corte · sonido meme de bobesponja-fracasado.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | whoosh.mp3 | 4.22 s | 27.75 s | 27.50 s | 0.25 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |
| CIERRE | iphone-notificacion.mp3 | 6.04 s | 29.56 s | 29.53 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6.043); coincide con desplazamiento |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 136.0–142.5 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–8.3 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 144.5–150.5 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–22.0 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.4 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 30.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 16:59 UTC

### pvz-002-lanzaguisantes-nuez: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 30.60 s, total 30.60 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 30.57 s | ✅ | 30.60 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 30.60 s |
| El audio no está en silencio | ✅ | volumen medio -16.0 dB, máximo -0.4 dB |
| El audio no satura | ✅ | máximo -0.4 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12.68, 15.302, 18.1, 20.81, 23.52, 27.045 s |
| Entre 2 y 4 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 4 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 1 de 0.15 a 4.63 s hasta x2; plano 4 de 0.2 a 2.66 s hasta x1.5; plano 6 de 0.15 a 3.48 s hasta x2 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 4 zooms y 6 desplazamientos (4 lentos; 5 a la izquierda, 1 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [6] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 19 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 19 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 17.12-19.62 s, calamardo-gigachad.jpg 22.86-25.36 s, bobesponja-fracasado.jpg 26.9-29.4 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 17.12 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 22.86 s; bobesponja-fracasado.jpg → bruh.mp3 a 26.9 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 19 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.3) |
| Los efectos no tapan la voz | ✅ | pico efectos 0.0 dB, pico voz -0.0 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4.529 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=0.505 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido slap-hard.mp3 con t=4.044 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.694 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=2.417 no coincide con ningún corte, zoom, desplazamiento o meme.
- 6 efectos descartados por quedar a menos de 0.7 s de otro: transition.mp3 a 23.52 s (corte a plano 6 (deslizar-derecha), en el instante del corte); transition-sfx.mp3 a 27.05 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); transition.mp3 a 16.00 s (desplazamiento rápido a la derecha (plano 3)); whoosh.mp3 a 18.30 s (desplazamiento rápido a la izquierda (plano 4)); whoosh-sfx-2.mp3 a 29.34 s (desplazamiento rápido a la izquierda (plano 7))

- Voz: la grabada por el usuario (`voces/pvz/002-lanzaguisantes-nuez.mp3`), cortada por escenas; se encontró el 100% de las palabras del guion en el audio. El Short dura lo que la voz (30.57 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 136.0–144.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.68 | DATO 1 | `Gameplay Nivel Día.mp4` 3.1–8.1 s | general | paneo-izq | zoom 0.15 | deslizar-izquierda |
| 2 | 12.68 | 2.62 | HUMOR | `Gameplay Nivel Final.mp4` 144.5–147.5 s | lateral | quieta | desplazamiento izq. 0.7 | circulo |
| 3 | 15.30 | 2.80 | HUMOR | `Gameplay Nivel Final.mp4` 147.1–150.3 s | acercamiento | paneo | desplazamiento der. 0.7 | pixelar |
| 4 | 18.10 | 2.71 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–19.1 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 20.81 | 2.71 | DATO 2 | `Gameplay Nivel Día.mp4` 18.7–21.8 s | lateral | paneo-izq | desplazamiento izq. 0.7 | zoom |
| 6 | 23.52 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–13.9 s | acercamiento | quieta | zoom 0.15 | deslizar-derecha |
| 7 | 27.05 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 13.5–17.1 s | general | paneo | desplazamiento izq. 0.7; desplazamiento izq. 2.3 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 17.12 s | 19.62 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 22.86 s | 25.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 26.90 s | 29.40 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (19; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.53 s | 4.53 s | 3.83 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=4.529); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 0.51 s | 6.45 s | 6.33 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.505); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.06 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (deslizar-izquierda), en el instante del corte |
| DATO 1 | slap-hard.mp3 | 4.04 s | 9.98 s | 9.83 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.044); NO coincide con ninguna acción |
| HUMOR | whoosh.mp3 | 0.00 s | 12.68 s | 12.43 s | 0.25 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 0.70 s | 13.38 s | 13.37 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh-wind-sfx.mp3 | 2.62 s | 15.30 s | 15.19 s | 0.11 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 4.44 s | 17.12 s | 17.11 s | 0.01 s (seco) | 80.0 | en la palabra «mirar» de la voz (t=4.44); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| DATO 2 | transition-sfx.mp3 | 0.00 s | 18.10 s | 17.70 s | 0.40 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| DATO 2 | thud.mp3 | 1.69 s | 19.79 s | 19.76 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.694); NO coincide con ninguna acción |
| DATO 2 | whoosh-sfx-2.mp3 | 2.71 s | 20.81 s | 20.80 s | 0.01 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.41 s | 21.51 s | 21.40 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | siuuuu-cr7.mp3 | 4.76 s | 22.86 s | 22.85 s | 0.01 s (seco) | 80.0 | en la palabra «bestia» de la voz (t=4.76); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +6 dB |
| CIERRE | minecraft-xp.mp3 | 2.42 s | 25.94 s | 25.43 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.417); NO coincide con ninguna acción |
| CIERRE | bruh.mp3 | 3.38 s | 26.90 s | 26.79 s | 0.11 s (seco) | 90.0 | en la palabra «jefe» de la voz (t=3.38); coincide con corte · sonido meme de bobesponja-fracasado.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +6 dB |
| CIERRE | whoosh.mp3 | 4.22 s | 27.75 s | 27.50 s | 0.25 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |
| CIERRE | iphone-notificacion.mp3 | 6.04 s | 29.56 s | 29.53 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6.043); coincide con desplazamiento |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 136.0–142.5 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–8.3 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 144.5–150.5 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–22.0 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.4 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz 0.0 dB.

- Escenas: 5 · duración montada: 30.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 15:46 UTC

### pvz-002-lanzaguisantes-nuez: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 30.57 s, total 30.57 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 30.57 s | ✅ | 30.57 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 30.57 s |
| El audio no está en silencio | ✅ | volumen medio -16.6 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 108/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12.7, 15.302, 18.08, 20.81, 23.54, 27.055 s |
| Solo 2 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 2 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 4 de 0.2 a 2.68 s hasta x1.5 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 2 zooms y 10 desplazamientos (6 lentos; 8 a la izquierda, 2 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [6] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 20 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 20 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 17.12-19.62 s, calamardo-gigachad.jpg 22.86-25.36 s, bobesponja-fracasado.jpg 26.92-29.42 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 17.12 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 22.86 s; bobesponja-fracasado.jpg → bruh.mp3 a 26.92 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 20 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.3) |
| Los efectos no tapan la voz | ✅ | pico efectos -3.2 dB, pico voz -0.0 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4.529 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=0.507 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido slap-hard.mp3 con t=4.056 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.706 no coincide con ningún corte, zoom, desplazamiento o meme.
- 9 efectos descartados por quedar a menos de 0.7 s de otro: whoosh.mp3 a 23.54 s (corte a plano 6 (deslizar-derecha), en el instante del corte); transition.mp3 a 27.05 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 8.70 s (desplazamiento rápido a la izquierda (plano 1)); whoosh-sfx-2.mp3 a 10.30 s (desplazamiento rápido a la derecha (plano 1)); whoosh.mp3 a 16.00 s (desplazamiento rápido a la izquierda (plano 3)); whoosh-wind-sfx.mp3 a 18.28 s (desplazamiento rápido a la izquierda (plano 4)); whoosh-wind-sfx.mp3 a 25.84 s (desplazamiento rápido a la izquierda (plano 6)); whoosh.mp3 a 29.36 s (desplazamiento rápido a la izquierda (plano 7))

- Voz: la grabada por el usuario (`voces/pvz/002-lanzaguisantes-nuez.mp3`), cortada por escenas; se encontró el 99% de las palabras del guion en el audio. El Short dura lo que la voz (30.57 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 136.0–144.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.70 | DATO 1 | `Gameplay Nivel Día.mp4` 3.1–8.2 s | general | paneo-izq | desplazamiento izq. 0.7; desplazamiento der. 2.3 | deslizar-izquierda |
| 2 | 12.70 | 2.60 | HUMOR | `Gameplay Nivel Final.mp4` 144.5–147.5 s | lateral | quieta | desplazamiento izq. 0.7 | circulo |
| 3 | 15.30 | 2.78 | HUMOR | `Gameplay Nivel Final.mp4` 147.1–150.3 s | acercamiento | paneo | desplazamiento izq. 0.7 | pixelar |
| 4 | 18.08 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–19.1 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 20.81 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 18.7–21.9 s | lateral | paneo-izq | desplazamiento izq. 0.7 | zoom |
| 6 | 23.54 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–13.9 s | acercamiento | quieta | desplazamiento der. 0.7; desplazamiento izq. 2.3 | deslizar-derecha |
| 7 | 27.05 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 13.5–17.0 s | general | paneo | desplazamiento izq. 0.7; desplazamiento izq. 2.3 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 17.12 s | 19.62 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 22.86 s | 25.36 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 26.92 s | 29.42 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (20; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.53 s | 4.53 s | 3.83 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=4.529); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 0.51 s | 6.45 s | 6.33 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.507); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.06 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (deslizar-izquierda), en el instante del corte |
| DATO 1 | slap-hard.mp3 | 4.06 s | 10.00 s | 9.85 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.056); NO coincide con ninguna acción |
| HUMOR | whoosh-wind-sfx.mp3 | 0.00 s | 12.70 s | 12.59 s | 0.11 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| HUMOR | transition.mp3 | 0.70 s | 13.40 s | 13.11 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | transition-sfx.mp3 | 2.60 s | 15.30 s | 14.90 s | 0.40 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 4.42 s | 17.12 s | 17.11 s | 0.01 s (seco) | 80.0 | en la palabra «mirar» de la voz (t=4.42); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +4 dB |
| DATO 2 | whoosh-sfx-2.mp3 | 0.00 s | 18.08 s | 18.07 s | 0.01 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| DATO 2 | thud.mp3 | 1.71 s | 19.79 s | 19.76 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.706); NO coincide con ninguna acción |
| DATO 2 | transition.mp3 | 2.73 s | 20.81 s | 20.52 s | 0.29 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| DATO 2 | transition-sfx.mp3 | 3.43 s | 21.51 s | 21.11 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | siuuuu-cr7.mp3 | 4.78 s | 22.86 s | 22.85 s | 0.01 s (seco) | 80.0 | en la palabra «bestia» de la voz (t=4.78); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +4 dB |
| CIERRE | whoosh-sfx-2.mp3 | 0.70 s | 24.24 s | 24.23 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 6) |
| CIERRE | minecraft-xp.mp3 | 2.41 s | 25.95 s | 25.44 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.41); coincide con desplazamiento |
| CIERRE | bruh.mp3 | 3.38 s | 26.92 s | 26.81 s | 0.11 s (seco) | 90.0 | en la palabra «jefe» de la voz (t=3.38); coincide con corte · sonido meme de bobesponja-fracasado.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +4 dB |
| CIERRE | transition-sfx.mp3 | 4.21 s | 27.75 s | 27.36 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |
| CIERRE | iphone-notificacion.mp3 | 6.03 s | 29.57 s | 29.54 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6.026); coincide con desplazamiento |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 136.0–142.5 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–8.4 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 144.5–150.5 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–22.1 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz -3.2 dB.

- Escenas: 5 · duración montada: 30.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 15:27 UTC

### pvz-002-lanzaguisantes-nuez: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 30.57 s, total 30.57 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 30.57 s | ✅ | 30.57 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 30.57 s |
| El audio no está en silencio | ✅ | volumen medio -16.6 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 107/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12.7, 15.302, 18.08, 20.81, 23.54, 27.055 s |
| Solo 2 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 2 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 4 de 0.2 a 2.68 s hasta x1.5 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 2 zooms y 10 desplazamientos (6 lentos; 8 a la izquierda, 2 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 19 sonidos; separación mínima 0.70 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 19 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 16.2-18.7 s, calamardo-gigachad.jpg 20.81-23.31 s, bobesponja-fracasado.jpg 28.46-30.47 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 16.197 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 20.81 s; bobesponja-fracasado.jpg → bruh.mp3 a 28.461 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 19 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.3) |
| Los efectos no tapan la voz | ✅ | pico efectos -7.4 dB, pico voz -0.0 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=4.529 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=0.507 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido slap-hard.mp3 con t=4.056 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=1.706 no coincide con ningún corte, zoom, desplazamiento o meme.
- 10 efectos descartados por quedar a menos de 0.7 s de otro: transition.mp3 a 20.81 s (corte a plano 5 (zoom), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 8.70 s (desplazamiento rápido a la izquierda (plano 1)); whoosh-sfx-2.mp3 a 10.30 s (desplazamiento rápido a la derecha (plano 1)); whoosh.mp3 a 16.00 s (desplazamiento rápido a la izquierda (plano 3)); whoosh-wind-sfx.mp3 a 18.28 s (desplazamiento rápido a la izquierda (plano 4)); whoosh-sfx-2.mp3 a 24.24 s (desplazamiento rápido a la derecha (plano 6)); whoosh-wind-sfx.mp3 a 25.84 s (desplazamiento rápido a la izquierda (plano 6)); transition-sfx.mp3 a 27.75 s (desplazamiento rápido a la izquierda (plano 7)); whoosh.mp3 a 29.36 s (desplazamiento rápido a la izquierda (plano 7))

- Voz: la grabada por el usuario (`voces/pvz/002-lanzaguisantes-nuez.mp3`), cortada por escenas; se encontró el 99% de las palabras del guion en el audio. El Short dura lo que la voz (30.57 s).

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 136.0–144.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.70 | DATO 1 | `Gameplay Nivel Día.mp4` 3.1–8.2 s | general | paneo-izq | desplazamiento izq. 0.7; desplazamiento der. 2.3 | deslizar-izquierda |
| 2 | 12.70 | 2.60 | HUMOR | `Gameplay Nivel Final.mp4` 144.5–147.5 s | lateral | quieta | desplazamiento izq. 0.7 | circulo |
| 3 | 15.30 | 2.78 | HUMOR | `Gameplay Nivel Final.mp4` 147.1–150.3 s | acercamiento | paneo | desplazamiento izq. 0.7 | pixelar |
| 4 | 18.08 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–19.1 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 20.81 | 2.73 | DATO 2 | `Gameplay Nivel Día.mp4` 18.7–21.9 s | lateral | paneo-izq | desplazamiento izq. 0.7 | zoom |
| 6 | 23.54 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–13.9 s | acercamiento | quieta | desplazamiento der. 0.7; desplazamiento izq. 2.3 | deslizar-derecha |
| 7 | 27.05 | 3.52 | CIERRE | `Gameplay Nivel Piscina2.mp4` 13.5–17.0 s | general | paneo | desplazamiento izq. 0.7; desplazamiento izq. 2.3 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 16.20 s | 18.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 20.81 s | 23.31 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 28.46 s | 30.47 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (19; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 4.53 s | 4.53 s | 3.83 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=4.529); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 0.51 s | 6.45 s | 6.33 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.507); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 2.06 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (deslizar-izquierda), en el instante del corte |
| DATO 1 | slap-hard.mp3 | 4.06 s | 10.00 s | 9.85 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.056); NO coincide con ninguna acción |
| HUMOR | whoosh-wind-sfx.mp3 | 0.00 s | 12.70 s | 12.59 s | 0.11 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| HUMOR | transition.mp3 | 0.70 s | 13.40 s | 13.11 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | transition-sfx.mp3 | 2.60 s | 15.30 s | 14.90 s | 0.40 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 3.50 s | 16.20 s | 16.19 s | 0.01 s (seco) | 80.0 | hora fijada en el guion (t=3.497); coincide con desplazamiento · sonido meme de calamardo-tonto.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +4 dB |
| DATO 2 | whoosh-sfx-2.mp3 | 0.00 s | 18.08 s | 18.07 s | 0.01 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| DATO 2 | thud.mp3 | 1.71 s | 19.79 s | 19.76 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=1.706); NO coincide con ninguna acción |
| DATO 2 | siuuuu-cr7.mp3 | 2.73 s | 20.81 s | 20.80 s | 0.01 s (seco) | 80.0 | hora fijada en el guion (t=2.73); coincide con corte · sonido meme de calamardo-gigachad.jpg · se oye justo al aparecer (silencio inicial de 0.01 s saltado) y +4 dB |
| DATO 2 | transition-sfx.mp3 | 3.43 s | 21.51 s | 21.11 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| CIERRE | whoosh.mp3 | 0.00 s | 23.54 s | 23.29 s | 0.25 s (seco) | auto | corte a plano 6 (deslizar-derecha), en el instante del corte |
| CIERRE | minecraft-xp.mp3 | 2.41 s | 25.95 s | 25.44 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.41); coincide con desplazamiento |
| CIERRE | transition.mp3 | 3.52 s | 27.05 s | 26.77 s | 0.29 s (seco) | auto | corte a plano 7 (disolver), en el instante del corte |
| CIERRE | bruh.mp3 | 4.92 s | 28.46 s | 28.35 s | 0.11 s (seco) | 90.0 | hora fijada en el guion (t=4.921); coincide con entrada de meme · sonido meme de bobesponja-fracasado.jpg · se oye justo al aparecer (silencio inicial de 0.11 s saltado) y +4 dB |
| CIERRE | iphone-notificacion.mp3 | 6.03 s | 29.57 s | 29.54 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6.026); coincide con desplazamiento |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 136.0–142.5 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–8.4 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 144.5–150.5 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–22.1 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -0.0 dB · pico de efectos tras bajar con la voz -7.4 dB.

- Escenas: 5 · duración montada: 30.6 s · voz: usuario

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 14:23 UTC

### pvz-002-lanzaguisantes-nuez: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 39.00 s, total 39.00 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 39 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 108/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12.317, 16.634, 20.634, 24.634, 31.206, 35.103 s |
| Solo 2 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 2 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 4 de 0.2 a 3.95 s hasta x1.5 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 2 zooms y 12 desplazamientos (7 lentos; 9 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [1, 2] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 23 sonidos; separación mínima 1.00 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 23 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 21.83-24.33 s, calamardo-gigachad.jpg 28.63-31.13 s, bobesponja-fracasado.jpg 36.11-38.61 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 21.834 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 28.634 s; bobesponja-fracasado.jpg → bruh.mp3 a 36.106 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 23 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.3) |
| Los efectos no tapan la voz | ⚠️ | pico efectos -3.7 dB, pico voz -7.1 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=5.6 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=0.6 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido slap-hard.mp3 con t=4.8 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=2.5 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=2.4 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=6 no coincide con ningún corte, zoom, desplazamiento o meme.
- 8 efectos descartados por quedar a menos de 0.7 s de otro: transition-sfx.mp3 a 8.00 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh-wind-sfx.mp3 a 12.32 s (corte a plano 2 (circulo), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 9.00 s (desplazamiento rápido a la izquierda (plano 1)); transition.mp3 a 13.32 s (desplazamiento rápido a la izquierda (plano 2)); transition-sfx.mp3 a 20.83 s (desplazamiento rápido a la izquierda (plano 4)); whoosh-wind-sfx.mp3 a 27.63 s (desplazamiento rápido a la izquierda (plano 5)); whoosh-wind-sfx.mp3 a 36.10 s (desplazamiento rápido a la izquierda (plano 7))

- Escenas alargadas porque la voz no cabía: DATO 1 (+0.6 s), CIERRE (+0.8 s)

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 136.0–144.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.32 | DATO 1 | `Gameplay Nivel Día.mp4` 1.0–5.7 s | general | paneo-izq | desplazamiento izq. 1; desplazamiento der. 3 | deslizar-izquierda |
| 2 | 12.32 | 4.32 | DATO 1 | `Gameplay Nivel Día.mp4` 5.3–10.0 s | lateral | quieta | desplazamiento izq. 1; desplazamiento izq. 3 | circulo |
| 3 | 16.63 | 4.00 | HUMOR | `Gameplay Nivel Final.mp4` 144.5–148.9 s | acercamiento | paneo | desplazamiento izq. 1; desplazamiento der. 3 | pixelar |
| 4 | 20.63 | 4.00 | HUMOR | `Gameplay Nivel Final.mp4` 148.5–152.9 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 24.63 | 6.57 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–23.0 s | lateral | paneo-izq | desplazamiento izq. 1; desplazamiento izq. 3; desplazamiento izq. 5 | zoom |
| 6 | 31.21 | 3.90 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–14.3 s | acercamiento | quieta | desplazamiento der. 1 | deslizar-derecha |
| 7 | 35.10 | 3.90 | CIERRE | `Gameplay Nivel Piscina2.mp4` 13.9–17.8 s | general | paneo | desplazamiento izq. 1 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 21.83 s | 24.33 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 28.63 s | 31.13 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 36.11 s | 38.61 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (23; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 5.60 s | 5.60 s | 4.90 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=5.6); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 0.60 s | 8.60 s | 8.48 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.6); NO coincide con ninguna acción |
| DATO 1 | whoosh-sfx-2.mp3 | 3.00 s | 11.00 s | 10.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 1) |
| DATO 1 | slap-hard.mp3 | 4.80 s | 12.80 s | 12.65 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.8); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 7.32 s | 15.32 s | 14.92 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh.mp3 | 0.00 s | 16.63 s | 16.38 s | 0.25 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 1.00 s | 17.63 s | 17.62 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | whoosh-wind-sfx.mp3 | 3.00 s | 19.63 s | 19.52 s | 0.11 s (seco) | auto | desplazamiento rápido a la derecha (plano 3) |
| HUMOR | transition.mp3 | 4.00 s | 20.63 s | 20.34 s | 0.29 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 5.20 s | 21.83 s | 21.83 s | 0.01 s (seco) | 80.0 | hora fijada en el guion (t=5.2); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg |
| DATO 2 | whoosh.mp3 | 0.00 s | 24.63 s | 24.38 s | 0.25 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| DATO 2 | whoosh-sfx-2.mp3 | 1.00 s | 25.63 s | 25.62 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | thud.mp3 | 2.50 s | 27.13 s | 27.10 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=2.5); NO coincide con ninguna acción |
| DATO 2 | siuuuu-cr7.mp3 | 4.00 s | 28.63 s | 28.63 s | 0.01 s (seco) | 80.0 | hora fijada en el guion (t=4); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg |
| DATO 2 | transition.mp3 | 5.00 s | 29.63 s | 29.34 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| CIERRE | transition-sfx.mp3 | 0.00 s | 31.21 s | 30.81 s | 0.40 s (seco) | auto | corte a plano 6 (deslizar-derecha), en el instante del corte |
| CIERRE | whoosh.mp3 | 1.00 s | 32.21 s | 31.96 s | 0.25 s (seco) | auto | desplazamiento rápido a la derecha (plano 6) |
| CIERRE | minecraft-xp.mp3 | 2.40 s | 33.61 s | 33.10 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.4); NO coincide con ninguna acción |
| CIERRE | whoosh-sfx-2.mp3 | 3.90 s | 35.10 s | 35.09 s | 0.01 s (seco) | auto | corte a plano 7 (disolver), en el instante del corte |
| CIERRE | bruh.mp3 | 4.90 s | 36.11 s | 36.11 s | 0.11 s (seco) | 90.0 | hora fijada en el guion (t=4.9); coincide con desplazamiento · sonido meme de bobesponja-fracasado.jpg |
| CIERRE | iphone-notificacion.mp3 | 6.00 s | 37.21 s | 37.18 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 136.0–144.6 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–10.2 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 144.5–153.1 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–23.2 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–18.1 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -3.7 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 14:10 UTC

### pvz-002-lanzaguisantes-nuez: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 39.00 s, total 39.00 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 39 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 108/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12.317, 16.634, 20.634, 24.634, 31.206, 35.103 s |
| Solo 2 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 2 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 4 de 0.2 a 3.95 s hasta x1.5 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 2 zooms y 12 desplazamientos (7 lentos; 9 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ⚠️ | 7 cortes; sin sonido en planos [1, 2] |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 23 sonidos; separación mínima 1.00 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 23 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 21.83-24.33 s, calamardo-gigachad.jpg 28.63-31.13 s, bobesponja-fracasado.jpg 36.11-38.61 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 21.834 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 28.634 s; bobesponja-fracasado.jpg → bruh.mp3 a 36.106 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 23 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.3) |
| Los efectos no tapan la voz | ⚠️ | pico efectos -3.7 dB, pico voz -7.1 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=5.6 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido minecraft-hit.mp3 con t=0.6 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 1: el sonido slap-hard.mp3 con t=4.8 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=2.5 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=2.4 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=6 no coincide con ningún corte, zoom, desplazamiento o meme.
- 8 efectos descartados por quedar a menos de 0.7 s de otro: transition-sfx.mp3 a 8.00 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh-wind-sfx.mp3 a 12.32 s (corte a plano 2 (circulo), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 9.00 s (desplazamiento rápido a la izquierda (plano 1)); transition.mp3 a 13.32 s (desplazamiento rápido a la izquierda (plano 2)); transition-sfx.mp3 a 20.83 s (desplazamiento rápido a la izquierda (plano 4)); whoosh-wind-sfx.mp3 a 27.63 s (desplazamiento rápido a la izquierda (plano 5)); whoosh-wind-sfx.mp3 a 36.10 s (desplazamiento rápido a la izquierda (plano 7))

- Escenas alargadas porque la voz no cabía: DATO 1 (+0.6 s), CIERRE (+0.8 s)

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 139.0–147.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.32 | DATO 1 | `Gameplay Nivel Día.mp4` 1.0–5.7 s | general | paneo-izq | desplazamiento izq. 1; desplazamiento der. 3 | deslizar-izquierda |
| 2 | 12.32 | 4.32 | DATO 1 | `Gameplay Nivel Día.mp4` 5.3–10.0 s | lateral | quieta | desplazamiento izq. 1; desplazamiento izq. 3 | circulo |
| 3 | 16.63 | 4.00 | HUMOR | `Gameplay Nivel Final.mp4` 147.0–151.4 s | acercamiento | paneo | desplazamiento izq. 1; desplazamiento der. 3 | pixelar |
| 4 | 20.63 | 4.00 | HUMOR | `Gameplay Nivel Final.mp4` 151.0–155.4 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 24.63 | 6.57 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–23.0 s | lateral | paneo-izq | desplazamiento izq. 1; desplazamiento izq. 3; desplazamiento izq. 5 | zoom |
| 6 | 31.21 | 3.90 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–14.3 s | acercamiento | quieta | desplazamiento der. 1 | deslizar-derecha |
| 7 | 35.10 | 3.90 | CIERRE | `Gameplay Nivel Piscina2.mp4` 13.9–17.8 s | general | paneo | desplazamiento izq. 1 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 21.83 s | 24.33 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 28.63 s | 31.13 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 36.11 s | 38.61 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (23; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 5.60 s | 5.60 s | 4.90 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=5.6); NO coincide con ninguna acción |
| DATO 1 | minecraft-hit.mp3 | 0.60 s | 8.60 s | 8.48 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.6); NO coincide con ninguna acción |
| DATO 1 | whoosh-sfx-2.mp3 | 3.00 s | 11.00 s | 10.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 1) |
| DATO 1 | slap-hard.mp3 | 4.80 s | 12.80 s | 12.65 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.8); NO coincide con ninguna acción |
| DATO 1 | transition-sfx.mp3 | 7.32 s | 15.32 s | 14.92 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh.mp3 | 0.00 s | 16.63 s | 16.38 s | 0.25 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 1.00 s | 17.63 s | 17.62 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | whoosh-wind-sfx.mp3 | 3.00 s | 19.63 s | 19.52 s | 0.11 s (seco) | auto | desplazamiento rápido a la derecha (plano 3) |
| HUMOR | transition.mp3 | 4.00 s | 20.63 s | 20.34 s | 0.29 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| HUMOR | windows-xp-critical-error.mp3 | 5.20 s | 21.83 s | 21.83 s | 0.01 s (seco) | 80.0 | hora fijada en el guion (t=5.2); coincide con entrada de meme · sonido meme de calamardo-tonto.jpg |
| DATO 2 | whoosh.mp3 | 0.00 s | 24.63 s | 24.38 s | 0.25 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| DATO 2 | whoosh-sfx-2.mp3 | 1.00 s | 25.63 s | 25.62 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | thud.mp3 | 2.50 s | 27.13 s | 27.10 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=2.5); NO coincide con ninguna acción |
| DATO 2 | siuuuu-cr7.mp3 | 4.00 s | 28.63 s | 28.63 s | 0.01 s (seco) | 80.0 | hora fijada en el guion (t=4); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg |
| DATO 2 | transition.mp3 | 5.00 s | 29.63 s | 29.34 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| CIERRE | transition-sfx.mp3 | 0.00 s | 31.21 s | 30.81 s | 0.40 s (seco) | auto | corte a plano 6 (deslizar-derecha), en el instante del corte |
| CIERRE | whoosh.mp3 | 1.00 s | 32.21 s | 31.96 s | 0.25 s (seco) | auto | desplazamiento rápido a la derecha (plano 6) |
| CIERRE | minecraft-xp.mp3 | 2.40 s | 33.61 s | 33.10 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.4); NO coincide con ninguna acción |
| CIERRE | whoosh-sfx-2.mp3 | 3.90 s | 35.10 s | 35.09 s | 0.01 s (seco) | auto | corte a plano 7 (disolver), en el instante del corte |
| CIERRE | bruh.mp3 | 4.90 s | 36.11 s | 36.11 s | 0.11 s (seco) | 90.0 | hora fijada en el guion (t=4.9); coincide con desplazamiento · sonido meme de bobesponja-fracasado.jpg |
| CIERRE | iphone-notificacion.mp3 | 6.00 s | 37.21 s | 37.18 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6); NO coincide con ninguna acción |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 139.0–147.6 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–10.2 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 147.0–155.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–23.2 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–18.1 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -3.7 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 13:51 UTC

### pvz-002-lanzaguisantes-nuez: ❌ FALLO (no se sube)

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 45.40 s, total 45.40 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 39 s | ❌ | 45.40 s |
| Duración entre 30 y 45 s (objetivo del canal) | ⚠️ | 45.40 s |
| El audio no está en silencio | ✅ | volumen medio -16.5 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 106/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 86 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 13.366, 18.732, 23.661, 28.11, 36.11, 40.739 s |
| Solo 2 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 2 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 4 de 0.2 a 4.4 s hasta x1.5 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 2 zooms y 15 desplazamientos (8 lentos; 11 a la izquierda, 4 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 25 sonidos; separación mínima 1.00 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 25 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 23.93-26.43 s, calamardo-gigachad.jpg 32.11-34.61 s, bobesponja-fracasado.jpg 41.01-43.51 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → windows-xp-critical-error.mp3 a 23.932 s; calamardo-gigachad.jpg → siuuuu-cr7.mp3 a 32.11 s; bobesponja-fracasado.jpg → bruh.mp3 a 41.01 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 25 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.3) |
| Los efectos no tapan la voz | ⚠️ | pico efectos -2.8 dB, pico voz -6.9 dB |

**Avisos:**
- Escena GANCHO: el sonido dun-dun-duuuunnnn.mp3 con t=5.6 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena DATO 2: el sonido thud.mp3 con t=2.5 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido minecraft-xp.mp3 con t=2.4 no coincide con ningún corte, zoom, desplazamiento o meme.
- Escena CIERRE: el sonido iphone-notificacion.mp3 con t=6 no coincide con ningún corte, zoom, desplazamiento o meme.
- 9 efectos descartados por quedar a menos de 0.7 s de otro: whoosh-wind-sfx.mp3 a 13.37 s (corte a plano 2 (circulo), en el instante del corte); transition.mp3 a 23.66 s (corte a plano 4 (barrido), en el instante del corte); transition.mp3 a 40.74 s (corte a plano 7 (disolver), en el instante del corte); transition.mp3 a 3.00 s (fin de la intro: aparece el gameplay); whoosh.mp3 a 9.00 s (desplazamiento rápido a la izquierda (plano 1)); transition-sfx.mp3 a 23.86 s (desplazamiento rápido a la izquierda (plano 4)); whoosh-wind-sfx.mp3 a 31.11 s (desplazamiento rápido a la izquierda (plano 5)); whoosh-wind-sfx.mp3 a 39.11 s (desplazamiento rápido a la izquierda (plano 6)); transition-sfx.mp3 a 41.74 s (desplazamiento rápido a la izquierda (plano 7))

- Escenas alargadas porque la voz no cabía: GANCHO (+0.5 s), DATO 1 (+2.3 s), HUMOR (+1.4 s), CIERRE (+2.3 s)

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Final.mp4` 139.0–147.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 5.37 | GANCHO | `Gameplay Nivel Final.mp4` 147.0–152.8 s | general | paneo-izq | desplazamiento izq. 1; desplazamiento der. 3 | deslizar-izquierda |
| 2 | 13.37 | 5.37 | DATO 1 | `Gameplay Nivel Día.mp4` 5.9–11.7 s | lateral | quieta | desplazamiento izq. 1; desplazamiento izq. 3 | circulo |
| 3 | 18.73 | 4.93 | HUMOR | `Gameplay Nivel Final.mp4` 147.0–152.3 s | acercamiento | paneo | desplazamiento izq. 1; desplazamiento der. 3 | pixelar |
| 4 | 23.66 | 4.45 | HUMOR | `Gameplay Nivel Final.mp4` 151.9–156.8 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 28.11 | 8.00 | DATO 2 | `Gameplay Nivel Día.mp4` 16.0–24.4 s | lateral | paneo-izq | desplazamiento izq. 1; desplazamiento izq. 3; desplazamiento izq. 5; desplazamiento der. 7 | zoom |
| 6 | 36.11 | 4.63 | CIERRE | `Gameplay Nivel Piscina2.mp4` 8.0–13.0 s | acercamiento | quieta | desplazamiento izq. 1; desplazamiento izq. 3 | deslizar-derecha |
| 7 | 40.74 | 4.63 | CIERRE | `Gameplay Nivel Piscina2.mp4` 12.6–17.3 s | general | paneo | desplazamiento izq. 1; desplazamiento der. 3 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 23.93 s | 26.43 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 32.11 s | 34.61 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 41.01 s | 43.51 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (25; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| INTRO | pop-sfx.mp3 | 0.10 s | 0.10 s | 0.05 s | 0.05 s (seco) | auto | la planta entra con un pop grande (intro) |
| GANCHO | vine-boom.mp3 | 3.00 s | 3.00 s | 2.48 s | 0.52 s (whoosh) | 90.0 | hora fijada en el guion (t=3); coincide con zoom |
| GANCHO | dun-dun-duuuunnnn.mp3 | 5.60 s | 5.60 s | 4.90 s | 0.70 s (whoosh) | 80.0 | hora fijada en el guion (t=5.6); NO coincide con ninguna acción |
| GANCHO | transition-sfx.mp3 | 8.00 s | 8.00 s | 7.60 s | 0.40 s (seco) | auto | corte a plano 1 (deslizar-izquierda), en el instante del corte |
| DATO 1 | minecraft-hit.mp3 | 0.60 s | 9.07 s | 8.95 s | 0.12 s (seco) | 70.0 | hora fijada en el guion (t=0.6); coincide con desplazamiento |
| GANCHO | whoosh-sfx-2.mp3 | 11.00 s | 11.00 s | 10.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 1) |
| DATO 1 | slap-hard.mp3 | 4.80 s | 13.27 s | 13.12 s | 0.15 s (seco) | 70.0 | hora fijada en el guion (t=4.8); coincide con corte |
| DATO 1 | transition.mp3 | 5.90 s | 14.37 s | 14.08 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| DATO 1 | transition-sfx.mp3 | 7.90 s | 16.37 s | 15.97 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh.mp3 | 0.00 s | 18.73 s | 18.48 s | 0.25 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 1.00 s | 19.73 s | 19.72 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | whoosh-wind-sfx.mp3 | 3.00 s | 21.73 s | 21.62 s | 0.11 s (seco) | auto | desplazamiento rápido a la derecha (plano 3) |
| HUMOR | windows-xp-critical-error.mp3 | 5.20 s | 23.93 s | 23.93 s | 0.01 s (seco) | 80.0 | hora fijada en el guion (t=5.2); coincide con corte · sonido meme de calamardo-tonto.jpg |
| DATO 2 | whoosh.mp3 | 0.00 s | 28.11 s | 27.86 s | 0.25 s (seco) | auto | corte a plano 5 (zoom), en el instante del corte |
| DATO 2 | whoosh-sfx-2.mp3 | 1.00 s | 29.11 s | 29.10 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | thud.mp3 | 2.50 s | 30.61 s | 30.58 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=2.5); NO coincide con ninguna acción |
| DATO 2 | siuuuu-cr7.mp3 | 4.00 s | 32.11 s | 32.11 s | 0.01 s (seco) | 80.0 | hora fijada en el guion (t=4); coincide con entrada de meme · sonido meme de calamardo-gigachad.jpg |
| DATO 2 | transition.mp3 | 5.00 s | 33.11 s | 32.82 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | transition-sfx.mp3 | 7.00 s | 35.11 s | 34.71 s | 0.40 s (seco) | auto | desplazamiento rápido a la derecha (plano 5) |
| CIERRE | whoosh.mp3 | 0.00 s | 36.11 s | 35.86 s | 0.25 s (seco) | auto | corte a plano 6 (deslizar-derecha), en el instante del corte |
| CIERRE | whoosh-sfx-2.mp3 | 1.00 s | 37.11 s | 37.10 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 6) |
| CIERRE | minecraft-xp.mp3 | 2.40 s | 38.51 s | 38.00 s | 0.51 s (whoosh) | 70.0 | hora fijada en el guion (t=2.4); NO coincide con ninguna acción |
| CIERRE | bruh.mp3 | 4.90 s | 41.01 s | 41.01 s | 0.11 s (seco) | 90.0 | hora fijada en el guion (t=4.9); coincide con corte · sonido meme de bobesponja-fracasado.jpg |
| CIERRE | iphone-notificacion.mp3 | 6.00 s | 42.11 s | 42.08 s | 0.03 s (seco) | 70.0 | hora fijada en el guion (t=6); NO coincide con ninguna acción |
| CIERRE | whoosh.mp3 | 7.63 s | 43.74 s | 43.49 s | 0.25 s (seco) | auto | desplazamiento rápido a la derecha (plano 7) |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Final.mp4` 139.0–148.1 s: sin pausa
- DATO 1 · `Gameplay Nivel Día.mp4` 1.0–11.9 s: sin pausa
- HUMOR · `Gameplay Nivel Final.mp4` 147.0–157.0 s: sin pausa
- DATO 2 · `Gameplay Nivel Día.mp4` 16.0–24.6 s: sin pausa
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–19.6 s: pausa detectada en t=[18.25, 18.5, 18.75, 19.0, 19.25]; tramo cambiado a 8-18 s

Mezcla: pico de voz -6.9 dB · pico de efectos tras bajar con la voz -2.8 dB.

- Escenas: 5 · duración montada: 45.4 s · voz: edge

No se sube al Release porque falló la calidad.


#### 2026-12-13 13:10 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 39.00 s, total 39.00 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.4 dB |
| El audio no satura | ✅ | máximo -0.4 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 108/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 68 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12, 16, 20, 24, 28, 32 s |
| Solo 2 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 2 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 4 de 0.2 a 3.95 s hasta x1.5 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 2 zooms y 14 desplazamientos (8 lentos; 11 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 23 sonidos; separación mínima 0.27 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 23 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 19.11-21.61 s, calamardo-gigachad.jpg 24.57-27.07 s, bobesponja-fracasado.jpg 31.2-33.7 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → vine-boom.mp3 a 19.11 s; calamardo-gigachad.jpg → bruh.mp3 a 24.57 s; bobesponja-fracasado.jpg → oh-my-gooood.mp3 a 31.2 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 23 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.3) |
| Los efectos no tapan la voz | ⚠️ | pico efectos -3.4 dB, pico voz -7.1 dB |

**Avisos:**
- Escena CIERRE: el sonido roblox-dead-ohhh.mp3 del guion NO se usa (excluido a petición del usuario en config/ajustes.yaml).
- 9 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (la planta entra con un pop grande (intro)); transition-sfx.mp3 a 8.00 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh.mp3 a 24.00 s (corte a plano 5 (zoom), en el instante del corte); whoosh-sfx-2.mp3 a 32.00 s (corte a plano 7 (disolver), en el instante del corte); whoosh.mp3 a 9.00 s (desplazamiento rápido a la izquierda (plano 1)); whoosh-wind-sfx.mp3 a 19.00 s (desplazamiento rápido a la derecha (plano 3)); transition-sfx.mp3 a 20.20 s (desplazamiento rápido a la izquierda (plano 4)); whoosh-sfx-2.mp3 a 25.00 s (desplazamiento rápido a la izquierda (plano 5)); whoosh.mp3 a 31.00 s (desplazamiento rápido a la derecha (plano 6))

- Escenas alargadas porque la voz no cabía: GANCHO (+1.0 s)

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Día.mp4` 7.0–15.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 104.0–108.4 s | general | paneo-izq | desplazamiento izq. 1; desplazamiento der. 3 | deslizar-izquierda |
| 2 | 12.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 108.0–112.4 s | lateral | quieta | desplazamiento izq. 1; desplazamiento izq. 3 | circulo |
| 3 | 16.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–8.4 s | acercamiento | paneo | desplazamiento izq. 1; desplazamiento der. 3 | pixelar |
| 4 | 20.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 8.0–12.4 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 24.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 1.1–5.5 s | lateral | paneo-izq | desplazamiento izq. 1; desplazamiento izq. 3 | zoom |
| 6 | 28.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 4.0–8.4 s | acercamiento | quieta | desplazamiento izq. 1; desplazamiento der. 3 | deslizar-derecha |
| 7 | 32.00 | 7.00 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s | general | paneo | desplazamiento izq. 1; desplazamiento izq. 3; desplazamiento izq. 5 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 19.11 s | 21.61 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 24.57 s | 27.07 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 31.20 s | 33.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (23; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | pop-sfx.mp3 | 0.30 s | 0.30 s | 0.25 s | 0.05 s (seco) | 100.0 | justo después del corte de entrada de la escena |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| DATO 1 | whoosh.mp3 | 0.30 s | 8.30 s | 8.05 s | 0.25 s (seco) | 70.0 | justo después del corte de entrada de la escena |
| DATO 1 | minecraft-hit.mp3 | 1.00 s | 9.00 s | 8.88 s | 0.12 s (seco) | 60.0 | 0,5 s tras el inicio de la escena · retrasado 0.50 s para no pisar a whoosh.mp3 |
| DATO 1 | whoosh-sfx-2.mp3 | 3.00 s | 11.00 s | 10.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 1) |
| DATO 1 | whoosh-wind-sfx.mp3 | 4.00 s | 12.00 s | 11.89 s | 0.11 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| DATO 1 | transition.mp3 | 5.00 s | 13.00 s | 12.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| DATO 1 | transition-sfx.mp3 | 7.00 s | 15.00 s | 14.60 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh.mp3 | 0.00 s | 16.00 s | 15.75 s | 0.25 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 1.00 s | 17.00 s | 16.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | vine-boom.mp3 | 3.11 s | 19.11 s | 19.11 s | 0.52 s (whoosh) | 80.0 | coincide con la aparición del meme · sonido meme de calamardo-tonto.jpg |
| HUMOR | transition.mp3 | 4.00 s | 20.00 s | 19.71 s | 0.29 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| DATO 2 | money-sound-effect.mp3 | 0.30 s | 24.30 s | 23.60 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena |
| extra | bruh.mp3 | 24.57 s | 24.57 s | 24.57 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme calamardo-gigachad.jpg |
| DATO 2 | minecraft-eat.mp3 | 1.00 s | 25.00 s | 24.30 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena · retrasado 0.70 s para no pisar a money-sound-effect.mp3 |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.00 s | 27.00 s | 26.89 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | transition.mp3 | 4.00 s | 28.00 s | 27.71 s | 0.29 s (seco) | auto | corte a plano 6 (deslizar-derecha), en el instante del corte |
| DATO 2 | transition-sfx.mp3 | 5.00 s | 29.00 s | 28.60 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 6) |
| extra | oh-my-gooood.mp3 | 31.20 s | 31.20 s | 31.20 s | 0.70 s (whoosh) | auto | sonido meme: empieza justo cuando aparece el meme bobesponja-fracasado.jpg |
| CIERRE | bruh.mp3 | 0.30 s | 32.30 s | 32.19 s | 0.11 s (seco) | 50.0 | justo después del corte de entrada de la escena |
| CIERRE | whoosh-wind-sfx.mp3 | 1.00 s | 33.00 s | 32.89 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |
| CIERRE | transition.mp3 | 3.00 s | 35.00 s | 34.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |
| CIERRE | transition-sfx.mp3 | 5.00 s | 37.00 s | 36.60 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–15.6 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.6 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.6 s: pausa/menú detectado (t=[9.5, 9.75], texto '; Sa aes) ny ap S Bc ee ic mse A) 4 GAME PAUSED On eens ial:'); se descarta y se usan solo los trozos limpios [[1.1, 8.9]]
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -3.4 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

Release: https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/pvz-001-lanzaguisantes


#### 2026-12-13 12:38 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 39.00 s, total 39.00 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -16.1 dB, máximo -0.4 dB |
| El audio no satura | ✅ | máximo -0.4 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 108/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 68 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12, 16, 20, 24, 28, 32 s |
| Solo 2 zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás | ✅ | 2 zooms: plano 0 de 3 a 7.95 s hasta x1.5; plano 4 de 0.2 a 3.95 s hasta x1.5 |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Desplazamientos de cámara en vez de cortes | ✅ | 2 zooms y 14 desplazamientos (8 lentos; 11 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 23 sonidos; separación mínima 0.27 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 23 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 0 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 19.11-21.61 s, calamardo-gigachad.jpg 24.57-27.07 s, bobesponja-fracasado.jpg 31.2-33.7 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → vine-boom.mp3 a 19.11 s; calamardo-gigachad.jpg → bruh.mp3 a 24.57 s; bobesponja-fracasado.jpg → oh-my-gooood.mp3 a 31.2 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta) | ✅ | subtítulos centrados en y=960 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 23 sonidos con hora |
| La música de fondo está en la mezcla, desde el segundo 0 hasta el final | ✅ | sí (volumen 0.3) |
| Los efectos no tapan la voz | ⚠️ | pico efectos -3.4 dB, pico voz -7.1 dB |

**Avisos:**
- Escena CIERRE: el sonido roblox-dead-ohhh.mp3 del guion NO se usa (excluido a petición del usuario en config/ajustes.yaml).
- 9 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (la planta entra con un pop grande (intro)); transition-sfx.mp3 a 8.00 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh.mp3 a 24.00 s (corte a plano 5 (zoom), en el instante del corte); whoosh-sfx-2.mp3 a 32.00 s (corte a plano 7 (disolver), en el instante del corte); whoosh.mp3 a 9.00 s (desplazamiento rápido a la izquierda (plano 1)); whoosh-wind-sfx.mp3 a 19.00 s (desplazamiento rápido a la derecha (plano 3)); transition-sfx.mp3 a 20.20 s (desplazamiento rápido a la izquierda (plano 4)); whoosh-sfx-2.mp3 a 25.00 s (desplazamiento rápido a la izquierda (plano 5)); whoosh.mp3 a 31.00 s (desplazamiento rápido a la derecha (plano 6))

- Escenas alargadas porque la voz no cabía: GANCHO (+1.0 s)

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Día.mp4` 7.0–15.4 s | acercamiento | quieta | zoom 3 | — |
| 1 | 8.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 104.0–108.4 s | general | paneo-izq | desplazamiento izq. 1; desplazamiento der. 3 | deslizar-izquierda |
| 2 | 12.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 108.0–112.4 s | lateral | quieta | desplazamiento izq. 1; desplazamiento izq. 3 | circulo |
| 3 | 16.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–8.4 s | acercamiento | paneo | desplazamiento izq. 1; desplazamiento der. 3 | pixelar |
| 4 | 20.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 8.0–12.4 s | general | quieta | zoom 0.2; desplazamiento izq. 0.2 | barrido |
| 5 | 24.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 1.1–5.5 s | lateral | paneo-izq | desplazamiento izq. 1; desplazamiento izq. 3 | zoom |
| 6 | 28.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 4.0–8.4 s | acercamiento | quieta | desplazamiento izq. 1; desplazamiento der. 3 | deslizar-derecha |
| 7 | 32.00 | 7.00 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s | general | paneo | desplazamiento izq. 1; desplazamiento izq. 3; desplazamiento izq. 5 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 19.11 s | 21.61 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 24.57 s | 27.07 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 31.20 s | 33.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (23; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | pop-sfx.mp3 | 0.30 s | 0.30 s | 0.25 s | 0.05 s (seco) | 100.0 | justo después del corte de entrada de la escena |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| DATO 1 | whoosh.mp3 | 0.30 s | 8.30 s | 8.05 s | 0.25 s (seco) | 70.0 | justo después del corte de entrada de la escena |
| DATO 1 | minecraft-hit.mp3 | 1.00 s | 9.00 s | 8.88 s | 0.12 s (seco) | 60.0 | 0,5 s tras el inicio de la escena · retrasado 0.50 s para no pisar a whoosh.mp3 |
| DATO 1 | whoosh-sfx-2.mp3 | 3.00 s | 11.00 s | 10.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la derecha (plano 1) |
| DATO 1 | whoosh-wind-sfx.mp3 | 4.00 s | 12.00 s | 11.89 s | 0.11 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| DATO 1 | transition.mp3 | 5.00 s | 13.00 s | 12.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| DATO 1 | transition-sfx.mp3 | 7.00 s | 15.00 s | 14.60 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | whoosh.mp3 | 0.00 s | 16.00 s | 15.75 s | 0.25 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 1.00 s | 17.00 s | 16.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 3) |
| HUMOR | vine-boom.mp3 | 3.11 s | 19.11 s | 19.11 s | 0.52 s (whoosh) | 80.0 | coincide con la aparición del meme · sonido meme de calamardo-tonto.jpg |
| HUMOR | transition.mp3 | 4.00 s | 20.00 s | 19.71 s | 0.29 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| DATO 2 | money-sound-effect.mp3 | 0.30 s | 24.30 s | 23.60 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena |
| extra | bruh.mp3 | 24.57 s | 24.57 s | 24.57 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme calamardo-gigachad.jpg |
| DATO 2 | minecraft-eat.mp3 | 1.00 s | 25.00 s | 24.30 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena · retrasado 0.70 s para no pisar a money-sound-effect.mp3 |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.00 s | 27.00 s | 26.89 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | transition.mp3 | 4.00 s | 28.00 s | 27.71 s | 0.29 s (seco) | auto | corte a plano 6 (deslizar-derecha), en el instante del corte |
| DATO 2 | transition-sfx.mp3 | 5.00 s | 29.00 s | 28.60 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 6) |
| extra | oh-my-gooood.mp3 | 31.20 s | 31.20 s | 31.20 s | 0.70 s (whoosh) | auto | sonido meme: empieza justo cuando aparece el meme bobesponja-fracasado.jpg |
| CIERRE | bruh.mp3 | 0.30 s | 32.30 s | 32.19 s | 0.11 s (seco) | 50.0 | justo después del corte de entrada de la escena |
| CIERRE | whoosh-wind-sfx.mp3 | 1.00 s | 33.00 s | 32.89 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |
| CIERRE | transition.mp3 | 3.00 s | 35.00 s | 34.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |
| CIERRE | transition-sfx.mp3 | 5.00 s | 37.00 s | 36.60 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–15.6 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.6 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.6 s: pausa/menú detectado (t=[9.5, 9.75], texto '; Sa aes) ny ap S Bc ee ic mse A) 4 GAME PAUSED On eens ial:'); se descarta y se usan solo los trozos limpios [[1.1, 8.9]]
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -3.4 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 12:15 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 39.00 s, total 39.00 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -16.5 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 104/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 68 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12, 16, 20, 24, 28, 32 s |
| Máximo 2 golpes de zoom | ✅ | 2 golpes |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Más zooms y desplazamientos de cámara en vez de cortes | ✅ | 8 zooms (2 golpes) y 8 desplazamientos (5 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 20 sonidos; separación mínima 0.27 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 20 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 2 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 19.11-21.61 s, calamardo-gigachad.jpg 24.57-27.07 s, bobesponja-fracasado.jpg 31.2-33.7 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → vine-boom.mp3 a 19.11 s; calamardo-gigachad.jpg → bruh.mp3 a 24.57 s; bobesponja-fracasado.jpg → oh-my-gooood.mp3 a 31.2 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos abajo (nada centrado en el borde superior) | ✅ | subtítulos centrados en y=1460 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 20 sonidos con hora |
| Los efectos no tapan la voz | ✅ | pico efectos -10.5 dB, pico voz -7.1 dB |

**Avisos:**
- 9 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (la planta entra con un pop grande (intro)); transition-sfx.mp3 a 8.00 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh-wind-sfx.mp3 a 24.00 s (corte a plano 5 (zoom), en el instante del corte); whoosh-sfx-2.mp3 a 32.00 s (corte a plano 7 (disolver), en el instante del corte); funny-whoosh-sfx.mp3 a 19.00 s (golpe de zoom del plano 3); funny-whoosh-sfx.mp3 a 31.00 s (golpe de zoom del plano 6); whoosh.mp3 a 9.00 s (desplazamiento rápido a la izquierda (plano 1)); transition.mp3 a 25.00 s (desplazamiento rápido a la derecha (plano 5)); whoosh-wind-sfx.mp3 a 33.00 s (desplazamiento rápido a la izquierda (plano 7))

- Escenas alargadas porque la voz no cabía: GANCHO (+1.0 s)

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Día.mp4` 7.0–15.4 s | acercamiento | paneo | zoom 5.4 | — |
| 1 | 8.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 104.0–108.4 s | general | zoom-lento | zoom 3; desplazamiento izq. 1 | deslizar-izquierda |
| 2 | 12.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 108.0–112.4 s | lateral | zoom-salida | desplazamiento der. 1; desplazamiento izq. 3 | circulo |
| 3 | 16.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–8.4 s | acercamiento | quieta | zoom 1; golpe 3 | pixelar |
| 4 | 20.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 8.0–12.4 s | general | zoom-entrada | zoom 3; desplazamiento izq. 1 | barrido |
| 5 | 24.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 1.1–5.5 s | lateral | paneo | desplazamiento der. 1; desplazamiento izq. 3 | zoom |
| 6 | 28.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 4.0–8.4 s | acercamiento | zoom-lento | zoom 1; golpe 3 | deslizar-derecha |
| 7 | 32.00 | 7.00 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s | general | zoom-salida | zoom 3; desplazamiento izq. 1; desplazamiento der. 5 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 19.11 s | 21.61 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 24.57 s | 27.07 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 31.20 s | 33.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (20; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | pop-sfx.mp3 | 0.30 s | 0.30 s | 0.25 s | 0.05 s (seco) | 100.0 | justo después del corte de entrada de la escena |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| DATO 1 | whoosh.mp3 | 0.30 s | 8.30 s | 8.05 s | 0.25 s (seco) | 70.0 | justo después del corte de entrada de la escena |
| DATO 1 | minecraft-hit.mp3 | 1.00 s | 9.00 s | 8.88 s | 0.12 s (seco) | 60.0 | 0,5 s tras el inicio de la escena · retrasado 0.50 s para no pisar a whoosh.mp3 |
| DATO 1 | whoosh-sfx-2.mp3 | 4.00 s | 12.00 s | 11.99 s | 0.01 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| DATO 1 | whoosh-wind-sfx.mp3 | 5.00 s | 13.00 s | 12.89 s | 0.11 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| DATO 1 | transition.mp3 | 7.00 s | 15.00 s | 14.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | transition-sfx.mp3 | 0.00 s | 16.00 s | 15.60 s | 0.40 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| HUMOR | vine-boom.mp3 | 3.11 s | 19.11 s | 19.11 s | 0.52 s (whoosh) | 80.0 | coincide con la aparición del meme · sonido meme de calamardo-tonto.jpg |
| HUMOR | whoosh.mp3 | 4.00 s | 20.00 s | 19.75 s | 0.25 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 5.00 s | 21.00 s | 20.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 4) |
| DATO 2 | money-sound-effect.mp3 | 0.30 s | 24.30 s | 23.60 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena |
| extra | bruh.mp3 | 24.57 s | 24.57 s | 24.57 s | 0.11 s (seco) | auto | sonido meme: empieza justo cuando aparece el meme calamardo-gigachad.jpg |
| DATO 2 | minecraft-eat.mp3 | 1.00 s | 25.00 s | 24.30 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena · retrasado 0.70 s para no pisar a money-sound-effect.mp3 |
| DATO 2 | transition-sfx.mp3 | 3.00 s | 27.00 s | 26.60 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | whoosh.mp3 | 4.00 s | 28.00 s | 27.75 s | 0.25 s (seco) | auto | corte a plano 6 (deslizar-derecha), en el instante del corte |
| extra | oh-my-gooood.mp3 | 31.20 s | 31.20 s | 31.20 s | 0.70 s (whoosh) | auto | sonido meme: empieza justo cuando aparece el meme bobesponja-fracasado.jpg |
| CIERRE | roblox-dead-ohhh.mp3 | 0.30 s | 32.30 s | 31.76 s | 0.54 s (seco) | 60.0 | justo después del corte de entrada de la escena |
| CIERRE | bruh.mp3 | 1.00 s | 33.00 s | 32.89 s | 0.11 s (seco) | 50.0 | justo después del corte de entrada de la escena · retrasado 0.70 s para no pisar a roblox-dead-ohhh.mp3 |
| CIERRE | transition.mp3 | 5.00 s | 37.00 s | 36.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la derecha (plano 7) |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–15.6 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.6 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.6 s: pausa/menú detectado (t=[9.5, 9.75], texto '; Sa aes) ny ap S Bc ee ic mse A) 4 GAME PAUSED On eens ial:'); se descarta y se usan solo los trozos limpios [[1.1, 8.9]]
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -10.5 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 11:47 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 39.00 s, total 39.00 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -16.4 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 104/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 68 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12, 16, 20, 24, 28, 32 s |
| Máximo 2 golpes de zoom | ✅ | 2 golpes |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Más zooms y desplazamientos de cámara en vez de cortes | ✅ | 8 zooms (2 golpes) y 8 desplazamientos (5 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ✅ | 25 sonidos; separación mínima 0.27 s |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 25 efectos |
| Nunca más de 3 s sin sonido | ✅ | hueco máximo 3.00 s entre 25 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 2 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ✅ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 19.11-21.61 s, calamardo-gigachad.jpg 24.57-27.07 s, bobesponja-fracasado.jpg 31.2-33.7 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → vine-boom.mp3 a 19.11 s; calamardo-gigachad.jpg → bruh.mp3 a 24.57 s; bobesponja-fracasado.jpg → oh-my-gooood.mp3 a 31.2 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos abajo (nada centrado en el borde superior) | ✅ | subtítulos centrados en y=1460 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 25 sonidos con hora |
| Los efectos no tapan la voz | ✅ | pico efectos -12.1 dB, pico voz -7.1 dB |

**Avisos:**
- 9 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (la planta entra con un pop grande (intro)); transition-sfx.mp3 a 8.00 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh-wind-sfx.mp3 a 24.00 s (corte a plano 5 (zoom), en el instante del corte); whoosh-sfx-2.mp3 a 32.00 s (corte a plano 7 (disolver), en el instante del corte); funny-whoosh-sfx.mp3 a 19.00 s (golpe de zoom del plano 3); funny-whoosh-sfx.mp3 a 31.00 s (golpe de zoom del plano 6); whoosh.mp3 a 9.00 s (desplazamiento rápido a la izquierda (plano 1)); transition.mp3 a 25.00 s (desplazamiento rápido a la derecha (plano 5)); whoosh-wind-sfx.mp3 a 33.00 s (desplazamiento rápido a la izquierda (plano 7))

- Escenas alargadas porque la voz no cabía: GANCHO (+1.0 s)

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Día.mp4` 7.0–15.4 s | acercamiento | paneo | zoom 5.4 | — |
| 1 | 8.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 104.0–108.4 s | general | zoom-lento | zoom 3; desplazamiento izq. 1 | deslizar-izquierda |
| 2 | 12.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 108.0–112.4 s | lateral | zoom-salida | desplazamiento der. 1; desplazamiento izq. 3 | circulo |
| 3 | 16.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–8.4 s | acercamiento | quieta | zoom 1; golpe 3 | pixelar |
| 4 | 20.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 8.0–12.4 s | general | zoom-entrada | zoom 3; desplazamiento izq. 1 | barrido |
| 5 | 24.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 1.1–5.5 s | lateral | paneo | desplazamiento der. 1; desplazamiento izq. 3 | zoom |
| 6 | 28.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 4.0–8.4 s | acercamiento | zoom-lento | zoom 1; golpe 3 | deslizar-derecha |
| 7 | 32.00 | 7.00 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s | general | zoom-salida | zoom 3; desplazamiento izq. 1; desplazamiento der. 5 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 19.11 s | 21.61 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 24.57 s | 27.07 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 31.20 s | 33.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (25; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | pop-sfx.mp3 | 0.30 s | 0.30 s | 0.25 s | 0.05 s (seco) | 100.0 | justo después del corte de entrada de la escena |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| — | minecraft-xp.mp3 | 5.65 s | 5.65 s | 5.14 s | 0.51 s (whoosh) | auto | relleno: habría 5.3 s sin ningún sonido |
| DATO 1 | whoosh.mp3 | 0.30 s | 8.30 s | 8.05 s | 0.25 s (seco) | 70.0 | justo después del corte de entrada de la escena |
| DATO 1 | minecraft-hit.mp3 | 1.00 s | 9.00 s | 8.88 s | 0.12 s (seco) | 60.0 | 0,5 s tras el inicio de la escena · retrasado 0.50 s para no pisar a whoosh.mp3 |
| DATO 1 | whoosh-sfx-2.mp3 | 4.00 s | 12.00 s | 11.99 s | 0.01 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| DATO 1 | whoosh-wind-sfx.mp3 | 5.00 s | 13.00 s | 12.89 s | 0.11 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| DATO 1 | transition.mp3 | 7.00 s | 15.00 s | 14.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | transition-sfx.mp3 | 0.00 s | 16.00 s | 15.60 s | 0.40 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| — | cartoon-boing.mp3 | 17.55 s | 17.55 s | 17.55 s | 0.00 s (seco) | auto | relleno: habría 3.1 s sin ningún sonido |
| HUMOR | vine-boom.mp3 | 3.11 s | 19.11 s | 18.59 s | 0.52 s (whoosh) | 80.0 | coincide con la aparición del meme · sonido meme de calamardo-tonto.jpg |
| HUMOR | whoosh.mp3 | 4.00 s | 20.00 s | 19.75 s | 0.25 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 5.00 s | 21.00 s | 20.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 4) |
| — | mario-jump-sound.mp3 | 22.65 s | 22.65 s | 22.59 s | 0.06 s (seco) | auto | relleno: habría 3.3 s sin ningún sonido |
| DATO 2 | money-sound-effect.mp3 | 0.30 s | 24.30 s | 23.60 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena |
| extra | bruh.mp3 | 24.57 s | 24.57 s | 24.46 s | 0.11 s (seco) | auto | sonido meme: aparece el meme calamardo-gigachad.jpg (su golpe cae en ese instante) |
| DATO 2 | minecraft-eat.mp3 | 1.00 s | 25.00 s | 24.30 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena · retrasado 0.70 s para no pisar a money-sound-effect.mp3 |
| DATO 2 | transition-sfx.mp3 | 3.00 s | 27.00 s | 26.60 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | whoosh.mp3 | 4.00 s | 28.00 s | 27.75 s | 0.25 s (seco) | auto | corte a plano 6 (deslizar-derecha), en el instante del corte |
| — | minecraft-xp.mp3 | 29.60 s | 29.60 s | 29.09 s | 0.51 s (whoosh) | auto | relleno: habría 3.2 s sin ningún sonido |
| extra | oh-my-gooood.mp3 | 31.20 s | 31.20 s | 30.50 s | 0.70 s (whoosh) | auto | sonido meme: aparece el meme bobesponja-fracasado.jpg (su golpe cae en ese instante) |
| CIERRE | roblox-dead-ohhh.mp3 | 0.30 s | 32.30 s | 31.76 s | 0.54 s (seco) | 60.0 | justo después del corte de entrada de la escena |
| CIERRE | bruh.mp3 | 1.00 s | 33.00 s | 32.89 s | 0.11 s (seco) | 50.0 | justo después del corte de entrada de la escena · retrasado 0.70 s para no pisar a roblox-dead-ohhh.mp3 |
| — | cartoon-boing.mp3 | 35.00 s | 35.00 s | 35.00 s | 0.00 s (seco) | auto | relleno: habría 4.0 s sin ningún sonido |
| CIERRE | transition.mp3 | 5.00 s | 37.00 s | 36.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la derecha (plano 7) |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–15.6 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.6 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.6 s: pausa/menú detectado (t=[9.5, 9.75], texto '; Sa aes) ny ap S Bc ee ic mse A) 4 GAME PAUSED On eens ial:'); se descarta y se usan solo los trozos limpios [[1.1, 8.9]]
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -12.1 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 11:27 UTC

### pvz-001-lanzaguisantes: ❌ FALLO (no se sube)

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 39.00 s, total 39.00 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -16.4 dB, máximo -0.7 dB |
| El audio no satura | ✅ | máximo -0.7 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 104/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 68 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12, 16, 20, 24, 28, 32 s |
| Máximo 2 golpes de zoom | ✅ | 2 golpes |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Más zooms y desplazamientos de cámara en vez de cortes | ✅ | 8 zooms (2 golpes) y 8 desplazamientos (5 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ⚠️ | 27 sonidos; separación mínima 0.00 s; juntos: [(8.3, 8.5), (24.3, 24.3), (32.3, 32.3)] |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 27 efectos |
| Nunca más de 3 s sin sonido | ✅ | hueco máximo 2.70 s entre 27 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 2 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ❌ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 19.11-21.61 s, calamardo-gigachad.jpg 24.57-27.07 s, bobesponja-fracasado.jpg 31.2-33.7 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → vine-boom.mp3 a 19.11 s; calamardo-gigachad.jpg → bruh.mp3 a 24.57 s; bobesponja-fracasado.jpg → oh-my-gooood.mp3 a 31.2 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos abajo (nada centrado en el borde superior) | ✅ | subtítulos centrados en y=1460 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 27 sonidos con hora |
| Los efectos no tapan la voz | ✅ | pico efectos -12.0 dB, pico voz -7.1 dB |

**Avisos:**
- 8 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (la planta entra con un pop grande (intro)); transition-sfx.mp3 a 8.00 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh-wind-sfx.mp3 a 24.00 s (corte a plano 5 (zoom), en el instante del corte); whoosh-sfx-2.mp3 a 32.00 s (corte a plano 7 (disolver), en el instante del corte); funny-whoosh-sfx.mp3 a 19.00 s (golpe de zoom del plano 3); funny-whoosh-sfx.mp3 a 31.00 s (golpe de zoom del plano 6); whoosh.mp3 a 9.00 s (desplazamiento rápido a la izquierda (plano 1)); transition.mp3 a 25.00 s (desplazamiento rápido a la derecha (plano 5))

- Escenas alargadas porque la voz no cabía: GANCHO (+1.0 s)

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Día.mp4` 7.0–15.4 s | acercamiento | paneo | zoom 5.4 | — |
| 1 | 8.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 104.0–108.4 s | general | zoom-lento | zoom 3; desplazamiento izq. 1 | deslizar-izquierda |
| 2 | 12.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 108.0–112.4 s | lateral | zoom-salida | desplazamiento der. 1; desplazamiento izq. 3 | circulo |
| 3 | 16.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–8.4 s | acercamiento | quieta | zoom 1; golpe 3 | pixelar |
| 4 | 20.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 8.0–12.4 s | general | zoom-entrada | zoom 3; desplazamiento izq. 1 | barrido |
| 5 | 24.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 1.1–5.5 s | lateral | paneo | desplazamiento der. 1; desplazamiento izq. 3 | zoom |
| 6 | 28.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 4.0–8.4 s | acercamiento | zoom-lento | zoom 1; golpe 3 | deslizar-derecha |
| 7 | 32.00 | 7.00 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s | general | zoom-salida | zoom 3; desplazamiento izq. 1; desplazamiento der. 5 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 19.11 s | 21.61 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 24.57 s | 27.07 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 31.20 s | 33.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (27; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | pop-sfx.mp3 | 0.30 s | 0.30 s | 0.25 s | 0.05 s (seco) | 100.0 | justo después del corte de entrada de la escena |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| — | minecraft-xp.mp3 | 5.65 s | 5.65 s | 5.14 s | 0.51 s (whoosh) | auto | relleno: habría 5.3 s sin ningún sonido |
| DATO 1 | whoosh.mp3 | 0.30 s | 8.30 s | 8.05 s | 0.25 s (seco) | 70.0 | justo después del corte de entrada de la escena |
| DATO 1 | minecraft-hit.mp3 | 0.50 s | 8.50 s | 8.38 s | 0.12 s (seco) | 60.0 | 0,5 s tras el inicio de la escena |
| — | cartoon-boing.mp3 | 10.25 s | 10.25 s | 10.25 s | 0.00 s (seco) | auto | relleno: habría 3.5 s sin ningún sonido |
| DATO 1 | whoosh-sfx-2.mp3 | 4.00 s | 12.00 s | 11.99 s | 0.01 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| DATO 1 | whoosh-wind-sfx.mp3 | 5.00 s | 13.00 s | 12.89 s | 0.11 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| DATO 1 | transition.mp3 | 7.00 s | 15.00 s | 14.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | transition-sfx.mp3 | 0.00 s | 16.00 s | 15.60 s | 0.40 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| — | mario-jump-sound.mp3 | 17.55 s | 17.55 s | 17.50 s | 0.06 s (seco) | auto | relleno: habría 3.1 s sin ningún sonido |
| HUMOR | vine-boom.mp3 | 3.11 s | 19.11 s | 18.59 s | 0.52 s (whoosh) | 80.0 | coincide con la aparición del meme · sonido meme de calamardo-tonto.jpg |
| HUMOR | whoosh.mp3 | 4.00 s | 20.00 s | 19.75 s | 0.25 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 5.00 s | 21.00 s | 20.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 4) |
| — | minecraft-xp.mp3 | 22.65 s | 22.65 s | 22.14 s | 0.51 s (whoosh) | auto | relleno: habría 3.3 s sin ningún sonido |
| DATO 2 | money-sound-effect.mp3 | 0.30 s | 24.30 s | 23.60 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena |
| DATO 2 | minecraft-eat.mp3 | 0.30 s | 24.30 s | 23.60 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena |
| extra | bruh.mp3 | 24.57 s | 24.57 s | 24.46 s | 0.11 s (seco) | auto | sonido meme: aparece el meme calamardo-gigachad.jpg (su golpe cae en ese instante) |
| DATO 2 | transition-sfx.mp3 | 3.00 s | 27.00 s | 26.60 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | whoosh.mp3 | 4.00 s | 28.00 s | 27.75 s | 0.25 s (seco) | auto | corte a plano 6 (deslizar-derecha), en el instante del corte |
| — | cartoon-boing.mp3 | 29.60 s | 29.60 s | 29.60 s | 0.00 s (seco) | auto | relleno: habría 3.2 s sin ningún sonido |
| extra | oh-my-gooood.mp3 | 31.20 s | 31.20 s | 30.50 s | 0.70 s (whoosh) | auto | sonido meme: aparece el meme bobesponja-fracasado.jpg (su golpe cae en ese instante) |
| CIERRE | roblox-dead-ohhh.mp3 | 0.30 s | 32.30 s | 31.76 s | 0.54 s (seco) | 60.0 | justo después del corte de entrada de la escena |
| CIERRE | bruh.mp3 | 0.30 s | 32.30 s | 32.19 s | 0.11 s (seco) | 50.0 | justo después del corte de entrada de la escena |
| CIERRE | whoosh-wind-sfx.mp3 | 1.00 s | 33.00 s | 32.89 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |
| — | mario-jump-sound.mp3 | 35.00 s | 35.00 s | 34.94 s | 0.06 s (seco) | auto | relleno: habría 4.0 s sin ningún sonido |
| CIERRE | transition.mp3 | 5.00 s | 37.00 s | 36.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la derecha (plano 7) |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–15.6 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.6 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.6 s: pausa/menú detectado (t=[9.5, 9.75], texto '; Sa aes) ny ap S Bc ee ic mse A) 4 GAME PAUSED On eens ial:'); se descarta y se usan solo los trozos limpios [[1.1, 8.9]]
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -12.0 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

No se sube al Release porque falló la calidad.


#### 2026-12-13 11:05 UTC

### pvz-001-lanzaguisantes: ❌ FALLO (no se sube)

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 39.00 s, total 39.00 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -16.4 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 103/255 |
| Sin fotograma negro al final | ✅ | luminosidad 104/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 68 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8 s |
| Solo 7 cortes en todo el Short | ✅ | 7 cortes en t=8, 12, 16, 20, 24, 28, 32 s |
| Máximo 2 golpes de zoom | ✅ | 2 golpes |
| Cada plano con movimiento distinto del anterior | ✅ | 8 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 7 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Más zooms y desplazamientos de cámara en vez de cortes | ✅ | 8 zooms (2 golpes) y 8 desplazamientos (5 a la izquierda, 3 a la derecha) |
| Un sonido en cada corte, en su instante | ✅ | 7 cortes con sonido a ±0,35 s |
| Ningún par de sonidos a menos de 0.7 s (salvo el de un meme) | ⚠️ | 27 sonidos; separación mínima 0.00 s; juntos: [(8.3, 8.5), (24.3, 24.3), (32.3, 32.3)] |
| Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo | ✅ | golpe medido en 27 efectos |
| Nunca más de 3 s sin sonido | ✅ | hueco máximo 2.70 s entre 27 efectos |
| Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca) | ✅ | 2 golpes de zoom |
| La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer | ❌ | entrada a 0.1 s; sin recortes de la planta durante el vídeo |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 19.11-21.61 s, calamardo-gigachad.jpg 24.57-27.07 s, bobesponja-fracasado.jpg 31.2-33.7 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → vine-boom.mp3 a 19.11 s; calamardo-gigachad.jpg → bruh.mp3 a 24.57 s; bobesponja-fracasado.jpg → oh-my-gooood.mp3 a 31.2 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos abajo (nada centrado en el borde superior) | ✅ | subtítulos centrados en y=1460 (intro y=1470); título del almanaque en y=None, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 2 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 27 sonidos con hora |
| Los efectos no tapan la voz | ✅ | pico efectos -12.0 dB, pico voz -7.1 dB |

**Avisos:**
- 8 efectos descartados por quedar a menos de 0.7 s de otro: pop-sfx.mp3 a 0.10 s (la planta entra con un pop grande (intro)); transition-sfx.mp3 a 8.00 s (corte a plano 1 (deslizar-izquierda), en el instante del corte); whoosh-wind-sfx.mp3 a 24.00 s (corte a plano 5 (zoom), en el instante del corte); whoosh-sfx-2.mp3 a 32.00 s (corte a plano 7 (disolver), en el instante del corte); funny-whoosh-sfx.mp3 a 19.00 s (golpe de zoom del plano 3); funny-whoosh-sfx.mp3 a 31.00 s (golpe de zoom del plano 6); whoosh.mp3 a 9.00 s (desplazamiento rápido a la izquierda (plano 1)); transition.mp3 a 25.00 s (desplazamiento rápido a la derecha (plano 5))

- Escenas alargadas porque la voz no cabía: GANCHO (+1.0 s)

**Planos (8; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Día.mp4` 7.0–15.4 s | acercamiento | paneo | zoom 5.4 | — |
| 1 | 8.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 104.0–108.4 s | general | zoom-lento | zoom 3; desplazamiento izq. 1 | deslizar-izquierda |
| 2 | 12.00 | 4.00 | DATO 1 | `Nivel.1-4Dia.mp4` 108.0–112.4 s | lateral | zoom-salida | desplazamiento der. 1; desplazamiento izq. 3 | circulo |
| 3 | 16.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–8.4 s | acercamiento | quieta | zoom 1; golpe 3 | pixelar |
| 4 | 20.00 | 4.00 | HUMOR | `Gameplay Nivel Piscina.mp4` 8.0–12.4 s | general | zoom-entrada | zoom 3; desplazamiento izq. 1 | barrido |
| 5 | 24.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 1.1–5.5 s | lateral | paneo | desplazamiento der. 1; desplazamiento izq. 3 | zoom |
| 6 | 28.00 | 4.00 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 4.0–8.4 s | acercamiento | zoom-lento | zoom 1; golpe 3 | deslizar-derecha |
| 7 | 32.00 | 7.00 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–17.0 s | general | zoom-salida | zoom 3; desplazamiento izq. 1; desplazamiento der. 5 | disolver |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-recorte | lanzaguisantes.png | 0.10 s | 3.00 s |  |
| meme | calamardo-tonto.jpg | 19.11 s | 21.61 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 24.57 s | 27.07 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 31.20 s | 33.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (27; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |
|---|---|---|---|---|---|---|---|
| GANCHO | pop-sfx.mp3 | 0.30 s | 0.30 s | 0.25 s | 0.05 s (seco) | 100.0 | justo después del corte de entrada de la escena |
| INTRO | transition.mp3 | 3.00 s | 3.00 s | 2.71 s | 0.29 s (seco) | auto | fin de la intro: aparece el gameplay |
| — | minecraft-xp.mp3 | 5.65 s | 5.65 s | 5.14 s | 0.51 s (whoosh) | auto | relleno: habría 5.3 s sin ningún sonido |
| DATO 1 | whoosh.mp3 | 0.30 s | 8.30 s | 8.05 s | 0.25 s (seco) | 70.0 | justo después del corte de entrada de la escena |
| DATO 1 | minecraft-hit.mp3 | 0.50 s | 8.50 s | 8.38 s | 0.12 s (seco) | 60.0 | 0,5 s tras el inicio de la escena |
| — | cartoon-boing.mp3 | 10.25 s | 10.25 s | 10.25 s | 0.00 s (seco) | auto | relleno: habría 3.5 s sin ningún sonido |
| DATO 1 | whoosh-sfx-2.mp3 | 4.00 s | 12.00 s | 11.99 s | 0.01 s (seco) | auto | corte a plano 2 (circulo), en el instante del corte |
| DATO 1 | whoosh-wind-sfx.mp3 | 5.00 s | 13.00 s | 12.89 s | 0.11 s (seco) | auto | desplazamiento rápido a la derecha (plano 2) |
| DATO 1 | transition.mp3 | 7.00 s | 15.00 s | 14.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la izquierda (plano 2) |
| HUMOR | transition-sfx.mp3 | 0.00 s | 16.00 s | 15.60 s | 0.40 s (seco) | auto | corte a plano 3 (pixelar), en el instante del corte |
| — | mario-jump-sound.mp3 | 17.55 s | 17.55 s | 17.50 s | 0.06 s (seco) | auto | relleno: habría 3.1 s sin ningún sonido |
| HUMOR | vine-boom.mp3 | 3.11 s | 19.11 s | 18.59 s | 0.52 s (whoosh) | 80.0 | coincide con la aparición del meme · sonido meme de calamardo-tonto.jpg |
| HUMOR | whoosh.mp3 | 4.00 s | 20.00 s | 19.75 s | 0.25 s (seco) | auto | corte a plano 4 (barrido), en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 5.00 s | 21.00 s | 20.99 s | 0.01 s (seco) | auto | desplazamiento rápido a la izquierda (plano 4) |
| — | minecraft-xp.mp3 | 22.65 s | 22.65 s | 22.14 s | 0.51 s (whoosh) | auto | relleno: habría 3.3 s sin ningún sonido |
| DATO 2 | money-sound-effect.mp3 | 0.30 s | 24.30 s | 23.60 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena |
| DATO 2 | minecraft-eat.mp3 | 0.30 s | 24.30 s | 23.60 s | 0.70 s (whoosh) | 50.0 | justo después del corte de entrada de la escena |
| extra | bruh.mp3 | 24.57 s | 24.57 s | 24.46 s | 0.11 s (seco) | auto | sonido meme: aparece el meme calamardo-gigachad.jpg (su golpe cae en ese instante) |
| DATO 2 | transition-sfx.mp3 | 3.00 s | 27.00 s | 26.60 s | 0.40 s (seco) | auto | desplazamiento rápido a la izquierda (plano 5) |
| DATO 2 | whoosh.mp3 | 4.00 s | 28.00 s | 27.75 s | 0.25 s (seco) | auto | corte a plano 6 (deslizar-derecha), en el instante del corte |
| — | cartoon-boing.mp3 | 29.60 s | 29.60 s | 29.60 s | 0.00 s (seco) | auto | relleno: habría 3.2 s sin ningún sonido |
| extra | oh-my-gooood.mp3 | 31.20 s | 31.20 s | 30.50 s | 0.70 s (whoosh) | auto | sonido meme: aparece el meme bobesponja-fracasado.jpg (su golpe cae en ese instante) |
| CIERRE | roblox-dead-ohhh.mp3 | 0.30 s | 32.30 s | 31.76 s | 0.54 s (seco) | 60.0 | justo después del corte de entrada de la escena |
| CIERRE | bruh.mp3 | 0.30 s | 32.30 s | 32.19 s | 0.11 s (seco) | 50.0 | justo después del corte de entrada de la escena |
| CIERRE | whoosh-wind-sfx.mp3 | 1.00 s | 33.00 s | 32.89 s | 0.11 s (seco) | auto | desplazamiento rápido a la izquierda (plano 7) |
| — | mario-jump-sound.mp3 | 35.00 s | 35.00 s | 34.94 s | 0.06 s (seco) | auto | relleno: habría 4.0 s sin ningún sonido |
| CIERRE | transition.mp3 | 5.00 s | 37.00 s | 36.71 s | 0.29 s (seco) | auto | desplazamiento rápido a la derecha (plano 7) |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–15.6 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.6 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.6 s: pausa/menú detectado (t=[9.5, 9.75], texto '; Sa aes) ny ap S Bc ee ic mse A) 4 GAME PAUSED On eens ial:'); se descarta y se usan solo los trozos limpios [[1.1, 8.9]]
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -12.0 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

No se sube al Release porque falló la calidad.


#### 2026-12-13 10:06 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse) | ✅ | vídeo 39.00 s, total 39.00 s |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -16.4 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 107/255 |
| Sin fotograma negro al final | ✅ | luminosidad 131/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 68 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8.0 s |
| Un corte cada 1-2 s tras el primero | ✅ | 20 planos; duraciones 1.05-1.93 s |
| Máximo 2 golpes de zoom | ✅ | 2 golpes |
| Cada plano con movimiento distinto del anterior | ✅ | 21 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Solo 7 transiciones distintas en todo el Short | ✅ | 7 distintas (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom) en 10 cortes con transición |
| Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales) | ✅ | ninguna repite en menos de 6 cortes |
| Sin transición: zoom lento o desplazamiento rápido | ✅ | 10 cortes directos: zoom-lento, desliza-der, zoom-lento, desliza-izq, zoom-lento, desliza-der, zoom-lento, desliza-izq, zoom-lento, desliza-der |
| Un sonido en cada corte, en su instante | ✅ | 20 cortes con sonido a ±0,25 s |
| Nunca más de 2.5 s sin sonido | ✅ | hueco máximo 1.93 s entre 38 efectos |
| Sonido en cada golpe de zoom | ✅ | 2 golpes |
| Sonido en cada entrada de la planta | ✅ | 2 entradas |
| El recorte de la planta dura como máximo 3 s | ✅ | 1 apariciones fuera de la intro |
| 2 o 3 memes por Short | ✅ | 3 memes: calamardo-tonto.jpg 19.11-21.61 s, calamardo-gigachad.jpg 24.57-27.07 s, bobesponja-fracasado.jpg 31.2-33.7 s |
| Memes en x=0, y=-550 desde el centro de la pantalla | ✅ | calamardo-tonto.jpg: centro [540, 410] (0, -550), tamaño [688, 519]; calamardo-gigachad.jpg: centro [540, 410] (0, -550), tamaño [521, 519]; bobesponja-fracasado.jpg: centro [540, 410] (0, -550), tamaño [292, 519] |
| Cada meme dispara su sonido en el mismo instante | ✅ | calamardo-tonto.jpg → vine-boom.mp3 a 19.11 s; calamardo-gigachad.jpg → bruh.mp3 a 24.57 s; bobesponja-fracasado.jpg → oh-my-gooood.mp3 a 31.2 s |
| Sin texto principal (nada encima del logo) | ✅ | no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro |
| Subtítulos abajo (nada centrado en el borde superior) | ✅ | subtítulos centrados en y=1460 (intro y=1700); título del almanaque en y=1353, debajo de la tarjeta |
| Ningún subtítulo con caja de fondo | ✅ | 3 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 38 sonidos con hora |
| Los efectos no tapan la voz | ✅ | pico efectos -10.3 dB, pico voz -7.1 dB |

- Escenas alargadas porque la voz no cabía: GANCHO (+1.0 s)

**Planos (21; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento | Transición de entrada |
|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Día.mp4` 7.0–15.4 s | acercamiento | paneo | corte directo |
| 1 | 8.00 | 1.87 | DATO 1 | `Nivel.1-4Dia.mp4` 104.0–106.0 s | general | zoom-salida | deslizar-izquierda |
| 2 | 9.87 | 1.20 | DATO 1 | `Nivel.1-4Dia.mp4` 105.9–107.5 s | lateral | zoom-lento | corte directo |
| 3 | 11.06 | 1.87 | DATO 1 | `Nivel.1-4Dia.mp4` 107.1–109.1 s | acercamiento | golpe (golpe de zoom) | circulo |
| 4 | 12.93 | 1.14 | DATO 1 | `Nivel.1-4Dia.mp4` 108.9–110.5 s | general | desliza-der | corte directo |
| 5 | 14.07 | 1.93 | DATO 1 | `Nivel.1-4Dia.mp4` 110.1–112.1 s | lateral | quieta | pixelar |
| 6 | 16.00 | 1.90 | HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–6.3 s | acercamiento | zoom-lento | corte directo |
| 7 | 17.90 | 1.16 | HUMOR | `Gameplay Nivel Piscina.mp4` 5.9–7.2 s | general | paneo | barrido |
| 8 | 19.07 | 1.87 | HUMOR | `Gameplay Nivel Piscina.mp4` 7.1–9.3 s | lateral | desliza-izq | corte directo |
| 9 | 20.93 | 1.20 | HUMOR | `Gameplay Nivel Piscina.mp4` 8.9–10.3 s | acercamiento | golpe (golpe de zoom) | zoom |
| 10 | 22.13 | 1.87 | HUMOR | `Gameplay Nivel Piscina.mp4` 10.1–12.4 s | general | zoom-lento | corte directo |
| 11 | 24.00 | 1.87 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 0.0–2.0 s | lateral | zoom-entrada | deslizar-derecha |
| 12 | 25.87 | 1.20 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 1.9–3.5 s | acercamiento | desliza-der | corte directo |
| 13 | 27.07 | 1.87 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 3.1–5.1 s | general | zoom-salida | disolver |
| 14 | 28.93 | 1.20 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 4.9–6.5 s | lateral | zoom-lento | corte directo |
| 15 | 30.13 | 1.87 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 6.1–8.1 s | acercamiento | quieta | deslizar-izquierda |
| 16 | 32.00 | 1.64 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–12.0 s | general | desliza-izq | corte directo |
| 17 | 33.64 | 1.05 | CIERRE | `Gameplay Nivel Piscina2.mp4` 11.6–12.8 s | lateral | paneo | circulo |
| 18 | 34.68 | 1.64 | CIERRE | `Gameplay Nivel Piscina2.mp4` 12.7–14.7 s | acercamiento | zoom-lento | corte directo |
| 19 | 36.32 | 1.08 | CIERRE | `Gameplay Nivel Piscina2.mp4` 14.3–15.5 s | general | zoom-entrada | pixelar |
| 20 | 37.40 | 1.60 | CIERRE | `Gameplay Nivel Piscina2.mp4` 15.4–17.0 s | lateral | desliza-der | corte directo |

Transiciones distintas usadas: **7** (barrido, circulo, deslizar-derecha, deslizar-izquierda, disolver, pixelar, zoom).

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta | Posición |
|---|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |  |
| intro-almanaque | lanzaguisantes.png | 0.00 s | 1.50 s |  |
| intro-recorte | lanzaguisantes.png | 1.50 s | 3.00 s |  |
| recorte | lanzaguisantes.png | 8.50 s | 11.50 s |  |
| meme | calamardo-tonto.jpg | 19.11 s | 21.61 s | centro [540, 410] = (0, -550) desde el centro; tamaño [688, 519]; esquina sup. izq. [196, 151] |
| meme | calamardo-gigachad.jpg | 24.57 s | 27.07 s | centro [540, 410] = (0, -550) desde el centro; tamaño [521, 519]; esquina sup. izq. [280, 151] |
| meme | bobesponja-fracasado.jpg | 31.20 s | 33.70 s | centro [540, 410] = (0, -550) desde el centro; tamaño [292, 519]; esquina sup. izq. [394, 151] |

**Sonidos (38; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | t vídeo | Vol. guion | Motivo |
|---|---|---|---|---|---|
| INTRO | transition.mp3 | 0.00 s | 0.00 s | auto | aparece el almanaque (inicio de la intro) |
| GANCHO | pop-sfx.mp3 | 0.30 s | 0.30 s | 100.0 | justo después del corte de entrada de la escena |
| INTRO | pop-sfx.mp3 | 1.50 s | 1.50 s | auto | el recorte de la planta entra con un pop (intro) |
| INTRO | transition-sfx.mp3 | 2.95 s | 2.95 s | auto | fin de la intro: aparece el gameplay |
| — | minecraft-xp.mp3 | 4.62 s | 4.62 s | auto | relleno: habría 5.0 s sin ningún sonido |
| — | cartoon-boing.mp3 | 6.28 s | 6.28 s | auto | relleno: habría 5.0 s sin ningún sonido |
| DATO 1 | whoosh.mp3 | -0.05 s | 7.95 s | auto | corte a plano 1 (deslizar-izquierda), justo en el instante del corte |
| DATO 1 | whoosh.mp3 | 0.30 s | 8.30 s | 70.0 | justo después del corte de entrada de la escena |
| DATO 1 | minecraft-hit.mp3 | 0.50 s | 8.50 s | 60.0 | coincide con la aparición del recorte/ficha/meme |
| DATO 1 | anime-pop-sfx.mp3 | 0.68 s | 8.68 s | auto | entrada con pop de lanzaguisantes.png (desplazado 0,18 s para no solaparse con otro efecto) |
| DATO 1 | whoosh-sfx-2.mp3 | 1.82 s | 9.82 s | auto | corte a plano 2 (corte directo), justo en el instante del corte |
| DATO 1 | whoosh-wind-sfx.mp3 | 3.02 s | 11.02 s | auto | corte a plano 3 (circulo), justo en el instante del corte |
| DATO 1 | funny-whoosh-sfx.mp3 | 3.19 s | 11.19 s | auto | golpe de zoom del plano 3 |
| DATO 1 | transition.mp3 | 4.88 s | 12.88 s | auto | corte a plano 4 (corte directo), justo en el instante del corte |
| DATO 1 | transition-sfx.mp3 | 6.02 s | 14.02 s | auto | corte a plano 5 (pixelar), justo en el instante del corte |
| HUMOR | whoosh.mp3 | -0.05 s | 15.95 s | auto | corte a plano 6 (corte directo), justo en el instante del corte |
| HUMOR | whoosh-sfx-2.mp3 | 1.85 s | 17.85 s | auto | corte a plano 7 (barrido), justo en el instante del corte |
| HUMOR | whoosh-wind-sfx.mp3 | 3.02 s | 19.02 s | auto | corte a plano 8 (corte directo), justo en el instante del corte |
| HUMOR | vine-boom.mp3 | 3.11 s | 19.11 s | 80.0 | coincide con la aparición del recorte/ficha/meme · sonido meme de calamardo-tonto.jpg |
| HUMOR | transition.mp3 | 4.88 s | 20.89 s | auto | corte a plano 9 (zoom), justo en el instante del corte |
| HUMOR | funny-whoosh-sfx.mp3 | 5.05 s | 21.05 s | auto | golpe de zoom del plano 9 |
| HUMOR | transition-sfx.mp3 | 6.08 s | 22.08 s | auto | corte a plano 10 (corte directo), justo en el instante del corte |
| DATO 2 | whoosh.mp3 | -0.05 s | 23.95 s | auto | corte a plano 11 (deslizar-derecha), justo en el instante del corte |
| DATO 2 | money-sound-effect.mp3 | 0.30 s | 24.30 s | 50.0 | justo después del corte de entrada de la escena |
| DATO 2 | minecraft-eat.mp3 | 0.30 s | 24.30 s | 50.0 | justo después del corte de entrada de la escena |
| extra | bruh.mp3 | 24.57 s | 24.57 s | auto | sonido meme: aparece el meme calamardo-gigachad.jpg (mismo instante) |
| DATO 2 | whoosh-sfx-2.mp3 | 1.82 s | 25.82 s | auto | corte a plano 12 (corte directo), justo en el instante del corte |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.02 s | 27.02 s | auto | corte a plano 13 (disolver), justo en el instante del corte |
| DATO 2 | transition.mp3 | 4.88 s | 28.89 s | auto | corte a plano 14 (corte directo), justo en el instante del corte |
| DATO 2 | transition-sfx.mp3 | 6.08 s | 30.08 s | auto | corte a plano 15 (deslizar-izquierda), justo en el instante del corte |
| extra | oh-my-gooood.mp3 | 31.20 s | 31.20 s | auto | sonido meme: aparece el meme bobesponja-fracasado.jpg (mismo instante) |
| CIERRE | whoosh.mp3 | -0.05 s | 31.95 s | auto | corte a plano 16 (corte directo), justo en el instante del corte |
| CIERRE | roblox-dead-ohhh.mp3 | 0.30 s | 32.30 s | 60.0 | justo después del corte de entrada de la escena |
| CIERRE | bruh.mp3 | 0.30 s | 32.30 s | 50.0 | justo después del corte de entrada de la escena |
| CIERRE | whoosh-sfx-2.mp3 | 1.59 s | 33.59 s | auto | corte a plano 17 (circulo), justo en el instante del corte |
| CIERRE | whoosh-wind-sfx.mp3 | 2.63 s | 34.63 s | auto | corte a plano 18 (corte directo), justo en el instante del corte |
| CIERRE | transition.mp3 | 4.27 s | 36.27 s | auto | corte a plano 19 (pixelar), justo en el instante del corte |
| CIERRE | transition-sfx.mp3 | 5.35 s | 37.35 s | auto | corte a plano 20 (corte directo), justo en el instante del corte |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–15.6 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.6 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.6 s: pausa detectada en t=[9.5, 9.75]; tramo cambiado a 0-9 s (sin comprobar que se vea la planta)
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -10.3 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-13 00:01 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -17.3 dB, máximo -0.9 dB |
| El audio no satura | ✅ | máximo -0.9 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 108/255 |
| Sin fotograma negro al final | ✅ | luminosidad 128/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 73 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8.0 s |
| Un corte cada 1-2 s tras el primero | ✅ | 20 planos; duraciones 1.05-1.93 s |
| Máximo 2 golpes de zoom | ✅ | 2 golpes |
| Cada plano con movimiento distinto del anterior | ✅ | 21 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Una transición distinta en cada corte | ✅ | 20 distintas en 20 cortes |
| Un sonido en cada corte, en su instante | ✅ | 20 cortes con sonido a ±0,25 s |
| Nunca más de 2.5 s sin sonido | ✅ | hueco máximo 1.93 s entre 37 efectos |
| Sonido en cada golpe de zoom | ✅ | 2 golpes |
| Sonido en cada entrada de la planta | ✅ | 2 entradas |
| El recorte de la planta dura como máximo 3 s | ✅ | 1 apariciones fuera de la intro |
| 2 o 3 memes por Short | ✅ | 2 memes: calamardo-tonto.jpg 19.11-21.61 s, calamardo-gigachad.jpg 24.57-27.07 s |
| La superposición no dura más que su escena | ✅ | 5 textos principales |
| Texto principal arriba y subtítulos abajo (nada centrado) | ✅ | texto principal desde y=192, subtítulos centrados en y=1460 (intro y=1700) |
| Ningún subtítulo con caja de fondo | ✅ | 4 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 37 sonidos con hora |
| Los efectos no tapan la voz | ✅ | pico efectos -14.1 dB, pico voz -7.1 dB |

- Escenas alargadas porque la voz no cabía: GANCHO (+1.0 s)

**Planos (21; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento | Transición de entrada |
|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Día.mp4` 7.0–15.3 s | acercamiento | paneo | — |
| 1 | 8.00 | 1.87 | DATO 1 | `Nivel.1-4Dia.mp4` 104.0–106.2 s | general | zoom-entrada | persiana |
| 2 | 9.87 | 1.20 | DATO 1 | `Nivel.1-4Dia.mp4` 105.9–107.4 s | lateral | zoom-salida | recorte-rect |
| 3 | 11.06 | 1.87 | DATO 1 | `Nivel.1-4Dia.mp4` 107.1–109.2 s | acercamiento | golpe (golpe de zoom) | suave-arriba |
| 4 | 12.93 | 1.14 | DATO 1 | `Nivel.1-4Dia.mp4` 108.9–110.4 s | general | quieta | viento |
| 5 | 14.07 | 1.93 | DATO 1 | `Nivel.1-4Dia.mp4` 110.1–112.3 s | lateral | paneo | deslizar-derecha |
| 6 | 16.00 | 1.90 | HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–6.2 s | acercamiento | zoom-entrada | barrido-abajo |
| 7 | 17.90 | 1.16 | HUMOR | `Gameplay Nivel Piscina.mp4` 5.9–7.4 s | general | zoom-salida | suave-izquierda |
| 8 | 19.07 | 1.87 | HUMOR | `Gameplay Nivel Piscina.mp4` 7.1–9.2 s | lateral | quieta | puerta-vertical |
| 9 | 20.93 | 1.20 | HUMOR | `Gameplay Nivel Piscina.mp4` 8.9–10.4 s | acercamiento | golpe (golpe de zoom) | barrido |
| 10 | 22.13 | 1.87 | HUMOR | `Gameplay Nivel Piscina.mp4` 10.1–12.3 s | general | paneo | barrido-derecha |
| 11 | 24.00 | 1.87 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 0.0–2.2 s | lateral | zoom-entrada | fundido-blanco |
| 12 | 25.87 | 1.20 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 1.9–3.4 s | acercamiento | zoom-salida | diagonal-2 |
| 13 | 27.07 | 1.87 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 3.1–5.2 s | general | quieta | circulo |
| 14 | 28.93 | 1.20 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 4.9–6.4 s | lateral | paneo | deslizar-arriba |
| 15 | 30.13 | 1.87 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 6.1–8.3 s | acercamiento | zoom-entrada | distancia |
| 16 | 32.00 | 1.64 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–11.9 s | general | zoom-salida | suave-abajo |
| 17 | 33.64 | 1.05 | CIERRE | `Gameplay Nivel Piscina2.mp4` 11.6–13.0 s | lateral | quieta | cubrir-izquierda |
| 18 | 34.68 | 1.64 | CIERRE | `Gameplay Nivel Piscina2.mp4` 12.7–14.6 s | acercamiento | paneo | disolver |
| 19 | 36.32 | 1.08 | CIERRE | `Gameplay Nivel Piscina2.mp4` 14.3–15.7 s | general | zoom-entrada | circulo-cierra |
| 20 | 37.40 | 1.60 | CIERRE | `Gameplay Nivel Piscina2.mp4` 15.4–17.0 s | lateral | zoom-salida | suave-derecha |

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta |
|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |
| intro-almanaque | lanzaguisantes.png | 0.00 s | 1.50 s |
| intro-recorte | lanzaguisantes.png | 1.50 s | 3.00 s |
| recorte | lanzaguisantes.png | 8.50 s | 11.50 s |
| meme | calamardo-tonto.jpg | 19.11 s | 21.61 s |
| meme | calamardo-gigachad.jpg | 24.57 s | 27.07 s |

**Sonidos (37; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | t vídeo | Vol. guion | Motivo |
|---|---|---|---|---|---|
| INTRO | transition.mp3 | 0.00 s | 0.00 s | auto | aparece el almanaque (inicio de la intro) |
| GANCHO | pop-sfx.mp3 | 0.20 s | 0.20 s | 100.0 | coincide con la aparición del texto principal |
| INTRO | pop-sfx.mp3 | 1.50 s | 1.50 s | auto | el recorte de la planta entra con un pop (intro) |
| INTRO | transition-sfx.mp3 | 2.95 s | 2.95 s | auto | fin de la intro: aparece el gameplay |
| — | minecraft-xp.mp3 | 4.62 s | 4.62 s | auto | relleno: habría 5.0 s sin ningún sonido |
| — | cartoon-boing.mp3 | 6.28 s | 6.28 s | auto | relleno: habría 5.0 s sin ningún sonido |
| DATO 1 | whoosh.mp3 | -0.05 s | 7.95 s | auto | corte a plano 1 (persiana), justo en el instante del corte |
| DATO 1 | minecraft-hit.mp3 | 0.20 s | 8.20 s | 60.0 | coincide con la aparición del texto principal |
| DATO 1 | whoosh.mp3 | 0.50 s | 8.50 s | 70.0 | coincide con la aparición del recorte/ficha/meme |
| DATO 1 | anime-pop-sfx.mp3 | 0.68 s | 8.68 s | auto | entrada con pop de lanzaguisantes.png (desplazado 0,18 s para no solaparse con otro efecto) |
| DATO 1 | whoosh-sfx-2.mp3 | 1.82 s | 9.82 s | auto | corte a plano 2 (recorte-rect), justo en el instante del corte |
| DATO 1 | whoosh-wind-sfx.mp3 | 3.02 s | 11.02 s | auto | corte a plano 3 (suave-arriba), justo en el instante del corte |
| DATO 1 | funny-whoosh-sfx.mp3 | 3.19 s | 11.19 s | auto | golpe de zoom del plano 3 |
| DATO 1 | transition.mp3 | 4.88 s | 12.88 s | auto | corte a plano 4 (viento), justo en el instante del corte |
| DATO 1 | transition-sfx.mp3 | 6.02 s | 14.02 s | auto | corte a plano 5 (deslizar-derecha), justo en el instante del corte |
| HUMOR | whoosh.mp3 | -0.05 s | 15.95 s | auto | corte a plano 6 (barrido-abajo), justo en el instante del corte |
| HUMOR | vine-boom.mp3 | 0.20 s | 16.20 s | 80.0 | coincide con la aparición del texto principal |
| HUMOR | whoosh-sfx-2.mp3 | 1.85 s | 17.85 s | auto | corte a plano 7 (suave-izquierda), justo en el instante del corte |
| HUMOR | whoosh-wind-sfx.mp3 | 3.02 s | 19.02 s | auto | corte a plano 8 (puerta-vertical), justo en el instante del corte |
| HUMOR | transition.mp3 | 4.88 s | 20.89 s | auto | corte a plano 9 (barrido), justo en el instante del corte |
| HUMOR | funny-whoosh-sfx.mp3 | 5.05 s | 21.05 s | auto | golpe de zoom del plano 9 |
| HUMOR | transition-sfx.mp3 | 6.08 s | 22.08 s | auto | corte a plano 10 (barrido-derecha), justo en el instante del corte |
| DATO 2 | whoosh.mp3 | -0.05 s | 23.95 s | auto | corte a plano 11 (fundido-blanco), justo en el instante del corte |
| DATO 2 | money-sound-effect.mp3 | 0.20 s | 24.20 s | 50.0 | coincide con la aparición del texto principal |
| extra | bruh.mp3 | 24.57 s | 24.57 s | auto | aparece el meme calamardo-gigachad.jpg |
| DATO 2 | whoosh-sfx-2.mp3 | 1.82 s | 25.82 s | auto | corte a plano 12 (diagonal-2), justo en el instante del corte |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.02 s | 27.02 s | auto | corte a plano 13 (circulo), justo en el instante del corte |
| DATO 2 | transition.mp3 | 4.88 s | 28.89 s | auto | corte a plano 14 (deslizar-arriba), justo en el instante del corte |
| DATO 2 | transition-sfx.mp3 | 6.08 s | 30.08 s | auto | corte a plano 15 (distancia), justo en el instante del corte |
| DATO 2 | minecraft-eat.mp3 | 6.80 s | 30.80 s | 50.0 | cerca del final de la escena |
| CIERRE | whoosh.mp3 | -0.05 s | 31.95 s | auto | corte a plano 16 (suave-abajo), justo en el instante del corte |
| CIERRE | roblox-dead-ohhh.mp3 | 0.20 s | 32.20 s | 60.0 | coincide con la aparición del texto principal |
| CIERRE | whoosh-sfx-2.mp3 | 1.59 s | 33.59 s | auto | corte a plano 17 (cubrir-izquierda), justo en el instante del corte |
| CIERRE | whoosh-wind-sfx.mp3 | 2.63 s | 34.63 s | auto | corte a plano 18 (disolver), justo en el instante del corte |
| CIERRE | transition.mp3 | 4.27 s | 36.27 s | auto | corte a plano 19 (circulo-cierra), justo en el instante del corte |
| CIERRE | transition-sfx.mp3 | 5.35 s | 37.35 s | auto | corte a plano 20 (suave-derecha), justo en el instante del corte |
| CIERRE | bruh.mp3 | 5.80 s | 37.80 s | 50.0 | cerca del final de la escena |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–15.6 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.6 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.6 s: pausa detectada en t=[9.5, 9.75]; tramo cambiado a 0-9 s (sin comprobar que se vea la planta)
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -14.1 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


#### 2026-12-12 23:48 UTC

### pvz-001-lanzaguisantes: ✅ OK

| Comprobación | Resultado | Detalle |
|---|---|---|
| El archivo existe | ✅ | trabajo/pvz/short.mp4 |
| El archivo se abre (ffprobe) | ✅ | mov,mp4,m4a,3gp,3g2,mj2 |
| Resolución 1080x1920 | ✅ | 1080x1920 |
| 30 fps | ✅ | 30.0 fps |
| Vídeo H.264 | ✅ | h264 |
| Audio AAC presente | ✅ | aac |
| Duración dentro de ±1 s de 38 s | ✅ | 39.00 s |
| Duración entre 30 y 45 s (objetivo del canal) | ✅ | 39.00 s |
| El audio no está en silencio | ✅ | volumen medio -17.3 dB, máximo -0.8 dB |
| El audio no satura | ✅ | máximo -0.8 dB |
| Sin fotograma negro al inicio | ✅ | luminosidad 108/255 |
| Sin fotograma negro al final | ✅ | luminosidad 128/255 |
| Todas las escenas tienen su clip de gameplay | ✅ | sí |
| Hay voz en el Short | ✅ | 5 pistas de voz |
| Subtítulos generados | ✅ | 73 subtítulos |
| Ningún tramo usa una pantalla de pausa/menú | ✅ | 5 tramos revisados con OCR |
| OCR del vídeo final sin 'GAME PAUSED' | ✅ | 0 fotogramas con pausa (revisado cada 0,5 s) |
| Primer corte a los 8 s | ✅ | primer corte en 8.0 s |
| Un corte cada 1-2 s tras el primero | ✅ | 20 planos; duraciones 1.05-1.93 s |
| Máximo 2 golpes de zoom | ✅ | 2 golpes |
| Cada plano con movimiento distinto del anterior | ✅ | 21 planos sin repetir seguidos |
| Encuadres alternados (nunca el mismo en planos seguidos) | ✅ | general / acercamiento / lateral alternados |
| Una transición distinta en cada corte | ✅ | 20 distintas en 20 cortes |
| Un sonido en cada corte, en su instante | ✅ | 20 cortes con sonido a ±0,25 s |
| Nunca más de 2.5 s sin sonido | ✅ | hueco máximo 1.93 s entre 37 efectos |
| Sonido en cada golpe de zoom | ✅ | 2 golpes |
| Sonido en cada entrada de la planta | ✅ | 2 entradas |
| El recorte de la planta dura como máximo 3 s | ✅ | 1 apariciones fuera de la intro |
| 2 o 3 memes por Short | ✅ | 2 memes: calamardo-tonto.jpg 19.11-21.61 s, calamardo-gigachad.jpg 24.57-27.07 s |
| La superposición no dura más que su escena | ✅ | 5 textos principales |
| Texto principal arriba y subtítulos abajo (nada centrado) | ✅ | texto principal desde y=192, subtítulos centrados en y=1460 (intro y=1700) |
| Ningún subtítulo con caja de fondo | ✅ | 4 estilos, todos con solo borde negro (fuente Luckiest Guy) |
| Cada sonido tiene su hora exacta | ✅ | 37 sonidos con hora |
| Los efectos no tapan la voz | ✅ | pico efectos -14.1 dB, pico voz -7.1 dB |

- Escenas alargadas porque la voz no cabía: GANCHO (+1.0 s)

**Planos (21; plano largo inicial y luego un corte cada 1-2 s):**

| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento | Transición de entrada |
|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 8.00 | GANCHO | `Gameplay Nivel Día.mp4` 7.0–15.3 s | acercamiento | paneo | — |
| 1 | 8.00 | 1.87 | DATO 1 | `Nivel.1-4Dia.mp4` 104.0–106.2 s | general | zoom-entrada | persiana |
| 2 | 9.87 | 1.20 | DATO 1 | `Nivel.1-4Dia.mp4` 105.9–107.4 s | lateral | zoom-salida | recorte-rect |
| 3 | 11.06 | 1.87 | DATO 1 | `Nivel.1-4Dia.mp4` 107.1–109.2 s | acercamiento | golpe (golpe de zoom) | suave-arriba |
| 4 | 12.93 | 1.14 | DATO 1 | `Nivel.1-4Dia.mp4` 108.9–110.4 s | general | quieta | viento |
| 5 | 14.07 | 1.93 | DATO 1 | `Nivel.1-4Dia.mp4` 110.1–112.3 s | lateral | paneo | deslizar-derecha |
| 6 | 16.00 | 1.90 | HUMOR | `Gameplay Nivel Piscina.mp4` 4.0–6.2 s | acercamiento | zoom-entrada | barrido-abajo |
| 7 | 17.90 | 1.16 | HUMOR | `Gameplay Nivel Piscina.mp4` 5.9–7.4 s | general | zoom-salida | suave-izquierda |
| 8 | 19.07 | 1.87 | HUMOR | `Gameplay Nivel Piscina.mp4` 7.1–9.2 s | lateral | quieta | puerta-vertical |
| 9 | 20.93 | 1.20 | HUMOR | `Gameplay Nivel Piscina.mp4` 8.9–10.4 s | acercamiento | golpe (golpe de zoom) | barrido |
| 10 | 22.13 | 1.87 | HUMOR | `Gameplay Nivel Piscina.mp4` 10.1–12.3 s | general | paneo | barrido-derecha |
| 11 | 24.00 | 1.87 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 0.0–2.2 s | lateral | zoom-entrada | fundido-blanco |
| 12 | 25.87 | 1.20 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 1.9–3.4 s | acercamiento | zoom-salida | diagonal-2 |
| 13 | 27.07 | 1.87 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 3.1–5.2 s | general | quieta | circulo |
| 14 | 28.93 | 1.20 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 4.9–6.4 s | lateral | paneo | deslizar-arriba |
| 15 | 30.13 | 1.87 | DATO 2 | `Gameplay Nivel Piscina3.mp4` 6.1–8.3 s | acercamiento | zoom-entrada | distancia |
| 16 | 32.00 | 1.64 | CIERRE | `Gameplay Nivel Piscina2.mp4` 10.0–11.9 s | general | zoom-salida | suave-abajo |
| 17 | 33.64 | 1.05 | CIERRE | `Gameplay Nivel Piscina2.mp4` 11.6–13.0 s | lateral | quieta | cubrir-izquierda |
| 18 | 34.68 | 1.64 | CIERRE | `Gameplay Nivel Piscina2.mp4` 12.7–14.6 s | acercamiento | paneo | disolver |
| 19 | 36.32 | 1.08 | CIERRE | `Gameplay Nivel Piscina2.mp4` 14.3–15.7 s | general | zoom-entrada | circulo-cierra |
| 20 | 37.40 | 1.60 | CIERRE | `Gameplay Nivel Piscina2.mp4` 15.4–17.0 s | lateral | zoom-salida | suave-derecha |

**Capas de imagen (hora exacta en el vídeo):**

| Capa | Archivo | Desde | Hasta |
|---|---|---|---|
| intro-campo | campo-2300.png | 0.00 s | 3.00 s |
| intro-almanaque | lanzaguisantes.png | 0.00 s | 1.50 s |
| intro-recorte | lanzaguisantes.png | 1.50 s | 3.00 s |
| recorte | lanzaguisantes.png | 8.50 s | 11.50 s |
| meme | calamardo-tonto.jpg | 19.11 s | 21.61 s |
| meme | calamardo-gigachad.jpg | 24.57 s | 27.07 s |

**Sonidos (37; hora exacta desde el inicio de su escena y del vídeo):**

| Escena | Sonido | t escena | t vídeo | Vol. guion | Motivo |
|---|---|---|---|---|---|
| INTRO | transition.mp3 | 0.00 s | 0.00 s | auto | aparece el almanaque (inicio de la intro) |
| GANCHO | pop-sfx.mp3 | 0.20 s | 0.20 s | 100.0 | coincide con la aparición del texto principal |
| INTRO | pop-sfx.mp3 | 1.50 s | 1.50 s | auto | el recorte de la planta entra con un pop (intro) |
| INTRO | transition-sfx.mp3 | 2.95 s | 2.95 s | auto | fin de la intro: aparece el gameplay |
| — | minecraft-xp.mp3 | 4.62 s | 4.62 s | auto | relleno: habría 5.0 s sin ningún sonido |
| — | cartoon-boing.mp3 | 6.28 s | 6.28 s | auto | relleno: habría 5.0 s sin ningún sonido |
| DATO 1 | whoosh.mp3 | -0.05 s | 7.95 s | auto | corte a plano 1 (persiana), justo en el instante del corte |
| DATO 1 | minecraft-hit.mp3 | 0.20 s | 8.20 s | 60.0 | coincide con la aparición del texto principal |
| DATO 1 | whoosh.mp3 | 0.50 s | 8.50 s | 70.0 | coincide con la aparición del recorte/ficha/meme |
| DATO 1 | anime-pop-sfx.mp3 | 0.68 s | 8.68 s | auto | entrada con pop de lanzaguisantes.png (desplazado 0,18 s para no solaparse con otro efecto) |
| DATO 1 | whoosh-sfx-2.mp3 | 1.82 s | 9.82 s | auto | corte a plano 2 (recorte-rect), justo en el instante del corte |
| DATO 1 | whoosh-wind-sfx.mp3 | 3.02 s | 11.02 s | auto | corte a plano 3 (suave-arriba), justo en el instante del corte |
| DATO 1 | funny-whoosh-sfx.mp3 | 3.19 s | 11.19 s | auto | golpe de zoom del plano 3 |
| DATO 1 | transition.mp3 | 4.88 s | 12.88 s | auto | corte a plano 4 (viento), justo en el instante del corte |
| DATO 1 | transition-sfx.mp3 | 6.02 s | 14.02 s | auto | corte a plano 5 (deslizar-derecha), justo en el instante del corte |
| HUMOR | whoosh.mp3 | -0.05 s | 15.95 s | auto | corte a plano 6 (barrido-abajo), justo en el instante del corte |
| HUMOR | vine-boom.mp3 | 0.20 s | 16.20 s | 80.0 | coincide con la aparición del texto principal |
| HUMOR | whoosh-sfx-2.mp3 | 1.85 s | 17.85 s | auto | corte a plano 7 (suave-izquierda), justo en el instante del corte |
| HUMOR | whoosh-wind-sfx.mp3 | 3.02 s | 19.02 s | auto | corte a plano 8 (puerta-vertical), justo en el instante del corte |
| HUMOR | transition.mp3 | 4.88 s | 20.89 s | auto | corte a plano 9 (barrido), justo en el instante del corte |
| HUMOR | funny-whoosh-sfx.mp3 | 5.05 s | 21.05 s | auto | golpe de zoom del plano 9 |
| HUMOR | transition-sfx.mp3 | 6.08 s | 22.08 s | auto | corte a plano 10 (barrido-derecha), justo en el instante del corte |
| DATO 2 | whoosh.mp3 | -0.05 s | 23.95 s | auto | corte a plano 11 (fundido-blanco), justo en el instante del corte |
| DATO 2 | money-sound-effect.mp3 | 0.20 s | 24.20 s | 50.0 | coincide con la aparición del texto principal |
| extra | bruh.mp3 | 24.57 s | 24.57 s | auto | aparece el meme calamardo-gigachad.jpg |
| DATO 2 | whoosh-sfx-2.mp3 | 1.82 s | 25.82 s | auto | corte a plano 12 (diagonal-2), justo en el instante del corte |
| DATO 2 | whoosh-wind-sfx.mp3 | 3.02 s | 27.02 s | auto | corte a plano 13 (circulo), justo en el instante del corte |
| DATO 2 | transition.mp3 | 4.88 s | 28.89 s | auto | corte a plano 14 (deslizar-arriba), justo en el instante del corte |
| DATO 2 | transition-sfx.mp3 | 6.08 s | 30.08 s | auto | corte a plano 15 (distancia), justo en el instante del corte |
| DATO 2 | minecraft-eat.mp3 | 6.80 s | 30.80 s | 50.0 | cerca del final de la escena |
| CIERRE | whoosh.mp3 | -0.05 s | 31.95 s | auto | corte a plano 16 (suave-abajo), justo en el instante del corte |
| CIERRE | roblox-dead-ohhh.mp3 | 0.20 s | 32.20 s | 60.0 | coincide con la aparición del texto principal |
| CIERRE | whoosh-sfx-2.mp3 | 1.59 s | 33.59 s | auto | corte a plano 17 (cubrir-izquierda), justo en el instante del corte |
| CIERRE | whoosh-wind-sfx.mp3 | 2.63 s | 34.63 s | auto | corte a plano 18 (disolver), justo en el instante del corte |
| CIERRE | transition.mp3 | 4.27 s | 36.27 s | auto | corte a plano 19 (circulo-cierra), justo en el instante del corte |
| CIERRE | transition-sfx.mp3 | 5.35 s | 37.35 s | auto | corte a plano 20 (suave-derecha), justo en el instante del corte |
| CIERRE | bruh.mp3 | 5.80 s | 37.80 s | 50.0 | cerca del final de la escena |

**Revisión de pausas/menús (OCR) en cada tramo:**

- GANCHO · `Gameplay Nivel Día.mp4` 7.0–15.6 s: sin pausa
- DATO 1 · `Nivel.1-4Dia.mp4` 104.0–112.6 s: sin pausa
- HUMOR · `Gameplay Nivel Piscina.mp4` 4.0–12.6 s: sin pausa
- DATO 2 · `Gameplay Nivel Piscina3.mp4` 2.0–10.6 s: pausa detectada en t=[9.5, 9.75]; tramo cambiado a 0-9 s (sin comprobar que se vea la planta)
- CIERRE · `Gameplay Nivel Piscina2.mp4` 10.0–17.3 s: sin pausa

Mezcla: pico de voz -7.1 dB · pico de efectos tras bajar con la voz -14.1 dB.

- Escenas: 5 · duración montada: 39.0 s · voz: edge

BORRADOR (no publicado en el Release del Short): https://github.com/garciaheraspablo3-max/fabrica-shorts/releases/tag/informes-sistema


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


## 003-seta-miedica — búsqueda de tramos (pendiente de aprobación)
- Recorte usado tal cual: `recortes/seta-miedica.png` (sin acento). Comprobación del guion: no falta ningún recurso.
- Solo 4 vídeos contienen la seta miedica (SetasMiedicas, Nivel Noche Setas, Nivel Noche setas, Nivel Noche setas Parte2), y en todos se ve de principio a fin. Con 5 escenas, un vídeo se repite (SetasMiedicas, nunca en escenas seguidas).
- El buscador ahora prueba ventanas de 8 s dentro de los tramos largos (antes solo probaba la primera). Descarta las ventanas con GAME PAUSED (Parte2 0-8 y Noche Setas 0-8).
- Propuesta enviada al usuario con dos ajustes a mano sobre la búsqueda: GANCHO 26-34 en SetasMiedicas (los zombis se acercan) y Parte2 1-9 (el 11 s es un fundido a blanco de fin de nivel).
- No hay MP3 del usuario para el 003: el borrador usaría la voz TTS salvo que mande uno.
- 002-jalapeno publicado en la Release `pvz-002-jalapeno`.
- Borrador 003-seta-miedica (run 49368965003): ✅ OK, 27.07 s, voz del usuario (99 % de palabras). Memes: calamardo-loco en «nadie», bobesponja-meme a 17.7 s, miedo en «lunes». El primer plano (8 s) tapa el inicio de DATO 1: el gameplay de Parte2 entra en «dinero». Pendiente de aprobación; no publicado.
- Cambios pedidos tras el borrador 003: planta de la intro más grande (recorte_alto 760→1150) y pop más fuerte (escala 0.2→1.6→1.0, 0.4 s). Los subtítulos de la intro bajan a y=1600. Cambio global para los próximos Shorts.
- Subtítulos con voz del usuario: las palabras que se dicen y no están en el guion (p. ej. «explico» al final del 003) ahora llevan subtítulo. La voz de la última escena ya no se corta tras la última palabra del guion.
- El reconocedor escribió «explicó» (con tilde) al final del 003. Se corrige con `correcciones_voz` en config/estilos.yaml (solo para palabras dichas fuera del guion).

## 004-mazorcañon
- Guion recibido por el chat: copia literal en `guiones/pvz/004-mazorcañon.txt` (ARCHIVO con ñ, sin renombrar). Voz del usuario en `voces/pvz/004-mazorcañon.mp3` (29.5 s).
- 003-seta-miedica: el usuario se guardó el vídeo y no quiere que se publique en Release.
- El guion pide `RECORTE: mazorcañon.png`, pero en Drive está `recortes/mazorcañon.webp`. Se usa tal cual, sin renombrar: si una imagen no existe con la extensión pedida, se busca la misma con .png/.jpg/.jpeg/.webp y se anota el aviso. Vídeo con la planta: `entrada/gameplay mazorcañon.mp4` (nuevo).
- Tramos aprobados por el usuario («Dale») y guardados en `tramos/pvz/004-mazorcañon.json`, con las explosiones reales vistas en las hojas de fotogramas (5 s, 263 s, 19 s y 111 s). Solo 3 vídeos tienen la planta: se repiten dos, nunca seguidos.
- Estilo 004: música yoshi-island, amarillo maíz, memes extra mazorcañon-meme y xd. Memes y sonidos anclados a palabras: trampa, XD, nunca, nuclear y explique.
- Primer borrador 004 (run 49616197257): ✅, 29.9 s, voz 98 %. Problemas vistos en los fotogramas y corregidos:
  - El recorte webp del mazorcañón no tiene márgenes y es ancho: con recorte_alto 1150 llenaba toda la pantalla. Ahora la intro limita el ancho a 940 px (`recorte_ancho_max`).
  - La explosión del GANCHO quedaba tapada por la intro. El tramo pasa a 2-10 s, así que la mazorca explota justo al acabar la intro.
  - Las explosiones de DATO 1 y DATO 2 quedaban fuera del encuadre. Se añade `foco` en esos tramos, y DATO 2 pasa a 105.5-113.5 s para que se vean los zombis quemados.
- Segundo borrador 004 (run 49618906616): ✅ OK, 29.9 s. Revisado en fotogramas: el mazorcañón cabe en la intro; en DATO 1 la mazorca cae y quema la oleada en «masiva XD»; en DATO 2 explota sobre la horda en «zombi con». Pendiente de que lo vea el usuario.

## 006-petacereza-hermanos y 007-lanzamaiz
- 004-mazorcañon: el usuario se lo guardó y no quiere publicarlo en Release.
- Guiones recibidos por el chat (copias literales en guiones/pvz/; si existen en Drive se usan los de Drive). Voces del usuario: 006 dura 27.6 s y 007 dura 21.4 s.
- El usuario pidió «no repetir los tramos del 005», pero no hay ningún Short PvZ 005 en el repositorio ni en Drive. Se evitan los tramos ya usados en 002-004.
- Nuevo: si la voz del usuario más 0.6 s no cabe en la DURACION del guion, se acelera lo justo (atempo, sin cambiar el tono) como mucho x1.15 (`voz_usuario.aceleracion_max`); si hiciera falta más, se para y se avisa. 007 se acelera x1.05; 006 x1.006 (imperceptible).
- Estilos 006 (intro de 1.8 s y primer corte a los 5 s para que la explosión salga en el gancho; música spongebob-song; rojo cereza) y 007 (música shop-miitomo; amarillo mantequilla) en config/estilos.yaml.
- BLOQUEO 2026-12-16: GitHub Actions no arranca ningún trabajo («recent account payments have failed or your spending limit needs to be increased»). Sin Actions no hay búsqueda ni render (los secretos de Drive solo están allí). Pendiente de que el usuario lo resuelva en Billing & plans.
- 2026-12-16: el usuario puso el repositorio en público y Actions vuelve a funcionar.
- 006: **falta el recorte `petacereza.png`** en pvz/recursos/recortes, y no hay ninguna otra imagen de la petacereza en Drive. Se avisa al usuario y no se renderiza.
- 007: la búsqueda encuentra el lanzamaíz en Gameplay Nivel Final, Gameplay Techo y GameplayNivelTecho. Se ven zombis con mantequilla en GameplayNivelTecho 4-9 s y en Gameplay Techo 5-7 s; esos tramos van al GANCHO y a HUMOR, con `foco` en esos zombis. Tramos en `tramos/pvz/007-lanzamaiz.json`.
- Primer borrador 007 (run 49848457357), revisado y NO enviado al usuario por tres fallos:
  1. Palabras repetidas en los subtítulos («pegote» y «begote»). Cuando el reconocedor oye una palabra del guion de otra forma, ahora la palabra del guion toma ese tiempo y lo oído no se añade como palabra de más.
  2. DATO 1 no se veía: con voces rápidas el plano largo de 8 s se tragaba toda la escena. Ahora el primer corte llega antes si hace falta, para que DATO 1 tenga ~1,8 s de su clip, y nunca antes de intro + 1,6 s.
  3. `palabra_por_archivo` se aplicaba a un sonido en todas las escenas (el boing del GANCHO saltaba en «otra», que es de DATO 1). Ahora solo se aplica si esa palabra se dice en esa escena.
- El informe del borrador incluye ahora lo que el reconocedor oye en la voz, para compararlo con el guion (73 % de palabras encontradas en 007).
- Segundo borrador 007 (run 49849804661): DATO 1 ya se ve, sin palabras repetidas y con mantequilla en el gancho y en HUMOR. PROBLEMA: el MP3 no dice el GANCHO del guion. Se oye «Esta planta paraliza a todos los zombies. Es el lanza maíz.» en vez de «¿Por qué este zombi se ha quedado tieso? No es hielo. Es peor. Mucho peor. Es culpa del lanzamaíz.», así que los subtítulos de la intro no coinciden con la voz. Se pregunta al usuario: subtítulos con lo que dice el audio, o regrabar.
- El usuario eligió que los subtítulos del principio digan lo que dice el audio. Cuando lo dicho es otra frase (más de 2 palabras distintas seguidas), los subtítulos de ese trozo usan las palabras oídas en lugar de las del guion. 007: «zombies» → «zombis».
- Tercer borrador 007 (run 49852732867): ✅. Los subtítulos de la intro ya dicen lo que se oye («Esta planta paraliza a todos los zombis. Es el lanza maíz.»). Enviado al usuario.

## 008-girasol y 009-duelo-explosivos (2026-12-17)
- Guiones por el chat, con copia literal en guiones/pvz/. Voces del usuario: 008 dura 22.3 s (se acelera x1.04 para 22 s) y 009 dura 24.2 s (x1.035 para 24 s).
- 009 es otra temática con otra edición, pedido por el usuario: un duelo entre tres plantas (petacereza, jalapeño, mazorcañón).
- 008: la búsqueda automática del girasol no da tramos (run 50107161158). El girasol sale en casi todos los vídeos de día, piscina y tejado con una puntuación plana de ~0.62, por debajo del umbral 0.65, porque son plantas pequeñas y repetidas. Los tramos se eligen a ojo con hojas de fotogramas de 1 por segundo.
- 009, edición nueva (`pipeline/duelo.py`, se activa con `duelo:` en estilos.yaml):
  - En la intro no sale una planta sola. Salen las 3 opciones numeradas una a una (tarjeta con la planta, el número en un círculo de color y el nombre).
  - En cada OPCION entra desde la izquierda una cinta de abajo con el número enorme, el nombre y la planta.
  - En el CIERRE vuelven las 3 tarjetas, cada una cuando la voz dice «uno», «dos», «tres».
  - Hay un solo meme extra, porque abajo ya van las opciones.
  - Si falta el recorte de una opción, su tarjeta sale con el número y el nombre, y el informe lo avisa.
- 009: sigue faltando `petacereza.png` en Drive. Nuevo `pipeline/explosiones.py`: busca explosiones por el fuego brillante del área de juego, sin necesitar el recorte. Se lanza desde la prueba de Drive con `detalle=explosiones:<vídeos>`. Sirve para encontrar clips de la petacereza.
- 008: tramos elegidos a ojo con hojas de fotogramas (`tramos/pvz/008-girasol.json`): Piscina3 1-8.6, Nivel Día 3-11, Piscina 7.5-14.8, Piscina2 8.5-17.3, Nivel Día 2 0.5-8.5. Se descarta Nivel Día Gameplay porque no tiene girasoles.
- Borrador 008 (run 50110330931): ✅ OK, 21.9 s, voz x1.038 y 99 % de las palabras reconocidas. Revisado en fotogramas y enviado al usuario.
- 2026-12-17: el usuario subió `petacereza.webp` a recortes (y `petacereza.jpg` a almanaque). Con el cambio de extensión se usa para `petacereza.png`: 006 desbloqueado.
- El detector de explosiones por color solo ve el fuego del jalapeño (no la petacereza ni el mazorcañón). Se busca la petacereza con su recorte (run 50111028082). La planta sale solo ~1 s antes de explotar: en Día 2 (distinto) a los 18, 88.5 y 135.5 s; en Día 2 a los 13.5 s; en Nivel.1-4Dia a los 30 s; en piscina 3 a los 106 s. Se comprueba con hojas de fotogramas.
- Nuevo en las hojas de detalle: `vídeo.mp4@ini-fin` saca solo ese trozo a 4 fotogramas por segundo. Hacía falta porque la petacereza solo se ve ~1 s antes de explotar.
- Petacerezas comprobadas: Día 2 (plantada a los 13.5 s, «POWIE» a los 14.5 s) y Día 2 (distinto) (plantada a los 135.75 s, explota a los 136.75 s). Tramos 009 en `tramos/pvz/009-duelo-explosivos.json`, 5 vídeos distintos.
- Primer render 009: falló la comprobación de zooms. Con el primer corte a los 4.4 s, el zoom del plano 0 duraba 1.35 s. Ahora empieza antes, bajo la intro, y dura al menos 1.5 s.
- Segundo borrador 009 (run 50116813666): ✅ OK. Al revisarlo, el mazorcañón explotaba fuera del encuadre, así que OPCION 3 pasa al tramo 10.5-18.5 s (explota sobre dos zombis a los 13 s, con foco). Se vuelve a renderizar.
- Tercer borrador 009 (run 50118365014): ✅ OK. El misil del mazorcañón cae a la vista y deja dos zombis quemados. Enviado al usuario junto al 008; ninguno se publica.

## 009-adivina-jalapeno, 010-error-girasol y 011-ranking-vagas (2026-12-19)
- Voces: 009-adivina 23.4 s (x1.041), 010 21.8 s (`voces/pvz/010-error-girasol.mp3`, viene de error-novato.mp3) y 011 22.5 s (x1.047).
- Guiones 009-adivina y 011 copiados en guiones/pvz/. Se quitan los caracteres invisibles (espacio de ancho cero) que iban delante de cada [escena]; el texto no cambia.
- **010: falta el guion.** El usuario pegó dos veces el del 009-adivina. Se le pide el texto del 010.
- Nuevo `pipeline/graficos.py`: gráficos por estilo (silueta, contador, podio, barra de progreso, tarjeta, X o tick) y efectos de pantalla (desenfoque con revelación por zoom y destello, bordes de color). Además:
  - colores por palabra en los subtítulos (`subtitulos.colores_palabra`);
  - transición fija por escena (`ritmo.transicion_escena`);
  - primer corte al empezar una escena (`ritmo.primer_corte_escena`);
  - subtítulos a otra altura (`subtitulos.y_libre`).
- 011 (estilo ranking):
  - intro con 3 tarjetas misteriosas (3, 2, 1 con «?»);
  - podio (bronce, plata, oro) a la izquierda con la planta y el número;
  - barra de progreso arriba que se llena por casillas;
  - subtítulos blancos pequeños abajo;
  - transiciones de cada puesto: deslizar, zoom y radial («giro»).
  - Borrador (run 50473003616): ✅ OK, revisado y enviado.
- 009-adivina (estilo adivinanza):
  - intro con la silueta negra del jalapeño y un «?»;
  - pistas desenfocadas y oscurecidas, con un contador PISTA 1/2/3 abajo a la izquierda;
  - en RESPUESTA, destello, zoom y la imagen nítida;
  - subtítulos amarillos grandes.
  - Solo 4 vídeos tienen el jalapeño en el campo (búsqueda run 50472822542 más Piscina a ojo). El GANCHO va tapado y usa Piscina2, que lo tiene en la barra de cartas.
  - Borrador (run 50474514051): ✅ OK, revisado y enviado.
- 010: el usuario pasó el guion (copia en guiones/pvz/010-error-girasol.txt, sin los caracteres invisibles).
- 010, estilo tutorial de error:
  - intro con el girasol y una X roja enorme encima;
  - borde rojo y X roja en GANCHO y ERROR;
  - borde verde y tick verde en SOLUCION;
  - subtítulos blancos con palabras clave en rojo o verde (`colores_palabra`);
  - 5 cortes en vez de 7.
  - Clips de 5 vídeos distintos de los del 008. No hay ningún clip con girasoles comidos en primera fila; ERROR usa zombis comiéndose las plantas de delante en el tejado.
  - Borrador (run 50476152358): ✅ OK, revisado y enviado.
- Aviso al usuario: la voz del 010 dice «subnormal» y la del 009-adivina «retrasado». Son insultos y YouTube puede limitar los vídeos; se recomienda regrabar. Se dejan tal cual porque pidió no cambiar la voz.

## 012-rapida-contra-lenta, 013-dia-seta-miedica y 014-test-que-planta-eres (2026-12-22)
- Rama de trabajo: `claude/vigilant-goldberg-p8nwno` (sale de `claude/charming-curie-iim0z6`).
- Los .txt actualizados no estaban en Drive (en guiones/ solo está el 001): se usó el texto del chat, copiado en guiones/pvz/.
- Voces: aceleración mínima (012 x1.01, 013 x1.01, 014 x1.04).
- 014: la voz no dice «¿Qué planta explico ahora?» y añade «Siempre», «Tranquilo, no pasa nada», «a todos», «como yo» y «Escríbelo» (en vez de «Dilo»). Los subtítulos siguen a la voz.
- Efectos nuevos: cronómetro (rápido o a cámara lenta), pantalla partida con dos clips, chat de «visto», reloj que avanza, transición «pagina», efecto `brillo`, botones A/B/C que se pulsan, subtítulos con recuadro de color por escena, flecha y burbuja de comentarios.
- 012: solo 3 vídeos tienen petacereza (Día 2, Día 2 (distinto) y piscina 3, que explota en el 46.25). Se repiten dos vídeos en momentos distintos.
- 013: solo 4 vídeos tienen seta miedica. SetasMiedicas se usa dos veces, en momentos distintos.
- El primer render del 012 (run 51201317948) lo frenó el control de pausas por un solo fotograma (13.5 s). Ahora cada lectura del OCR se confirma con los fotogramas de al lado; si no se confirma queda como aviso para mirarla a ojo. Un borrador que no pasa la calidad se sube como `rechazado-…mp4` al Release interno para poder verlo.
- 013 (run 51201321671): ✅ OK, 24.8 s, revisado y enviado. 
- 014 (run nuevo tras corregir «miérrica» → «miedica»): ✅ OK, 20.9 s, revisado y enviado.
- 012, segundo render: ✅ en las comprobaciones, pero a ojo la petacereza de RAPIDA quedaba en el borde izquierdo y se veía sobre todo la pared. Foco de x=0.8 a x=0.685 y se vuelve a renderizar.
- 012, tercer render (run 51203982368): ✅ OK, 23.8 s; la petacereza explota en el centro justo con «y pum». Enviado. Los 11 tests pasan. Los tres esperan la aprobación del usuario; ninguno publicado.

## Montaje nuevo de ZonGirasol y prueba del lanzamaíz (2026-12-24)
- Encargo del usuario: ZONGIRASOL_EDICION.md y ZONGIRASOL_REFERENCIAS.md (si chocan, manda REFERENCIAS). Solo canal `pvz`; GTA no cambia y los Shorts 002-014 siguen con el montaje viejo.
- Código en `pipeline/zongirasol.py`; tabla de planos por Short en `montajes/pvz/` (ver `montajes/LEEME.md`); registros `memes_usados.json` y `clips_usados.json`.
- 007-lanzamaiz rehecho como PRUEBA INTERNA (18,6 s): borrador `borrador-pvz-007-lanzamaiz-nuevo.mp4` en `informes-sistema`. Controles automáticos sin fallos, revisado a ojo. **Esperando el visto bueno; no hacer el siguiente Short ni publicar antes.**
- Pendiente del usuario: regrabar «Esta planta paraliza a todos los zombis» (es falsa) antes de publicar; imágenes del girasol con traje (5 caras), que no están en Drive.
- Se quitó «¿Qué planta explico ahora?» solo en el montaje; el MP3 original no se ha tocado.
- Un montaje se quedó colgado más de 20 min en GitHub sin causa clara; relanzado bien. Tope de 25 min puesto en `pvz.yml`.
- 012, 013 y 014 siguen sin aprobar y están hechos con el estilo viejo (intro de césped, Calamardo, pregunta final).

## 015-zombis-sin-sentido (2026-12-24): PARADO antes de renderizar, a petición del usuario si faltaba algo
- Voz del usuario en `voces/pvz/` (20,85 s, sin recortar ni acelerar). Llegó por el chat: en Drive no está. El .txt tampoco (guardado en `guiones/pvz/`).
- Encontrado: flotador = `gameplay nivel piscina 3.mp4` (0-10 s, 98-102 s); carta = `recursos/imagenes/carta-zombis.webp`; periódico = `gameplay nivel piscina 3.mp4` (se rompe en 70,5 s con «?», sigue sin él hasta 74 s); nuez = `Nivel.1-4Dia.mp4` 253,5-258 s; todos los sonidos y `FAHHHHH.mp3`.
- FALTA: pantalla de derrota (todas las partidas acaban en pausa, victoria o corte) y girasol con traje «sin palabras».
- Alternativa propuesta para la derrota: `ZombisEscaleras.mp4` 2-5 s (la horda tapa el jardín).
- Encargo extra: F3; subtítulos limpios con «PvZ»; pausa de 0,3 s antes de cada remate; `FAHHHHH.mp3` al final y corte en seco.

## 015-zombis-sin-sentido: BORRADOR hecho, esperando el visto bueno (2026-12-24)
- El usuario subió `partida-perdida-alfinal.mp4` y la carpeta `recursos/girasol` (enfadado, pensativo, pulgares, saludando; fondo verde). No hay cara «sin palabras»: se usa el pensativo.
- Borrador `borrador-pvz-015-zombis-sin-sentido-nuevo.mp4` en `informes-sistema` (22,6 s). Voz entera, sin acelerar; pausas añadidas antes de los remates. La de la nuez va en «y se… paran», porque «cerebro y» va pegado y ahí se oiría el corte.
- Termina con `FAHHHHH.mp3` tras «partida» y corte en seco. No publicado.
- Dos nombres del girasol llevan «/» en Drive: al descargarlos se cambia por «-» en local (Drive no se toca).

## 017-nuez-lista: BORRADOR hecho, esperando el visto bueno (2026-12-26)
- Primer F5 (animación 2D). Audio del usuario recibido por el chat (no estaba en Drive): `voces/pvz/017-nuez-lista.mp3`, entero y sin acelerar.
- Piezas reutilizables en `piezas/pvz/` (zombi despiezado a partir de `imagenes/zombi-normal.jpg`; nuez, lanzaguisantes y césped de Drive). Motor: `pipeline/animacion.py`; poses: `montajes/pvz/017-nuez-lista.json`.
- Borrador `borrador-pvz-017-nuez-lista-nuevo.mp4` en `informes-sistema` (19,6 s). No publicado. No existe el 016 en el repo.
- Añadido por mí: el lanzaguisantes en «ni un guisante gastado», la bombilla y un sonido de chasquido al morder el aire.
