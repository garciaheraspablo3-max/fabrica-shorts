"""Revisa cada tramo de entrada/ del plan: busca pantallas de pausa/menú (y las evita) y localiza la planta para centrar los zooms.

Uso:  python pipeline/clips.py --canal pvz --trabajo trabajo [--local DIR]
Necesita trabajo/plan.json, voz.json y recursos.json. Escribe trabajo/clips.json.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline import camara, pausas
from pipeline.comun import canal as cfg_canal
from pipeline.comun import cargar_ajustes, guardar_json, leer_json, log
from pipeline.editor import calcular_tiempos
from pipeline.inspeccion import area_util, inspeccionar


def revisar(plan: dict, voz: dict | None, rutas: dict, canal: str, fuente, trabajo: Path) -> dict:
    aj = cargar_ajustes()
    c = cfg_canal(canal)
    tiempos = calcular_tiempos(plan, voz, aj)
    # plantilla de la planta del tema (recortes/<tema>.png), para centrar los zooms
    plantillas = None
    tema = (plan.get("tema") or "").strip()
    nombre_pl = f"{tema}.png" if tema else None
    ruta_pl = None
    if nombre_pl:
        carpeta = f"{c['carpeta']}/recursos/{c['recursos']['recortes']}" if "recortes" in c["recursos"] else None
        if carpeta:
            ruta_pl = fuente.descargar(carpeta, nombre_pl, Path(trabajo) / "recursos")
    if ruta_pl:
        from pipeline import buscar_planta, planta
        tpl, msk = buscar_planta.cargar_plantilla(Path(ruta_pl))
        plantillas = planta.preparar_plantillas(tpl, msk)
        log(f"Plantilla de planta para centrar zooms: {nombre_pl}")
    else:
        log("Sin plantilla de planta (recortes/<TEMA>.png): los zooms se centran en el encuadre.")

    out = {"escenas": {}, "pausas": [], "errores": [], "plantilla": nombre_pl if ruta_pl else None}
    segmentos = None
    for e, t in zip(plan["escenas"], tiempos):
        clip = e.get("clip")
        ruta = rutas.get(clip["archivo"]) if clip else None
        if not ruta:
            continue
        ruta = Path(ruta)
        segmentos = None
        factor = 0.5 if e.get("movimiento") == "lenta" else 1.0
        largo = round((t["dur"] + t["cola"]) * factor + 0.3, 2)
        ini = clip["inicio"]
        dur_video = inspeccionar(ruta)["duracion"]
        fin = min(ini + largo, dur_video)
        mal = pausas.revisar_tramo(ruta, ini, fin)
        reg = {"escena": e["nombre"], "clip": clip["archivo"], "original": [ini, round(fin, 2)], "detectadas": [{"t": m["t"], "texto": m["texto"]} for m in mal],
               "nuevo": None, "estado": "sin pausa"}
        if mal:
            log(f"  PAUSA en {e['nombre']} ({clip['archivo']}) en t={[m['t'] for m in mal][:5]}; buscando otro tramo del mismo vídeo…")
            alt = pausas.buscar_alternativa(ruta, largo, ini, plantillas, None if plantillas is None else area_util(ruta, ini))
            if alt:
                ini, fin = alt["inicio"], alt["fin"]
                reg.update(nuevo=[ini, fin], estado=f"pausa detectada en t={[m['t'] for m in mal][:6]}; tramo cambiado a {ini:.0f}-{fin:.0f} s"
                           + ("" if alt.get("planta_visible", True) else " (sin comprobar que se vea la planta)"))
            else:
                segs = pausas.segmentos_limpios(ruta)
                if sum(b - a for a, b in segs) >= 3.0:   # no cabe una ventana entera: se usan los trozos limpios y se reparten entre los planos
                    segmentos = segs
                    ini = min(segs, key=lambda s_: abs(s_[0] - ini))[0]
                    reg.update(nuevo=[ini, ini], estado=f"pausa/menú detectado (t={[m['t'] for m in mal][:6]}, texto {mal[0]['texto']!r}); "
                               f"se descarta y se usan solo los trozos limpios {segs}")
                else:
                    reg["estado"] = (f"pausa detectada (t={[m['t'] for m in mal][:6]}, texto leído {mal[0]['texto']!r}) y NO se encontró material limpio "
                                     f"suficiente en el vídeo ({dur_video:.1f} s)")
                    out["errores"].append(f"Escena {e['nombre']}: el tramo de {clip['archivo']} tiene pantalla de pausa y no se encontró material limpio.")
        out["pausas"].append(reg)
        area = area_util(ruta, ini)
        pos = None
        if clip.get("foco"):     # el guion dice dónde mirar (p. ej. un zombi que no es la planta del tema)
            pos = {"x": clip["foco"]["x"], "y": clip["foco"]["y"], "puntuacion": "foco del guion", "t": ini}
        elif plantillas is not None:
            from pipeline import planta
            pos = planta.localizar(ruta, ini, min(largo, dur_video - ini), plantillas, area)
        out["escenas"][str(e["indice"])] = {"archivo": clip["archivo"], "inicio": ini, "area": list(area), "planta": pos, "segmentos": segmentos}
        c2 = e.get("clip2")
        if c2 and rutas.get(c2["archivo"]):      # mitad derecha de la pantalla partida: misma revisión de pausas
            r2 = Path(rutas[c2["archivo"]])
            fin2 = min(c2["inicio"] + largo, inspeccionar(r2)["duracion"])
            mal2 = pausas.revisar_tramo(r2, c2["inicio"], fin2)
            out["pausas"].append({"escena": e["nombre"] + " (mitad derecha)", "clip": c2["archivo"], "original": [c2["inicio"], round(fin2, 2)], "detectadas": [],
                                  "nuevo": None, "estado": "sin pausa" if not mal2 else f"pausa detectada en t={[m['t'] for m in mal2][:6]} y NO se encontró otro tramo"})
            if mal2:
                out["errores"].append(f"Escena {e['nombre']}: la mitad derecha ({c2['archivo']}) tiene pantalla de pausa.")
            out["escenas"][str(e["indice"])]["segundo"] = {"inicio": c2["inicio"], "area": list(area_util(r2, c2["inicio"])), "planta": c2.get("foco")}
        log(f"  {e['nombre']}: {clip['archivo']} {ini:.1f}s · {reg['estado']} · área {list(area)} · planta {pos}")
    guardar_json(out, Path(trabajo) / "clips.json")
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--canal", required=True)
    p.add_argument("--trabajo", default="trabajo")
    p.add_argument("--local")
    a = p.parse_args(argv)
    from pipeline.drive import abrir_fuente
    t = Path(a.trabajo)
    voz = leer_json(t / "voz.json") if (t / "voz.json").exists() else None
    revisar(leer_json(t / "plan.json"), voz, leer_json(t / "recursos.json")["rutas"], a.canal, abrir_fuente(a.local), t)


if __name__ == "__main__":
    main()
