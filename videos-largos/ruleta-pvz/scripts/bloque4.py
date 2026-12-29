"""Bloque 4 (escenas 35-41): el 4-8 con niebla y una trampa pequenita."""
from base_ruleta import *

def monta():
    v = Voz('b4', pre={36: .2, 38: .15, 40: .15}, post={35: .5, 36: .8, 37: .4, 38: .5, 39: .7, 40: .6, 41: 1.1},
            extra={(35, 1): .35, (36, 1): .3, (36, 2): .45, (36, 3): .3, (38, 2): .5, (38, 4): .3, (39, 4): .15, (40, 1): .45, (40, 2): .2, (40, 4): .25, (41, 4): .3, (41, 5): .2})
    C, S, MU, A, s, juego, g, rot, poses, tirada = kit()

    # 35 --- ruleta corta: cinco plantas
    a, b = v(35), v.fin(35); c = v(35, 1) - .4
    A(a, b, Fija(fondo('noche', .9)), quieto(), z=0, nombre='fondo'); C.append(flash(a)); s(a, 'transition-sfx', -24)
    A(a, c, Ruleta(a, [], 760, ini='Trébol'), quieto(1480, 495), z=10, nombre='ruleta'); A(a, c, flecha(110), quieto(1480, 109), z=12, nombre='flecha')
    poses([(a, 'saluda'), (v(35, 0, 3), 'encoge')], c); rot(a, c - .02, '4-8', 800, 470, 230, snd='vine-boom')
    k = [v(35, 1, i) for i in (2, 3, 4, 5, 7)]
    tirada(c, b, None, 'Trébol', [(n, t, (c + .05 if i == 0 else k[i - 1] + .12), 2 if i == 0 else 1) for i, (n, t) in enumerate(zip(('Humoseta', 'Petacereza', 'Repetidora', 'Nuez', 'Seta hipnótica'), k))])
    g(v(35, 2), b, 'enfado', x=1390, y=850, alto=640, tiembla=3)

    # 36 --- la trampa
    a, b = v(36), v.fin(36); t1, t2, t3, t4 = [v(36, i) for i in (1, 2, 3, 4)]; rec = lambda x, z, i: A(x, z, M.recuadro(108, 146, (255, 50, 40), 10), pop(BAR_X[i] * 1.25, 78), z=45, nombre='recuadro')
    juego('4', [(a, 14.0), (t1 - .1, 24.0)], [(a, L)]); g(a + .2, t1 - .15, 'piensa_b')
    juego('4', [(t1 - .1, 24.6), (t2 - .1, 27.2)], [(t1 - .1, L)]); rec(t1 - .05, t1 + .85, 2); s(t1 + .85, 73, -20)
    juego('4', [(t2 - .1, 31.4), (t3 - .1, 34.0)], [(t2 - .1, L)]); rec(t2 - .05, t2 + .75, 3); s(t2 + .8, 73, -20)
    juego('4', [(t3 - .1, 27.0), (t4 - .1, 28.6)], [(t3 - .1, (2.6, 600, 345))], libre=True); s(t3 + .9, 'pop-sfx', -20)
    juego('4', [(t4 - .1, 34.4), (b, 36.6)], [(t4 - .1, L)]); rot(t4 + .1, b, 'TRAMPA', 250, 330, 100, (255, 60, 50), snd='dun-dun-duuuunnnn', rr=-8); g(t4 + .3, b, 'encoge')
    MU.append((v(35), t1 - .1, F3 / 'packs/zelda.opus', 0, -31, .2, .1)); MU.append((t1, b, F3 / 'packs/zelda.opus', 14, -33, .1, .3))

    # 37 --- la Petacereza que no usa
    a, b = v(37), v.fin(37)
    juego('4', [(a, 46.0), (b, 85.0)], [(a, L)])
    A(v(37, 0, 1), v(37, 1), M.recuadro(108, 146, (255, 225, 40), 9), pop(BAR_X[2] * 1.25, 78), z=45, nombre='recuadro'); s(v(37, 0, 1), 'pop-sfx', -21)
    A(v(37, 1) + .1, v(37, 2) + .4, marco(F3 / 'mem/8503_163.png', 400), pop(1520, 480), z=45, nombre='meme'); s(v(37, 1) + .1, 21, -21)
    g(v(37, 2) + .45, b, 'facepalm')

    # 38 --- la niebla, el susto y la Planterna
    a, b = v(38), v.fin(38); h = v(38, 2) - .12; p = v(38, 3) - .1
    juego('4', [(a, 88.5), (v(38, 1), 91.0), (h, 94.1), (p, 96.0)], [(a, L), (h - .02, L), (h + .1, (2.3, 900, 628)), (p, (2.3, 900, 628))], ex=sacude(h, 34), libre=True)
    s(a, 64, -23, 0, h - a - .1); s(h, 4, -14, 0, 1.4); g(h + .15, p, 'susto', tiembla=7, snd=False)
    juego('4', [(p, 98.9), (v(38, 3, 2) + .2, 100.4), (v(38, 4), 101.45), (b, 104.4)], [(p, L)]); s(v(38, 3, 2) + .2, 46, -18, 0, .4); s(v(38, 4), 29, -21)
    g(v(38, 5), b, 'piensa_a')

    # 39 --- los que dan saltos
    a, b = v(39), v.fin(39); c = v(39, 2) - .08; m = v(39, 4) - .1
    juego('4', [(a, 291.0), (c, 298.6)], [(a, L)]); juego('4', [(c, 317.5), (v(39, 3), 321.8), (m, 326.0), (b, 328.6)], [(c, L), (v(39, 3), L), (m, (1.6, 640, 337)), (b, (1.6, 640, 337))])
    for i in range(5): s(a + .45 + .8 * i, 'cartoon-boing', -22)
    s(c, 'whoosh', -24); s(c + .5, 'cartoon-boing', -21); s(m, 19, -15)
    g(v(39, 3), m, 'susto', x=245, tiembla=6); g(v(39, 4, 3), b, 'risa', x=245)
    MU.append((v(38, 4), v(40), F3 / 'packs/zelda.opus', 40, -32, .3, .1))

    # 40 --- adios a la luz
    a, b = v(40), v.fin(40); c = v(40, 3) - .06; o1 = v(40, 1) - .3
    juego('4', [(a, 461.2), (o1, 463.75), (v(40, 1, 3), 465.2), (v(40, 2), 467.0), (c, 468.6)], [(a, L)])
    juego('4', [(c, 499.8), (v.fin(40, 3), 500.9), (v(40, 4), 504.3), (v(40, 4) + .5, 505.5), (b, 508.5)], [(c, L)])
    s(o1, 58, -15); s(v(40, 2) + .1, 46, -20, 0, .4); s(v.fin(40, 3) - .1, 58, -15); s(v(40, 4) + .1, 46, -20, 0, .4)
    g(a + .1, o1, 'susto', x=245, tiembla=6); g(v(40, 5), b, 'encoge')

    # 41 --- ganado con trampas
    a, b = v(41), v.fin(41); w = v(41, 4)
    juego('4', [(a, 541.0), (v(41, 1), 547.4), (v(41, 2), 550.3), (v(41, 3), 553.4), (w, 557.6), (b, 563.2)], [(a, L)])
    s(a, 64, -25, 0, 2.6); s(v(41, 1) - .1, 58, -20); s(w, 11, -16); s(w + .8, 69, -23, 0, b - w - .8)
    g(w + .05, b, 'pulgares')
    MU.append((v(40), v(41), F3 / 'packs/zelda.opus', 60, -32, .2, .3))
    C.extend(subtitulos(v, {(38, 2): (760, 200), (39, 3): (1080, 990), (39, 4): (1080, 990)}))
    return v, C, S, MU
