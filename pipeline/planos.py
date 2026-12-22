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


def _norm(s: str) -> str:
    import unicodedata
    s = unicodedata.normalize("NFD", str(s).lower())
    return "".join(ch for ch in s if ch.isalnum() and not unicodedata.combining(ch))


def t_escalado(t_guion: float | None, tiempo: dict, palabra: str | None = None) -> float:
    """Hora t= del guion dentro de su escena, llevada a la duración real de la escena (voz del usuario).
    Con palabra= (y la voz con tiempos por palabra) es el instante exacto en que la voz empieza a decir esa palabra."""
    if palabra:
        objetivo = _norm(palabra)
        for w in tiempo.get("palabras") or []:
            if _norm(w["texto"]) == objetivo:
                return round(w["inicio"], 3)
        for w in tiempo.get("palabras") or []:
            if _norm(w["texto"]).startswith(objetivo):
                return round(w["inicio"], 3)
    if t_guion is None:
        return 0.5
    f = tiempo.get("fijo_s")
    if f is not None:
        if t_guion <= f:
            return t_guion
        return f + (t_guion - f) * (tiempo["dur"] - f) / max(tiempo["planificada"] - f, 0.1)
    return t_guion * tiempo.get("escala_t", 1.0)

MOV_CON_TRANSICION = ["paneo-izq", "quieta", "paneo", "quieta"]   # sin zooms de base: los zooms son solo los 2 lentos de cada Short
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


def primer_corte(tiempos: list[dict], aj: dict) -> float:
    """El plano largo inicial dura primer_corte_s, salvo que así se tragara entera la escena DATO 1 (voces rápidas o Shorts cortos):
    entonces se corta antes, para que DATO 1 tenga al menos ~1,8 s de su propio clip (y nunca antes de intro + 1,6 s)."""
    pc = float(aj["ritmo"]["primer_corte_s"])
    ie = aj["ritmo"].get("primer_corte_escena")
    if ie and len(tiempos) > int(ie):    # el primer corte justo cuando empieza esa escena (p. ej. el puesto 3 de un ranking)
        return round(float(tiempos[int(ie)]["t0"]), 3)
    if len(tiempos) > 2:
        intro = float(aj.get("intro", {}).get("duracion_s", 3.0))
        pc = min(pc, max(intro + 1.6, tiempos[2]["t0"] - 1.8))
    return round(pc, 3)


