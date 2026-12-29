"""Hoja rápida de fotogramas en tiempos concretos (para planificar el montaje).

python scripts/ver.py ALIAS_O_RUTA salida.jpg t1 t2 ... [--crop w:h:x:y] [--ancho 320] [--cols 6] [--rejilla]
"""
import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fuentes import ruta  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fuente")
    ap.add_argument("salida")
    ap.add_argument("tiempos", nargs="+", type=float)
    ap.add_argument("--crop")
    ap.add_argument("--ancho", type=int, default=320)
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--rejilla", action="store_true", help="rejilla cada 10%% con coordenadas de la fuente")
    a = ap.parse_args()
    try:
        p = ruta(a.fuente)
    except Exception:
        p = Path(a.fuente)
    ims = []
    for t in a.tiempos:
        vf = (f"crop={a.crop}," if a.crop else "") + f"scale={a.ancho}:-2"
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(p), "-frames:v", "1", "-vf", vf,
                              "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        im = Image.open(__import__("io").BytesIO(raw)).convert("RGB")
        d = ImageDraw.Draw(im)
        if a.rejilla:
            for k in range(1, 10):
                x = im.width * k // 10
                y = im.height * k // 10
                d.line((x, 0, x, im.height), fill=(255, 0, 0), width=1)
                d.line((0, y, im.width, y), fill=(255, 0, 0), width=1)
        d.text((4, 4), f"{t:.1f}", fill=(255, 0, 0), stroke_width=2, stroke_fill=(255, 255, 255))
        ims.append(im)
    w = max(i.width for i in ims)
    h = max(i.height for i in ims)
    rows = (len(ims) + a.cols - 1) // a.cols
    out = Image.new("RGB", (a.cols * (w + 4), rows * (h + 4)), (40, 40, 40))
    for k, im in enumerate(ims):
        out.paste(im, ((k % a.cols) * (w + 4), (k // a.cols) * (h + 4)))
    out.save(a.salida, quality=85)


if __name__ == "__main__":
    main()
