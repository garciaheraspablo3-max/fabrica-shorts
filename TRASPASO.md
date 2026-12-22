# TRASPASO — Fábrica de Shorts PvZ (léelo entero antes de hacer nada)

> Archivo para un chat nuevo de Claude Code. Resume todo el trabajo hecho hasta el 2026-12-22.
> El registro largo y detallado está en `PROGRESO.md` (unas 6000 líneas). Búscalo con grep cuando necesites un detalle.

---

## 1. Quién es el usuario y cómo trabajar con él

- Habla **español**. Responde SIEMPRE en español, claro y sin jerga.
- **No programa.** Trabaja solo desde el móvil, con GitHub y Google Drive. No le pidas que ejecute comandos.
- Su email es privado. No lo mandes nunca a servicios externos.
- Las decisiones técnicas pequeñas las tomas tú, sin preguntar. Apúntalas en `PROGRESO.md`.
- Él escribe los guiones y graba la voz (MP3). Tú haces el montaje.
- Cuando acabes un borrador, **mándaselo con SendUserFile** (el MP4) y explícale en pocas líneas qué hiciste. Avísale de lo que falte.

## 2. Reglas duras (no se rompen nunca)

1. **Sin APIs de pago.** Solo herramientas gratis y locales: ffmpeg/ffprobe, edge-tts, Pillow, numpy, OpenCV, tesseract y faster-whisper.
2. **No generes guiones automáticamente.** Los escribe el usuario.
3. **Nunca modifiques ni borres los originales de Drive.** Si un nombre no coincide, no lo renombres: apúntalo en PROGRESO.md.
4. **Nunca imprimas el contenido de GOOGLE_SERVICE_ACCOUNT_JSON ni de ningún secreto en los logs.**
5. **No des nada por terminado hasta que el usuario haya visto el MP4 final.**
6. **Nada de material sintético en los resultados finales.** Solo clips reales de los vídeos de Drive.
7. **No crees PRs** salvo que te lo pida.
8. **No publiques ningún Short en su Release hasta que el usuario lo apruebe.** Los borradores se hacen siempre con `publicar=false` y van a la Release `informes-sistema`.
9. **No cambies la voz del usuario** (ni el texto ni el audio). Como mucho acelérala, hasta x1.15, para que quepa en la DURACION.
10. Clips de **vídeos distintos** en cada escena, **sin "GAME PAUSED"**. Si falta un recurso, avisa.
11. Sin identificadores de modelo en commits, código ni archivos del repo.

## 3. Repo, rama y git

- Repo: `garciaheraspablo3-max/fabrica-shorts`. Es **PÚBLICO** desde el 2026-12-16, porque Actions estaba bloqueado por facturación y el usuario no tiene dinero. Siendo público, Actions es gratis.
- Rama de trabajo: `claude/charming-curie-iim0z6`. Haz push solo a esta rama. La rama por defecto es `main`.
- Antes de cada commit: `git pull -q --no-edit origin claude/charming-curie-iim0z6`. Hay un bot que añade commits "Informe automático".
- Si el push se rechaza: `git fetch -q origin claude/charming-curie-iim0z6 && git merge -q --no-edit FETCH_HEAD`, y vuelve a hacer push.
- Antes de lanzar un workflow, comprueba que `git ls-remote origin claude/charming-curie-iim0z6` coincide con `git rev-parse HEAD`. Si no coinciden, el workflow usará código viejo.
- Hay un hook que exige commit y push de todo cambio antes de acabar el turno.
- Los commits terminan con las líneas de atribución que indique el sistema en ese chat.

## 4. Arquitectura (carpetas)

```
.github/workflows/pvz.yml           render de un Short (Actions)
.github/workflows/prueba-drive.yml  búsquedas y diagnósticos
config/ajustes.yaml                 ajustes generales (ritmo, subtítulos, memes, intro…)
config/canales.yaml                 canal (música por defecto, etc.)
config/estilos.yaml                 ESTILO POR SHORT (clave = nombre del guion); se fusiona encima de ajustes/canal
guiones/pvz/<archivo>.txt           copia de los guiones (se usa si el guion no está en Drive)
voces/pvz/<archivo>.mp3             voz del usuario
tramos/pvz/<archivo>.json           clips elegidos a mano para cada escena
pipeline/                           código Python
tests/test_pipeline.py              tests
PROGRESO.md                         registro de todo lo hecho (añade una sección por tarea)
```

