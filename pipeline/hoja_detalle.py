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
from pipeline.inspeccion import area_util, inspeccionar

POR_HOJA, COLUMNAS = 24, 4


def hojas(video: Path, nombre: str, cada: float, ancho: int, destino: Path, desde: float = 0.0, hasta: float | None = None, sufijo: str = "", recorte: str = "", columnas: int = COLUMNAS) -> list[Path]:
    info = inspeccionar(video)
    salida = []
    with tempfile.TemporaryDirectory() as t:
        rango = ["-ss", f"{desde}"] + (["-t", f"{hasta - desde}"] if hasta else [])
        ejecutar(["ffmpeg", "-y", "-v", "error"] + rango + ["-i", video, "-vf", f"fps=1/{cada},{recorte}scale={ancho}:-2", "-vsync", "vfr", f"{t}/f_%04d.png"])
        marcos = sorted(Path(t).glob("f_*.png"))
        for k in range(0, len(marcos), POR_HOJA):
            ims = [Image.open(m).convert("RGB") for m in marcos[k:k + POR_HOJA]]
            alto = ims[0].height
            filas = -(-len(ims) // columnas)
            W, H = columnas * (ancho + 6) + 6, 50 + filas * (alto + 30)
            img = Image.new("RGB", (W, H), (20, 20, 24))
            d = ImageDraw.Draw(img)
            d.text((10, 10), f"{nombre} · {info['duracion']:.0f} s · hoja {k // POR_HOJA + 1}", font=_fuente(26), fill=(255, 255, 255))
            for i, im in enumerate(ims):
                x, y = 6 + (i % columnas) * (ancho + 6), 50 + (i // columnas) * (alto + 30)
                img.paste(im, (x, y))
                s = round(desde + (k + i) * cada, 2)
                d.text((x + 2, y + alto + 3), f"{int(s) // 60}:{int(s) % 60:02d} ({s:g} s)", font=_fuente(22), fill=(255, 230, 0))
            destino.mkdir(parents=True, exist_ok=True)
            p = destino / f"detalle-{slug(Path(nombre).stem)}{sufijo}-{k // POR_HOJA + 1:02d}.png"
            img.save(p)
            salida.append(p)
    return salida


def recurso(fuente, carpeta: str, ruta: str, destino: Path) -> None:
    """«recursos/<carpeta>[/<nombre>]»: hoja con las imágenes (sobre gris) y las ondas de los sonidos, con su tamaño o duración."""
    sub, _, nombre = ruta.partition("/")
    entera = nombre.endswith("!")   # «recursos/imagenes/x.jpg!»: además, la imagen a su tamaño (para despiezarla en piezas/)
    nombre = nombre.rstrip("!")
    base = f"{carpeta}/recursos/{sub}"
    nombres = [nombre] if nombre else [i["name"] for i in fuente.listar(base) if not i["is_dir"]]
    ims = []
    for n in nombres:
        f = fuente.descargar(base, n, Path("trabajo/detalle"))
        if not f:
            log(f"NO EXISTE en {base}: {n}")
            continue
        if f.suffix.lower() in (".mp4", ".webm", ".mov"):
            hojas(f, n, 0.5, 400, destino)
            continue
        if f.suffix.lower() in (".mp3", ".wav", ".ogg", ".opus"):
            onda = Path("trabajo/detalle") / f"{f.stem}-onda.png"
            ejecutar(["ffmpeg", "-y", "-v", "error", "-i", f, "-filter_complex", "showwavespic=s=700x300", "-frames:v", "1", onda])
            im, nota = Image.open(onda).convert("RGBA"), f"{inspeccionar(f)['duracion']:.2f} s"
        else:
            im = Image.open(f).convert("RGBA")
            if entera:
                destino.mkdir(parents=True, exist_ok=True)
                im.save(destino / f"detalle-original-{slug(sub)}-{slug(Path(n).stem)}.png")
            nota = f"{im.width}x{im.height} transparente={im.getextrema()[3][0] == 0}"
        im.thumbnail((700, 700))
        lienzo = Image.new("RGB", (710, 750), (110, 110, 120))
        lienzo.paste(im, (5, 45), im)
        ImageDraw.Draw(lienzo).text((8, 8), f"{n} {nota}", font=_fuente(24), fill=(255, 230, 0))
        ims.append(lienzo)
        log(f"{n}: {nota}")
    if ims:
        hoja = Image.new("RGB", (710 * min(2, len(ims)), 750 * -(-len(ims) // 2)))
        for k, im in enumerate(ims):
            hoja.paste(im, (710 * (k % 2), 750 * (k // 2)))
        destino.mkdir(parents=True, exist_ok=True)
        hoja.save(destino / f"detalle-recurso-{slug(ruta.rstrip("!"))}.png")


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
        if nombre.startswith("recursos/"):
            recurso(fuente, c["carpeta"], nombre[len("recursos/"):], Path(a.salida))
            continue
        desde, hasta, rec = 0.0, None, None
        if "#" in nombre:   # «vídeo.mp4@130-140#0.6,0.5,330»: ese trozo con el encuadre vertical del Short (centro x, y y ancho, como en montajes/)
            nombre, r = nombre.rsplit("#", 1)
            rec = [float(x) for x in r.split(",")]
        if "@" in nombre:   # «vídeo.mp4@130-140»: solo ese trozo, a 4 fotogramas por segundo
            nombre, r = nombre.rsplit("@", 1)
            desde, hasta = (float(x) for x in r.split("-"))
        f = fuente.descargar(ruta, nombre, Path("trabajo/detalle"))
        if not f:
            log(f"NO EXISTE en {ruta}: {nombre}")
            continue
        dur = inspeccionar(f)["duracion"]
        if hasta and rec:
            aw, ah, ax, ay = area_util(f, desde)
            w = min(rec[2], ah * 9 / 16)
            h = w * 16 / 9
            x = ax + min(max(rec[0] * aw - w / 2, 0), aw - w)
            y = ay + min(max(rec[1] * ah - h * 0.36, 0), ah - h)
            hs = hojas(f, f"{nombre} {r}", 0.25, 200, Path(a.salida), desde, min(hasta, dur), f"-{desde:g}s-v", f"crop={int(w)}:{int(h)}:{int(x)}:{int(y)},", 8)
            log(f"{nombre}: área {aw}x{ah}, recorte {int(w)}x{int(h)}")
            continue
        if hasta:
            hs = hojas(f, nombre, 0.25, a.ancho, Path(a.salida), desde, min(hasta, dur), f"-{desde:g}s")
            log(f"{nombre} {desde:g}-{hasta:g} s: {len(hs)} hojas (4 fotogramas por segundo)")
            continue
        cada = a.cada if dur <= 60 else max(a.cada, 2.0)
        hs = hojas(f, nombre, cada, a.ancho, Path(a.salida))
        log(f"{nombre}: {len(hs)} hojas (1 fotograma cada {cada:g} s)")


if __name__ == "__main__":
    main()
