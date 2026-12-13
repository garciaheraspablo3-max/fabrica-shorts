"""Crea un "Drive de mentira" (carpetas iguales a las reales) con material sintético para las pruebas.

Uso:  python tests/material_prueba.py DESTINO
No usa Drive ni internet. Los vídeos son patrones de ffmpeg; la voz de prueba son pitidos.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

GUION = """ARCHIVO: 001-lanzaguisantes
TEMA: lanzaguisantes
FORMATO: 9:16
DURACION: 21s
LOGO: logo-pvz-1.png (esquina superior derecha, toda la duración)

[00-05] GANCHO
VOZ: ¿Sabías que el lanzaguisantes es la planta más usada del juego?
TEXTO: LANZAGUISANTES
CLIP: gameplay-1.mp4 inicio=2.0 fin=7.0
RECORTE: lanzaguisantes.png (opcional)

[05-12] DATO
VOZ: Dispara un guisante por segundo y nunca falla, aunque venga un zombi enorme.
TEXTO: 1 GUISANTE POR SEGUNDO
CLIP: gameplay-1.mp4 inicio=10.0 fin=17.0
ALMANAQUE: ficha-lanzaguisantes.png

[12-20] CIERRE
VOZ: Y tú, ¿cuántos lanzaguisantes pones en la primera fila?
TEXTO: ¿CUÁNTOS PONES?
CLIP: gameplay-1.mp4 inicio=20.0 fin=28.0
MEME: meme-sorpresa.png
SONIDO: meme-risa.mp3 volumen=60
"""


def ff(*args):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, args)], check=True)


def tono(destino: Path, frec: int, dur: float):
    ff("-f", "lavfi", "-i", f"sine=frequency={frec}:duration={dur}", "-af", f"afade=t=out:st={dur*0.6}:d={dur*0.4}", destino)


def imagen(destino: Path, texto: str, color, tam=(600, 600), transparente=False):
    im = Image.new("RGBA", tam, (0, 0, 0, 0) if transparente else color + (255,))
    d = ImageDraw.Draw(im)
    d.ellipse([20, 20, tam[0] - 20, tam[1] - 20], fill=color + (255,), outline=(255, 255, 255, 255), width=10)
    d.text((tam[0] // 2 - 6 * len(texto), tam[1] // 2 - 6), texto, fill=(255, 255, 255, 255))
    im.save(destino)


GUION_GTA = """ARCHIVO: 001-avion-gta
TEMA: avion en el oceano
FORMATO: 9:16
DURACION: 35s

[00-05] GANCHO 1
VOZ: ¿Qué pasa si chocas un avión en el océano?
CLIP: gta-demo.mp4 inicio=2.0 fin=7.0

[05-10] GTA III
JUEGO: gta-3
VOZ: En GTA 3 se hunde sin más.
CLIP: gta-demo.mp4 inicio=10.0 fin=15.0

[10-15] VICE CITY
JUEGO: vice-city
VOZ: En Vice City ni se mueve.
CLIP: gta-demo.mp4 inicio=18.0 fin=23.0

[15-20] SAN ANDREAS
JUEGO: SA
VOZ: En San Andreas rebota.
CLIP: gta-demo.mp4 inicio=26.0 fin=31.0

[20-25] GTA IV
JUEGO: gta-iv
VOZ: En GTA 4 explota entero.
CLIP: gta-demo.mp4 inicio=34.0 fin=39.0

[25-30] GTA V
JUEGO: 5
VOZ: En GTA 5 solo la punta.
CLIP: gta-demo.mp4 inicio=42.0 fin=47.0