Módulos de `pipeline/`:
- `fabrica.py`: orquesta las fases guion → recursos → voz → montaje → calidad → release.
- `guion.py`: parser del guion. Quita los caracteres invisibles (zero-width) que el usuario pega antes de `[escena]`.
- `drive.py`: acceso a Drive con la cuenta de servicio.
- `recursos.py`: comprueba que existen recortes, sonidos, memes y música. Si se pide `X.png` y solo está `X.webp`, usa la .webp y añade un aviso.
- `voz.py`: alinea la voz con el guion usando faster-whisper "small" (solo funciona en CI, porque huggingface está bloqueado en local) y difflib.
  - Los bloques grandes que no cuadran se subtitulan con lo que realmente se oye.
  - `correcciones_voz` arregla palabras mal reconocidas.
  - Aplica atempo si hace falta (máximo x1.15). El Short dura lo que la voz más 0,6 s.
- `planos.py`: plan de planos, cortes, zooms, transiciones, capas y SFX automáticos.
- `editor.py`: construye el ffmpeg final: capas, xfade, efectos de pantalla y subtítulos.
- `calidad.py`: comprobaciones automáticas. Las graves hacen fallar el run.
- `duelo.py`: estilo "elige 1, 2 o 3" (tarjetas, insignias).
- `graficos.py`: gráficos genéricos y efectos de vídeo (ver sección 7).
- `explosiones.py`: detector de fuego por color. Solo detecta bien el fuego del jalapeño.
- `buscar_planta.py`: busca un recorte (planta) dentro de los vídeos.
- `hoja_detalle.py`: hojas de fotogramas para mirar vídeos a ojo.
- `comprobar_guion.py`, `release.py`, `camara.py`, `clips.py`, `pausas.py`, etc.

## 5. Comandos

Prepara la variable del repo: `R=garciaheraspablo3-max/fabrica-shorts`.

### Render de un Short (pvz.yml)

```bash
gh api -X POST repos/$R/actions/workflows/pvz.yml/dispatches -f ref=claude/charming-curie-iim0z6 \
  -f 'inputs[guion]=010-error-girasol.txt' -f 'inputs[publicar]=false' -f 'inputs[desde]=guion'
```

- `desde` puede ser `guion`, `recursos`, `voz`, `montaje`, `calidad` o `release`. Usa `guion` para hacerlo desde cero.
- Puede ir a la vez que prueba-drive.

### Búsquedas y diagnósticos (prueba-drive.yml)

**Lanza solo uno cada vez.** Tiene un grupo de concurrencia: un run pendiente nuevo CANCELA al pendiente anterior. Si necesitas varios, encadénalos esperando a que acabe cada uno.

Inputs:
- `buscar_planta=<recorte>.png` junto con `archivo=<primer vídeo>` y `umbral=0.65`: busca la planta en los vídeos. Devuelve `escenas-<recorte>.txt`, `informe-busqueda.txt`, `diagnostico-*.png` y `puntuaciones.json`.
- `guion=<archivo>`: comprueba el guion y sus recursos. Devuelve `comprobacion-guion.md`, y también `arbol-drive.md` con todo lo que hay en Drive.
- `detalle="vídeo1.mp4;vídeo2.mp4"`: hojas de 1 fotograma por segundo (cada 2 s si el vídeo dura más de 60 s).
  - `detalle="vídeo.mp4@ini-fin"`: solo ese tramo, a 4 fps.
  - `detalle="explosiones:vídeo1.mp4;vídeo2.mp4"`: detector de fuego. Devuelve `explosiones.txt` y hojas.
  - Las hojas salen como `detalle-<slug>[-<ini>s]-NN.png`.

### Ver runs y descargar resultados

