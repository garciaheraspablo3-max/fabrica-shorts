"""Prepara un gameplay largo para poder escribir guiones: hojas de contacto con la hora en cada fotograma y lista de cortes.

Uso:
  python pipeline/analisis_gameplay.py --ruta GTA_Comparaciones/entrada --salida salida/gameplay [--archivo X.webm]
         [--paso 5] [--desde 0] [--hasta 0] [--columnas 5] [--filas 6]
  --paso    segundos entre fotogramas (5 = visión general; 1 o 0.5 para afinar el inicio/fin de un clip)
  --desde / --hasta   tramo en segundos (0 en --hasta = hasta el final)
Escribe, por cada vídeo: hojas/hoja-NN-<mm.ss>-<mm.ss>.jpg, cortes.json, info.json; y resumen.md.
Solo LEE de Drive; los vídeos descargados no se guardan en la salida.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.analisis_referencias import EXT_VIDEO, cortes_de_escena, listar_videos
from pipeline.comun import ejecutar, guardar_json, log, slug
from pipeline.drive import abrir_fuente
from pipeline.inspeccion import inspeccionar


def mmss(t: float) -> str:
    t = max(0.0, t)
    return f"{int(t // 60):02d}.{int(t % 60):02d}"


def fotogramas(ruta: Path, carpeta: Path, paso: float, desde: float, hasta: float, ancho: int) -> list[tuple[float, Path]]:
    carpeta.mkdir(parents=True, exist_ok=True)
    for f in carpeta.glob("g_*.jpg"):
        f.unlink()
    cmd = ["ffmpeg", "-v", "error"]
    if desde > 0:
        cmd += ["-ss", f"{desde}"]
    cmd += ["-i", ruta]
    if hasta and hasta > desde:
        cmd += ["-t", f"{hasta - desde}"]
    cmd += ["-an", "-vf", f"fps=1/{paso},scale={ancho}:-2", "-q:v", "4", carpeta / "g_%05d.jpg"]
    ejecutar(cmd, check=False)
    return [(desde + k * paso, f) for k, f in enumerate(sorted(carpeta.glob("g_*.jpg")))]


def hojas(frames: list[tuple[float, Path]], destino: Path, cols: int, filas: int, nombre: str) -> list[str]:
    destino.mkdir(parents=True, exist_ok=True)
    out = []
    por_hoja = cols * filas
    for k in range(0, len(frames), por_hoja):
        trozo = frames[k:k + por_hoja]
        ims = [Image.open(p).convert("RGB") for _, p in trozo]
        w, h = ims[0].size
        hoja = Image.new("RGB", (cols * w, ((len(ims) + cols - 1) // cols) * h), (15, 15, 15))
        for n, (im, (t, _)) in enumerate(zip(ims, trozo)):
            hoja.paste(im, ((n % cols) * w, (n // cols) * h))
            d = ImageDraw.Draw(hoja)
            x, y = (n % cols) * w, (n // cols) * h
            d.rectangle([x, y, x + 70, y + 16], fill=(0, 0, 0))
            d.text((x + 3, y + 2), f"{t:7.1f}s", fill=(255, 255, 0))
        arch = f"hoja-{k // por_hoja + 1:02d}-{mmss(trozo[0][0])}-{mmss(trozo[-1][0])}.jpg"
        hoja.save(destino / arch, quality=80)
        out.append(arch)
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ruta", default="GTA_Comparaciones/entrada")
    p.add_argument("--archivo", default="", help="solo este vídeo (vacío = todos los de la carpeta)")
    p.add_argument("--salida", default="salida/gameplay")
    p.add_argument("--local")
    p.add_argument("--cache")
    p.add_argument("--fotogramas", default="", help="segundos sueltos (coma) a guardar en PNG a resolución completa")
    p.add_argument("--paso", type=float, default=5.0)
    p.add_argument("--desde", type=float, default=0.0)
    p.add_argument("--hasta", type=float, default=0.0)
    p.add_argument("--columnas", type=int, default=5)
    p.add_argument("--filas", type=int, default=6)
    p.add_argument("--ancho", type=int, default=384)
    p.add_argument("--sin-cortes", action="store_true", help="no buscar cortes de escena (más rápido)")
    a = p.parse_args(argv)

    salida = Path(a.salida)
    fuente = abrir_fuente(a.local, a.cache)
    try:
        videos = listar_videos(fuente, a.ruta, max_nivel=0)
    except FileNotFoundError:
        raise SystemExit(f"ERROR: no existe {a.ruta} en Drive.")
    if a.archivo:
        videos = [(r, i) for r, i in videos if i["name"] == a.archivo]
    if not videos:
        raise SystemExit(f"ERROR: no hay vídeos en {a.ruta}" + (f" llamados {a.archivo}" if a.archivo else "") + ".")

    resumen = ["# Gameplays analizados", "", f"- Paso: {a.paso:g} s · tramo: {a.desde:g}-{a.hasta or 'final'} s", ""]
    for carpeta, it in videos:
        log(f"Descargando {it['name']} ({it['size']/1e6:.0f} MB)...")
        ruta = fuente.descargar(carpeta, it["name"], salida / "descargas")
        info = inspeccionar(ruta)
        log(f"  {info['duracion']:.0f}s · {info['video']['ancho']}x{info['video']['alto']} {info['video']['fps']}fps")
        base = salida / slug(Path(it["name"]).stem)
        frames = fotogramas(ruta, base / "tmp", a.paso, a.desde, a.hasta, a.ancho)
        nombres = hojas(frames, base / "hojas", a.columnas, a.filas, base.name)
        cortes = []
        if not a.sin_cortes:
            # a baja resolución para que no tarde: un corte = cambio brusco de imagen
            r = ejecutar(["ffmpeg", "-hide_banner", "-nostats", *(["-ss", f"{a.desde}"] if a.desde else []), "-i", ruta,
                          *(["-t", f"{a.hasta - a.desde}"] if a.hasta and a.hasta > a.desde else []), "-an",
                          "-vf", "scale=320:-2,select='gt(scene,0.35)',showinfo", "-f", "null", "-"], check=False)
            cortes = sorted({round(a.desde + float(m.group(1)), 2) for m in re.finditer(r"pts_time:([0-9.]+)", r.stderr or "")})
        guardar_json({"archivo": it["name"], "info": info, "paso": a.paso, "cortes": cortes, "hojas": nombres}, base / "info.json")
        (base / "cortes.txt").write_text("\n".join(f"{c:.2f}" for c in cortes) + "\n", encoding="utf-8")
        for f in (base / "tmp").glob("*"):
            f.unlink()
        (base / "tmp").rmdir()
        for t in [x.strip() for x in a.fotogramas.split(",") if x.strip()]:
            (base / "fotogramas").mkdir(exist_ok=True)
            ejecutar(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", ruta, "-frames:v", "1", str(base / "fotogramas" / f"{t}.png")], check=False)
        ruta.unlink(missing_ok=True)
        resumen += [f"## {it['name']}", "", f"- Duración: {info['duracion']:.0f} s ({info['duracion']/60:.1f} min) · {info['video']['ancho']}x{info['video']['alto']} · {info['video']['fps']} fps"
                    f" · audio: {'sí' if info['audio'] else 'no'}", f"- {len(frames)} fotogramas en {len(nombres)} hojas · {len(cortes)} cortes de escena", ""]
    (salida / "resumen.md").write_text("\n".join(resumen) + "\n", encoding="utf-8")
    log("\n".join(resumen))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