[30-35] GTA VI
JUEGO: gta-6
VOZ: Y en GTA 6 ocurre esto.
CLIP: gta-demo.mp4 inicio=50.0 fin=55.0
"""


def crear_gta(base: Path) -> Path:
    """Drive de mentira del canal GTA con las carpetas REALES (logos, efectos-sonidos, musica-fondo-shorts)."""
    g = base / "GTA_Comparaciones"
    for r in ["entrada", "guiones", "recursos/logos", "recursos/efectos-sonidos", "recursos/musica-fondo-shorts"]:
        (g / r).mkdir(parents=True, exist_ok=True)
    ff("-f", "lavfi", "-i", "testsrc2=size=1920x1080:rate=30:duration=60", "-c:v", "libx264", "-pix_fmt", "yuv420p", g / "entrada/gta-demo.mp4")
    for n in ["gta-3", "vice-city", "san-andreas", "gta-4", "gta-5", "gta-6"]:
        nombre = n if n.startswith("gta-") else f"gta-{n}"
        imagen(g / f"recursos/logos/{nombre}-logo.png", nombre.upper(), (200, 200, 200), (700, 380), True)
    for n, f in [("transition.mp3", 300), ("transition-sfx.mp3", 400), ("whoosh.mp3", 500), ("whoosh-sfx-2.mp3", 600),
                 ("whoosh-wind-sfx.mp3", 700), ("pop-sfx.mp3", 900), ("anime-pop-sfx.mp3", 1000), ("funny-whoosh-sfx.mp3", 800)]:
        tono(g / "recursos/efectos-sonidos" / n, f, 1.0)
    tono(g / "recursos/musica-fondo-shorts/wii-party-soundtrack.mp3", 220, 12)
    (g / "guiones/001-avion-gta.txt").write_text(GUION_GTA, encoding="utf-8")
    return base


def crear(base: Path, con_faltantes: bool = False) -> Path:
    pvz = base / "PvZ"
    for r in ["entrada", "guiones", "recursos/dave", "recursos/imagenes", "recursos/almanaque", "recursos/recortes",
              "recursos/logo", "recursos/memes", "recursos/sonidos"]:
        (pvz / r).mkdir(parents=True, exist_ok=True)
    (base / "GTA_Comparaciones" / "entrada").mkdir(parents=True, exist_ok=True)
    (base / "GTA_Comparaciones" / "guiones").mkdir(parents=True, exist_ok=True)
    # gameplay horizontal 1920x1080 con movimiento y contador de tiempo
    ff("-f", "lavfi", "-i", "testsrc2=size=1920x1080:rate=30:duration=32", "-c:v", "libx264", "-pix_fmt", "yuv420p", pvz / "entrada/gameplay-1.mp4")
    imagen(pvz / "recursos/logo/logo-pvz-1.png", "LOGO", (30, 140, 60), (400, 200), True)
    imagen(pvz / "recursos/recortes/lanzaguisantes.png", "RECORTE", (60, 170, 80), (600, 600), True)
    imagen(pvz / "recursos/almanaque/ficha-lanzaguisantes.png", "FICHA", (150, 100, 40), (500, 700))
    if not con_faltantes:
        imagen(pvz / "recursos/memes/meme-sorpresa.png", "MEME", (200, 60, 60), (800, 500))
    s = pvz / "recursos/sonidos"
    for n, f in [("transition.mp3", 300), ("transition-sfx.mp3", 400), ("whoosh.mp3", 500), ("whoosh-sfx-2.mp3", 600),
                 ("whoosh-wind-sfx.mp3", 700), ("pop-sfx.mp3", 900), ("anime-pop-sfx.mp3", 1000), ("funny-whoosh-sfx.mp3", 800),
                 ("meme-risa.mp3", 250), ("musica-fondo.mp3", 220)]:
        if con_faltantes and n == "pop-sfx.mp3":
            continue
        tono(s / n, f, 1.0 if n != "musica-fondo.mp3" else 12)
    guion = GUION.replace("ARCHIVO: 001-lanzaguisantes", "ARCHIVO: 001-lanzaguisantes")
    (pvz / "guiones/001-lanzaguisantes.txt").write_text(guion, encoding="utf-8")
    return base


if __name__ == "__main__":
    crear(Path(sys.argv[1]))
    print("Material de prueba creado en", sys.argv[1])
