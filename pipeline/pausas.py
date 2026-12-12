"""Detecta pantallas de pausa ("Game paused") o de menú en los tramos de entrada/ y busca un tramo limpio si hace falta.

Método (gratis y local): 1 fotograma cada 0,5 s, se recorta la zona central (donde sale el cuadro de pausa) y se lee con
tesseract (OCR). Se marca pausa si aparece "paused", "game paused", "back to game", "resume", "main menu", "reanudar", "pausa"...

Uso suelto:  python pipeline/pausas.py VIDEO --inicio 7 --fin 15 [--largo 8]
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import ejecutar, log
from pipeline.inspeccion import inspeccionar

PALABRAS = re.compile(r"game\s*pau|paused|pause|back\s*to\s*game|resume|main\s*menu|restart\s*level|reanudar|pausa|volver\s*al\s*juego", re.I)


def _ocr(png: Path) -> str:
    r = subprocess.run(["tesseract", str(png), "stdout", "--psm", "6", "-l", "eng"], capture_output=True, text=True)
    return (r.stdout or "").strip()


def comprobar_disponible():
    if not shutil.which("tesseract"):
        raise RuntimeError("tesseract no está instalado (apt-get install tesseract-ocr)")


def muestrear(video: Path, inicio: float, fin: float, paso: float = 0.5) -> list[dict]:
    """Devuelve [{'t': s, 'pausa': bool, 'texto': str}] para cada fotograma muestreado entre inicio y fin."""
    comprobar_disponible()
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        ejecutar(["ffmpeg", "-y", "-v", "error", "-ss", f"{max(inicio, 0):.2f}", "-t", f"{max(fin - inicio, paso):.2f}", "-i", video,
                  "-vf", f"fps=1/{paso},scale=1280:-2,crop=iw*0.7:ih*0.6:iw*0.15:ih*0.2,eq=contrast=1.4,format=gray",
                  f"{tmp}/f_%05d.png"])
        for i, f in enumerate(sorted(Path(tmp).glob("f_*.png"))):
            txt = _ocr(f)
            out.append({"t": round(inicio + i * paso, 2), "pausa": bool(PALABRAS.search(txt)), "texto": txt[:60].replace("\n", " ")})
    return out


def revisar_tramo(video: Path, inicio: float, fin: float) -> list[dict]:
    return [m for m in muestrear(video, inicio, fin, 0.25) if m["pausa"]]


def buscar_alternativa(video: Path, largo: float, referencia: float, plantilla=None, area=None, minimo_planta: float = 0.70) -> dict | None:
    """Tramo limpio (sin pausa) de 'largo' segundos lo más cerca posible de 'referencia'.
    Si se dan plantillas preparadas (planta.preparar_plantillas) se prefiere un tramo donde se vea la planta (media >= minimo_planta);
    si no hay ninguno así, se acepta uno limpio sin ese requisito."""
    dur = inspeccionar(video)["duracion"]
    flagged = [m["t"] for m in muestrear(video, 0, dur, 0.5) if m["pausa"]]
    candidatos = sorted(range(0, max(1, int(dur - largo) + 1)), key=lambda s: abs(s - referencia))
    limpios = [s for s in candidatos if not any(s - 0.6 <= t <= s + largo + 0.6 for t in flagged) and s + largo <= dur + 0.05]
    if plantilla is not None:
        from pipeline.planta import puntuar_ventana
        for s in limpios:
            sc = puntuar_ventana(video, s, largo, plantilla, area)
            if sc is not None and sc["media"] >= minimo_planta:
                return {"inicio": float(s), "fin": float(s) + largo, "planta_visible": True}
    return {"inicio": float(limpios[0]), "fin": float(limpios[0]) + largo, "planta_visible": False} if limpios else None


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video")
    p.add_argument("--inicio", type=float, default=0)
    p.add_argument("--fin", type=float)
    p.add_argument("--hoja", help="guardar una hoja PNG con los fotogramas marcados (máx. 8)")
    a = p.parse_args(argv)
    fin = a.fin or inspeccionar(a.video)["duracion"]
    mal = revisar_tramo(Path(a.video), a.inicio, fin)
    log(f"{len(mal)} fotogramas con pausa/menú entre {a.inicio} y {fin} s")
    for m in mal:
        log(f"  t={m['t']}s: {m['texto']!r}")
    if a.hoja and mal:
        from PIL import Image, ImageDraw
        sel = mal[:: max(1, len(mal) // 8)][:8]
        ims = []
        for m in sel:
            with tempfile.TemporaryDirectory() as t:
                ejecutar(["ffmpeg", "-y", "-v", "error", "-ss", f"{m['t']}", "-i", a.video, "-frames:v", "1", "-vf", "scale=480:-2", f"{t}/f.png"])
                im = Image.open(f"{t}/f.png").convert("RGB")
            ImageDraw.Draw(im).text((6, 6), f"t={m['t']}s {m['texto'][:40]}", fill=(255, 255, 0))
            ims.append(im)
        w, h = ims[0].size
        hoja = Image.new("RGB", (w * 2, h * -(-len(ims) // 2)))
        for i, im in enumerate(ims):
            hoja.paste(im, ((i % 2) * w, (i // 2) * h))
        Path(a.hoja).parent.mkdir(parents=True, exist_ok=True)
        hoja.save(a.hoja)


if __name__ == "__main__":
    main()
