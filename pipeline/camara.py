"""Cámara y edición: catálogo de movimientos, encuadres y transiciones; planificación automática; trayectorias de zoom.

Todo se decide aquí a partir del plan (guion.py) y se aplica en editor.py. Sin dependencias pesadas.
"""
from __future__ import annotations

import re

from pipeline.comun import normalizar

# ---------------------------------------------------------------- catálogos ---
MOVIMIENTOS = {            # nombre canónico -> descripción
    "paneo": "paneo lento de izquierda a derecha",
    "paneo-izq": "paneo lento hacia la izquierda",
    "zoom-entrada": "zoom de entrada (acercarse despacio)",
    "zoom-salida": "zoom de salida (alejarse despacio)",
    "golpe": "golpe de zoom (acercamiento brusco y vuelta)",
    "quieta": "cámara quieta",
    "lenta": "cámara lenta 0,5x",
    "zoom-lento": "zoom lento (1,00 a 1,07)",
    "desliza-der": "desplazamiento rápido hacia la derecha",
    "desliza-izq": "desplazamiento rápido hacia la izquierda",
}
ORDEN_MOVIMIENTOS_AUTO = ["golpe", "paneo", "zoom-entrada", "zoom-salida", "quieta"]
MAX_GOLPES = 2

ENCUADRES = ["acercamiento", "general", "lateral"]

TRANSICIONES = {           # nombre canónico -> filtro xfade (30 distintas: así cada corte puede tener la suya)
    "deslizar-izquierda": "slideleft", "circulo": "circleopen", "pixelar": "pixelize", "barrido": "wipeleft",
    "zoom": "zoomin", "deslizar-derecha": "slideright", "disolver": "dissolve", "persiana": "hlslice",
    "deslizar-arriba": "slideup", "deslizar-abajo": "slidedown", "barrido-derecha": "wiperight", "barrido-arriba": "wipeup",
    "barrido-abajo": "wipedown", "circulo-cierra": "circleclose", "recorte-rect": "rectcrop", "distancia": "distance",
    "fundido-negro": "fadeblack", "fundido-blanco": "fadewhite", "radial": "radial", "suave-izquierda": "smoothleft",
    "suave-derecha": "smoothright", "suave-arriba": "smoothup", "suave-abajo": "smoothdown", "diagonal-1": "diagtl",
    "diagonal-2": "diagbr", "puerta-horizontal": "horzopen", "puerta-vertical": "vertopen", "persiana-der": "hrslice",
    "viento": "hlwind", "cubrir-izquierda": "coverleft", "pagina": "custom",
}
DURACION_TRANSICION = 0.30
DURACIONES_ESPECIALES = {"pagina": 0.5, "fundido-negro": 0.5}   # estas necesitan algo más de tiempo para que se entiendan
# pasar página: la hoja que se va gira sobre el borde izquierdo (se estrecha y se oscurece) y descubre la siguiente, con sombra en el doblez
EXPR_PAGINA = ("if(lt(X,W*P),if(eq(PLANE,0),a0(X/max(P,0.001),Y)*(0.45+0.55*P),if(eq(PLANE,1),a1(X/max(P,0.001),Y),a2(X/max(P,0.001),Y))),"
               "if(eq(PLANE,0),B*min(1,0.45+3*(X/W-P)),B))")


def duracion_transicion(nombre: str | None) -> float:
    return DURACIONES_ESPECIALES.get(nombre, DURACION_TRANSICION)

ESCALA_MIN, ESCALA_MAX = 1.0, 4.0


def nombre_movimiento(txt: str) -> str | None:
    t = normalizar(txt)
    for clave, pistas in (("paneo", ("paneo", "panoram")), ("golpe", ("golpe",)), ("zoom-entrada", ("entrada", "acerc")),
                          ("zoom-salida", ("salida", "alej")), ("quieta", ("quiet", "fija", "estatic")), ("lenta", ("lenta", "slow"))):
        if any(p in t for p in pistas):
            return clave
    return None


