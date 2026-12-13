"""Crea un "Drive de mentira" (carpetas iguales a las reales) con material sintético para las pruebas.

Uso:  python tests/material_prueba.py DESTINO
No usa Drive ni internet. Los vídeos son patrones de ffmpeg; la voz de prueba son pitidos.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pipeline.comun import cargar_canales

CFG = cargar_canales()["canales"]["pvz"]

GUION = """ARCHIVO: 001-lanzaguisantes
TEMA: lanzaguisantes
FORMATO: 9:16
DURACION: 24s
LOGO: logo-pvz-1.png (esquina superior derecha, toda la duración)

[00-08] GANCHO
VOZ: ¿Sabías que el lanzaguisantes es la planta más usada del juego?
TEXTO: LANZAGUISANTES
CLIP: gameplay-1.mp4 inicio=2.0 fin=7.0
RECORTE: lanzaguisantes.png (opcional)
MOVIMIENTO: golpe de zoom
ZOOM: inicio=0.8 fin=2.0 escala=1.2 centro=planta
SONIDO: meme-risa.mp3 volumen=50 t=0.8

[08-16] DATO
VOZ: Dispara un guisante por segundo y nunca falla, aunque venga un zombi enorme.
TEXTO: 1 GUISANTE POR SEGUNDO
CLIP: gameplay-1.mp4 inicio=10.0 fin=17.0
ALMANAQUE: ficha-lanzaguisantes.png
ENCUADRE: general
TRANSICION: circulo

[16-24] CIERRE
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
    im.convert("RGB").save(destino) if str(destino).endswith(".jpg") else im.save(destino)


def crear(base: Path, con_faltantes: bool = False) -> Path:
    pvz = base / CFG["carpeta"]
    snd = CFG["recursos"]["sonidos"]
    for r in ["entrada", "guiones", "recursos/dave", "recursos/imagenes", "recursos/almanaque", "recursos/recortes",
              "recursos/logo", "recursos/memes", f"recursos/{snd}", f"recursos/{CFG['recursos']['musica']}"]:
        (pvz / r).mkdir(parents=True, exist_ok=True)
    (base / "GTA-Comparaciones" / "entrada").mkdir(parents=True, exist_ok=True)
    (base / "GTA-Comparaciones" / "guiones").mkdir(parents=True, exist_ok=True)
    # gameplay horizontal 1920x1080 con movimiento y contador de tiempo
    imagen(pvz / "recursos/logo/logo-pvz-1.png", "LOGO", (30, 140, 60), (400, 200), True)
    imagen(pvz / "recursos/recortes/lanzaguisantes.png", "RECORTE", (60, 170, 80), (600, 600), True)
    # sprite de la planta (la misma imagen a 160 px de alto) puesto sobre el gameplay, con barras negras y una pantalla de pausa
    plantilla = Image.open(pvz / "recursos/recortes/lanzaguisantes.png").convert("RGBA")
    plantilla = plantilla.crop(plantilla.getchannel("A").point(lambda v: 255 if v > 16 else 0).getbbox())
    plantilla.resize((round(plantilla.width * 160 / plantilla.height), 160)).save(base / "sprite_prueba.png")
    ff("-f", "lavfi", "-i", "testsrc2=size=1920x864:rate=30:duration=32", "-i", base / "sprite_prueba.png",
       "-filter_complex", "[0][1]overlay=700:420[a];[a]drawbox=x=0:y=0:w=iw:h=ih:color=black@0.0:t=fill[b];"
       "[b]drawbox=x=300:y=250:w=1300:h=360:color=black@0.9:t=fill:enable='between(t,11,16)',"
       "drawtext=text='GAME PAUSED':fontcolor=white:fontsize=140:x=(w-text_w)/2:y=(h-text_h)/2:enable='between(t,11,16)',"
       "pad=1920:1080:0:108:black",
       "-c:v", "libx264", "-pix_fmt", "yuv420p", pvz / "entrada/gameplay-1.mp4")
    imagen(pvz / "recursos/almanaque/ficha-lanzaguisantes.png", "FICHA", (150, 100, 40), (500, 700))
    imagen(pvz / "recursos/memes/bobesponja-fracasado.jpg", "EXTRA2", (200, 120, 60), (600, 800))
    imagen(pvz / "recursos/memes/calamardo-gigachad.jpg", "EXTRA", (60, 60, 200), (700, 700))
    if not con_faltantes:
        imagen(pvz / "recursos/memes/meme-sorpresa.png", "MEME", (200, 60, 60), (800, 500))
    s = pvz / "recursos" / snd
    for n, f in [("transition.mp3", 300), ("transition-sfx.mp3", 400), ("whoosh.mp3", 500), ("whoosh-sfx-2.mp3", 600),
                 ("whoosh-wind-sfx.mp3", 700), ("pop-sfx.mp3", 900), ("anime-pop-sfx.mp3", 1000), ("funny-whoosh-sfx.mp3", 800),
                 ("meme-risa.mp3", 250), ("minecraft-xp.mp3", 650), ("cartoon-boing.mp3", 750), ("mario-jump-sound.mp3", 850),
                 ("bruh.mp3", 200), ("oh-my-gooood.mp3", 210), ("dun-dun-duuuunnnn.mp3", 230), ("FAHHHHH.mp3", 240), ("musica-fondo.mp3", 220)]:
        if con_faltantes and n == "pop-sfx.mp3":
            continue
        if n == "musica-fondo.mp3":
            ff("-f", "lavfi", "-i", "sine=frequency=220:duration=12", "-c:a", "libopus",
               pvz / "recursos" / CFG["recursos"]["musica"] / CFG["musica_archivo"])
        else:
            tono(s / n, f, 1.0)
    guion = GUION.replace("ARCHIVO: 001-lanzaguisantes", "ARCHIVO: 001-lanzaguisantes")
    (pvz / "guiones/001-lanzaguisantes.txt").write_text(guion, encoding="utf-8")
    return base


if __name__ == "__main__":
    crear(Path(sys.argv[1]))
    print("Material de prueba creado en", sys.argv[1])
