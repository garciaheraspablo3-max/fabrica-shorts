"""Revisa el plan del montaje sin renderizar: etiquetas que se pisan, más de 2 a la vez, etiquetas fuera
del cuadro o sobre el subtítulo / el girasol, y memes encima de etiquetas.

Uso:  python scripts/revisar_capas.py [--desde 0 --hasta 560]
Cada aviso sale una vez por tramo seguido (no en cada fotograma).
"""
import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import montaje as Mo  # noqa: E402
import motor as M  # noqa: E402

W, H = M.W, M.H
PASO = 0.1
RED = 4          # máscaras a 1/4 de resolución


def tam_fuente(f):
    if hasattr(f, "img"):
        return f.img.size
    if isinstance(f, Mo.Borde):
        w, h = tam_fuente(f.f)
        return w + 2 * f.g, h + 2 * f.g
    if isinstance(f, Mo.Marcas):
        return tam_fuente(f.f)
    if isinstance(f, M.Video):
        return f.w, f.h
    return None


_masc = {}


def mascara(c):
    """Máscara de alfa recortada (a 1/RED) y su caja dentro de la imagen, cacheada por capa."""
    k = id(c.fuente)
    if k not in _masc:
        f = c.fuente
        if hasattr(f, "img") and f.img.mode == "RGBA":
            a = np.asarray(f.img.getchannel("A").reduce(RED)) > 40
        else:
            w, h = tam_fuente(f)
            a = np.ones((max(1, h // RED), max(1, w // RED)), bool)
        _masc[k] = a
    return _masc[k]


_util = {}


def util(c):
    """Caja de los píxeles visibles dentro de la imagen (sin el margen transparente)."""
    k = id(c.fuente)
    if k not in _util:
        f = c.fuente
        w, h = tam_fuente(f)
        b = None
        if hasattr(f, "img") and f.img.mode == "RGBA":
            b = f.img.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
        _util[k] = b or (0, 0, w, h)
    return _util[k]


def caja(c, t, tight=False):
    w, h = tam_fuente(c.fuente)
    lt, d = t - c.t0, c.t1 - c.t0
    cx, cy, s, a = c.anim(lt, d)
    if a < 0.5 or s <= 0.05:
        return None
    if tight:
        u = util(c)
        x0, y0 = cx - w * s / 2, cy - h * s / 2
        return (x0 + u[0] * s, y0 + u[1] * s, x0 + u[2] * s, y0 + u[3] * s)
    return (cx - w * s / 2, cy - h * s / 2, cx + w * s / 2, cy + h * s / 2), s


def pisa(c1, b1, c2, b2):
    """Píxeles (a escala real) en los que se tocan las partes visibles de dos capas."""
    (r1, s1), (r2, s2) = b1, b2
    x0, y0 = max(r1[0], r2[0]), max(r1[1], r2[1])
    x1, y1 = min(r1[2], r2[2]), min(r1[3], r2[3])
    if x1 <= x0 or y1 <= y0:
        return 0
    m1, m2 = mascara(c1), mascara(c2)
    xs = np.arange(x0, x1, RED)
    ys = np.arange(y0, y1, RED)
    if not len(xs) or not len(ys):
        return 0

    def muestra(m, r, s):
        ix = ((xs - r[0]) / s / RED).astype(int).clip(0, m.shape[1] - 1)
        iy = ((ys - r[1]) / s / RED).astype(int).clip(0, m.shape[0] - 1)
        return m[np.ix_(iy, ix)]
    return int((muestra(m1, r1, s1) & muestra(m2, r2, s2)).sum()) * RED * RED


def es_et(c):
    return c.nombre == "txt"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde", type=float, default=0.0)
    ap.add_argument("--hasta", type=float, default=Mo.T_TOTAL)
    a = ap.parse_args()
    P = Mo.construir()
    capas = [c for c in P.C if c.t1 > a.desde and c.t0 < a.hasta]
    avisos = {}

    def avisa(clave, t, txt):
        if clave in avisos and t - avisos[clave][1] <= PASO * 1.5:
            avisos[clave][1] = t
        else:
            avisos[clave] = [t, t, txt]
            hechos.append(avisos[clave])
    hechos = []
    t = a.desde
    while t < a.hasta:
        act = [c for c in capas if c.t0 <= t < c.t1 and tam_fuente(c.fuente)]
        bx = {}
        for c in act:
            b = caja(c, t)
            if b:
                bx[id(c)] = b
        act = [c for c in act if id(c) in bx]
        ets = [c for c in act if es_et(c)]
        subs = [c for c in act if c.nombre == "sub"]
        gir = [c for c in act if c.nombre.startswith("girasol")]
        memes = [c for c in act if c.nombre.startswith("meme_")]
        if len(ets) > 2:
            avisa(("n", tuple(id(c) for c in ets)), t, f"{len(ets)} etiquetas a la vez")
        for i, c in enumerate(ets):
            r = caja(c, t, tight=True)
            if r[0] < 20 or r[1] < 10 or r[2] > W - 20 or r[3] > H - 10:
                avisa(("borde", id(c)), t, f"etiqueta fuera del cuadro {tuple(int(v) for v in r)}")
            for d in ets[i + 1:]:
                if pisa(c, bx[id(c)], d, bx[id(d)]) > 400:
                    avisa(("et", id(c), id(d)), t, "dos etiquetas se pisan")
            for o, tipo in [(s, "subtítulo") for s in subs] + [(g, g.nombre) for g in gir] + \
                    [(m, m.nombre) for m in memes]:
                if pisa(c, bx[id(c)], o, bx[id(o)]) > 600:
                    avisa((tipo, id(c), id(o)), t, f"etiqueta pisa {tipo}")
        for m in memes:
            r = bx[id(m)][0]
            if r[0] < -5 or r[2] > W + 5 or r[1] < -5 or r[3] > H + 5:
                avisa(("mborde", id(m)), t, f"{m.nombre} se sale del cuadro")
            for s in subs:
                if pisa(m, bx[id(m)], s, bx[id(s)]) > 3000:
                    avisa(("msub", id(m), id(s)), t, f"{m.nombre} pisa el subtítulo")
        # regla B: un gameplay a pantalla completa tiene que cubrir todo el cuadro en todo momento
        for c in act:
            f = c.fuente.f if isinstance(c.fuente, Mo.Marcas) else c.fuente
            if isinstance(f, M.Video) and (f.w, f.h) == (W, H) and not c.nombre.startswith("meme_"):
                r = bx[id(c)][0]
                if r[0] > 1 or r[1] > 1 or r[2] < W - 1 or r[3] < H - 1:
                    avisa(("cubre", id(c)), t, f"gameplay {c.nombre} no cubre el cuadro {tuple(int(v) for v in r)}")
        # regla A: nada más que foto de fondo / girasol / color liso (+ subtítulo) durante más de 1 s
        todas = [c for c in capas if c.t0 <= t < c.t1]
        vacio = all(c.nombre in ("fondo", "sub") or c.nombre.startswith("girasol") or getattr(c.fuente, "liso", False)
                    for c in todas)
        if vacio and any(c.nombre.startswith("girasol") for c in todas):
            avisa(("solo_girasol",), t, "solo el girasol sobre la foto")
        elif vacio:
            avisa(("vacio",), t, "pantalla casi vacía (solo fondo / color)")
        t = round(t + PASO, 3)
    # el girasol reaccionando sobre la foto es una escena válida si es corta (<= 2,5 s); sin girasol, 0,9 s
    hechos[:] = [h for h in hechos if not ((h[2] == "pantalla casi vacía (solo fondo / color)" and h[1] - h[0] < 0.9) or
                                           (h[2] == "solo el girasol sobre la foto" and h[1] - h[0] < 2.5))]
    for t0, t1, txt in hechos:
        print(f"{t0:7.1f}-{t1:6.1f}  {txt}")
    print(len(hechos), "avisos")


if __name__ == "__main__":
    main()
