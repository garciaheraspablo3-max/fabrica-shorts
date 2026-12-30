"""Bloque 2 (escenas 11-22): el 1-8, intento 2, y el 2-8."""
from base_ruleta import *

def monta():
    v = Voz('b2', pre={12: .15, 17: .15, 19: .15, 21: .2}, post={11: .5, 12: .75, 13: .4, 14: .45, 15: .4, 16: .7, 17: .6, 18: 1.1, 19: .5, 20: .6, 21: 1.1, 22: .9},
            extra={(11, 3): .25, (12, 3): .45, (13, 2): .3, (16, 5): .35, (17, 1): .1, (17, 2): .35, (19, 2): .15, (19, 3): 2.0, (21, 2): .15, (21, 3): .1, (21, 4): .45})
    C, S, MU, A, s, juego, g, rot, poses, tirada = kit()

    # 11 --- ruleta corta: cinco plantas
    a, b = v(11), v.fin(11); c = v(11, 2) - .1
    A(a, b, Fija(fondo('dia')), quieto(), z=0, nombre='fondo'); C.append(flash(a)); s(a, 'transition-sfx', -24)
    O = ['Cactus', 'Petacereza', 'Trébol', 'Patatapum', 'Humoseta', 'Melonpulta', 'Seta congelada', 'Nuez', 'Hielaguisantes', 'Repetidora', 'Seta hipnótica', 'Seta miedica']
    A(a, c, Ruleta(a, [(v(11, 1), c, None, 2)], 760, orden=O, ini='Humoseta'), quieto(1480, 495), z=10, nombre='ruleta'); A(a, c, flecha(110), quieto(1480, 109), z=12, nombre='flecha')
    poses([(a, 'facepalm'), (v(11, 1), 'piensa_a')], c)
    rot(v(11, 1, 5) - .3, c, '5\nPLANTAS', 800, 470, 110)
    s(c, 'whoosh', -24)
    h, p = v(11, 3, 3), v(11, 3, 5)
    tirada(c, b, O, 'Humoseta', [('Hielaguisantes', h, v(11, 3) - .25, 2), ('Patatapum', p, h + .15, 1)], juntas=[(n, v(11, 2) + .12 * i) for i, n in enumerate(('Cactus', 'Melonpulta', 'Seta congelada'))])
    for i in range(3): s(v(11, 2) + .12 * i, 51, -21)
    g(v(11, 4), b, 'piensa_b', x=1390, y=850, alto=640)

    # 12 --- la patata que no sale
    a, b = v(12), v.fin(12); x = v(12, 3) - .02; Z = (1.6, 640, 337)
    juego('1b', [(a, 98.2), (v(12, 1), 100.4), (v(12, 2), 104.3), (x, 109.02), (v(12, 4) - .05, 110.35), (b, 112.4)], [(a, L), (v(12, 1), L), (v(12, 2), Z), (v(12, 4), Z), (b, L)], ex=sacude(x + .05, 34))
    s(v(12, 2), 32, -20, 0, x - v(12, 2) - .12); s(x, 'explosion-2', -12)
    g(v(12, 2) + .2, x - .1, 'susto', tiembla=5); g(v(12, 4), b, 'risa', snd=False)

    # 13 --- siestas 3 y 4
    a, b = v(13), v.fin(13); c = v(13, 2) - .08
    juego('1b', [(a, 157.2), (c, 160.8)], [(a, L)]); juego('1b', [(c, 225.2), (b, 229.5)], [(c, L)]); s(c, 'whoosh', -24)
    rot(v(13, 0, 4), c - .02, 'SIESTAS: 3', 250, 340, 66, (150, 220, 255), snd='minecraft-xp', fondo_=(20, 30, 60, 225))
    rot(v(13, 3), b, 'SIESTAS: 4', 250, 340, 66, (150, 220, 255), snd='minecraft-xp', fondo_=(20, 30, 60, 225))
    s(v(13) + .5, 51, -20); s(c + .4, 51, -20); s(v(13, 3) + .8, 34, -18)
    g(v(13, 4), b, 'facepalm')

    # 14 --- 300 soles sin gastar
    a, b = v(14), v.fin(14)
    juego('1b', [(a, 265.4), (b, 274.3)], [(a, L)])
    A(v(14, 0, 5), v(14, 1), M.recuadro(130, 60, (255, 225, 40), 9), pop(573, 128), z=45, nombre='recuadro'); s(v(14, 0, 5), 'money-sound-effect', -22, 0, 1.2)
    A(v(14, 1, 6), v(14, 2), M.recuadro(108, 146, (255, 225, 40), 9), pop(BAR_X[3] * 1.25, 78), z=45, nombre='recuadro'); s(v(14, 1, 6), 'pop-sfx', -21)
    A.negro(v(14, 2), 1.2, F3 / 'mem/8503_278.png', 76, -15)
    g(v(14, 4), b, 'facepalm'); s(v(14, 4, 3), 71, -20, 0, 1.5)

    # 15 --- quita un girasol
    a, b = v(15), v.fin(15); Z = (1.7, 640, 318)
    juego('1b', [(a, 298.0), (v(15, 0, 2), 298.9), (v(15, 0, 4), 299.8), (v(15, 1) - .1, 301.0), (b, 304.4)], [(a, L), (v(15, 0, 2), Z), (v(15, 1), Z), (v(15, 2), L)])
    s(v(15, 0, 3), 73, -20); s(v(15, 0, 7), 51, -20)
    A(v(15, 1) + .05, b, M.Video(F3 / 'mem/among.mov', .1, 3.6, (690, 400), crop='455:264:280:225', alfa=True, ajuste='estirar'), pop(1500, 480), z=45, nombre='meme', efecto=en_caja()); s(v(15, 1) + .05, F3 / 'mem/among.wav', -17, 0, b - v(15, 1))

    # 16 --- el ultimo que no se muere
    a, b = v(16), v.fin(16); m = v(16, 5) - .12
    juego('1b', [(a, 304.4), (v(16, 1), 306.5), (v(16, 2, 3), 309.0), (v(16, 2, 5), 310.2), (v(16, 2, 6), 312.8), (v(16, 3), 315.2), (v(16, 4), 319.0), (m, 323.7), (v(16, 6), 325.2), (b, 329.8)],
          [(a, L), (v(16, 6), L), (v(16, 6) + .5, (1.6, 640, 337))])
    rot(v(16, 0, 1), v(16, 1) + .3, 'QUEDA 1', 250, 300, 92, (255, 60, 50))
    for t in (v(16, 2, 3), v(16, 2, 5), v(16, 2, 7)): s(t, 51, -21)
    g(v(16, 3), v(16, 5) - .05, 'enfado', tiembla=4); s(m, 'thud', -18); s(v(16, 5), 29, -21)
    A.negro(v.fin(16, 6) - .7, b - v.fin(16, 6) + .7, F3 / 'mem/8503_170.png', 14, -14)
    for t in (v(16, 2, 3) + .4, v(16, 3), v(16, 3) + .7, v(16, 4) + .3): s(t, 34, -20)

    # 17 --- 2-8: ruleta corta
    a, b = v(17), v.fin(17); c = v(17, 2) - .5
    A(a, b, Fija(fondo('noche', .9)), quieto(), z=0, nombre='fondo'); s(a, 'transition-sfx', -24)
    O = ['Lanzaguisantes', 'Petacereza', 'Tripitidora', 'Melonpulta', 'Fruta estrella', 'Hielaguisantes', 'Seta desesporadora', 'Nuez', 'Jalapeño', 'Repetidora', 'Cactus', 'Seta miedica']
    A(a, c, Ruleta(a, [], 760, orden=O, ini='Nuez'), quieto(1480, 495), z=10, nombre='ruleta'); A(a, c, flecha(110), quieto(1480, 109), z=12, nombre='flecha')
    poses([(a, 'saluda'), (v(17, 1), 'pulgares')], c); rot(a, c - .02, '2-8', 800, 470, 230, snd='vine-boom')
    k = [v(17, 2, 2), v(17, 2, 4), v(17, 2, 6), v(17, 2, 7), v(17, 3, 1)]
    tirada(c, b, O, 'Nuez', [(n, t, (c + .05 if i == 0 else k[i - 1] + .12), 2 if i == 0 else 1) for i, (n, t) in enumerate(zip(('Fruta estrella', 'Seta desesporadora', 'Lanzaguisantes', 'Jalapeño', 'Tripitidora'), k))])

    # 18 --- 25 soles
    a, b = v(18), v.fin(18)
    juego('2', [(a, 33.0), (b, 41.0)], [(a, L)])
    A(v(18, 0, 3), v(18, 1), M.recuadro(130, 60, (255, 225, 40), 9), pop(573, 128), z=45, nombre='recuadro'); s(v(18, 0, 3), 44, -21)
    g(v(18, 1) + .1, v.fin(18, 1) - .3, 'encoge'); A.negro(v.fin(18, 1) - .3, b - v.fin(18, 1) + .3, F3 / 'mem/8503_106.png', 26, -14)

    # 19 --- el bailon
    a, b = v(19), v.fin(19); t = v(19, 2) - .12
    juego('2', [(a, 180.5), (t, 186.75), (v(19, 3), 191.5), (b, 197.5)], [(a, L), (t, L), (t + .5, (1.55, 1020, 348)), (v(19, 4), (1.55, 1020, 348)), (v(19, 4) + .5, L)])
    s(t, 'michaeljackson-heee', -13); s(v(19, 3), 66, -21)
    g(v(19, 4), b, 'enfado', x=235)

    # 20 --- estrellas
    a, b = v(20), v.fin(20)
    juego('2', [(a, 218.5), (b, 229.0)], [(a, (1.6, 700, 337)), (v(20, 1), L)])
    for i in range(5): s(a + .35 + .45 * i, 51 if i % 2 else 29, -22)
    g(v(20, 1), b, 'pulgares')

    # 21 --- ultima oleada y el Jalapeno
    a, b = v(21), v.fin(21); f = v(21, 4) - .05
    juego('2', [(a, 257.6), (v(21, 0, 1), 259.0), (v(21, 1), 261.6), (v(21, 2), 264.2), (v(21, 3), 266.6), (v(21, 3, 5), 268.95), (f, 270.05), (b, 273.2)], [(a, L)], ex=sacude(f, 40, .6))
    A.real('2', 258.65, 1.2, -13); s(v(21, 1), 'dun-dun-duuuunnnn', -17, 0, .85)
    A.negro(v(21, 2), 1.02, F3 / 'mem/8503_146.png', 1, -13)
    A(v(21, 3, 5) - .02, f - .02, M.recuadro(108, 146, (255, 60, 40), 9), pop(BAR_X[4] * 1.25, 78), z=45, nombre='recuadro')
    s(v(21, 3, 5), 51, -18); s(f, 'explosion-2', -11); C.append(flash(f, .25))

    # 22 --- ganado
    a, b = v(22), v.fin(22)
    juego('2', [(a, 279.2), (v(22, 1), 281.0), (b, 284.4)], [(a, L)])
    s(a + .05, 27, -16, 0, 2.2); g(a + .1, b, 'pulgares')
    hee = v(19, 2) - .12
    A.pista([(0, 'mii', 100, 0), (v(12), 'tenso', 0, 1), (v(12, 4) - .15, 'wii', 10, 0), (v(13), 'bob', 40, 0), (v(14), 'miitomo', 34, 0), (v(16), 'wii', 30, 0), (v(16, 6), 'miitomo', 60, 0), (v(17), 'mii', 45, 0), (v(18), 'dsi', 40, 0), (v(19), 'wii', 55, 0), (hee, 'its-raining-tacos-song', 0, 1), (v(20), 'dsi', 60, 0), (v(21) - .1, 'tenso', 4, 2), (v(22), 69, 0, 3)], v.dur)
    C.extend(subtitulos(v, {13: (960, 205), (21, 3): (960, 990)}))
    return v, C, S, MU