```bash
gh api "repos/$R/actions/runs?branch=claude/charming-curie-iim0z6&per_page=5" --jq '.workflow_runs[]|[.id,.name,.status,.conclusion]'
gh api repos/$R/actions/runs/<id>/jobs --jq '.jobs[].id'
gh api repos/$R/actions/jobs/<jid>/logs | tail -100
# Los errores de facturación solo salen en las annotations del check-run.

ID=$(gh api repos/$R/releases/tags/informes-sistema --jq '.assets[]|select(.name=="borrador-pvz-010-error-girasol.mp4")|.id')
gh api -H "Accept: application/octet-stream" repos/$R/releases/assets/$ID > /tmp/.../b.mp4
```

Nombres de los assets del borrador: `borrador-pvz-<slug>-informe.md` y `borrador-pvz-<slug>.mp4`. El slug quita la ñ (004-mazorcañon → `004-mazorcanon`). También queda `log-pvz-final.txt`.

Usa Bash con `run_in_background` y un bucle de espera para no quedarte bloqueado mientras corre un run. Un render tarda unos 10–15 min.

### Tests locales

La suite completa tarda más de 600 s. Usa solo esta:

```bash
timeout 300 python3 -m pytest -q -k "Guion or Texto or planos_ritmo or reglas_de_camara"   # debe dar 6 passed
```

## 6. Ciclo de trabajo para un Short nuevo

1. El usuario manda el guion (texto) y el MP3. Copia el guion **tal cual**, sin los caracteres invisibles, en `guiones/pvz/<archivo>.txt`. Copia la voz en `voces/pvz/<archivo>.mp3` y mide su duración con ffprobe.
2. Lanza `prueba-drive` con `guion=<archivo>` para ver qué recursos faltan (recortes, sonidos, memes, música). Avisa al usuario de lo que falte.
3. Elige los clips:
   - Para cada escena, busca un tramo de unos 8 s en vídeos **distintos**, donde salga la planta o la acción de la que se habla, y sin GAME PAUSED.
   - Usa `buscar_planta`, y luego confirma siempre a ojo con hojas `detalle` (`@ini-fin` a 4 fps para afinar).
   - La puntuación del buscador a veces es plana (unos 0,62, por debajo del umbral). Entonces elige mirando las hojas.
4. Escribe `tramos/pvz/<archivo>.json`:
   ```json
   [{"escena":"GANCHO","video":"Día 2.mp4","inicio":11,"fin":19,"puntuacion":0.9,"nota":"…","eventos":[14.5],"foco":{"x":0.62,"y":0.78}}]
   ```
   - `eventos` son los segundos de las explosiones en el vídeo original. Los sonidos explosion*.mp3 se encajan ahí.
   - `foco` centra el recorte 9:16.
   - El plano 0 empieza en t=0 y lo tapa la intro (3 s por defecto).
5. Añade un bloque en `config/estilos.yaml` con la clave igual al ARCHIVO del guion. Cada Short tiene que verse distinto: cambia música, colores y tamaño de subtítulos, transiciones y gráficos.
6. Haz commit y push, comprueba ls-remote y lanza `pvz.yml` con `publicar=false` y `desde=guion`.
7. Si falla, lee el log o el informe (`calidad`), corrige y relanza.
8. **Comprueba el MP4 a ojo** (obligatorio):
   ```bash
   ffmpeg -i b.mp4 -vf "fps=2,scale=216:384" f_%03d.png
   ```
   - Monta una hoja de contacto con PIL: 11–12 columnas, con el tiempo en cada fotograma. Ábrela con Read para verla.
   - Para los detalles (revelado, explosión, pop), usa `ffmpeg -ss X -t Y -vf "fps=10,scale=216:384,tile=12x1"`.
   - Revisa el informe del borrador, sobre todo "Lo que se oye en la voz", el factor de atempo y el % de palabras que cuadran.
9. Mándale el MP4 al usuario con SendUserFile y un resumen. Apunta todo en PROGRESO.md. Espera a que lo apruebe.
10. Solo cuando lo apruebe y pida publicar: relanza con `publicar=true`.

## 7. Claves de estilo (`config/estilos.yaml`)

