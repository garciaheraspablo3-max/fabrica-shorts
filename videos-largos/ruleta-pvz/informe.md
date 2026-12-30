# Informe de la Fase 1: «Una RULETA elige mis plantas en PvZ»

Solo limpieza y lista de momentos. No hay guion ni montaje.

## 0. Lo que no coincide con lo que me contaste (léelo antes del guion)

1. **En 4 niveles hay una planta elegida que no se plantó NUNCA** (medido con la recarga de cada carta en la barra): 1-8 ganado, la **Melonpulta**; 2-8, la **Tripitidora**; 3-8 (los dos intentos), el **Trébol**; 4-8, la **Petacereza**. El guion no puede decir «gané gracias a…» con ellas.
2. **3-8:** no me dijiste las plantas. Las que se ven son Planta carnívora, Hielaguisantes, Seta miedica y Trébol, más Girasol y Nenúfar. La Maceta estaba en la barra, pero no se usó. **Confírmame que eran 4 + Girasol** (en 1-8 y 2-8 fueron 5).
3. **5-8:** la planta dudosa **sí es Comepiedras**, y no se usó en ninguno de los 3 intentos.
4. **4-8:** el vídeo empieza en pausa dentro de **otra partida del 4-8, sin grabar**, con otras plantas (Repetidora, Hipnoseta, Apisonaflor, Tripitidora, Jalapeño…). Así que lo del 4-8 grabado no es el primer arranque del nivel.
5. **4-8, regalo para el guion:** la trampa está grabada. En el selector mete Repetidora y Nuez y luego las quita.
6. **5-8, final:** lo de «a una casilla» es verdad: el Gargantuar está en la primera columna, en el borde del tejado. En el tejado no se ve ningún cortacésped, así que no quedaba nada más.
7. **5-8, intento 2:** no pierde por el Gargantuar. Entra un **zombi normal**.
8. **Plantas prohibidas: ninguna usada** en ningún intento. Del relleno no se plantó nada.
9. **Velocidad del juego:** usaste el botón x1/x2 del mod, así que hay partes que ya van al doble (tabla en el punto 4). No las he tocado.

## 1. Tabla de archivos

Todos: 1920x864 horizontal, H.264, AAC mono 44,1 kHz con sonido real. **Ninguno dañado, ninguno sin sonido y ninguno vertical.** La grabación tiene fps variables; pongo la media.

| Archivo (29-12-2026_…) | Duración | fps | Nivel e intento | Resultado |
|---|---|---|---|---|
| 15-45-18 | 5:54,3 | 68 | 1-8, intento 1 (3 plantas), 1.ª parte | se corta en pausa |
| 15-52-16 | 0:22,8 | 68 | 1-8, intento 1, final | **PERDIDO** |
| 15-53-57 | 5:41,6 | 66 | 1-8, intento 2 (5 plantas) | **GANADO** |
| 16-01-54 | 4:53,7 | 68 | 2-8, intento 1 | **GANADO** |
| 16-09-38 | 7:50,3 | 67 | 3-8, intento 1 | **PERDIDO** |
| 16-17-51 | 7:14,9 | 68 | 3-8, intento 2 | **GANADO** |
| 16-32-05 | 10:07,1 | 68 | 4-8 | **GANADO** |
| 16-43-54 | 24:01,0 | 67 | 5-8, intentos 1, 2 y 3 seguidos | **PERDIDO, PERDIDO, GANADO** |

## 2. Lista de cortes

Tiempos del archivo ORIGINAL (min:seg). La lista exacta al fotograma está en `cortes.json`.

| Archivo | Inicio | Fin | Motivo |
|---|---|---|---|
| 15-45-18 | 0:00.00 | 0:01.08 | menú de niveles |
| 15-45-18 | 5:53.60 | 5:54.36 | pausa y pantalla negra al final |
| 15-52-16 | 0:00.00 | 0:00.24 | pausa; aquí se une con la parte anterior |
| 15-52-16 | 0:19.97 | 0:22.80 | cartel GAME OVER con botones y menú |
| 15-53-57 | 0:00.00 | 0:00.85 | menú de niveles |
| 15-53-57 | 0:48.48 | 0:55.72 | pausa, pantalla negra y pantalla girada |
| 15-53-57 | 5:38.97 | 5:41.64 | menú tras ganar |
| 16-01-54 | 0:00.00 | 0:04.64 | menús |
| 16-01-54 | 4:50.83 | 4:53.70 | menú tras ganar |
| 16-09-38 | 0:00.00 | 0:00.47 | menú de niveles |
| 16-09-38 | 7:47.49 | 7:50.32 | GAME OVER con botones y menú |
| 16-17-51 | 0:00.00 | 0:00.05 | pausa (2 fotogramas) |
| 16-17-51 | 7:12.39 | 7:14.87 | menú tras ganar |
| 16-32-05 | 0:00.00 | 0:15.46 | pausa de otra partida, opciones, almanaque y menús |
| 16-32-05 | 5:44.63 | 6:06.97 | pausa de 22 segundos, con el clic del botón |
| 16-32-05 | 10:04.56 | 10:07.19 | menú tras ganar |
| 16-43-54 | 0:00.00 | 0:00.81 | menú de niveles |
| 16-43-54 | 7:53.21 | 7:54.48 | GAME OVER con botones; separa intento 1 y 2 |
| 16-43-54 | 14:21.04 | 14:22.87 | GAME OVER con botones; separa intento 2 y 3 |
| 16-43-54 | 23:57.80 | 24:01.02 | menú tras ganar; **el resto del último minuto, intacto** |

**He dejado a propósito** el selector de plantas de cada nivel (sirve para enseñar la ruleta y las trampas), el cartel THE ZOMBIES ATE YOUR BRAINS y el fundido a blanco de las victorias.

**Barra de volumen y notificaciones:** no aparece ninguna. No hay que tapar nada por eso. Lo único que tapa la imagen son avisos del propio juego, que son graciosos y he dejado. Zona por si los quieres tapar: franja inferior, de y=684 a y=864, todo el ancho.

| Versión limpia | Min | Aviso |
|---|---|---|
| 1-8 intento 1 | 4:23–4:30 | You found some Chocolate! |
| 3-8 intento 1 | 4:14–4:17 | Plant a lily pad first |
| 3-8 intento 2 | 4:21–4:23 | Lily pads can only be planted in water |
| 5-8 intento 3 | 7:28–7:32 | Penny Pincher Earned! |

## 3. Versiones limpias

Velocidad normal, 1920x864, 60 fps fijos, calidad muy alta (CRF 14). Están en el disco de la sesión y no en GitHub; se rehacen con `scripts/limpiar.py`.

| Archivo | Duración |
|---|---|
| `1-8_intento1_DERROTA.mp4` | 6:12.2 |
| `1-8_intento2_VICTORIA.mp4` | 5:30.9 |
| `2-8_VICTORIA.mp4` | 4:46.2 |
| `3-8_intento1_DERROTA.mp4` | 7:47.0 |
| `3-8_intento2_VICTORIA.mp4` | 7:12.3 |
| `4-8_VICTORIA.mp4` | 9:26.8 |
| `5-8_intento1_DERROTA.mp4` | 7:52.4 |
| `5-8_intento2_DERROTA.mp4` | 6:26.6 |
| `5-8_intento3_VICTORIA.mp4` | 9:34.9 |

## 4. Qué pasa en cada partida (minutos de la versión limpia)

