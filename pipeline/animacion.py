"""Animación 2D con piezas (formato F5 de ZonGirasol): nuez, zombi, lanzaguisantes y césped de piezas/<canal>/ movidos por poses.

Un plano de montajes/<canal>/<ARCHIVO>.json con «animado» se dibuja aquí en vez de sacarse de un vídeo:
  "animado": {"camara": [{"t": 0, "x": 540, "y": 960, "zoom": 1}], "actores": [{"pieza": "nuez", "claves": [{"t": 0, "x": 300, "y": 1080}, ...]}],
              "efectos": [{"tipo": "polvo", "t": "encima", "x": 500, "y": 1080}]}
«t»: segundos desde el inicio del plano, «fin», o una palabra de la voz con un ajuste («encima-0.1»).
Cada clave cambia solo lo que nombra; «c» es cómo se llega a ella: suave, entra (acelera), sale (frena), muelle, lineal o salto (de golpe).
Medidas en píxeles del vídeo con zoom 1; «y» es el suelo que pisa el personaje.
"""
from __future__ import annotations

import math
import re
from functools import lru_cache

import cv2
import numpy as np

from pipeline.comun import RAIZ

W, H = 1080, 1920
CESPED = (-550.0, -30.0, 1.66)      # esquina y escala del césped
FONDO_X, FONDO_Y = (-550, 1641), (-30, 1948)
NEUTRO = {"x": 0.0, "y": 0.0, "rot": 0.0, "sx": 1.0, "sy": 1.0, "suelo": None, "sombra": 1.0, "sombra_x": 0.0, "ver": 1.0,
          "parpado": 0.0, "mx": 0.0, "my": 0.0, "mordiscos": 0, "sonrisa": 0.0, "boca": 0.0, "brazo": 0.0, "cabeza": 0.0, "mareo": 0.0}
ACTOR = {"nuez": {"ancla": (175, 380), "escala": 0.92, "sombra": 150}, "zombi": {"ancla": (250, 648), "escala": 1.24, "sombra": 190},
         "lanzaguisantes": {"ancla": (260, 440), "escala": 0.8, "sombra": 130}}
PARPADEO = 0.13


# ----------------------------------------------------------------- tiempos y poses ---

def segundo(t, plano: dict, palabras: list[dict], norm) -> float:
    """Hora (en el vídeo) de una clave."""
    if isinstance(t, (int, float)):
        return plano["t0"] + t
    m = re.fullmatch(r"(.+?)([+-]\d+(?:\.\d+)?)?", t.strip())
    nombre, mas = m.group(1), float(m.group(2) or 0)
    if nombre in ("inicio", "fin"):
        return plano["t0" if nombre == "inicio" else "t1"] + mas
    for w in palabras:
        if plano["t0"] - 0.35 <= w["ini"] <= plano["t1"] + 0.05 and norm(w["texto"]) == norm(nombre):
            return w["ini"] + mas
    raise SystemExit(f"La palabra {nombre!r} no suena durante el plano «{plano['accion']}».")


def resolver(plano: dict, palabras: list[dict], norm) -> dict:
    """La animación del plano con todas las horas en segundos del vídeo y cada clave completa."""
    a = plano["animado"]
    en = lambda t: segundo(t, plano, palabras, norm)
    actores = []
    for ac in a["actores"]:
        previo, claves = dict(NEUTRO), []
        for k in ac["claves"]:
            previo = {**previo, **{c: v for c, v in k.items() if c not in ("t", "c")}}
            claves.append({**previo, "t": en(k["t"]), "c": k.get("c", "suave")})
        if any(b["t"] < a_["t"] - 1e-6 for a_, b in zip(claves, claves[1:])):
            raise SystemExit(f"Poses desordenadas de {ac['pieza']} en «{plano['accion']}»: {[round(k['t'], 2) for k in claves]}")
        actores.append({**ac, "claves": claves, "parpadea": [en(t) for t in ac.get("parpadea", [])]})
    return {"camara": [{**k, "t": en(k["t"]), "c": k.get("c", "suave")} for k in a["camara"]], "actores": actores,
            "efectos": [{**e, "t": en(e["t"]), **({"hasta": en(e["hasta"])} if "hasta" in e else {})} for e in a.get("efectos", [])]}


