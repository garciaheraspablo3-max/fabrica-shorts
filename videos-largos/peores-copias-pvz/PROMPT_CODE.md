# Montaje: "Probando las peores copias de PvZ"

Eres mi editor de vídeo. Monta el primer vídeo largo de mi canal de PvZ con ffmpeg (o MoviePy/OpenCV si hace falta). Trabaja en 2 fases y no pases a la 2 sin enseñarme la 1.

## REGLAS DEL REPOSITORIO (lo primero, obligatorio)

Estás en el repo `fabrica-shorts`, que es PÚBLICO y ya tiene mis fábricas de shorts de PvZ y de GTA funcionando (carpetas `.github/workflows`, `pipeline`, `config`, `guiones`, `voces`, `tests`, y los archivos `PROGRESO.md`, `README.md`, `requirements.txt`). Algunos workflows se ejecutan solos (hay uno diario de GTA). Nada de eso es tuyo en esta tarea.
- Trabaja SOLO dentro de `videos-largos/peores-copias-pvz/`, en la rama `peores-copias-pvz`. Nunca en `main`, nunca hagas merge ni abras PR sin que yo lo pida.
- Fuera de tu carpeta no edites, muevas, borres, renombres ni formatees nada. Eso incluye `.gitignore`, `README.md`, `requirements.txt`, `PROGRESO.md`, workflows, `config` y `pipeline`. Si necesitas algo de ahí, léelo y úsalo tal cual, o pregúntame.
- Nunca pongas nada dentro de `voces/` ni archivos de audio fuera de `media/`: hay un workflow que se dispara solo al subir audio a `voces/`.
- Dependencias: un `requirements.txt` propio dentro de tu carpeta, o un entorno virtual dentro de tu carpeta. No cambies el de la raíz.
- Como el repo es público: NO subas a git vídeos, clips, imágenes, audios, memes, renders ni nada con copyright. Ya tienes un `.gitignore` dentro de tu carpeta con `media/`, `clips/`, `render/`, `trabajo/`. En git solo van scripts, `catalogo.json`, `gameplay_momentos.json`, `PROMPT_CODE.md` y `guion_pvz.md`. Nunca subas secretos ni el JSON de la cuenta de servicio.
- Puedes hacer commit y push, pero solo a la rama `peores-copias-pvz` y solo con archivos de tu carpeta. Antes de cada commit enséñame `git status` y comprueba que no hay cambios fuera de tu carpeta.
- Estructura: `media/` (descargas de Drive, solo lectura), `clips/` (clips cortados), `catalogo.json`, `gameplay_momentos.json`, `scripts/`, `render/`.

## De dónde salen los archivos: Google Drive

Mis archivos están en Drive, dentro de la carpeta `FabricaShorts` que ya usa el repo: `FabricaShorts/VideosLargos/PeoresCopiasPvZ/` con estas subcarpetas:
- `gameplays/`: mis grabaciones (2538, 2539, 2541, 2542, 2544, 2545, 2546) y la foto `carpeta_4_juegos.jpg`.
- `gameplay_pvz_normal/`: grabaciones del PvZ de verdad, para usar muy poco.
- `memes/`: los packs de memes (pantalla verde, imágenes, clips) y los clips cortos.
- `sfx/`: efectos de sonido (incluye el vídeo con rótulos 8500).
- `musica/`: 6 canciones de música sin copyright, de 1:30 a 3:00 cada una. Analiza cada una (duración, energía y volumen por tramos, tempo, si es tranquila, animada, tensa o épica; tú la escuchas por el análisis de audio, no inventes) y guárdalo en `catalogo_musica.json`. Después elige tú cuál va en cada parte del vídeo: tranquilas para hablar, más animadas o épicas para las explosiones del sandbox de arriba y la bomba del de lado, tensas para la pantalla blanca. Cambia de canción con un fundido de 1-2 s, evita repetir la misma seguidas y no cortes una canción en seco. Si alguna tiene letra o voz y pisa mi narración, dímelo y no la uses. Si la carpeta estuviera vacía, monta sin música y avísame; no busques ni descargues música tú.
- `fondos/`: fotos de un jardín real (mías) para el fondo de las escenas con el girasol. Úsalas en lugar del fondo de cuadros verdes generado, y no pongas el mismo fondo dos veces seguidas. Si hay más de una, alterna. Recorta o escala la foto a 16:9 sin deformarla y deja libre el lado donde NO está el girasol, para los textos y los subtítulos.
- `girasol/`: las fotos del girasol con traje (mi foto de perfil), todas de cuerpo entero sobre FONDO VERDE (chroma): 8532 (saludando con la mano), 8533 (pensando con un signo de interrogación), 8534 (enfadado, con humo y rabia), 8535 (sonriendo con los dos pulgares arriba), 1576 (pensando), 1579 (sonriendo con la mano extendida), 1580 (enfadado con los brazos cruzados). Recórtalas con chroma y guarda cada una como PNG con transparencia. OJO: el auricular y el micrófono del girasol tienen partes VERDES (casco y punta del micro) que el chroma no debe borrar: usa una tolerancia ajustada y comprueba sobre un fondo de color (por ejemplo negro y blanco) que el casco queda entero y sin halo verde en los bordes. 1579 y 1580 son JPG y el verde es menos uniforme, así que comprueba esas dos con más cuidado y, si no quedan limpias, usa las otras.
- `narracion/`: mis audios de voz (`parte1-parte2.mp3`, `parte3.mp3`, `parte3b.mp3`, `parte4.mp3`, `parte5.mp3`, `parte6.mp3`).

