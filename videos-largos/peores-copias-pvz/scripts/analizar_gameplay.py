"""Análisis de mis grabaciones: qué es juego, qué es "fuera del juego", tiempos muertos y momentos buenos.

python scripts/analizar_gameplay.py            -> trabajo/gameplay_stats/ALIAS.json (por segundo)

Por cada segundo (2 fotogramas por segundo, se resume por segundo):
  brillo   : luminancia media de la zona del móvil
  cambio   : diferencia media con el fotograma anterior (movimiento)
  juego    : parecido con fotogramas de referencia "dentro del juego" (0..1)
  estado   : juego | negro | blanco | anuncio | otra_app | menu
Los fotogramas de referencia (REF) y las zonas (ZONA) están puestos a mano tras mirar las hojas de resumen.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from fuentes import ruta, BASE

FPS = 2
W, H = 160, 90

# zona del móvil / de la partida (crop de ffmpeg) sobre la que se calcula todo
ZONA = {
    "2541": "1080:488:0:956",      # vídeo vertical: la partida es una franja horizontal en el centro
    "2544": "472:1080:664:0",      # lienzo 1920x1080 con el móvil en el centro
}
# instantes (s) claramente dentro del juego, para reconocer "zona de juego"
REF = {
    "2538": [5, 30, 60, 90, 130, 200],
    "2539": [10, 40, 80, 120, 160, 185],
    "2541": [50, 70, 100, 130],
    "2542": [20, 60, 100, 140],
    "2544": [25, 50, 70, 100, 140, 200],
    "2545": [3, 10, 18],
    "2546": [2, 36, 60, 76],
}


def leer(alias, crop=None):
    vf = ([f"crop={crop}"] if crop else []) + [f"fps={FPS}", f"scale={W}:{H}:flags=area"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta(alias)), "-vf", ",".join(vf),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32)


def analizar(alias):
    fr = leer(alias, ZONA.get(alias))
    n = len(fr)
    t = np.arange(n) / FPS
    lum = fr.mean(axis=(1, 2, 3))
    cambio = np.concatenate([[0], np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2, 3))])
    # parecido a referencias: distancia de histograma de color (8x8x8) -> similitud
    def hist(f):
        q = (f // 32).astype(int)
        h = np.bincount((q[..., 0] * 64 + q[..., 1] * 8 + q[..., 2]).ravel(), minlength=512).astype(np.float32)
        return h / h.sum()
    hs = np.stack([hist(f) for f in fr])
    refs = np.stack([hs[min(n - 1, int(r * FPS))] for r in REF[alias]])
    sim = 1 - 0.5 * np.abs(hs[:, None, :] - refs[None]).sum(2).min(1)
    # proporción de píxeles casi negros con algo de texto (anuncio negro "You can skip this...")
    oscuro = (fr.max(axis=3) < 30).mean(axis=(1, 2))
    blanco = (fr.min(axis=3) > 225).mean(axis=(1, 2))
    # saturación naranja/amarilla (explosiones, fuego, carteles de victoria)
    r, g, b = fr[..., 0], fr[..., 1], fr[..., 2]
    fuego = ((r > 180) & (g > 90) & (b < 90) & (r - b > 120)).mean(axis=(1, 2))
    estado = []
    for i in range(n):
        if blanco[i] > 0.85:
            e = "blanco"
        elif oscuro[i] > 0.9:
            e = "anuncio" if alias in ("2541", "2542", "2546") and 0.003 < (fr[i].max(2) > 120).mean() < 0.05 else "negro"
        elif sim[i] >= 0.55:
            e = "juego"
        else:
            e = "otra"
        estado.append(e)
    # resumen por segundo
    seg = []
    for s in range(int(np.ceil(n / FPS))):
        sl = slice(s * FPS, (s + 1) * FPS)
        est = max(set(estado[sl]), key=estado[sl].count)
        seg.append({"t": s, "brillo": round(float(lum[sl].mean()), 1), "cambio": round(float(cambio[sl].mean()), 2),
                    "juego": round(float(sim[sl].mean()), 3), "fuego": round(float(fuego[sl].max()), 4),
                    "estado": est})
    # tiempo muerto: tramos de juego de más de 5 s casi sin cambios (umbral relativo a cada grabación)
    jc = [x["cambio"] for x in seg if x["estado"] == "juego"]
    umbral = max(0.25, float(np.percentile(jc, 20)) * 1.1) if jc else 0
    quieto = [x["estado"] == "juego" and x["cambio"] < umbral for x in seg]
    i = 0
    while i < len(seg):
        if quieto[i]:
            j = i
            while j < len(seg) and quieto[j]:
                j += 1
            if j - i > 5:
                for k in range(i, j):
                    seg[k]["estado"] = "muerto"
            i = j
        else:
            i += 1
    # puntuación de cada segundo: movimiento relativo + destellos de fuego/explosión
    med = float(np.median(jc)) if jc else 1.0
    for x in seg:
        x["punt"] = round(min(3.0, x["cambio"] / max(med, 0.1)) + 40 * x["fuego"], 2) if x["estado"] == "juego" else 0.0
    out = BASE / "trabajo" / "gameplay_stats"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{alias}.json").write_text(json.dumps(seg))
    return seg


if __name__ == "__main__":
    for a in sys.argv[1:] or list(REF):
        s = analizar(a)
        cuenta = {}
        for x in s:
            cuenta[x["estado"]] = cuenta.get(x["estado"], 0) + 1
        print(a, len(s), "s", cuenta)
