"""Reglas de las etiquetas grandes: como mucho 1 cada ~6 s, cada una al menos 2,5 s y nunca dos a la vez.
Las pequeñas (rótulo encima de un panel, nombre bajo una tarjeta, el x8) no cuentan.

Uso:  python scripts/revisar_etiquetas.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import montaje as Mo  # noqa: E402

PEQUENAS = ("ANUNCIO", "ANUNCIO 1", "ANUNCIO 2", "ANUNCIO 3", "ANGRY PLANTS", "SANDBOX DESDE ARRIBA",
            "JUNTAR PLANTAS", "SANDBOX DE LADO", "LO QUE PROMETE", "LO QUE HAY")
SEPARACION, MINIMA = 5.5, 2.45


def etiquetas():
    P = Mo.Plan()
    for sec in (Mo.intro, Mo.carpeta, Mo.angry, Mo.juntar, Mo.arriba, Mo.lado, Mo.ranking, Mo.musica):
        sec(P)
    out = []
    for c in P.C:
        t = getattr(c.fuente, "texto", None)
        if t is None or t.startswith(">>") or t.strip() in PEQUENAS:
            continue
        out.append([c.t0, c.t1, t.replace("\n", " / ")])
    out.sort()
    # una lista que crece (varias capas seguidas en el mismo sitio) cuenta como UNA etiqueta
    grupos = []
    for t0, t1, t in out:
        contador = grupos and t.isdigit() and grupos[-1][2].split(" ")[-1].isdigit()     # 6, 10, 20, 25...
        if grupos and abs(t0 - grupos[-1][1]) < 0.02 and (contador or t.startswith(grupos[-1][2].split(" / ")[0])):
            grupos[-1][1], grupos[-1][2] = t1, (grupos[-1][2] + " " + t) if contador else t
        else:
            grupos.append([t0, t1, t])
    return grupos


def main():
    g = etiquetas()
    avisos = 0
    for k, (t0, t1, t) in enumerate(g):
        notas = []
        if t1 - t0 < MINIMA:
            notas.append(f"dura {t1 - t0:.1f} s")
        if k and t0 - g[k - 1][0] < SEPARACION:
            notas.append(f"solo {t0 - g[k - 1][0]:.1f} s tras la anterior")
        if k and t0 < g[k - 1][1] - 0.05:
            notas.append("SE PISA con la anterior")
        avisos += bool(notas)
        print(f"{t0:7.2f}-{t1:7.2f} {t[:60]:60s} {'  <- ' + ', '.join(notas) if notas else ''}")
    print(f"{len(g)} etiquetas grandes, {avisos} avisos")


if __name__ == "__main__":
    main()