**1-8 · intento 1 · PERDIDO**
- Plantas: Girasol, Cactus, Seta congelada, Melonpulta (3 + Girasol). Las cuatro se usan.
- Selector: 0:05–0:27
- Primer zombi: 0:54
- Peligro: 2:12 cortacésped de la fila 3; 2:32 cortacésped de la fila 1; 4:21 cortacésped de la fila 2
- Oleadas (HUGE WAVE): 3:20. No llega a la oleada final
- Cartel final: 6:08 THE ZOMBIES ATE YOUR BRAINS
- Velocidad del juego: x1, salvo x2 en 1:08–2:32
- Ratos muertos (marcados, no cortados): 0:32–0:54 sin zombis

**1-8 · intento 2 · GANADO**
- Plantas: Girasol, Cactus, Seta congelada, Melonpulta (**no usada**), Hielaguisantes, Patatapum.
- Selector: 0:04–0:28
- Primer zombi: 0:58
- Peligro: 4:01 se comen la fila 5; 4:26 cortacésped de la fila 5; 5:06 último cubo, fila 2
- Oleadas (HUGE WAVE): 2:48, 4:35. No se ve el cartel FINAL WAVE; la última oleada es la segunda
- Cartel final: 5:25 saco del premio
- Velocidad del juego: x2 desde 1:07 hasta el final
- Ratos muertos (marcados, no cortados): 0:32–0:47 sin zombis; 0:48–0:58 sin zombis

**2-8 · intento 1 · GANADO**
- Plantas: Girasol, Fruta estrella, Tripitidora (**no usada**), Seta desesporadora, Lanzaguisantes, Jalapeño.
- Selector: 0:05–0:19
- Primer zombi: 0:47
- Peligro: 3:07 primer grupo de bailones; 4:25 muralla de zombis; 4:35 se comen una Fruta estrella
- Oleadas (HUGE WAVE): 2:53, 4:17. **FINAL WAVE: 4:21**
- Cartel final: 4:41 saco del premio
- Velocidad del juego: x2 desde 1:30 hasta el final
- Ratos muertos (marcados, no cortados): 0:28–0:56 esperando soles; 1:00–1:30 esperando soles

**3-8 · intento 1 · PERDIDO**
- Plantas: Girasol, Planta carnívora, Hielaguisantes, Seta miedica, Trébol (**no usado**), Nenúfar.
- Selector: 0:04–0:31
- Primer zombi: 0:54
- Peligro: 5:24 empiezan a caer la fila 4 y la 6; 6:31 limpiapiscinas de la fila 4; 6:48 cortacésped de la fila 6; 7:32 entra el del delfín
- Oleadas (HUGE WAVE): 2:49, 4:38. No llega a la oleada final
- Cartel final: 7:43 THE ZOMBIES ATE YOUR BRAINS
- Velocidad del juego: x2 0:52–5:26; el resto x1
- Ratos muertos (marcados, no cortados): 0:36–0:54 sin zombis

**3-8 · intento 2 · GANADO**
- Plantas: Las mismas que el intento 1. Trébol **no usado**. Empieza ya en «Ready…», sin selector.
- Primer zombi: 0:20
- Peligro: 1:40 un zombi se come los girasoles de la fila 1; 6:33 montón de patos en la fila 4; 6:43 el último se come Hielaguisantes
- Oleadas (HUGE WAVE): 3:07, 4:57, 6:20. **FINAL WAVE: 6:25**
- Cartel final: 7:03 saco del premio
- Velocidad del juego: cambia muchas veces; x2 seguido 3:54–6:43
- Ratos muertos (marcados, no cortados): 0:03–0:20 sin zombis

**4-8 · GANADO**
- Plantas: Girasol, Humoseta, Petacereza (**no usada**), Nenúfar, Planterna, Seta desesporadora.
- Selector: 0:04–0:39
- Primer zombi: 1:28
- Peligro: 5:27 llega un saltador a la casa: cortacésped de la fila 2; 7:44 se comen la Planterna; 9:04 horda final y otra vez niebla
- Oleadas (HUGE WAVE): 4:42, 8:34. **FINAL WAVE: 8:42**
- Cartel final: 9:17 saco del premio
- Velocidad del juego: x1 toda la partida
- Ratos muertos (marcados, no cortados): 0:46–1:28 solo niebla; 1:49–2:49 esperando soles

**5-8 · intento 1 · PERDIDO**
- Plantas: Girasol, Coltapulta, Maceta, Apisonaflor, Jalapeño, Comepiedras (**no usada**). Elegidas por ti, no por la ruleta.
- Selector: 0:05–0:29
- Primer zombi: 0:56
- Peligro: 4:52 primer Gargantuar; 5:25 aplasta la fila 2; 6:59 varios Gargantuares a la vez
- Oleadas (HUGE WAVE): 4:06, 6:06. No llega a la oleada final
- Cartel final: 7:49 THE ZOMBIES ATE YOUR BRAINS
- Velocidad del juego: x2 4:07–4:56 y 5:47–5:53
- Ratos muertos (marcados, no cortados): 0:35–0:56 sin zombis; 1:09–3:59 solo planta Coltapultas

**5-8 · intento 2 · PERDIDO**
- Plantas: Las mismas.
- Selector: 0:05–0:06
- Primer zombi: 0:23
- Peligro: 2:48 primer Gargantuar; 4:59 Gargantuar en la primera columna; 5:15 invasión general; 6:07 solo quedan restos de defensa
- Oleadas (HUGE WAVE): 1:59, 3:44. No llega a la oleada final
- Cartel final: 6:22 THE ZOMBIES ATE YOUR BRAINS
- Velocidad del juego: x2 0:13–3:07; el resto x1
- Ratos muertos (marcados, no cortados): 0:10–0:23 sin zombis; 0:30–1:55 solo planta Coltapultas

**5-8 · intento 3 · GANADO**
- Plantas: Las mismas.
- Selector: 0:05–0:06
- Primer zombi: 0:33
- Peligro: 3:29 primer Gargantuar; 4:07 otro Gargantuar; 5:23 otro, durante la 2.ª oleada; 7:03 otro, por abajo; 8:10 Gargantuares finales; 9:07 el último, casi en la casa
- Oleadas (HUGE WAVE): 2:33, 4:26, 7:57. **FINAL WAVE: 8:05**
- Cartel final: 9:22 saco del premio
- Velocidad del juego: mezclada hasta 4:14; desde ahí casi todo x1, **el final va a x1**
- Ratos muertos (marcados, no cortados): 0:13–0:33 sin zombis; 1:37–2:33 solo planta Coltapultas

Las cinco victorias acaban con saco, moneda y fundido a blanco: el juego no saca ningún cartel de «has ganado».

## 5. El final del 5-8 ganado (segundos exactos)

En `5-8_intento3_VICTORIA.mp4`. Es el último Gargantuar, fila 5 (la de abajo).

| Momento | Versión limpia | Archivo original |
|---|---|---|
| Asoma por la derecha | **8:08.91** | 22:31.78 |
| Pones la Apisonaflor | **9:20.90** | 23:43.77 |
| Más cerca de la casa (vivo) | **9:22.33** | 23:45.20 |
| La Apisonaflor lo aplasta | **9:22.73** | 23:45.60 |
| Sale la victoria (saco del premio) | **9:22.73** | 23:45.60 |
| Se recoge el premio | **9:28.85** | 23:51.72 |
| Empieza el fundido a blanco | **9:32.88** | 23:55.75 |

El golpe y la victoria salen en el mismo fotograma: el saco aparece encima del gigante mientras cae. Desde que plantas hasta que muere pasan 1,8 segundos. Tarda unos 73 segundos en cruzar todo el tejado.