Para bajarlos usa lo que ya hay en el repo, solo para leer, sin modificarlo: `python pipeline/drive.py listar --ruta VideosLargos/PeoresCopiasPvZ/gameplays` y `python pipeline/drive.py descargar --ruta VideosLargos/PeoresCopiasPvZ/gameplays --archivo NOMBRE --destino videos-largos/peores-copias-pvz/media/gameplays` (un archivo cada vez; haz un bucle). Necesita las variables `GOOGLE_SERVICE_ACCOUNT_JSON` y `GOOGLE_DRIVE_FOLDER_ID`. Si no existen en tu entorno o `listar` falla, PARA y dímelo, no busques otra forma de entrar en mi Drive. Drive es de solo lectura: no puedes subir nada, así que lo que generes lo guardas en `render/` y yo lo recojo. Mis efectos de sonido y música de los shorts ya están en `PvZ/recursos/sonidos`: puedes leerlos y usarlos también.

Archivos (ya descargados en `media/`):
- `guion_pvz.md`: el guión. Ojo con esto: la carpeta del móvil tiene 9 apps de PvZ, pero 5 (Requiem, Penumbra, PvZ Ultimate, Reflourished y PlantsVsZom..., que es PvZ Fusion) son las que juego yo de verdad. Las otras 4 son las "peores copias" que pruebo, una por cada una de mis grabaciones: Angry Plants, el sandbox de arriba (Sandbox Play...), el sandbox de lado (Plants VS Zo... con el guisante con pistola) y el juego de fusionar plantas (el icono verde con logo, Plants vs Zo...). Léelo entero. La sección "Narración completa para leer" es lo que digo en voz; los textos entre [corchetes] son imagen o sonido que hay que poner. Las secciones "Qué descargar" y "Más clips cortos" son listas de ideas, no archivos.
- `narracion_tts.txt`: el texto EXACTO que dicen los audios de la narración (con nombres escritos como se pronuncian: Pe Ve Zeta, Angri Plants, guin...). Úsalo para saber qué se dice en cada parte. El `guion_pvz.md` sigue siendo la guía de imágenes y sonidos por secciones, pero la narración que vale es esta, no la del guión.
- La carpeta de PvZ: usa la FOTO `carpeta_4_juegos.jpg` (en `gameplays/` de Drive), que ya muestra solo las 4 copias que pruebo (Sandbox Play..., Plants VS Zo..., Plants vs Zo... y Angry Plants). Es una imagen fija: ponla en la parte 2 con un zoom lento hacia dentro y un par de recuadros o flechas en cada icono cuando lo nombro. NO uses el fotograma de `2541` 0:00-0:07, que tiene 9 apps.
- En la parte 4 digo "Literalmente está Deif y todo": el texto está escrito "Deif" para que la voz diga "Dave" (el personaje Crazy Dave) y en `2538` sale Dave entre la horda de zombis. Busca ese momento en `2538`, haz un zoom o un recuadro sobre Dave justo cuando lo digo y ponle un meme o efecto corto. Si no lo encuentras, dímelo.
- Mi voz narrando: 6 audios en `narracion/`, una voz de robot generada por mí. Van en este orden: `parte1-parte2.mp3` (intro y carpeta juntas), `parte3.mp3` (Angry Plants), `parte3b.mp3` (juego de fusionar plantas), `parte4.mp3` (sandbox de arriba), `parte5.mp3` (sandbox de lado) y `parte6*.mp3` (ranking y despedida; puede llamarse `parte6 (1).mp3`). Únelos en ese orden en una sola pista y respeta sus pausas. El texto de cada uno está en `narracion_tts.txt` (la parte 1 y la 2 van en el mismo audio). Si falta alguno, avísame.

## FASE 1: catálogo (una sola vez, se reutiliza en vídeos futuros)

Archivos de memes (carpeta `memes/` y `sfx/` de Drive) y lo que hay en cada uno. Las horas son aproximadas: compruébalas mirando fotogramas, no te fíes.

