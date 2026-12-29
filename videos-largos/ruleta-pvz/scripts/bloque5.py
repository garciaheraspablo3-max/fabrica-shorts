"""Bloque 5 (escenas 42-57): el 5-8 en el tejado. Las plantas las elige el: nunca salen de la ruleta."""
from base_ruleta import *

def monta():
    v = Voz('b5', pre={42: .15, 47: .3, 52: .5, 56: 4.3, 57: .15}, post={42: .3, 43: .45, 44: .3, 45: 1.0, 46: .45, 47: 1.2, 48: .5, 49: .5, 50: .35, 51: .6, 52: .35, 53: 1.0, 54: .5, 55: .5, 56: 1.9, 57: 6.2},
            extra={(42, 2): .9, (42, 3): .25, (42, 4): .95, (44, 3): .25, (46, 3): 1.5, (48, 3): .2, (49, 1): .1, (53, 1): .25, (55, 1): .4, (55, 2): .45, (55, 3): .35, (55, 4): .5, (55, 5): .45, (56, 1): 1.95, (56, 2): .15, (57, 3): .25, (57, 6): .2})
    C, S, MU = [], [], []
    A = lambda *a, **k: C.append(Capa(*a, **k))
    def s(t, n, db=-19, ini=0, d=None): S.append((t, sfx(n) if not isinstance(n, Path) else n, db, ini, d))
    def juego(p, anclas, cam=None, blur=False, ex=None, t0=None, t1=None, ef=None, libre=False, z=0):
        t0 = anclas[0][0] if t0 is None else t0; t1 = anclas[-1][0] if t1 is None else t1
        A(t0, t1, Toma(p, anclas, t0, blur), quieto() if blur else camara(cam or [(t0, L)], t0, ex, libre), z=z, nombre='juego', efecto=ef)
    def g(t0, t1, n, x=1690, lado=1, alto=900, y=1010, snd=True, **k): A(t0, t1, girasol(n, alto), vivo(x, y, lado, **k), z=40, nombre='girasol'); snd and s(t0, 'whoosh', -27)
    def rot(t0, t1, txt, x, y, tam=110, col=(255, 225, 53), snd='pop-sfx', borde=(0, 0, 0), rr=0, fondo_=None): A(t0, t1, rotulo(txt, tam, col, borde, 12, fondo=fondo_, rot=rr), pop(x, y), z=50, nombre='rotulo'); snd and s(t0, snd, -22)
    rojo = Image.new('L', (96, 54)); ImageDraw.Draw(rojo).ellipse((-6, -8, 102, 62), fill=255); rojo = rojo.filter(ImageFilter.GaussianBlur(9)).resize((1920, 1080)).point(lambda q: 255 - q)
    vin = Image.new('RGBA', (1920, 1080), (190, 0, 0, 0)); vin.putalpha(rojo); vin = Fija(vin)

    # 42 --- la ruleta arranca, scratch, se apaga como una tele; elige el
    a = v(42); off = v(42, 3) + .42; on = v(42, 4) - .12; sel = v(42, 5) - .2; b = v.fin(42)
    A(a, off + .33, Fija(fondo('tejado', .8)), quieto(), z=0, nombre='fondo'); s(a, 'transition-sfx', -24)
    gi = v(42, 1)
    A(a, off + .33, Ruleta(a, [(gi, off - .2, None, 6)], 940), quieto(1330, 545), z=10, nombre='ruleta'); A(a, off + .33, flecha(125), quieto(1330, 70), z=12)
    rot(v(42, 0, 4), gi + .1, '5-8', 1330, 545, 230, snd='vine-boom', fondo_=(20, 30, 60, 240))
    s(gi, 'spin-sfx', -21, 0, off - gi - .1)
    A(a, v(42, 2) - .1, girasol('pulgares', 960), vivo(430, 650), z=40, nombre='girasol'); A(v(42, 2) - .1, off + .33, girasol('brazos', 960), vivo(430, 650), z=40, nombre='girasol')
    s(v(42, 3) - .02, 55, -14)
    def tele(lt):
        im = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im); u = lt / .2
        if u < 1: h = 540 * (1 - ease_out(u)) + 4; d.rectangle((0, 0, 1920, 540 - h), fill=(0, 0, 0, 255)); d.rectangle((0, 540 + h, 1920, 1080), fill=(0, 0, 0, 255)); d.rectangle((0, 540 - h, 1920, 540 + h), fill=(255, 255, 255, int(200 * u)))
        else:
            d.rectangle((0, 0, 1920, 1080), fill=(0, 0, 0, 255)); q = 1 - min(1, (lt - .2) / .13)
            if q > 0: d.rectangle((960 - 960 * q, 537, 960 + 960 * q, 543), fill=(255, 255, 255, 255))
        return im
    A(off, on, Dibujo(tele), quieto(), z=90, nombre='tele'); s(off, 'thud', -20)
    A(on, sel, Fija(fondo('noche', .8)), quieto(), z=0, nombre='fondo'); A(on, sel, Fija(rueda(False, 900)), quieto(1330, 560), z=10, nombre='ruleta')
    A(on, sel, girasol('brazos', 1000), vivo(430, 660), z=40, nombre='girasol'); s(on, 46, -20, 0, .4)
    rot(v(42, 4, 5), sel, 'ELIJO YO', 1330, 560, 190)
    q = [v(42, 5, 0), v(42, 5, 1), v(42, 5, 2), v(42, 6, 1)]
    juego('5a', [(sel, 26.6), (b, 29.3)], [(sel, L)]); C.append(flash(sel, .15, .5))
    rot(sel + .1, b, 'ELEGIDAS A DEDO\nNADA DE RULETA', 1290, 300, 62, (255, 255, 255), snd=None, rr=-4, fondo_=(200, 40, 30, 235))
    for t, i in zip(q, (1, 3, 4, 5)): A(t, b, M.recuadro(108, 146, (255, 225, 40), 9), pop(BAR_X[i] * 1.25, 78), z=45); s(t, 'pop-sfx', -21)
    A(v(42, 6, 4), b, equis(90, 13), pop(BAR_X[5] * 1.25, 78), z=46); s(v(42, 6, 4), 23, -23, 0, .5)
    g(v(42, 7) - .05, b, 'encoge')

    # 43 --- todo de coles
    a, b = v(43), v.fin(43); t = v(43, 2) - .05
    juego('5a', [(a, 158), (b, 288)], [(a, L)]); s(a, 'bongo-run', -21, 0, b - a)
    rot(a, b, 'x18', 1720, 170, 110, (255, 255, 255), snd=None)
    A(v(43, 2), v(43, 3) + .25, marco(F3 / 'mem/8503_179.png', 440), pop(1300, 500), z=45, nombre='meme'); rot(v(43, 2) + .1, v(43, 3) + .25, '¡COLES!', 1300, 800, 130, snd=None)
    g(v(43, 3, 6), b, 'risa', alto=860)

    # 44 --- aparece el Gargantuar: barra de jefe final
    a, b = v(44), v.fin(44); t = v(44, 1); ap = v(44, 3); hit = v.fin(44, 3) - .35
    juego('5a', [(a, 292.0), (t, 293.6), (v(44, 2), 295.6), (ap, 300.8), (hit, 302.95), (v(44, 5), 304.6), (b, 306.4)],
         [(a, L), (t, L), (t + .5, (1.7, 1300, 420)), (v(44, 2) + .5, (1.7, 1300, 440)), (ap, L), (ap + .3, (1.45, 1150, 372)), (v(44, 5) - .1, (1.45, 1150, 372)), (v(44, 5) + .2, (1.7, 1290, 400)), (b, (1.8, 1290, 400))], ex=sacude(hit))
    s(v(44, 2), 'vine-boom', -14); s(v(44, 2) + .1, 35, -24, 0, b - v(44, 2)); s(hit, 52, -16)
    t1 = v(44, 2)
    def jefe(lt):
        im = Image.new('RGBA', (1300, 130)); d = ImageDraw.Draw(im); d.text((14, 0), 'GARGANTUAR', font=fuente(58), fill=(240, 230, 210), stroke_width=6, stroke_fill=(0, 0, 0))
        x = t1 + lt - hit; w = 1 if x < 0 else 1 - .45 * ease_out(x / .5); d.rectangle((8, 78, 1292, 116), fill=(0, 0, 0, 230), outline=(190, 160, 90), width=5); d.rectangle((14, 84, 14 + 1272 * w, 110), fill=(170, 20, 20)); return im
    A(t1, b, Dibujo(jefe), fundido(quieto(960, 830), .25), z=45, nombre='jefe')
    rot(v(44, 4) + .1, v(44, 5), '¿?', 1500, 250, 190, snd=None); g(v(44, 5) + .05, b, 'susto', tiembla=5, x=230, lado=-1)

    # 45 --- el Jalapeno para el pequenito
    a, b = v(45), v.fin(45); f = v(45, 2) + .1
    juego('5a', [(a, 315.6), (v(45, 1), 317.9), (f, 319.15), (v.fin(45, 2), 320.4), (b, 321.6)], [(a, L), (v(45, 0, 5), L), (v(45, 1), (1.6, 760, 520)), (f - .1, (1.6, 760, 520)), (f + .1, L)], ex=sacude(f, 34, .6))
    A(v(45, 1) - .25, f - .05, M.recuadro(190, 210, (255, 40, 40), 12), pop(840, 640), z=30); s(v(45, 1) - .25, 'pop-sfx', -20)
    s(f, 'explosion-2', -14); C.append(flash(f, .25)); g(v.fin(45, 2) + .15, b, 'facepalm')

    # 46 --- la Apisonaflor que mira
    a, b = v(46), v.fin(46); gr = v.fin(46, 2)
    juego('5a', [(a, 423.2), (v(46, 1), 426.2), (gr, 430.0), (v(46, 3), 434.2), (b, 439.5)], [(a, L), (a + .7, L), (a + 1.2, (1.7, 1000, 318)), (gr, (1.9, 1040, 284)), (b, L)])
    A(v(46, 0, 5), v.fin(46, 0) + .1, flecha_a(230, 200), temblor(quieto(1330, 520), 0, 9, 8), z=30); s(v(46, 0, 5), 'pop-sfx', -21)
    s(gr + .1, 26, -19, 0, 2.6)
    A(gr + .1, v(46, 3) - .05, marco(F3 / 'mem/8503_272.png', 620), pop(1540, 560), z=45, nombre='meme')
    g(v(46, 3), b, 'enfado', x=235, lado=-1)

    # 47 --- marcador
    a, b = v(47), v.fin(47)
    juego('5a', [(a - .02, 466.3), (b, 470.6)], [(a, (1.25, 815, 432))], t0=a, ef=lambda im, lt: im.point(lambda q: int(q * .55))); s(a + .1, 38, -22, 0, 2.0)
    m = Image.new('RGBA', (1300, 330)); d = ImageDraw.Draw(m); d.rounded_rectangle((0, 0, 1299, 329), 40, fill=(18, 22, 40, 245), outline=(255, 255, 255), width=8)
    for x, n, p_, c in ((325, 'GIGANTES', '1', (120, 220, 120)), (975, 'GIRASOLES', '0', (255, 225, 53))):
        d.text((x, 75), n, font=fuente(74), fill=c, anchor='mm'); d.text((x, 215), p_, font=fuente(190), fill=(255, 255, 255), anchor='mm')
    d.text((650, 215), '-', font=fuente(150), fill=(255, 255, 255), anchor='mm')
    A(a + .1, b, Fija(m), pop(960, 480), z=48, nombre='marcador')

    # 48 --- la maceta vacia
    a, b = v(48), v.fin(48); t = v(48, 1, 3)
    juego('5b', [(a, 190.6), (t, 193.5), (v(48, 2) + .1, 193.85), (v(48, 3), 194.75), (b, 197.4)], [(a, L), (a + .7, L), (t, (1.6, 1230, 337)), (v(48, 3), (1.65, 1230, 337)), (v(48, 3) + 1.0, L)])
    rot(a, v(48, 1), 'INTENTO 2', 330, 260, 90, (255, 255, 255)); s(v(48, 2) - .05, 'coconut-sfx', -15); s(v(48, 3) - .05, 'thud', -17)
    rot(v(48, 2), v(48, 3), 'VACÍA', 480, 420, 140); g(v(48, 3, 3), b, 'piensa_a', x=235, lado=-1)

    # 49 --- este iba bien
    a, b = v(49), v.fin(49); c1 = v(49, 2) - .08; c2 = v(49, 3) - .05; c3 = v(49, 4) - .08
    juego('5b', [(a, 301.0), (v(49, 1), 303.7), (c1, 308.6)], [(a, L), (v(49, 1) - .2, L), (v(49, 1) + .2, (1.6, 700, 520))]); s(v(49, 1) + .12, 52, -17); s(c1 - .45, 'thud', -17)
    g(a, v(49, 1) - .1, 'pulgares')
    juego('5b', [(c1, 335.1), (c2, 337.6)], [(c1, L)], ex=sacude(c1 + .1, 30)); s(c1 + .05, 'explosion-2', -17, 0, 1.6); C.append(flash(c1 + .03, .2))
    juego('5b', [(c2, 338.5), (c3, 345.5)], [(c2, L)]); rot(c2 + .1, c3, '¡CASI!', 960, 380, 190, (120, 255, 120))
    juego('5b', [(c3, 366.6), (v(49, 5), 370.2), (v(49, 6), 374.8), (b, 381.2)], [(c3, L), (v(49, 6), L), (v(49, 6) + .5, (1.25, 815, 432))])
    q5 = v(49, 5) + 1.4
    A(c3 + .3, q5, M.recuadro(190, 250, (255, 235, 40), 12), lambda lt, d: (float(np.interp(c3 + .3 + lt, [c3 + .3, v(49, 5), q5], [630, 553, 458])), 775, 1, 1), z=30); s(c3, 'wrong-answer', -20); s(c3 + .55, 'pop-sfx', -21)
    rot(v(49, 5, 6), v(49, 6), 'EL BECARIO', 1250, 330, 130, (255, 255, 255)); s(v(49, 6) - .15, 71, -23, 0, 2.6)
    g(v(49, 6), b, 'enfado', tiembla=4)
    MU.append((a, c3, sfx(65), 0, -27, .15, .04))

    # 50 --- macetas vacias
    a, b = v(50), v.fin(50)
    juego('5c', [(a, 8.4), (v(50, 1), 10.4), (b, 33.0)], [(a, L), (v(50, 1), L), (v(50, 1) + .5, (1.5, 640, 504)), (b, L)])
    rot(a, v(50, 1), 'INTENTO 3', 330, 260, 90, (255, 255, 255)); g(v(50, 2), b, 'piensa_b')

    # 51 --- logro: partida entera arriba para no tapar el aviso
    a, b = v(51), v.fin(51); t = v(51, 1, 3)
    juego('5c', [(a, 446.6), (a + .35, 447.1), (t, 449.0), (b, 451.95)], blur=True); s(a + .3, 'explosion-2', -20, 0, 1.5)
    A(t, b, M.Video(F3 / 'mem/8494_021.mov', .1, 4.6, (880, 170), crop='580:112:680:50', alfa=True, ajuste='estirar'), quieto(1440, 225), z=45, nombre='meme'); s(t, F3 / 'mem/8494_021.wav', -18, 0, 2.5)
    A(t + .45, b, rotulo('Penny Pincher', 46, (255, 255, 255), grosor=0, pad=6), quieto(1500, 254), z=46)
    g(v(51, 2), b, 'encoge', x=210, lado=-1, alto=560, y=1155)

    # 52 --- ultima oleada (sin musica, latidos)
    a, b = v(52), v.fin(52); ba, dg, ar = v(52, 1), v(52, 2), v(52, 3)
    juego('5c', [(a, 484.7), (ba - .1, 487.6), (ba + .25, 489.8), (dg, 491.3), (dg + .15, 494.0), (ar, 503.0), (b, 510.6)], [(a, L), (dg, L), (dg + .5, (1.45, 1240, 372)), (ar, (1.45, 1240, 372)), (ar + .2, (1.45, 1240, 372)), (b, L)])
    k = Image.new('L', (1, 1))
    A(a + .1, ba - .05, M.Video(F3 / 'mem/8494_024.mov', .05, .85, (1500, 844), alfa=True, ajuste='estirar', tmap=lambda lt: .05 + min(lt, .8)), pop(1330, 310), z=45, nombre='meme', efecto=con_borde); s(a + .1, F3 / 'mem/8494_024.wav', -17, 0, 1.4)
    for t, y, tx in ((ar, 330, 'ARRIBA'), (ar + .75, 690, 'ABAJO')): rot(t, b - .2, tx, 1640, y, 90, (255, 80, 60), snd='pop-sfx')
    g(v(52, 3, 4), b, 'susto', x=235, lado=-1, tiembla=5)
    x = a
    while x < v(54): d = min(5.05, v(54) - x); s(x, 42, -20, 1.3, d); x += 5.55

    # 53 --- jalapeno en medio
    a, b = v(53), v.fin(53); f = v(53, 0, 3)
    juego('5c', [(a, 511.3), (f, 512.75), (v.fin(53, 0), 513.9), (b, 518.6)], [(a, L), (v(53, 1) - .1, L), (v(53, 1) + .15, (1.6, 1180, 380)), (b, (1.7, 1180, 420))], ex=sacude(f, 30))
    s(f, 'explosion-2', -16, 0, 2.2); C.append(flash(f, .2)); s(v(53, 1), 55, -18)
    A(v.fin(53, 2) + .05, b, marco(F3 / 'mem/8503_224.png', 560), pop(520, 520), z=45, nombre='meme'); s(v.fin(53, 2) + .05, 16, -19)

    # 54 --- apisonaflor al ultimo
    a, b = v(54), v.fin(54)
    juego('5c', [(a, 529.0), (v(54, 0, 4), 531.55), (v(54, 1), 532.4), (b, 536.4)], [(a, L)], ex=sacude(v(54, 0, 4)))
    s(v(54, 0, 4), 52, -15); s(v(54, 1) - .05, 'dun-dun-duuuunnnn', -17, 0, 2.6)

    # 55 --- que llega: latidos cada vez mas rapidos, zoom lento
    a, b = v(55), v.fin(55)
    juego('5c', [(a, 546.4), (v(55, 1), 549.6), (v(55, 2), 553.0), (v(55, 4), 558.0), (b, 560.7)], [(a, L), (v(55, 2), L), (b, (1.55, 0, 864))], libre=True)
    n = 0; x = a
    while x < b - .15: s(x, F3 / 'sfx/latido1.wav', -17 + 3 * (x - a) / (b - a)); x += .95 - .55 * (x - a) / (b - a)
    A(a, b, vin, lambda lt, d: (960, 540, 1, (.15 + .75 * lt / d) * (.75 + .25 * math.sin(lt * (6 + lt)))), z=20)
    g(v(55, 2), v(55, 4) - .1, 'susto', tiembla=7)
    rot(v(55, 4, 2) - .05, b, '1', 1660, 470, 420, (255, 60, 50), snd=None)

    # 56 --- LA JUGADA: camara lenta y silencio total; al aplastarlo, golpe y voz
    a, b = v(56), v.fin(56); hit = v(56, 0) - .14; Z = (1.55, 0, 864)
    A(a, hit, Toma('5c', [(a, 560.7), (a + .35, 560.88), (hit, 562.72)], a), camara([(a, Z), (hit - .9, (1.95, 0, 800)), (hit, (2.1, 0, 780))], a, None, True), z=0, nombre='juego')
    juego('5c', [(hit, 562.72), (b, 571.6)], [(hit, (2.1, 0, 780)), (hit + .9, (1.7, 0, 700)), (v(56, 1), L)], ex=sacude(hit, 46, .7), libre=True)
    C.append(flash(hit, .22, .9)); s(hit, 'thud', -11); s(hit + .01, 'vine-boom', -13)
    g(v(56, 1), v(56, 2) + .1, 'brazos'); g(v(56, 2) + .1, b, 'pulgares')
    t = v(56, 2) + .3
    A(t, b, M.Video(F3 / 'mem/8495_095.mov', .0, 4.4, (1280, 330), crop='900:232:190:230', alfa=True, ajuste='estirar'), quieto(860, 330), z=48, nombre='meme', efecto=opaco); s(t, 40, -18, 0, 6.5)

    # 57 --- cierre
    a, b = v(57), v.fin(57); luz = b - 1.35
    A(a, b, Fija(fondo('noche', .95)), quieto(), z=0, nombre='fondo'); s(a, 'transition-sfx', -25)
    A(a, b, Ruleta(a, [(luz, b + 1.5, None, 3)], 900, luz=lambda t: t >= luz), quieto(1360, 560), z=10, nombre='ruleta')
    def gg(t0, t1, n, **k): A(t0, t1, girasol(n, 1000), vivo(430, 660, -1, sale=.01, **k) if t0 == a else fundido(quieto(430, 660), 0), z=40, nombre='girasol')
    p = [(a, 'susto'), (v(57, 1), 'encoge'), (v(57, 2), 'risa'), (v(57, 3), 'piensa_a'), (v(57, 4), 'brazos'), (v(57, 5), 'pulgares'), (v(57, 6), 'piensa_b'), (v(57, 7), 'risa'), (v(57, 8), 'saluda'), (luz, 'susto')]
    for (t0, n), t1 in zip(p, [q_[0] for q_ in p[1:]] + [b]): gg(t0, t1, n)
    rot(v(57, 1, 2), v(57, 2, 2), '5 NIVELES', 1360, 380, 130, (120, 255, 120)); rot(v(57, 1, 4), v(57, 2, 2), '4 DERROTAS', 1360, 580, 130, (255, 80, 60)); rot(v(57, 2, 1), v(57, 3), '1 trampa pequeñita', 1360, 740, 54, (255, 255, 255))
    rot(v(57, 3, 5), v(57, 5), '¿ESTO ES GANAR?', 1360, 520, 100)
    rot(v(57, 5, 4), v(57, 6), 'VALE', 1360, 410, 150, (255, 255, 255), fondo_=(30, 150, 60, 255)); rot(v(57, 5, 7), v(57, 6), 'NO VALE', 1360, 690, 150, (255, 255, 255), fondo_=(200, 40, 30, 255))
    rot(v(57, 6, 5), v(57, 8), '¿QUÉ METO\nEN LA RULETA?', 1360, 520, 120); rot(v(57, 8), luz, 'NOS VEMOS', 1360, 180, 120, (255, 255, 255))
    s(luz, 46, -18, 0, .4); s(luz + .1, 'spin-sfx', -21, 0, 1.2); C.append(flash(luz, .2, .5))
    MU.append((a, b, F3 / 'packs/mii.opus', 0, -30, .5, .4))
    MU.append((v(42), off, F3 / 'packs/dsi.opus', 0, -31, .2, .03)); MU.append((v(44), v(44, 2), F3 / 'packs/dsi.opus', 12, -31, .2, .05))
    MU.append((v(45), f_45 := v(45, 2) + .1, F3 / 'packs/dsi.opus', 20, -31, .2, .05)); MU.append((v(46), v.fin(46, 2), F3 / 'packs/dsi.opus', 30, -31, .2, .05))
    MU.append((v(48), v.fin(48), F3 / 'packs/miitomo.opus', 0, -31, .3, .3)); MU.append((v(50), v.fin(51), F3 / 'packs/miitomo.opus', 20, -31, .3, .4))
    # subtitulos; el del taco final se queda lo que dura el pitido
    su = subtitulos(v)
    C.extend(su)
    return v, C, S, MU