A las 8:51 de la versión limpia (23:14 del original) otra Apisonaflor ya le había caído encima y no murió.

## 6. Momentos para memes

Minutos de la versión limpia. Un asterisco (*) = ya salió en el primer vídeo.

### 1-8 · intento 1 (DERROTA, 3 plantas)
Archivo: `1-8_intento1_DERROTA.mp4`

| Min | Qué se ve | Por qué tiene gracia | Meme / sonido | Nota |
|---|---|---|---|---|
| 1:23–1:31 | Un zombi llega hasta el Cactus de la fila 5 y se queda pegado; el Cactus lo mata a quemarropa. | Duelo cara a cara a una casilla. | FIGHT! de Street Fighter [videojuegos verde · 8494_022] | 6 |
| 1:59–2:12 | Un zombi con cono se come la fila 3 entera, Melonpulta de 300 soles incluida, hasta que sale el cortacésped. | La planta más cara dura lo mismo que un girasol. | Picard facepalm [imágenes 2026 · 8503_224]; sonido «Música Titanic fail flauta»* | 8 |
| 2:15–2:17 | Pone la Seta congelada DE DÍA pegada al zombi del cubo. Está dormida y se la come en unos 2 segundos. | 75 soles por una siesta. | gato "perdón me dormí" [imágenes 2026 · 8503_311]; sonido «Mordisco» | 9 |
| 2:27–2:33 | El del cubo se come la fila 1 hasta la casa y salta el cortacésped. Esa fila se queda sin salvavidas: por ahí perderá. | Aviso de lo que viene. | FINAL ROUND [videojuegos verde · 8494_024] | 7 |
| 3:09–3:17 | El del cubo se come la Melonpulta de la fila 3 mientras le van cayendo sandías encima. | Le da igual que le tiren sandías, él está cenando. | chico "sufre por el argumento" [imágenes 2026 · 8503_328] | 8 |
| 3:21–3:25 | Segunda Seta congelada de día, otra vez pegada al del cubo, con el cartel HUGE WAVE encima. Comida otra vez. | Mismo error un minuto después. | CJ de GTA "ah shit, here we go again" [videojuegos verde · 8494_007] | 9 |
| 3:30–3:35 | Planta un Girasol DELANTE del Cactus, en primera línea. | El girasol manda a otro girasol a la guerra. | Fry entrecerrando los ojos [imágenes 2026 · 8503_163] | 7 |
| 4:24–4:30 | Acaba de perder la fila 2 y el juego le tapa media pantalla para decirle que ha encontrado chocolate. | Premio absurdo en el peor momento. | Willy Wonka "jajaja pobre diablo" [imágenes 2026 · 8503_251]; sonido «Nice!»* | 8 |
| 4:54–4:58 | Tercera Seta congelada, en la fila 5, pegada a otro del cubo. Comida en unos 2 segundos. | Ya es una tradición: regla de tres. | Nicolas Cage "a no mames" [imágenes 2026 · 8503_042] | 8 |
| 5:05–5:51 | En la fila 1 va poniendo cactus y girasoles como muro y se los comen uno a uno. | Defensa a base de bocadillos. | Winnie the Pooh "awantaaa" [imágenes 2026 · 8503_298] | 8 |

### 1-8 · intento 1, final
Archivo: `1-8_intento1_DERROTA.mp4`

| Min | Qué se ve | Por qué tiene gracia | Meme / sonido | Nota |
|---|---|---|---|---|
| 5:59–6:12 | Los zombis entran por la fila 1 (la que ya no tenía cortacésped) y sale THE ZOMBIES ATE YOUR BRAINS. | Derrota limpia para abrir el vídeo. | YOU DIED de Dark Souls [videojuegos verde · 8494_020]; ataúd bailando (coffin dance) [pantalla verde 2026 · 8495_136-137] | 10 |

### 1-8 · intento 2 (VICTORIA, 5 plantas)
Archivo: `1-8_intento2_VICTORIA.mp4`

| Min | Qué se ve | Por qué tiene gracia | Meme / sonido | Nota |
|---|---|---|---|---|
| 1:37–1:50 | Planta una Patatapum con dos zombis viniendo, se arma a tiempo y explota (cartel SPUDOW!! en 1:49). | Tensión y premio: funciona de milagro. | gran explosión en el suelo [pantalla verde 2026 · 8495_146]; sonido «FBI open up» | 9 |
| 2:38–2:42 | Otra Seta congelada de día junto al del cubo de la fila 5. Aguanta unos 4 segundos dormida. | No ha aprendido nada de la derrota. | gato "perdón me dormí" [imágenes 2026 · 8503_311] | 8 |
| 2:44–2:49 | Planta un Cactus justo delante del mismo cubo; se lo come. | Comida a domicilio. | sonido «Mordisco»; abuelo llorando con emoji [imágenes 2026 · 8503_144] | 6 |
| 3:46–3:49 | Seta congelada en medio de DOS zombis con cubo. Dura poco más de 1 segundo. | Peor sitio imposible. | Pikachu sorprendido [imágenes 2026 · 8503_253] | 8 |
| 4:01–4:26 | Se comen la fila 5 entera, casilla a casilla, y salta el cortacésped. | Con cinco plantas y sigue perdiendo filas. | Homer desapareciendo en el seto [pelis y series · 8501_126] | 8 |
| 4:14–4:28 | Tiene 300 soles, justo lo que cuesta la Melonpulta, y NO la planta. No la usa en toda la partida. | La ruleta se la da y ni la toca. | Fry sospechando [imágenes 2026 · 8503_278] | 7 |
| 4:59–5:02 | Arranca un Girasol suyo con la pala para poner una Patatapum. | Traición entre girasoles. | Among Us: impostor mata a un tripulante [pantalla verde 2026 · 8495_003-009] | 8 |
| 5:06–5:08 | Tercera y última Seta congelada de día, a los pies del último cubo. | El chiste se remata solo. | CJ de GTA "ah shit, here we go again" [videojuegos verde · 8494_007] | 7 |
| 5:09–5:25 | Para frenar al último zombi sacrifica girasol, cactus, girasol y cactus. | Cola de voluntarios para morir. | "I'm fine" en la oscuridad [imágenes 2026 · 8503_321] | 9 |
| 5:15–5:26 | La Patatapum se queda armada y con la luz encendida… y el último zombi muere antes de pisarla. | Se quedó con las ganas. | Bob Esponja con ojos llorosos [imágenes 2026 · 8503_170]; sonido «Awww»* | 7 |

### 2-8 (VICTORIA)
Archivo: `2-8_VICTORIA.mp4`

