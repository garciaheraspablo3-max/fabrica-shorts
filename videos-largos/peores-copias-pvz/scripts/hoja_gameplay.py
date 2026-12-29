"""Hoja de revisión de una grabación: un fotograma cada N s con su estado y puntuación.
python scripts/hoja_gameplay.py ALIAS [--cada 2] [--desde a --hasta b]
"""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fuentes import ruta, BASE
from hoja import frames, hoja_de, mmss
from analizar_gameplay import ZONA

COLOR = {"juego": "white", "muerto": "gray", "anuncio": "orange", "negro": "red", "blanco": "red", "otra": "red"}

ap = argparse.ArgumentParser()
ap.add_argument("alias")
ap.add_argument("--cada", type=float, default=2)
ap.add_argument("--desde", type=float, default=0)
ap.add_argument("--hasta", type=float)
ap.add_argument("--ancho", type=int, default=150)
a = ap.parse_args()
st = json.load(open(BASE / "trabajo" / "gameplay_stats" / f"{a.alias}.json"))
crop = ZONA.get(a.alias)
w = a.ancho
h = {"2544": int(w * 1080 / 472), "2541": int(w * 488 / 1080)}.get(a.alias, int(w * 1080 / 2400)) // 2 * 2
fr = frames(ruta(a.alias), a.cada, a.desde, a.hasta, w=w, h=h, crop=crop)
items = []
for t, im in fr:
    s = st[min(len(st) - 1, int(t))]
    items.append((im, f"{mmss(t)[:-2]} {s['estado'][:4]} {s['punt']:.1f}", COLOR[s["estado"]]))
suf = f"_{int(a.desde)}" if a.desde else ""
hoja_de(items, BASE / "trabajo" / "vistas" / f"{a.alias}_estados{suf}.jpg", columnas=10 if a.alias != "2544" else 16,
        ancho=w if a.alias != "2544" else 90, titulo=f"{a.alias} cada {a.cada}s (blanco=juego gris=muerto naranja=anuncio rojo=fuera)")
