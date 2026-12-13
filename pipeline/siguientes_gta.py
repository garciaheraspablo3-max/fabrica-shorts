"""Elige los próximos guiones de GTA que aún no tienen Short publicado (para los Shorts diarios).

Uso:  python pipeline/siguientes_gta.py --cantidad 2 [--publicados gta-001-robar-coche,...]
Recorre config/comparaciones-gta.yaml en orden, salta las comparaciones con "verificar: true" (tiempos sin comprobar)
y las que ya tienen Release "gta-<id>". Sin --publicados, lee los Releases del repositorio con `gh api` (GH_TOKEN).
Escribe en la salida estándar un JSON: {"guiones": ["009-....txt", ...], "pendientes": N}
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import cargar_yaml


def releases_publicados() -> set[str]:
    repo = os.environ.get("GITHUB_REPOSITORY", "garciaheraspablo3-max/fabrica-shorts")
    tags, pagina = set(), 1
    while True:
        r = subprocess.run(["gh", "api", f"repos/{repo}/releases?per_page=100&page={pagina}", "--jq", ".[].tag_name"],
                           capture_output=True, text=True, check=True)
        nuevos = [x for x in r.stdout.split() if x]
        tags.update(nuevos)
        if len(nuevos) < 100:
            return tags
        pagina += 1


def elegir(comparaciones: list[dict], publicados: set[str], cantidad: int) -> dict:
    listas = [c["id"] for c in comparaciones if not c.get("verificar")]
    pendientes = [i for i in listas if f"gta-{i}" not in publicados]
    return {"guiones": [f"{i}.txt" for i in pendientes[:cantidad]], "pendientes": len(pendientes),
            "sin_verificar": [c["id"] for c in comparaciones if c.get("verificar")]}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cantidad", type=int, default=2)
    p.add_argument("--publicados", default=None, help="tags separados por comas (si no, se consultan los Releases)")
    a = p.parse_args(argv)
    pub = set(filter(None, a.publicados.split(","))) if a.publicados is not None else releases_publicados()
    print(json.dumps(elegir(cargar_yaml("comparaciones-gta.yaml")["comparaciones"], pub, a.cantidad)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
