"""Genera los guiones .txt de GTA Comparaciones a partir de config/comparaciones-gta.yaml.

Uso:  python pipeline/generar_guiones.py [--salida guiones/gta-comparaciones]
Cada guion = una comparación = un Short, con la estructura de los Shorts de referencia:
  gancho (3 planos rápidos; con voz si gancho_con_voz) -> un plano por juego en orden III, Vice City, SA, IV, V -> GTA VI al final.
Los planos de los juegos no llevan voz (solo logo, efectos, sonidos meme y música), como en las referencias.
Sonidos meme: los de "sonidos" de cada comparación o, si no hay, uno de "memes_por_defecto" (elegido según el id).

Con voz grabada (voces/gta-comparaciones/<id>.mp3 y su transcripción <id>.palabras.json, que hace el workflow
"Transcribir voces"), el guion se ajusta a la voz: cada juego empieza justo cuando se nombra ("En GTA 3...", "En Vice City..."),
el gancho dura lo que la pregunta del principio, y cada clip se acelera o frena para llenar su tramo de voz.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import unicodedata
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import CONFIG, RAIZ, cargar_yaml, log

ORDEN = ["gta-1", "gta-3", "vice-city", "san-andreas", "gta-4", "gta-5", "gta-6"]
NOMBRES = {"gta-1": "GTA 1", "gta-3": "GTA III", "vice-city": "VICE CITY", "san-andreas": "SAN ANDREAS", "gta-4": "GTA IV", "gta-5": "GTA V", "gta-6": "GTA VI"}
SALIDA_DEFECTO = RAIZ / "guiones" / "gta-comparaciones"
VOCES = RAIZ / "voces" / "gta-comparaciones"
# cómo se nombra cada juego en la voz (palabras ya normalizadas: minúsculas, sin tildes ni signos)
MENCIONES = {
    "gta-1": [("gta", "1"), ("gta", "uno"), ("gta", "i")],
    "gta-3": [("gta", "3"), ("gta", "iii"), ("gta", "tres"), ("2001",)],
    "vice-city": [("vice", "city"), ("bic", "city"), ("vais", "city"), ("vicecity",), ("city",)],
    "san-andreas": [("andreas",), ("andres",)],
    "gta-4": [("gta", "4"), ("gta", "iv"), ("gta", "cuatro")],
    "gta-5": [("gta", "5"), ("gta", "v"), ("gta", "cinco")],
    "gta-6": [("gta", "6"), ("gta", "vi"), ("gta", "seis")],
}
VEL_MIN, VEL_MAX = 0.6, 1.6   # con voz: el clip se frena o acelera para llenar su tramo, sin pasar de aquí
VEL_COMODA = 0.85             # por debajo de esto, antes de frenar más se aprovecha el gameplay hasta el siguiente juego


def _t(x: float) -> str:
    return f"{x:05.1f}"


def velocidad_de(dur: float, aj: dict) -> float:
    """Clips largos más rápidos (velocidades: [[desde_s, x], ...], la última que se cumpla)."""
    vel = 1.0
    for desde, x in aj.get("velocidades") or []:
        if dur > desde:
            vel = float(x)
    return vel


def _escalar_en(sonido: str, vel: float) -> str:
    """en= se escribe en segundos del gameplay; con el clip acelerado, el momento llega antes."""
    if vel == 1.0:
        return sonido
    return re.sub(r"en=(\d+(?:\.\d+)?)", lambda m: f"en={float(m.group(1)) / vel:.1f}", sonido)


def sonidos_de(c: dict, juego: str, dur: float, aj: dict, vel: float = 1.0) -> list[str]:
    """Sonidos meme de un juego: los de la comparación o uno por defecto (a mitad de la escena aprox.).
    dur = duración en el Short (ya acelerada); los en= de la comparación van en segundos del gameplay."""
    propios = (c.get("sonidos") or {})
    if juego in propios:
        return [_escalar_en(x, vel) for x in (propios[juego] or [])]
    pool = (aj.get("memes_por_defecto") or {}).get(juego) or []
    if not pool:
        return []
    k = int(hashlib.sha1(f"{c['id']}:{juego}".encode()).hexdigest(), 16) % len(pool)
    en = round(dur * aj.get("memes_en_fraccion", 0.45), 1)
    return [f"{pool[k]} en={en:g}"]


def _norm(w: str) -> str:
    w = unicodedata.normalize("NFD", w.lower())
    return "".join(ch for ch in w if ch.isalnum() and not unicodedata.combining(ch))


def leer_voz(id_: str, carpeta: Path = VOCES) -> list[dict] | None:
    p = carpeta / f"{id_}.palabras.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def juegos_de(c: dict) -> list[str]:
    """Juegos de una comparación, en orden cronológico. Puede faltar alguno (ej. GTA III no tiene tele), pero
    hacen falta al menos 5 y GTA VI siempre que exista va el último."""
    js = [j for j in ORDEN if j in c["ventanas"]]
    if c.get("formato") == "duelo":  # dos juegos cara a cara (ej. GTA 1 vs GTA 6)
        if len(js) != 2:
            raise ValueError(f"{c['id']}: un duelo lleva 2 juegos ({js})")
        return js
    if len(js) < 5:
        raise ValueError(f"{c['id']}: solo {len(js)} juegos ({js}); hacen falta al menos 5")
    return js


def gancho_de(c: dict) -> list[str]:
    """Clips del gancho: los indicados o los 3 juegos más modernos que tenga la comparación."""
    if c.get("hook_clips"):
        return c["hook_clips"]
    js = list(reversed(juegos_de(c)))
    return (js * 2)[:3]  # en un duelo: VI, 1, VI (el segundo plano del VI sale de otro momento del clip)


def tema_de(c: dict) -> str:
    if c.get("formato") == "duelo":
        return f"{c['titulo']}: " + " vs ".join(NOMBRES[j] for j in juegos_de(c))
    return f"{c['titulo']} en cada GTA"


def inicio_gancho(c: dict, clips: list[str], n: int, gd: float, desp: float) -> float:
    """Dónde empieza el plano n del gancho dentro de la ventana de su juego (si el juego se repite, del final)."""
    ini, dur = c["ventanas"][clips[n]]
    if clips[n] in clips[:n]:
        return round(ini + max(0.0, dur - gd - 0.2), 2)
    return ini + min(desp, max(0.0, dur - gd))


def cortes_por_voz(palabras: list[dict], juegos: list[str] = ORDEN[1:]) -> list[float]:
    """Segundo en que empieza cada juego: la frase en la que se nombra, un poco antes."""
    n = [_norm(w["texto"]) for w in palabras]
    cortes, desde = [], 0
    for juego in juegos:
        hallado = None
        for i in range(desde, len(n)):
            if any(tuple(n[i:i + len(m)]) == m for m in MENCIONES[juego]):
                hallado = i
                break
        if hallado is None:
            raise ValueError(f"No encuentro en la voz dónde se nombra {NOMBRES[juego]} (después de la palabra {desde}).")
        k = hallado  # se incluyen las palabras pegadas justo antes ("Y en GTA 6")
        while k > desde and hallado - k < 3 and palabras[k]["inicio"] - palabras[k - 1]["fin"] < 0.25:
            k -= 1
        ini = palabras[k]["inicio"]
        previo = palabras[k - 1]["fin"] if k > 0 else 0.0
        cortes.append(round(max(previo, ini - 0.12), 1))
        desde = hallado + 1
    return cortes


def meme_en_pausa(palabras: list[dict], a: float, b: float) -> float:
    """Segundo (relativo a la escena a-b) de la pausa más larga de la voz en ese tramo: ahí suena el meme."""
    dentro = [w for w in palabras if a <= w["inicio"] < b]
    huecos = [(w2["inicio"] - w1["fin"], w1["fin"]) for w1, w2 in zip(dentro, dentro[1:])]
    if dentro:
        huecos.append((b - dentro[-1]["fin"], dentro[-1]["fin"]))
    if not huecos:
        return round((b - a) * 0.45, 1)
    tardios = [h for h in huecos if h[1] - a >= 0.4 * (b - a)]   # mejor en la segunda mitad, tras el chiste
    return round(max(0.0, max(tardios or huecos)[1] - a), 1)


def generar_con_voz(c: dict, aj: dict, palabras: list[dict]) -> str:
    # voz_cortes (en la comparación): segundos en que empieza cada juego, si se nombran de otra forma
    # ("Un año después...", "llega CJ en 2004...") y no se pueden detectar solos
    juegos = juegos_de(c)
    cortes = [float(x) for x in c["voz_cortes"]] if c.get("voz_cortes") else cortes_por_voz(palabras, juegos)
    fin_total = round(palabras[-1]["fin"] + 1.0, 1)
    limites = cortes + [fin_total]
    escenas = []
    hook_clips = gancho_de(c)
    gd = round(cortes[0] / len(hook_clips), 2)
    for n, juego in enumerate(hook_clips):
        ini_g = inicio_gancho(c, hook_clips, n, gd, aj["gancho_desplazamiento_s"])
        a, b = round(n * gd, 2), (round((n + 1) * gd, 2) if n + 1 < len(hook_clips) else cortes[0])
        escenas.append((a, b, f"GANCHO {n + 1}", None, (ini_g, ini_g + (b - a), 1.0), []))
    for k, juego in enumerate(juegos):
        a, b = limites[k], limites[k + 1]
        ini, dur = c["ventanas"][juego]
        if dur / (b - a) < VEL_COMODA and k + 1 < len(juegos) and not c.get("sin_ampliar"):
            # la voz de este juego dura más que su clip: se usa el gameplay hasta justo antes del siguiente juego
            siguiente = c["ventanas"][juegos[k + 1]][0]
            if c.get("video") and siguiente > ini + dur:
                dur = min(round(siguiente - 0.2 - ini, 2), round((b - a) * VEL_COMODA, 2))
        vel = round(min(VEL_MAX, max(VEL_MIN, dur / (b - a))), 2)
        if (b - a) * vel > dur + 0.05:
            # no hay gameplay suficiente ni a x0.6: más lento antes que meter imágenes del juego siguiente
            vel = round(dur / (b - a), 2)
        propios = c.get("sonidos") or {}
        if juego in propios:
            sonidos = [_escalar_en(x, vel) for x in (propios[juego] or [])]
        else:
            sonidos = [re.sub(r"en=[\d.]+", f"en={meme_en_pausa(palabras, a, b):g}", x) for x in sonidos_de(c, juego, b - a, aj)]
        escenas.append((a, b, NOMBRES[juego], juego, (ini, ini + (b - a) * vel, vel), sonidos))
    L = [f"ARCHIVO: {c['id']}", f"TEMA: {tema_de(c)}", "FORMATO: 9:16", f"DURACION: {round(fin_total)}s",
         *([f"ENCUADRE: {c['encuadre_x']:g}"] if c.get("encuadre_x") is not None else []),
         f"# Ajustado a la voz grabada voces/gta-comparaciones/{c['id']}.mp3", ""]
    for a, b, nombre, juego, (ci, cf, vel), sonidos in escenas:
        L.append(f"[{a:06.2f}-{b:06.2f}] {nombre}")
        texto = " ".join(w["texto"] for w in palabras if a <= w["inicio"] < b or (b == fin_total and w["inicio"] >= b))
        if texto:
            L.append(f"VOZ: {texto}")
        if juego:
            L.append(f"JUEGO: {juego}")
        L.append(f"CLIP: {c['video']} inicio={ci:.2f} fin={cf:.2f}" + (f" velocidad={vel:g}" if vel != 1.0 else ""))
        L.extend(f"SONIDO: {x}" for x in sonidos)
        L.append("")
    return "\n".join(L)


def generar(c: dict, aj: dict, carpeta_voces: Path = VOCES) -> str:
    palabras = leer_voz(c["id"], carpeta_voces)
    if palabras:
        return generar_con_voz(c, aj, palabras)
    juegos = juegos_de(c)
    gd, gdesp = aj["gancho_duracion_s"], aj["gancho_desplazamiento_s"]
    hook = c["hook"]
    clips_gancho = gancho_de(c)
    escenas, t = [], 0.0
    con_voz = aj.get("gancho_con_voz", True)
    for n, (frase, juego) in enumerate(zip(hook, clips_gancho), 1):
        ini_g = inicio_gancho(c, clips_gancho, n - 1, gd, gdesp)
        escenas.append((t, t + gd, f"GANCHO {n}", None, frase if con_voz else "", (ini_g, ini_g + gd, 1.0), []))
        t += gd
    for juego in juegos:
        ini, dur = c["ventanas"][juego]
        vel = velocidad_de(dur, aj)
        d = round(dur / vel, 1)
        escenas.append((t, t + d, NOMBRES[juego], juego, "", (ini, ini + dur, vel), sonidos_de(c, juego, d, aj, vel)))
        t += d
    total = round(t)
    L = [f"ARCHIVO: {c['id']}", f"TEMA: {tema_de(c)}", "FORMATO: 9:16", f"DURACION: {total}s",
         *([f"ENCUADRE: {c['encuadre_x']:g}"] if c.get("encuadre_x") is not None else []), ""]
    for a, b, nombre, juego, voz, (ci, cf, vel), sonidos in escenas:
        L.append(f"[{_t(a)}-{_t(b)}] {nombre}")
        if voz:
            L.append(f"VOZ: {voz}")
        if juego:
            L.append(f"JUEGO: {juego}")
        L.append(f"CLIP: {c['video']} inicio={ci:.1f} fin={cf:.1f}" + (f" velocidad={vel:g}" if vel != 1.0 else ""))
        L.extend(f"SONIDO: {x}" for x in sonidos)
        L.append("")
    return "\n".join(L)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--salida", default=str(SALIDA_DEFECTO))
    p.add_argument("--tabla", default="comparaciones-gta.yaml")
    a = p.parse_args(argv)
    datos = cargar_yaml(a.tabla)
    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    for c in datos["comparaciones"]:
        ruta = salida / f"{c['id']}.txt"
        ruta.write_text(generar(c, datos["ajustes"]), encoding="utf-8")
        log(f"{ruta.relative_to(RAIZ) if ruta.is_relative_to(RAIZ) else ruta}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
