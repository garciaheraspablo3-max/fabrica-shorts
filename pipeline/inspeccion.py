"""ffprobe: duración, códec, resolución, FPS y audio de un vídeo.

Uso:  python pipeline/inspeccion.py archivo.mp4 [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import ejecutar


def _fps(txt: str) -> float:
    try:
        return float(Fraction(txt))
    except (ValueError, ZeroDivisionError):
        return 0.0


def inspeccionar(ruta) -> dict:
    ruta = Path(ruta)
    if not ruta.exists():
        raise FileNotFoundError(ruta)
    r = ejecutar(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", ruta])
    datos = json.loads(r.stdout)
    video = next((s for s in datos.get("streams", []) if s.get("codec_type") == "video"), None)
    audio = next((s for s in datos.get("streams", []) if s.get("codec_type") == "audio"), None)
    fmt = datos.get("format", {})
    dur = float(fmt.get("duration") or (video or {}).get("duration") or 0)
    info = {
        "archivo": ruta.name,
        "duracion": round(dur, 3),
        "contenedor": fmt.get("format_name"),
        "tamano_mb": round(int(fmt.get("size", 0)) / 1e6, 2),
        "video": None,
        "audio": None,
    }
    if video:
        rot = 0
        for sd in video.get("side_data_list", []) or []:
            if "rotation" in sd:
                rot = int(sd["rotation"])
        info["video"] = {
            "codec": video.get("codec_name"),
            "ancho": video.get("width"),
            "alto": video.get("height"),
            "fps": round(_fps(video.get("avg_frame_rate", "0/1")), 3),
            "rotacion": rot,
            "pix_fmt": video.get("pix_fmt"),
        }
    if audio:
        info["audio"] = {
            "codec": audio.get("codec_name"),
            "hz": int(audio.get("sample_rate", 0) or 0),
            "canales": audio.get("channels"),
        }
    return info


def area_util(ruta, inicio: float = 0.0, segundos: float = 8.0) -> tuple[int, int, int, int]:
    """(ancho, alto, x, y) del área sin barras negras, con cropdetect sobre un tramo del vídeo (la más repetida)."""
    import re
    r = ejecutar(["ffmpeg", "-v", "info", "-ss", f"{max(inicio, 0):.2f}", "-t", f"{segundos}", "-i", ruta,
                  "-vf", "fps=3,cropdetect=limit=24:round=2:reset=0", "-f", "null", "-"], check=False)
    cs = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", r.stderr or "")
    if not cs:
        v = inspeccionar(ruta)["video"]
        return v["ancho"], v["alto"], 0, 0
    return tuple(int(x) for x in max(set(cs), key=cs.count))


def resumen(info: dict) -> str:
    v, a = info["video"], info["audio"]
    vtxt = f"{v['codec']} {v['ancho']}x{v['alto']} {v['fps']}fps" if v else "sin vídeo"
    atxt = f"{a['codec']} {a['hz']}Hz {a['canales']}ch" if a else "sin audio"
    return f"{info['archivo']}: {info['duracion']:.1f}s · {vtxt} · {atxt} · {info['tamano_mb']} MB"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archivo")
    p.add_argument("--json", action="store_true", help="salida en JSON")
    a = p.parse_args(argv)
    info = inspeccionar(a.archivo)
    print(json.dumps(info, ensure_ascii=False, indent=2) if a.json else resumen(info))


if __name__ == "__main__":
    main()
