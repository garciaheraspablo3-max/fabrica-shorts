"""Segmenta un pack en clips candidatos a partir de trabajo/stats/ALIAS.npz.

python scripts/segmentar.py ALIAS
Salida: trabajo/segmentos/ALIAS.json  y  trabajo/vistas/ALIAS_segmentos_N.jpg (para revisar a ojo)
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
from fuentes import BASE, ruta
from hoja import hoja_de, mmss

# Rangos útiles de cada pack (lo demás es intro, tutorial, tarjetas o despedida).
# Revisados mirando las hojas de resumen (trabajo/vistas/*_resumen.jpg).
RANGOS = {
    "8495": [(133.0, 688.0)],
    "8503": [(142.0, 520.0)],
    "8496": [(40.0, 564.0)],
    "8501": [(0.0, 593.0)],
    "8494": [(4.0, 245.0)],
    "8502": [(0.0, 999.0)],
    "8491": [(7.0, 180.0)],
    "8488": [(0, 99)], "8490": [(0, 99)], "8493": [(0, 99)], "8492": [(0, 99)],
}
VERDES = {"8495", "8494", "8493"}
FIJAS = {"8503"}


def runs(mask):
    out, i, n = [], 0, len(mask)
    while i < n:
        if mask[i]:
            j = i
            while j < n and mask[j]:
                j += 1
            out.append((i, j))
            i = j
        else:
            i += 1
    return out


def segmentar(a):
    z = np.load(BASE / "trabajo" / "stats" / f"{a}.npz")
    t, hd, diff, verde, luma, fps = z["t"], z["hd"], z["diff"], z["verde"], z["luma"], float(z["fps"])
    n = len(t)
    dentro = np.zeros(n, bool)
    for i0, i1 in RANGOS[a]:
        dentro |= (t >= i0) & (t < i1)
    if a in FIJAS:
        # imágenes fijas: tramos estables (casi sin cambio) de al menos 0.8 s
        estable = (diff < 3) & dentro
        segs = [(i, j) for i, j in runs(estable) if (j - i) / fps >= 0.8]
        # juntar tramos estables consecutivos que son la misma imagen (zoom suave)
        mini = z["mini"].astype(np.float32)
        fus = []
        for s in segs:
            if fus and np.abs(mini[fus[-1][1] - 1] - mini[s[0]]).mean() < 12 and s[0] - fus[-1][1] < 6:
                fus[-1] = (fus[-1][0], s[1])
            else:
                fus.append(s)
        return [(t[i], t[j - 1] + 1 / fps) for i, j in fus]
    corte = (hd > 0.35) & (diff > 18)
    corte |= diff > 60
    vacio = np.zeros(n, bool)
    if a in VERDES:
        vacio = verde > 0.975
    negro = luma < 12
    bueno = dentro & ~corte & ~vacio & ~negro
    segs = []
    for i, j in runs(bueno):
        if (j - i) / fps >= 0.4:
            segs.append((t[i], t[j - 1] + 1 / fps))
    return segs


import functools


@functools.lru_cache(None)
def barras_ref():
    """Fotograma de referencia de las barras de colores (8491, 0:08)."""
    z = np.load(BASE / "trabajo" / "stats" / "8491.npz")
    return z["mini"][int(8.0 * float(z["fps"]))].astype(np.float32)


def marcas(a, ini, fin, z):
    fps = float(z["fps"])
    i0, i1 = int(ini * fps), max(int(ini * fps) + 1, int(fin * fps))
    mini = z["mini"][i0:i1].astype(np.float32)
    m = []
    if np.abs(mini.mean(0) - barras_ref()).mean() < 30:
        m.append("barras_colores")
    if z["luma"][i0:i1].mean() < 35 and z["verde"][i0:i1].mean() < 0.02 and a in ("8494",):
        m.append("tarjeta_negra")
    if a in VERDES and z["verde"][i0:i1].mean() > 0.93:
        m.append("verde_casi_vacio")
    if fin - ini < (0.5 if a in FIJAS else 0.6):
        m.append("muy_corto")
    return m


def main(a):
    segs = segmentar(a)
    out = BASE / "trabajo" / "segmentos"
    out.mkdir(parents=True, exist_ok=True)
    z = np.load(BASE / "trabajo" / "stats" / f"{a}.npz")
    data = [{"n": k, "ini": round(float(s), 2), "fin": round(float(e), 2), "descartar": marcas(a, s, e, z)}
            for k, (s, e) in enumerate(segs)]
    (out / f"{a}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    mini, fps = z["mini"], float(z["fps"])
    items = []
    for d in data:
        im = Image.fromarray(mini[min(len(mini) - 1, int((d["ini"] + d["fin"]) / 2 * fps))])
        items.append((im, f"#{d['n']} {mmss(d['ini'])} {d['fin']-d['ini']:.1f}s", "red" if d["descartar"] else "white"))
    por = 60
    for p in range(0, len(items), por):
        hoja_de(items[p:p + por], BASE / "trabajo" / "vistas" / f"{a}_seg_{p // por}.jpg", columnas=10, ancho=150,
                titulo=f"{a} segmentos {p}-{p + por - 1}")
    print(a, len(data), "segmentos")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(a)
