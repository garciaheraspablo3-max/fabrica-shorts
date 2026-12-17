"""Hojas de fotogramas grandes (para buscar a ojo una planta o un zombi concretos) de algunos vídeos de entrada/.

Uso:
  python pipeline/hoja_detalle.py --canal pvz --videos "A.mp4;B.mp4" --salida salida/detalle [--cada 1] [--ancho 400]
Cada hoja lleva como mucho 24 fotogramas (4 columnas) con su segundo exacto; un vídeo largo da varias hojas.
No modifica nada en Drive: descarga a una carpeta temporal.
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from PIL import Image, ImageDraw

from pipeline.comun import canal as cfg_canal
from pipeline.comun import ejecutar, log, slug
from pipeline.drive import abrir_fuente
from pipeline.hoja_entrada import _fuente
from pipeline.inspeccion import inspeccionar

POR_HOJA, COLUMNAS = 24, 4


def hojas(video: Path, nombre: str, cada: float, ancho: int, destino: Path, desde: float = 0.0, hasta: float | None = None, sufijo: str = "") -> list[Path]:
    info = inspeccionar(video)
    salida = []
    with tempfile.TemporaryDirectory() as t:
        rango = ["-ss", f"{desde}"] + (["-t", f"{hasta - desde}"] if hasta else [])
        ejecutar(["ffmpeg", "-y", "-v", "error"] + rango + ["-i", video, "-vf", f"fps=1/{cada},scale={ancho}:-2", "-vsync", "vfr", f"{t}/f_%04d.png"])
        marcos = sorted(Path(t).glob("f_*.png"))
        for k in range(0, len(marcos), POR_HOJA):
            ims = [Image.open(m).convert("RGB") for m in marcos[k:k + POR_HOJA]]
            alto = ims[0].height
            filas = -(-len(ims) // COLUMNAS)
            W, H = COLUMNAS * (ancho + 6) + 6, 50 + filas * (alto + 30)
            img = Image.new("RGB", (W, H), (20, 20, 24))
            d = ImageDraw.Draw(img)
            d.text((10, 10), f"{nombre} · {info['duracion']:.0f} s · hoja {k // POR_HOJA + 1}", font=_fuente(26), fill=(255, 255, 255))
            for i, im in enumerate(ims):
                x, y = 6 + (i % COLUMNAS) * (ancho + 6), 50 + (i // COLUMNAS) * (alto + 30)
                img.paste(im, (x, y))
                s = round(desde + (k + i) * cada, 2)
                d.text((x + 2, y + alto + 3), f"{int(s) // 60}:{int(s) % 60:02d} ({s:g} s)", font=_fuente(22), fill=(255, 230, 0))
            destino.mkdir(parents=True, exist_ok=True)
            p = destino / f"detalle-{slug(Path(nombre).stem)}{sufijo}-{k // POR_HOJA + 1:02d}.png"
            img.save(p)
            salida.append(p)
    return salida


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--canal", default="pvz")
    p.add_argument("--videos", required=True, help="nombres separados por ';'")
    p.add_argument("--cada", type=float, default=1.0)
    p.add_argument("--ancho", type=int, default=400)
    p.add_argument("--salida", default="salida/detalle")
    p.add_argument("--local")
    a = p.parse_args(argv)
    c = cfg_canal(a.canal)
    fuente = abrir_fuente(a.local)
    ruta = f"{c['carpeta']}/{c['entrada']}"
    for nombre in [v.strip() for v in a.videos.split(";") if v.strip()]:
        desde, hasta = 0.0, None
        if "@" in nombre:   # «vídeo.mp4@130-140»: solo ese trozo, a 4 fotogramas por segundo
            nombre, r = nombre.rsplit("@", 1)
            desde, hasta = (float(x) for x in r.split("-"))
        f = fuente.descargar(ruta, nombre, Path("trabajo/detalle"))
        if not f:
            log(f"NO EXISTE en {ruta}: {nombre}")
            continue
        dur = inspeccionar(f)["duracion"]
        if hasta:
            hs = hojas(f, nombre, 0.25, a.ancho, Path(a.salida), desde, min(hasta, dur), f"-{desde:g}s")
            log(f"{nombre} {desde:g}-{hasta:g} s: {len(hs)} hojas (4 fotogramas por segundo)")
            continue
        cada = a.cada if dur <= 60 else max(a.cada, 2.0)
        hs = hojas(f, nombre, cada, a.ancho, Path(a.salida))
        log(f"{nombre}: {len(hs)} hojas (1 fotograma cada {cada:g} s)")


if __name__ == "__main__":
    main()