def nombre_transicion(txt: str) -> str | None:
    t = normalizar(txt)
    if t in TRANSICIONES:
        return t
    for clave, pistas in (("deslizar-derecha", ("derecha",)), ("deslizar-izquierda", ("desliz", "slide", "izquierda")),
                          ("circulo", ("circ",)), ("pixelar", ("pixel",)), ("barrido", ("barrid", "wipe")),
                          ("zoom", ("zoom",)), ("disolver", ("disolv", "fundido", "fade")), ("persiana", ("persian",))):
        if any(p in t for p in pistas):
            return clave
    return None


def nombre_encuadre(txt: str) -> str | None:
    t = normalizar(txt)
    for clave, pista in (("general", "general"), ("acercamiento", "acerc"), ("lateral", "lateral")):
        if pista in t:
            return clave
    return None


# -------------------------------------------------------------- planificación ---
def planificar_edicion(plan: dict, aj: dict) -> list[str]:
    """Rellena encuadre, movimiento, transición y sonidos de cada escena (respetando lo que ponga el guion).
    Devuelve avisos (cambios hechos por las reglas: sin repetir, máximo de golpes, etc.)."""
    avisos: list[str] = []
    esc = plan["escenas"]

    # -- encuadres: se alternan; nunca el mismo dos veces seguidas salvo que el guion lo pida
    prev, k = None, 0
    for e in esc:
        if e.get("encuadre"):
            if e["encuadre"] == prev:
                avisos.append(f"Escena {e['nombre']}: el guion repite el encuadre '{prev}' de la escena anterior.")
        else:
            while ENCUADRES[k % 3] == prev:
                k += 1
            e["encuadre"] = ENCUADRES[k % 3]
            k += 1
        prev = e["encuadre"]

    # -- movimientos: sin repetir en escenas seguidas, máximo 2 golpes de zoom
    golpes = 0
    for e in esc:
        if e.get("movimiento") == "golpe":
            golpes += 1
            if golpes > MAX_GOLPES:
                avisos.append(f"Escena {e['nombre']}: más de {MAX_GOLPES} golpes de zoom; esta escena pasa a 'zoom de entrada'.")
                e["movimiento"] = "zoom-entrada"
                golpes -= 1
    prev, k = None, 0
    for e in esc:
        mov = e.get("movimiento")
        if mov and mov == prev:
            sustituto = next(m for m in ORDEN_MOVIMIENTOS_AUTO if m != prev and (m != "golpe" or golpes < MAX_GOLPES))
            avisos.append(f"Escena {e['nombre']}: el movimiento '{mov}' repetía el de la escena anterior; se cambia a '{sustituto}'.")
            if mov == "golpe":
                golpes -= 1
            if sustituto == "golpe":
                golpes += 1
            e["movimiento"] = mov = sustituto
        if not mov:
            for _ in range(len(ORDEN_MOVIMIENTOS_AUTO) + 1):
                cand = ORDEN_MOVIMIENTOS_AUTO[k % len(ORDEN_MOVIMIENTOS_AUTO)]
                k += 1
                if cand != prev and (cand != "golpe" or golpes < MAX_GOLPES):
                    e["movimiento"] = mov = cand
                    golpes += cand == "golpe"
                    break
        prev = mov

    # -- zooms: el golpe usa el primer ZOOM del guion (o uno implícito a 1,2x sobre la planta)
    for e in esc:
        zs = e.setdefault("zooms", [])
        for z in zs:
            z.setdefault("rapido", False)
        if e["movimiento"] == "golpe":
            if zs:
                zs[0]["rapido"] = True
            else:
                zs.append({"inicio": 0.3, "fin": 1.3, "escala": 1.2, "centro": {"tipo": "planta"}, "rapido": True, "implicito": True})

    # -- transiciones: una distinta en cada corte, nunca dos iguales seguidas
    orden = list(TRANSICIONES)
    prev, k = None, 0
    for e in esc:
        if e["indice"] == 0:
            if e.get("transicion"):
                avisos.append(f"Escena {e['nombre']}: la primera escena no tiene corte de entrada; se ignora TRANSICION.")
            e["transicion"] = None
            continue
        t = e.get("transicion")
        if t and t == prev:
            nuevo = next(x for x in orden if x != prev)
            avisos.append(f"Escena {e['nombre']}: la transición '{t}' repetía la anterior; se cambia a '{nuevo}'.")
            t = nuevo
        if not t:
            while orden[k % len(orden)] == prev:
                k += 1
            t = orden[k % len(orden)]
            k += 1
        e["transicion"] = prev = t

    planificar_sonidos(plan, aj)
    return avisos


