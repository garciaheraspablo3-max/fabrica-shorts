"""Comprobaciones técnicas del MP4 final. Si falla alguna, el Short NO se sube.

Uso:  python pipeline/calidad.py --video trabajo/short.mp4 --trabajo trabajo [--duracion 38]
Escribe trabajo/calidad.json y trabajo/calidad.md. Código de salida 0 = todo correcto, 2 = hay fallos.
Estado final: "ok" (se sube), "revisar" (se sube marcado, hay recursos que faltaban) o "fallo" (no se sube).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
from PIL import Image

from pipeline.comun import cargar_ajustes, ejecutar, guardar_json, leer_json, log
from pipeline.inspeccion import inspeccionar


def _luma_media(video: Path, t: float, tmp: Path) -> float:
    png = tmp / "q_frame.png"
    ejecutar(["ffmpeg", "-y", "-v", "error", "-ss", f"{max(t, 0):.3f}", "-i", video, "-frames:v", "1", png])
    a = np.asarray(Image.open(png).convert("L"), dtype=np.float32)
    return float(a.mean())


def _volumen(video: Path) -> tuple[float | None, float | None]:
    r = ejecutar(["ffmpeg", "-v", "info", "-i", video, "-vn", "-af", "volumedetect", "-f", "null", "-"], check=False)
    m = re.search(r"mean_volume:\s*(-?[\d.]+) dB", r.stderr or "")
    x = re.search(r"max_volume:\s*(-?[\d.]+) dB", r.stderr or "")
    return (float(m.group(1)) if m else None, float(x.group(1)) if x else None)


def comprobar(video: Path, duracion_guion: float | None, trabajo: Path, montaje: dict | None = None) -> dict:
    aj = cargar_ajustes()
    V = aj["video"]
    checks: list[dict] = []

    def c(nombre: str, ok: bool, detalle: str, grave: bool = True):
        checks.append({"comprobacion": nombre, "ok": bool(ok), "detalle": detalle, "grave": grave})

    video = Path(video)
    c("El archivo existe", video.exists() and video.stat().st_size > 10_000, f"{video}")
    if not (video.exists() and video.stat().st_size > 10_000):
        return _cierre(checks, montaje)
    try:
        info = inspeccionar(video)
        c("El archivo se abre (ffprobe)", info["video"] is not None, f"{info['contenedor']}")
    except Exception as e:
        c("El archivo se abre (ffprobe)", False, str(e)[:200])
        return _cierre(checks, montaje)

    v, a = info["video"], info["audio"]
    c("Resolución 1080x1920", v and (v["ancho"], v["alto"]) == (V["ancho"], V["alto"]), f"{v['ancho']}x{v['alto']}")
    c("30 fps", v and abs(v["fps"] - V["fps"]) < 0.1, f"{v['fps']} fps")
    c("Vídeo H.264", v["codec"] == "h264", v["codec"])
    c("Audio AAC presente", a is not None and a["codec"] == "aac", a["codec"] if a else "sin audio")
    if duracion_guion:
        tol = aj["duracion"]["tolerancia_s"]
        c(f"Duración dentro de ±{tol:g} s de {duracion_guion:g} s", abs(info["duracion"] - duracion_guion) <= tol,
          f"{info['duracion']:.2f} s")
    c("Duración entre 30 y 45 s (objetivo del canal)", aj["duracion"]["objetivo_min"] <= info["duracion"] <= aj["duracion"]["objetivo_max"],
      f"{info['duracion']:.2f} s", grave=False)
    if a:
        media, maxv = _volumen(video)
        c("El audio no está en silencio", media is not None and media > -45, f"volumen medio {media} dB, máximo {maxv} dB")
        c("El audio no satura", maxv is None or maxv <= -0.1, f"máximo {maxv} dB", grave=False)
    tmp = Path(trabajo)
    tmp.mkdir(parents=True, exist_ok=True)
    ini, fin = _luma_media(video, 0.05, tmp), _luma_media(video, info["duracion"] - 0.15, tmp)
    c("Sin fotograma negro al inicio", ini > 12, f"luminosidad {ini:.0f}/255")
    c("Sin fotograma negro al final", fin > 12, f"luminosidad {fin:.0f}/255")
    if montaje:
        c("Todas las escenas tienen su clip de gameplay", not montaje.get("escenas_sin_clip"), ", ".join(montaje.get("escenas_sin_clip", [])) or "sí")
        c("Hay voz en el Short", montaje.get("voces", 0) > 0, f"{montaje.get('voces', 0)} pistas de voz")
        c("Subtítulos generados", montaje.get("subtitulos", 0) > 0, f"{montaje.get('subtitulos', 0)} subtítulos")
        esc = montaje.get("escenas_info", [])
        if esc:
            mal_p = [p for p in montaje.get("pausas", []) if "NO se encontró" in p["estado"]]
            c("Ningún tramo usa una pantalla de pausa/menú", not mal_p, "; ".join(p["escena"] for p in mal_p) or f"{len(montaje.get('pausas', []))} tramos revisados con OCR")
            golpes = sum(e["movimiento"] == "golpe" for e in esc)
            c("Máximo 2 golpes de zoom", golpes <= 2, f"{golpes} golpes")
            rep_m = [esc[i]["escena"] for i in range(1, len(esc)) if esc[i]["movimiento"] == esc[i - 1]["movimiento"]]
            c("Sin movimiento de cámara repetido en escenas seguidas", not rep_m, ", ".join(rep_m) or "; ".join(e["movimiento"] for e in esc))
            rep_t = [esc[i]["escena"] for i in range(2, len(esc)) if esc[i]["transicion_entrada"] == esc[i - 1]["transicion_entrada"]]
            c("Sin transición repetida en cortes seguidos", not rep_t, ", ".join(rep_t) or "; ".join(str(e["transicion_entrada"]) for e in esc[1:]))
            c("Encuadres alternados (no siempre el mismo)", len({e["encuadre"] for e in esc}) >= min(2, len(esc)), "; ".join(e["encuadre"] for e in esc))
            c("Texto principal arriba y subtítulos abajo (nada en el centro)", montaje.get("y_texto_principal", 9999) < 0.3 * V["alto"] and montaje["banda_subtitulos"][0] >= 0.7 * V["alto"],
              f"texto principal desde y={montaje.get('y_texto_principal')}, banda de subtítulos y={montaje.get('banda_subtitulos')}")
            sin_hora = [x for x in montaje.get("sonidos", []) if x.get("inicio") is None]
            c("Cada sonido tiene su hora exacta", not sin_hora, f"{len(montaje.get('sonidos', []))} sonidos con hora")
            mz = montaje.get("mezcla", {})
            if mz.get("voz_max_db") is not None and mz.get("fx_max_db") is not None:
                c("Los efectos no tapan la voz", mz["fx_max_db"] <= mz["voz_max_db"] - 3, f"pico efectos {mz['fx_max_db']} dB, pico voz {mz['voz_max_db']} dB", grave=False)
    return _cierre(checks, montaje, info)


def _cierre(checks, montaje, info=None) -> dict:
    graves = [x for x in checks if not x["ok"] and x["grave"]]
    errores_recursos = [p["msg"] for p in (montaje or {}).get("problemas", []) if p["nivel"] == "error"]
    if graves:
        estado = "fallo"
    elif errores_recursos:
        estado = "revisar"
    else:
        estado = "ok"
    return {"estado": estado, "comprobaciones": checks, "problemas_recursos": errores_recursos,
            "avisos": [p["msg"] for p in (montaje or {}).get("problemas", []) if p["nivel"] == "aviso"], "info": info}


def a_markdown(res: dict, titulo: str) -> str:
    emoji = {"ok": "✅ OK", "revisar": "⚠️ REVISAR", "fallo": "❌ FALLO (no se sube)"}[res["estado"]]
    t = [f"### {titulo}: {emoji}", "", "| Comprobación | Resultado | Detalle |", "|---|---|---|"]
    for x in res["comprobaciones"]:
        marca = "✅" if x["ok"] else ("❌" if x["grave"] else "⚠️")
        t.append(f"| {x['comprobacion']} | {marca} | {x['detalle']} |")
    if res["problemas_recursos"]:
        t += ["", "**Recursos que faltaban (se usó un fallback):**"] + [f"- {m}" for m in res["problemas_recursos"]]
    if res["avisos"]:
        t += ["", "**Avisos:**"] + [f"- {m}" for m in res["avisos"]]
    return "\n".join(t) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--video", required=True)
    p.add_argument("--trabajo", default="trabajo")
    p.add_argument("--duracion", type=float, help="DURACION del guion (si no, se lee de plan.json)")
    a = p.parse_args(argv)
    trabajo = Path(a.trabajo)
    plan = leer_json(trabajo / "plan.json") if (trabajo / "plan.json").exists() else {}
    montaje = leer_json(trabajo / "montaje.json") if (trabajo / "montaje.json").exists() else None
    res = comprobar(Path(a.video), a.duracion or plan.get("duracion"), trabajo, montaje)
    guardar_json(res, trabajo / "calidad.json")
    md = a_markdown(res, plan.get("archivo", Path(a.video).stem))
    (trabajo / "calidad.md").write_text(md, encoding="utf-8")
    print(md)
    raise SystemExit(0 if res["estado"] != "fallo" else 2)


if __name__ == "__main__":
    main()
