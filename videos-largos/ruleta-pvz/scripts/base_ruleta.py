"""Piezas comunes del montaje de la ruleta: voz (x1,1 + pitidos), tomas de juego, camara, ruleta."""
import json, math, re, subprocess as sp, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
T = Path('/home/user/trabajo'); F3 = T / 'fase3'
sys.path.insert(0, str(T / 'pc/scripts'))
import motor as M
from motor import Capa, Fija, W, H, FPS, fuente, rotulo, imagen, pop, desliza, quieto, zoom, fundido, temblor, ease_out, ease_in_out

M.CLAVE = {x.lower() for x in "ZonGirasol ruleta cinco 1-8 5-8 Cactus Melonpulta Seta congelada 300 75 soles chocolate girasoles oleada Coltapulta Jalapeño Apisonaflor Comepiedras coles Gargantuar maceta macetas becario logro muérete borde perdido frutería Hielaguisantes Patatapum estrella desesporadora Lanzaguisantes Tripitidora 325 25 patata carnívora Trébol miedica nenúfar delfines delfín patos pato piscina niebla Humoseta Petacereza Repetidora Nuez hipnótica trampas Planterna cortacésped ganado discoteca cuatro trampa comentarios peores cono sandías".split()} - {'una'}
VEL = 1.1
P = {'1a': '1-8_intento1_DERROTA', '1b': '1-8_intento2_VICTORIA', '2': '2-8_VICTORIA', '3a': '3-8_intento1_DERROTA', '3b': '3-8_intento2_VICTORIA', '4': '4-8_VICTORIA', '5a': '5-8_intento1_DERROTA', '5b': '5-8_intento2_DERROTA', '5c': '5-8_intento3_VICTORIA'}
SR = 48000
# palabrotas que se tapan: (bloque, ini, fin en la voz original, pitido extra en segundos)
TACOS = {'b1': [(34.70, 34.95, 0)], 'b2': [(25.72, 26.50, 0), (51.79, 52.15, 0), (77.07, 77.355, 0)], 'b3': [(42.72, 42.965, 0), (52.47, 52.82, 0), (76.50, 76.80, 0)],
         'b4': [(57.03, 57.285, 0)], 'b5': [(42.60, 43.03, 0), (62.50, 62.79, 0), (99.44, 99.90, 1.75)]}
TAPADA = {'puta': 'p#@!', 'puto': 'p#@!', 'coño': 'c#@!', 'culo': 'c#@!', 'gilipollas': 'g#@!'}


def sfx(n):
    r = list((F3 / 'sfx').glob(f'sfx_{n:02d}_*.wav')) if isinstance(n, int) else [T / 'assets/sfx2' / f'{n}.mp3']
    assert r and r[0].exists(), n
    return r[0]


