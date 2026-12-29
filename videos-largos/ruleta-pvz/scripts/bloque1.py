"""Bloque 1 (escenas 1-10): la entrada en frio y el 1-8, intento 1."""
from base_ruleta import *

def monta():
    v = Voz('b1', pre={1: .05, 3: .15, 4: .1, 9: .1}, post={1: 1.45, 2: .25, 3: .3, 4: 1.1, 5: .55, 6: .35, 7: .55, 8: .6, 9: .55, 10: 1.1},
            extra={(3, 2): 1.0, (3, 3): .75, (3, 4): .6, (10, 2): 1.9, (8, 2): .15})
    C, S, MU = [], [], []
    A = lambda *a, **k: C.append(Capa(*a, **k))
    def s(t, n, db=-19, ini=0, d=None): S.append((t, sfx(n) if not isinstance(n, Path) else n, db, ini, d))
    def juego(p, anclas, cam=None, blur=False, ex=None, t0=None, t1=None, ef=None, libre=False):
        t0 = anclas[0][0] if t0 is None else t0; t1 = anclas[-1][0] if t1 is None else t1
        A(t0, t1, Toma(p, anclas, t0, blur), quieto() if blur else camara(cam or [(t0, L)], t0, ex, libre), z=0, nombre='juego', efecto=ef)
    def g(t0, t1, n, x=235, lado=-1, alto=900, y=1010, **k): A(t0, t1, girasol(n, alto), vivo(x, y, lado, **k), z=40, nombre='girasol'); s(t0, 'whoosh', -27)
    def rot(t0, t1, txt, x, y, tam=110, col=(255, 225, 53), snd='pop-sfx', borde=(0, 0, 0), rr=0, fondo_=None): A(t0, t1, rotulo(txt, tam, col, borde, 12, fondo=fondo_, rot=rr), pop(x, y), z=50, nombre='rotulo'); snd and s(t0, snd, -22)
    rojo = Image.new('L', (96, 54)); ImageDraw.Draw(rojo).ellipse((-6, -8, 102, 62), fill=255); rojo = rojo.filter(ImageFilter.GaussianBlur(9)).resize((1920, 1080)).point(lambda q: 255 - q)
    vin = Image.new('RGBA', (1920, 1080), (190, 0, 0, 0)); vin.putalpha(rojo); vin = Fija(vin)
    late = lambda per: (lambda lt, d: (960, 540, 1, .35 + .45 * abs(math.sin(math.pi * lt / per))))

    # 1 ---- en frio: el Gargantuar en la puerta (corta justo ANTES de plantar)
    e = v.fin(1, 4) + .12
    juego('5c', [(0, 547.6), (v(1, 3), 556.6), (e, 560.8)], [(0, L)], ex=sacude(v(1, 0, 1), 14))
    A(0, e, vin, late(.8), z=20); s(.05, 42, -21, 1.3, 5.05); s(5.6, 42, -21, 1.3, e - 5.6)
    g(v(1, 1), v(1, 2) - .05, 'susto', x=1660, lado=1, tiembla=4)
    A(v(1, 2) + .25, v(1, 3) + .1, M.recuadro(118, 150, (255, 225, 40), 9), pop(BAR_X[3] * 1.25, 62 * 1.25), z=45); s(v(1, 2) + .25, 'pop-sfx', -22)
    rot(v(1, 3) + .05, v.fin(1, 3) + .25, '2 SEGUNDOS', 1330, 420, 150, (255, 60, 50))
    # rebobinar
    r1 = v.fin(1)
    def vhs(im, lt):
        a = np.asarray(im).copy(); q = np.random.default_rng(int(lt * 30))
        for _ in range(7):
            y = int(q.integers(0, 850)); h = int(q.integers(8, 40)); a[y:y + h] = np.roll(a[y:y + h], int(q.integers(-150, 150)), 1)
        for _ in range(3): y = int(q.integers(0, 860)); a[y:y + 3] = 235
        return Image.fromarray(a)
    A(e, r1, Toma('5c', [(e, 560.7), (r1, 505.0)], e, rev=True), camara([(e, L)], e), z=0, nombre='juego', efecto=vhs)
    im = Image.new('RGBA', (330, 200)); d = ImageDraw.Draw(im)
    for x in (20, 160): d.polygon([(x + 130, 20), (x + 130, 180), (x, 100)], fill=(255, 255, 255), outline=(0, 0, 0), width=8)
    A(e, r1, Fija(im), pop(960, 500), z=50); s(e, 54, -15)

    # 2 ---- presentacion
    a, b = v(2), v.fin(2)
    A(a, b, Fija(fondo('dia')), zoom(1.0, 1.08), z=0, nombre='fondo'); C.append(flash(a))
    t = v(2, 1, 3)
    A(a, t, girasol('saluda', 1000), vivo(960, 640), z=40, nombre='girasol'); s(a, 'whoosh', -26)
    rot(v(2, 0, 2) - .05, t, 'ZonGirasol', 960, 160, 170)
    giro = [(t - .1, v.fin(2) + .1, None, 4.5)]
    A(t, b, Ruleta(t, giro, 900), desliza((2500, 545), (1370, 545), t=.45), z=10, nombre='ruleta'); A(t + .3, b, flecha(120), pop(1370, 85), z=12); s(t, 'whoosh-sfx-2', -23)
    A(t, v(2, 3), girasol('risa', 960), vivo(430, 650), z=40, nombre='girasol')
    rot(v(2, 2) + .05, v(2, 2, 4) + .1, '5 NIVELES', 1370, 545, 120, fondo_=(20, 30, 60, 235))
    t = v(2, 3); A(t, v(2, 4), girasol('pulgares', 960), vivo(430, 650), z=40, nombre='girasol')
    A(t + .1, v(2, 4) + .1, carta('Girasol', 420), pop(1370, 500), z=30); rot(t + .5, v(2, 4) + .1, 'SIEMPRE', 1370, 780, 100)
    A(v(2, 4), b, girasol('encoge', 960), vivo(430, 650), z=40, nombre='girasol'); rot(v(2, 4) + .4, b, '+1 QUE ATAQUE', 1370, 545, 88, fondo_=(20, 30, 60, 235))
    MU.append((a, v.fin(3), F3 / 'packs/mii.opus', 0, -31, .2, .5))

    # 3 ---- ruleta larga
    a = v(3); fin_r = v(3, 5) - .1; k = [v(3, i, 0) for i in (2, 3, 4)]
    A(a, fin_r, Fija(fondo('dia')), quieto(), z=0, nombre='fondo'); s(a, 'transition-sfx', -24)
    pl = ['Cactus', 'Melonpulta', 'Seta congelada']; ini = [v(3, 1), k[0] + .75, k[1] + 1.55]
    RU = Ruleta(a, [(ini[0], k[0] - .05, pl[0], 4), (ini[1], k[1] - .05, pl[1], 1), (ini[2], k[2] - .05, pl[2], 2)], 980)
    A(a, fin_r, RU, quieto(560, 555), z=10, nombre='ruleta'); A(a, fin_r, flecha(130), quieto(560, 62), z=12)
    rot(a, v(3, 1) + .2, '1-8', 1400, 540, 330, snd='vine-boom')
    for i, (p, t) in enumerate(zip(pl, k)):
        s(ini[i], 'spin-sfx', -21, 0, k[i] - ini[i]); s(t, 29, -20)
        X = 1200 + 262 * i
        def an(lt, d, X=X):
            if lt < .5: q = ease_out(lt / .22); return 1420, 420, .4 + 1.15 * q, min(1, lt * 9)
            q = ease_in_out((lt - .5) / .3); return 1420 + (X - 1420) * q, 420 + 60 * q, 1.55 - .55 * q, 1
        A(t, fin_r, carta(p, 330), an, z=30 + i)
        lines = p.upper().replace(' ', '\n'); A(t + .8, fin_r, rotulo(lines, 40 if ' ' not in p else 38, (255, 255, 255), grosor=8), pop(X, 725), z=30)
    a = fin_r; b = v.fin(3)
    juego('1a', [(a, 19.3), (a + 2.2, 24.6), (b, 27.2)], [(a, L)]); s(a, 'whoosh', -24)
    for i in range(4, 10): t = a + 2.35 + .09 * (i - 4); A(t, b, equis(), pop(BAR_X[i] * 1.25, 78), z=30); s(t, 'pop-sfx', -28)
    rot(a + 2.6, b - .02, 'RELLENO: NO CUENTAN', 1290, 215, 56, (255, 90, 80), snd=None)
    A(v(3, 5) + .1, a + 2.3, carta('Seta congelada', 400), pop(1600, 520), z=30); rot(v(3, 5, 9), a + 3.6, 'Zzz', 1700, 300, 130, (150, 220, 255), rr=12)
    g(v(3, 6) - .05, b, 'facepalm', x=1660, lado=1)

    # 4 ---- el del cono y la Melonpulta
    a, b = v(4), v.fin(4); cae = v(4, 3) - .1
    juego('1a', [(a, 116.2), (v(4, 1), 118.0), (v(4, 2), 119.1), (cae, 120.2), (v.fin(4, 3), 120.75), (b, 131.0)],
         [(a, L), (v(4, 1) - .1, L), (v(4, 1) + .4, (1.6, 700, 380)), (v.fin(4, 4), (1.6, 640, 380)), (v.fin(4, 4) + .5, L)], ex=sacude(cae))
    g(v(4, 2), v.fin(4, 2) + .15, 'susto', x=1690, lado=1, tiembla=5)
    s(cae, 34, -15); rot(v(4, 3, 2), v.fin(4, 3) + .25, '-300 SOLES', 1000, 300, 170, (255, 60, 50), snd='coconut-sfx')
    s(v.fin(4, 4) + .02, 71, -19, 0, 2.2); g(v.fin(4, 4) + .1, b, 'facepalm')

    # 5 ---- la seta dormida
    a, b = v(5), v.fin(5); z1, z2 = v(5, 1), v(5, 2)
    juego('1a', [(a, 132.2), (v(5, 0, 5), 134.75), (z1, 135.0), (z2, 135.85), (v(5, 3), 136.45), (b, 138.4)], [(a, L), (z1 - .2, L), (z1 + .1, (2.1, 830, 200)), (v.fin(5, 2), (2.1, 830, 200)), (v.fin(5, 2) + .3, L)])
    for i in range(3): rot(z1 + .15 + .3 * i, z2 + .2, 'Z', 1010 + 75 * i, 330 - 90 * i, 90 + 26 * i, (150, 220, 255), snd=None, rr=10)
    s(v(5, 2, 3), 34, -15)
    rot(v(5, 3) + .1, v.fin(5, 3), '-75 SOLES', 1130, 330, 150, (255, 60, 50), snd='coconut-sfx')
    A(v.fin(5, 3) - .55, b, marco(F3 / 'mem/8503_311.png', 560), pop(1450, 500), z=45, nombre='meme'); s(v.fin(5, 3) - .55, 'awkward', -23, 0, 1.0)
    rot(z1 + .35, b, 'SIESTAS: 1', 310, 230, 78, (150, 220, 255), snd='minecraft-xp', fondo_=(20, 30, 60, 225))

    # 6 ---- el del cubo se come la Melonpulta
    a, b = v(6), v.fin(6)
    juego('1a', [(a, 188.2), (b, 196.6)], [(a, L), (a + .5, L), (a + 1.2, (1.6, 720, 337)), (b, (1.6, 680, 380))])
    for t in (a + .5, a + 1.5, v(6, 1) + 1.4, v(6, 2) + .2): s(t, 34, -19)
    g(v(6, 2) - .1, b, 'encoge', x=1690, lado=1)

    # 7 ---- oleada y otra siesta
    a, b = v(7), v.fin(7); t = v(7, 2)
    juego('1a', [(a, 199.3), (v(7, 0, 4), 200.35), (t + .1, 201.15), (v.fin(7, 3), 203.6), (b, 204.4)], [(a, L), (t, L), (t + .35, (1.9, 720, 470)), (v.fin(7, 3) - .5, (1.9, 720, 470)), (v.fin(7, 3), L)], ex=sacude(v(7, 0, 4) + .1, 20))
    s(v(7, 0, 0), 5, -22, 0, 1.2); g(v(7, 1), t - .02, 'susto', tiembla=5)
    rot(t + .5, b, 'SIESTAS: 2', 310, 230, 78, (150, 220, 255), snd='minecraft-xp', fondo_=(20, 30, 60, 225))
    t = v(7, 3, 5)
    A(t, b, M.Video(F3 / 'mem/8494_007.mov', .2, 2.7, (1100, 720), crop='820:536:290:184', alfa=True, ajuste='estirar', filtro='eq=gamma=1.35'), desliza((2500, 590), (1420, 590)), z=45, nombre='meme', efecto=opaco)
    s(t, F3 / 'mem/8494_007.wav', -21, 0, b - t)

    # 8 ---- el chocolate: partida entera arriba para no tapar el aviso
    a, b = v(8), v.fin(8); t = v(8, 1, 7)
    juego('1a', [(a, 261.3), (v(8, 1), 263.4), (t, 264.8), (b, 268.45)], blur=True)
    A(v(8, 1) + .3, t + .3, flecha_a(230, -35), temblor(quieto(1000, 330), 0, 9, 8), z=30); s(v(8, 1) + .3, 'pop-sfx', -22)
    s(t - .1, 'minecraft-xp', -21); s(v(8, 3) + .15, 48, -18, 0, 1.1)
    g(v(8, 2), b, 'brazos', x=190, lado=-1, alto=560, y=1155)

    # 9 ---- girasoles de barrera
    a, b = v(9), v.fin(9)
    juego('1a', [(a, 315.4), (a + 1.1, 317.6), (b, 333.6)], [(a, L), (a + .5, (1.55, 1000, 348)), (v(9, 1), (1.55, 1000, 348)), (v(9, 1) + .5, L)])
    A(a + .7, a + 2.3, flecha_a(230, 60), temblor(quieto(815, 470), 0, 9, 8), z=30)
    rot(a + 1.6, v(9, 1), 'x3', 1720, 160, 120, (255, 255, 255), snd=None)
    g(v(9, 1) - .1, b, 'facepalm'); s(v(9, 1) + .1, 14, -20)
    MU.append((v(4), v.fin(8), F3 / 'packs/miitomo.opus', 0, -32, .4, .6)); MU.append((a, v.fin(9), F3 / 'packs/wii.opus', 0, -31, .3, .3))

    # 10 --- derrota
    a, b = v(10), v.fin(10); yd = v.fin(10, 1) + .12; t = v(10, 2) - .15
    J = (1.25, 815, 432)
    juego('1a', [(a, 358.6), (v(10, 0, 3), 360.4), (yd, 364.6)], [(a, L), (a + .3, (1.9, 450, 284)), (v.fin(10, 0), (1.9, 450, 400)), (v(10, 1), J), (yd, J)], libre=True)
    s(v(10, 0, 3), 'thud', -18)
    juego('1a', [(yd, 368.6), (b, 372.0)], [(yd, J)], ef=lambda im, lt: im.convert('L').convert('RGB').point(lambda q: int(q * .45)))
    A(yd, t, M.Video(F3 / 'mem/8494_020.mov', .5, 4.5, (1920, 360), crop='640:120:320:330', alfa=True, ajuste='estirar', filtro=None), fundido(zoom(1.0, 1.12, 960, 540), .15, .1), z=45, nombre='meme', efecto=rojo_sangre)
    s(yd, F3 / 'mem/8494_020.wav', -17, 0, t - yd)
    A(t, b, girasol('enfado', 1020), vivo(960, 660, tiembla=3), z=40, nombre='girasol'); s(t, 'whoosh', -24)
    rot(v(10, 2, 1), v(10, 3), '1 NIVEL · 1 DERROTA', 960, 110, 100, (255, 60, 50)); s(v(10, 3) + .1, 'vine-boom', -19)
    C.extend(subtitulos(v))
    return v, C, S, MU