| Min | Qué se ve | Por qué tiene gracia | Meme / sonido | Nota |
|---|---|---|---|---|
| 0:28–0:56 | Con 25 soles y un girasol, casi medio minuto mirando el césped vacío. | Pobreza absoluta. | Mr. Bean esperando en el campo [imágenes 2026 · 8503_106]; sonido «Grillos»* | 6 |
| 0:11–0:21 | Mete en la barra la Tripitidora (325 soles), que no llegará a plantar NUNCA: la carta está apagada toda la partida. | La ruleta le toca «lo mejor» y no se lo puede pagar. | gato payaso [imágenes 2026 · 8503_265]; sonido wrong-answer.mp3 | 8 |
| 3:07–3:14 | Sale el zombi bailón con foco de discoteca de colores y sus bailarines justo delante de las tumbas. | Fiesta en mitad de la batalla. | sonido michaeljackson-heee.mp3; oso polar bailando [pantalla verde 2026 · 8495_163] | 10 |
| 3:45–3:47 | Arranca con la pala una Seta desesporadora viva para hacer sitio a una Fruta estrella. | Despido fulminante. | mano diciendo adiós [pantalla verde 2026 · 8495_133] | 6 |
| 3:39–3:53 | Pantalla llena de estrellas disparadas por las Frutas estrella hacia todos lados. | Parece un fondo de WhatsApp. | sonido «Ultra instinto»; estrellitas blancas [pantalla verde 2026 · 8495_068] | 7 |
| 3:58–4:14 | Segunda tanda de bailones: foco verde, rojo y amarillo, y se meten entre la horda. | Vuelve la discoteca. | baile de Fortnite [videojuegos verde · 8494_009] | 8 |
| 4:21–4:30 | FINAL WAVE: los zombis se apilan en una muralla en todas las filas. | No cabe uno más. | Kevin (Solo en casa) gritando [imágenes 2026 · 8503_146]; sonido dun-dun-duuuunnnn.mp3 | 9 |
| 4:30–4:32 | Pone el Jalapeño en la fila 5 y carboniza de golpe a todos los que había (se cuentan unos 5–6). | Mejor explosión de los cinco niveles. | lanzallamas de fuego [pantalla verde 2026 · 8495_080]; sonido explosion.mp3* | 10 |
| 4:35–4:39 | El grupo que queda se come una Fruta estrella mientras le caen estrellas por todos lados. | Última cena. | sonido minecraft-eat.mp3 | 6 |
| 4:41–4:44 | Gana con los cinco cortacéspedes intactos. | Después del 1-8, humillación total. | chico con cascos "gg ez" [imágenes 2026 · 8503_093] | 7 |

### 3-8 · intento 1 (DERROTA)
Archivo: `3-8_intento1_DERROTA.mp4`

| Min | Qué se ve | Por qué tiene gracia | Meme / sonido | Nota |
|---|---|---|---|---|
| 2:12–2:17 | Seta miedica de día (dormida) delante de un zombi con cono: comida. | Contrata a un guardia que duerme. | gato "perdón me dormí" [imágenes 2026 · 8503_311] | 8 |
| 2:17–2:25 | Al mismo zombi le pone un Girasol y luego otra Seta. Se los come seguidos. | Le está sirviendo un menú de tres platos. | Monstruo de las galletas apuntando [imágenes 2026 · 8503_021]; sonido «Mordisco» | 9 |
| 2:12–2:19 | Entran por la piscina los primeros zombis con flotador de pato. | Dan más risa que miedo. | sonido quack-cartoon.mp3; pato blanco [pantalla verde 2026 · 8495_172] | 8 |
| 3:21–3:28 | Pone una Seta miedica sobre el nenúfar, pegada a un zombi del pato; se la come. Luego un Girasol en el mismo nenúfar. | Mismo menú, ahora con vistas a la piscina. | CJ de GTA "ah shit, here we go again" [videojuegos verde · 8494_007] | 7 |
| 3:55–3:59 | La Planta carnívora se traga entero a un zombi de la piscina, con cono y flotador. | El único empleado que trabaja. | gato Pop Cat abriendo la boca [pantalla verde 2026 · 8495_084-085]; sonido «Eructo» | 7 |
| 4:09–4:12 | En mitad de la batalla un zombi suelta un cofre que cae brillando en el césped. | Botín absurdo. | sonido minecraft-xp.mp3; Ronaldinho "sale fútbol" [imágenes 2026 · 8503_317] | 6 |
| 4:13–4:16 | Intenta plantar en el agua y el juego le riñe: «Plant a lily pad first». | Le corrige hasta el juego. | Peter Griffin nerd [imágenes 2026 · 8503_022]; sonido wrong-answer.mp3 | 8 |
| 6:01–6:30 | Tres zombis con delfín entran a la vez, se comen la fila 4 entera de la piscina y salta el limpiapiscinas. | El delfín que uno no espera. | sonido what-the-hell-meme.mp3; Yamcha muerto en el cráter (Dragon Ball) [imágenes 2026 · 8503_108] | 8 |
| 6:34–6:43 | Pone una Planta carnívora sola en una fila completamente vacía. | Uno contra todos. | calvo en el desierto [imágenes 2026 · 8503_336] | 8 |
| 7:31–7:33 | Pone un nenúfar y una Carnívora en la primera casilla, a la desesperada; el del delfín salta por encima y entra en la casa. | Un segundo de esperanza y adiós. | sonido cartoon-boing.mp3; abuela gritando con las manos [imágenes 2026 · 8503_137] | 10 |

### 3-8 · intento 2 (VICTORIA)
Archivo: `3-8_intento2_VICTORIA.mp4`

| Min | Qué se ve | Por qué tiene gracia | Meme / sonido | Nota |
|---|---|---|---|---|
| 1:17–1:43 | Pone una Seta miedica dormida delante de un zombi: pasa por encima, no la toca y se come las plantas de detrás. | Tan mala que ni el zombi la quiere. | Drake (hotline bling) [imágenes 2026 · 8503_175] | 10 |
| 1:39–1:44 | Otra Seta miedica en la fila 6; esta sí se la come el del cono. | A este le gustan. | rage comic cara "me gusta" [imágenes 2026 · 8503_204] | 6 |
| 4:20–4:24 | Intenta poner un nenúfar en el césped: «Lily pads can only be planted in water». | Segundo aviso del juego; pareja perfecta con el del intento 1. | Goofy profesor [imágenes 2026 · 8503_271]; sonido wrong-answer.mp3 | 9 |
| 4:49–4:56 | Usa una Seta y un Girasol de cebo; el zombi muere mordiendo el Girasol, que sobrevive. | El girasol más valiente del vídeo. | señor mayor con gafas deal with it [pantalla verde 2026 · 8495_209] | 7 |
| 6:16–6:24 | Casi todo el tablero lleno de Hielaguisantes, hasta en los nenúfares. | Encontró una planta buena y puso todas. | rage comic "all the things" [imágenes 2026 · 8503_179] | 8 |
| 6:25–6:28 | FINAL WAVE y salen zombis del agua en medio de la piscina, ya encima de los nenúfares. | Susto real. | Tom Holland asustado [pantalla verde 2026 · 8495_169]; sonido dun-dun-duuuunnnn.mp3 | 7 |
| 6:33–6:40 | Un montón de zombis con flotador de pato apretados en el mismo trozo de piscina. | Atasco de patos un domingo en la piscina. | sonido quack-cartoon.mp3; tiburón con zapatillas [imágenes 2026 · 8503_214] | 10 |
| 6:43–6:59 | El último del cono avanza comiéndose Hielaguisantes congelado, a cámara lenta. | El villano más lento de la historia. | Peter Parker llorando (Spider-Man) [pack 2025 · 8496_116]; sonido calamardo-andando.mp3 | 7 |
| 6:58–7:03 | Le pone una última Seta miedica delante y ahí muere el zombi: la Seta sobrevive y gana la partida. | La peor planta acaba de heroína. | Goku Super Saiyan [imágenes 2026 · 8503_113] | 8 |
| 0:03–7:12 | El Trébol (100 soles) está en la barra en los dos intentos y no se planta ni una vez. | La ruleta se lo dio para nada. | gato payaso [imágenes 2026 · 8503_265] | 6 |

### 4-8 (VICTORIA, empiezan las trampas)
Archivo: `4-8_VICTORIA.mp4`

