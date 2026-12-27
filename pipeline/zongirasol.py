"""Montaje nuevo de ZonGirasol (canal pvz): todo partida real desde el fotograma 0 y cada frase con su acción.

Solo se usa en los canales que tienen `montaje: zongirasol` en config/canales.yaml, y necesita una tabla de planos escrita a mano
después de mirar los fotogramas: montajes/<canal>/<ARCHIVO>.json (formato explicado en montajes/LEEME.md).
La llama pipeline/fabrica.py; los demás canales y los Shorts antiguos de pvz siguen con pipeline/editor.py.
"""
from __future__ import annotations

import json
import math
import os
import re
import subprocess
from pathlib import Path

import numpy as np

from pipeline.comun import RAIZ, ejecutar, guardar_json, leer_json, log
from pipeline.inspeccion import area_util, inspeccionar

W, H, FPS, SR = 1080, 1920, 30, 48000
VERDE_MAX = 4.0            # s: duración máxima de un plano con acción
SIN_ACCION_MAX = 1.5       # s: duración máxima de un plano sin acción
SILENCIO_MAX, SILENCIO_QUEDA = 0.25, 0.17
COLA = 0.22                # s de imagen tras la última palabra (máximo 0,3)
VOZ_LUFS, MUSICA_BAJO_VOZ_DB = -16.0, 20.0
LUFS, PICO_MAX = -14.0, -1.0
SUB_Y, SUB_TAM, SUB_ANCHO = 1090, 146, 740      # centro del subtítulo al 57 % de la altura; libre el 15 % derecho
SUJETO_Y = 0.36            # el protagonista va por encima del subtítulo
REGISTRO_MEMES = RAIZ / "memes_usados.json"
REGISTRO_CLIPS = RAIZ / "clips_usados.json"      # trozos de partida que ya salieron en cada Short


# ------------------------------------------------------------- tabla de planos ---

def ruta_tabla(canal: str, archivo: str) -> Path:
    return RAIZ / "montajes" / canal / f"{archivo}.json"


def corresponde(cfg: dict, canal: str, archivo: str) -> bool:
    """True si este Short va con el montaje nuevo. Un Short nuevo sin tabla se para aquí: no se rellena con clips al azar."""
    if cfg.get("montaje") != "zongirasol":
        return False
    if ruta_tabla(canal, archivo).exists():
        return True
    if archivo in (cfg.get("montaje_antiguo") or []):
        return False
    raise SystemExit(f"Falta la tabla de planos montajes/{canal}/{archivo}.json. En ZonGirasol cada frase necesita su clip mirado y elegido "
                     "antes de montar; si no hay clip para una frase hay que decir al usuario qué toma grabar.")


def norm(s: str) -> str:
    from pipeline.voz import _norm
    return _norm(s)


# ------------------------------------------------------------------------ audio ---

def leer_audio(ruta, canales: int = 1, inicio: float | None = None, dura: float | None = None) -> np.ndarray:
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{inicio:.3f}"] if inicio is not None else []) + (["-t", f"{dura:.3f}"] if dura else [])
    crudo = subprocess.run(cmd + ["-i", str(ruta), "-vn", "-ac", str(canales), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(crudo, np.float32).copy()
    return x.reshape(-1, canales) if canales > 1 else x


def escribir_wav(x: np.ndarray, ruta: Path) -> None:
    canales = 1 if x.ndim == 1 else x.shape[1]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", str(canales), "-i", "-", "-c:a", "pcm_f32le", str(ruta)],
                   input=x.astype(np.float32).tobytes(), check=True)


def volumen(ruta) -> tuple[float, float]:
    """(LUFS integrado, pico real en dBTP)."""
    r = ejecutar(["ffmpeg", "-hide_banner", "-nostats", "-i", ruta, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], check=False)
    s = (r.stderr or "").rsplit("Summary:", 1)[-1]
    i, p = re.search(r"I:\s*(-?[\d.]+|-inf) LUFS", s), re.search(r"Peak:\s*(-?[\d.]+|-inf) dBFS", s)
    return (float(i.group(1)) if i else -99.0), (float(p.group(1)) if p else -99.0)


def silencios(ruta, minimo: float = SILENCIO_MAX, ruido: float = -35) -> list[list[float]]:
    r = ejecutar(["ffmpeg", "-hide_banner", "-nostats", "-i", ruta, "-vn", "-af", f"silencedetect=noise={ruido}dB:d={minimo}", "-f", "null", "-"], check=False)
    ini = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r.stderr or "")]
    fin = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", r.stderr or "")]
    dur = inspeccionar(ruta)["duracion"]
    return [[max(0.0, a), fin[k] if k < len(fin) else dur] for k, a in enumerate(ini)]


def tramos_de_voz(dur: float, sil: list[list[float]], fin: float, pausas: list[float] = ()) -> list[list[float]]:
    """Trozos de la voz que se conservan: hasta `fin` y con cada silencio largo recortado (salvo los que contienen una pausa a propósito)."""
    out, cur, medio = [], 0.0, SILENCIO_QUEDA / 2
    for a, b in sil:
        if a >= fin - 0.02:
            break
        if any(a - 0.1 <= p <= b + 0.1 for p in pausas):
            continue
        if a <= 0.02:                 # silencio inicial: la voz tiene que empezar ya
            cur = max(0.0, b - 0.05)
            continue
        out.append([cur, a + medio])
        cur = b - medio
    out.append([cur, min(fin, dur)])
    return [[round(a, 4), round(b, 4)] for a, b in out if b - a > 0.01]


def a_tiempo_nuevo(t: float, tramos: list[list[float]]) -> float:
    pos = 0.0
    for a, b in tramos:
        if t < a:
            return pos
        if t <= b:
            return pos + t - a
        pos += b - a
    return pos


def preparar_voz(tabla: dict, audio: Path, trabajo: Path) -> dict:
    from pipeline.voz import alinear_con_guion, transcribir
    (trabajo / "voz").mkdir(parents=True, exist_ok=True)
    x = leer_audio(audio)
    base = trabajo / "voz" / "voz_nivel.wav"
    escribir_wav(x, base)
    lufs, _ = volumen(base)
    x = np.clip(x * 10 ** ((VOZ_LUFS - lufs) / 20), -1, 1)
    escribir_wav(x, base)
    dur = len(x) / SR
    frases = tabla["frases"]
    por_frase, frac = alinear_con_guion([f["texto"] for f in frases], transcribir(audio, trabajo), dur)
    if frac < 0.8:
        raise SystemExit(f"La voz no coincide con las frases de la tabla (solo el {frac:.0%} de las palabras).")
    sil = silencios(base)
    fin, k = dur, next((i for i, f in enumerate(frases) if f.get("quitar")), None)
    if any(not f.get("quitar") for f in frases[k or len(frases):]):
        raise SystemExit("Solo se puede quitar el final de la voz (frases con \"quitar\" seguidas al final).")
    ultima = [w for f, ws in zip(frases, por_frase) if not f.get("quitar") for w in ws][-1]
    sig = por_frase[k][0]["inicio"] if k is not None and por_frase[k] else dur
    hueco = next((s for s in sil if ultima["fin"] - 0.25 <= s[0] and s[1] >= ultima["fin"] and s[0] < sig + 0.1), None)
    fin = hueco[0] + 0.02 if hueco else (min(ultima["fin"] + 0.06, (ultima["fin"] + sig) / 2) if k is not None else min(dur, ultima["fin"] + 0.12))
    if tabla.get("voz_entera"):
        return _voz_entera(tabla, x, dur, sil=silencios(base, 0.1), por_frase=por_frase, frac=frac, trabajo=trabajo)
    pausas = [float(p) for p in tabla.get("pausas_a_proposito", [])]
    tramos = tramos_de_voz(dur, sil, fin, pausas)
    trozos, f = [], int(0.006 * SR)
    for a, b in tramos:
        y = x[int(a * SR):int(b * SR)].copy()
        rampa = np.linspace(0, 1, f, dtype=np.float32)
        y[:f] *= rampa
        y[-f:] *= rampa[::-1]
        trozos.append(y)
    y = np.concatenate(trozos)
    escribir_wav(y, trabajo / "voz" / "voz.wav")
    fuera = []
    for q, (fr, ws) in enumerate(zip(frases, por_frase)):
        if fr.get("quitar"):
            continue
        fuera.append({"i": q, "texto": fr["texto"], "palabras": [
            {"texto": w["texto"], "ini": round(a_tiempo_nuevo(w["inicio"], tramos), 3), "fin": round(a_tiempo_nuevo(w["fin"], tramos), 3)} for w in ws]})
    res = {"archivo": str(trabajo / "voz" / "voz.wav"), "dur_original": round(dur, 2), "dur": round(len(y) / SR, 3), "tramos": tramos, "frases": fuera,
           "encontradas": round(frac, 3), "quitado": [f_["texto"] for f_ in frases if f_.get("quitar")], "pausas": pausas}
    guardar_json(res, trabajo / "voz.json")
    log(f"  Voz: {dur:.2f} s -> {res['dur']:.2f} s ({len(tramos)} trozos; silencios largos fuera). Quitado: {res['quitado'] or 'nada'}")
    return res