def _curva(c: str, f: float) -> float:
    if c == "entra":
        return f * f
    if c == "sale":
        return 1 - (1 - f) ** 2
    if c == "muelle":
        return 1 - math.exp(-5.5 * f) * math.cos(11 * f) if f < 1 else 1.0
    if c == "salto":
        return 1.0 if f >= 1 else 0.0
    if c == "lineal":
        return f
    return f * f * (3 - 2 * f)


def pose(claves: list[dict], t: float) -> dict:
    if t <= claves[0]["t"]:
        return dict(claves[0])
    for a, b in zip(claves, claves[1:]):
        if t < b["t"]:
            f = _curva(b["c"], (t - a["t"]) / max(b["t"] - a["t"], 1e-6))
            return {k: (a[k] + (b[k] - a[k]) * f if isinstance(b[k], (int, float)) and isinstance(a[k], (int, float)) and k != "mordiscos" else a[k]) for k in b}
    return dict(claves[-1])


# ------------------------------------------------------------------------- piezas ---

@lru_cache(None)
def _pieza(nombre: str, doble: bool = False) -> np.ndarray:
    im = cv2.imread(str(RAIZ / "piezas" / "pvz" / nombre), cv2.IMREAD_UNCHANGED)
    if im is None:
        raise SystemExit(f"Falta la pieza piezas/pvz/{nombre}.")
    if doble:
        im = cv2.resize(im, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    im = im.astype(np.float32)
    im[:, :, :3] *= im[:, :, 3:] / 255          # color ya multiplicado por la transparencia: sin halos al girar
    return im


def _sobre(base: np.ndarray, im: np.ndarray) -> None:
    base *= 1 - im[:, :, 3:] / 255
    base += im


def _gira(im, centro, ang):
    if abs(ang) < 0.05:
        return im
    return cv2.warpAffine(im, cv2.getRotationMatrix2D(centro, ang, 1), (im.shape[1], im.shape[0]), flags=cv2.INTER_LINEAR)


def _pto(p, k=1.0, m=0.0):
    return (int(round((p[0] * k + m) * 8)), int(round((p[1] * k + m) * 8)))


def _ojo(im, cx, cy, rx, ry, p, piel, pupila=6.5):
    """Ojo blanco con pupila que mira a (mx, my), párpado de 0 a 1 y espiral si está mareado. Coordenadas del lienzo (doble)."""
    e = lambda c, r, col, g=-1: cv2.ellipse(im, _pto(c), (int(r[0] * 8), int(r[1] * 8)), 0, 0, 360, col, g, cv2.LINE_AA, 3)
    e((cx, cy), (rx, ry), (205, 238, 250, 255))
    if p["mareo"] > 0.5:
        a = np.linspace(0, 5 * math.pi, 60)
        r = a / a[-1] * 0.8
        q = np.stack([cx + rx * r * np.cos(a + p.get("fase", 0)), cy + ry * r * np.sin(a + p.get("fase", 0))], 1)
        cv2.polylines(im, [np.int32(q * 8)], False, (25, 25, 25, 255), 5, cv2.LINE_AA, 3)
    else:
        e((cx + p["mx"] * rx * 0.55, cy + p["my"] * ry * 0.55), (pupila * 2, pupila * 2), (15, 15, 15, 255))
    f = min(1.0, max(0.0, p["parpado"]))
    if f > 0.02:
        capa = np.zeros(im.shape[:2], np.uint8)
        cv2.ellipse(capa, _pto((cx, cy)), (int(rx * 8.2), int(ry * 8.2)), 0, 0, 360, 255, -1, cv2.LINE_AA, 3)
        y = int(cy - ry + 2 * ry * f)
        capa[max(0, y):] = 0
        m = (capa.astype(np.float32) / 255)[:, :, None]
        im[:] = im * (1 - m) + np.array([*piel, 255], np.float32) * m
        dx = rx * math.sqrt(max(0.0, 1 - ((y - cy) / ry) ** 2))
        cv2.line(im, _pto((cx - dx, y)), _pto((cx + dx, y)), (15, 20, 25, 255), 7, cv2.LINE_AA, 3)
    e((cx, cy), (rx, ry), (12, 18, 22, 255), 6)


@lru_cache(None)
def _nuez_lisa() -> np.ndarray:
    """La nuez sin su boca, para poder cambiársela."""
    im = _pieza("nuez.png", True).copy()
    m = np.zeros(im.shape[:2], np.uint8)
    cv2.rectangle(m, (352, 352), (478, 390), 255, -1)
    im[:, :, :3] = cv2.inpaint(im[:, :, :3].clip(0, 255).astype(np.uint8), m, 5, cv2.INPAINT_TELEA)
    return im


BOCADOS = [(330, 100, 44), (338, 200, 52), (322, 285, 46), (276, 245, 46), (290, 335, 44)]


@lru_cache(8)
def _nuez_mordida(n: int, sonrie: bool) -> np.ndarray:
    im = (_nuez_lisa() if sonrie else _pieza("nuez.png", True)).copy()
    if not n:
        return im
    h, w = im.shape[:2]
    borde, hueco = np.zeros((h, w), np.uint8), np.zeros((h, w), np.uint8)
    linea = np.zeros((h, w), np.uint8)
    for x, y, r in BOCADOS[:n]:
        for a in (-0.75, 0, 0.75):                 # cada mordisco son tres dientes
            c = _pto((x - 0.25 * r * math.cos(a), y + 0.75 * r * math.sin(a)), 2)
            for capa, mas in ((linea, 11), (borde, 8), (hueco, 0)):
                cv2.circle(capa, c, int((0.62 * r + mas) * 16), 255, -1, cv2.LINE_AA, 3)
    al = im[:, :, 3:].copy()
    for capa, col in ((linea, (12, 40, 60)), (borde, (120, 200, 235))):
        m = (capa.astype(np.float32) / 255)[:, :, None]
        im[:, :, :3] = im[:, :, :3] * (1 - m) + np.array(col, np.float32) * m * al / 255
    return im * (1 - (hueco.astype(np.float32) / 255)[:, :, None])


def dibujar_nuez(p: dict) -> tuple[np.ndarray, float, float]:
    im = _nuez_mordida(int(p["mordiscos"]), p["sonrisa"] > 0.05).copy()
    piel = (24, 132, 172)
    _ojo(im, 286, 302, 76, 78, p, piel)
    _ojo(im, 517, 264, 68, 69, p, piel)
    if p["sonrisa"] > 0.05:
        s = p["sonrisa"]
        x = np.linspace(-1, 1, 24)
        q = np.stack([418 + x * (40 + 34 * s), 366 - 6 * x + (1 - x * x) * 46 * s], 1)
        cv2.polylines(im, [np.int32(q * 8)], False, (15, 25, 35, 255), 9, cv2.LINE_AA, 3)
    return im, 2.0, 0.0


MARGEN = 200


def dibujar_zombi(p: dict) -> tuple[np.ndarray, float, float]:
    c = lambda x, y: (2.0 * x + MARGEN, 2.0 * y + MARGEN)
    base = _con_margen("zombi-cuerpo.png").copy()
    _sobre(base, _gira(_con_margen("zombi-brazo.png"), c(140, 372), -p["brazo"]))
    cab = np.zeros_like(base)
    ang = 30 * p["boca"] - 6 * (1 - min(1, p["boca"] * 4)) if p["boca"] >= 0 else 0
    bis = c(168, 194)
    M = cv2.getRotationMatrix2D(bis, ang, 1)
    if p["boca"] > 0.02:                       # interior de la boca, entre los dientes de arriba y la mandíbula
        arriba = [c(50, 180), c(95, 182), c(140, 184), c(168, 190)]
        abajo = [tuple(M @ np.array([*c(x, y), 1])) for x, y in ((160, 205), (120, 206), (80, 208), (52, 200))]
        q = [np.int32(np.array(arriba + abajo) * 8)]
        cv2.fillPoly(cab, q, (22, 8, 70, 255), cv2.LINE_AA, 3)
        cv2.polylines(cab, q, True, (14, 18, 18, 255), 9, cv2.LINE_AA, 3)
    _sobre(cab, cv2.warpAffine(_con_margen("zombi-mandibula.png"), M, (base.shape[1], base.shape[0]), flags=cv2.INTER_LINEAR))
    _sobre(cab, _con_margen("zombi-cabeza.png"))
    piel = (112, 138, 130)
    _ojo(cab, *c(147, 119), 66, 70, p, piel, 5)
    _ojo(cab, *c(29, 125), 42, 44, p, piel, 5)
    _sobre(base, _gira(cab, c(185, 190), -p["cabeza"] - 14 * max(0.0, p["boca"])))
    return base, 2.0, float(MARGEN)


@lru_cache(None)
def _con_margen(n: str) -> np.ndarray:
    return cv2.copyMakeBorder(_pieza(n), MARGEN, MARGEN, MARGEN, MARGEN, cv2.BORDER_CONSTANT)


def dibujar_lanzaguisantes(p: dict) -> tuple[np.ndarray, float, float]:
    return _pieza("lanzaguisantes.png", True), 2.0, 0.0


DIBUJA = {"nuez": dibujar_nuez, "zombi": dibujar_zombi, "lanzaguisantes": dibujar_lanzaguisantes}


# ----------------------------------------------------------------------- fotograma ---

def _mezcla(fr: np.ndarray, im: np.ndarray, M: np.ndarray) -> None:
    """Pega la pieza transformada, calculando solo el rectángulo que ocupa."""
    h, w = im.shape[:2]
    e = M[:, :2] @ np.array([[0, w, 0, w], [0, 0, h, h]], float) + M[:, 2:]
    x0, y0 = max(0, int(e[0].min()) - 1), max(0, int(e[1].min()) - 1)
    x1, y1 = min(W, int(e[0].max()) + 2), min(H, int(e[1].max()) + 2)
    if x1 <= x0 or y1 <= y0:
        return
    N = M.copy()
    N[:, 2] -= (x0, y0)
    det = math.sqrt(abs(np.linalg.det(N[:, :2])))
    if det < 0.55:                            # al reducir mucho se suaviza antes, para que no salgan dientes de sierra
        im = cv2.GaussianBlur(im, (0, 0), 0.45 / det)
    g = cv2.warpAffine(im, N, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - g[:, :, 3:] / 255) + g[:, :, :3]).clip(0, 255).astype(np.uint8)