| Min | Qué se ve | Por qué tiene gracia | Meme / sonido | Nota |
|---|---|---|---|---|
| 0:09–0:35 | En el selector mete Repetidora y Nuez… y luego las QUITA (Repetidora 0:27, Nuez 0:34) y mete la Seta desesporadora. | Es la trampa grabada en directo: imagen real para «el girasol cambia lo que ha salido». | texto "Impostor" (Among Us) [imágenes 2026 · 8503_301]; Among Us: impostor mata a un tripulante [pantalla verde 2026 · 8495_003-009] | 10 |
| 1:24–1:34 | Niebla en casi toda la pantalla: no se ve nada hasta que un zombi sale de golpe de ella. | Juega a ciegas. | cara negra con ojos (susto) [pantalla verde 2026 · 8495_149]; sonido «Suspenso»* | 7 |
| 1:41–1:43 | Pone la Planterna y la niebla se abre de golpe. | Enciende la luz y se arrepiente. | cielo y destello de luz [Free Fire · 8502_065-066] | 7 |
| 3:42–3:57 | Un zombi con cono y flotador se come la Seta desesporadora de encima del nenúfar. | Merienda en la piscina. | sonido minecraft-eat.mp3 | 6 |
| 4:51–5:00 | Un zombi con saltador (pogo) cruza el jardín botando por encima de todo. | Pasa de todas las plantas. | sonido cartoon-boing.mp3; Sanic (Sonic mal dibujado) [imágenes 2026 · 8503_231] | 8 |
| 5:18–5:27 | Otro del saltador salta sobre las Humosetas, llega a la casa y lo barre el cortacésped de la fila 2 (5:27). | Todo el recorrido para que lo atropellen en la puerta. | Homer entrando por la puerta [pelis y series · 8501_105]; sonido «Bonk»* | 10 |
| 7:42–7:49 | Un zombi se come la Planterna: la niebla vuelve de golpe y tapa medio tablero; pone otra. | Alguien ha apagado la luz. | sonido «Off Roblox»; fantasma gritando* [pantalla verde 2026 · 8495_139] | 9 |
| 8:20–8:26 | Pierde otra Planterna y pone otra más. | Factura de la luz. | CJ de GTA "ah shit, here we go again" [videojuegos verde · 8494_007] | 6 |
| 8:52–8:57 | En la oleada final un zombi del saltador pasa botando por delante de la barra de plantas y la tapa. | Se cuela hasta en el menú. | chicos pensando (calculando) [imágenes 2026 · 8503_143]; sonido cartoon-boing.mp3 | 7 |
| 9:04–9:12 | Varios zombis de pato en fila y, justo entonces, se comen la Planterna y vuelve la niebla. | El peor momento posible para quedarse sin luz. | Kevin (Solo en casa) gritando [imágenes 2026 · 8503_146] | 9 |
| 0:46–9:22 | La Petacereza no se planta NUNCA en todo el nivel. | Hace trampas para cogerla y no la usa. | Fry sospechando [imágenes 2026 · 8503_278] | 8 |

### 5-8 · intento 1 (DERROTA)
Archivo: `5-8_intento1_DERROTA.mp4`

| Min | Qué se ve | Por qué tiene gracia | Meme / sonido | Nota |
|---|---|---|---|---|
| 2:34–4:51 | Coltapulta tras Coltapulta hasta llenar cinco columnas y pico (unas 30 en pantalla). | Confianza ciega en el repollo. | rage comic "all the things" [imágenes 2026 · 8503_179]; sonido bongo-run.mp3* | 9 |
| 4:52–5:06 | Aparece el primer Gargantuar y aplasta lo que pilla con el poste; la Apisonaflor le cae encima, pero no lo mata. | Se ríe del repollo. | Kevin (Solo en casa) gritando [imágenes 2026 · 8503_146]; sonido vine-boom.mp3* | 8 |
| 5:17–5:20 | Gasta el Jalapeño: toda la fila en llamas para un solo zombi pequeño. | Matar moscas a cañonazos. | Mercadona con explosión [imágenes 2026 · 8503_246]; sonido explosion-2.mp3* | 10 |
| 5:40–5:43 | Una Apisonaflor entera para otro zombi pequeño. | Segundo abuso contra el mismo enano. | Los Simpson "¡déjalo, ya está muerto!" [imágenes 2026 · 8503_073] | 8 |
| 5:25–6:05 | El Gargantuar aplasta toda la fila 2 con calma hasta que el Jalapeño lo deja en carbón (6:04). | Por fin algo sale bien. | Thanos chasqueando los dedos [pantalla verde 2026 · 8495_210] | 8 |
| 7:02–7:35 | Pone una Apisonaflor DETRÁS del Gargantuar, que ya ha pasado: se queda medio minuto quieta mirando. | La planta de brazos cruzados. | chico de reojo [imágenes 2026 · 8503_272]; sonido «Grillos»* | 10 |
| 7:10–7:15 | El Jalapeño quema a los pequeños y el Gargantuar sigue andando en medio del fuego. | Como quien pasa por una barbacoa. | "I'm fine" en la oscuridad [imágenes 2026 · 8503_321] | 9 |
| 7:32–7:40 | Pone otra Apisonaflor a la espalda del Gargantuar cuando ya sale del tejado hacia la casa. | Llega tarde a su propia derrota. | dos chicas tapándose la boca sorprendidas [pantalla verde 2026 · 8495_157]; foto antigua "carajo" [imágenes 2026 · 8503_020] | 10 |

### 5-8 · intento 2 (DERROTA)
Archivo: `5-8_intento2_DERROTA.mp4`

| Min | Qué se ve | Por qué tiene gracia | Meme / sonido | Nota |
|---|---|---|---|---|
| 2:58–3:01 | Jalapeño a un grupo: el Gargantuar y varios más quedan en carbón. | Esta vez sí aprovecha el picante. | explosión grande [pantalla verde 2026 · 8495_069] | 7 |
| 3:12–3:16 | Le pone una maceta vacía delante al Gargantuar como defensa. | Contra un gigante, una maceta. | Squirtle con gafas [imágenes 2026 · 8503_239]; sonido coconut-sfx.mp3 | 8 |
| 4:59–5:07 | El Gargantuar llega a la primera columna y la Apisonaflor lo mata ahí mismo. | Salvada por los pelos (y ensayo de la final). | Robert Downey Jr con la mano en el pecho [imágenes 2026 · 8503_049] | 9 |
| 5:34–5:38 | Jalapeño con la pantalla llena: Gargantuar y varios zombis carbonizados a la vez. | Parece la remontada… y no lo es. | sonido explosion.mp3*; PERFECT K.O. [videojuegos verde · 8494_026] | 9 |
| 6:07–6:17 | Después de sobrevivir a varios gigantes, pierde porque entra andando un zombi normal, sin cono ni nada, con el Gargantuar aún lejos. | El más tonto del grupo gana la partida. | rata de dibujos riendo [imágenes 2026 · 8503_181]; sonido «Música Titanic fail flauta»* | 10 |

### 5-8 · intento 3 (VICTORIA)
Archivo: `5-8_intento3_VICTORIA.mp4`