class Voz:
    """Coloca cada frase en la linea de tiempo. pre/post = aire antes/despues de la escena; extra[(esc,i)] = aire antes de la frase i."""

    def __init__(s, b, pre, post, extra):
        s.b = b
        F = json.load(open(F3 / f'voz/{b}_frases.json'))
        x = np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', str(F3 / f'voz/{b}.mp3'), '-af', f'atempo={VEL}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
        g = 10 ** ((-16.5 - M.lufs(str(F3 / f'voz/{b}.mp3'))) / 20)
        x = np.tanh(x * g / .9) * .9
        t, s.esc, s.fr, trozos, s.pit = 0.0, {}, [], [], []
        for k, f in enumerate(F):
            e = f['esc']
            nueva = k == 0 or F[k - 1]['esc'] != e
            if nueva:
                if k:
                    t += post.get(F[k - 1]['esc'], .1)
                    s.esc[F[k - 1]['esc']]['fin'] = t
                s.esc[e] = dict(ini=t, f=[]); t += pre.get(e, .12)
            elif k:
                t += min((f['ini'] - F[k - 1]['fin']) / VEL, .2) + extra.get((e, len(s.esc[e]['f'])), 0)
            a0 = f['ini'] - min(.06, (f['ini'] - F[k - 1]['fin']) / 2 if k else 0)
            z0 = f['fin'] + (min(.1, (F[k + 1]['ini'] - f['fin']) / 2) if k + 1 < len(F) else .1)
            y = x[int(a0 / VEL * SR):int(z0 / VEL * SR)].copy()
            n = int(.012 * SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
            t0 = t - (f['ini'] - a0) / VEL
            for (p, q, ex) in TACOS[b]:
                if a0 <= p < z0:
                    i, j = int((p - a0) / VEL * SR), int((q - a0) / VEL * SR)
                    y[i:j] = 0
                    m = min(int(.004 * SR), i); y[i - m:i] *= np.linspace(1, 0, m)
                    s.pit.append((t0 + (p - a0) / VEL, t0 + (q - a0) / VEL + ex))
            trozos.append((t0, y))
            pal = [dict(w=w['w'], ini=t + (w['ini'] - f['ini']) / VEL, fin=t + (w['fin'] - f['ini']) / VEL) for w in f['pal']]
            for w in pal:
                for u, v in TAPADA.items(): w['w'] = w['w'].replace(u, v).replace('@!!', '@!')
            fin = t + (f['fin'] - f['ini']) / VEL
            r = dict(esc=e, txt=f['txt'], ini=t, fin=fin, palabras=pal)
            s.esc[e]['f'].append(r); s.fr.append(r); t = fin
        t += post.get(F[-1]['esc'], .1); s.esc[F[-1]['esc']]['fin'] = t; s.dur = t
        s.x = np.zeros(int((t + .5) * SR), np.float32)
        for t0, y in trozos:
            i = max(0, int(t0 * SR)); s.x[i:i + len(y)] += y[:len(s.x) - i]
        s.solo = s.x.copy()                       # voz sin pitidos (para comprobar que no se oye el taco)
        for a, z in s.pit:
            n = int((z - a) * SR); tt = np.arange(n) / SR
            b_ = .17 * np.sin(2 * np.pi * 1000 * tt); r = int(.004 * SR); b_[:r] *= np.linspace(0, 1, r); b_[-r:] *= np.linspace(1, 0, r)
            s.x[int(a * SR):int(a * SR) + n] += b_.astype(np.float32)

    def guarda(s, p, x=None):
        x = s.x if x is None else x
        sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', str(p)], input=x.tobytes(), check=True)

    def __call__(s, e, i=None, k=None):          # t de escena / frase / palabra
        if i is None: return s.esc[e]['ini']
        f = s.esc[e]['f'][i]
        return f['ini'] if k is None else f['palabras'][k]['ini']

    def fin(s, e, i=None): return s.esc[e]['fin'] if i is None else s.esc[e]['f'][i]['fin']


class Toma:
    """Tramo de partida con anclas [(t_video, t_partida)...]: cada accion cae en su palabra."""

    def __init__(s, p, anclas, t0, blur=False, rev=False):
        s.path = str(T / f'limpio/{P[p]}.mp4'); s.t0 = t0; s.blur = blur; s.rev = rev
        s.X = [a for a, _ in anclas]; s.Y = [b for _, b in anclas]
        s.a, s.z = min(s.Y), max(s.Y)
        v = max(abs((y1 - y0) / max(x1 - x0, 1e-3)) for x0, y0, x1, y1 in zip(s.X, s.Y, s.X[1:], s.Y[1:])) if len(s.X) > 1 else 1
        s.r = 60 if v < 2.5 else max(2, 60 / v * 1.0) if v < 6 else max(.4, 30 / v)
        s.proc = None; s.i = -1; s.u = None; s.mem = None

    def abre(s):
        s.proc = sp.Popen(['ffmpeg', '-v', 'error', '-ss', f'{s.a:.3f}', '-t', f'{s.z - s.a + .15:.3f}', '-i', s.path, '-vf', f'fps={s.r:.4f}', '-an', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], stdout=sp.PIPE, stderr=sp.DEVNULL)

    def lee(s):
        b = s.proc.stdout.read(1920 * 864 * 3)
        return np.frombuffer(b, np.uint8).reshape(864, 1920, 3) if len(b) == 1920 * 864 * 3 else None

    def __call__(s, lt):
        j = int(round((float(np.interp(s.t0 + lt, s.X, s.Y)) - s.a) * s.r))
        if s.proc is None and s.mem is None: s.abre()
        if s.rev:
            if s.mem is None:
                s.mem = []
                while (q := s.lee()) is not None: s.mem.append(q)
            q = s.mem[min(max(j, 0), len(s.mem) - 1)]
        else:
            while s.i < j:
                q = s.lee()
                if q is None: break
                s.u = q; s.i += 1
            q = s.u
        im = Image.fromarray(q)
        if s.blur:
            f = im.resize((96, 43), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)).resize((1920, 1080), Image.BICUBIC).point(lambda v: int(v * .6))
            f.paste(im, (0, 0)); return f
        return im

    def cerrar(s):
        if s.proc: s.proc.kill()
        s.proc = None; s.mem = None


L = (1.25, 768, 432); R = (1.25, 1152, 432)           # camara base: barra de plantas siempre entera


def camara(claves, t0, extra=None):
    """claves [(t, (zoom, fx, fy))]; se interpola suave y nunca se sale de la imagen (sin barras negras)."""
    ts = [t for t, _ in claves]

    def f(lt, d):
        t = t0 + lt
        if t <= ts[0]: z, x, y = claves[0][1]
        elif t >= ts[-1]: z, x, y = claves[-1][1]
        else:
            i = max(k for k in range(len(ts)) if ts[k] <= t)
            u = ease_in_out((t - ts[i]) / (ts[i + 1] - ts[i])); a, b = claves[i][1], claves[i + 1][1]
            z, x, y = [p + (q - p) * u for p, q in zip(a, b)]
        if extra:
            dx, dy, k = extra(t); z *= k
        else: dx = dy = 0
        hw, hh = 960 / z, 540 / z
        x = min(max(x + dx / z, hw), 1920 - hw); y = min(max(y + dy / z, hh), 864 - hh)
        return 960 + z * (960 - x), 540 + z * (432 - y), z, 1.0
    return f


