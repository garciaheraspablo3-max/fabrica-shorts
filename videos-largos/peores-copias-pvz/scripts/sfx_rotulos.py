"""Paso 1 de los sonidos de 8500: tramos de sonido (silencedetect) y rótulos en pantalla.

Salida: trabajo/sfx_tramos.json y trabajo/vistas/8500_rotulos.jpg (para leer los nombres a ojo).
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
from fuentes import ruta, BASE
from hoja import hoja_de

F = ruta("8500")
FPS = 5
X0, X1, Y0, Y1 = 200, 1080, 320, 400


def tramos_sonido(umbral=-45, minsil=0.35):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(F), "-vn", "-af", f"silencedetect=n={umbral}dB:d={minsil}",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    fin = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(F)],
                               capture_output=True, text=True).stdout)
    # tramos con sonido = huecos entre silencios
    bordes = [0.0] + fin
    finales = ini + [dur]
    out = []
    for a, b in zip(bordes, finales):
        if b - a > 0.15:
            out.append((round(a, 2), round(b, 2)))
    return out


def rotulos():
    w, h = X1 - X0, Y1 - Y0
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(F), "-vf", f"fps={FPS},crop={w}:{h}:{X0}:{Y0}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
    mask = (fr.min(axis=3) > 215)
    grupos = []
    for i, m in enumerate(mask):
        if m.sum() < 300:
            continue
        if grupos:
            g = grupos[-1]
            inter = (m & g["m"]).sum() / max((m | g["m"]).sum(), 1)
            if inter > 0.6 and i - g["fin"] <= 3:
                g["fin"] = i
                if m.sum() > g["m"].sum():
                    g["m"], g["img"] = m, fr[i]
                continue
        grupos.append({"ini": i, "fin": i, "m": m, "img": fr[i]})
    return [(g["ini"] / FPS, (g["fin"] + 1) / FPS, g["img"]) for g in grupos]


if __name__ == "__main__":
    son = tramos_sonido()
    rot = rotulos()
    items = [(Image.fromarray(img), f"R{k} {a:.1f}-{b:.1f}") for k, (a, b, img) in enumerate(rot)]
    hoja_de(items, BASE / "trabajo" / "vistas" / "8500_rotulos.jpg", columnas=4, ancho=330)
    json.dump({"sonido": son, "rotulos": [(round(a, 2), round(b, 2)) for a, b, _ in rot]},
              open(BASE / "trabajo" / "sfx_tramos.json", "w"), indent=1)
    print(len(son), "tramos de sonido;", len(rot), "rótulos")