| Min | Qué se ve | Por qué tiene gracia | Meme / sonido | Nota |
|---|---|---|---|---|
| 0:11–0:33 | Empieza con 15 macetas vacías colocadas y ni una planta. | Parece un vivero en rebajas. | sonido its-raining-tacos-song.mp3; Mr. Bean esperando en el campo [imágenes 2026 · 8503_106] | 7 |
| 5:42–5:49 | Jalapeño: caen el Gargantuar, el zombi pequeño que había lanzado y otro del cono, todos en carbón. | Tres por uno. | explosión de coche [pantalla verde 2026 · 8495_165] | 8 |
| 7:25–7:33 | Jalapeño, Gargantuar en carbón y el juego le da el logro «Penny Pincher Earned!» por encima del incendio. | Premio por tacaño mientras arde el tejado. | logro desbloqueado (Xbox)* [videojuegos verde · 8494_021]; sonido «Nice!»* | 8 |
| 7:42–7:45 | La Apisonaflor salta y aplasta a los dos que estaban comiéndose una maceta. | Dos pájaros de un tiro. | sonido «Golpe #2»; K.O.! de Street Fighter [videojuegos verde · 8494_023] | 7 |
| 8:05–8:13 | FINAL WAVE: bajan zombis colgados de cables desde el cielo y salen los Gargantuares por la derecha. | Llueven zombis. | misil volando en el cielo [pantalla verde 2026 · 8495_145]; sonido «Dark Souls jefe final»* | 9 |
| 8:13–8:31 | Dos Gargantuares avanzan juntos, uno por arriba y otro por abajo, con el resto detrás. | Imposible decidir a cuál mirar. | FINAL ROUND [videojuegos verde · 8494_024]; sonido «Latidos»* | 9 |
| 8:32–8:36 | Gasta el Jalapeño entre los dos gigantes y solo quema a un zombi normal. | El peor Jalapeño posible, en la final. | Picard facepalm [imágenes 2026 · 8503_224] | 9 |
| 8:50–8:54 | La Apisonaflor le cae encima al último Gargantuar… y sigue andando. | Adiós al plan A. | abuela gritando con las manos [imágenes 2026 · 8503_137] | 9 |
| 9:07–9:22 | El Gargantuar aplasta las últimas plantas de la fila 5 y llega a la primera columna, asomado al borde del tejado, junto a la chimenea. | El clímax del vídeo. No hay nada más entre él y la casa. | sonido «Latidos»*; bandas negras de cine [pantalla verde 2026 · 8495_033] | 10 |
| 9:20–9:30 | Apisonaflor en la última casilla, salta, lo aplasta y el saco de la victoria sale encima del gigante mientras cae. | Muere literalmente en la puerta. | MISSION PASSED respect+ de GTA [pantalla verde 2026 · 8495_095]; sonido «Misión completa GTA»* | 10 |

**Mis favoritos (nota 10):** bailones del 2-8, Jalapeño del 2-8, delfín que entra en el 3-8, zombi que ignora la Seta en el 3-8, atasco de patos del 3-8, cambio de plantas en el selector del 4-8, saltador atropellado en el 4-8, Jalapeño para un enano, Apisonaflor quieta detrás del Gargantuar y el final del 5-8.

**Chiste que se repite solo:** la Seta congelada puesta de día y dormida. Sale 3 veces en la derrota del 1-8 y 3 en la victoria.

## 7. Capturas para la miniatura

Fotogramas originales sin comprimir, 1920x864, sin tocar. Van aparte (no se suben a GitHub).

1. `1_gargantuar_en_la_puerta.png` · 5-8 intento 3, 9:22,3 · el Gargantuar en su punto más cercano a la casa, con la Apisonaflor a punto de saltar
2. `2_tres_gargantuares.png` · 5-8 intento 1, 7:34,2 · tres Gargantuares: uno ya sale del tejado y la Apisonaflor mira de brazos cruzados
3. `3_jalapeno_gargantuar.png` · 5-8 intento 3, 7:27,2 · Gargantuar carbonizado y la fila en llamas
4. `4_horda_2-8.png` · 2-8, 4:29,7 · muralla de zombis y pantalla llena de estrellas
5. `5_zombi_bailon.png` · 2-8, 3:10,9 · el zombi bailón bajo el foco

## 8. Memes, músicas y efectos

Comprobado: Drive tiene los mismos 11 archivos de memes, 1 pack de efectos y 6 músicas que en el catálogo del primer vídeo. De ahí salen 920 clips. La lista entera, uno por uno y con los usados marcados, está en `lista_memes.md`. Aquí van las músicas, todos los efectos y los memes que más pegan. (*) = ya salió en el primer vídeo.

**Paquetes de memes**

| Paquete | Tipo | Clips útiles | Para qué |
|---|---|---|---|
| PACK de MEMES en PANTALLA VERDE 2026 | vídeo con fondo verde | 174 | encima del gameplay: reacciones, explosiones, dinero |
| Green Screen Collection from Videogames | vídeo con fondo verde | 25 | YOU DIED, WASTED, FIGHT!, K.O., GAME OVER |
| PACK de MEMES IMÁGENES 2026 | imagen fija | 326 | reacciones rápidas de menos de 1 segundo |
| NUEVO PACK 2025 | vídeo | 80 | reacciones largas |
| MEMES de PELÍCULAS y SERIES 2023 | vídeo | 191 | pantalla completa (riesgo de copyright alto) |
| PACK de FREE FIRE | vídeo | 64 | mezcla de reacciones |
| Plantillas de MEMES | vídeo | 56 | dibujos y pelis |
| Reloj, bola de paja y 2 vídeos de errores de Windows | vídeo | 4 | esperas y fallos |

**Memes que más pegan con este vídeo**