```yaml
"010-error-girasol.txt":            # clave = nombre del guion
  canal: {musica_archivo: nintendo-dsi-shop-theme.opus}
  ajustes:
    intro: {duracion_s: 2.8}
    ritmo:
      transiciones: [...]
      eventos_ciclo: ...
      plano_zoom_2: ...
      primer_corte_s: 5.0
      primer_corte_escena: 1                 # el primer corte cae al empezar la escena 1
      cortes_total: 5
      zooms_extra: 1
      transicion_escena: {"PUESTO 3": deslizar-izquierda, "PUESTO 2": zoom, "PUESTO 1": radial}
    subtitulos:
      color_texto: "#FFFFFF"
      color_resalte: "#FFE600"
      tamano: 185
      y_centro: 1730
      y_libre: true
      max_palabras: ...
      max_caracteres: ...
      grosor_borde: ...
      colores_palabra: {error: "#FF2A2A", soles: "#3CFF5A"}
    memes: {extra: ..., cuantos_extra: ...}
    palabra_por_archivo: {...}   # un sonido o meme salta en una palabra (solo si se dice en esa escena)
    correcciones_voz: {zombies: zombis}
    duelo: {...}                 # estilo elige 1/2/3 (ver duelo.py)
    graficos:
      sin_planta_intro: true     # quita la planta normal de la intro
      items:
        - {gen: silueta|contador|podio|barra|tarjeta|marca|planta,
           escena: INTRO|<escena>, hasta: <escena>|FIN, desfase: 0.2, palabra: "...",
           x: 540, y: 960, anim: pop|izq|der|crece|nada, escala: 1, salida: ..., tras_intro: true,
           recorte: girasol.png, numero: 3, etiqueta: "PISTA", nombre: "...", color: "#..",
           tipo: x|tick, tam: ..., partes: 3, casilla: 1, texto: "???", ancho: 740, alto: 70, ancla: izq}
    efectos_video:
      desenfoque: {desde: INTRO_FIN, hasta: "PISTA 3", fuerza: 26, oscurecer: 0.2}
      revelar: {escena: RESPUESTA, zoom: 1.4, dur: 0.6, flash: 0.85}
      bordes: [{escenas: [GANCHO, ERROR], color: "#FF0000", grosor: 18, tras_intro: false}]
```

Lee el bloque real de cada Short en `config/estilos.yaml`: es la mejor referencia. Si el usuario pide un efecto nuevo, añádelo en `graficos.py` como generador o efecto, pruébalo en local con un vídeo `testsrc2` y deja calidad.py coherente.

## 8. Estado de cada Short

| Short | Estado |
|---|---|
| 002-lanzaguisantes-nuez | ✅ PUBLICADO |
| 002-jalapeno | ✅ PUBLICADO |
| 003-seta-miedica | El usuario lo guardó. **NO publicar.** |
| 004-mazorcañon | El usuario lo guardó. **NO publicar.** |
| 006-petacereza-hermanos | **PENDIENTE de render.** Ver sección 9. |
| 007-lanzamaiz | Borrador enviado; esperando opinión. |
| 008-girasol | Borrador OK (run 50110330931; 21,87 s; x1.038; 99 % de palabras). Enviado; esperando opinión. |
| 009-duelo-explosivos | Borrador OK (run 50118365014), estilo duelo 1/2/3. Enviado; esperando opinión. |
| 009-adivina-jalapeno | Borrador OK (run 50474514051; x1.041). Silueta con "?", desenfoque, contador PISTA 1/2/3, y flash con zoom en «¡El jalapeño!». Música wii-party, subtítulos amarillos. Enviado; esperando opinión. |
| 010-error-girasol | Borrador OK (run 50476152358; x1.016). X roja y borde rojo en GANCHO/ERROR; borde verde y tick en SOLUCION; palabras clave en rojo y verde; cortes lentos. Enviado; esperando opinión. |
| 011-ranking-vagas | Borrador OK (run 50473003616; 21,93 s; x1.047). Podio 3-2-1, barra de progreso arriba, transiciones distintas por puesto, subtítulos pequeños abajo. Enviado; esperando opinión. |

Ya se avisó al usuario de esto:
- En la voz dice «retrasado» (009-adivina) y «subnormal» (010). Se le aconsejó regrabar.
- Hay dos Shorts con el número 009.
- En 010, los subtítulos de la intro no llevan colores de palabras clave. Se le ofreció añadirlo.

Tramos usados (`tramos/pvz/*.json`):