def _voz_entera(tabla: dict, x: np.ndarray, dur: float, sil, por_frase, frac, trabajo: Path) -> dict:
    """La voz tal cual, sin recortar ni acelerar. «pausas_antes» añade silencio delante de un remate hasta llegar a «total» segundos."""
    cortes = []
    for q in tabla.get("pausas_antes", []):
        ws = por_frase[q["frase"]]
        k = next(i for i, w in enumerate(ws) if norm(w["texto"]) == norm(q["palabra"]))
        antes = ws[k - 1] if k else por_frase[q["frase"] - 1][-1]
        a, b = antes["fin"] - 0.07, ws[k]["inicio"] + 0.05
        hueco = max((s for s in sil if s[1] > a and s[0] < b), key=lambda s: s[1] - s[0], default=None)
        if q.get("t"):              # punto exacto del MP3, comprobado a mano
            t, ya = float(q["t"]), 0.0
        elif hueco:
            t, ya = (hueco[0] + hueco[1]) / 2, hueco[1] - hueco[0]
        else:                       # palabras pegadas: se corta en el punto más flojo entre las dos
            v, paso = int(0.02 * SR), int(0.004 * SR)
            ini = range(int(a * SR), max(int(a * SR) + 1, int(b * SR) - v), paso)
            t, ya = (min(ini, key=lambda i: float((x[i:i + v] ** 2).mean())) + v / 2) / SR, 0.0
        mas = max(0.0, q.get("total", 0.3) - ya)
        if mas > 0.01:
            cortes.append((round(t, 4), round(mas, 3)))
    cortes.sort()
    trozos, ini, f = [], 0, int(0.008 * SR)
    for t, mas in cortes + [(dur, 0.0)]:
        y = x[ini:int(t * SR)].copy()
        if ini:
            y[:f] *= np.linspace(0, 1, f, dtype=np.float32)
        if mas:
            y[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
        trozos += [y, np.zeros(int(mas * SR), np.float32)]
        ini = int(t * SR)
    y = np.concatenate(trozos)
    escribir_wav(y, trabajo / "voz" / "voz.wav")

    def nuevo(t: float, fin: bool) -> float:       # el final de una palabra se queda antes de su pausa y el principio de la siguiente, después
        return round(t + sum(m for c, m in cortes if (c < t - 0.08 if fin else c <= t + 0.08)), 3)
    fuera = [{"i": q, "texto": fr["texto"], "palabras": [{"texto": w["texto"], "ini": nuevo(w["inicio"], False), "fin": nuevo(w["fin"], True)} for w in ws]}
             for q, (fr, ws) in enumerate(zip(tabla["frases"], por_frase))]
    res = {"archivo": str(trabajo / "voz" / "voz.wav"), "dur_original": round(dur, 2), "dur": fuera[-1]["palabras"][-1]["fin"], "tramos": [[0, dur]], "frases": fuera,
           "encontradas": round(frac, 3), "quitado": [], "pausas": [c for c, _ in cortes] or [0.0], "entera": True, "pausas_puestas": cortes}
    guardar_json(res, trabajo / "voz.json")
    log(f"  Voz entera ({dur:.2f} s), sin recortar ni acelerar. Pausas añadidas: {cortes}")
    return res


# --------------------------------------------------------------------- línea de tiempo ---

def tiempo_palabra(frase: dict, palabra: str) -> float:
    """Inicio de una palabra de la frase. «palabra#2» = la segunda vez que sale."""
    p, _, n = palabra.partition("#")
    v = [w["ini"] for w in frase["palabras"] if norm(w["texto"]) == norm(p)]
    k = int(n or 1) - 1
    if k >= len(v):
        raise SystemExit(f"La palabra {palabra!r} no está en la frase «{frase['texto']}».")
    return v[k]


def linea_de_tiempo(tabla: dict, voz: dict) -> tuple[list[dict], float]:
    """Planos con su hora en el vídeo y el segundo del archivo original donde empiezan (el evento cae en su palabra)."""
    fs = tabla.get("sonido_final")        # sonido que cierra el Short: el vídeo se corta en seco cuando acaba su parte
    cola = max(COLA, fs.get("tras", 0.05) + fs["dura"]) if fs else COLA
    total = math.ceil((voz["dur"] + cola) * FPS) / FPS
    planos = []
    por_i = {f["i"]: f for f in voz["frases"]}
    for i, fr in enumerate(tabla["frases"]):
        for p in ([] if fr.get("quitar") else fr["planos"]):
            f = por_i[i]
            desde = p.get("desde")
            t0 = 0.0 if not planos else (tiempo_palabra(f, desde) if desde else f["palabras"][0]["ini"]) + p.get("adelanto", -0.04)
            planos.append({**p, "frase": fr["texto"], "i": i, "t0": round(round(t0 * FPS) / FPS, 4)})
    for k, p in enumerate(planos):
        p["n"] = k
        p["t1"] = planos[k + 1]["t0"] if k + 1 < len(planos) else total
        p["dur"] = round(p["t1"] - p["t0"], 4)
        if p["dur"] <= 0.2:
            raise SystemExit(f"El plano {k + 1} ({p['accion']}) dura {p['dur']} s: revisa «desde».")
        vel = p.setdefault("velocidad", 1.0)
        if p.get("animado"):                    # dibujado con piezas (pipeline/animacion.py): no sale de ningún vídeo
            from pipeline import animacion
            todas = [w for f in voz["frases"] for w in f["palabras"]]
            p["archivo"], p["src0"], p["src1"] = "animación", p["t0"], p["t1"]
            p["an"] = animacion.resolver(p, todas, norm)
            p["golpes"] = [animacion.segundo(g, p, todas, norm) for g in p.get("golpes", [])]
            if p.get("palabra"):
                p["desfase"] = round(p.get("retraso", 0.0), 3)
                p["t_evento"] = round(tiempo_palabra(por_i[p["i"]], p["palabra"]) + p["desfase"], 3)
        elif p.get("evento_s") is not None:
            p["t_palabra"] = tiempo_palabra(por_i[p["i"]], p["palabra"]) + p.get("retraso", 0.0)
            p["src0"] = round(p["evento_s"] - (p["t_palabra"] - p["t0"]) * vel, 3)
            if p.get("empieza_s") is not None:            # el trozo no puede empezar antes: el evento se retrasa lo justo
                p["src0"] = max(p["src0"], p["empieza_s"])
            p["t_evento"] = round(p["t0"] + (p["evento_s"] - p["src0"]) / vel, 3)
            p["desfase"] = round(p["t_evento"] - tiempo_palabra(por_i[p["i"]], p["palabra"]), 3)
        else:
            p["src0"] = p["empieza_s"]
        p["src1"] = round(p["src0"] + p["dur"] * vel, 3)
        en = lambda d: tiempo_palabra(por_i[d.get("frase", p["i"])], d["palabra"]) + d.get("mas", 0.0)
        p["sonidos"] = [{**x_, "t": en(x_)} if x_.get("palabra") else x_ for x_ in p.get("sonidos", [])]
        p["dibujos"] = [{**d, "t": en(d) if d.get("palabra") else p["t0"], "marcas": [{**m, "t": en(m)} for m in d.get("marcas", [])]} for d in p.get("dibujos", [])]
    return planos, total


def suave(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def camara(p: dict, n: int, aw: int, ah: int) -> np.ndarray:
    """Por fotograma: centro x, centro y y ancho del recorte (píxeles del original). «camara»: lista de {s, x, y, ancho} en segundos del original."""
    ks = p["camara"]
    s = p["src0"] + np.arange(n) / FPS * p["velocidad"]
    if len(ks) == 1:
        v = np.tile([ks[0]["x"], ks[0]["y"], ks[0]["ancho"]], (n, 1)).astype(float)
    else:
        ts = np.array([p["src0"] if k["s"] == "inicio" else p["src1"] if k["s"] == "fin" else float(k["s"]) for k in ks])
        v = np.empty((n, 3))
        for c, nombre in enumerate(("x", "y", "ancho")):
            val = np.array([k[nombre] for k in ks], float)
            j = np.clip(np.searchsorted(ts, s, side="right") - 1, 0, len(ts) - 2)
            f = (s - ts[j]) / np.maximum(ts[j + 1] - ts[j], 1e-6)
            f = suave(f) if len(ks) == 2 else np.clip(f, 0, 1)
            v[:, c] = val[j] + (val[j + 1] - val[j]) * f
        if len(ks) > 2 and n > 5:       # seguimiento con varios puntos: se redondean las esquinas
            r = 3
            ker = np.hanning(2 * r + 3)[1:-1]
            ker /= ker.sum()
            for c in range(3):
                v[:, c] = np.convolve(np.pad(v[:, c], r, mode="edge"), ker, mode="valid")
    v[:, 0] *= aw
    v[:, 1] *= ah
    if not p.get("entero"):
        v[:, 2] = np.minimum(v[:, 2], ah * W / H)
    return v


def leer_plano(ruta: str, area, p: dict, n: int) -> np.ndarray:
    """Fotogramas del tramo (solo el área de juego), a 30 por segundo."""
    aw, ah, ax, ay = area
    vel = p["velocidad"]
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{p['src0']:.3f}", "-i", ruta, "-an", "-vf", f"setpts=(PTS-STARTPTS)/{vel},fps={FPS},crop={aw}:{ah}:{ax}:{ay}",
           "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    crudo = subprocess.run(cmd, capture_output=True, check=True).stdout
    m = len(crudo) // (aw * ah * 3)
    if m < n - 2:
        raise SystemExit(f"{p['archivo']} se acaba antes de tiempo en el plano «{p['accion']}» ({m} de {n} fotogramas).")
    return np.frombuffer(crudo[: m * aw * ah * 3], np.uint8).reshape(m, ah, aw, 3)


# --------------------------------------------------------------------------- dibujo ---

def _pegar(fr: np.ndarray, im: np.ndarray, x: int, y: int) -> None:
    """Pega una imagen con transparencia (BGRA) con la esquina en (x, y)."""
    h, w = im.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    s = im[y0 - y:y1 - y, x0 - x:x1 - x]
    a = s[:, :, 3:4].astype(np.float32) / 255
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - a) + s[:, :, :3] * a).astype(np.uint8)


