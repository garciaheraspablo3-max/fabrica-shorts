"""Piezas comunes del montaje de la ruleta: voz (x1,1 + pitidos), tomas de juego, camara, ruleta."""
import json, math, subprocess as sp, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
T = Path('/home/user/trabajo'); F3 = T / 'fase3'
sys.path.insert(0, str(T / 'pc/scripts'))
import motor as M
from motor import Capa, Fija, W, H, FPS, fuente, rotulo, imagen, pop, desliza, quieto, zoom, fundido, temblor, ease_out, ease_in_out

M.CLAVE = {x.lower() for x in "ZonGirasol ruleta cinco 1-8 5-8 Cactus Melonpulta Seta congelada 300 75 soles chocolate girasoles oleada Coltapulta Jalapeño Apisonaflor Comepiedras coles Gargantuar maceta macetas becario logro muérete borde una perdido frutería cuatro trampa comentarios peores cono sandías".split()} - {'una'}
VEL = 1.1
P = {'1a': '1-8_intento1_DERROTA', '5a': '5-8_intento1_DERROTA', '5b': '5-8_intento2_DERROTA', '5c': '5-8_intento3_VICTORIA'}
SR = 48000
# palabrotas que se tapan: (bloque, ini, fin en la voz original, pitido extra en segundos)
TACOS = {'b1': [(37.05, 37.305, 0)], 'b5': [(42.62, 43.03, 0), (62.59, 62.855, 0), (99.57, 99.98, 1.75)]}
TAPADA = {'puta': 'p#@!', 'coño': 'c#@!'}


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


def vivo(cx, cy, lado=-1, tiembla=0, sale=.18):
    """Entra desde un lado, respira y (opcional) tiembla."""
    def f(lt, d):
        x = cx + lado * 520 * (1 - ease_out(lt / .32)); y = cy + 7 * math.sin(lt * 5.2)
        if tiembla: x += tiembla * math.sin(lt * 71); y += tiembla * math.cos(lt * 57)
        if d - lt < sale: x += lado * 560 * (1 - (d - lt) / sale) ** 2
        return x, y, 1 + .012 * math.sin(lt * 5.2 + 1), 1
    return f


# ---------------------------------------------------------------- cartas y ruleta
_A = Image.open(F3 / 'car/a.png').convert('RGB'); _B = Image.open(F3 / 'car/b.png').convert('RGB')
def _panel(r, c): x = 400 + 14 + 76.3 * c; y = 180 + 6 + 102.3 * r; return _A.crop((round(x), round(y), round(x) + 70, round(y) + 99))
def _barra(i): x = 400 + 113.5 + 73.5 * i; return _B.crop((round(x), 13, round(x) + 70, 111))
CARTA = {'Girasol': _panel(0, 1), 'Cactus': _barra(1), 'Seta congelada': _barra(2), 'Melonpulta': _barra(3), 'Petacereza': _panel(0, 2), 'Nuez': _panel(0, 3),
         'Hielaguisantes': _panel(0, 5), 'Planta carnívora': _panel(0, 6), 'Repetidora': _panel(0, 7), 'Trébol': _panel(3, 3), 'Humoseta': _barra(8), 'Seta miedica': _barra(5), 'Seta hipnótica': _barra(6)}
ORDEN = ['Cactus', 'Petacereza', 'Trébol', 'Melonpulta', 'Humoseta', 'Hielaguisantes', 'Seta congelada', 'Nuez', 'Planta carnívora', 'Repetidora', 'Seta hipnótica', 'Seta miedica']
BAR_X = [547 + 73.6 * i for i in range(10)]            # centro de cada carta en la barra (px de partida)


def carta(n, alto=330):
    im = CARTA[n]; im = im.resize((round(im.width * alto / im.height), alto), Image.LANCZOS)
    c = Image.new('RGBA', (im.width + 24, im.height + 24)); ImageDraw.Draw(c).rounded_rectangle((0, 0, c.width - 1, c.height - 1), 16, fill=(255, 255, 255, 255))
    c.paste(im, (12, 12)); return Fija(c)


def _rueda(encendida, D=980):
    S = 2; d = D * S; im = Image.new('RGBA', (d, d)); g = ImageDraw.Draw(im); c = d / 2; N = len(ORDEN); w = 360 / N
    g.ellipse((4, 4, d - 4, d - 4), fill=(92, 46, 14)); r = c - 58 * S / 2 - 10
    cols = [(247, 181, 0), (76, 175, 60), (226, 74, 51), (120, 72, 190)]
    for i in range(N):
        a = -90 - w / 2 + i * w; g.pieslice((c - r, c - r, c + r, c + r), a, a + w, fill=cols[i % 4], outline=(60, 28, 8), width=6)
    for i in range(24):
        a = math.radians(i * 15 + 7.5); x, y = c + (c - 24 * S / 2 - 8) * math.cos(a), c + (c - 24 * S / 2 - 8) * math.sin(a); q = 11 * S
        g.ellipse((x - q, y - q, x + q, y + q), fill=(255, 244, 170) if encendida else (110, 95, 70))
    for i, n in enumerate(ORDEN):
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
def rueda(on, D=980):
    if (on, D) not in _r: _r[(on, D)] = _rueda(on, D)
    return _r[(on, D)]


class Ruleta:
    """giros: [(t_ini, t_fin, planta | None, vueltas)] en tiempo de video; la planta queda bajo la flecha."""

    def __init__(s, t0, giros, D=980, luz=lambda t: True):
        s.t0, s.g, s.D, s.luz = t0, giros, D, luz

    def ang(s, t):
        a = 8.0
        for x0, x1, p, v in s.g:
            fin = a + 360 * v if p is None else None
            if p is not None:
                o = ORDEN.index(p) * 360 / len(ORDEN) + 5; fin = a + (o - a) % 360 + 360 * v
            if t < x0: return a
            if t < x1: u = (t - x0) / (x1 - x0); return a + (fin - a) * (1 - (1 - u) ** 2.4 if p else u ** 1.4)
            a = fin
        return a

    def __call__(s, lt):
        t = s.t0 + lt; return rueda(s.luz(t), s.D).rotate(s.ang(t), resample=Image.BILINEAR)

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
def subtitulos(v):
    """Cada frase por separado (nunca se junta el final de una con el principio de otra)."""
    out = []
    for i, f in enumerate(v.fr):
        sig = v.fr[i + 1]['ini'] if i + 1 < len(v.fr) else f['fin'] + .5
        ws = f['palabras']; n = len(ws); mejor = {0: (0, [])}
        for j in range(1, n + 1):
            for a in range(max(0, j - 7), j):
                t = ' '.join(w['w'] for w in ws[a:j])
                if a not in mejor or (len(t) > 31 and j - a > 1): continue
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
            q = Capa(ws[a]['ini'], t1, Fija(M.img_subtitulo(tuple(w['w'] for w in ws[a:j]))), quieto(960, 970), z=100, nombre='sub'); q.palabras = [w['w'] for w in ws[a:j]]; out.append(q)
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
    y = a[:n] + e[:n] * 10 ** (db / 20)
    sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'alimiter=limit=0.84:attack=3:release=60:level=false', str(o / f'{b}.wav')], input=y.astype(np.float32).tobytes(), check=True)


def con_borde(im, lt):
    """Borde negro alrededor de un rotulo recortado, para que se lea sobre el tejado."""
    a = im.getchannel('A').point(lambda q: min(255, q * 2)); b = Image.new('RGBA', im.size, (0, 0, 0, 0)); b.putalpha(a.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1)))
    c = im.copy(); c.putalpha(a); return Image.alpha_composite(b, c)