| Archivo | Duración | Qué es | Qué hay que quitar |
|---|---|---|---|
| 8495.webm | 12:51 | Pack de memes en pantalla verde | Intro y tutorial al principio (~0:00-2:00), comentarios y despedida al final (~11:40-fin) |
| 8503.webm | 12:12 | Pack de imágenes meme (se ven en fotogramas fijos) | Youtuber hablando, código de descuento y discord (~0:00-2:15) y tutorial "cómo descargar y usar" (~8:40-fin) |
| 8496.webm | 10:43 | Clips de reacciones y memes con gente | Intro "apóyame" (~0:00-0:40) y descripción al final (~9:24-fin) |
| 8501.webm | 10:06 | Clips de dibujos y pelis (Bob Esponja, Dragon Ball, Simpson...) | Nada claro, revisa |
| 8500.webm | 4:01 | Efectos de sonido, con el nombre en pantalla cada pocos segundos | La imagen. Solo interesa el audio |
| 8494.webm | 4:11 | Animaciones de videojuegos en pantalla verde (Mission Passed, Wasted, Game Over, SEGA...) | Las tarjetas negras con número y "link in description" |
| 8502.mp4 | 3:28 | Mezcla de clips y pantalla verde | Revisa |
| 8491.webm | 3:10 | Mezcla de clips | Barras de colores de separación, rótulo de intro (~0:00-0:07) y cierre (~3:00-fin) |
| gameplay_pvz_normal/ | | Grabaciones del PvZ de verdad | Aplica el mismo recorte de gameplays. Úsalas MUY POCO: como mucho 3 a 5 momentos de 2 a 5 s (en la intro y el ranking, como contraste "el de verdad"), nunca más del 5% del vídeo |
| 8490.mp4, 8488.mp4 | 4 s y 8 s | Ventanas de error de Windows (1920x864, con bandas negras) | Recortar bandas |
| 8493.webm | 5 s | Reloj en pantalla verde | |
| 8492.webm | 8 s | Vertical, tumbleweed de Minecraft | |

Haz esto:
1. Detecta los cortes de escena de cada archivo y corta cada meme en su propio clip (MP4 H.264 + AAC, o PNG para imágenes fijas). Descarta las intros, tutoriales, tarjetas, barras de colores y despedidas de la tabla.
2. Para los de pantalla verde, comprueba el color real del fondo y guarda el clip con su versión con chroma key (`colorkey`/`chromakey`) ya aplicada, sin bordes verdes. Si un clip no queda limpio, márcalo en el catálogo, no lo estires.
3. Del audio de `8500.webm` separa cada efecto de sonido (detecta silencios y usa el rótulo en pantalla para ponerle nombre). Normaliza volumen.
4. Saca un fotograma de cada clip y míralo tú mismo. Crea `catalogo.json` con: id, archivo, duración, si es verde, si tiene audio propio, descripción corta en español, etiquetas de emoción (sorpresa, miedo, risa, fail, drama, suspense...), y `riesgo_copyright` (alto si es de Nickelodeon, Disney, Dragon Ball, Shrek, Simpson, pelis, etc.).
5. Para cada clip y sonido apunta si tiene logos, marcas de agua o texto de otro youtuber, y no lo uses si tapa algo importante.
6. Entrégame `catalogo.json`, `gameplay_momentos.json` y una hoja de contacto por categoría. Para y espera mi OK.

### Recorte de mis gameplays (también en la Fase 1)

En mis grabaciones hay momentos en los que NO estoy jugando: me salgo del juego, pantalla de inicio del móvil, notificaciones, otra app (por ejemplo Canva al final de `2541`), pantallas blancas o negras de carga, menús, tiempos muertos. Hay que cortarlos y quedarse solo con lo mejor mientras juego. Haz esto con cada grabación (`2538`, `2539`, `2541`, `2542`, `2544`, `2545`, `2546`):
1. Saca un fotograma por segundo y calcula (a) brillo medio, (b) cuánto cambia la imagen de un segundo al siguiente y (c) si se ve la zona del juego (por ejemplo el color verde del campo o la barra de plantas). Para `2541`, `2542`, `2546` y `2544` (vertical) calcula solo sobre la zona del móvil.
2. Marca como "fuera del juego" todo tramo de más de 1 s con pantalla casi negra o casi blanca, pantalla de inicio de Android, barra de notificaciones, otra app o la grabadora de pantalla. Marca como "tiempo muerto" los tramos de más de 5 s casi sin cambios.
3. Entre los tramos "dentro del juego", puntúa los mejores momentos: explosiones, muchos movimientos a la vez, carteles de WIN, de anuncio ("Ad Break In...") y de nuevo nivel, recompensas y cofres. Quédate con los 3 a 8 mejores de cada grabación, de 3 a 20 segundos cada uno, con el principio y el final limpios.
4. Entrega `gameplay_momentos.json` con: archivo, inicio, fin, puntuación, motivo y qué copia es. Y una hoja de contacto por archivo con los momentos elegidos y los descartados.
5. Pon los momentos que dicen las notas de abajo como punto de partida, pero si al mirar los fotogramas no coinciden, manda lo que veas.