def flecha_png(alto: int = 230) -> np.ndarray:
    from PIL import Image, ImageDraw
    k = 4
    w, h = int(alto * 0.78) * k, alto * k
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def forma(m, color):
        cx, t = w / 2, w * 0.17
        d.polygon([(cx - t - m, 10 * k - m + 6 * k), (cx + t + m, 10 * k - m + 6 * k), (cx + t + m, h * 0.52 - m), (w - 14 * k + m * 1.6, h * 0.52 - m),
                   (cx, h - 14 * k + m * 1.3), (14 * k - m * 1.6, h * 0.52 - m), (cx - t - m, h * 0.52 - m)], fill=color)
    forma(7 * k, (0, 0, 0, 255))
    forma(0, (235, 25, 25, 255))
    im = im.resize((w // k, h // k), Image.LANCZOS)
    return np.array(im)[:, :, [2, 1, 0, 3]]


def imagen_bgra(ruta: str, ancho: int, alto_max: int | None = None, marco: int = 0) -> np.ndarray:
    from PIL import Image, ImageOps
    im = Image.open(ruta).convert("RGBA")
    e = min(ancho / im.width, (alto_max or 1e9) / im.height)
    im = im.resize((max(2, round(im.width * e)), max(2, round(im.height * e))), Image.LANCZOS)
    if marco:
        im = ImageOps.expand(ImageOps.expand(im, marco, (255, 255, 255, 255)), 5, (0, 0, 0, 255))
    return np.array(im)[:, :, [2, 1, 0, 3]]


def recorte_verde(ruta: str, zona: list[float], ancho: int) -> np.ndarray:
    """Imagen sobre fondo verde puro: se quita el verde, se recorta la zona [x0, y0, x1, y1] (de 0 a 1) y se añade un borde blanco fino."""
    import cv2
    from PIL import Image
    im = np.array(Image.open(ruta).convert("RGB")).astype(np.float32)
    h, w = im.shape[:2]
    im = im[int(zona[1] * h):int(zona[3] * h), int(zona[0] * w):int(zona[2] * w)]
    r_, g, b = im[:, :, 0], im[:, :, 1], im[:, :, 2]
    otro = np.maximum(r_, b)
    a = 1 - np.clip((g - otro - 90) / 90, 0, 1)
    im[:, :, 1] = np.where(a < 0.999, np.minimum(g, otro + 10), g)
    e = ancho / im.shape[1]
    tam = (ancho, round(im.shape[0] * e))
    rgb, a = cv2.resize(im, tam, interpolation=cv2.INTER_AREA), cv2.resize(a.astype(np.float32), tam, interpolation=cv2.INTER_AREA)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
    borde = cv2.GaussianBlur(cv2.dilate(a, k), (0, 0), 1)
    out = rgb * a[:, :, None] + 255 * (1 - a[:, :, None])
    return np.dstack([out[:, :, ::-1], np.maximum(a, borde) * 255]).clip(0, 255).astype(np.uint8)


def recorte_papel(ruta: str, ancho: int) -> np.ndarray:
    """Carta de los zombis: solo el papel (sin el césped de detrás), ampliado con las letras nítidas."""
    import cv2
    from PIL import Image
    im = np.array(Image.open(ruta).convert("RGB"))[:, :, ::-1].copy()
    k = 6
    g = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
    b_, g_, r_ = (g[:, :, c].astype(int) for c in range(3))
    papel = ((r_ > 185) & (r_ >= g_) & (g_ > b_)).astype(np.uint8)
    papel = cv2.morphologyEx(papel, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    cs, _ = cv2.findContours(papel, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = max(cs, key=cv2.contourArea)
    m = np.zeros(papel.shape, np.uint8)
    cv2.drawContours(m, [c], -1, 255, -1)
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    x, y, w, h = cv2.boundingRect(m)
    f = g.astype(np.float32) / 255
    lum = cv2.GaussianBlur(f.mean(axis=2), (0, 0), 2)
    s_ = suave((lum - 0.32) / 0.34)[:, :, None]             # letras negras y papel limpio
    f = f * (0.35 + 0.65 * s_) * np.minimum(1, s_ + 0.12)
    out = np.dstack([(f * 255).clip(0, 255).astype(np.uint8), cv2.GaussianBlur(m, (0, 0), 1.5)])[y:y + h, x:x + w]
    return cv2.resize(out, (ancho, round(h * ancho / w)), interpolation=cv2.INTER_AREA)


def subrayar(im: np.ndarray, caja: list[float]) -> np.ndarray:
    """Óvalo rojo a mano alrededor de una palabra (caja de 0 a 1 en la imagen)."""
    import cv2
    out, (h, w) = im.copy(), im.shape[:2]
    cx, cy = (caja[0] + caja[2]) / 2 * w, (caja[1] + caja[3]) / 2 * h
    rx, ry = (caja[2] - caja[0]) / 2 * w * 1.22, (caja[3] - caja[1]) / 2 * h * 1.35
    t = np.linspace(-2.4, 4.4, 90)
    k = 1 + 0.05 * np.linspace(-1, 1, 90)
    pts = np.stack([cx + rx * k * np.cos(t), cy + ry * k * np.sin(t)], 1)
    cv2.polylines(out, [np.round(pts * 8).astype(np.int32)], False, (25, 25, 235, 255), max(6, w // 110), cv2.LINE_AA, 3)
    return out


def preparar_dibujo(d: dict, ruta: str) -> list[np.ndarray]:
    """Versiones de la imagen: sin marcas, con la primera marca, con las dos..."""
    grande = max(d["ancho"])
    vs = [recorte_papel(ruta, grande) if d.get("recorte") == "papel" else imagen_bgra(ruta, grande)]
    for m in d.get("marcas", []):
        vs.append(subrayar(vs[-1], m["caja"]))
    return vs


def fondo_de(fr: np.ndarray) -> np.ndarray:
    """Relleno oscuro y desenfocado para los planos que enseñan más ancho del que cabe («entero»): solo se ve arriba y abajo."""
    import cv2
    h, w = fr.shape[:2]
    a = int(h * W / H)
    g = cv2.resize(fr[:, (w - a) // 2:(w - a) // 2 + a], (W // 8, H // 8), interpolation=cv2.INTER_AREA)
    return (cv2.resize(cv2.GaussianBlur(g, (0, 0), 5), (W, H), interpolation=cv2.INTER_LINEAR) * 0.45).astype(np.uint8)


def renderizar(planos: list[dict], total: float, rutas: dict, areas: dict, memes: list[dict], logo: str | None, ass: Path, salida: Path) -> dict:
    """Dibuja todos los fotogramas (cámara, golpes, látigo, flecha, meme y logo) y los codifica con los subtítulos."""
    import cv2
    from pipeline.animacion import dibujar as dibujar_animado
    n_total = round(total * FPS)
    fuentes = RAIZ / "assets"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-vf", f"ass={ass}:fontsdir={fuentes},format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(salida)], stdin=subprocess.PIPE)
    fl = flecha_png()
    lg = imagen_bgra(logo, int(W * 0.13)) if logo else None
    ims = [recorte_verde(rutas[m["archivo"]], m["zona"], m["ancho"]) if m.get("mascota") else imagen_bgra(rutas[m["archivo"]], 560, 470, 8) for m in memes]
    nitidez, hechos = [], 0
    for q, p in enumerate(planos):
        n = min(round(p["t1"] * FPS), n_total) - round(p["t0"] * FPS)
        animado = p.get("an")
        if not animado:
            area = areas[p["archivo"]]
            frs = leer_plano(rutas[p["archivo"]], area, p, n)
            cam = camara(p, n, area[0], area[1])
        sig = planos[q + 1] if q + 1 < len(planos) else None
        nit = []
        dibs = [(d, preparar_dibujo(d, rutas[d["archivo"]])) for d in p.get("dibujos", [])]
        for k in range(n):
            t = p["t0"] + k / FPS
            cx, cy, ancho = (0.0, 0.0, 1.0) if animado else cam[k]
            dx = dy = 0.0
            if p.get("entrada") == "golpe" and k < 6:
                ancho *= 1 - 0.16 * (1 - suave(k / 6))
            if p.get("temblor") and p.get("t_evento") is not None and 0 <= t - p["t_evento"] < 0.3:
                q_ = t - p["t_evento"]
                dx, dy = 22 * (1 - q_ / 0.3) * math.sin(q_ * 75), 16 * (1 - q_ / 0.3) * math.cos(q_ * 90)
            if animado:
                for g_ in p["golpes"]:
                    if 0 <= t - g_ < 0.28:
                        q_ = t - g_
                        dx, dy = dx + 12 * (1 - q_ / 0.28) * math.sin(q_ * 75), dy + 20 * (1 - q_ / 0.28) * math.cos(q_ * 80)
                fr = dibujar_animado(animado, t, (dx, dy), 1 / ancho)
            else:
                esc = W / ancho
                x0 = min(max(cx - ancho / 2, 0), area[0] - ancho)
                alto = ancho * H / W
                y0 = min(max(cy - alto * p.get("sujeto_y", SUJETO_Y), 0), area[1] - alto) if not p.get("entero") else cy - alto * p.get("sujeto_y", SUJETO_Y)
                M = np.array([[esc, 0, (0.5 - x0) * esc - 0.5 + dx], [0, esc, (0.5 - y0) * esc - 0.5 + dy]])
                fr = cv2.warpAffine(frs[min(k, len(frs) - 1)], M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
                if p.get("entero"):
                    arriba, abajo = int((0 - y0) * esc + dy) + 1, int((area[1] - y0) * esc + dy) - 1
                    fo = fondo_de(frs[min(k, len(frs) - 1)])
                    fr[:max(0, arriba)] = fo[:max(0, arriba)]
                    fr[max(0, abajo):] = fo[max(0, abajo):]
                fr = cv2.addWeighted(fr, 1.4, cv2.GaussianBlur(fr, (0, 0), 2.2), -0.4, 0)
            if k % 10 == 5:
                nit.append(float(cv2.Laplacian(cv2.cvtColor(cv2.resize(fr, (270, 480), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY), cv2.CV_64F).var()))
            # látigo: barrido rápido hacia un lado (2 fotogramas del plano que sale y 3 del que entra)
            f = 0.0
            if p.get("entrada") == "latigo" and k < 3:
                f = (0.55, 0.25, 0.08)[k]
            elif sig and sig.get("entrada") == "latigo" and k >= n - 2:
                f = -(0.15, 0.45)[k - (n - 2)]
            if f:
                fr = cv2.warpAffine(fr, np.float32([[1, 0, f * W], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REFLECT)
                fr = cv2.blur(fr, (max(3, int(abs(f) * 260)), 1))
            fr = fr.copy()
            fa = p.get("flecha")
            if fa and t - p["t0"] >= fa.get("espera", 0.12):
                u = t - p["t0"] - fa.get("espera", 0.12)
                px = (fa["x"] * area[0] - x0) * esc
                py = (fa["y"] * area[1] - y0) * esc
                h_, w_ = fl.shape[:2]
                cae = -260 * (1 - suave(u / 0.14))
                _pegar(fr, fl, int(px - w_ / 2), int(py - h_ + cae + 12 * math.sin(u * 13)))
            for d, vs in dibs:                 # carta u otra imagen encima de la partida
                if t < d["t"]:
                    continue
                im = vs[sum(t >= m["t"] for m in d["marcas"])]
                u = t - d["t"]
                e = d["ancho"][0] + (d["ancho"][-1] - d["ancho"][0]) * float(suave(u / d.get("crece", 0.5)))
                if d.get("palabra") and u < 0.16:
                    e *= 0.35 + 0.75 * u / 0.12 if u < 0.12 else 1.1 - 0.1 * (u - 0.12) / 0.04
                g = cv2.resize(im, None, fx=e / im.shape[1], fy=e / im.shape[1], interpolation=cv2.INTER_AREA)
                _pegar(fr, g, int(d.get("x", W / 2) + dx) - g.shape[1] // 2, int(d["y"] + dy) - g.shape[0] // 2)
            for m, im in zip(memes, ims):
                if m["t0"] <= t < m["t1"] and m.get("mascota"):        # el girasol sube desde abajo y se apoya en el borde
                    u = (t - m["t0"]) / 0.16
                    sube = 1.0 if u >= 1.4 else (1.06 * float(suave(u)) if u < 1 else 1.06 - 0.06 * (u - 1) / 0.4)
                    _pegar(fr, im, int(m.get("x", W / 2)) - im.shape[1] // 2, H - int(im.shape[0] * sube) + max(0, int(8 * math.sin((t - m["t0"]) * 9))))
                elif m["t0"] <= t < m["t1"]:
                    u = (t - m["t0"]) / 0.12
                    e = 1.0 if u >= 1.6 else (0.5 + 0.6 * u if u < 1 else 1.1 - 0.1 * (u - 1) / 0.6)
                    g = cv2.resize(im, None, fx=e, fy=e, interpolation=cv2.INTER_AREA if e < 1 else cv2.INTER_LINEAR)
                    _pegar(fr, g, W // 2 - g.shape[1] // 2, m["y"] - g.shape[0] // 2)
            if lg is not None:
                _pegar(fr, lg, W - lg.shape[1] - 30, 30)
            enc.stdin.write(fr.tobytes())
            hechos += 1
        nitidez.append(round(float(np.median(nit)), 1) if nit else None)
        log(f"  plano {q + 1}/{len(planos)}: {p['archivo']} {p['src0']:.2f}-{p['src1']:.2f} s · {p['accion']}")
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("ffmpeg no pudo codificar el vídeo.")
    return {"fotogramas": hechos, "nitidez": nitidez}


# ----------------------------------------------------------------------- subtítulos ---

def bloques_de(frase: dict, tabla: dict) -> list[dict]:
    """Bloques de 1 a 3 palabras; se corta en la puntuación. «escribir» cambia lo dicho por lo que se escribe («pe uve zeta» → «PvZ»)."""
    ws = [dict(w) for w in frase["palabras"]]
    cambios = {"pe uve zeta": "PvZ", **(tabla.get("escribir") or {})}
    for dicho, escrito in cambios.items():
        d = [norm(x) for x in dicho.split()]
        k = 0
        while k + len(d) <= len(ws):
            if [norm(w["texto"]) for w in ws[k:k + len(d)]] == d:
                cola = re.search(r"[.,;:!?…]*$", ws[k + len(d) - 1]["texto"]).group(0)
                ws[k:k + len(d)] = [{"texto": escrito + cola, "ini": ws[k]["ini"], "fin": ws[k + len(d) - 1]["fin"], "tal_cual": True}]
            k += 1
    # reparto con menos cortes feos: que un bloque no acabe en una palabra de enlace ni queden palabras sueltas
    flojas = {"de", "a", "y", "o", "que", "se", "el", "la", "los", "las", "un", "una", "en", "le", "por", "tu", "tus", "ni", "pero", "es", "te", "cuando", "mientras", "algo"}
    n = len(ws)
    mejor = [(0.0, 0)] + [(1e9, 0)] * n
    for j in range(1, n + 1):
        for i in range(max(0, j - 3), j):
            b = ws[i:j]
            largo = len(" ".join(x["texto"] for x in b).strip(".,;:"))
            if len(b) > 1 and (largo > 16 or any(re.search(r"[.,;:!?…]$", x["texto"]) for x in b[:-1])):
                continue
            coste = mejor[i][0] + 1 + (2.5 if norm(b[-1]["texto"]) in flojas else 0) + (0.6 if largo < 4 else 0)
            if coste < mejor[j][0]:
                mejor[j] = (coste, i)
    out, j = [], n
    while j:
        out.insert(0, ws[mejor[j][1]:j])
        j = mejor[j][1]
    return [{"ini": b[0]["ini"], "fin": b[-1]["fin"], "palabras": b} for b in out if b]


def _escrito(w: dict) -> str:
    s = re.sub(r"[.,;:…\"«»]+", "", w["texto"])
    return s if w.get("tal_cual") else s.upper()


def hacer_ass(tabla: dict, voz: dict, total: float, destino: Path) -> list[dict]:
    from pipeline.comun import cargar_yaml
    from pipeline.editor import _ajustar, _ass_color, _t
    aj = cargar_yaml("ajustes.yaml")
    color = _ass_color(tabla.get("color_clave", "#FFE27A"))
    blanco = _ass_color("#FFFFFF")
    limpia = tabla.get("subtitulos", "completa") == "limpia"
    todos = []
    for f in voz["frases"]:
        fr = tabla["frases"][f["i"]]
        clave = norm(fr.get("clave", ""))
        ver = {clave} | {norm(x) for x in fr.get("mostrar", [])}         # en «limpia»: palabras que hacen salir su bloque
        for b in bloques_de(f, tabla):
            tiene = any(norm(w["texto"]) == clave for w in b["palabras"]) and clave
            if limpia and f["i"] > 0 and (fr.get("sin_subtitulo") or not any(norm(w["texto"]) in ver - {""} for w in b["palabras"])):
                continue
            todos.append({"ini": b["ini"], "fin": b["fin"], "texto": " ".join(_escrito(w) for w in b["palabras"]), "n": len(b["palabras"]), "y": fr.get("sub_y", SUB_Y),
                          "ass": " ".join((f"{{\\c{color}}}{_escrito(w)}{{\\c{blanco}}}" if clave and norm(w["texto"]) == clave else _escrito(w)) for w in b["palabras"])})
    if todos:
        todos[0]["ini"] = 0.0
    lin = []
    for k, b in enumerate(todos):
        sig = todos[k + 1]["ini"] if k + 1 < len(todos) else total
        b["fin"] = round(sig if sig - b["fin"] < 0.45 else b["fin"] + 0.15, 3)
        aju = _ajustar(b["texto"], SUB_TAM, aj, SUB_ANCHO)
        pop = "{\\fscx80\\fscy80\\t(0,70,\\fscx106\\fscy106)\\t(70,120,\\fscx100\\fscy100)}" if not aju else ""
        # la letra del canal no tiene minúsculas: la «v» de PvZ se dibuja más pequeña
        b["ass"] = b["ass"].replace("PvZ", "P{\\fscx72\\fscy72}v{\\fscx100\\fscy100}Z")
        lin.append(f"Dialogue: 1,{_t(b['ini'])},{_t(b['fin'])},Voz,,0,0,0,,{{\\an5\\pos({W // 2},{b['y']})}}{pop}{aju}{b['ass']}")
    destino.write_text(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Voz,{aj['subtitulos']['fuente']},{SUB_TAM},{blanco},{blanco},{_ass_color('#000000')},&H00000000,0,0,0,0,100,100,0,0,1,11,0,5,60,60,0,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
""" + "\n".join(lin) + "\n", encoding="utf-8")
    return todos


# --------------------------------------------------------------------------- mezcla ---

def mezclar(voz: dict, planos: list[dict], memes: list[dict], rutas: dict, musica: str | None, total: float, tmp: Path, final: dict | None = None) -> dict:
    n = round(total * SR)
    mix = np.zeros((n, 2), np.float32)

    def poner(x, t, g=1.0):
        a = max(0, round(t * SR))
        x = x[: max(0, n - a)]
        mix[a:a + len(x)] += (x if x.ndim == 2 else x[:, None]) * g

    v = leer_audio(voz["archivo"])
    poner(v, 0)
    sonidos = []

    def efecto(nombre, t, db, motivo, dura=1.6):
        from pipeline.editor import analizar_golpe
        if nombre not in rutas:
            return
        g = analizar_golpe(rutas[nombre])["ancla"]
        x = leer_audio(rutas[nombre], 2)[: int(dura * SR)]
        pico = float(np.abs(x).max()) if len(x) else 0
        if pico < 1e-4:
            return
        f = min(len(x), int(0.25 * SR))
        x[-f:] *= np.linspace(1, 0, f, dtype=np.float32)[:, None]
        ini = t - g
        if ini < 0:
            x, ini = x[int(-ini * SR):], 0.0
        poner(x, ini, 10 ** (db / 20) / pico)
        sonidos.append({"sonido": nombre, "t": round(t, 2), "motivo": motivo})

    for p in planos:
        for s in p.get("sonidos", []):
            if s.get("t") is not None:
                efecto(s["archivo"], s["t"], s.get("db", -11), p["accion"])
                continue
            t = p["t_evento"] if s.get("en", "evento") == "evento" and p.get("t_evento") is not None else p["t0"]
            efecto(s["archivo"], t + s.get("mas", 0.0), s.get("db", -11), p["accion"])
        if p.get("sonido_juego") and p.get("t_evento") is not None and inspeccionar(rutas[p["archivo"]])["audio"]:   # el golpe tal como suena en la partida
            x = leer_audio(rutas[p["archivo"]], 2, max(0, p["evento_s"] - 0.1), 0.8)
            pico = float(np.abs(x).max()) if len(x) else 0
            if pico > 0.01:
                env = np.minimum(1, np.minimum(np.arange(len(x)) / (0.03 * SR), (len(x) - np.arange(len(x))) / (0.3 * SR)))
                poner(x * env[:, None].astype(np.float32), p["t_evento"] - 0.1, 10 ** (-13 / 20) / pico)
                sonidos.append({"sonido": "sonido de la partida", "t": round(p["t_evento"], 2), "motivo": p["accion"]})
    if final:
        efecto(final["archivo"], voz["dur"] + final.get("tras", 0.05), final.get("db", -5), "cierre", final["dura"] + 0.6)
    for m in memes:
        if m.get("sonido"):
            efecto(m["sonido"], m["t0"], -10, "meme", m["t1"] - m["t0"] + 0.3)
    res = {"sonidos": sonidos, "musica": Path(musica).name if musica else None}
    if musica:
        x = leer_audio(musica, 2, None, total + 3)
        fuerte = np.where(np.abs(x).max(axis=1) > 0.01)[0]
        x = x[fuerte[0] if len(fuerte) else 0:][:n]
        escribir_wav(x, tmp / "musica.wav")
        lv, _ = volumen(voz["archivo"])
        lm, _ = volumen(tmp / "musica.wav")
        poner(x, 0, 10 ** ((lv - MUSICA_BAJO_VOZ_DB - lm) / 20))
        res["musica_bajo_voz_db"] = MUSICA_BAJO_VOZ_DB
    f = int(0.02 * SR)
    mix[-f:] *= np.linspace(1, 0, f, dtype=np.float32)[:, None]
    escribir_wav(mix, tmp / "mezcla.wav")
    lu, _ = volumen(tmp / "mezcla.wav")
    ganancia, techo = LUFS - lu, -1.6
    for _ in range(5):          # se ajusta midiendo el resultado ya comprimido en AAC
        ejecutar(["ffmpeg", "-y", "-v", "error", "-i", tmp / "mezcla.wav", "-af",
                  f"volume={ganancia:.2f}dB,aresample=192000,alimiter=limit={10 ** (techo / 20):.4f}:attack=3:release=60:level=disabled,aresample={SR}",
                  "-c:a", "aac", "-b:a", "192k", tmp / "audio.m4a"])
        i, pk = volumen(tmp / "audio.m4a")
        if abs(i - LUFS) <= 0.4 and pk <= PICO_MAX - 0.1:
            break
        ganancia += LUFS - i
        if pk > PICO_MAX - 0.1:
            techo -= pk - PICO_MAX + 0.2
    res.update(lufs=i, pico=pk, archivo=str(tmp / "audio.m4a"))
    return res


# ------------------------------------------------------------------- registro de memes ---

def leer_registro() -> dict:
    return leer_json(REGISTRO_MEMES) if REGISTRO_MEMES.exists() else {"usados": [], "bloqueados": []}


def problemas_memes(memes: list[dict], archivo: str, registro: dict, ultimos: int = 8) -> list[str]:
    mal = [f"{m['archivo']} dura {m['t1'] - m['t0']:.2f} s (entre 0,8 y 1,2)" for m in memes if m.get("mascota") and not 0.78 <= m["t1"] - m["t0"] <= 1.22]
    if sum(bool(m.get("mascota")) for m in memes) > 1:
        mal.append("el girasol sale más de una vez")
    memes = [m for m in memes if not m.get("mascota")]          # la mascota es fija del canal: no cuenta como meme repetido
    if len(memes) > 2:
        mal.append(f"hay {len(memes)} memes (máximo 2)")
    otros = [u for u in registro["usados"] if u["video"] != archivo]
    orden = list(dict.fromkeys(u["video"] for u in otros))[-ultimos:]
    recientes = {u["meme"]: u["video"] for u in otros if u["video"] in orden}
    for m in memes:
        if m["t1"] - m["t0"] >= 1.2:
            mal.append(f"{m['archivo']} dura {m['t1'] - m['t0']:.2f} s (menos de 1,2)")
        if m["archivo"] in recientes:
            mal.append(f"{m['archivo']} ya salió en {recientes[m['archivo']]} (últimos {ultimos} Shorts)")
        for b in registro.get("bloqueados", []):
            if b["contiene"] in m["archivo"] and len(set(b.get("shorts_desde_entonces", [])) - {archivo}) < b["durante_shorts"]:
                mal.append(f"{m['archivo']}: «{b['contiene']}» está fuera durante {b['durante_shorts']} Shorts")
    return mal


def apuntar_memes(memes: list[dict], archivo: str, prueba: bool) -> None:
    from datetime import date
    r = leer_registro()
    r["usados"] = [u for u in r["usados"] if u["video"] != archivo]
    r["usados"] += [{"video": archivo, "fecha": date.today().isoformat(), "meme": m["archivo"], **({"prueba": True} if prueba else {})} for m in memes if not m.get("mascota")]
    if not prueba:
        for b in r.get("bloqueados", []):
            b["shorts_desde_entonces"] = sorted(set(b.get("shorts_desde_entonces", [])) | {archivo})
    texto = json.dumps(r, ensure_ascii=False, indent=1)
    texto = re.sub(r"\{\s+\"video\": ([^{}]*?)\s+\}", lambda m: '{"video": ' + re.sub(r"\s*\n\s*", " ", m.group(1)) + "}", texto)
    REGISTRO_MEMES.write_text(texto + "\n", encoding="utf-8")


# ------------------------------------------------------------------ clips ya usados ---

def usados_antes(canal: str, archivo: str, cuantos: int = 5) -> list[tuple[str, str, float, float]]:
    """(Short, vídeo, inicio, fin) de los últimos Shorts del canal: tablas nuevas y tramos del sistema antiguo.
    El Short que se está montando no cuenta (una versión nueva del mismo tema se compara con los demás)."""
    nombres = {p.stem for d in ("montajes", "tramos") for p in (RAIZ / d / canal).glob("*.json")} - {archivo}
    nuevos = leer_json(REGISTRO_CLIPS) if REGISTRO_CLIPS.exists() else {}
    out = []
    for s in sorted(nombres)[-cuantos:]:
        v = RAIZ / "tramos" / canal / f"{s}.json"
        if s in nuevos:
            out += [(s, *x) for x in nuevos[s]]
        elif v.exists():
            for e in leer_json(v):
                out.append((s, e["video"], e["inicio"], e["fin"]))
                if e.get("segundo"):
                    out.append((s, e["segundo"]["video"], e["segundo"]["inicio"], e["segundo"]["fin"]))
    return out


def apuntar_clips(planos: list[dict], archivo: str) -> None:
    r = leer_json(REGISTRO_CLIPS) if REGISTRO_CLIPS.exists() else {}
    r[archivo] = [[p["archivo"], round(p["src0"], 2), round(p["src1"], 2)] for p in planos]
    REGISTRO_CLIPS.write_text("{\n" + ",\n".join(f" {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}" for k, v in sorted(r.items())) + "\n}\n",
                              encoding="utf-8")


def repetidos(planos: list[dict], antes: list[tuple]) -> list[str]:
    mal = []
    for a, p in enumerate(planos):
        for q in planos[a + 1:]:
            if p["archivo"] == q["archivo"] and min(p["src1"], q["src1"]) - max(p["src0"], q["src0"]) > 0.05:
                mal.append(f"planos {p['n'] + 1} y {q['n'] + 1} repiten {p['archivo']}")
        for s, v, i, f in antes:
            if v == p["archivo"] and min(p["src1"], f) - max(p["src0"], i) > 0.05:
                mal.append(f"plano {p['n'] + 1}: {v} {p['src0']:.1f}-{p['src1']:.1f} s ya salió en {s}")
    return mal


# ------------------------------------------------------------------------- control ---

def control(video: Path, tabla: dict, voz: dict, planos, total, subs, memes, mezcla, rend, pausas, registro, antes, aperturas, trabajo: Path) -> list[dict]:
    """Lista de comprobación de EDICION, punto 9. Lo que solo se puede juzgar mirando queda como 'mirar'."""
    import cv2
    ch = []

    def c(nombre, ok, detalle="", grave=True):
        ch.append({"nombre": nombre, "estado": "ok" if ok else ("fallo" if grave else "mirar"), "detalle": detalle})

    info = inspeccionar(video)
    d = info["duracion"]
    c("1080x1920 a 30 fps", (info["video"]["ancho"], info["video"]["alto"], round(info["video"]["fps"])) == (W, H, FPS))
    lo, hi = tabla.get("duracion", [18, 24])
    c(f"Duración entre {lo} y {hi} s", lo - 0.05 <= d <= hi + 0.05, f"{d:.2f} s")
    c("La voz empieza antes de 0,3 s", voz["frases"][0]["palabras"][0]["ini"] < 0.3, f"{voz['frases'][0]['palabras'][0]['ini']:.2f} s")
    # cambio de imagen entre fotogramas seguidos
    cap, prev, dif, primero = cv2.VideoCapture(str(video)), None, [], None
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        g = cv2.cvtColor(cv2.resize(fr, (108, 192), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
        if prev is None:
            primero = g
        else:
            dif.append(float(np.abs(g - prev).mean()))
        prev = g
    dif = np.array(dif)
    fuerte = [round(float(k + 1) / FPS, 2) for k in np.where(dif > 18)[0]]
    c("Fotograma 0 con partida (ni vacío ni negro)", float(primero.std()) > 25 and 25 < float(primero.mean()) < 230, f"contraste {primero.std():.0f}")
    c("Cambio fuerte antes de 0,7 s", any(t < 0.7 for t in fuerte) or any(p.get("t_evento", 9) < 0.7 for p in planos), f"cambios medidos: {fuerte[:12]}")
    c("Segundo plano antes de 2 s", len(planos) > 1 and planos[1]["t0"] < 2.0)
    c("Cambio llamativo entre 3,5 y 5 s", any(3.5 <= t <= 5 for t in fuerte) or any(3.5 <= p.get("t_evento", 0) <= 5 for p in planos))
    lejos = [f"plano {p['n'] + 1} («{p['palabra']}») {p['desfase']:+.2f} s" for p in planos if p.get("desfase") is not None and abs(p["desfase"]) > 0.3]
    c("Cada acción cae en su palabra (±0,3 s)", not lejos, "; ".join(lejos))
    nomirado = [p["n"] + 1 for p in planos if not p.get("mirado")]
    c("Fotogramas de cada clip mirados antes de elegirlo", not nomirado, f"sin mirar: {nomirado}" if nomirado else "")
    largos = [f"plano {p['n'] + 1}: {p['dur']:.2f} s" for p in planos if p["dur"] > (VERDE_MAX if p.get("accion_dentro", p.get("evento_s") is not None) else SIN_ACCION_MAX) + 0.02]
    c("Planos ≤ 4 s (≤ 1,5 s sin acción)", not largos, "; ".join(largos))
    borr = [f"plano {k + 1} ({v})" for k, v in enumerate(rend["nitidez"]) if v is not None and v < 150]
    c("Ningún plano borroso", not borr, "; ".join(borr) or f"mínimo {min(v for v in rend['nitidez'] if v is not None)}", grave=False)
    c("Sin menús ni GAME PAUSED", not pausas, "; ".join(pausas))
    rep = repetidos(planos, antes)
    c("Clips sin repetir (ni de los últimos 5 Shorts)", not rep, "; ".join(rep))
    c("Subtítulos de 1 a 3 palabras, entre el 45 % y el 65 % de la altura", all(b["n"] <= 3 for b in subs) and all(0.45 * H <= b["y"] - SUB_TAM / 2 and b["y"] + SUB_TAM / 2 <= 0.65 * H for b in subs))
    c("15 % derecho libre", W / 2 + SUB_ANCHO / 2 <= W * 0.85)
    pm = problemas_memes(memes, tabla["registro"], registro)
    c("Memes: máximo 2, cortos y sin repetir", not pm, "; ".join(pm) or (", ".join(m["archivo"] for m in memes) or "ninguno"))
    sil = [s for s in silencios(voz["archivo"]) if not any(True for p in voz["pausas"])]
    c("Voz sin silencios de más de 0,25 s", not sil, str([[round(x, 2) for x in s] for s in sil]) if sil else "")
    c("Música entre 18 y 22 dB por debajo de la voz", mezcla["musica"] is None or 18 <= mezcla["musica_bajo_voz_db"] <= 22, f"{mezcla.get('musica_bajo_voz_db', '—')} dB")
    i, pk = volumen(video)
    c("Volumen final ≈ -14 LUFS", abs(i - LUFS) <= 1, f"{i:.1f} LUFS")
    c("Pico máximo -1 dBTP", pk <= PICO_MAX + 0.05, f"{pk:.1f} dBTP")
    fs = tabla.get("sonido_final")
    if fs:
        c("Se corta en seco al acabar el sonido final", d - voz["dur"] <= fs.get("tras", 0.05) + fs["dura"] + 0.1, f"{fs['archivo']}, {d - voz['dur']:.2f} s tras la última palabra")
    else:
        c("Termina ≤ 0,3 s tras la última palabra", d - voz["dur"] <= 0.3, f"{d - voz['dur']:.2f} s")
    ult = voz["frases"][-1]["texto"].strip()
    c("Sin pregunta pidiendo comentarios al final", not re.search(r"explico|comentarios|suscr|dime|cuál quieres", ult, re.I), f"última frase: «{ult}»")
    c("Apertura distinta a la de los dos Shorts anteriores", tabla["apertura"] not in aperturas, f"{tabla['apertura']} (antes: {', '.join(aperturas) or '—'})")
    c("Contenido de cada plano y parecido con los dos anteriores", False, "se revisa a ojo con inicio.png y completo.png", grave=False)
    return ch


def aperturas_anteriores(canal: str, archivo: str) -> list[str]:
    nombres = sorted({p.stem for d in ("montajes", "tramos") for p in (RAIZ / d / canal).glob("*.json")} - {archivo})[-2:]
    return [leer_json(ruta_tabla(canal, s))["apertura"] if ruta_tabla(canal, s).exists() else "campo-vacio-con-dibujo" for s in nombres]


def hojas_de_fotogramas(video: Path, base: Path) -> list[Path]:
    a, b = Path(f"{base}-inicio.png"), Path(f"{base}-completo.png")
    ejecutar(["ffmpeg", "-y", "-v", "error", "-t", "3", "-i", video, "-vf", "fps=5,scale=216:-1,tile=5x3", "-frames:v", "1", a])
    ejecutar(["ffmpeg", "-y", "-v", "error", "-i", video, "-vf", "fps=1,scale=216:-1,tile=6x5", "-frames:v", "1", b])
    return [a, b]


def informe(titulo: str, tabla: dict, voz, planos, memes, mezcla, ch, total) -> str:
    malo = [x for x in ch if x["estado"] == "fallo"]
    L = [f"### {titulo} (montaje nuevo): {'❌ FALLO' if malo else '✅ OK, falta mirarlo'}", "", f"Duración {total:.2f} s · voz original {voz['dur_original']} s, " + (f"entera, sin acelerar, con pausas añadidas (segundo, duración): {voz['pausas_puestas']}" if voz.get("entera") else f"recortada a {voz['dur']} s"), ""]
    if voz["quitado"]:
        L += [f"Quitado del final de la voz: {' / '.join(voz['quitado'])}", ""]
    L += ["| Frase | Acción | Archivo y segundo | En el vídeo | Desfase con su palabra |", "|---|---|---|---|---|"]
    for p in planos:
        L.append(f"| {p['frase']} | {p['accion']} | `{p['archivo']}` {p['src0']:.2f}–{p['src1']:.2f} s | {p['t0']:.2f}–{p['t1']:.2f} s | "
                 + (f"«{p['palabra']}» {p['desfase']:+.2f} s |" if p.get("desfase") is not None else "— |"))
    L += ["", "Memes: " + (", ".join(f"{m['archivo']} ({m['t0']:.2f}–{m['t1']:.2f} s)" for m in memes) or "ninguno"),
          "Sonidos: " + (", ".join(f"{s['sonido']} {s['t']} s" for s in mezcla["sonidos"]) or "ninguno") + f" · música {mezcla['musica']}", ""]
    if tabla.get("dudas"):
        L += ["Dudas y tomas que faltan:", *[f"- {x}" for x in tabla["dudas"]], ""]
    L += [f"- {dict(ok='✅', fallo='❌', mirar='👀')[x['estado']]} {x['nombre']}" + (f" ({x['detalle']})" if x["detalle"] else "") for x in ch]
    return "\n".join(L) + "\n"


# -------------------------------------------------------------------------- todo junto ---

def montar(canal: str, cfg: dict, archivo: str, fuente, trabajo: Path) -> dict:
    """Voz → planos → vídeo → sonido → control → hojas. Devuelve {'video', 'hojas', 'md', 'fallo'}."""
    from pipeline import pausas as mod_pausas
    from pipeline.recursos import _buscar
    from pipeline.voz import voz_del_usuario
    tabla = leer_json(ruta_tabla(canal, archivo))
    tabla.setdefault("registro", archivo)
    trabajo.mkdir(parents=True, exist_ok=True)
    tmp = trabajo / "zg"
    tmp.mkdir(exist_ok=True)
    audio = voz_del_usuario({"canal": canal, "archivo": archivo})
    if not audio:
        raise SystemExit(f"Falta la voz voces/{canal}/{archivo}.mp3.")
    log("[voz] ...")
    voz = preparar_voz(tabla, audio, trabajo)
    planos, total = linea_de_tiempo(tabla, voz)
    memes = []
    for m in tabla.get("memes", []):
        f = next(x for x in voz["frases"] if x["i"] == m["frase"])
        w = next(w for w in f["palabras"] if norm(w["texto"]) == norm(m["tras"]))
        t0 = round((w["ini"] + m.get("mas", 0.35)) * FPS) / FPS
        memes.append({**{k: m[k] for k in ("mascota", "zona", "ancho", "x") if k in m}, "archivo": m["archivo"], "sonido": m.get("sonido"), "t0": t0, "t1": round(t0 + m.get("dura", 0.9), 3), "y": m.get("y", 330)})

    log("[recursos] ...")
    rutas, faltan = {}, []
    pedir = [("CLIP", p["archivo"]) for p in planos if not p.get("an")] + [("GIRASOL" if m.get("mascota") else "MEME", m["archivo"]) for m in memes] \
        + [("IMAGEN", d["archivo"]) for p in planos for d in p["dibujos"]] + ([("SONIDO", tabla["sonido_final"]["archivo"])] if tabla.get("sonido_final") else []) + [("SONIDO", m["sonido"]) for m in memes if m["sonido"]] \
        + [("SONIDO", s["archivo"]) for p in planos for s in p.get("sonidos", [])] + [("LOGO", tabla.get("logo", "pvz-1.png"))]
    for campo, nombre in dict.fromkeys(pedir):
        r, _ = _buscar(fuente, cfg, campo, nombre, trabajo / "recursos")
        if r:
            rutas[nombre] = str(r)
        else:
            faltan.append(f"{campo} {nombre}")
    if faltan:
        raise SystemExit(f"Faltan en Drive: {', '.join(faltan)}. No se pone relleno: hay que decírselo al usuario.")
    mus = tabla.get("musica") or cfg.get("musica_archivo")
    musica = fuente.descargar(f"{cfg['carpeta']}/recursos/{cfg['recursos']['musica']}", mus, trabajo / "recursos") if mus else None

    log("[clips] pausas y menús ...")
    os.environ.setdefault("OMP_THREAD_LIMIT", "1")      # varios lectores de texto a la vez: cada uno con un solo hilo, o se estorban
    areas, mal = {}, []
    from concurrent.futures import ThreadPoolExecutor
    de_video = [p for p in planos if not p.get("an")]
    for p in de_video:
        if p["archivo"] not in areas:
            areas[p["archivo"]] = tuple((tabla.get("areas") or {}).get(p["archivo"]) or ()) or area_util(rutas[p["archivo"]], p["src0"])
            log(f"  área de juego de {p['archivo']}: {areas[p['archivo']]}")
    with ThreadPoolExecutor(2) as ex:
        for p, m in zip(de_video, ex.map(lambda p: mod_pausas.revisar_tramo(Path(rutas[p["archivo"]]), p["src0"], p["src1"]), de_video)):
            if m:
                mal.append(f"plano {p['n'] + 1}: {m[0]['texto']!r}")

    log("[montaje] ...")
    subs = hacer_ass(tabla, voz, total, tmp / "subtitulos.ass")
    rend = renderizar(planos, total, rutas, areas, memes, rutas.get(tabla.get("logo", "pvz-1.png")), tmp / "subtitulos.ass", tmp / "mudo.mp4")
    mezcla = mezclar(voz, planos, memes, rutas, str(musica) if musica else None, total, tmp, tabla.get("sonido_final"))
    video = trabajo / "short.mp4"
    ejecutar(["ffmpeg", "-y", "-v", "error", "-i", tmp / "mudo.mp4", "-i", mezcla["archivo"], "-map", "0:v", "-map", "1:a", "-c", "copy", "-t", f"{total:.4f}",
              "-movflags", "+faststart", video])

    log("[calidad] ...")
    ch = control(video, tabla, voz, planos, total, subs, memes, mezcla, rend, mal, leer_registro(), usados_antes(canal, archivo), aperturas_anteriores(canal, archivo), trabajo)
    titulo = f"{cfg['prefijo_release']}-{archivo}"
    md = informe(titulo, tabla, voz, planos, memes, mezcla, ch, total)
    guardar_json({"planos": planos, "subtitulos": subs, "memes": memes, "mezcla": mezcla, "control": ch, "areas": areas, "nitidez": rend["nitidez"]}, trabajo / "montaje.json")
    fallo = any(x["estado"] == "fallo" for x in ch)
    if not fallo:
        apuntar_memes(memes, tabla["registro"], bool(tabla.get("prueba")))
        apuntar_clips(de_video, archivo)
    return {"video": video, "hojas": hojas_de_fotogramas(video, trabajo / "hoja"), "md": md, "fallo": fallo, "titulo": titulo, "prueba": bool(tabla.get("prueba"))}