| Short | GANCHO | Escena 2 | Escena 3 | Escena 4 | Escena 5 |
|---|---|---|---|---|---|
| 008 | Piscina3 1–8.6 | Nivel Día 3–11 | Piscina 7.5–14.8 | Piscina2 8.5–17.3 | Día 2 0.5–8.5 |
| 009-duelo | Día 2 11–19, ev 14.5 | Día2-distinto 133–141, ev 136.75 | Jalapeño 2 29.4–37.4, ev 32 | mazorcañon 10.5–18.5, ev 13, foco .62/.78 | Techo 12–16.9 |
| 009-adivina | Piscina2 1–9 | Techo 10–16.9 | Nivel Final 96.5–104.5 | Piscina 10.5–17.8 | Jalapeño 2 13.3–21.3 |
| 010 | Día2-distinto 0–8 | GameplayNivelTecho 2–10 | nivel piscina 3 30–38 | Techo 1–9 | Día 2 26–34 |
| 011 | Día 2 0.5–8.5 | mazorcañon 2–10, ev 5 | SetasMiedicas 26–34 | Nivel Día 18–27.5 | Piscina3 1–8.6 |

## 9. Pendiente

1. **Esperar la opinión del usuario** sobre 007, 008, 009-duelo, 009-adivina, 010 y 011. Aplica sus cambios y relanza con `publicar=false`.
2. **006-petacereza-hermanos** ya se puede hacer, porque en Drive ya están `petacereza.webp` (recortes) y la `.jpg` del almanaque.
   - El guion y la voz están en el repo. El bloque de estilos ya existe (intro 1,8 s, primer_corte_s 5.0).
   - El usuario pidió unos 28 s, clips distintos sin GAME PAUSED y **"esfuérzate" con la estructura visual del principio**. Prueba algo potente con `graficos` o `efectos_video` en la intro.
   - Petacereza confirmada en **Día 2** (planta a 13,5 s, POWIE a 14,5 s) y en **Día2-distinto** (planta a 135,75 s, POWIE a 136,75 s).
   - Posibles: Día2-distinto ~18 s y ~88,5 s. Compruébalos con `@ini-fin`.
   - Descartados: Nivel.1-4Dia ~30 s y nivel piscina 3 ~106 s.
   - Hacen falta más tramos de petacereza: busca con `buscar_planta=petacereza.png` (cae a la .webp) en más vídeos.
3. Publicar solo cuando el usuario diga cuál aprueba.

## 10. Lecciones aprendidas (errores ya resueltos; no los repitas)

- Dos dispatches seguidos de prueba-drive: **el primero se cancela**. Lánzalos de uno en uno.
- calidad exige que cada zoom dure **al menos 1,5 s**. En planos.py, el zoom del plano largo ahora empieza antes (`ini = min(intro_dur, max(0, dur-1.65))`).
- Comprueba siempre que la explosión de `eventos` **se ve dentro del encuadre**, con zombis. Si no, cambia el tramo o usa `foco`.
- El detector de fuego por color **no ve** la petacereza ni el mazorcañón. Para esas, busca con el recorte y confirma con hojas a 4 fps.
- La barra de progreso, anclada al centro, se salía de la pantalla. Usa `ancla: izq` en `barra`.
- Tras editar Python, ejecuta `python3 -m py_compile pipeline/*.py` (hubo un error por un paréntesis de más).
- El jalapeño solo sale en Nivel Final, Techo, Jalapeño 2 y Piscina. Si no hay planta en un vídeo, tapa con silueta o desenfoque y **avisa al usuario**.
- whisper escribe "zombies". Corrígelo con `correcciones_voz`, que solo cambia el subtítulo, nunca la voz.
- Los nombres de Drive llevan tildes y espacios ("Día 2.mp4", "nivel piscina 3.mp4"). Cópialos exactos de `arbol-drive.md`.
- Cada Short nuevo tiene que verse distinto del anterior. El usuario quiere variedad: música, colores, gráficos y transiciones.

## 11. Cómo empezar en el chat nuevo

1. Lee este archivo y luego las últimas 300 líneas de `PROGRESO.md`.
2. `git pull` de la rama `claude/charming-curie-iim0z6`.
3. Ejecuta los tests rápidos (sección 5) para comprobar que todo está bien.
4. Pregunta al usuario qué opina de los borradores, o sigue con lo que te pida.
