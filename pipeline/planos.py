"""Ritmo del Short: planos (cortes), capas (intro, recorte de planta, memes) y efectos automáticos con su hora exacta.

Todo en segundos del vídeo final. Reglas (pedidas para el canal):
- Plano largo de 0 a 8 s (paneo lento) y después un corte cada 1-2 s.
- En cada plano un movimiento de cámara y un encuadre distintos del plano anterior; máximo 2 golpes de zoom.
- Una transición distinta en cada corte (30 disponibles).
- Un efecto de sonido en cada corte, en los golpes de zoom, en la entrada de la planta y de los memes; nunca más de 2,5 s sin sonido.
- Los cortes se ajustan (±0,3 s) a los golpes fuertes de audio de un Short de referencia.
"""
from __future__ import annotations

import json
from pathlib import Path

from pipeline import camara
from pipeline.comun import RAIZ

MOV_CON_TRANSICION = ["zoom-salida", "quieta", "paneo", "zoom-entrada"]
MOV_CORTE_SECO = ["zoom-lento", "desliza-der", "zoom-lento", "desliza-izq"]   # sin transición: zoom lento o desplazamiento rápido
DURACION_CORTE_SECO = 0.034        # un solo fotograma: corte directo


def _trocear(L: float, lo: float, hi: float) -> list[float]:
    """Reparte L segundos en planos de lo..hi s, alternando largos y cortos."""
    if L <= 0.05:
        return []
    if L < lo + 0.05:
        return [round(L, 3)]
    n = max(1, round(L / ((lo + hi) / 2)))
    while L / n > hi:
        n += 1
    while n > 1 and L / n < lo:
        n -= 1
    media = L / n
    out = [media * (1 + 0.22 * (-1) ** i) for i in range(n)]
    k = L / sum(out)
    out = [round(x * k, 3) for x in out]
    out[-1] = round(L - sum(out[:-1]), 3)
    return out


def _onsets(aj: dict) -> list[float]:
    ruta = RAIZ / aj["ritmo"]["referencia_onsets"]
    if not ruta.exists():
        return []
    d = json.loads(ruta.read_text(encoding="utf-8"))
    base, dur = d["onsets"], d["duracion"]
    return [round(t + k * dur, 3) for k in range(3) for t in base]   # se repite si el Short es más largo que la referencia


