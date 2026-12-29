"""Seguimiento de un objeto que se mueve en un gameplay (zombi, Dave...), para que el zoom o la caja vayan con él.

seguir(alias_o_ruta, crop, tiempos, caja) -> lista de centros (x, y) en píxeles de pantalla (1920x1080, encuadre
"cubrir"), uno por cada segundo de la fuente en `tiempos`, suavizados para que no tiemblen.
Busca la plantilla del objeto (la caja en el primer tiempo) en una ventana alrededor de la última posición.
Los resultados se guardan en trabajo/seguimiento.json para no recalcular.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import motor as M  # noqa: E402

CACHE = M.BASE / "trabajo" / "seguimiento.json"
RED = 2      # se busca a media resolución


def _cache():
    return json.loads(CACHE.read_text()) if CACHE.exists() else {}


def seguir(path, crop, tiempos, caja, ventana=140, suave=9, tam=(M.W, M.H)):
    clave = f"{Path(path).name}|{crop}|{tiempos[0]:.3f}|{tiempos[-1]:.3f}|{len(tiempos)}|{[round(v) for v in caja]}"
    c = _cache()
    if clave in c:
        return [tuple(p) for p in c[clave]]
    v = M.Video(path, min(tiempos), max(tiempos) + 0.1, tam, crop=crop, tmap=lambda lt: tiempos[min(len(tiempos) - 1, round(lt * M.FPS))])
    x0, y0, x1, y1 = [int(round(q / RED)) for q in caja]
    plantilla, centros = None, []
    px, py = (x0 + x1) / 2, (y0 + y1) / 2
    for k in range(len(tiempos)):
        im = np.asarray(v(k / M.FPS).convert("L").reduce(RED))
        if plantilla is None:
            plantilla = im[y0:y1, x0:x1].copy()
            centros.append((px, py))
            continue
        th, tw = plantilla.shape
        r = ventana // RED
        a0, b0 = max(0, int(px - tw / 2 - r)), max(0, int(py - th / 2 - r))
        a1, b1 = min(im.shape[1], int(px + tw / 2 + r)), min(im.shape[0], int(py + th / 2 + r))
        zona = im[b0:b1, a0:a1]
        if zona.shape[0] < th or zona.shape[1] < tw:
            centros.append((px, py))
            continue
        res = cv2.matchTemplate(zona, plantilla, cv2.TM_CCOEFF_NORMED)
        _, mx, _, loc = cv2.minMaxLoc(res)
        if mx > 0.45:
            px, py = a0 + loc[0] + tw / 2, b0 + loc[1] + th / 2
            # la plantilla se renueva poco a poco (el objeto cambia de postura al andar)
            nueva = im[int(py - th / 2):int(py - th / 2) + th, int(px - tw / 2):int(px - tw / 2) + tw]
            if nueva.shape == plantilla.shape:
                plantilla = (0.85 * plantilla + 0.15 * nueva).astype(np.uint8)
        centros.append((px, py))
    v.cerrar()
    arr = np.array(centros, float) * RED
    if len(arr) > suave:      # media móvil centrada: sin temblores
        ker = np.ones(suave) / suave
        pad = np.pad(arr, ((suave // 2, suave // 2), (0, 0)), mode="edge")
        arr = np.stack([np.convolve(pad[:, i], ker, mode="valid") for i in range(2)], 1)
    out = [(float(a), float(b)) for a, b in arr]
    c[clave] = out
    CACHE.write_text(json.dumps(c))
    return out
