"""Lista los tramos de vídeo que usa el montaje: fuente, segundos de la fuente, congelados (el clip se queda
quieto más de 0,4 s) y memes que se acaban antes que su capa (se quedarían en el último fotograma).

Uso:  python scripts/revisar_clips.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import montaje as Mo  # noqa: E402
import motor as M  # noqa: E402


def video_de(f):
    while not isinstance(f, M.Video):
        f = getattr(f, "f", None)
        if f is None:
            return None
    return f


def main():
    P = Mo.construir()
    filas = []
    for c in sorted(P.C, key=lambda c: c.t0):
        v = video_de(c.fuente)
        if v is None:
            continue
        d = c.t1 - c.t0
        n = max(2, int(d * 30))
        if isinstance(v, M.VideoMem):          # en memoria: el bucle / ping-pong cuenta como movimiento
            nf = max(1, int((v.fin - v.ini + 0.2) * 30))

            def idx(lt, v=v, nf=nf):
                i = int(round((v.tmap(lt) - v.ini) * 30))
                if v.bucle == "bucle":
                    i %= nf
                elif v.bucle == "pingpong" and nf > 1:
                    i %= 2 * nf - 2
                    i = i if i < nf else 2 * nf - 2 - i
                return v.ini + min(max(i, 0), nf - 1) / 30
            src = [idx(k / 30) for k in range(n)]
        else:
            src = [min(max(v.tmap(k / 30), v.ini), v.fin) for k in range(n)]
        quieto, ini_q, congelados = 0, None, []
        for k in range(1, n):
            if abs(src[k] - src[k - 1]) < 1e-4:
                if ini_q is None:
                    ini_q = k - 1
            else:
                if ini_q is not None and (k - ini_q) / 30 > 0.4:
                    congelados.append((c.t0 + ini_q / 30, c.t0 + k / 30))
                ini_q = None
        if ini_q is not None and (n - ini_q) / 30 > 0.4:
            congelados.append((c.t0 + ini_q / 30, c.t1))
        filas.append((c, v, min(src), max(src), congelados))
        nombre = Path(v.path).name[:28]
        cg = " ".join(f"[{a:.1f}-{b:.1f}]" for a, b in congelados)
        print(f"{c.t0:7.2f}-{c.t1:7.2f} {c.nombre[:18]:18s} {nombre:28s} src {min(src):7.2f}-{max(src):7.2f}"
              + (f"  CONGELADO {cg}" if congelados else ""))
    return filas


if __name__ == "__main__":
    main()
