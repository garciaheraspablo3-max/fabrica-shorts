"""Genera los guiones .txt de GTA Comparaciones a partir de config/comparaciones-gta.yaml.

Uso:  python pipeline/generar_guiones.py [--salida guiones/gta-comparaciones]
Cada guion = una comparación = un Short, con la estructura de los Shorts de referencia:
  gancho (frase partida en 3 planos, con voz) -> un plano por juego en orden III, Vice City, SA, IV, V -> GTA VI al final.
Los planos de los juegos no llevan voz (solo logo, efectos y música), como en las referencias.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import CONFIG, RAIZ, cargar_yaml, log

ORDEN = ["gta-3", "vice-city", "san-andreas", "gta-4", "gta-5", "gta-6"]
NOMBRES = {"gta-3": "GTA III", "vice-city": "VICE CITY", "san-andreas": "SAN ANDREAS", "gta-4": "GTA IV", "gta-5": "GTA V", "gta-6": "GTA VI"}
SALIDA_DEFECTO = RAIZ / "guiones" / "gta-comparaciones"


def _t(x: float) -> str:
    return f"{x:05.1f}"


def generar(c: dict, aj: dict) -> str:
    faltan = [j for j in ORDEN if j not in c["ventanas"]]
    if faltan:
        raise ValueError(f"{c['id']}: faltan juegos {faltan} (hacen falta los 6, en este orden: {ORDEN})")
    gd, gdesp = aj["gancho_duracion_s"], aj["gancho_desplazamiento_s"]
    hook = c["hook"]
    clips_gancho = c.get("hook_clips") or ["gta-6", "gta-5", "gta-4"]
    escenas, t = [], 0.0
    for n, (frase, juego) in enumerate(zip(hook, clips_gancho), 1):
        ini, dur = c["ventanas"][juego]
        ini_g = ini + min(gdesp, max(0.0, dur - gd))
        escenas.append((t, t + gd, f"GANCHO {n}", None, frase, (ini_g, ini_g + gd)))
        t += gd
    for juego in ORDEN:
        ini, dur = c["ventanas"][juego]
        escenas.append((t, t + dur, NOMBRES[juego], juego, "", (ini, ini + dur)))
        t += dur
    total = round(t)
    L = [f"ARCHIVO: {c['id']}", f"TEMA: {c['titulo']} en cada GTA", "FORMATO: 9:16", f"DURACION: {total}s", ""]
    for a, b, nombre, juego, voz, (ci, cf) in escenas:
        L.append(f"[{_t(a)}-{_t(b)}] {nombre}")
        if voz:
            L.append(f"VOZ: {voz}")
        if juego:
            L.append(f"JUEGO: {juego}")
        L.append(f"CLIP: {c['video']} inicio={ci:.1f} fin={cf:.1f}")
        L.append("")
    return "\n".join(L)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--salida", default=str(SALIDA_DEFECTO))
    p.add_argument("--tabla", default="comparaciones-gta.yaml")
    a = p.parse_args(argv)
    datos = cargar_yaml(a.tabla)
    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    for c in datos["comparaciones"]:
        ruta = salida / f"{c['id']}.txt"
        ruta.write_text(generar(c, datos["ajustes"]), encoding="utf-8")
        log(f"{ruta.relative_to(RAIZ) if ruta.is_relative_to(RAIZ) else ruta}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
