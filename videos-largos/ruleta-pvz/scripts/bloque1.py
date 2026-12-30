"""Bloque 1 (escenas 1-10): la entrada en frio y el 1-8, intento 1."""
from base_ruleta import *

def monta():
    v = Voz('b1', pre={1: .05, 3: .15, 4: .1, 9: .1}, post={1: 1.45, 2: .25, 3: .3, 4: 1.1, 5: .8, 6: .35, 7: 2.3, 8: .6, 9: .55, 10: .15},
            extra={(3, 2): 1.0, (3, 3): .75, (3, 4): .6, (10, 2): 1.9, (8, 2): .15, (7, 2): .25, (2, 3): .1, (2, 4): .5})
    C, S, MU, A, s, juego, g, rot, poses, tirada = kit(); vin = vineta()
    late = lambda per: (lambda lt, d: (960, 540, 1, .35 + .45 * abs(math.sin(math.pi * lt / per))))

    # 1 ---- en frio: el Gargantuar en la puerta (corta justo ANTES de plantar)
    e = v.fin(1, 4) + .12
    juego('5c', [(0, 547.6), (v(1, 3), 556.6), (e, 560.8)], [(0, L)], ex=sacude(v(1, 0, 1), 14))
    A(0, e, vin, late(.8), z=20); s(.05, 42, -24, 1.3, 5.05); s(5.6, 42, -24, 1.3, e - 5.6); A.real('5c', 548.6, 1.2, -19)
    g(v(1, 1), v(1, 2) - .05, 'susto', x=1660, tiembla=4)
    A(v(1, 2) + .25, v(1, 3) + .1, M.recuadro(118, 150, (255, 225, 40), 9), pop(BAR_X[3] * 1.25, 62 * 1.25), z=45); s(v(1, 2) + .25, 'pop-sfx', -22)
    rot(v(1, 3) + .05, v.fin(1, 3) + .25, '2 SEGUNDOS', 1330, 420, 150, (255, 60, 50))
    # rebobinar
    r1 = v.fin(1)
    A(e, r1, Toma('5c', [(e, 560.7), (r1, 505.0)], e, rev=True), camara([(e, L)], e), z=0, nombre='juego', efecto=vhs)
    im = Image.new('RGBA', (330, 200)); d = ImageDraw.Draw(im)
    for x in (20, 160): d.polygon([(x + 130, 20), (x + 130, 180), (x, 100)], fill=(255, 255, 255), outline=(0, 0, 0), width=8)
    A(e, r1, Fija(im), pop(960, 500), z=50); s(e, 54, -15)

    # 2 ---- presentacion: girasol | cartel | ruleta, cada uno en su columna
    a, b = v(2), v.fin(2)
    A(a, b, Fija(fondo('dia')), zoom(1.0, 1.08), z=0, nombre='fondo'); C.append(flash(a))
    t = v(2, 1, 3)
    A(a, t, girasol('saluda', 900), vivo(560, 560), z=40, nombre='girasol'); s(a, 'whoosh', -26)
    rot(v(2, 0, 2) - .05, t, 'ZonGirasol', 1300, 470, 150)
    A(t, b, Ruleta(t, [(t - .1, b + .1, None, 4.5)], 760), desliza((2500, 495), (1480, 495), t=.45), z=10, nombre='ruleta'); A(t + .3, b, flecha(110), pop(1480, 109), z=12, nombre='flecha'); s(t, 'whoosh-sfx-2', -23)
    poses([(t, 'risa'), (v(2, 3), 'pulgares'), (v(2, 4), 'encoge')], b)
    rot(v(2, 2) + .05, v(2, 3) - .02, '5\nNIVELES', 800, 470, 120)
    A(v(2, 3) + .05, v(2, 4) - .02, carta('Girasol', 400), pop(800, 400), z=30, nombre='carta'); rot(v(2, 3) + .4, v(2, 4) - .02, 'SIEMPRE', 800, 720, 90)
    rot(v(2, 4) + .15, b, 'SIEMPRE\n1  QUE\nATAQUE', 800, 470, 96)

    # 3 ---- ruleta larga
    a = v(3); fin_r = v(3, 5) - .1; k = [v(3, i, 0) for i in (2, 3, 4)]
    A(a, fin_r, Fija(fondo('dia')), quieto(), z=0, nombre='fondo'); s(a, 'transition-sfx', -24)
    pl = ['Cactus', 'Melonpulta', 'Seta congelada']; ini = [v(3, 1), k[0] + .75, k[1] + 1.55]
    RU = Ruleta(a, [(ini[0], k[0] - .05, pl[0], 4), (ini[1], k[1] - .05, pl[1], 1), (ini[2], k[2] - .05, pl[2], 2)], 780, ini='Hielaguisantes')
    A(a, fin_r, RU, quieto(500, 505), z=10, nombre='ruleta'); A(a, fin_r, flecha(110), quieto(500, 109), z=12, nombre='flecha')
    rot(a, v(3, 1) + .2, '1-8', 1400, 500, 330, snd='vine-boom')
    for i, (p, t) in enumerate(zip(pl, k)):
        s(t, 29, -20); s(t + .5, 'whoosh-sfx-2', -25)
        X = 1130 + 270 * i; Q = 1400                          # sale en grande abajo y sube a su hueco
        def an(lt, d, X=X):
            if lt < .5: q = ease_out(lt / .22); return Q, 715, .4 + .7 * q, min(1, lt * 9)
            q = ease_in_out((lt - .5) / .3); return Q + (X - Q) * q, 715 - 475 * q, 1.1 - .1 * q, 1
        A(t, fin_r, carta(p, 330), an, z=30 + i, nombre='carta')
        A(t + .8, fin_r, rotulo(p.upper().replace(' ', '\n'), 38, (255, 255, 255), grosor=8), pop(X, 470), z=30, nombre='nombre')
    a = fin_r; b = v.fin(3); dor = v(3, 5, 9)
    juego('1a', [(a, 19.3), (a + 1.4, 24.0), (b, 27.2)], [(a, L)]); s(a, 'whoosh', -24)
    A(v(3, 5) + .1, dor + 1.1, carta('Seta congelada', 380), pop(1620, 520), z=30, nombre='carta')
    A(dor, dor + 1.1, rotulo('Zzz', 110, (150, 220, 255), (0, 0, 0), 12, rot=12), pop(1790, 235), z=50, nombre='rotulo')
    for i in range(4, 10): t = a + 1.5 + .09 * (i - 4); A(t, b, equis(), pop(BAR_X[i] * 1.25, 78), z=30); s(t, 'pop-sfx', -28)
    rot(dor + 1.15, b - .02, 'RELLENO:\nNO\nCUENTAN', 248, 480, 84, (255, 90, 80), snd=None)
    g(v(3, 6) - .05, b, 'facepalm', x=1690)

    # 4 ---- el del cono y la Melonpulta
    a, b = v(4), v.fin(4); cae = v(4, 3) - .1
    juego('1a', [(a, 115.3), (cae, 120.2), (v.fin(4, 3), 122.4), (b, 126.5)],
         [(a, L), (v(4, 1) - .1, L), (v(4, 1) + .4, (1.6, 700, 380)), (v.fin(4, 4), (1.6, 640, 380)), (v.fin(4, 4) + .5, L)], ex=sacude(cae))
    g(v(4, 2), v.fin(4, 2) + .15, 'susto', x=1690, tiembla=5)
    for t in (a + .5, a + 1.7, a + 2.9, cae - .5): s(t, 34, -19)
    s(cae, 34, -14); s(cae + .05, 'thud', -18); rot(v(4, 3, 2), v.fin(4, 3) + .25, '-300 SOLES', 1000, 300, 170, (255, 60, 50), snd='coconut-sfx')
    s(v.fin(4, 4) + .02, 71, -19, 0, 2.2); g(v.fin(4, 4) + .1, b, 'facepalm', x=235)

    # 5 ---- la seta dormida
    a, b = v(5), v.fin(5); z1, z2 = v(5, 1), v(5, 2)
    zc = z1 + 1.04; ZS = (2.1, 830, 257)
    juego('1a', [(a, 132.6), (z1 - .8, 134.6), (zc, 136.5)], [(a, L), (z1 - .75, L), (z1 - .4, ZS)])
    juego('1a', [(zc, 135.45), (b, 139.1)], [(zc, ZS), (v.fin(5, 2), ZS), (v.fin(5, 2) + .3, L)])
    s(z1 - .8, 51, -18); A.negro(z1, zc - z1, F3 / 'mem/8503_311.png', 'awkward', -17)
    s(zc + .15, 34, -17); s(v(5, 2, 3), 34, -15); q = v(5, 3) + 1.0
    rot(v(5, 3) + .05, q, '-75 SOLES', 1130, 330, 150, (255, 60, 50), snd='coconut-sfx')
    rot(q + .05, b, 'SIESTAS: 1', 310, 260, 78, (150, 220, 255), snd='minecraft-xp', fondo_=(20, 30, 60, 225))

    # 6 ---- el del cubo se come la Melonpulta
    a, b = v(6), v.fin(6)
    juego('1a', [(a, 188.2), (b, 196.6)], [(a, L), (a + .5, L), (a + 1.2, (1.6, 720, 337)), (b, (1.6, 680, 380))])
    for t in (a + .5, a + 1.5, v(6, 1) + 1.4, v(6, 2) + .2): s(t, 34, -19)
    g(v(6, 2) - .1, b, 'encoge', x=1690)

    # 7 ---- oleada (cartel del juego limpio), la seta dormida limpia y despues CJ solo
    a, b = v(7), v.fin(7); t = v(7, 2) - .1; fs = v.fin(7, 3); cj = fs + .3; Z = (1.7, 960, 864)
    juego('1a', [(a, 199.3), (v(7, 0, 4), 200.35), (t, 202.3)], [(a, L)], ex=sacude(v(7, 0, 4) + .1, 20))
    juego('1a', [(t, 292.9), (cj, 296.2)], [(t, (1.25, 768, 864)), (t + .4, Z)], libre=True)
    s(v(7, 0, 0), 5, -19, 0, 1.2); A.real('1a', 200.3, 1.6, -15); s(v(7, 2), 51, -19); s(v(7, 3, 3), 34, -18)
    rot(v(7, 3, 4) + .1, fs + .25, 'SIESTAS: 2', 1000, 330, 78, (150, 220, 255), snd='minecraft-xp', fondo_=(20, 30, 60, 225))
    juego('1a', [(cj, 297.0), (b, 299.4)], [(cj, L)])
    A(cj, b, M.Video(F3 / 'mem/8494_007.mov', .2, 2.7, (1920, 1080), alfa=True, ajuste='estirar', filtro='eq=gamma=1.35'), quieto(), z=45, nombre='meme', efecto=solido)
    s(cj, F3 / 'mem/8494_007.wav', -15, 0, b - cj)

    # 8 ---- el chocolate: a pantalla completa y sin tapar el aviso
    a, b = v(8), v.fin(8); t = v(8, 1, 7)
    s(a + .05, T / f"limpio/{P['4']}.mp4", -13, 326.1, 1.3)                  # cortacesped de la propia grabacion
    juego('1a', [(a, 261.3), (v(8, 1), 262.75), (t, 264.75), (b, 268.4)], [(a, L)])
    A(v(8, 1) + .2, t, flecha_a(230, -35), temblor(quieto(1300, 420), 0, 9, 8), z=30, nombre='flecha'); s(v(8, 1) + .2, 'pop-sfx', -22)
    s(t - .1, 'minecraft-xp', -21); s(v(8, 3) + .15, 48, -18, 0, 1.1)
    g(v(8, 2), b, 'brazos', x=210)

    # 9 ---- girasoles de barrera
    a, b = v(9), v.fin(9)
    juego('1a', [(a, 315.4), (a + 1.1, 317.6), (b, 333.6)], [(a, L), (a + .5, (1.55, 1000, 348)), (v(9, 1), (1.55, 1000, 348)), (v(9, 1) + .5, L)])
    for i in range(4): s(a + .25 + .42 * i, 51, -21)
    A(a + .7, a + 1.9, flecha_a(230, 60), temblor(quieto(815, 470), 0, 9, 8), z=30, nombre='flecha')
    rot(a + 1.9, v(9, 1), 'x3', 1230, 560, 120, (255, 255, 255), snd=None)
    g(v(9, 1) - .1, b, 'facepalm', x=235); s(v(9, 1) + .5, 14, -18)

    # 10 --- derrota
    a, b = v(10), v.fin(10); yd = v.fin(10, 1) + .12; t = v(10, 2) - .15
    J = (1.25, 815, 432)
    juego('1a', [(a, 358.6), (v(10, 0, 3), 360.4), (yd, 364.6)], [(a, L), (a + .3, (1.9, 450, 284)), (v.fin(10, 0), (1.9, 450, 400)), (v(10, 1), J), (yd, J)], libre=True)
    s(v(10, 0, 3), 'thud', -18)
    gris = lambda im, lt: im.convert('L').convert('RGB').point(lambda q: int(q * .45))
    juego('1a', [(yd, 364.6), (t, 366.4)], [(yd, J)], ef=gris); juego('1a', [(t, 343.4), (b, 349.4)], [(t, L)], ef=gris)
    A.real('1a', 360.6, 1.0, -17)
    A(yd, t, M.Video(F3 / 'mem/8494_020.mov', .5, 4.5, (1920, 360), crop='640:120:320:330', alfa=True, ajuste='estirar', filtro=None), fundido(zoom(1.0, 1.12, 960, 540), .15, .1), z=45, nombre='meme', efecto=rojo_sangre)
    s(yd, F3 / 'mem/8494_020.wav', -13, 0, t - yd)
    A(t, b, girasol('enfado', 960), vivo(520, 590, tiembla=3, sale=0), z=40, nombre='girasol'); s(t, 'whoosh', -24)
    rot(v(10, 2, 1), b, '1  NIVEL\n1  DERROTA', 1330, 430, 130, (255, 60, 50)); s(v(10, 3) + .1, 'vine-boom', -19)
    A.pista([(0, 'tenso', 0, 0), (r1, 'mii', 27, 0), (v(4), 'wii', 0, 0), (v(5), 'bob', 0, 0), (v(7) - .2, 'tenso', 3, 1), (cj, 'bob', 24, 0), (v(8), 'miitomo', 0, 0), (v(9), 'wii', 30, 0), (v(10) - .2, 'tenso', 1, 1), (yd, 43, 1, 0), (t, 'bob', 60, 0)], v.dur)
    C.extend(subtitulos(v, {1: (1330, 990), (7, 2): (960, 110), (7, 3): (960, 110), 8: (960, 785)}))
    return v, C, S, MU
