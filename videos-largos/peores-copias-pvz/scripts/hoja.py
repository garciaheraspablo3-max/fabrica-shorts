"""Hojas de contacto.

python scripts/hoja.py resumen ALIAS --cada 5 [--desde 0 --hasta N] -> trabajo/vistas/ALIAS_resumen.jpg
Como módulo: hoja_de(imagenes_con_etiqueta, salida, columnas, ancho)
"""
import argparse, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent))
from fuentes import ruta, BASE

try:
    FUENTE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
except OSError:
    FUENTE = ImageFont.load_default()


def mmss(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def hoja_de(items, salida, columnas=8, ancho=200, titulo=None):
    """items: lista de (PIL.Image, etiqueta[, color])"""
    if not items:
        return
    h = int(ancho * items[0][0].height / items[0][0].width)
    filas = (len(items) + columnas - 1) // columnas
    top = 26 if titulo else 0
    hoja = Image.new("RGB", (columnas * ancho, top + filas * (h + 18)), (30, 30, 30))
    d = ImageDraw.Draw(hoja)
    if titulo:
        d.text((6, 4), titulo, fill="white", font=FUENTE)
    for i, it in enumerate(items):
        im, et = it[0], it[1]
        col = it[2] if len(it) > 2 else "white"
        x, y = (i % columnas) * ancho, top + (i // columnas) * (h + 18)
        hoja.paste(im.convert("RGB").resize((ancho, h)), (x, y))
        d.text((x + 3, y + h + 1), et, fill=col, font=FUENTE)
    Path(salida).parent.mkdir(parents=True, exist_ok=True)
    hoja.save(salida, quality=85)


def frames(path, cada, desde=0, hasta=None, w=200, h=112, crop=None, vf_extra=None):
    vf = ([f"crop={crop}"] if crop else []) + [f"fps=1/{cada}", f"scale={w}:{h}"]
    cmd = ["ffmpeg", "-v", "error", "-ss", str(desde)]
    if hasta:
        cmd += ["-to", str(hasta)]
    cmd += ["-i", str(path), "-vf", ",".join(vf), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    arr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
    return [(desde + i * cada, Image.fromarray(a)) for i, a in enumerate(arr)]


def frame_en(path, t, w=480, crop=None):
    vf = ([f"crop={crop}"] if crop else []) + [f"scale={w}:-2"]
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(path), "-frames:v", "1",
           "-vf", ",".join(vf), "-f", "image2pipe", "-vcodec", "png", "-"]
    import io
    return Image.open(io.BytesIO(subprocess.run(cmd, capture_output=True, check=True).stdout))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("modo")
    ap.add_argument("alias")
    ap.add_argument("--cada", type=float, default=5)
    ap.add_argument("--desde", type=float, default=0)
    ap.add_argument("--hasta", type=float)
    ap.add_argument("--cols", type=int, default=10)
    ap.add_argument("--ancho", type=int, default=160)
    ap.add_argument("--crop")
    ap.add_argument("--sufijo", default="")
    a = ap.parse_args()
    fr = frames(ruta(a.alias), a.cada, a.desde, a.hasta, w=a.ancho, h=int(a.ancho * 9 / 16) // 2 * 2, crop=a.crop)
    hoja_de([(im, mmss(t)) for t, im in fr], BASE / "trabajo" / "vistas" / f"{a.alias}_resumen{a.sufijo}.jpg",
            columnas=a.cols, ancho=a.ancho, titulo=f"{a.alias} cada {a.cada}s")
    print("ok", len(fr))
