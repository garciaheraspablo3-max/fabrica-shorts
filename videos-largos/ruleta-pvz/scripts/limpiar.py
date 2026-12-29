#!/usr/bin/env python3
"""Rehace las versiones limpias a partir de cortes.json.
Uso: limpiar.py CARPETA_GAMEPLAYS CARPETA_SALIDA [texto_del_nombre ...]
Velocidad normal, 1920x864, H.264 CRF 14 a 60 fps constantes, con mini fundido de audio en cada corte."""
import json, subprocess, sys
from pathlib import Path

C = json.loads((Path(__file__).parent.parent / "cortes.json").read_text())
FA, FPS = C["fundido_audio_s"], C["fps"]


def main():
    ent, sal, filtros = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
    sal.mkdir(parents=True, exist_ok=True)
    for p in C["partidas"]:
        if filtros and not any(f in p["limpio"] for f in filtros):
            continue
        cmd = ["ffmpeg", "-v", "error", "-nostdin", "-y"]
        fc, n = [], len(p["tramos"])
        for i, t in enumerate(p["tramos"]):
            # medio fotograma de margen para que entren y salgan justo los fotogramas apuntados
            a, b = max(0, t["inicio"] - 0.0005), t["fin"] - 0.0005
            d = round(t["fin"] - t["inicio"], 4)
            cmd += ["-ss", f"{a:.4f}", "-t", f"{b - a:.4f}", "-i", str(ent / t["archivo"])]
            fc.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={FPS},format=yuv420p[v{i}]")
            fc.append(f"[{i}:a]aresample=async=1:first_pts=0,apad,atrim=0:{d},"
                      f"afade=t=in:d={FA},afade=t=out:st={d - FA:.4f}:d={FA}[a{i}]")
        fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
        tmp = sal / ("_" + p["limpio"])
        cmd += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
                "-preset", "veryfast", "-crf", "14", "-g", "120", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", str(tmp)]
        subprocess.run(cmd, check=True)
        tmp.rename(sal / p["limpio"])
        print("ok", p["limpio"], flush=True)


main()
