# Tablas de planos (solo ZonGirasol)

Un archivo por Short: `montajes/pvz/<ARCHIVO del guion>.json`. Se escribe después de mirar los fotogramas de cada clip. Sin tabla, un Short nuevo no se monta.
El formato de los guiones `.txt` no cambia.

- `frases`: lo que dice la voz, en orden. `clave` = la palabra que va en color. `quitar: true` = frase del final que se corta de la voz.
- `planos` de cada frase: `accion` (lo que se ve), `archivo`, `mirado: true`, y
  - `evento_s` + `palabra`: el segundo del original en que pasa la acción y la palabra en la que tiene que caer; o
  - `empieza_s`: segundo del original donde empieza (sin evento). `accion_dentro: true` si hay algo que mirar y puede durar más de 1,5 s.
  - `desde`: palabra en la que entra el plano (si no, la primera de la frase). `palabra#2` = la segunda vez que sale.
  - `camara`: puntos `{s, x, y, ancho}`; x e y de 0 a 1 en la zona de juego, ancho del recorte en píxeles (de 240 a 486); `s` = segundo del original, "inicio" o "fin".
  - opcionales: `entrada` (golpe o latigo), `temblor`, `flecha` {x, y}, `sonidos`, `sonido_juego`, `velocidad`.
- `memes`: `frase` (número, desde 0), `tras` (palabra del chiste), `dura` (menos de 1,2 s), `sonido`.
- `subtitulos`: `completa` o `limpia` (título y luego solo los bloques con palabra clave). `apertura`: nombre del tipo de comienzo.
- `prueba: true`: nunca se publica, solo sale como borrador.
- `pausas_a_proposito`: segundos del MP3 original donde un silencio se deja.

`memes_usados.json` y `clips_usados.json` se rellenan solos al terminar un montaje correcto.

Añadidos con el 015:
- `voz_entera: true`: la voz no se recorta ni se acelera. `pausas_antes` {frase, palabra, total, y `t` opcional = segundo exacto del MP3}: silencio que se añade antes de un remate.
- `dibujos` de un plano: imagen encima de la partida ({archivo, recorte: "papel", frase, palabra, ancho: [de, a], y, marcas: [{caja, palabra, mas}]}).
- `entero: true`: enseña más ancho del que cabe en vertical (para letreros anchos); arriba y abajo queda la misma escena oscura.
- `memes` con `mascota: true`: el girasol con traje (`recursos/girasol`, fondo verde). Una vez por vídeo, de 0,8 a 1,2 s; `zona` = trozo de la imagen.
- `sonido_final` {archivo, tras, dura, db}: suena tras la última palabra y ahí se corta el vídeo.
- `sonidos` con `palabra` (y `frase`): suenan en esa palabra. `mostrar`: más palabras que salen en subtítulos «limpia»; `sub_y`, `sin_subtitulo`: por frase.

Animación con piezas (formato F5, desde el 017): un plano con `animado` {camara, actores, efectos} no usa vídeo; lo dibuja `pipeline/animacion.py`
(explicado al principio de ese archivo) con las piezas de `piezas/pvz/`. `golpes`: momentos con temblor de cámara.
