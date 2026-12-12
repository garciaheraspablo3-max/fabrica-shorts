"""Localiza la planta (plantilla de recortes/) dentro de un tramo de vídeo: posición normalizada para centrar el zoom.

Usa las mismas funciones que buscar_planta.py (OpenCV, coincidencia de plantilla con máscara).
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import cv2
import numpy as np

from pipeline.buscar_planta import ALTURAS, ANCHO, puntuar_frame


def preparar_plantillas(tpl, msk):
    out = []
    for alto in ALTURAS:
        f = alto / tpl.shape[0]
        t = cv2.resize(tpl, (max(8, round(tpl.shape[1] * f)), alto), interpolation=cv2.INTER_AREA)
        m = cv2.resize(msk, (t.shape[1], alto), interpolation=cv2.INTER_NEAREST)
        out.append((t, m))
    return out


def _frames(video: Path, inicio: float, largo: float, area, paso: float):
    w, h, x, y = area
    hh = 2 * round(h * ANCHO / w / 2)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{inicio:.2f}", "-t", f"{largo:.2f}", "-i", str(video),
                          "-vf", f"fps=1/{paso},crop={w}:{h}:{x}:{y},scale={ANCHO}:{hh}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         stdout=subprocess.PIPE)
    tam = ANCHO * hh * 3
    i = 0
    while True:
        b = p.stdout.read(tam)
        if len(b) < tam:
            break
        yield i * paso, np.frombuffer(b, np.uint8).reshape(hh, ANCHO, 3), hh
        i += 1
    p.wait()


def puntuar_ventana(video: Path, inicio: float, largo: float, plantillas, area, paso: float = 1.0) -> dict | None:
    pts = [puntuar_frame(fr, plantillas)[0] for _, fr, _ in _frames(video, inicio, largo, area, paso)]
    return {"media": float(np.mean(pts)), "max": float(np.max(pts))} if pts else None


def localizar(video: Path, inicio: float, largo: float, plantillas, area, paso: float = 0.5, minimo: float = 0.65) -> dict | None:
    """Mejor posición de la planta en el tramo: {'x','y' normalizados dentro del área de juego, 'puntuacion', 't'} o None."""
    mejor = None
    for t, fr, hh in _frames(video, inicio, largo, area, paso):
        s, (x, y, w, h) = puntuar_frame(fr, plantillas)
        if mejor is None or s > mejor["puntuacion"]:
            mejor = {"x": (x + w / 2) / ANCHO, "y": (y + h / 2) / hh, "puntuacion": round(float(s), 4), "t": round(inicio + t, 2)}
    return mejor if mejor and mejor["puntuacion"] >= minimo else None
