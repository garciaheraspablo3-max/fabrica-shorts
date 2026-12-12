"""Sube el MP4 (y su informe) a un Release de GitHub con la CLI `gh` (en Actions usa GITHUB_TOKEN).

Uso:
  python pipeline/release.py --tag pvz-001-lanzaguisantes --titulo "pvz-001-lanzaguisantes" \\
      --archivos trabajo/short.mp4 trabajo/calidad.md [--notas notas.md] [--revisar]
Si el Release ya existe, reemplaza los archivos con el mismo nombre (--clobber). Comprueba que quedaron subidos.
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import ejecutar, log, salir_con_error


def subir_borrador(tag: str, archivos: list[Path]) -> str:
    """Sube archivos a un Release que ya existe sin tocar su título ni sus notas (borradores para revisar)."""
    ejecutar(["gh", "release", "upload", tag, *archivos, "--clobber"])
    r = ejecutar(["gh", "release", "view", tag, "--json", "url"])
    log(f"Borrador subido a {json.loads(r.stdout)['url']}: " + ", ".join(Path(a).name for a in archivos))
    return json.loads(r.stdout)["url"]


def publicar(tag: str, titulo: str, archivos: list[Path], notas: str, prerelease: bool = False) -> str:
    for f in archivos:
        if not Path(f).exists():
            salir_con_error(f"No existe el archivo a subir: {f}")
    existe = ejecutar(["gh", "release", "view", tag], check=False).returncode == 0
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as nf:
        nf.write(notas)
    if not existe:
        cmd = ["gh", "release", "create", tag, "--title", titulo, "--notes-file", nf.name]
        if prerelease:
            cmd.append("--prerelease")
        ejecutar(cmd)
    else:
        ejecutar(["gh", "release", "edit", tag, "--title", titulo, "--notes-file", nf.name] + (["--prerelease"] if prerelease else ["--prerelease=false"]))
    ejecutar(["gh", "release", "upload", tag, *archivos, "--clobber"])
    r = ejecutar(["gh", "release", "view", tag, "--json", "assets,url"])
    datos = json.loads(r.stdout)
    subidos = {a["name"] for a in datos["assets"]}
    faltan = [Path(f).name for f in archivos if Path(f).name not in subidos]
    if faltan:
        salir_con_error(f"El Release no contiene: {', '.join(faltan)}")
    log(f"Release {tag} listo: {datos['url']}")
    for a in datos["assets"]:
        log(f"  - {a['name']} ({a['size']/1e6:.1f} MB)")
    return datos["url"]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tag", required=True)
    p.add_argument("--titulo")
    p.add_argument("--archivos", nargs="+", required=True)
    p.add_argument("--notas", help="archivo .md con las notas del Release")
    p.add_argument("--revisar", action="store_true", help="marcar como pre-release (hay cosas por revisar)")
    a = p.parse_args(argv)
    notas = Path(a.notas).read_text(encoding="utf-8") if a.notas else ""
    publicar(a.tag, a.titulo or a.tag, [Path(x) for x in a.archivos], notas, a.revisar)


if __name__ == "__main__":
    main()