def _sombra(fr, x, y, ancho, fuerza):
    if fuerza <= 0.02 or ancho < 4:
        return
    r = (int(ancho), int(ancho * 0.24))
    x0, y0, x1, y1 = max(0, int(x - r[0] * 1.4)), max(0, int(y - r[1] * 1.8)), min(W, int(x + r[0] * 1.4)), min(H, int(y + r[1] * 1.8))
    if x1 <= x0 or y1 <= y0:
        return
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    cv2.ellipse(m, (int(x - x0), int(y - y0)), r, 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), max(2, r[1] * 0.22))[:, :, None] * fuerza
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - m) + np.array([8, 40, 5], np.float32) * m).astype(np.uint8)


def _estrella(fr, x, y, r, col, giro=0.0, puntas=5, dentro=0.45):
    a = np.arange(puntas * 2) * math.pi / puntas - math.pi / 2 + giro
    rr = np.where(np.arange(puntas * 2) % 2 == 0, r, r * dentro)
    q = [np.int32(np.stack([x + rr * np.cos(a), y + rr * np.sin(a)], 1) * 8)]
    cv2.polylines(fr, q, True, (10, 20, 25), max(3, int(r * 0.22)), cv2.LINE_AA, 3)
    cv2.fillPoly(fr, q, col, cv2.LINE_AA, 3)