def construir_planos(plan: dict, tiempos: list[dict], aj: dict) -> list[dict]:
    r = aj["ritmo"]
    onsets = _onsets(aj)
    bordes: list[tuple[float, float, dict, dict]] = []   # (t0, dur, escena, tiempo)
    for e, t in zip(plan["escenas"], tiempos):
        ini, fin = t["t0"], t["t0"] + t["dur"]
        if e["indice"] == 0:
            primero = min(r["primer_corte_s"], t["dur"])
            bordes.append((ini, primero, e, t))
            ini += primero
        if fin - ini < 0.05:
            continue
        sub = _trocear(fin - ini, r["corte_min_s"], r["corte_max_s"])
        # cortes internos: se ajustan al golpe de audio más cercano si cabe en 1-2 s
        marcas, acc = [], ini
        for d in sub[:-1]:
            acc += d
            marcas.append(acc)
        ajust, previo = [], ini
        for i, m in enumerate(marcas):
            cand = [o for o in onsets if abs(o - m) <= r["tolerancia_onset_s"]]
            nuevo = min(cand, key=lambda o: abs(o - m)) if cand else m
            sig = marcas[i + 1] if i + 1 < len(marcas) else fin
            if not (r["corte_min_s"] <= nuevo - previo <= r["corte_max_s"] and r["corte_min_s"] <= sig - nuevo <= r["corte_max_s"] + 0.25):
                nuevo = m
            ajust.append((round(nuevo, 3), nuevo != m))
            previo = nuevo
        pts = [ini] + [a for a, _ in ajust] + [fin]
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            bordes.append((a, round(b - a, 3), e, t))
    planos = []
    for i, (t0, dur, e, t) in enumerate(bordes):
        planos.append({"indice": i, "escena": e["nombre"], "escena_indice": e["indice"], "t0": round(t0, 3), "dur": round(dur, 3),
                       "t0_escena": t["t0"], "largo": i == 0})
    # --- movimientos / encuadres / transiciones sin repetir
    golpes_en = set(r["golpes_en_planos"][: camara.MAX_GOLPES])
    prev_m, prev_e = None, None
    k_m = {"t": 0, "s": 0}
    n_corte = 0
    orden_t = list(r["transiciones"])               # solo 7 en todo el Short
    k_t = 0
    for p in planos:
        if p["indice"] == 0:
            tr, seco = None, False
        else:
            n_corte += 1
            seco = n_corte % r["corte_seco_cada"] == 0
            tr = None if seco else orden_t[k_t % len(orden_t)]
            k_t += 0 if seco else 1
        if p["largo"]:
            mov = r["plano_largo_movimiento"]
        elif p["indice"] in golpes_en and p["dur"] >= 1.0 and not seco:
            mov = "golpe"
        else:
            lista, clave = (MOV_CORTE_SECO, "s") if seco else (MOV_CON_TRANSICION, "t")
            mov = lista[k_m[clave] % len(lista)]
            k_m[clave] += 1
            while mov == prev_m:
                mov = lista[k_m[clave] % len(lista)]
                k_m[clave] += 1
        enc = camara.ENCUADRES[len([q for q in planos if "encuadre" in q]) % 3]
        k = 0
        while enc == prev_e:
            k += 1
            enc = camara.ENCUADRES[(len([q for q in planos if "encuadre" in q]) + k) % 3]
        zooms = []
        if mov == "golpe":
            zooms = [{"inicio": 0.12, "fin": min(0.55, p["dur"] - 0.3), "escala": 1.2, "centro": {"tipo": "planta"}, "rapido": True, "implicito": True}]
        p.update(movimiento=mov, encuadre=enc, transicion=tr, corte_seco=seco, zooms=zooms)
        prev_m, prev_e = mov, enc
    return planos


def construir_capas(plan: dict, tiempos: list[dict], rutas: dict, aj: dict, total: float) -> list[dict]:
    """Imágenes superpuestas con hora exacta: intro, recorte de planta (máx. 3 s) y memes (2 por Short)."""
    capas = []
    it, rp, me = aj["intro"], aj["recorte_planta"], aj["memes"]
    esc = plan["escenas"]
    recorte = next((e["recorte"] for e in esc if e.get("recorte")), None) or plan.get("intro_recorte")
    almanaque = next((e["almanaque"] for e in esc if e.get("almanaque")), None) or plan.get("intro_almanaque")
    capas.append({"tipo": "intro-campo", "archivo": str(RAIZ / it["fondo"]), "t_on": 0.0, "t_off": it["duracion_s"]})
    if almanaque:
        capas.append({"tipo": "intro-almanaque", "archivo": almanaque, "t_on": 0.0, "t_off": it["almanaque_hasta_s"]})
    if recorte:
        capas.append({"tipo": "intro-recorte", "archivo": recorte, "t_on": it["recorte_desde_s"], "t_off": it["duracion_s"]})
    lado = 1
    for e, t in zip(esc, tiempos):
        fin_escena = t["t0"] + t["dur"]
        for campo in ("recorte", "almanaque"):
            if e.get(campo):
                ini = t["t0"] + 0.5
                if ini < it["duracion_s"]:
                    continue   # en la intro la planta ya entra con su propio pop (1,5 s): no se duplica
                capas.append({"tipo": "recorte", "archivo": e[campo], "t_on": round(ini, 3), "t_off": round(min(ini + rp["duracion_max_s"], fin_escena - 0.05), 3),
                              "lado": lado, "escena": e["nombre"]})
                lado = -lado
    memes = [(e["meme"], e["nombre"]) for e in esc if e.get("meme")]
    for nombre in me["extra"][: me["cuantos_extra"]]:
        memes.append((nombre, None))
    for (nombre, de_escena), frac in zip(memes, me["momentos"]):
        ini = round(frac * total, 2)
        fin = round(min(ini + me["duracion_s"], total - 0.1), 2)
        # cae dentro de la escena indicada por el guion si es posible
        if de_escena:
            t = next(t for e, t in zip(esc, tiempos) if e["nombre"] == de_escena)
            if not (t["t0"] <= ini < t["t0"] + t["dur"] - 1.0):
                ini = round(t["t0"] + 1.0, 2)
                fin = round(min(ini + me["duracion_s"], t["t0"] + t["dur"] - 0.05), 2)
        capas.append({"tipo": "meme", "archivo": nombre, "t_on": ini, "t_off": fin, "escena": de_escena or "extra", "extra": de_escena is None})
    previo = None
    for c in sorted((c for c in capas if c["tipo"] == "meme"), key=lambda c: c["t_on"]):   # dos memes nunca a la vez
        if previo and c["t_on"] < previo["t_off"] + 0.4:
            dur = c["t_off"] - c["t_on"]
            c["t_on"] = round(previo["t_off"] + 0.4, 2)
            c["t_off"] = round(min(c["t_on"] + dur, total - 0.1), 2)
        previo = c
    return capas


