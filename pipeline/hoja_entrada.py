"""Hojas de fotogramas de los vídeos de entrada/ (un fotograma cada N segundos, nombre del archivo debajo).

Uso:  python pipeline/hoja_entrada.py --canal pvz [--cada 5] [--salida salida/hojas] [--local DIR]
Genera una imagen PNG por vídeo (hoja-NN-nombre.png). No renderiza ningún Short.
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from PIL import Image, ImageDraw, ImageFont

from pipeline.comun import canal as cfg_canal
from pipeline.comun import ejecutar, log, slug
from pipeline.drive import abrir_fuente
from pipeline.inspeccion import inspeccionar

FUENTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def _fuente(n):
    try:
        return ImageFont.truetype(FUENTE, n)
    except OSError:
        return ImageFont.load_default()


def hoja(video: Path, nombre: str, cada: float, destino: Path, columnas: int = 6, ancho: int = 260) -> Path:
    info = inspeccionar(video)
    with tempfile.TemporaryDirectory() as t:
        ejecutar(["ffmpeg", "-y", "-v", "error", "-i", video, "-vf", f"fps=1/{cada},scale={ancho}:-2", "-vsync", "vfr", f"{t}/f_%04d.png"])
        marcos = sorted(Path(t).glob("f_*.png"))
        ims = [Image.open(m).convert("RGB") for m in marcos]
    alto = ims[0].height if ims else 146
    fila_h = alto + 26
    filas = max(1, -(-len(ims) // columnas))
    cab, pie = 70, 80
    W = columnas * (ancho + 6) + 6
    H = cab + filas * fila_h + pie
    img = Image.new("RGB", (W, H), (20, 20, 24))
    d = ImageDraw.Draw(img)
    v = info["video"] or {}
    d.text((10, 8), f"{len(ims)} fotogramas, uno cada {cada:g} s", font=_fuente(22), fill=(200, 200, 200))
    d.text((10, 38), f"{info['duracion']:.0f} s · {v.get('ancho')}x{v.get('alto')} · {v.get('fps')} fps · {info['tamano_mb']} MB", font=_fuente(20), fill=(150, 150, 150))
    for i, im in enumerate(ims):
        x, y = 6 + (i % columnas) * (ancho + 6), cab + (i // columnas) * fila_h
        img.paste(im, (x, y))
        s = int(i * cada)
        d.text((x + 2, y + alto + 3), f"{s // 60}:{s % 60:02d}", font=_fuente(18), fill=(255, 230, 0))
    d.text((10, H - 60), nombre, font=_fuente(34), fill=(255, 255, 255))
    destino.mkdir(parents=True, exist_ok=True)
    return_path = destino / f"{slug(Path(nombre).stem)}.png"
    img.save(return_path)
    return return_path


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--canal", default="pvz")
    p.add_argument("--cada", type=float, default=5)
    p.add_argument("--salida", default="salida/hojas")
    p.add_argument("--local")
    a = p.parse_args(argv)
    c = cfg_canal(a.canal)
    fuente = abrir_fuente(a.local)
    ruta = f"{c['carpeta']}/{c['entrada']}"
    videos = [i for i in fuente.listar(ruta) if not i["is_dir"] and i["name"].lower().endswith((".mp4", ".webm", ".mov", ".mkv"))]
    log(f"{len(videos)} vídeos en {ruta}")
    for n, it in enumerate(videos, 1):
        f = fuente.descargar(ruta, it["name"], Path("trabajo/entrada"))
        out = hoja(f, it["name"], a.cada, Path(a.salida))
        nuevo = out.with_name(f"hoja-{n:02d}-{out.name}")
        out.rename(nuevo)
        log(f"  {n:02d}/{len(videos)} {it['name']} ({it['size']/1e6:.1f} MB) -> {nuevo.name}")
        f.unlink()


if __name__ == "__main__":
    main()
