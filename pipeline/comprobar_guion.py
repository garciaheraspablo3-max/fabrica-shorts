"""Comprueba un guion SIN renderizar: muestra el guion, qué recurso se usaría para cada campo y cuáles faltan.

Uso:  python pipeline/comprobar_guion.py --canal pvz --archivo 001-lanzaguisantes.txt [--salida informe.md] [--local DIR]
Código de salida 3 si falta algún recurso.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline import guion, recursos
from pipeline.comun import canal as cfg_canal
from pipeline.comun import salir_con_error
from pipeline.drive import abrir_fuente


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--canal", required=True)
    p.add_argument("--archivo", required=True)
    p.add_argument("--salida")
    p.add_argument("--local")
    a = p.parse_args(argv)
    fuente = abrir_fuente(a.local)
    ruta = guion.leer_guion(a.canal, a.archivo, fuente, Path("trabajo/comprobacion"))
    texto = ruta.read_text(encoding="utf-8-sig")
    try:
        plan, avisos = guion.construir_plan(texto)
    except ValueError as e:
        salir_con_error(f"Guion no válido: {e}")
    filas = recursos.comprobar(plan, a.canal, fuente)
    L = [f"# Comprobación del guion {a.archivo}", "", "## Texto del guion (tal cual está en Drive)", "", "```", texto.rstrip(), "```", ""]
    if avisos:
        L += ["## Avisos del parser"] + [f"- {x}" for x in avisos] + [""]
    L += ["## CLIP → archivo de entrada/ que se usaría", "", "| Escena | Pedido en el guion | Archivo real en Drive | Tramo |", "|---|---|---|---|"]
    for e in plan["escenas"]:
        if e["clip"]:
            f = next((x for x in filas if x["campo"] == "CLIP" and x["nombre"] == e["clip"]["archivo"]), None)
            real = f["encontrado"] if f and f["existe"] else "**NO EXISTE**"
            if f and f["existe"] and f["encontrado"] != e["clip"]["archivo"]:
                real += " (**nombre NO exacto**)"
            L.append(f"| {e['nombre']} | `{e['clip']['archivo']}` | {real} | {e['clip']['inicio']}–{e['clip']['fin']} s |")
        else:
            L.append(f"| {e['nombre']} | (sin CLIP) | — | — |")
    L += ["", "## Recursos", "", "| Campo | Pedido | Existe | Dónde | Gravedad |", "|---|---|---|---|---|"]
    for f in filas:
        if f["campo"] == "CLIP":
            continue
        donde = f"{f['ruta']}/{f['encontrado']}" if f["existe"] else "—"
        ex = "sí" if f["existe"] and f["encontrado"] == f["nombre"] else ("**solo con otro nombre**" if f["existe"] else "**NO**")
        L.append(f"| {f['campo']} | `{f['nombre']}` | {ex} | {donde} | {f['gravedad']} |")
    faltan = [f for f in filas if not f["existe"]]
    L += ["", f"## Faltan {len(faltan)} recursos" if faltan else "## No falta ningún recurso", ""]
    L += [f"- {f['campo']} `{f['nombre']}` (escena {f['escena']}, {f['gravedad']})" for f in faltan]
    if fuente.avisos:
        L += ["", "## Avisos de nombres"] + [f"- {x}" for x in fuente.avisos]
    c = cfg_canal(a.canal)
    L += ["", f"Música configurada: `{c.get('musica_archivo')}`"]
    out = "\n".join(L) + "\n"
    print(out)
    if a.salida:
        Path(a.salida).parent.mkdir(parents=True, exist_ok=True)
        Path(a.salida).write_text(out, encoding="utf-8")
    raise SystemExit(3 if faltan else 0)


if __name__ == "__main__":
    main()
