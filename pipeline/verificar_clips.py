"""Comprueba, por imagen, que cada CLIP de un guion cae dentro del juego correcto.

Uso:  python pipeline/verificar_clips.py --canal gta-comparaciones [--guion 001-robar-coche.txt] --salida salida/verificacion
Para cada CLIP saca un fotograma por segundo desde 2,5 s antes del inicio hasta 2,5 s después del fin.
Cada fotograma lleva su hora, un recuadro de lupa con la esquina inferior derecha (donde el gameplay trae el logo del
juego) y una barra: verde = dentro de la ventana del guion, roja = fuera. Así se ve al segundo dónde cambia de juego.
Solo LEE de Drive. Escribe <salida>/<guion>.jpg y <salida>/verificacion.md.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline import guion as g
from pipeline.comun import RAIZ, canal as cfg_canal, ejecutar, log
from pipeline.drive import abrir_fuente

MARGEN = 2.5
ANCHO = 300
COLUMNAS = 8


def tira(video: Path, ini: float, fin: float, tmp: Path) -> list[tuple[float, Path]]:
    desde = max(0.0, ini - MARGEN)
    hasta = fin + MARGEN
    for f in tmp.glob("v_*.jpg"):
        f.unlink()
    ejecutar(["ffmpeg", "-v", "error", "-ss", f"{desde:.2f}", "-i", video, "-t", f"{hasta - desde:.2f}", "-an",
              "-vf", "fps=1,scale=960:-2", "-q:v", "3", tmp / "v_%03d.jpg"], check=False)
    return [(desde + k, f) for k, f in enumerate(sorted(tmp.glob("v_*.jpg")))]


def hoja(guion_nombre: str, filas: list[dict], destino: Path) -> Path:
    alto_tile = int(ANCHO * 9 / 16)
    alto_barra = 20
    bloques = []
    for fila in filas:
        n = len(fila["tiles"])
        nfilas = (n + COLUMNAS - 1) // COLUMNAS
        bloques.append((alto_barra + nfilas * (alto_tile + 6), nfilas))
    H = sum(b[0] for b in bloques)
    lienzo = Image.new("RGB", (COLUMNAS * ANCHO, H), (18, 18, 18))
    d = ImageDraw.Draw(lienzo)
    y = 0
    for fila, (alto, _) in zip(filas, bloques):
        d.rectangle([0, y, COLUMNAS * ANCHO, y + alto_barra - 2], fill=(40, 40, 90))
        d.text((6, y + 4), f"{fila['escena']}  |  espera: {fila['juego']}  |  ventana {fila['ini']:.1f}-{fila['fin']:.1f} s", fill=(255, 255, 255))
        for n, (t, ruta) in enumerate(fila["tiles"]):
            x, yy = (n % COLUMNAS) * ANCHO, y + alto_barra + (n // COLUMNAS) * (alto_tile + 6)
            im = Image.open(ruta).convert("RGB")
            w, h = im.size
            esquina = im.crop((int(w * 0.78), int(h * 0.70), w, h)).resize((int(ANCHO * 0.34), int(ANCHO * 0.34 * 0.30 * h / (0.22 * w))))
            im = im.resize((ANCHO, alto_tile))
            im.paste(esquina, (ANCHO - esquina.width, alto_tile - esquina.height))
            lienzo.paste(im, (x, yy))
            dentro = fila["ini"] - 0.05 <= t <= fila["fin"] + 0.05
            d.rectangle([x, yy, x + 62, yy + 13], fill=(0, 0, 0))
            d.text((x + 3, yy + 1), f"{t:6.1f}s", fill=(255, 255, 0))
            d.rectangle([x, yy + alto_tile, x + ANCHO - 1, yy + alto_tile + 3], fill=(40, 200, 70) if dentro else (210, 50, 50))
        y += alto
    destino.parent.mkdir(parents=True, exist_ok=True)
    lienzo.save(destino, quality=82)
    return destino


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--canal", default="gta-comparaciones")
    p.add_argument("--guion", default="", help="un guion concreto (vacío = todos los de guiones/<canal>/ del repositorio)")
    p.add_argument("--salida", default="salida/verificacion")
    p.add_argument("--local")
    p.add_argument("--cache")
    a = p.parse_args(argv)

    c = cfg_canal(a.canal)
    carpeta = RAIZ / "guiones" / a.canal
    archivos = [carpeta / a.guion] if a.guion else sorted(carpeta.glob("*.txt"))
    salida = Path(a.salida)
    fuente = abrir_fuente(a.local, a.cache)
    md = ["# Verificación de clips", "", "Verde = dentro de la ventana del guion; rojo = fuera (margen de 2,5 s a cada lado).", ""]
    descargados: dict[str, Path] = {}
    for f in archivos:
        plan, _ = g.construir_plan(f.read_text(encoding="utf-8-sig"), a.canal)
        filas = []
        for e in plan["escenas"]:
            if not e.get("clip") or e["nombre"].upper().startswith("GANCHO"):
                continue
            nombre = e["clip"]["archivo"]
            if nombre not in descargados:
                ruta = fuente.descargar(f"{c['carpeta']}/{c['entrada']}", nombre, salida / "descargas")
                if not ruta:
                    raise SystemExit(f"ERROR: no está {nombre} en {c['carpeta']}/{c['entrada']}.")
                descargados[nombre] = ruta
            tmp = salida / "tmp"
            tmp.mkdir(parents=True, exist_ok=True)
            tiles = tira(descargados[nombre], e["clip"]["inicio"], e["clip"]["fin"], tmp)
            # las miniaturas se copian fuera de tmp porque tira() reutiliza la carpeta
            copias = []
            for k, (t, ruta) in enumerate(tiles):
                dst = salida / "tmp2" / f"{len(filas):02d}_{k:03d}.jpg"
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(ruta.read_bytes())
                copias.append((t, dst))
            filas.append({"escena": e["nombre"], "juego": (e["juego"] or {}).get("nombre", "?"), "ini": e["clip"]["inicio"], "fin": e["clip"]["fin"], "tiles": copias})
        if filas:
            h = hoja(f.stem, filas, salida / "hojas" / f"{f.stem}.jpg")
            md.append(f"- {f.name}: {len(filas)} clips -> {h.name}")
            log(f"{f.name}: {len(filas)} clips")
        for x in (salida / "tmp2").glob("*"):
            x.unlink()
    for ruta in descargados.values():
        ruta.unlink(missing_ok=True)
    (salida / "verificacion.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
