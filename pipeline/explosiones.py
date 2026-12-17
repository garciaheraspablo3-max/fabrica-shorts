"""Busca explosiones (petacereza, jalapeño, mazorcañón...) en vídeos de pvz/entrada sin necesitar el recorte de la planta:
mide en cada fotograma qué parte del área de juego es fuego (naranja/amarillo muy brillante) y apunta los picos.

Uso:  python pipeline/explosiones.py --canal pvz --videos "A.mp4;B.mp4" --salida salida/explosiones
Escribe explosiones.txt (picos con su segundo) y explosiones-NN.png (fotograma 1 s antes, en el pico y 0,5 s después).
No modifica nada en Drive.
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
from PIL import Image, ImageDraw

from pipeline.comun import canal as cfg_canal
from pipeline.drive import abrir_fuente
from pipeline.hoja_entrada import _fuente

FPS = 4


def fuego(frame: np.ndarray) -> float:
    import cv2
    h = frame.shape[0]
    zona = frame[int(h * 0.14):, :]
    hsv = cv2.cvtColor(zona, cv2.COLOR_RGB2HSV)
    m = (hsv[..., 0] >= 5) & (hsv[..., 0] <= 28) & (hsv[..., 1] >= 120) & (hsv[..., 2] >= 210)
    return float(m.mean())


def leer(video: Path, ancho=480):
    import cv2
    cap = cv2.VideoCapture(str(video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    paso = max(1, int(round(fps / FPS)))
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        if i % paso == 0:
            f = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
            f = cv2.resize(f, (ancho, int(f.shape[0] * ancho / f.shape[1])))
            yield i / fps, f
        i += 1
    cap.release()


def picos(serie: list[tuple[float, float]], minimo=0.02, separacion=2.0) -> list[tuple[float, float, float]]:
    vals = np.array([v for _, v in serie])
    base = float(np.median(vals)) if len(vals) else 0.0
    out = []
    for k, (t, v) in enumerate(serie):
        if v - base < minimo:
            continue
        ventana = vals[max(0, k - FPS): k + FPS + 1]
        if v < ventana.max():
            continue
        if out and t - out[-1][0] < separacion:
            if v > out[-1][1]:
                out[-1] = (t, v, base)
            continue
        out.append((t, v, base))
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--canal", default="pvz")
    p.add_argument("--videos", required=True)
    p.add_argument("--salida", default="salida/explosiones")
    a = p.parse_args(argv)
    c = cfg_canal(a.canal)
    fuente = abrir_fuente(None)
    destino = Path(a.salida)
    destino.mkdir(parents=True, exist_ok=True)
    lineas, tarjetas = [f"EXPLOSIONES (fuego brillante en el área de juego, {FPS} fotogramas/s; cobertura sobre la mediana del vídeo)", ""], []
    with tempfile.TemporaryDirectory() as t:
        for nombre in [v.strip() for v in a.videos.split(";") if v.strip()]:
            ruta = f"{c['carpeta']}/{c['entrada']}"
            ya = fuente.buscar(ruta, nombre)
            if not ya:
                lineas.append(f"{nombre}: no está en Drive")
                continue
            v = fuente.descargar(ruta, ya["name"], Path(t))
            fotos = {}
            serie = []
            for tt, f in leer(v):
                serie.append((round(tt, 2), fuego(f)))
                fotos[round(tt, 2)] = f
            pk = picos(serie)
            lineas.append(f"== {nombre}  ({len(pk)} picos)")
            for tt, val, base in pk:
                lineas.append(f"   {int(tt) // 60}:{int(tt) % 60:02d}  t={tt:7.2f} s   fuego {val:.3f} (base {base:.3f})")
                tiempos = sorted(fotos)
                trio = [min(tiempos, key=lambda x: abs(x - (tt + d))) for d in (-1.0, 0.0, 0.5)]
                tarjetas.append((nombre, tt, [fotos[x] for x in trio], trio))
            fotos.clear()
    (destino / "explosiones.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print("\n".join(lineas))
    for k in range(0, len(tarjetas), 8):   # hojas de 8 picos (3 fotogramas cada uno)
        grupo = tarjetas[k:k + 8]
        w, h = grupo[0][2][0].shape[1], grupo[0][2][0].shape[0]
        img = Image.new("RGB", (3 * (w + 6) + 6, len(grupo) * (h + 34) + 10), (20, 20, 24))
        d = ImageDraw.Draw(img)
        for j, (nombre, tt, fs, trio) in enumerate(grupo):
            y = 6 + j * (h + 34)
            d.text((8, y), f"{nombre} · pico {tt:.2f} s", font=_fuente(22), fill=(255, 230, 0))
            for i, (f, x_t) in enumerate(zip(fs, trio)):
                img.paste(Image.fromarray(f), (6 + i * (w + 6), y + 28))
                d.text((10 + i * (w + 6), y + 30), f"{x_t:.2f}", font=_fuente(20), fill=(255, 255, 255))
        img.save(destino / f"explosiones-{k // 8 + 1:02d}.png")


if __name__ == "__main__":
    main()