def construir_planos(plan: dict, tiempos: list[dict], aj: dict) -> list[dict]:
    """Solo 'cortes_total' cortes: los de cambio de escena y, hasta llegar a 7, la mitad de los planos más largos.
    Dentro de cada plano hay eventos de cámara (zoom, golpe de zoom, desplazamiento a izquierda/derecha)."""
    n_z = n_s = 0
    r = aj["ritmo"]
    onsets = _onsets(aj)
    fin_total = tiempos[-1]["t0"] + tiempos[-1]["dur"]
    pc = primer_corte(tiempos, aj)
    cortes = [pc] + [t["t0"] for t in tiempos[1:] if t["t0"] > pc + 0.5]
    cortes = sorted(set(round(c, 3) for c in cortes))
    while len(cortes) < r["cortes_total"]:      # parte por la mitad el plano más largo (nunca el plano largo inicial)
        pts = [0.0] + cortes + [fin_total]
        sin_partir = set(r.get("no_partir") or []) | {e["nombre"] for e in plan["escenas"] if e.get("clip2")}
        def _escena_en(x):
            return next((e["nombre"] for e, t in zip(plan["escenas"], tiempos) if t["t0"] - 1e-6 <= x < t["t0"] + t["dur"] - 1e-6), None)
        posibles = [k for k in range(1, len(pts) - 1) if _escena_en(pts[k]) not in sin_partir]
        if len(pts) > 2 and not posibles:
            break
        i = max(posibles, key=lambda k: pts[k + 1] - pts[k]) if len(pts) > 2 else 0
        mid = (pts[i] + pts[i + 1]) / 2
        cand = [o for o in onsets if abs(o - mid) <= r["tolerancia_onset_s"]]
        cortes.append(round(min(cand, key=lambda o: abs(o - mid)) if cand else mid, 3))
        cortes.sort()
    cortes = cortes[: max(r["cortes_total"], len(cortes))]
    pts = [0.0] + cortes + [round(fin_total, 3)]
    planos = []
    for i, (a_, b_) in enumerate(zip(pts, pts[1:])):
        e = next(e for e, t in zip(plan["escenas"], tiempos) if t["t0"] - 1e-6 <= a_ < t["t0"] + t["dur"] - 1e-6)
        t = next(t for t in tiempos if t["indice"] == e["indice"])
        planos.append({"indice": i, "escena": e["nombre"], "escena_indice": e["indice"], "t0": round(a_, 3), "dur": round(b_ - a_, 3),
                       "t0_escena": t["t0"], "largo": i == 0})
    # --- movimiento base / encuadre / transición: sin repetir; una transición distinta en cada corte (las 7)
    partidas = {p["indice"] for p in planos if next(e for e in plan["escenas"] if e["indice"] == p["escena_indice"]).get("clip2")}   # pantalla partida: cámara quieta
    prev_m, prev_e, k_m = None, None, 0
    orden_t = list(r["transiciones"])
    ciclo, k_ev, golpes = list(r["eventos_ciclo"]), 0, 0
    for p in planos:
        p["transicion"] = None if p["indice"] == 0 else orden_t[(p["indice"] - 1) % len(orden_t)]
        t_esc = r.get("transicion_escena") or {}
        if p["indice"] > 0 and p["escena"] in t_esc and abs(p["t0"] - p["t0_escena"]) < 0.01:   # cada escena entra con su transición
            p["transicion"] = t_esc[p["escena"]]
        p["corte_seco"] = False
        if p["largo"]:
            mov = r["plano_largo_movimiento"]
        else:
            mov = MOV_CON_TRANSICION[k_m % len(MOV_CON_TRANSICION)]
            k_m += 1
            while mov == prev_m:
                mov = MOV_CON_TRANSICION[k_m % len(MOV_CON_TRANSICION)]
                k_m += 1
        enc = camara.ENCUADRES[p["indice"] % 3]
        if enc == prev_e:
            enc = camara.ENCUADRES[(p["indice"] + 1) % 3]
        fijo = (next(e for e in plan["escenas"] if e["indice"] == p["escena_indice"]).get("clip") or {}).get("encuadre")
        if fijo and fijo != prev_e:     # encuadre elegido a mano en tramos/ (nunca dos iguales seguidos)
            enc = fijo
        # eventos de cámara dentro del plano: solo 2 zooms en todo el Short (lentos, duran todo el clip y no vuelven atrás);
        # el resto son desplazamientos laterales (uno de cada dos, lento y largo)
        zooms, slides = [], []
        i_z2 = min(r.get("plano_zoom_2", 4), len(planos) - 1)
        if planos[i_z2]["dur"] < 2.5 or i_z2 in partidas:     # plano demasiado corto para un zoom lento: el más largo de los del medio
            medio = [q for q in planos[2:-1] if not q["largo"] and q["indice"] not in partidas] or [q for q in planos[1:] if q["indice"] not in partidas]
            i_z2 = max(medio, key=lambda q: q["dur"])["indice"]
        # zooms extra (pedido del usuario): en vez de desplazamientos, zoom lento hasta la planta muy de cerca, sin volver atrás.
        # Se eligen los planos más largos, sin tocar al plano 0 ni al del segundo zoom, y nunca dos seguidos.
        i_extra = []
        for q in sorted(planos[1:], key=lambda q: -q["dur"]):
            if len(i_extra) >= r.get("zooms_extra", 0):
                break
            if q["largo"] or q["indice"] in partidas or q["dur"] < 2.5 or any(abs(q["indice"] - j) <= 1 for j in i_extra + [i_z2]):
                continue
            i_extra.append(q["indice"])
        if r.get("zoom_ultimo_plano") and len(planos) > 1 and not planos[-1]["largo"] and planos[-1]["indice"] != i_z2:
            i_extra.append(planos[-1]["indice"])     # el último clip: zoom lento hasta una planta en vez de desplazamientos (pedido del usuario)
        if p["indice"] in i_extra:
            mov = "quieta"        # sin paneo: solo el zoom, que la cámara no se desplace
            if enc == "general":  # en general quedan franjas borrosas arriba y abajo al acercarse: encuadre a pantalla completa
                enc = "lateral" if prev_e != "lateral" else "acercamiento"
        if p["indice"] in partidas:
            mov, enc = "partida", "partida"
        elif p["largo"]:      # zoom lento hacia la planta desde que acaba la intro hasta el final del plano
            ini = min(float(aj["intro"]["duracion_s"]), max(0.0, p["dur"] - 1.65))   # plano corto (gancho breve): empieza antes, bajo la intro
            zooms.append({"inicio": ini, "fin": round(p["dur"] - 0.05, 2), "escala": 1.5, "centro": {"tipo": "planta"}, "rapido": False,
                          "lento": True, "sin_vuelta": True, "implicito": True, "tipo": "zoom"})
        elif p["indice"] == i_z2:      # la cámara se desplaza despacio a la izquierda y a la vez se acerca despacio
            slides.append({"inicio": 0.2, "dir": "izq", "tipo": "desliza-izq", "dur": round(p["dur"] - 0.5, 2)})
            zooms.append({"inicio": 0.2, "fin": round(p["dur"] - 0.05, 2), "escala": 1.5, "centro": {"tipo": "sigue"}, "rapido": False,
                          "lento": True, "sin_vuelta": True, "implicito": True, "tipo": "zoom"})
        elif p["indice"] in i_extra:     # en encuadre general la imagen sale más pequeña: x1,9 para quedar igual de cerca
            zooms.append({"inicio": 0.15, "fin": round(p["dur"] - 0.05, 2), "escala": round(r.get("escala_zoom_extra", 2.0) * (1.9 if enc == "general" else 1.0), 2), "centro": {"tipo": "planta"},
                          "rapido": False, "lento": True, "sin_vuelta": True, "implicito": True, "tipo": "zoom"})
        else:
            x = r["eventos_primero_s"]
            while x <= p["dur"] - 1.0:
                tipo = ciclo[k_ev % len(ciclo)]
                k_ev += 1
                n_s += 1
                largo_s = n_s % 2 == 1     # uno de cada dos: desplazamiento lento y largo (1,5 s); el otro rápido (0,5 s)
                slides.append({"inicio": round(x, 2), "dir": tipo.split("-")[1], "tipo": tipo, "dur": round(min(1.5, p["dur"] - x - 0.2), 2) if largo_s else 0.5})
                x += r["eventos_cada_s"]
        p.update(movimiento=mov, encuadre=enc, zooms=zooms, slides=slides)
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
    from pipeline import duelo
    if duelo.activo(aj):   # montaje "elige una": las opciones numeradas en lugar de la planta sola
        capas += duelo.capas(plan, tiempos, aj, total)
        recorte = None
    from pipeline import graficos
    if graficos.activo(aj):
        capas += graficos.capas(plan, tiempos, aj, total)
        if aj["graficos"].get("sin_planta_intro"):   # adivinanza: la planta no se enseña al principio
            recorte = None
    if recorte:   # la planta de la intro (un único pop al inicio); no se vuelve a dibujar ningún recorte durante el vídeo
        capas.append({"tipo": "intro-recorte", "archivo": recorte, "t_on": it["recorte_desde_s"], "t_off": it["duracion_s"]})
    encima = [c for c in capas if c.get("encima")]     # gráficos que van por delante de los memes (botón, reloj…)
    capas = [c for c in capas if not c.get("encima")]
    memes = [(e["meme"], e["nombre"], e.get("meme_t") if e.get("meme_t") is not None or not e.get("meme_palabra") else -1.0) for e in esc if e.get("meme")]
    del_guion = {m[0] for m in memes}
    extras = [x for x in me["extra"] if x not in del_guion][: me["cuantos_extra"]]   # nunca el mismo meme dos veces
    for nombre in extras:
        memes.append((nombre, None, None))
    libres = list(me["momentos"])
    con_hora = {de for _, de, tt in memes if tt is not None}
    usadas_extra = set()
    for nombre, de_escena, t_guion in memes[: len(me["momentos"])]:
        if t_guion is not None and de_escena:      # hora exacta del guion (t= dentro de la escena)
            t = next(t for e, t in zip(esc, tiempos) if e["nombre"] == de_escena)
            ini = round(t["t0"] + t_escalado(None if t_guion < 0 else t_guion, t, next(e.get("meme_palabra") for e in esc if e["nombre"] == de_escena)), 2)
            fin = round(min(ini + me["duracion_s"], total - 0.1), 2)
            capas.append({"tipo": "meme", "archivo": nombre, "t_on": ini, "t_off": fin, "escena": de_escena, "extra": False, "hora_guion": t_guion})
            continue
        # sin hora: si una escena sin meme tiene en el guion un sonido "de meme" (bruh, oh my god...), el meme sale justo con él
        sin_meme = [(e, t) for e, t in zip(esc, tiempos) if not e.get("meme") and t["t0"] >= it["duracion_s"] and e["nombre"] not in usadas_extra]
        cand = [(t["t0"] + t_escalado(sx["t"], t, sx.get("palabra")), e["nombre"]) for e, t in reversed(sin_meme) for sx in e["sfx"]
                if sx.get("ancla") == "t" and sx["archivo"] in me["sonidos"] and t_escalado(sx["t"], t, sx.get("palabra")) <= t["dur"] - 0.5]
        if cand:
            ini, de_esc = cand[0]
            usadas_extra.add(de_esc)
            ini = round(ini, 2)
            fin = round(min(ini + me["duracion_s"], total - 0.1), 2)
            capas.append({"tipo": "meme", "archivo": nombre, "t_on": ini, "t_off": fin, "escena": de_esc, "extra": True})
            continue
        # si no, el primer momento libre que no caiga en una escena que ya tiene su meme con hora
        frac = next((f for f in libres if not any(t["t0"] <= f * total < t["t0"] + t["dur"] for e, t in zip(esc, tiempos) if e["nombre"] in con_hora)), libres[0])
        libres.remove(frac)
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
    return capas + encima