| Meme | Tipo | Dura | Para qué |
|---|---|---|---|
| FIGHT! de Street Fighter (8494_022) | vídeo verde | 2.6 s | combate, inicio |
| Picard facepalm (8503_224) | imagen | fija | decepcion, verguenza |
| gato "perdón me dormí" (8503_311) | imagen | fija | sueño |
| FINAL ROUND (8494_024) | vídeo verde | 1.4 s | suspense, combate |
| chico "sufre por el argumento" (8503_328) | imagen | fija | exagerar el drama |
| CJ de GTA "ah shit, here we go again" (8494_007) | vídeo verde | 2.7 s | otra vez, decepcion, risa |
| Fry entrecerrando los ojos (8503_163) | imagen | fija | sospecha |
| Willy Wonka "jajaja pobre diablo" (8503_251) | imagen | fija | troll, risa |
| Nicolas Cage "a no mames" (8503_042) | imagen | fija | sorpresa |
| Winnie the Pooh "awantaaa" (8503_298) | imagen | fija | espera |
| YOU DIED de Dark Souls (8494_020) | vídeo verde | 4.5 s | fail, muerte |
| ataúd bailando (coffin dance) (8495_136-137) | vídeo verde | 3.2 s | muerte, fail, risa |
| gran explosión en el suelo (8495_146) | vídeo verde | 1.1 s | explosion, impacto |
| abuelo llorando con emoji (8503_144) | imagen | fija | tristeza, risa |
| Pikachu sorprendido (8503_253) | imagen | fija | sorpresa |
| Homer desapareciendo en el seto (8501_126) | vídeo | 3.4 s | verguenza, huida |
| Fry sospechando (8503_278) | imagen | fija | sospecha |
| Among Us: impostor mata a un tripulante (8495_003-009) | vídeo verde | 10.0 s | traicion, risa, sorpresa |
| "I'm fine" en la oscuridad (8503_321) | imagen | fija | tristeza |
| Bob Esponja con ojos llorosos (8503_170) | imagen | fija | tristeza, emocion |
| Mr. Bean esperando en el campo (8503_106) | imagen | fija | espera |
| gato payaso (8503_265) | imagen | fija | risa |
| oso polar bailando (8495_163) | vídeo verde | 1.5 s | risa |
| mano diciendo adiós (8495_133) | vídeo verde | 1.0 s | adios, cierre |
| estrellitas blancas (8495_068) | vídeo verde | 1.7 s | brillo |
| baile de Fortnite (8494_009) | vídeo verde | 7.8 s | celebracion, risa |
| Kevin (Solo en casa) gritando (8503_146) | imagen | fija | sorpresa, miedo |
| lanzallamas de fuego (8495_080) | vídeo verde | 2.8 s | fuego, accion |
| chico con cascos "gg ez" (8503_093) | imagen | fija | victoria, troll |
| Monstruo de las galletas apuntando (8503_021) | imagen | fija | amenaza, risa |
| pato blanco (8495_172) | vídeo verde | 1.5 s | risa |
| gato Pop Cat abriendo la boca (8495_084-085) | vídeo verde | 4.9 s | risa, sorpresa |
| Ronaldinho "sale fútbol" (8503_317) | imagen | fija | premio inesperado |
| Peter Griffin nerd (8503_022) | imagen | fija | corrección de listillo |
| Yamcha muerto en el cráter (Dragon Ball) (8503_108) | imagen | fija | muerte, fail |
| calvo en el desierto (8503_336) | imagen | fija | estar solo |
| abuela gritando con las manos (8503_137) | imagen | fija | sorpresa, miedo |
| Drake (hotline bling) (8503_175) | imagen | fija | rechazo |
| rage comic cara "me gusta" (8503_204) | imagen | fija | aprobación rara |
| Goofy profesor (8503_271) | imagen | fija | explicar algo obvio |
| señor mayor con gafas deal with it (8495_209) | vídeo verde | 1.6 s | cool |
| rage comic "all the things" (8503_179) | imagen | fija | entusiasmo |
| Tom Holland asustado (8495_169) | vídeo | 0.9 s | miedo, sorpresa |
| tiburón con zapatillas (8503_214) | imagen | fija | risa |
| Peter Parker llorando (Spider-Man) (8496_116) | vídeo | 9.0 s | tristeza, drama |
| Goku Super Saiyan (8503_113) | imagen | fija | poder |
| texto "Impostor" (Among Us) (8503_301) | imagen | fija | traicion |
| cara negra con ojos (susto) (8495_149) | vídeo verde | 1.0 s | miedo, susto |
| cielo y destello de luz (8502_065-066) | vídeo | 4.4 s | revelacion, transicion |
| Sanic (Sonic mal dibujado) (8503_231) | imagen | fija | velocidad, risa |
| Homer entrando por la puerta (8501_105) | vídeo | 8.2 s | llegar a la casa |
| fantasma gritando* (8495_139) | vídeo verde | 1.2 s | miedo, susto |
| chicos pensando (calculando) (8503_143) | imagen | fija | pensar |
| Mercadona con explosión (8503_246) | imagen | fija | exagerar una explosión |
| Los Simpson "¡déjalo, ya está muerto!" (8503_073) | imagen | fija | muerte, fail, risa |
| Thanos chasqueando los dedos (8495_210) | vídeo verde | 4.5 s | poder, fin |
| chico de reojo (8503_272) | imagen | fija | sospecha |
| dos chicas tapándose la boca sorprendidas (8495_157) | vídeo verde | 2.3 s | sorpresa, drama |
| foto antigua "carajo" (8503_020) | imagen | fija | enfado |
| explosión grande (8495_069) | vídeo verde | 1.8 s | explosion, impacto |
| Squirtle con gafas (8503_239) | imagen | fija | cool |
| Robert Downey Jr con la mano en el pecho (8503_049) | imagen | fija | emocion, orgullo |
| PERFECT K.O. (8494_026) | vídeo verde | 0.5 s | victoria |
| rata de dibujos riendo (8503_181) | imagen | fija | risa |
| explosión de coche (8495_165) | vídeo verde | 1.8 s | explosion |
| logro desbloqueado (Xbox)* (8494_021) | vídeo verde | 4.7 s | victoria, logro |
| K.O.! de Street Fighter (8494_023) | vídeo verde | 4.4 s | fail, victoria, combate |
| misil volando en el cielo (8495_145) | vídeo | 1.9 s | explosion, guerra |
| bandas negras de cine (8495_033) | vídeo verde | 2.0 s | drama, suspense |
| MISSION PASSED respect+ de GTA (8495_095) | vídeo verde | 4.4 s | victoria, exito |
| pantalla "You died" de Minecraft (8494_002) | vídeo verde | 5.4 s | fail, muerte |
| barra LOADING (8 bits)* (8494_005) | vídeo verde | 3.8 s | carga, espera |
| GAME OVER que cambia de color sobre fondo negro (8494_016) | vídeo | 4.1 s | fail, game over |
| WASTED de GTA con viñeta (8494_018-019) | vídeo verde | 7.7 s | fail, muerte |
| cuenta atrás de Mario Kart (3, 2, 1, GO!) (8494_m01100) | vídeo verde | 5.6 s | inicio, suspense, cuenta atras |
| transición de encuentro Pokémon (barras negras) (8494_m01200) | vídeo verde | 6.0 s | sorpresa, combate, transicion |
| líneas de velocidad anime (zoom dramático) (8495_020-022) | vídeo verde | 3.2 s | drama, sorpresa, impacto |
| WASTED de GTA (8495_094) | vídeo verde | 1.2 s | fail, muerte |
| La Roca levantando la ceja (8495_115) | vídeo verde | 3.5 s | sospecha, sorpresa |
| manos de zombi saliendo (8495_130) | vídeo verde | 2.5 s | zombi, miedo |
| niña de dibujos asustada con una tablet (Pixar style) (8495_150-156) | vídeo | 5.3 s | miedo, sorpresa, virus |
| emoji llorando de risa (8495_184) | vídeo verde | 2.0 s | risa |
| MISSION PASSED respect+ (GTA, verde) (8502_059) | vídeo verde | 6.5 s | victoria, exito |
| lanzaguisantes fumando un puro (PvZ) (8503_010) | imagen | fija | cool, pvz, troll |
| niña del incendio (disaster girl) (8503_174) | imagen | fija | caos, troll |
| Baby Yoda bebiendo (8503_190) | imagen | fija | calma |
| reloj de pared con agujas girando (pantalla verde)* (8493_m00000) | vídeo verde | 5.6 s | espera, tiempo, aburrimiento |
| bola de paja rodando en el desierto de Minecraft (vertical)* (8492_m00000) | vídeo | 7.7 s | espera, aburrimiento, soledad |

**Músicas** (las 6 salieron ya en el primer vídeo)

| Música | Dura | Carácter | Para qué |
|---|---|---|---|
| lost-woods-zelda* | 1:17 | tranquila, misteriosa | niebla del 4-8 |
| mii-channel-light-music-remix* | 2:35 | animada | presentación y primeros giros de ruleta |
| nintendo-dsi-shop-theme* | 2:10 | tranquila | elegir plantas |
| shop-miitomo* | 2:24 | tranquila | explicaciones |
| spongebob-song* | 2:03 | animada (casi muda desde 1:50) | piscina y patos |
| wii-party-soundtrack-3* | 1:48 | con ritmo | giros de ruleta y caos |

Falta una música de **tensión** para la final: ninguna de las 6 lo es. En efectos sí hay «Suspenso #6» (21,8 s) y «Dark Souls jefe final» (7,1 s).

**Efectos del pack «100+ Efectos de Sonido» (79)**