def planificar_sonidos(plan: dict, aj: dict) -> None:
    """Solo los SONIDO del guion (con su hora exacta t o anclados a 'texto'/'imagen'/'final').
    Los efectos automáticos (cortes, golpes de zoom, entrada de la planta, huecos) los calcula planos.py con las horas reales."""
    a = aj["audio"]
    for e in plan["escenas"]:
        sfx = []
        libres = ["imagen"] if (e.get("recorte") or e.get("almanaque") or e.get("meme")) else []
        for s in e.get("sonidos", []):
            if s.get("t") is not None or s.get("palabra"):
                ancla = "t"
            elif libres:
                ancla = libres.pop(0)
            else:
                ancla = "inicio"      # sin texto en pantalla: justo después del corte de entrada de la escena
            sfx.append({"archivo": s["archivo"], "ancla": ancla, "t": s.get("t"), "palabra": s.get("palabra"), "volumen": s["volumen"] if s["volumen"] is not None else a["volumen_meme_por_defecto"],
                        "origen": "guion"})
        e["sfx"] = sfx


# --------------------------------------------------------------- trayectorias ---
def _lerp(a, b, u):
    return a + (b - a) * max(0.0, min(1.0, u))


def _suave(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def trayectoria(dur: float, movimiento: str, zooms: list[dict], centro_planta: tuple[float, float] | None, fps: int = 30, slides: list[dict] | None = None):
    """Muestras por fotograma de (zoom, cx, cy) sobre el lienzo 1080x1920 normalizado (0-1)."""
    n = int(round(dur * fps)) + 2
    base_c = centro_planta or (0.5, 0.5)
    slides = sorted(slides or [], key=lambda x: x["inicio"])
    zs, cxs, cys = [], [], []
    for i in range(n):
        t = i / fps
        u = t / max(dur, 0.01)
        z, cx, cy = 1.0, 0.5, 0.5
        if movimiento == "paneo":
            z = 1.14
            cx = _lerp(0.5 / z, 1 - 0.5 / z, _suave(u))
        elif movimiento == "paneo-izq":
            z = 1.14
            cx = _lerp(1 - 0.5 / z, 0.5 / z, _suave(u))
        elif movimiento == "zoom-lento":
            z = _lerp(1.0, 1.07, _suave(u)); cx, cy = base_c
        elif movimiento in ("desliza-der", "desliza-izq"):
            z = 1.22
            a, b = 0.5 / z, 1 - 0.5 / z
            v = _suave(t / min(0.9, max(dur * 0.7, 0.3)))     # recorrido rápido (≈0,9 s) y se queda en el borde
            cx = _lerp(a, b, v) if movimiento == "desliza-der" else _lerp(b, a, v)
        elif movimiento == "zoom-entrada":
            z = _lerp(1.0, 1.16, _suave(u)); cx, cy = base_c
        elif movimiento == "zoom-salida":
            z = _lerp(1.18, 1.0, _suave(u)); cx, cy = base_c
        if slides:      # desplazamientos laterales rápidos (≈0,5 s) entre un borde y otro, con el plano ya ampliado
            z = max(z, 1.22)
            a_, b_ = 0.5 / z, 1 - 0.5 / z
            cx = b_ if slides[0]["dir"] == "izq" else a_
            for sl in slides:
                destino = a_ if sl["dir"] == "izq" else b_
                origen = b_ if sl["dir"] == "izq" else a_
                if t >= sl["inicio"]:
                    cx = _lerp(origen, destino, _suave((t - sl["inicio"]) / sl.get("dur", 0.5)))
        for ev in zooms:
            ini, fin, esc = ev["inicio"], ev["fin"], max(ESCALA_MIN, min(ESCALA_MAX, ev["escala"]))
            if ev.get("sin_vuelta"):       # zoom lento que dura todo el clip y no vuelve atrás
                w = _suave((t - ini) / max(fin - ini, 0.1)) if t >= ini else None
                if w is None:
                    continue
                c = ev["centro"]
                if c["tipo"] == "planta" and centro_planta:
                    ex, ey = centro_planta
                elif c["tipo"] == "sigue":     # el zoom no arrastra la cámara: sigue donde la lleve el desplazamiento
                    ex, ey = cx, cy
                else:
                    ex, ey = 0.5, 0.5
                z = z * (1 + (esc - 1) * w)
                cx, cy = _lerp(cx, ex, w), _lerp(cy, ey, w)
                continue
            ataque, suelta = (0.10, 0.45) if ev.get("rapido") else ((0.9, 0.7) if ev.get("lento") else (0.45, 0.45))
            if ini - 1e-9 <= t <= fin + suelta:
                w = _suave((t - ini) / ataque) if t < fin else 1 - _suave((t - fin) / suelta)
            else:
                continue
            c = ev["centro"]
            if c["tipo"] == "planta" and centro_planta:
                ex, ey = centro_planta
            elif c["tipo"] == "xy":
                ex, ey = c["x"], c["y"]
            else:
                ex, ey = 0.5, 0.5
            z = z * (1 + (esc - 1) * w)
            cx, cy = _lerp(cx, ex, w), _lerp(cy, ey, w)
        zs.append(min(z, ESCALA_MAX)); cxs.append(cx); cys.append(cy)
    return zs, cxs, cys


def expr_lineal(valores: list[float], paso: int = 3) -> str:
    """Expresión de ffmpeg (variable 'on' = nº de fotograma) que interpola linealmente cada 'paso' fotogramas."""
    if max(valores) - min(valores) < 1e-6:
        return f"{valores[0]:.5f}"
    ptos = list(range(0, len(valores), paso))
    if ptos[-1] != len(valores) - 1:
        ptos.append(len(valores) - 1)
    trozos = []
    for a, b in zip(ptos, ptos[1:]):
        va, vb = valores[a], valores[b]
        trozos.append(f"gte(on,{a})*lt(on,{b})*({va:.5f}+({vb - va:.5f})*(on-{a})/{b - a})")
    trozos.append(f"gte(on,{ptos[-1]})*{valores[ptos[-1]]:.5f}")
    return "+".join(trozos)


def filtro_camara(dur: float, movimiento: str, zooms: list[dict], centro_planta, fps: int, ancho: int, alto: int, sobremuestreo: float = 1.5, slides: list[dict] | None = None):
    """Devuelve el fragmento de filtro (de [base] a [cam]) o None si la cámara no se mueve."""
    zs, cxs, cys = trayectoria(dur, movimiento, zooms, centro_planta, fps, slides)
    if max(zs) - 1.0 < 1e-4 and max(cxs) - min(cxs) < 1e-6:
        return None
    z, cx, cy = expr_lineal(zs, 2), expr_lineal(cxs, 3), expr_lineal(cys, 3)
    return (f"scale={int(ancho * sobremuestreo)}:{int(alto * sobremuestreo)}:flags=bilinear,"
            f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,({cx})*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,({cy})*ih-ih/zoom/2))':"
            f"d=1:s={ancho}x{alto}:fps={fps}")