def sacude(t_g, px=26, dur=.45):
    def f(t):
        x = t - t_g
        if 0 <= x < dur:
            k = px * (1 - x / dur); return k * math.sin(x * 97), k * math.cos(x * 71), 1 + .05 * (1 - x / dur)
        return 0, 0, 1
    return f


class Dibujo:
    def __init__(s, fn): s.fn = fn
    def __call__(s, lt): return s.fn(lt)
    def cerrar(s): pass


_g = {}
def girasol(n, alto):
    if (n, alto) not in _g:
        im = Image.open(F3 / f'gir/{n}.png'); im = im.resize((round(im.width * alto / im.height), alto), Image.LANCZOS)
        # borde blanco fino de pegatina + sombra: se separa del fondo
        c = Image.new('RGBA', (im.width + 50, im.height + 50)); c.paste(im, (25, 25))
        al = c.getchannel('A'); b = al.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1))
        s = Image.new('RGBA', c.size); s.putalpha(al.filter(ImageFilter.GaussianBlur(10)).point(lambda v: v // 2))
        w = Image.new('RGBA', c.size, (255, 255, 255, 0)); w.putalpha(b)
        _g[(n, alto)] = Fija(Image.alpha_composite(Image.alpha_composite(s, w), c))
    return _g[(n, alto)]


def vivo(cx, cy, lado=-1, tiembla=0, sale=.14):
    """Sube desde abajo, respira y (opcional) tiembla. Nunca queda cortado por un lado."""
    def f(lt, d):
        x = cx; y = cy + 700 * (1 - ease_out(lt / .22)) + 6 * math.sin(lt * 5.2)
        if tiembla: x += tiembla * math.sin(lt * 71); y += tiembla * math.cos(lt * 57)
        if sale and d - lt < sale: y += 800 * (1 - (d - lt) / sale) ** 2
        return x, y, 1 + .012 * math.sin(lt * 5.2 + 1), 1
    return f


def cambia(cx, cy, tiembla=0):
    """Cambio de pose en el sitio."""
    return lambda lt, d: (cx + tiembla * math.sin(lt * 71), cy + 6 * math.sin(lt * 5.2), .95 + .05 * ease_out(lt / .15) + .012 * math.sin(lt * 5.2), 1)


# ---------------------------------------------------------------- cartas y ruleta
_A = Image.open(F3 / 'car/a.png').convert('RGB'); _B = Image.open(F3 / 'car/b.png').convert('RGB')
def _panel(r, c): x = 400 + 14 + 76.3 * c; y = 180 + 6 + 102.3 * r; return _A.crop((round(x), round(y), round(x) + 70, round(y) + 99))
_D = Image.open(F3 / 'car/d.png').convert('RGB')
def _pn(r, c): x = 414 + 76.3 * c; y = 186 + 102.3 * r; return _D.crop((round(x), round(y), round(x) + 70, round(y) + 99))
def _barra(i): x = 400 + 113.5 + 73.5 * i; return _B.crop((round(x), 13, round(x) + 70, 111))
CARTA = {'Girasol': _panel(0, 1), 'Cactus': _barra(1), 'Seta congelada': _barra(2), 'Melonpulta': _barra(3), 'Petacereza': _panel(0, 2), 'Nuez': _panel(0, 3),
         'Hielaguisantes': _panel(0, 5), 'Planta carnívora': _panel(0, 6), 'Repetidora': _panel(0, 7), 'Trébol': _panel(3, 3), 'Humoseta': _barra(8), 'Seta miedica': _barra(5), 'Seta hipnótica': _barra(6)}
CARTA.update({'Patatapum': _pn(0, 4), 'Seta desesporadora': _pn(1, 0), 'Tripitidora': _pn(2, 2), 'Jalapeño': _pn(2, 4), 'Fruta estrella': _pn(3, 5), 'Lanzaguisantes': _pn(0, 0)})
ORDEN = ['Cactus', 'Petacereza', 'Trébol', 'Melonpulta', 'Humoseta', 'Hielaguisantes', 'Seta congelada', 'Nuez', 'Planta carnívora', 'Repetidora', 'Seta hipnótica', 'Seta miedica']
BAR_X = [547 + 73.6 * i for i in range(10)]            # centro de cada carta en la barra (px de partida)


def carta(n, alto=330):
    im = CARTA[n]; im = im.resize((round(im.width * alto / im.height), alto), Image.LANCZOS)
    c = Image.new('RGBA', (im.width + 24, im.height + 24)); ImageDraw.Draw(c).rounded_rectangle((0, 0, c.width - 1, c.height - 1), 16, fill=(255, 255, 255, 255))
    c.paste(im, (12, 12)); return Fija(c)


def _rueda(encendida, D=980, orden=None):
    orden = orden or ORDEN
    S = 2; d = D * S; im = Image.new('RGBA', (d, d)); g = ImageDraw.Draw(im); c = d / 2; N = len(orden); w = 360 / N
    g.ellipse((4, 4, d - 4, d - 4), fill=(92, 46, 14)); r = c - 58 * S / 2 - 10
    cols = [(247, 181, 0), (76, 175, 60), (226, 74, 51), (120, 72, 190)]
    for i in range(N):
        a = -90 - w / 2 + i * w; g.pieslice((c - r, c - r, c + r, c + r), a, a + w, fill=cols[i % 4], outline=(60, 28, 8), width=6)
    for i in range(24):
        a = math.radians(i * 15 + 7.5); x, y = c + (c - 24 * S / 2 - 8) * math.cos(a), c + (c - 24 * S / 2 - 8) * math.sin(a); q = 11 * S
        g.ellipse((x - q, y - q, x + q, y + q), fill=(255, 244, 170) if encendida else (110, 95, 70))
    for i, n in enumerate(orden):
        k = CARTA[n].crop((5, 14, 65, 75)).resize((132 * S, 134 * S), Image.LANCZOS); q = Image.new('RGBA', (148 * S, 150 * S)); m = Image.new('L', q.size)
        ImageDraw.Draw(q).rounded_rectangle((0, 0, q.width - 1, q.height - 1), 26, fill=(255, 255, 255, 255)); q.paste(k, (8 * S, 8 * S))
        q = q.rotate(-i * w, expand=True, resample=Image.BICUBIC); a = math.radians(-90 + i * w); rr = r * .73
        im.alpha_composite(q, (round(c + rr * math.cos(a) - q.width / 2), round(c + rr * math.sin(a) - q.height / 2)))
    q = 88 * S; g.ellipse((c - q, c - q, c + q, c + q), fill=(92, 46, 14)); q = 74 * S; g.ellipse((c - q, c - q, c + q, c + q), fill=(255, 204, 40))
    f = fuente(110 * S); bb = g.textbbox((0, 0), '?', font=f); g.text((c - (bb[0] + bb[2]) / 2, c - (bb[1] + bb[3]) / 2), '?', font=f, fill=(92, 46, 14))
    im = im.resize((D, D), Image.LANCZOS)
    if not encendida:
        al = im.getchannel('A'); g2 = im.convert('L').point(lambda v: int(v * .42)); im = Image.merge('RGBA', (g2, g2, g2.point(lambda v: min(255, int(v * 1.15))), al))
    return im


_r = {}
def rueda(on, D=980, orden=None):
    k = (on, D, tuple(orden or ORDEN))
    if k not in _r: _r[k] = _rueda(on, D, orden)
    return _r[k]


class Ruleta:
    """giros: [(t_ini, t_fin, planta | None, vueltas)] en tiempo de video; la planta queda bajo la flecha."""

    def __init__(s, t0, giros, D=760, luz=lambda t: True, orden=None, ini='Nuez'):
        s.t0, s.g, s.D, s.luz, s.o = t0, giros, D, luz, orden or ORDEN
        s.a0 = s.o.index(ini) * 360 / len(s.o) + 8.0

    def ang(s, t):
        a = s.a0
        for x0, x1, p, v in s.g:
            fin = a + 360 * v if p is None else None
            if p is not None:
                o = s.o.index(p) * 360 / len(s.o) + 5; fin = a + (o - a) % 360 + 360 * v
            if t < x0: return a
            if t < x1: u = (t - x0) / (x1 - x0); return a + (fin - a) * (1 - (1 - u) ** 2.4 if p else u ** 1.4)
            a = fin
        return a

    def __call__(s, lt):
        t = s.t0 + lt; return rueda(s.luz(t), s.D, s.o).rotate(s.ang(t), resample=Image.BILINEAR)

    def cerrar(s): pass


def flecha(tam=110):
    im = Image.new('RGBA', (tam * 2, tam * 2)); d = ImageDraw.Draw(im); a = tam * 2
    d.polygon([(a * .2, a * .1), (a * .8, a * .1), (a * .5, a * .8)], fill=(255, 255, 255)); d.polygon([(a * .27, a * .145), (a * .73, a * .145), (a * .5, a * .69)], fill=(220, 30, 30))
    return Fija(im.resize((tam, tam), Image.LANCZOS))


def flecha_a(largo=230, ang=0, col=(255, 225, 40)):
    im = Image.new('RGBA', (largo + 40, largo + 40)); d = ImageDraw.Draw(im); y = im.height / 2
    for g, c in ((14, (0, 0, 0)), (0, col)):
        d.line((20, y, largo - 50, y), fill=c, width=34 + g); d.polygon([(largo - 78 - g, y - 58 - g), (largo + 10 + g, y), (largo - 78 - g, y + 58 + g)], fill=c)
    return Fija(im.rotate(ang, resample=Image.BICUBIC))


def equis(tam=74, g=11):
    im = Image.new('RGBA', (tam + 20, tam + 20)); d = ImageDraw.Draw(im)
    for w, c in ((g + 8, (0, 0, 0)), (g, (255, 30, 30))):
        d.line((12, 12, tam + 8, tam + 8), fill=c, width=w); d.line((tam + 8, 12, 12, tam + 8), fill=c, width=w)
    return Fija(im)


def fondo(n, osc=.75, des=5):
    f = {'noche': '1797706048702.jpg', 'tejado': 'IMG_20261219_194843.jpg', 'dia': '2d90820a'}[n]
    p = next(x for x in (F3 / 'img').iterdir() if f in x.name); im = Image.open(p).convert('RGB')
    k = max(1920 / im.width, 1080 / im.height) * (1.12 if n == 'dia' else 1.04); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x = (im.width - 1920) // 2; y = im.height - 1080 if n == 'dia' else (im.height - 1080) // 2
    return im.crop((x, y, x + 1920, y + 1080)).filter(ImageFilter.GaussianBlur(des)).point(lambda v: int(v * osc))


def flash(t, d=.18, a0=.8): return Capa(t, t + d, M.color((255, 255, 255)), lambda lt, dd: (960, 540, 1, a0 * (1 - lt / dd)), z=80, nombre='flash')


def marco(p, alto, borde=10):
    im = Image.open(p).convert('RGB'); im = im.resize((round(im.width * alto / im.height), alto), Image.LANCZOS)
    c = Image.new('RGBA', (im.width + 2 * borde, im.height + 2 * borde), (255, 255, 255, 255)); c.paste(im, (borde, borde)); return Fija(c)


def render(nombre, capas, t0, t1, audio, partes=4, parte=None, tam=(1280, 720), crf=25):
    """Un trozo del video en baja calidad (sin audio)."""
    a = t0 + round((t1 - t0) * FPS * parte / partes) / FPS; b = t0 + round((t1 - t0) * FPS * (parte + 1) / partes) / FPS
    o = F3 / f'out/{nombre}_{parte}.mp4'; vis = [c for c in capas if c.t1 > a and c.t0 < b]
    p = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', f'scale={tam[0]}:{tam[1]}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-threads', '1', '-pix_fmt', 'yuv420p', str(o)], stdin=sp.PIPE)
    for i in range(round((b - a) * FPS)):
        t = a + i / FPS + 1e-6; p.stdin.write(M.componer(vis, t).tobytes())
        for c in vis:
            if c.t1 < t and not getattr(c, 'cer', 0): c.fuente.cerrar(); c.cer = 1
    p.stdin.close(); p.wait(); print(o, round(b - a, 2))


# ---------------------------------------------------------------- arreglos de la primera revision
SUB_T, SUB_Y = 74, 990


def subtitulos(v, pos={}):
    """Cada frase por separado (nunca se junta el final de una con el principio de otra)."""
    out = []
    for i, f in enumerate(v.fr):
        sig = v.fr[i + 1]['ini'] if i + 1 < len(v.fr) else f['fin'] + .5
        ws = f['palabras']; n = len(ws); mejor = {0: (0, [])}
        for j in range(1, n + 1):
            for a in range(max(0, j - 7), j):
                t = ' '.join(w['w'] for w in ws[a:j])
                if a not in mejor or (len(t) > 32 and j - a > 1): continue
                c = mejor[a][0] + 10 + (len(t) - 24) ** 2 / 60
                if j < n:
                    u = ws[j - 1]['w']
                    c += -5 if u[-1] in ',.!?;' else 7 if M._limpia(u) in M.FUNCION else 0
                    if n - j == 1 and len(ws[j]['w']) < 7: c += 6
                if j not in mejor or c < mejor[j][0]: mejor[j] = (c, mejor[a][1] + [(a, j)])
        tr = mejor[n][1]
        for k, (a, j) in enumerate(tr):
            t1 = ws[tr[k + 1][0]]['ini'] if k + 1 < len(tr) else min(sig, f['fin'] + .35)
            for p0, p1 in v.pit:                         # el subtitulo tapado aguanta lo que dura el pitido
                if k + 1 == len(tr) and f['ini'] < p0 < f['fin'] and p1 > t1: t1 = min(p1, sig)
            im = M.img_subtitulo(tuple(w['w'] for w in ws[a:j]), SUB_T); e = f['esc']; ii = v.esc[e]['f'].index(f)
            x, y = pos.get((e, ii), pos.get(e, (960, SUB_Y))); x = min(max(x, im.width / 2 + 10), 1910 - im.width / 2)
            q = Capa(ws[a]['ini'], t1, Fija(im), quieto(x, y), z=100, nombre='sub'); q.palabras = [w['w'] for w in ws[a:j]]; out.append(q)
    return out


def _barra_entera(z, x, y):
    """Encuadre con zoom que mantiene entera la barra de plantas (x 400-1265, arriba del todo)."""
    z = min(z, 2.1); hw = 960 / z
    return z, min(max(x, 1268 - hw), 398 + hw), 540 / z


_cam0 = camara
def camara(claves, t0, extra=None, libre=False):
    if not libre: claves = [(t, _barra_entera(*c) if c[0] > 1.25 else c) for t, c in claves]
    return _cam0(claves, t0, extra)


def rojo_sangre(im, lt):
    r, g_, b, a = im.split(); l = Image.merge('RGB', (r, g_, b)).convert('L')
    return Image.merge('RGBA', (l.point(lambda q: min(255, int(q * 3.4))), l.point(lambda q: int(q * .25)), l.point(lambda q: int(q * .2)), a))


def opaco(im, lt):
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda q: min(255, int(q * 1.9)))); return im


