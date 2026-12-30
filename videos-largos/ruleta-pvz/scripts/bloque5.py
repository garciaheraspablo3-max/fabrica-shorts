"""Bloque 5 (escenas 42-57): el 5-8 en el tejado. Las plantas las elige el: nunca salen de la ruleta."""
from base_ruleta import *

def monta():
    v = Voz('b5', pre={42: .15, 47: .3, 52: .5, 56: 4.3, 57: .15}, post={42: .3, 43: .45, 44: .3, 45: 1.0, 46: .45, 47: 1.2, 48: .5, 49: .5, 50: .35, 51: .6, 52: .35, 53: 1.2, 54: .5, 55: .5, 56: 1.9, 57: 2.6},
            extra={(42, 2): .9, (42, 3): .25, (42, 4): .95, (44, 3): .25, (46, 3): 1.5, (48, 3): .9, (42, 5): .3, (49, 1): .1, (53, 1): .25, (55, 1): .4, (55, 2): .45, (55, 3): .35, (55, 4): .5, (55, 5): .45, (56, 1): 1.95, (56, 2): .15, (57, 3): .25, (57, 6): .2})
    C, S, MU, A, s, juego, g, rot, poses, tirada = kit(); vin = vineta()

    # 42 --- la ruleta arranca, scratch, se apaga como una tele; elige el
    a = v(42); off = v(42, 3) + .42; on = v(42, 4) - .12; sel = v(42, 5) - .2; b = v.fin(42)
    A(a, off + .33, Fija(fondo('tejado', .8)), quieto(), z=0, nombre='fondo'); s(a, 'transition-sfx', -24)
    gi = v(42, 1)
    A(a, off + .33, Ruleta(a, [(gi, off - .2, None, 6)], 760, ini='Trébol'), quieto(1480, 495), z=10, nombre='ruleta'); A(a, off + .33, flecha(110), quieto(1480, 109), z=12, nombre='flecha')
    rot(v(42, 0, 4), gi + .1, '5-8', 800, 470, 230, snd='vine-boom')
    poses([(a, 'pulgares'), (v(42, 2) - .1, 'brazos')], off + .33)
    s(v(42, 3) - .02, 55, -14)
    def tele(lt):
        im = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im); u = lt / .2
        if u < 1: h = 540 * (1 - ease_out(u)) + 4; d.rectangle((0, 0, 1920, 540 - h), fill=(0, 0, 0, 255)); d.rectangle((0, 540 + h, 1920, 1080), fill=(0, 0, 0, 255)); d.rectangle((0, 540 - h, 1920, 540 + h), fill=(255, 255, 255, int(200 * u)))
        else:
            d.rectangle((0, 0, 1920, 1080), fill=(0, 0, 0, 255)); q = 1 - min(1, (lt - .2) / .13)
            if q > 0: d.rectangle((960 - 960 * q, 537, 960 + 960 * q, 543), fill=(255, 255, 255, 255))
        return im
    A(off, on, Dibujo(tele), quieto(), z=90, nombre='tele'); s(off, 'thud', -20)
    A(on, sel, Fija(fondo('noche', .8)), quieto(), z=0, nombre='fondo'); A(on, sel, Fija(rueda(False, 760)), quieto(1480, 495), z=10, nombre='ruleta')
    A(on, sel, girasol('brazos', 820), cambia(270, 640), z=40, nombre='girasol'); s(on, 46, -20, 0, .4)
    rot(v(42, 4, 6) - .05, sel, 'ELIJO\nYO', 800, 470, 180)
    q = [v(42, 5, 0), v(42, 5, 1), v(42, 5, 2), v(42, 6, 1)]
    juego('5a', [(sel, 26.0), (b, 26.0 + b - sel)], [(sel, L)]); C.append(flash(sel, .15, .5))
    rot(sel + .1, sel + 4.9, 'ELEGIDAS\nA DEDO', 250, 330, 50, (255, 255, 255), snd=None, rr=-4, fondo_=(200, 40, 30, 235))
    for t, i in zip(q, (1, 3, 4, 5)): A(t, b, M.recuadro(108, 146, (255, 225, 40), 9), pop(BAR_X[i] * 1.25, 78), z=45); s(t, 'pop-sfx', -21)
    g(v(42, 7) - .05, b, 'encoge')

    # 43 --- todo de coles
    a, b = v(43), v.fin(43); t = v(43, 2) - .05
    juego('5a', [(a, 158), (b, 288)], [(a, L)]); s(a, 'bongo-run', -18, 0, 2.4)
    for i in range(14): s(a + .3 + .34 * i, 51, -23)
    A(v(43, 2), v(43, 3) + .5, marco(F3 / 'mem/8503_179.png', 380), pop(1500, 480), z=45, nombre='meme'); s(v(43, 2), 3, -15, 0, 1.6)
    g(v(43, 3, 6), b, 'risa', alto=860)

    # 44 --- aparece el Gargantuar: barra de jefe final
    a, b = v(44), v.fin(44); t = v(44, 1); ap = v(44, 3); hit = v.fin(44, 3) - .35
    juego('5a', [(a, 292.0), (t, 293.6), (v(44, 2), 295.6), (ap, 300.8), (hit, 302.95), (v(44, 5), 304.6), (b, 306.4)],
         [(a, L), (t, L), (t + .5, (1.7, 1300, 420)), (v(44, 2) + .5, (1.7, 1300, 440)), (ap, L), (ap + .3, (1.45, 1150, 372)), (v(44, 5) - .1, (1.45, 1150, 372)), (v(44, 5) + .2, (1.7, 1290, 400)), (b, (1.8, 1290, 400))], ex=sacude(hit))
    s(v(44, 2), 'vine-boom', -14); s(hit, 53, -12, 0, 1.0)
    g(v(44, 5) + .05, b, 'susto', tiembla=5, x=230)

    # 45 --- el Jalapeno para el pequenito
    a, b = v(45), v.fin(45); f = v(45, 2) + .1
    juego('5a', [(a, 315.6), (v(45, 1), 317.9), (f, 319.15), (v.fin(45, 2), 320.4), (b, 321.6)], [(a, L)], ex=sacude(f, 34, .6))
    A(v(45, 1) - .25, f - .05, M.recuadro(150, 180, (255, 40, 40), 11), pop(930, 762), z=30, nombre='recuadro'); s(v(45, 1) - .25, 'pop-sfx', -20)
    s(f, 'explosion-2', -14); C.append(flash(f, .25)); g(v.fin(45, 2) + .15, b, 'facepalm')

    # 46 --- la Apisonaflor que mira
    a, b = v(46), v.fin(46); gr = v.fin(46, 2)
    juego('5a', [(a, 423.2), (v(46, 1), 426.2), (gr, 430.0), (v(46, 3), 434.2), (b, 439.5)], [(a, L), (a + .7, L), (a + 1.2, (1.7, 1000, 318)), (gr, (1.9, 1040, 284)), (b, L)])
    A(v(46, 0, 5), v.fin(46, 0) + .1, flecha_a(230, 200), temblor(quieto(1330, 520), 0, 9, 8), z=30); s(v(46, 0, 3), 51, -18); s(v(46, 0, 5), 'pop-sfx', -21)
    s(gr + .1, 26, -19, 0, 2.6)
    g(v(46, 3), b, 'enfado', x=235)

    # 47 --- marcador
    a, b = v(47), v.fin(47)
    juego('5a', [(a - .02, 463.0), (b, 465.3)], [(a, (1.25, 815, 432))], t0=a, ef=lambda im, lt: im.point(lambda q: int(q * .55))); s(a + .1, 38, -15, 0, 1.7)
    m = Image.new('RGBA', (1300, 330)); d = ImageDraw.Draw(m); d.rounded_rectangle((0, 0, 1299, 329), 40, fill=(18, 22, 40, 245), outline=(255, 255, 255), width=8)
    for x, n, p_, c in ((325, 'GIGANTES', '1', (120, 220, 120)), (975, 'GIRASOLES', '0', (255, 225, 53))):
        d.text((x, 75), n, font=fuente(74), fill=c, anchor='mm'); d.text((x, 215), p_, font=fuente(190), fill=(255, 255, 255), anchor='mm')
    d.text((650, 215), '-', font=fuente(150), fill=(255, 255, 255), anchor='mm')
    A(a + .1, b, Fija(m), pop(960, 480), z=48, nombre='marcador')

    # 48 --- la maceta vacia: Gargantuar y maceta dentro del cuadro
    a, b = v(48), v.fin(48); K = (1.25, 1000, 432); h = v(48, 3) - .05
    juego('5b', [(a, 190.4), (h, 194.4), (b, 197.4)], [(a, K)], ex=sacude(h, 30))
    rot(a, v(48, 1), 'INTENTO 2', 330, 260, 90, (255, 255, 255)); s(v(48, 2) - .05, 'coconut-sfx', -15); s(h, 53, -12, 0, .9); s(h + .05, 18, -17)
    A(v(48, 2) - .05, h, flecha_a(210, 197), temblor(quieto(1412, 868), 0, 9, 6), z=30, nombre='flecha'); rot(v(48, 2) - .05, h, 'VACÍA', 1700, 790, 110, snd=None)
    g(v(48, 3, 3), b, 'piensa_a', x=235)

    # 49 --- este iba bien
    a, b = v(49), v.fin(49); c1 = v(49, 2) - .08; c2 = v(49, 3) - .05; c3 = v(49, 4) - .08
    juego('5b', [(a, 301.0), (v(49, 1), 303.7), (c1, 308.6)], [(a, L), (v(49, 1) - .2, L), (v(49, 1) + .2, (1.6, 700, 520))]); s(v(49, 1) + .12, 53, -14, 0, .9); s(c1 - .45, 'thud', -15)
    g(a, v(49, 1) - .1, 'pulgares')
    juego('5b', [(c1, 335.1), (c2, 337.6)], [(c1, L)], ex=sacude(c1 + .1, 30)); s(c1 + .05, 'explosion-2', -17, 0, 1.6); C.append(flash(c1 + .03, .2))
    juego('5b', [(c2, 340.0), (c3, 342.2)], [(c2, L)]); rot(c2 + .1, c3, '¡CASI!', 250, 270, 105, (120, 255, 120))
    juego('5b', [(c3, 366.6), (v(49, 5), 370.2), (v(49, 6), 374.8), (b, 381.2)], [(c3, L), (v(49, 6), L), (v(49, 6) + .5, (1.25, 815, 432))])
    q5 = v(49, 5) + 1.4
    A(c3 + .3, q5, M.recuadro(190, 250, (255, 235, 40), 12), lambda lt, d: (float(np.interp(c3 + .3 + lt, [c3 + .3, v(49, 5), q5], [630, 553, 458])), 775, 1, 1), z=30); s(c3, 'wrong-answer', -20); s(c3 + .55, 'pop-sfx', -21)
    rot(v(49, 5, 6), v(49, 6), 'EL\nBECARIO', 250, 270, 88, (255, 255, 255)); s(v(49, 6) + .5, 38, -15, 0, 1.6)
    g(v(49, 6), b, 'enfado', tiembla=4)

    # 50 --- macetas vacias
    a, b = v(50), v.fin(50)
    juego('5c', [(a, 11.3), (v(50, 1), 12.6), (b, 33.0)], [(a, L), (v(50, 1), L), (v(50, 1) + .5, (1.5, 640, 504)), (b, L)])
    for i in range(8): s(v(50, 1) + .22 * i, 51, -21)
    rot(a, v(50, 1), 'INTENTO\n3', 250, 270, 88, (255, 255, 255)); g(v(50, 2), b, 'piensa_b')

    # 51 --- el logro del propio juego, a pantalla completa y sin nada encima
    a, b = v(51), v.fin(51); t = v(51, 1, 3)
    juego('5c', [(a, 445.9), (a + .4, 446.3), (t, 448.45), (v(51, 2) - .1, 451.1), (b, 453.0)], [(a, L)]); s(a + .3, 'explosion-2', -20, 0, 1.5)
    s(t, F3 / 'mem/8494_021.wav', -18, 0, 2.0)
    g(v(51, 2), b, 'encoge', x=235)

    # 52 --- ultima oleada (sin musica, latidos)
    a, b = v(52), v.fin(52); ba, dg, ar = v(52, 1), v(52, 2), v(52, 3)
    G2 = (1.45, 1240, 380)
    juego('5c', [(a, 484.35), (ba - .1, 489.3), (dg, 492.0)], [(a, L), (ba, (1.32, 790, 410)), (dg, (1.32, 830, 410))])
    juego('5c', [(dg, 500.0), (ar, 502.3), (b, 507.8)], [(dg, G2)])
    A.real('5c', 487.9, 1.5, -12)
    for i, t in enumerate((ba, ba + .25, ba + .5)): s(t, 66, -20)
    s(dg, 'vine-boom', -14); s(dg + .55, 52, -16)
    for t, t2, g_, x0, x1, y in ((ar, ar + .9, 0, 958, 912, 440), (ar + .9, b - .1, 180, 1530, 1478, 850)):     # pegadas al borde de cada Gargantuar, y avanzan con el
        A(t, t2, flecha_a(230, g_), lambda lt, d, x0=x0, x1=x1, y=y: (x0 + (x1 - x0) * lt / d + 7 * math.sin(lt * 9), y, 1, 1), z=30, nombre='flecha'); s(t, 'pop-sfx', -19)
    g(v(52, 3, 4), b, 'susto', x=235, tiembla=5)
    x = a
    while x < v(54): d = min(5.05, v(54) - x); s(x, 42, -24, 1.3, d); x += 5.55

    # 53 --- jalapeno en medio
    a, b = v(53), v.fin(53); f = v(53, 0, 3)
    juego('5c', [(a, 511.3), (f, 512.75), (v.fin(53, 0), 513.9), (b, 518.6)], [(a, L), (v(53, 1) - .1, L), (v(53, 1) + .15, (1.6, 1180, 380)), (b, (1.7, 1180, 420))], ex=sacude(f, 30))
    s(f, 'explosion-2', -12, 0, 2.2); C.append(flash(f, .2)); s(v(53, 1), 55, -18)
    A.negro(v.fin(53, 2) + .08, b - v.fin(53, 2) - .08, F3 / 'mem/8503_224.png', 16, -13)

    # 54 --- apisonaflor al ultimo
    a, b = v(54), v.fin(54)
    juego('5c', [(a, 529.0), (v(54, 0, 4), 531.55), (v(54, 1), 532.4), (b, 536.4)], [(a, L)], ex=sacude(v(54, 0, 4)))
    s(v(54, 0, 4), 53, -13, 0, .8); s(v(54, 1) - .05, 'dun-dun-duuuunnnn', -17, 0, 2.6)

    # 55 --- que llega: latidos cada vez mas rapidos, zoom lento
    a, b = v(55), v.fin(55)
    juego('5c', [(a, 546.4), (v(55, 1), 549.6), (v(55, 2), 553.0), (v(55, 4), 558.0), (b, 560.7)], [(a, L), (v(55, 2), L), (b, (1.55, 0, 864))], libre=True)
    n = 0; x = a
    while x < b - .15: s(x, F3 / 'sfx/latido1.wav', -17 + 3 * (x - a) / (b - a)); x += .95 - .55 * (x - a) / (b - a)
    A(a, b, vin, lambda lt, d: (960, 540, 1, (.15 + .75 * lt / d) * (.75 + .25 * math.sin(lt * (6 + lt)))), z=20)
    g(v(55, 2), v(55, 4) - .1, 'susto', tiembla=7)
    rot(v(55, 4, 1) - .05, b, 'QUEDA 1', 1660, 280, 104, (255, 60, 50), snd=None)

    # 56 --- LA JUGADA: camara lenta y silencio total; al aplastarlo, golpe y voz
    a, b = v(56), v.fin(56); hit = v(56, 0) - .14; Z = (1.55, 0, 864)
    A(a, hit, Toma('5c', [(a, 560.7), (a + .35, 560.88), (hit, 562.72)], a), camara([(a, Z), (hit - .9, (1.95, 0, 800)), (hit, (2.1, 0, 780))], a, None, True), z=0, nombre='juego')
    juego('5c', [(hit, 562.72), (b, 571.6)], [(hit, (2.1, 0, 780)), (hit + .9, (1.7, 0, 700)), (v(56, 1), L)], ex=sacude(hit, 46, .7), libre=True)
    C.append(flash(hit, .22, .9)); s(hit, 'thud', -11); s(hit + .01, 'vine-boom', -13)
    g(v(56, 1), v(56, 2) + .1, 'brazos'); g(v(56, 2) + .1, b, 'pulgares')
    t = v(56, 2) + .3
    A(t, b, M.Video(F3 / 'mem/8495_095.mov', .0, 4.4, (1280, 330), crop='900:232:190:230', alfa=True, ajuste='estirar'), quieto(860, 330), z=48, nombre='meme', efecto=opaco); s(t, 40, -18, 0, 6.5)

    # 57 --- cierre: detras, un trocito de cada nivel; la ruleta apagada solo al pedir plantas y se enciende sola
    a, b = v(57), v.fin(57); ru = v(57, 6, 3) - .05; luz = v.fin(57, 8) + .35
    cl = [('1b', 232.5), ('2', 226), ('3b', 394.5), ('4', 296), ('5c', 513.2)]; d = (ru - a) / len(cl)
    for i, (p, q) in enumerate(cl): juego(p, [(a + i * d, q), (a + (i + 1) * d, q + d * 1.25)], [(a + i * d, L)], ef=oscuro(.6))
    s(a, 'transition-sfx', -25)
    poses([(a, 'susto'), (v(57, 1), 'encoge'), (v(57, 2), 'risa'), (v(57, 3), 'piensa_a'), (v(57, 4), 'brazos'), (v(57, 5), 'pulgares'), (v(57, 6), 'piensa_b'), (v(57, 7), 'risa'), (v(57, 8), 'saluda'), (luz, 'susto')], b)
    A(v(57, 1) + .15, v(57, 3, 5) - .02, panel([('5 NIVELES', (120, 255, 120)), ('4 DERROTAS', (255, 90, 70)), ('1  TRAMPA', (255, 225, 53))], 140), pop(1200, 440), z=48, nombre='marcador'); s(v(57, 1) + .15, 'pop-sfx', -22)
    rot(v(57, 3, 5), v(57, 5, 3), '¿ESTO ES\nGANAR?', 1200, 440, 150)
    A(v(57, 5, 3) + .05, v(57, 6) + .3, panel([('VALE', (120, 255, 120)), ('NO VALE', (255, 90, 70))], 150), pop(1200, 440), z=48, nombre='marcador'); s(v(57, 5, 3), 'pop-sfx', -22)
    A(ru, b, Fija(fondo('noche', .95)), quieto(), z=1, nombre='fondo')
    A(ru, b, Ruleta(ru, [(luz, b + 1.5, None, 3)], 760, luz=lambda t: t >= luz, ini='Trébol'), quieto(1480, 495), z=10, nombre='ruleta')
    rot(ru + .3, v(57, 8) - .02, '¿QUÉ\nMETO?', 800, 440, 120)
    s(luz, 46, -18, 0, .4); C.append(flash(luz, .2, .5))
    ga = v(44, 2)
    A.pista([(0, 'dsi', 0, 0), (off, None, 0, 0), (on, 'mii', 28, 0), (v(43), 'wii', 0, 0), (v(44), 'dsi', 12, 0), (ga, 35, 0, 0), (v(45), 'miitomo', 30, 0), (v(46), 'bob', 50, 0), (v(48), 'miitomo', 0, 0), (v(49), 'tenso', 0, 0), (c3, 'bob', 60, 0), (v(50), 'dsi', 50, 0), (v(51), 'miitomo', 20, 0), (v(52), 'tenso', 0, 1), (v(53), 35, 0, 1), (v(54), 'tenso', 8, 1), (v(55), 'tenso', 5, 1),
             (v(56) - .06, None, 0, 0), (v(56, 0) + 1.0, 69, 0, 0), (v(56, 2) + .3, None, 0, 0), (v(57), 'mii', 0, 0)], v.dur)
    # subtitulos; el del taco final se queda lo que dura el pitido
    su = subtitulos(v, {(48, 1): (520, 990), (48, 2): (520, 990), (49, 1): (1350, 990), (51, 0): (620, 785), (51, 1): (560, 785), (51, 2): (960, 785), 54: (560, 990), 55: (1380, 990), 56: (1330, 990), (56, 1): (1130, 990), (56, 2): (1075, 990)})
    C.extend(su)
    return v, C, S, MU
