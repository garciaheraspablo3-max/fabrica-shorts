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
        pl = montaje.get("planos", [])
        if pl:
            R = aj["ritmo"]
            mal_p = [p for p in montaje.get("pausas", []) if "NO se encontró" in p["estado"]]
            c("Ningún tramo usa una pantalla de pausa/menú", not mal_p, "; ".join(p["escena"] for p in mal_p) or f"{len(montaje.get('pausas', []))} tramos revisados con OCR")
            try:
                from pipeline import pausas
                en_final = pausas.revisar_tramo(video, 0.0, max(0.5, info["duracion"] - 0.3))
            except Exception as ex:   # sin tesseract no se puede, y se dice
                en_final = None
                c("OCR del vídeo final sin 'GAME PAUSED'", False, f"no se pudo ejecutar el OCR: {str(ex)[:100]}", grave=False)
            if en_final is not None:
                c("OCR del vídeo final sin 'GAME PAUSED'", not en_final, f"{len(en_final)} fotogramas con pausa" + (f" en t={[m['t'] for m in en_final][:6]}" if en_final else " (revisado cada 0,5 s)"))
            c(f"Primer corte a los {R['primer_corte_s']:g} s", len(pl) > 1 and abs(pl[1]["t0"] - R["primer_corte_s"]) < 0.06, f"primer corte en {pl[1]['t0'] if len(pl) > 1 else None} s")
            largos = [p["indice"] for p in pl[1:-1] if not (R["corte_min_s"] - 0.06 <= p["dur"] <= R["corte_max_s"] + 0.3)]
            c(f"Un corte cada {R['corte_min_s']:g}-{R['corte_max_s']:g} s tras el primero", not largos,
              f"{len(pl) - 1} planos; duraciones {min(p['dur'] for p in pl[1:]):.2f}-{max(p['dur'] for p in pl[1:]):.2f} s" + (f"; fuera de rango: {largos}" if largos else ""), grave=False)
            golpes = sum(p["movimiento"] == "golpe" for p in pl)
            c("Máximo 2 golpes de zoom", golpes <= 2, f"{golpes} golpes")
            rep_m = [p["indice"] for i, p in enumerate(pl[1:], 1) if p["movimiento"] == pl[i - 1]["movimiento"]]
            c("Cada plano con movimiento distinto del anterior", not rep_m, f"repetidos en planos {rep_m}" if rep_m else f"{len(pl)} planos sin repetir seguidos")
            rep_e = [p["indice"] for i, p in enumerate(pl[1:], 1) if p["encuadre"] == pl[i - 1]["encuadre"]]
            c("Encuadres alternados (nunca el mismo en planos seguidos)", not rep_e, f"repetidos en planos {rep_e}" if rep_e else "general / acercamiento / lateral alternados")
            trs = [p["transicion_entrada"] for p in pl[1:]]
            c("Una transición distinta en cada corte", len(set(trs)) == len(trs), f"{len(set(trs))} distintas en {len(trs)} cortes")
            sn = [x["inicio"] for x in montaje.get("sonidos", [])]
            sin_sfx = [p["indice"] for p in pl[1:] if not any(abs(t - p["t0"]) <= 0.25 for t in sn)]
            c("Un sonido en cada corte, en su instante", not sin_sfx, f"{len(pl) - 1} cortes" + (f"; sin sonido en planos {sin_sfx}" if sin_sfx else " con sonido a ±0,25 s"))
            puntos = sorted([0.0, info["duracion"]] + sn)
            hueco = max(b - a_ for a_, b in zip(puntos, puntos[1:]))
            c(f"Nunca más de {R['hueco_sonido_max_s']:g} s sin sonido", hueco <= R["hueco_sonido_max_s"] + 0.05, f"hueco máximo {hueco:.2f} s entre {len(sn)} efectos")
            zs = [(p["t0"] + z["inicio"]) for p in pl for z in p["zooms"]]
            c("Sonido en cada golpe de zoom", all(any(abs(t - z) <= 0.3 for t in sn) for z in zs), f"{len(zs)} golpes")
            capas = montaje.get("capas", [])
            ent = [x for x in capas if x["tipo"] in ("intro-recorte", "recorte")]
            c("Sonido en cada entrada de la planta", all(any(abs(t - x["t_on"]) <= 0.1 for t in sn) for x in ent), f"{len(ent)} entradas", grave=not any("Falta" in p_["msg"] for p_ in montaje.get("problemas", [])))
            largo_r = [x for x in capas if x["tipo"] == "recorte" and x["t_off"] - x["t_on"] > aj["recorte_planta"]["duracion_max_s"] + 0.01]
            c("El recorte de la planta dura como máximo 3 s", not largo_r, f"{len([x for x in capas if x['tipo'] == 'recorte'])} apariciones fuera de la intro")
            memes = [x for x in capas if x["tipo"] == "meme"]
            c("2 o 3 memes por Short", 2 <= len(memes) <= 3, f"{len(memes)} memes: " + ", ".join(f"{x['archivo']} {x['t_on']:g}-{x['t_off']:g} s" for x in memes), grave=not any("Falta" in p_["msg"] for p_ in montaje.get("problemas", [])))
            tx = montaje.get("ass", {}).get("textos", [])
            largo_t = [t_["escena"] for t_ in tx if t_["fin"] > t_["escena_fin"] + 0.01]
            c("La superposición no dura más que su escena", not largo_t, f"{len(tx)} textos principales" + (f"; se pasan: {largo_t}" if largo_t else ""))
            c("Texto principal arriba y subtítulos abajo (nada centrado)", montaje.get("y_texto_principal", 9999) < 0.3 * V["alto"] and montaje.get("y_subtitulos", 0) >= 0.6 * V["alto"],
              f"texto principal desde y={montaje.get('y_texto_principal')}, subtítulos centrados en y={montaje.get('y_subtitulos')} (intro y={montaje.get('y_subtitulos_intro')})")
            ass_f = Path(trabajo) / "montaje" / "subtitulos.ass"
            estilos = [ln for ln in ass_f.read_text(encoding="utf-8").splitlines() if ln.startswith("Style:")] if ass_f.exists() else []
            cajas = [ln.split(",")[0] for ln in estilos if ln.split(",")[15] != "1"]
            c("Ningún subtítulo con caja de fondo", bool(estilos) and not cajas, f"{len(estilos)} estilos, todos con solo borde negro (fuente {montaje.get('fuente')})" if not cajas else f"con caja: {cajas}")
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