def _efecto(fr, e, t, a_pantalla, z):
    u = t - e["t"]
    hasta = e.get("hasta", e["t"] + {"polvo": 0.5, "migas": 0.6, "golpe": 0.16, "brillo": 0.55, "idea": 0.9, "mareo": 1.0}[e["tipo"]])
    if not e["t"] <= t < hasta:
        return
    x, y = a_pantalla(e["x"], e["y"])
    f, tam = u / (hasta - e["t"]), e.get("tam", 1.0) * z
    rng = np.random.default_rng(int(e["t"] * 1000) % 99991 + 7)
    if e["tipo"] == "polvo":
        capa = fr.copy()
        for k in range(12):
            lado = -1 if k % 2 else 1
            d = (70 + 260 * rng.random()) * (1 - (1 - f) ** 2.2) * tam
            r = (26 + 34 * rng.random()) * tam * (0.6 + 0.6 * f) * (1 - f * 0.55)
            cv2.circle(capa, (int(x + lado * (90 * tam + d)), int(y - (18 + 70 * rng.random() * f) * tam)), int(r), (196, 226, 232), -1, cv2.LINE_AA)
        cv2.addWeighted(capa, 0.85 * (1 - f), fr, 1 - 0.85 * (1 - f), 0, fr)
    elif e["tipo"] == "migas":
        for k in range(11):
            an, v = rng.uniform(-2.9, -0.25), rng.uniform(260, 620) * tam
            px, py = x + math.cos(an) * v * u, y + math.sin(an) * v * u + 1500 * tam * u * u
            r, g = rng.uniform(8, 17) * tam, rng.uniform(0, 6) + u * 12
            _estrella(fr, px, py, r, [(70, 165, 205), (120, 200, 235)][k % 2], g, 3, 0.8)
    elif e["tipo"] == "golpe":
        for k in range(12):
            an = k * math.pi / 6 + 0.2
            r0, r1 = (150 + 160 * f) * tam, (210 + 260 * f) * tam * (1.15 if k % 2 else 0.9)
            cv2.line(fr, (int(x + r0 * math.cos(an)), int(y + r0 * math.sin(an))), (int(x + r1 * math.cos(an)), int(y + r1 * math.sin(an))), (255, 255, 255), max(4, int(22 * tam * (1 - f))), cv2.LINE_AA)
    elif e["tipo"] == "brillo":
        _estrella(fr, x, y, 62 * tam * math.sin(math.pi * f), (255, 255, 255), 0.5 * f, 4, 0.22)
    elif e["tipo"] == "mareo":
        for k in range(4):
            an = u * 6 + k * math.pi / 2
            _estrella(fr, x + 105 * tam * math.cos(an), y + 30 * tam * math.sin(an), 25 * tam, (60, 225, 255), an)
    elif e["tipo"] == "idea":
        s = tam * (min(1.0, u / 0.1) * 1.15 if u < 0.13 else 1.0)
        for k in range(7):
            an = -math.pi / 2 + (k - 3) * 0.55
            cv2.line(fr, (int(x + 78 * s * math.cos(an)), int(y + 78 * s * math.sin(an))), (int(x + 112 * s * math.cos(an)), int(y + 112 * s * math.sin(an))), (120, 240, 255), max(3, int(10 * s)), cv2.LINE_AA)
        cv2.rectangle(fr, (int(x - 25 * s), int(y + 38 * s)), (int(x + 25 * s), int(y + 84 * s)), (12, 18, 22), -1, cv2.LINE_AA)
        cv2.circle(fr, (int(x), int(y)), int(62 * s), (12, 18, 22), -1, cv2.LINE_AA)
        cv2.circle(fr, (int(x), int(y)), int(53 * s), (40, 215, 255), -1, cv2.LINE_AA)
        cv2.circle(fr, (int(x - 18 * s), int(y - 18 * s)), int(14 * s), (225, 250, 255), -1, cv2.LINE_AA)
        for k in (0, 1):
            cv2.rectangle(fr, (int(x - 18 * s), int(y + (56 + 13 * k) * s)), (int(x + 18 * s), int(y + (64 + 13 * k) * s)), (190, 195, 200), -1, cv2.LINE_AA)


