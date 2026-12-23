"""Correspondencia entre los nombres del PROMPT y los archivos reales de Drive (media/).

Identificados por duración y resolución (ffprobe), todos sin ambigüedad.
"""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MEDIA = BASE / "media"

MEMES = {
    "8495": "memes/🤣 PACK de MEMES en PANTALLA VERDE 2026 🔥 _ Efectos CHROMA KEY para EDITAR VIDEOS 🟢.webm",
    "8503": "memes/🤣 NUEVO PACK de MEMES _IMAGENES_ para YOUTUBE 2026 🎁 (+350 MEMES DIVERTIDOS) 👈😂.webm",
    "8496": "memes/!NUEVO_ PACK de MEMES Para EDITAR VIDEOS de YOUTUBE (2025)😂PONER MEMES en Tus VIDEOS📱.webm",
    "8501": "memes/🔥💣 MEMES para EDITAR VIDEOS 2023 de PELÍCULAS y SERIES.webm",
    "8500": "sfx/100+ Efectos de Sonido de Memes Populares (Para Videos de YouTube).webm",
    "8494": "memes/Green Screen Collection from Videogames Animations.webm",
    "8502": "memes/👶PACK De MEMES Para VIDEOS de FREE FIRE _ MEMES Para EDITAR VIDEOS📺.mp4",
    "8491": "memes/Plantillas de MEMES para EDITAR videos de Youtube.webm",
    "8488": "memes/VID_20261219_122616.mp4",
    "8490": "memes/VID_20261219_122939.mp4",
    "8493": "memes/Clock Green Screen.webm",
    "8492": "memes/So there is Tumbleweed in Minecraft now_.webm",
}

GAMEPLAYS = {
    "2538": "gameplays/10571.mp4",              # sandbox vista desde arriba
    "2539": "gameplays/10332.mp4",              # sandbox lateral
    "2541": "gameplays/10353.mp4",              # Angry Plants (vertical, carpeta + tienda)
    "2542": "gameplays/10574.mp4",              # Angry Plants
    "2544": "gameplays/VID_20261024_143331.mp4",# fusionar plantas (lienzo 1920x1080)
    "2545": "gameplays/10333.mp4",              # bomba muro de zombis
    "2546": "gameplays/10354.mp4",              # Angry Plants
}


def ruta(alias: str) -> Path:
    return MEDIA / (MEMES.get(alias) or GAMEPLAYS[alias])
