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
    r_ = ejecutar(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", video], check=False)
    try:
        dv = int((r_.stdout or "0").strip().split(",")[0]) / v["fps"]
    except ValueError:
        dv = 0.0
    c("La pista de vídeo dura lo mismo que el audio (sin congelarse ni cortarse)", abs(dv - info["duracion"]) <= 0.25, f"vídeo {dv:.2f} s, total {info['duracion']:.2f} s")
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
                # una pausa de verdad dura; una lectura suelta del OCR (texto y gráficos encima del juego) se confirma con los fotogramas de al lado
                dudosos = [m for m in en_final if not any(x["pausa"] for d in (-0.12, 0.12) for x in pausas.muestrear(video, m["t"] + d, m["t"] + d + 0.05, 0.05)[:1])]
                en_final = [m for m in en_final if m not in dudosos]
                if dudosos:
                    c("Lecturas sueltas del OCR parecidas a una pausa (mirar a ojo)", False, "; ".join(f"t={m['t']}: «{m['texto']}»" for m in dudosos), grave=False)
            except Exception as ex:   # sin tesseract no se puede, y se dice
                en_final = None
                c("OCR del vídeo final sin 'GAME PAUSED'", False, f"no se pudo ejecutar el OCR: {str(ex)[:100]}", grave=False)
            if en_final is not None:
                c("OCR del vídeo final sin 'GAME PAUSED'", not en_final, f"{len(en_final)} fotogramas con pausa" + (f" en t={[m['t'] for m in en_final][:6]}; texto leído: {[m['texto'] for m in en_final][:3]}" if en_final else " (revisado cada 0,5 s)"))
            pc_max = R["primer_corte_s"]
            c(f"Primer corte a los {pc_max:g} s como mucho (antes si la voz del GANCHO es corta, para que se vea DATO 1)",
              len(pl) > 1 and pl[1]["t0"] <= pc_max + 0.06, f"primer corte en {pl[1]['t0'] if len(pl) > 1 else None} s")
            c(f"Solo {R['cortes_total']} cortes en todo el Short", len(pl) - 1 == R["cortes_total"], f"{len(pl) - 1} cortes en t=" + ", ".join(f"{p['t0']:g}" for p in pl[1:]) + " s", grave=False)
            zs_ = [(p["indice"], z) for p in pl for z in p["zooms"]]
            malos = [p["indice"] for p in pl for z in p["zooms"] if not z.get("sin_vuelta") or z["fin"] < p["dur"] - 0.15 or z["fin"] - z["inicio"] < 1.5]
            nz_max = 2 + int(aj["ritmo"].get("zooms_extra", 0)) + int(bool(aj["ritmo"].get("zoom_ultimo_plano"))) if "ritmo" in aj else 2
            c(f"Entre 2 y {nz_max} zooms en todo el Short, lentos, que duran todo el clip y no vuelven atrás", 2 <= len(zs_) <= nz_max and not malos and not any(p["movimiento"].startswith("zoom") for p in pl),
              f"{len(zs_)} zooms: " + "; ".join(f"plano {i} de {z['inicio']:g} a {z['fin']:g} s hasta x{z['escala']:g}" for i, z in zs_))
            rep_m = [p["indice"] for i, p in enumerate(pl[1:], 1) if p["movimiento"] == pl[i - 1]["movimiento"] and not p["zooms"] and not pl[i - 1]["zooms"]]   # un zoom ya es un movimiento distinto
            c("Cada plano con movimiento distinto del anterior", not rep_m, f"repetidos en planos {rep_m}" if rep_m else f"{len(pl)} planos sin repetir seguidos")
            rep_e = [p["indice"] for i, p in enumerate(pl[1:], 1) if p["encuadre"] == pl[i - 1]["encuadre"]]
            c("Encuadres alternados (nunca el mismo en planos seguidos)", not rep_e, f"repetidos en planos {rep_e}" if rep_e else "general / acercamiento / lateral alternados")
            trs = [p["transicion_entrada"] for p in pl[1:] if p["transicion_entrada"]]
            c("Solo 7 transiciones distintas en todo el Short", len(set(trs)) <= 7, f"{len(set(trs))} distintas ({', '.join(sorted(set(trs)))}) en {len(trs)} cortes con transición")
            rep_t = [p["indice"] for i, p in enumerate(pl[1:], 1) if p["transicion_entrada"] and any(q["transicion_entrada"] == p["transicion_entrada"] for q in pl[max(0, i - 6):i])]
            if R.get("transicion_repetida_ok"):     # el estilo pide la misma transición entre escenas (p. ej. pasar página)
                rep_t = []
            c("Ninguna transición se repite de forma que se note (mínimo 6 cortes entre iguales)", not rep_t, f"repetidas demasiado pronto en planos {rep_t}" if rep_t else ("se repite a propósito entre escenas (lo pide el estilo)" if R.get("transicion_repetida_ok") else "ninguna repite en menos de 6 cortes"))
            ev_z = [(p["t0"] + z["inicio"], z.get("tipo", "zoom")) for p in pl for z in p["zooms"]]
            ev_s = [(p["t0"] + sl["inicio"], sl["tipo"]) for p in pl for sl in p["slides"]]
            c("Desplazamientos de cámara en vez de cortes", len(ev_s) >= 0.12 * info["duracion"] and sum(1 for _, t_ in ev_s if t_ == "desliza-izq") >= 0.07 * info["duracion"],
              f"{len(ev_z)} zooms y {len(ev_s)} desplazamientos ({sum(1 for p in pl for sl in p['slides'] if sl.get('dur', 0.5) > 1.0)} lentos; {sum(1 for _, t_ in ev_s if t_ == 'desliza-izq')} a la izquierda, {sum(1 for _, t_ in ev_s if t_ == 'desliza-der')} a la derecha)")
            sn = [x["inicio"] for x in montaje.get("sonidos", [])]
            sin_sfx = [p["indice"] for p in pl[1:] if not any(abs(t - p["t0"]) <= 0.35 for t in sn)]
            c("Un sonido en cada corte, en su instante", not sin_sfx, f"{len(pl) - 1} cortes" + (f"; sin sonido en planos {sin_sfx}" if sin_sfx else " con sonido a ±0,35 s"), grave=False)
            juntos = [(a_, b_) for a_, b_ in zip(sn, sn[1:]) if b_ - a_ < R["separacion_sonidos_s"] - 0.01]
            meme_t = {x["inicio"] for x in montaje.get("sonidos", []) if x.get("meme")}
            juntos = [(a_, b_) for a_, b_ in juntos if a_ not in meme_t and b_ not in meme_t and not any(abs(a_ - m_) < 0.03 or abs(b_ - m_) < 0.03 for m_ in meme_t)]
            c(f"Ningún par de sonidos a menos de {R['separacion_sonidos_s']:g} s (salvo el de un meme)", not juntos, f"{len(sn)} sonidos; separación mínima {min((b_ - a_ for a_, b_ in zip(sn, sn[1:])), default=0):.2f} s" + (f"; juntos: {juntos[:4]}" if juntos else ""), grave=False)
            c("Cada sonido alineado por su golpe (escuchado), no por el inicio del archivo", all(x.get("golpe_en_archivo") is not None for x in montaje.get("sonidos", [])), "golpe medido en " + str(len(montaje.get("sonidos", []))) + " efectos")
            puntos = sorted([0.0, info["duracion"]] + sn)
            hueco = max(b - a_ for a_, b in zip(puntos, puntos[1:]))
            if R["hueco_sonido_max_s"] < 50:
              c(f"Nunca más de {R['hueco_sonido_max_s']:g} s sin sonido", hueco <= R["hueco_sonido_max_s"] + 0.05, f"hueco máximo {hueco:.2f} s entre {len(sn)} efectos")
            zs = [(p["t0"] + z["inicio"]) for p in pl for z in p["zooms"] if z.get("tipo") == "golpe"]
            c("Sonido en cada golpe de zoom (a ±0,7 s: otro efecto ya lo cubre si estaba más cerca)", all(any(abs(t - z) <= 0.7 for t in sn) for z in zs), f"{len(zs)} golpes de zoom")
            capas = montaje.get("capas", [])
            ent = [x for x in capas if x["tipo"] == "intro-recorte"]
            duelo_ = [x for x in capas if x["tipo"].startswith("duelo-") or (x["tipo"] == "grafico" and x.get("anim") == "pop" and not x.get("mudo"))]
            if duelo_:
                c("Gráficos del estilo (opciones, contadores, podios...): cada uno entra con pop y su sonido", all(any(abs(t - x["t_on"]) <= 0.35 for t in sn) for x in duelo_),
                  f"{len(duelo_)} tarjetas/insignias: " + ", ".join(f"{x['archivo']} {x['t_on']:g} s" for x in duelo_), grave=False)
            else:
              c("La planta entra una sola vez, con pop y su sonido, y no vuelve a aparecer", len(ent) == 1 and not [x for x in capas if x["tipo"] == "recorte"] and all(any(abs(t - x["t_on"]) <= 0.35 for t in sn) for x in ent),
                f"entrada a {ent[0]['t_on'] if ent else None} s; sin recortes de la planta durante el vídeo", grave=not any("Falta" in p_["msg"] for p_ in montaje.get("problemas", [])))
            memes = [x for x in capas if x["tipo"] == "meme"]
            falta_f = any("Falta" in p_["msg"] for p_ in montaje.get("problemas", []))
            c("2 o 3 memes por Short", 2 <= len(memes) <= 3, f"{len(memes)} memes: " + ", ".join(f"{x['archivo']} {x['t_on']:g}-{x['t_off']:g} s" for x in memes), grave=not falta_f)
            malpos = [x["archivo"] for x in memes if x.get("desde_centro_pantalla") != [0, -550]]
            c("Memes en x=0, y=-550 desde el centro de la pantalla", not malpos, "; ".join(f"{x['archivo']}: centro {x['centro']} (0, -550), tamaño {x['tam']}" for x in memes) if not malpos else f"fuera de sitio: {malpos}")
            sm = {x["meme"]: x for x in montaje.get("sonidos", []) if x.get("meme")}
            sin_s = [x["archivo"] for x in memes if x["archivo"] not in sm or abs(sm[x["archivo"]]["inicio"] - x["t_on"]) > 0.02]
            c("Cada meme dispara su sonido en el mismo instante", not sin_s, "; ".join(f"{k} → {v['nombre']} a {v['inicio']:g} s" for k, v in sm.items()) if not sin_s else f"sin sonido exacto: {sin_s}", grave=not falta_f)
            tx = montaje.get("ass", {}).get("textos", [])
            c("Sin texto principal (nada encima del logo)", not tx and montaje.get("texto_principal") is False, "no se dibuja ningún TEXTO arriba; el único texto fuera de los subtítulos es el título del almanaque en la intro")
            y_libre = bool(aj.get("subtitulos", {}).get("y_libre"))   # el estilo del Short pide otra altura (p. ej. pequeños abajo)
            c("Subtítulos a mitad de pantalla cuando empiezan los clips (la intro, debajo de la planta)" if not y_libre else "Subtítulos a la altura que pide el estilo del Short",
              (y_libre or 0.4 * V["alto"] <= montaje.get("y_subtitulos", 0) <= 0.6 * V["alto"]) and montaje.get("y_subtitulos_intro", 0) >= 0.6 * V["alto"],
              f"subtítulos centrados en y={montaje.get('y_subtitulos')} (intro y={montaje.get('y_subtitulos_intro')}); título del almanaque en y={montaje.get('y_titulo_almanaque')}, debajo de la tarjeta")
            ass_f = Path(trabajo) / "montaje" / "subtitulos.ass"
            estilos = [ln for ln in ass_f.read_text(encoding="utf-8").splitlines() if ln.startswith("Style:")] if ass_f.exists() else []
            cajas = [ln.split(",")[0] for ln in estilos if ln.split(",")[15] != "1"]
            if aj["subtitulos"].get("caja_escena"):   # el estilo del Short pide recuadro de color detrás del subtítulo
                n_c = ass_f.read_text(encoding="utf-8").count(",Caja,") if ass_f.exists() else 0
                c("Subtítulos con recuadro de color por escena (lo pide el estilo)", n_c > 0, f"{n_c} recuadros")
            else:
              c("Ningún subtítulo con caja de fondo", bool(estilos) and not cajas, f"{len(estilos)} estilos, todos con solo borde negro (fuente {montaje.get('fuente')})" if not cajas else f"con caja: {cajas}")
            sin_hora = [x for x in montaje.get("sonidos", []) if x.get("inicio") is None]
            c("Cada sonido tiene su hora exacta", not sin_hora, f"{len(montaje.get('sonidos', []))} sonidos con hora")
            mz = montaje.get("mezcla", {})
            c("La música de fondo está en la mezcla, desde el segundo 0 hasta el final", bool(montaje.get("musica")), "sí (volumen " + str(aj["audio"]["volumen_musica"]) + ")" if montaje.get("musica") else "no se encontró la música", grave=False)
            if mz.get("voz_max_db") is not None and mz.get("fx_max_db") is not None:
                c("Los efectos no tapan la voz", mz["fx_max_db"] <= mz["voz_max_db"] + 0.5, f"pico efectos {mz['fx_max_db']} dB, pico voz {mz['voz_max_db']} dB", grave=False)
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