- alerta: Sonido alerta* (1.9 s)
- amenaza: FBI open up (1.9 s)
- arma: Recargar (1.1 s), Escopeta recargando (0.9 s), Cuchillo (0.2 s)
- celebracion: Yeeeeih! (3.6 s), Corneta de aire* (1.6 s), Ovación* (5.4 s)
- censura: Censura (0.1 s)
- chiste: Badum tssss* (2.3 s)
- click: Click* (1.4 s)
- comer: Ñam Yoshi (0.2 s), Mordisco (0.4 s)
- corte: We'll be right back (2.6 s), Scratch #2* (0.7 s)
- decepcion: Bruh* (0.5 s)
- desaparecer: Desaparecer* (1.7 s)
- dinero: Moneda Mario Bros* (1.0 s)
- disparo: Escopetazo* (2.0 s)
- drama: Drama* (3.8 s), Dark Souls jefe final* (7.1 s), Música dramática* (3.6 s)
- epico: Ultra instinto (3.6 s)
- error: Error Windows (3.5 s), Incorrecto* (1.1 s)
- exito: Nice!* (2.2 s)
- explosion: Explosión (2.5 s), Explosión #2 (4.9 s)
- fail: Fail* (4.2 s), Detenido GTA (6.7 s), Música Titanic fail flauta* (7.0 s)
- final: Música final feliz* (6.6 s)
- golpe: Cachetada (0.9 s), Hueso roto (1.1 s), Bonk* (0.4 s), Golpe* (1.0 s), Golpe #2 (1.7 s), Bong* (2.0 s)
- grito: Wuaaah! (4.1 s), Grito de cabra (1.9 s), Grito meme (4.4 s), Aaaaaugh! (2.2 s)
- huida: Why are you running?* (5.0 s)
- idea: Ding* (1.2 s)
- llamada: Marcación de teléfono (3.0 s), Teléfono descolgado (2.7 s), Llamada (2.0 s)
- miedo: Latidos* (6.4 s)
- misterio: Piano dross (1.6 s)
- muerte: Off Roblox (0.8 s)
- notificacion: Discord #1 (0.9 s), Discord #2 (1.1 s)
- pop: Pop* (0.1 s)
- rebobinar: Rebobinar* (1.4 s)
- resbalon: Slip (0.3 s)
- risa: Cuack* (0.8 s), Pedo reverb (1.4 s), Burgir (0.7 s), Ballon boy (2.7 s), Diarrea explosiva (1.6 s), Eructo (1.3 s), Doit chino (1.8 s), Risa india Mutahar* (1.5 s), Risa Ibai (5.0 s), Squeaky* (1.0 s), Risa de rana (2.8 s), Gnomo (2.0 s)
- salto: Salto Mario Bros* (0.6 s)
- silencio: Grillos* (3.3 s)
- sorpresa: John Cena tema (3.2 s)
- suspense: Redoble* (4.5 s), Suspenso* (6.8 s), Suspenso #6* (21.8 s)
- ternura: Awww* (1.2 s)
- transicion: Deslizar (0.7 s), Swoosh (0.6 s), Swoosh #5 (5.3 s)
- troll: Are you winning son? (1.9 s)
- victoria: Misión completa GTA* (7.5 s)

**Efectos sueltos (60)**, carpeta `pvz/recursos/efectos-sonido` (el primer vídeo usó algunos)

- golpe o impacto: coconut-sfx (0.5 s), minecraft-hit (1.1 s), slap-hard (1.4 s), thud* (0.4 s), vine-boom* (1.5 s)
- explosión o disparo: explosion-2* (3.5 s), explosion-minecraft* (2.6 s), explosion* (3.2 s), flash-bang-meme (6.0 s), gunshoot-meme (3.7 s), pistol-shoot-sfx (1.9 s), Piuww (0.5 s), reload-gun-sound* (1.3 s), thunder (12.9 s)
- fallo o susto: aaaaauuuuhhh (9.9 s), awkward (1.5 s), bobesponja-fail (3.4 s), bruh (0.9 s), dun-dun-duuuunnnn (5.1 s), FAHHHHH (2.0 s), oh-my-gooood (1.7 s), roblox-dead-ohhh (1.0 s), what-the-hell-meme (7.7 s), windows-xp-critical-error* (0.9 s), wrong-answer (1.1 s)
- risa: calamardo-andando (3.5 s), cartoon-boing (1.6 s), death-note-fortnite (1.0 s), michaeljackson-heee (1.5 s), minecraft-eat (1.7 s), pedo (0.4 s), quack-cartoon (0.2 s), siuuuu-cr7 (1.6 s), weeeeee (2.3 s)
- transición o movimiento: bongo-run* (1.7 s), funny-whoosh-sfx (0.6 s), mario-jump-sound (0.6 s), slip-sfx (0.2 s), spin-sfx (9.6 s), transition-sfx (3.8 s), transition* (2.1 s), whoosh-sfx-2 (0.7 s), whoosh-wind-sfx (0.7 s), whoosh* (1.0 s)
- premio o aviso: anime-pop-sfx (1.5 s), anime-wowwwwww* (4.2 s), ddlc-select-sfx (0.5 s), iphone-notificacion* (4.7 s), minecraft-drop-sfx (2.9 s), minecraft-xp (3.8 s), money-sound-effect* (3.1 s), pop-sfx (0.3 s), respect-gta (10.1 s), roblox-sfx (1.2 s)
- canción corta: alpha-wolf-song (10.7 s), its-raining-tacos-song (9.6 s), love-meeee-song (10.9 s)
- rótulo o cámara: a-few-moments-later (2.0 s), camera-shutter-sfx (0.9 s), flash-camera-sfx (1.8 s)

## 9. Lo que necesito que me confirmes

1. Las plantas del 3-8 que salieron en la ruleta.
2. Si en el 1-8, 2-8, 3-8 y 4-8 quieres decir que esas plantas salieron aunque no se usaran.
3. Si el 4-8 sin grabar se cuenta o se ignora.

## 10. Segunda ronda de correcciones del vídeo entero

- **Causa de los tirones:** el montaje, no las grabaciones. Los originales de Drive van fluidos en los tramos señalados. El montaje ralentizaba los clips (hasta x0,16) para cuadrarlos con las palabras y repetía fotogramas; en 6:52, además, el momento elegido era casi quieto. Ahora ningún clip baja de velocidad normal y siempre se leen 30 imágenes distintas por segundo. Única excepción, a propósito: la jugada final.
- **Comprobadores:** `scripts/tirones.py` (fotogramas repetidos), `scripts/nivel.py` (música y efectos respecto a la voz, silencios) y `scripts/taco.py` (qué parte de cada palabrota queda tapada).
- **Música:** unos 13 dB por debajo de la voz al hablar y unos 11 en los huecos. Silencio solo en el apagón y en la jugada final.

## 11. Frase nueva de la Planterna (4-8)

- `scripts/mete_planterna.py` inserta el audio `planterna` en la voz del bloque 4, entre «que es gratis» y «Ya está», a la misma sonoridad. El bloque 4 dura 4,66 s más.
- Zoom a la barra de arriba con el catálogo oscurecido, X roja en Repetidora y Nuez, y flecha en Seta desesporadora y Planterna. Ninguna otra carta señalada.

## 12. Versión final

- X roja sobre las cartas de relleno en todos los niveles: tabla `RELLENO` y función `tacha` en `scripts/base_ruleta.py`. Va dibujada en la imagen de la partida, así que sigue a la barra en los zooms.
- Revisadas las nueve grabaciones enteras: ninguna carta de relleno llega a plantarse (la maceta del 3-8, intento 1, y la Seta miedica del 4-8 solo se marcan y se sueltan).
- `scripts/final.sh` saca el vídeo final: 1920x1080, 30 fps, H.264 CRF 20,8 (el envío admite 400 MB; con menos CRF sale más grande), AAC 320k.
