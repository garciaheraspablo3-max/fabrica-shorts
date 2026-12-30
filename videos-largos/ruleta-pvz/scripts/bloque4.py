"""Bloque 4 (escenas 35-41): el 4-8 con niebla y una trampa pequenita."""
from base_ruleta import *

def monta():
    v = Voz('b4', pre={36: .2, 38: .15, 40: .15}, post={35: .5, 36: .8, 37: .4, 38: .5, 39: .7, 40: .6, 41: 1.1},
            extra={(35, 1): .35, (36, 1): .3, (36, 2): .45, (36, 3): .5, (36, 4): .2, (36, 6): .3, (38, 2): .5, (38, 4): .3, (39, 4): .15, (40, 1): .45, (40, 2): .2, (40, 4): .25, (41, 4): .3, (41, 5): .2})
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
    a, b = v(36), v.fin(36); t1, t2, t3, tp, tn, t4 = [v(36, i) for i in range(1, 7)]
    juego('4', [(a, 14.0), (t1 - .1, 24.0)], [(a, L)]); g(a + .2, t1 - .15, 'piensa_b')
    B0, B1 = (2.85, 790, 0), (3.0, 790, 0)             # zoom a la barra de arriba (las cartas elegidas), no al catalogo
    neg = Fija(Image.new('RGBA', (2600, 1800), (0, 0, 0, 185)))
    def sombra(t, t_, f, al):                          # oscurece todo lo que hay debajo de la barra (el catalogo)
        def an(lt, d):
            _, yy, z, _ = f(lt, 0); return 960, yy + z * (122 - 432) + 900, 1, min(1, max(0, al(lt)))
        A(t, t_, neg, an, z=40, nombre='sombra')
    def barra(t, t_, y0, cam):                         # clip a velocidad real + funcion para pegar algo a la carta i
        juego('4', [(t, y0), (t_, y0 + t_ - t)], cam, libre=True); f = camara(cam, t, None, True); sombra(t, t_, f, (lambda lt: lt / .35) if t < t2 - 1 else lambda lt: 1)
        def pega(p, q, fu, i, y=58, bote=0, n='equis'):
            def an(lt, d):
                x, yy, z, _ = f(p + lt - t, 0); k = 1 + .5 * max(0, 1 - lt / .12)
                return x + z * (BAR_X[i] - 960), yy + z * (y - 432) + bote * math.sin(lt * 9), k, 1
            A(p, q, fu, an, z=45, nombre=n)
        return pega
    e1, e2 = t2 - .3, t3 - .3                          # instante en que la carta se va de la barra
    q = barra(t1 - .1, t2 - .1, 26.96 - (e1 - t1 + .1), [(t1 - .1, L), (t1 + .25, B0), (t2 - .1, B1)]); x_ = v(36, 1, 2); q(x_, e1, equis(170, 24), 2); s(x_, 73, -18); s(e1, 'whoosh', -22)
    q = barra(t2 - .1, t3 - .1, 33.64 - (e2 - t2 + .1), [(t2 - .1, B0), (t3 - .1, B1)]); x_ = v(36, 2, 2); q(x_, e2, equis(170, 24), 3); s(x_, 73, -18); s(e2, 'whoosh', -22)
    q = barra(t3 - .1, tp - .08, 34.06, [(t3 - .1, B0), (tp - .1, B1)]); x_ = v(36, 3, 3); q(x_, v.fin(36, 3) + .1, flecha_a(230, 90), 5, 158, 9, 'flecha'); s(x_, 'pop-sfx', -20)
    q = barra(tp - .08, tn - .08, 34.06, [(tp - .1, B0), (tn - .1, B1)]); x_ = v(36, 4, 8); q(x_, tn - .08, flecha_a(230, 90), 4, 158, 9, 'flecha'); s(x_, 'pop-sfx', -20)
    juego('4', [(tn - .08, 34.5), (t4 - .1, 34.5 + t4 - .02 - tn)], [(tn - .08, B1), (tn + .7, L)], libre=True); s(tn - .05, 'whoosh', -24)     # se abre y se ve la niebla
    sombra(tn - .08, tn + .4, camara([(tn - .08, B1), (tn + .7, L)], tn - .08, None, True), lambda lt: 1 - lt / .45)
    juego('4', [(t4 - .1, 34.9), (b, 37.55)], [(t4 - .1, L)]); rot(t4 + .1, b, 'TRAMPA', 250, 330, 100, (255, 60, 50), snd='dun-dun-duuuunnnn', rr=-8); g(t4 + .3, b, 'encoge')

    # 37 --- la Petacereza que no usa
    a, b = v(37), v.fin(37)
    juego('4', [(a, 46.0), (b, 85.0)], [(a, L)])
    g(v(37, 2), b, 'facepalm'); s(v(37, 1) + .1, 26, -19, 0, .9)
    for i in range(9): s(a + .3 + .48 * i, 51, -23)

    # 38 --- la niebla, el susto y la Planterna
    a, b = v(38), v.fin(38); h = v(38, 2) - .46; p = v(38, 3) - .1
    juego('4', [(a, 88.6), (h, 90.95), (h + .001, 91.25), (p, 92.85)], [(a, L), (h - .02, L), (h + .12, (2.9, 915, 678)), (p, (3.15, 915, 692))], ex=sacude(h, 46, .7), ef=lambda im, lt, q=h - a: ImageEnhance.Contrast(im).enhance(1.6) if lt >= q else im, libre=True); C.append(flash(h, .14, .7))
    s(h, 'vine-boom', -11); s(h, 53, -13, 0, .8); s(h + .1, 4, -14, 0, 1.2); g(h + .15, p, 'susto', tiembla=7, snd=False)
    juego('4', [(p, 98.7), (v(38, 3, 2) + .2, 100.3), (v(38, 4), 101.6), (b, 105.0)], [(p, L)]); s(v(38, 3, 2) + .2, 46, -18, 0, .4); s(v(38, 4), 29, -21)
    g(v(38, 5), b, 'piensa_a')

    # 39 --- los que dan saltos
    a, b = v(39), v.fin(39); c = v(39, 2) - .08; m = v(39, 4) - .1
    juego('4', [(a, 291.0), (c, 298.6)], [(a, L)]); juego('4', [(c, 317.5), (v(39, 3), 321.8), (m, 326.0), (b, 328.6)], [(c, L), (v(39, 3), L), (m, (1.6, 640, 337)), (b, (1.6, 640, 337))])
    for i in range(5): s(a + .45 + .8 * i, 'cartoon-boing', -22)
    s(c, 'whoosh', -24); s(c + .5, 'cartoon-boing', -21); s(m, 19, -15); A.real('4', 326.1, 1.9, -11)
    g(v(39, 3), m, 'susto', x=245, tiembla=6); g(v(39, 4, 3), b, 'risa', x=245)

    # 40 --- adios a la luz
    a, b = v(40), v.fin(40); c = v(40, 3) - .06; o1 = v(40, 1) - .3
    juego('4', [(a, 461.2), (o1, 463.75), (v(40, 1, 3), 465.2), (v(40, 2), 467.0), (c, 468.6)], [(a, L)])
    n4 = v(40, 4) - .1; juego('4', [(c, 500.05), (n4, 501.95)], [(c, L)]); juego('4', [(n4, 504.5), (v(40, 4) + .5, 505.4), (b, 508.5)], [(n4, L)])
    s(o1 - .8, 34, -18); s(o1 - .3, 34, -18); s(c + .4, 34, -18); s(o1, 58, -15); s(v(40, 2) + .1, 46, -20, 0, .4); s(v.fin(40, 3) - .1, 58, -15); s(v(40, 4) + .1, 46, -20, 0, .4)
    g(a + .1, o1, 'susto', x=245, tiembla=6); g(v(40, 5), b, 'encoge')

    # 41 --- ganado con trampas
    a, b = v(41), v.fin(41); w = v(41, 4)
    juego('4', [(a, 541.0), (v(41, 1), 547.4), (v(41, 2), 550.3), (v(41, 3), 553.4), (w, 557.6), (b, 563.2)], [(a, L)])
    A.real('4', 541.4, 1.5, -15); s(v(41, 1) - .1, 58, -18)
    for i in range(6): s(v(41, 2) + .2 * i, 51, -23)
    s(w, 11, -13); s(w + 1.5, 27, -18, 0, 2.0)
    g(w + .05, b, 'pulgares')
    A.pista([(0, 'zelda', 0, 0), (v(36), 'dsi', 90, 0), (t4 - .1, 'bob', 30, 0), (v(37), 'miitomo', 10, 0), (v(38), 'tenso', 0, 1), (v(38, 4) - .1, 'zelda', 25, 0), (v(39), 'wii', 70, 0), (v(39, 3) - .1, 'tenso', 0, 1), (m, 'wii', 5, 0), (v(40), 'zelda', 50, 0), (v(41), 'tenso', 2, 1), (w, 69, 0, 3)], v.dur)
    C.extend(subtitulos(v, {(38, 2): (760, 200), (39, 3): (1080, 990), (39, 4): (1080, 990)}))
    return v, C, S, MU