TOPE = 2.8                                             # efectos + musica nunca pasan de la voz + 3 dB


def mezcla(b, v, S, MU, baja=-10):
    """Voz + musica (con ducking) + efectos que bajan `baja` dB mientras se habla: la voz siempre por encima."""
    o = F3 / 'out'; lee = lambda p: np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
    v.guarda(o / f'{b}_cero.wav', np.zeros_like(v.x))
    M.mezclar(o / f'{b}_voz.wav', [], MU, 0, v.dur, o / f'{b}_a.wav'); M.mezclar(o / f'{b}_cero.wav', S, [], 0, v.dur, o / f'{b}_e.wav')
    a, e = lee(o / f'{b}_a.wav'), lee(o / f'{b}_e.wav'); n = min(len(a), len(e)); k = 480
    act = np.zeros(n // k + 2)
    for f in v.fr: act[int(f['ini'] * 100):int(f['fin'] * 100) + 1] = 1
    g = act.copy()
    for i in range(1, len(g)): g[i] = min(1, g[i - 1] + .4) if act[i] else max(0, g[i - 1] - .06)
    db = np.interp(np.arange(n) / k, np.arange(len(g)), g * baja)[:, None]
    e = e[:n] * 10 ** (db / 20)
    vz = v.solo; m = len(vz) // k; rv = np.sqrt((vz[:m * k].reshape(-1, k) ** 2).mean(1)); ref = np.sqrt((rv[rv > .02] ** 2).mean() / 2)   # nivel medio de la voz (la voz mono pierde 3 dB al pasar a estereo)
    c2 = np.concatenate([[0], np.cumsum((e ** 2).max(1).astype(np.float64))]); i0 = np.arange(0, n, k); w = int(.05 * SR)
    rm = np.sqrt((c2[np.minimum(i0 + w // 2, n)] - c2[np.maximum(i0 - w // 2, 0)]) / w); ca = np.concatenate([[0], np.cumsum((a[:n] ** 2).max(1).astype(np.float64))]); ra = np.sqrt((ca[np.minimum(i0 + w // 2, n)] - ca[np.maximum(i0 - w // 2, 0)]) / w)
    ra = np.where(np.interp(i0 / k, np.arange(len(act)), act) > 0, 0, ra); g2 = np.minimum(1, np.maximum(ref * 10 ** (TOPE / 20) - ra, .05 * ref) / np.maximum(rm, 1e-6))
    g2 = np.array([g2[max(0, i - 4):i + 5].min() for i in range(len(g2))]); g2 = np.convolve(np.pad(g2, 2, mode='edge'), np.ones(5) / 5, 'valid')
    e = e * np.interp(np.arange(n), i0, g2)[:, None]
    y = a[:n] + e
    sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'alimiter=limit=0.84:attack=3:release=60:level=false', str(o / f'{b}.wav')], input=np.pad(y, ((0, SR), (0, 0)))[:round(round(v.dur * FPS) / FPS * SR)].astype(np.float32).tobytes(), check=True)


def con_borde(im, lt):
    """Borde negro alrededor de un rotulo recortado, para que se lea sobre el tejado."""
    a = im.getchannel('A').point(lambda q: min(255, q * 2)); b = Image.new('RGBA', im.size, (0, 0, 0, 0)); b.putalpha(a.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1)))
    c = im.copy(); c.putalpha(a); return Image.alpha_composite(b, c)


# ---------------------------------------------------------------- utiles de escena (bloques 1-5)
def kit():
    C, S, MU = [], [], []
    A = lambda *a, **k: C.append(Capa(*a, **k))
    def s(t, n, db=-19, ini=0, d=None): S.append((t, sfx(n) if not isinstance(n, Path) else n, db, ini, d))
    def juego(p, anclas, cam=None, ex=None, t0=None, t1=None, ef=None, libre=False, z=0):
        t0 = anclas[0][0] if t0 is None else t0; t1 = anclas[-1][0] if t1 is None else t1
        T_ = Toma(p, anclas, t0); T_.p = p
        A(t0, t1, T_, camara(cam or [(t0, L)], t0, ex, libre), z=z, nombre='juego', efecto=ef)
    def g(t0, t1, n, x=1690, alto=900, y=1010, snd=True, lado=0, **k):
        m = girasol(n, alto).img.width / 2 + 8; x = min(max(x, m), 1920 - m)          # nunca cortado por los lados
        A(t0, t1, girasol(n, alto), vivo(x, y, **k), z=40, nombre='girasol'); snd and s(t0, 'whoosh', -27)
    def rot(t0, t1, txt, x, y, tam=110, col=(255, 225, 53), snd='pop-sfx', borde=(0, 0, 0), rr=0, fondo_=None): A(t0, t1, rotulo(txt, tam, col, borde, 12, fondo=fondo_, rot=rr), pop(x, y), z=50, nombre='rotulo'); snd and s(t0, snd, -22)
    def poses(lista, b, x=270, y=640, alto=820, entra=True):
        for i, (t, n) in enumerate(lista):
            t1 = lista[i + 1][0] if i + 1 < len(lista) else b
            A(t, t1, girasol(n, alto), vivo(x, y, sale=0) if i == 0 and entra else cambia(x, y), z=40, nombre='girasol')
            if i == 0 and entra: s(t, 'whoosh', -27)
    def tirada(a, b, orden, ini, plan, juntas=(), alto=230, y0=300, D=760):
        """Ruleta a la izquierda; cada planta sale en grande a la derecha y pasa a su hueco. plan: [(planta, t, t_giro, vueltas)]"""
        A(a, b, Ruleta(a, [(tg, t - .04, p, vu) for p, t, tg, vu in plan], D, orden=orden, ini=ini), quieto(440, 495), z=10, nombre='ruleta'); A(a, b, flecha(110), quieto(440, 495 - D / 2 - 6), z=12, nombre='flecha')
        n = len(plan) + len(juntas); dx = min(262, 1000 / n); X0 = 1390 - dx * (n - 1) / 2
        todas = [(p, t, 0) for p, t in juntas] + [(p, t, 1) for p, t, _, _ in plan]
        for i, (p, t, gr) in enumerate(todas):
            X = X0 + dx * i; cab = next(c for c in range(30, 12, -1) if max(fuente(c).getlength(w) for w in p.upper().split()) + 14 < dx)
            sg = todas[i + 1][1] - t if i + 1 < len(todas) else 9; hq = min(.42, max(.14, sg - .27))
            def an(lt, d, X=X, gr=gr, hq=hq):
                if not gr: q = ease_out(lt / .2); return X, y0, .5 + .5 * q, min(1, lt * 9)
                if lt < hq: q = ease_out(lt / .2); return 1390, 705, .5 + 1.1 * q, min(1, lt * 9)
                q = ease_in_out((lt - hq) / .25); return 1390 + (X - 1390) * q, 705 + (y0 - 705) * q, 1.6 - .6 * q, 1
            A(t, b, carta(p, alto), an, z=30 + i, nombre='carta')
            A(t + (hq + .3 if gr else .15), b, rotulo(p.upper().replace(' ', '\n'), cab, (255, 255, 255), grosor=6), pop(X, y0 + alto / 2 + (52 if ' ' in p else 36)), z=30, nombre='nombre')
        for p, t, tg, vu in plan: s(tg, 'spin-sfx', -22, 0, max(.1, t - tg)); s(t, 29, -21)
    return C, S, MU, A, s, juego, g, rot, poses, tirada


# tramos (segundos de la version limpia) en que el propio juego ensena un cartel
JUEGO = {'1a': [(199.9, 204.8), (263.5, 270.0), (366.9, 373)], '1b': [(109.1, 110.3)], '2': [(256.4, 261.2)], '3a': [(31.6, 35), (253.9, 256.4), (461.7, 468)], '3b': [(261.2, 261.85), (379.8, 384.6)], '4': [(282, 288.8)],
         '5a': [(245.5, 250.5), (466.6, 473)], '5b': [(382, 387)], '5c': [(8, 11.2), (448.5, 451), (477, 487.4)]}


def _caja(c, t):
    lt = t - c.t0; im = c.fuente(lt) if not isinstance(c.fuente, (M.Video, Toma)) else None
    if c.nombre == 'ruleta': bb = (0, 0, c.fuente.D if isinstance(c.fuente, Ruleta) else im.width) * 1; w = h = bb[2]; bb = (0, 0, w, h)
    elif im is None: w, h = c.fuente.w, c.fuente.h; bb = getattr(c, 'util', (0, 0, w, h))
    else: w, h = im.size; bb = (im.getchannel('A').point(lambda q: 255 * (q > 200)).getbbox() if im.mode == 'RGBA' else None) or (0, 0, w, h)
    x, y, z, al = c.anim(lt, c.t1 - c.t0)
    r = [x + (bb[0] - w / 2) * z, y + (bb[1] - h / 2) * z, x + (bb[2] - w / 2) * z, y + (bb[3] - h / 2) * z]
    if c.nombre == 'girasol': r[3] = r[1] + (r[3] - r[1]) * .40       # solo la cara
    return r


def revisa(C, dur):
    """Un cartel o meme como mucho, nada encima de carteles del juego y ningun solape entre textos, ruleta, cartas y cara del girasol."""
    F = {}
    for k in range(int(dur * 10)):
        t = k / 10 + .05; V = [c for c in C if c.t0 + .26 <= t < c.t1 - .16 and c.nombre in ('rotulo', 'meme', 'marcador', 'sub', 'ruleta', 'girasol', 'carta', 'nombre')]
        car = [c for c in V if c.nombre in ('rotulo', 'meme', 'marcador')]
        if len(car) > 1: F.setdefault('DOS CARTELES ' + ' + '.join(getattr(c.fuente, 'texto', c.nombre)[:20] for c in car), []).append(t)
        for j in C:
            if j.nombre == 'juego' and j.t0 <= t < j.t1:
                T_ = j.fuente; g = float(np.interp(t, T_.X, T_.Y)) if hasattr(T_, 'p') else -1
                if any(a <= g <= b for a, b in JUEGO.get(getattr(T_, 'p', ''), [])) and car and not getattr(j, 'fondo', 0): F.setdefault('SOBRE CARTEL DEL JUEGO ' + getattr(car[0].fuente, 'texto', car[0].nombre), []).append(t)
        B = [(c, _caja(c, t)) for c in V]
        for i, (c, r) in enumerate(B):
            if c.nombre != 'girasol' and (r[0] < -2 or r[2] > 1922 or r[1] < -2 or r[3] > 1082): F.setdefault(f'FUERA {c.nombre} {getattr(c.fuente, "texto", "")[:20]}', []).append(t)
            for d, q in B[i + 1:]:
                if c.nombre == d.nombre == 'carta' or {c.nombre, d.nombre} == {'carta', 'nombre'} and 0: continue
                ox, oy = min(r[2], q[2]) - max(r[0], q[0]), min(r[3], q[3]) - max(r[1], q[1])
                if ox > 6 and oy > 6: F.setdefault('TAPA ' + ' / '.join(getattr(k.fuente, 'texto', ' '.join(getattr(k, 'palabras', [k.nombre])))[:24].replace('\n', ' ') for k in (c, d)) + f' [{c.nombre},{d.nombre}] {ox:.0f}x{oy:.0f}', []).append(t)
    G = {}
    for k, v in F.items(): G.setdefault(re.sub(r' \d+x\d+$', '', k), [k, []])[1].extend(v)
    for k, (ej, v) in G.items(): print('  !', ej, f'{min(v):.1f}-{max(v):.1f}')
    print('  revision:', len(G), 'avisos')


def solido(im, lt):
    """Meme recortado del verde sin ninguna transparencia por dentro."""
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda q: max(0, min(255, (q - 40) * 6)))); return im


