"""Bloque 3 (escenas 23-34): el 3-8, los dos intentos."""
from base_ruleta import *

def monta():
    v = Voz('b3', pre={24: .15, 28: .15, 30: .15}, post={23: .5, 24: .5, 25: .6, 26: .45, 27: .5, 28: .7, 29: 2.05, 30: .8, 31: .5, 32: .5, 33: 1.7, 34: 1.0},
            extra={(23, 1): .15, (23, 2): .45, (25, 1): .35, (28, 3): .25, (28, 4): .35, (31, 2): .15, (33, 2): .2, (34, 5): .8})
    C, S, MU, A, s, juego, g, rot, poses, tirada = kit()

    # 23 --- ruleta corta: cuatro plantas
    a, b = v(23), v.fin(23); c = v(23, 2) - .5
    A(a, b, Fija(fondo('dia')), quieto(), z=0, nombre='fondo'); C.append(flash(a)); s(a, 'transition-sfx', -24)
    A(a, c, Ruleta(a, [], 760, ini='Cactus'), quieto(1480, 495), z=10, nombre='ruleta'); A(a, c, flecha(110), quieto(1480, 109), z=12, nombre='flecha')
    poses([(a, 'saluda'), (v(23, 1), 'brazos')], c)
    rot(a, v(23, 1, 4), '3-8', 800, 470, 230, snd='vine-boom'); rot(v(23, 1, 6), c - .02, '4\nPLANTAS', 800, 470, 110)
    k = [v(23, 2, 0), v(23, 2, 2), v(23, 3, 0), v(23, 4, 1)]
    tirada(c, b, None, 'Cactus', [('Planta carnívora', k[0], c + .05, 2), ('Hielaguisantes', k[1], k[0] + .12, 1), ('Trébol', k[2], k[1] + .3, 1), ('Seta miedica', k[3], k[2] + .9, 2)])
    g(v(23, 5), v(23, 6) - .02, 'piensa_a', x=1390, y=850, alto=640, sale=0); A(v(23, 6) - .02, b, girasol('enfado', 640), cambia(1390, 850, 4), z=40, nombre='girasol')

    # 24 --- se lo come todo
    a, b = v(24), v.fin(24); Z = (1.6, 700, 337)
    juego('3a', [(a, 131.9), (v(24, 0, 5), 134.0), (v(24, 1), 137.3), (v(24, 2), 139.2), (v(24, 3), 141.1), (v(24, 4), 142.9), (v(24, 5), 144.2), (b, 147.0)], [(a, L), (v(24, 0, 4), Z), (v(24, 5), Z), (b, L)])
    for t in (v(24, 0, 5), v(24, 2), v(24, 4)): s(t, 34, -17)
    for t in (a + .5, v(24, 1), v(24, 3)): s(t, 51, -20)
    A(v(24, 5) + .1, b, marco(F3 / 'mem/8503_021.png', 440), pop(1480, 490), z=45, nombre='meme'); s(v(24, 5) + .1, 59, -15); s(v(24, 5) + .9, 'minecraft-eat', -19)

    # 25 --- rebobina: el flotador de pato
    a, b = v(25), v.fin(25); c = v(25, 1) - .1; q = Toma('3a', [(a, 147.0), (c, 134.5)], a, rev=True); q.p = '3a'
    A(a, c, q, camara([(a, L)], a), z=0, nombre='juego', efecto=vhs); s(a, 54, -15, 0, c - a)
    im = Image.new('RGBA', (330, 200)); d = ImageDraw.Draw(im)
    for x in (20, 160): d.polygon([(x + 130, 20), (x + 130, 180), (x, 100)], fill=(255, 255, 255), outline=(0, 0, 0), width=8)
    A(a, c, Fija(im), pop(960, 480), z=50, nombre='flecha')
    juego('3a', [(c, 134.6), (b, 139.8)], [(c, L), (c + .7, (2.0, 1400, 440)), (v(25, 3), (2.0, 1380, 440)), (b, (1.7, 1300, 440))], libre=True)
    s(v(25, 1, 5) if len(v.esc[25]['f'][1]['palabras']) > 5 else v.fin(25, 1), 'quack-cartoon', -15); s(v.fin(25, 2) - .05, 7, -18)
    g(v(25, 3), b, 'risa', x=250)

    # 26 --- primero un nenufar (aviso del juego limpio)
    a, b = v(26), v.fin(26)
    juego('3a', [(a, 251.4), (v(26, 1), 254.0), (v(26, 2) - .1, 256.45), (b, 259.4)], [(a, L)])
    s(v(26, 0, 3), 61, -20); s(v(26, 1) - .05, 'wrong-answer', -17); g(v(26, 2), b, 'facepalm', x=235)

    # 27 --- delfines
    a, b = v(27), v.fin(27); c = v(27, 2) - .05
    juego('3a', [(a, 359.5), (v(27, 0, 3), 360.4), (v(27, 1), 362.0), (c, 364.2)], [(a, L), (v(27, 0, 2), (1.5, 1038, 360))]); juego('3a', [(c, 382.8), (b, 386.6)], [(c, (1.5, 1038, 360))])
    s(v(27, 0, 3), 'slip-sfx', -18); s(v(27, 1), 67, -20, 0, .9); s(c, 'what-the-hell-meme', -17)
    A(v(27, 1), c, flecha_a(230, -25), temblor(quieto(1230, 560), 0, 9, 8), z=30, nombre='flecha')
    g(v(27, 3), b, 'enfado', x=235, tiembla=4)

    # 28 --- el salto, a camara lenta
    a, b = v(28), v.fin(28); j = v(28, 3); Z = (1.7, 565, 500)
    juego('3a', [(a, 446.2), (j - .15, 451.2), (b, 455.65)], [(a, L), (v(28, 2), L), (j - .1, Z), (v(28, 4), Z), (b, Z)], libre=True)
    s(j - .9, 51, -18); s(j - .25, 51, -18); s(j - .05, 'cartoon-boing', -14); s(j + .8, 'cartoon-boing', -18)
    s(v(28, 2), 32, -22, 0, j - v(28, 2) - .95)

    # 29 --- pierde contra un delfin (el cartel del juego, solo)
    a, b = v(29), v.fin(29)
    ya = b - 1.3; K = (1.25, 815, 432); ca = v(29, 0, 4)
    juego('3a', [(a, 457.0), (ca, 459.9)], [(a, K), (ca, (1.32, 860, 432))], libre=True)
    juego('3a', [(ca, 461.7), (b, 466.4)], [(ca, (1.32, 860, 432)), (b, (1.42, 900, 432))], libre=True)
    s(ca + .3, 38, -14, 0, ya - ca - .3); A.negro(ya, 1.3, F3 / 'mem/8503_108.png', 'bobesponja-fail', -13)

    # 30 --- pasa de la seta
    a, b = v(30), v.fin(30)
    juego('3b', [(a, 80.5), (v(30, 1, 3), 84.3), (v(30, 2), 88.0), (v(30, 4), 95.0), (b, 100.5)], [(a, L), (v(30, 1), L), (v(30, 1) + .5, (1.6, 720, 337)), (v(30, 4), (1.6, 720, 337)), (b, L)])
    s(v(30, 1) + .5, 51, -19); rot(a, v(30, 1) - .02, 'INTENTO\n2', 250, 300, 88, (255, 255, 255))
    A(v(30, 2) + .1, v(30, 4) - .02, drake('Seta miedica', 'Girasol', 440), pop(1540, 490), z=45, nombre='meme'); s(v(30, 2) + .1, 'bruh', -16)
    g(v(30, 4), b, 'encoge'); s(v(30, 4), 14, -18)

    # 31 --- nenufar en el cesped (aviso del juego limpio)
    a, b = v(31), v.fin(31)
    juego('3b', [(a, 258.8), (v(31, 1) + .25, 261.1), (v(31, 2), 262.6), (b, 265.4)], [(a, L)])
    s(v(31, 1) + .2, 23, -18, 0, .8); A.negro(v(31, 2), 1.4, F3 / 'mem/8503_271.png', 15, -14); g(v(31, 2) + 1.4, b, 'encoge', x=235)

    # 32 --- Hielaguisantes en todos lados
    a, b = v(32), v.fin(32)
    juego('3b', [(a, 371.5), (b, 379.6)], [(a, (1.5, 760, 360)), (v(32, 1), L)]); g(v(32, 1), b, 'pulgares')
    for i in range(6): s(v(32, 1) + .22 * i, 51, -20)

    # 33 --- patos
    a, b = v(33), v.fin(33)
    juego('3b', [(a, 391.8), (b, 400.4)], [(a, L), (v(33, 1), L), (v(33, 1) + .6, (1.6, 1030, 337)), (b, (1.5, 1030, 360))])
    for i in range(9): s(v(33, 0, 2) + .55 * i, 'quack-cartoon' if i % 2 else 7, -17)

    # 34 --- el congelado y la seta
    a, b = v(34), v.fin(34); m = v(34, 5) - .15
    c = v(34, 2) - .05; ZS = (1.6, 760, 420); gk = v.fin(34, 4) - .36
    juego('3b', [(a, 403.0), (c, 410.6)], [(a, L), (v(34, 1), (1.5, 800, 420)), (c, ZS)]); juego('3b', [(c, 417.45), (m, 422.65), (b, 426.6)], [(c, ZS), (m, ZS), (m + .5, L)])
    s(a, 'calamardo-andando', -17, 0, v(34, 1) - a); s(v(34, 2) + .5, 34, -20); s(v(34, 3) + .3, 34, -20)
    A.negro(gk, 1.08, F3 / 'mem/8503_113.png', 77, -13)
    s(m, 'thud', -18); s(v(34, 5) + .1, 27, -16, 0, 1.6); g(v(34, 5), b, 'pulgares')
    A.pista([(0, 'bob', 3, 0), (v(24), 'miitomo', 50, 0), (v(26), 'dsi', 0, 0), (v(27), 'wii', 20, 0), (v(28), 'tenso', 0, 1), (v(28, 4) - .1, 71, 0, 1), (v(30), 'wii', 45, 0), (v(31), 'miitomo', 80, 0), (v(32), 'wii', 62, 0), (v(33), 'bob', 87, 0), (v(34), 'tenso', 5, 0), (m, 69, 0, 3)], v.dur)
    C.extend(subtitulos(v, {26: (960, 785), (26, 2): (1130, 785), 31: (960, 785), (34, 2): (560, 990), (34, 3): (500, 990), (34, 4): (520, 990)}))
    return v, C, S, MU