## FASE 2: montaje

Material de gameplay (mis grabaciones), con lo ya analizado:
- `2541.mp4` (3:05, vertical): carpeta con 9 apps de PvZ (0:00-0:07, NO usar: para la carpeta está la foto de 4), pantalla blanca de carga (0:06-0:09), página de info, tráiler, tienda, anuncio (~0:44) y gameplay de Angry Plants. **Desde ~2:30 aparece Canva con otra cosa: cortar.**
- `2542.mp4` (2:42) y `2546.mp4` (1:38): Angry Plants. Solo hay 2 plantas desbloqueadas y 7 candados, muchos anuncios, tiempos muertos que van bien a x8.
- `2538.mp4` (3:40, sin audio): sandbox vista desde arriba. Mejor: 0:10-0:20, 0:25-0:36 (TNT), 1:00-1:15, 1:28-1:40, 3:20-3:30. Tiempo muerto: 1:45-2:20 y 2:35-3:00.
- `2539.mp4` (3:11): sandbox lateral con guisantes armados. Mejor: 0:06-0:30, 0:30-0:36, 0:48-0:57 (anuncio "Ad Break In..1"), 1:11-1:17, 1:36-1:48, 1:54-1:57, 2:30-3:10.
- `2544.mp4` (3:49, grabado en vertical dentro de un lienzo 1920x1080 con bandas negras: recorta y amplía solo la zona central del móvil, aprox. x=656 a 1264): juego de fusionar plantas, con marca de agua SIMPLE.GAME. Ve de las pantallas de victoria (WIN, ~1:12-1:20 y ~2:20-2:25), explosiones (~0:40, ~1:36-1:40, ~3:00), un cofre azul (~1:52-2:00). Fuera del juego (pantalla blanca u oscura): ~0:00-0:04, ~0:10-0:19, ~1:20-1:27, ~2:30-2:36, ~2:44-2:47, ~3:40-fin.
- `2545.mp4` (0:28): la bomba que borra el muro de zombis 0:03-0:09 (el mejor clip), cráter 0:12-0:22.
- Imágenes del girasol con traje (mi foto de perfil): úsalas en intro (sonriendo), carpeta (pensando), anuncios (enfadado), ranking (pensando) y final (apretón de manos). Si no tienes la pose que pide el guión, dímelo, no te inventes una.

Reglas:
- La duración total la marca mi voz. El vídeo debe durar lo mismo que la narración, ni más ni menos.
- Sigue el orden del guión: intro (la gracia del virus con la pantalla blanca de carga de `2541` 0:06-0:09 en cámara lenta) → carpeta de 4 copias (foto) → Angry Plants → sandbox vista desde arriba → sandbox lateral → ranking y cierre.
- Cada vez que el guión dice [IMAGEN/SFX], elige del catálogo lo que mejor encaje por etiqueta de emoción. Prefiere clips cortos (0,5 a 3 s) y no repitas el mismo meme.
- Voz: mis audios vienen muy altos (el pico llega a 0 dB y está en mp3 de poca calidad). Antes de mezclar, normaliza y limita la voz (objetivo aprox. -16 LUFS, pico máximo -1 dB) y pon música y efectos por debajo de ella sin que se pise.
- Pon cada meme justo en el momento de la frase, no antes ni después. Baja la música cuando hablo (ducking) y sube los efectos solo en el chiste.
- Memes con riesgo de copyright alto: úsalos, pero dame la lista de los que has usado para que yo decida.
- Los tiempos muertos del gameplay, a velocidad x4 o x8 con un indicador "x8" en pantalla.
- Subtítulos grandes en español con la narración, palabras clave resaltadas.
- Exporta 1080p, 30 fps, H.264, audio AAC.

Antes de renderizar todo, haz un render de prueba de los primeros 60 segundos y enséñame 6 fotogramas. Cuando yo diga OK, renderiza completo y comprueba 10 fotogramas repartidos y que el audio no se corta.

Orden del vídeo: intro, carpeta, Angry Plants, juego de fusionar plantas (2544), sandbox de arriba, sandbox de lado, ranking y cierre.

Cosas que no sabes y no debes inventar: si falta un archivo o un tiempo no cuadra, dímelo y pregúntame. No ejecutes nada fuera de esta carpeta.