def sfx_automaticos(planos: list[dict], capas: list[dict], aj: dict, total: float) -> list[dict]:
    """Efectos con hora exacta: cada corte, cada golpe de zoom, la intro, la entrada de planta y de memes."""
    a = aj["audio"]
    ev = []
    nt = npop = 0

    def trans():
        nonlocal nt
        f = a["transiciones"][nt % len(a["transiciones"])]
        nt += 1
        return f

    ev.append({"archivo": trans(), "t": 0.0, "motivo": "aparece el almanaque (inicio de la intro)", "escena": "INTRO"})
    for c in capas:
        if c["tipo"] == "intro-recorte":
            ev.append({"archivo": a["recorte_ficha"][0], "t": c["t_on"], "motivo": "el recorte de la planta entra con un pop (intro)", "escena": "INTRO"})
        if c["tipo"] == "intro-campo":
            ev.append({"archivo": trans(), "t": round(c["t_off"] - 0.05, 3), "motivo": "fin de la intro: aparece el gameplay", "escena": "INTRO"})
        if c["tipo"] == "recorte":
            npop += 1
            ev.append({"archivo": a["recorte_ficha"][npop % len(a["recorte_ficha"])], "t": c["t_on"], "motivo": f"entrada con pop de {c['archivo']}", "escena": c["escena"]})
    for p in planos:
        if p["indice"] > 0:
            nombre = p["transicion"] or "corte directo"
            ev.append({"archivo": trans(), "t": round(p["t0"] - 0.05, 3), "motivo": f"corte a plano {p['indice']} ({nombre}), justo en el instante del corte", "escena": p["escena"]})
        for z in p["zooms"]:
            ev.append({"archivo": a["zoom"][0], "t": round(p["t0"] + z["inicio"], 3), "motivo": f"golpe de zoom del plano {p['indice']}", "escena": p["escena"]})
    return ev


def rellenar_huecos(horas: list[float], aj: dict, total: float) -> list[dict]:
    """Si pasan más de hueco_sonido_max_s sin ningún sonido, añade uno de relleno en mitad del hueco."""
    mx = aj["ritmo"]["hueco_sonido_max_s"]
    rell, i = [], 0
    pts = sorted(set(horas) | {0.0, total})
    cambio = True
    while cambio:
        cambio = False
        pts = sorted(pts)
        for a, b in zip(pts, pts[1:]):
            if b - a > mx:
                n = int((b - a) // mx)
                for j in range(1, n + 1):
                    t = round(a + (b - a) * j / (n + 1), 3)
                    rell.append({"archivo": aj["audio"]["relleno"][i % len(aj["audio"]["relleno"])], "t": t,
                                 "motivo": f"relleno: habría {b - a:.1f} s sin ningún sonido", "escena": "—"})
                    i += 1
                    pts.append(t)
                cambio = True
                break
    return rell