def sfx_automaticos(planos: list[dict], capas: list[dict], aj: dict, total: float) -> list[dict]:
    """Candidatos a efecto con el instante de la acción y una prioridad (menor = más importante). El editor los alinea con el
    'golpe' real de cada sonido y descarta los que quedarían demasiado juntos a otro."""
    a = aj["audio"]
    ev = []
    nt = 0

    def trans():
        nonlocal nt
        f = a["transiciones"][nt % len(a["transiciones"])]
        nt += 1
        return f

    for c in capas:
        if c["tipo"] == "intro-recorte":
            ev.append({"archivo": a["recorte_ficha"][0], "t": c["t_on"], "prio": 1, "tipo": "pop", "motivo": "la planta entra con un pop grande (intro)", "escena": "INTRO"})
        if c["tipo"] == "duelo-tarjeta":
            ev.append({"archivo": a["recorte_ficha"][0], "t": c["t_on"], "prio": 1, "tipo": "pop", "motivo": f"entra la opción {c['archivo']} con un pop", "escena": c["escena"]})
        if c["tipo"] == "grafico" and c.get("anim") != "nada" and not c.get("mudo"):
            ev.append({"archivo": a["recorte_ficha"][0] if c.get("anim") == "pop" else trans(), "t": c["t_on"], "prio": 1, "tipo": "pop" if c.get("anim") == "pop" else "whoosh",
                       "motivo": f"entra el gráfico {c['gen']} ({c['escena']})", "escena": c["escena"]})
        if c["tipo"] == "duelo-insignia":
            ev.append({"archivo": trans(), "t": c["t_on"], "prio": 1, "tipo": "whoosh", "motivo": f"entra la insignia {c['archivo']}", "escena": c["escena"]})
        if c["tipo"] == "intro-campo":
            ev.append({"archivo": trans(), "t": round(c["t_off"], 3), "prio": 3, "tipo": "whoosh", "motivo": "fin de la intro: aparece el gameplay", "escena": "INTRO"})
    for p in planos:
        if p["indice"] > 0:
            ev.append({"archivo": trans(), "t": round(p["t0"], 3), "prio": 2, "tipo": "whoosh", "motivo": f"corte a plano {p['indice']} ({p['transicion']}), en el instante del corte", "escena": p["escena"]})
        for z in p["zooms"]:
            if z.get("tipo") == "golpe":
                ev.append({"archivo": a["zoom"][0], "t": round(p["t0"] + z["inicio"], 3), "prio": 3, "tipo": "golpe", "motivo": f"golpe de zoom del plano {p['indice']}", "escena": p["escena"]})
        for sl in p["slides"]:
            ev.append({"archivo": trans(), "t": round(p["t0"] + sl["inicio"], 3), "prio": 4, "tipo": "whoosh", "motivo": f"desplazamiento rápido a la {'izquierda' if sl['dir'] == 'izq' else 'derecha'} (plano {p['indice']})", "escena": p["escena"]})
    return ev


def rellenar_huecos(horas: list[float], aj: dict, total: float) -> list[dict]:
    """Si pasan más de hueco_sonido_max_s sin ningún sonido, añade uno de relleno en mitad del hueco (zoom suave o similar)."""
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
                                 "prio": 9, "tipo": "pop", "motivo": f"relleno: habría {b - a:.1f} s sin ningún sonido", "escena": "—"})
                    i += 1
                    pts.append(t)
                cambio = True
                break
    return rell