def vineta():
    r = Image.new('L', (96, 54)); ImageDraw.Draw(r).ellipse((-6, -8, 102, 62), fill=255); r = r.filter(ImageFilter.GaussianBlur(9)).resize((1920, 1080)).point(lambda q: 255 - q)
    v = Image.new('RGBA', (1920, 1080), (190, 0, 0, 0)); v.putalpha(r); return Fija(v)


def oscuro(k): return lambda im, lt: im.point(lambda q: int(q * k))


def panel(lineas, tam=110, ancho=None, borde=(255, 255, 255)):
    """Un solo cartel con varias lineas de color: [(texto, color)]."""
    f = fuente(tam); w = ancho or max(int(f.getlength(t)) for t, _ in lineas) + 110; h = int(tam * 1.3); im = Image.new('RGBA', (w, h * len(lineas) + 60)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, im.height - 1), 40, fill=(18, 22, 40, 240), outline=borde, width=8)
    for i, (t, c) in enumerate(lineas): d.text((w / 2, 30 + h * (i + .5)), t, font=f, fill=c, anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
    q = Fija(im); q.texto = ' / '.join(t for t, _ in lineas); return q


def vhs(im, lt):
    a = np.asarray(im).copy(); q = np.random.default_rng(int(lt * 30))
    for _ in range(7):
        y = int(q.integers(0, 850)); h = int(q.integers(8, 40)); a[y:y + h] = np.roll(a[y:y + h], int(q.integers(-150, 150)), 1)
    for _ in range(3): y = int(q.integers(0, 860)); a[y:y + 3] = 235
    return Image.fromarray(a)


def en_caja(col=(24, 28, 48), borde=10):
    """Meme en verde puesto sobre una tarjeta lisa con borde blanco (se lee igual encima de cualquier plano)."""
    def f(im, lt):
        c = Image.new('RGBA', im.size, (255, 255, 255, 255)); ImageDraw.Draw(c).rectangle((borde, borde, im.width - borde, im.height - borde), fill=(*col, 255)); return Image.alpha_composite(c, im)
    return f


def drake(no, si, alto=520):
    im = Image.open(F3 / 'mem/8503_175.png').convert('RGB').resize((alto, alto), Image.LANCZOS)
    for k, n in enumerate((no, si)): c = CARTA[n].resize((round(alto * .30), round(alto * .42)), Image.LANCZOS); im.paste(c, (round(alto * .75 - c.width / 2), round(alto * (.25 + .5 * k) - c.height / 2)))
    c = Image.new('RGBA', (alto + 20, alto + 20), (255, 255, 255, 255)); c.paste(im, (10, 10)); return Fija(c)