def dibujar(an: dict, t: float, golpe: tuple[float, float] = (0.0, 0.0), acerca: float = 1.0) -> np.ndarray:
    """Un fotograma. `golpe`: temblor en píxeles; `acerca`: zoom extra (entrada del plano)."""
    cam = pose(an["camara"], t)
    z = max(1.0, cam["zoom"] * acerca)
    cx = min(max(cam["x"], FONDO_X[0] + W / 2 / z), FONDO_X[1] - W / 2 / z)
    cy = min(max(cam["y"], FONDO_Y[0] + H / 2 / z), FONDO_Y[1] - H / 2 / z)
    ox, oy = W / 2 - cx * z + golpe[0], H / 2 - cy * z + golpe[1]
    k = CESPED[2] * z
    cesped = _cesped()
    fr = cv2.warpAffine(cesped, np.float32([[k, 0, CESPED[0] * z + ox], [0, k, CESPED[1] * z + oy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    pant = lambda x, y: (x * z + ox, y * z + oy)
    ps = []
    for ac in an["actores"]:
        p = pose(ac["claves"], t)
        for tp in ac["parpadea"]:
            if 0 <= t - tp < PARPADEO:
                p["parpado"] = max(p["parpado"], math.sin(math.pi * min(1, (t - tp + 0.02) / PARPADEO)) * 1.05)
        if ac.get("respira"):                 # nunca del todo quieto
            q = 0.014 * ac["respira"] * math.sin(t * 7 + len(ps))
            p["sy"] *= 1 + q
            p["sx"] *= 1 - q
        p["fase"] = t * 7
        ps.append((ac, p))
    for ac, p in ps:
        if p["ver"] > 0.5 and p["sombra"] > 0:
            d = ACTOR[ac["pieza"]]
            suelo = p["suelo"] if p["suelo"] is not None else p["y"]
            alto = max(0.0, suelo - p["y"]) if p["suelo"] is not None and abs(p["rot"]) < 45 else 0.0
            f = 1 / (1 + alto / 700)
            sx, sy = pant(p["x"] + p["sombra_x"] + ac.get("sombra_x", 0), suelo)
            _sombra(fr, sx, sy, d["sombra"] * p["sombra"] * f * p["sx"] * z * ac.get("escala", 1.0), 0.62 * f)
    for e in an["efectos"]:
        if e.get("detras"):
            _efecto(fr, e, t, pant, z)
    for ac, p in ps:
        if p["ver"] <= 0.5:
            continue
        d = ACTOR[ac["pieza"]]
        im, k2, margen = DIBUJA[ac["pieza"]](p)
        s = d["escala"] * ac.get("escala", 1.0) / k2
        an_ = -math.radians(p["rot"])
        R = np.array([[math.cos(an_), -math.sin(an_)], [math.sin(an_), math.cos(an_)]])
        A = np.diag([p["sx"], p["sy"]]) @ R * s * z
        x, y = pant(p["x"], p["y"])
        anc = np.array([d["ancla"][0] * k2 + margen, d["ancla"][1] * k2 + margen])
        _mezcla(fr, im, np.column_stack([A, np.array([x, y]) - A @ anc]))
    for e in an["efectos"]:
        if not e.get("detras"):
            _efecto(fr, e, t, pant, z)
    return fr


@lru_cache(None)
def _cesped() -> np.ndarray:
    return cv2.imread(str(RAIZ / "piezas" / "pvz" / "cesped.jpg"))
