"""Banda sonora de un episodio largo: música original sintetizada por temas, efectos de sonido y voz.

Uso:  python largos/audio.py info.json carpeta_voz salida.wav [--sfx DIR_EFECTOS]
info.json (de render.js --info): {total, tiempos:{planos:[{inicio,dur}]}, eventos:[{t,sfx,vol}], musica:[{desde,hasta,tema}]}
La voz son los plano-NNN.mp3 de voz_largo.py. Si --sfx apunta a una carpeta con efectos (p. ej. los de Drive),
se usan para los nombres del mapa EFECTOS_ARCHIVO; si no, se sintetizan.
Salida: WAV estéreo 48 kHz sin normalizar (la sonoridad final se ajusta con ffmpeg loudnorm al montar).
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np

SR = 48000
RNG = np.random.default_rng(7)


# ============================================================================ utilidades
def leer_audio(ruta: Path) -> np.ndarray:
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()


def env(n, a=0.005, d=0.1, s=0.6, r=0.2, dur=None):
    """ADSR en muestras para una nota de n muestras."""
    a_, d_, r_ = int(a * SR), int(d * SR), int(r * SR)
    e = np.ones(n) * s
    a_ = min(a_, n)
    e[:a_] = np.linspace(0, 1, a_, endpoint=False)
    d_end = min(n, a_ + d_)
    e[a_:d_end] = np.linspace(1, s, d_end - a_, endpoint=False)
    if r_ > 0 and n > r_:
        e[-r_:] *= np.linspace(1, 0, r_)
    return e


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lp_rapido(x, corte):
    """Paso bajo aproximado por media móvil (rápido)."""
    k = max(1, int(SR / corte / 2))
    if k <= 1:
        return x
    c = np.cumsum(np.concatenate([[0], x]))
    y = (c[k:] - c[:-k]) / k
    return np.concatenate([x[:k - 1], y])


# ============================================================================ instrumentos
def piano(m, dur, vel=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = hz(m)
    x = sum(np.sin(2 * np.pi * f * k * t) * (0.6 ** (k - 1)) * np.exp(-t * (2.2 + k * 1.3)) for k in range(1, 6))
    return x * env(n, 0.003, 0.05, 1, min(0.25, dur * 0.4)) * vel * 0.5


def campana(m, dur, vel=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = hz(m)
    mod = np.sin(2 * np.pi * f * 3.5 * t) * 2.2 * np.exp(-t * 4)
    return np.sin(2 * np.pi * f * t + mod) * np.exp(-t * 3.2) * env(n, 0.002, 0.05, 1, 0.1) * vel * 0.35


def pluck(m, dur, vel=0.5, brillo=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = hz(m)
    x = sum(np.sin(2 * np.pi * f * k * t) * (brillo ** (k - 1)) * np.exp(-t * (3 + k * 2.5)) for k in range(1, 7))
    return x * env(n, 0.001, 0.05, 1, 0.08) * vel * 0.45


def pad(ms, dur, vel=0.3, corte=1200):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for m in ms:
        f = hz(m)
        for det in (-0.12, 0, 0.11):
            fr = f * 2 ** (det / 12)
            ph = RNG.uniform(0, 1)
            x += 2 * ((fr * t + ph) % 1) - 1      # sierra
    x = lp_rapido(lp_rapido(x, corte), corte)
    return x / (len(ms) * 3) * env(n, min(0.6, dur * 0.3), 0.2, 0.9, min(0.8, dur * 0.3)) * vel


def bajo(m, dur, vel=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = hz(m)
    x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)
    return x * env(n, 0.005, 0.1, 0.7, 0.08) * vel * 0.5


def bombo(vel=0.8):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * vel


def caja(vel=0.5):
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    return (RNG.uniform(-1, 1, n) * 0.7 + np.sin(2 * np.pi * 190 * t) * 0.4) * np.exp(-t * 18) * vel


def charles(vel=0.25):
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    x = RNG.uniform(-1, 1, n)
    x = x - lp_rapido(x, 3000)
    return x * np.exp(-t * 60) * vel


def poner(dst, x, t0, vol=1.0):
    i = int(t0 * SR)
    if i >= len(dst) or i + len(x) <= 0:
        return
    if i < 0:
        x = x[-i:]
        i = 0
    j = min(len(dst), i + len(x))
    dst[i:j] += x[: j - i] * vol


# ============================================================================ temas musicales
# Cada tema: tempo, progresión (acordes en MIDI, raíz primero), escala para la melodía y "arreglo".
TEMAS = {
    "tension":  dict(bpm=96,  prog=[[45, 52, 57, 60], [45, 52, 57, 60], [46, 53, 58, 62], [44, 52, 56, 59]], escala=[57, 59, 60, 62, 64, 65, 68, 69], arreglo="tension"),
    "triste":   dict(bpm=70,  prog=[[45, 57, 60, 64], [41, 57, 60, 65], [48, 55, 60, 64], [43, 55, 59, 62]], escala=[69, 71, 72, 74, 76, 77, 79, 81], arreglo="piano"),
    "cuento":   dict(bpm=84,  prog=[[48, 60, 64, 67], [45, 57, 60, 64], [41, 57, 60, 65], [43, 55, 59, 62]], escala=[72, 74, 76, 79, 81, 84], arreglo="cajita"),
    "alegre":   dict(bpm=118, prog=[[48, 60, 64, 67], [43, 55, 59, 62], [45, 57, 60, 64], [41, 57, 60, 65]], escala=[72, 74, 76, 79, 81, 84], arreglo="pop"),
    "misterio": dict(bpm=76,  prog=[[40, 52, 55, 59], [41, 53, 56, 60], [40, 52, 55, 59], [38, 50, 53, 57]], escala=[64, 65, 67, 68, 71, 72], arreglo="misterio"),
    "accion":   dict(bpm=140, prog=[[45, 57, 60, 64], [41, 53, 57, 60], [43, 55, 59, 62], [40, 52, 56, 59]], escala=[69, 71, 72, 74, 76], arreglo="accion"),
    "comica":   dict(bpm=126, prog=[[48, 60, 64, 67], [50, 62, 65, 69], [43, 55, 59, 62], [48, 60, 64, 67]], escala=[72, 74, 76, 77, 79], arreglo="comica"),
    "suave":    dict(bpm=88,  prog=[[43, 55, 59, 62], [40, 55, 59, 64], [36, 55, 60, 64], [38, 54, 57, 62]], escala=[67, 69, 71, 74, 76, 79], arreglo="pluck"),
    "emotivo":  dict(bpm=72,  prog=[[41, 57, 60, 65], [48, 55, 60, 64], [45, 57, 60, 64], [43, 55, 59, 62]], escala=[69, 72, 74, 76, 77, 79, 81], arreglo="emotivo"),
    "barrio":   dict(bpm=92,  prog=[[45, 55, 60, 64], [45, 55, 60, 64], [50, 57, 60, 65], [52, 56, 59, 62]], escala=[69, 72, 74, 76, 79, 81], arreglo="funk"),
    "navidad":  dict(bpm=112, prog=[[48, 60, 64, 67], [41, 57, 60, 65], [50, 57, 62, 65], [43, 55, 59, 62]], escala=[72, 74, 76, 79, 81, 84], arreglo="navidad"),
    "olimpo":   dict(bpm=104, prog=[[45, 57, 60, 64], [43, 55, 59, 62], [41, 53, 57, 60], [40, 52, 56, 59]], escala=[69, 71, 72, 74, 76, 77, 80, 81], arreglo="pluck"),
    "pausa":    dict(bpm=100, prog=[[48, 60, 64, 67], [45, 57, 60, 64]], escala=[72, 76, 79], arreglo="pausa"),
}


def tema_audio(nombre: str, dur: float, semilla: int = 0) -> np.ndarray:
    n = int(dur * SR) + SR
    x = np.zeros(n)
    if nombre not in TEMAS:
        return x[: int(dur * SR)]
    T = TEMAS[nombre]
    rng = np.random.default_rng(semilla + sum(map(ord, nombre)))
    beat = 60 / T["bpm"]
    compas = beat * 4
    arr = T["arreglo"]
    nc = int(np.ceil(dur / compas)) + 1
    ultima = T["escala"][len(T["escala"]) // 2]
    # motivo de melodía repetido (da coherencia): 8 notas por compás de corcheas/negras
    motivo = [rng.integers(0, len(T["escala"])) for _ in range(8)]
    for c in range(nc):
        t0 = c * compas
        acorde = T["prog"][c % len(T["prog"])]
        raiz = acorde[0]
        if arr in ("piano", "emotivo", "triste"):
            poner(x, pad(acorde[1:], compas, 0.10, 900), t0)
            for k, m in enumerate(acorde[1:] + acorde[2:3]):
                poner(x, piano(m, beat * 1.6, 0.30), t0 + k * beat)
            poner(x, bajo(raiz - 12, compas * 0.95, 0.35), t0)
            if c % 2 == 1 or arr == "emotivo":
                for k in range(4):
                    if rng.random() < 0.7:
                        m = T["escala"][motivo[(c * 4 + k) % 8]]
                        poner(x, piano(m, beat * 1.2, 0.26), t0 + k * beat)
        elif arr == "cajita":
            poner(x, pad(acorde[1:], compas, 0.07, 1500), t0)
            for k in range(8):
                m = T["escala"][motivo[k]] if k % 2 == 0 else acorde[1 + k % 3] + 12
                poner(x, campana(m, beat * 1.0, 0.42), t0 + k * beat / 2)
            poner(x, bajo(raiz - 12, beat * 1.8, 0.3), t0)
            poner(x, bajo(raiz - 5, beat * 1.8, 0.25), t0 + beat * 2)
        elif arr == "navidad":
            for k in range(4):
                poner(x, bajo(raiz - 12 + (7 if k % 2 else 0), beat * 0.9, 0.38), t0 + k * beat)
                poner(x, pluck(acorde[1 + k % 3] + 12, beat * 0.5, 0.28, 0.7), t0 + k * beat + beat / 2)
                poner(x, campana(T["escala"][motivo[(k + 4 * (c % 2)) % 8]], beat * 1.4, 0.30), t0 + k * beat)
            for k in range(8):  # cascabeles
                poner(x, charles(0.16 if k % 2 == 0 else 0.08), t0 + k * beat / 2)
        elif arr in ("pop", "comica"):
            for k in range(4):
                poner(x, bajo(raiz - 12 + (7 if k % 2 else 0), beat * 0.9, 0.42), t0 + k * beat)
                poner(x, pluck(acorde[1 + k % 3] + 12, beat * 0.5, 0.35, 0.7), t0 + k * beat + beat / 2)
                poner(x, charles(0.12), t0 + k * beat + beat / 2)
            if arr == "comica":
                for k in range(8):
                    if rng.random() < 0.6:
                        m = T["escala"][motivo[k]]
                        poner(x, campana(m, beat * 0.5, 0.25), t0 + k * beat / 2)
                poner(x, bombo(0.25), t0)
            else:
                for k in range(4):
                    m = T["escala"][motivo[(k + c) % 8]]
                    poner(x, campana(m, beat * 0.9, 0.22), t0 + k * beat)
                poner(x, bombo(0.3), t0)
                poner(x, bombo(0.3), t0 + 2 * beat)
        elif arr == "pluck":
            poner(x, pad(acorde[1:], compas, 0.07, 1000), t0)
            for k in range(8):
                poner(x, pluck(acorde[1 + (k % 3)] + (12 if k >= 4 else 0), beat * 0.9, 0.28, 0.4), t0 + k * beat / 2)
            poner(x, bajo(raiz - 12, compas * 0.9, 0.3), t0)
        elif arr == "misterio":
            poner(x, pad(acorde[1:], compas, 0.14, 600), t0)
            poner(x, bajo(raiz - 12, compas, 0.35), t0)
            for k in (0, 3, 6):
                if rng.random() < 0.8:
                    m = T["escala"][motivo[(k + c) % 8]] + 12
                    poner(x, campana(m, beat * 2, 0.16), t0 + k * beat / 2)
        elif arr == "tension":
            poner(x, pad(acorde[1:], compas, 0.12, 700), t0)
            for k in range(8):
                poner(x, bajo(raiz - 12, beat * 0.4, 0.36), t0 + k * beat / 2)
            poner(x, bombo(0.4), t0)
            poner(x, bombo(0.3), t0 + beat * 2.5)
            if c % 2:
                poner(x, piano(T["escala"][motivo[c % 8]] + 12, beat * 2, 0.18), t0 + beat)
        elif arr == "accion":
            for k in range(8):
                poner(x, bajo(raiz - 12 + (12 if k % 2 else 0), beat * 0.45, 0.42), t0 + k * beat / 2)
                poner(x, charles(0.14), t0 + k * beat / 2)
            for k in range(4):
                poner(x, bombo(0.5) if k % 2 == 0 else caja(0.32), t0 + k * beat)
            poner(x, pad(acorde[1:], compas, 0.08, 1400), t0)
            for k in range(4):
                poner(x, pluck(T["escala"][motivo[(k + c) % 8]], beat * 0.8, 0.22, 0.8), t0 + k * beat)
        elif arr == "funk":
            # groove relajado de la costa oeste: bajo sincopado, caja en 2 y 4, charles con swing y acordes de teclado
            sw = beat * 0.58
            for k, (dt, m) in enumerate([(0, 0), (beat * 0.75, 0), (beat * 1.5, 7), (beat * 2.5, 10), (beat * 3.25, 12)]):
                poner(x, bajo(raiz - 12 + m, beat * 0.55, 0.45), t0 + dt)
            for k in range(4):
                poner(x, bombo(0.42) if k % 2 == 0 else caja(0.30), t0 + k * beat)
                poner(x, charles(0.12), t0 + k * beat)
                poner(x, charles(0.08), t0 + k * beat + sw)
            for dt in (beat * 0.5, beat * 2.5):
                for m in acorde[1:]:
                    poner(x, pluck(m + 12, beat * 0.35, 0.12, 0.3), t0 + dt)
            if c % 2 == 1:
                for k in range(3):
                    m = T["escala"][motivo[(k + c) % 8]]
                    poner(x, campana(m, beat * 0.9, 0.14), t0 + beat * (1 + k))
        elif arr == "pausa":
            for k in range(4):
                poner(x, campana(acorde[1 + k % 3] + 12, beat, 0.25), t0 + k * beat)
            poner(x, pad(acorde[1:], compas, 0.06, 1200), t0)
        ultima = ultima
    return x[: int(dur * SR)]


# ============================================================================ efectos
EFECTOS_ARCHIVO = {  # nombre del evento -> archivo de la carpeta de efectos (Drive), si está
    "pop": "pop-sfx.mp3", "whoosh": "whoosh.mp3", "golpe": "thud.mp3", "sello": "slap-hard.mp3", "sorpresa": "cartoon-boing.mp3",
    "error": "wrong-answer.mp3", "tela": "whoosh-wind-sfx.mp3", "grito": "weeeeee.mp3", "rebobinar": "spin-sfx.mp3",
    "congelar": "camera-shutter-sfx.mp3", "dinero": "money-sound-effect.mp3",
}


def sfx_sintetico(nombre: str) -> np.ndarray:
    def ruido(d):
        return RNG.uniform(-1, 1, int(d * SR))

    def t_(d):
        return np.arange(int(d * SR)) / SR
    if nombre == "alarma":
        t = t_(2.4)
        f = np.where((t * 2.5) % 1 < 0.5, 880, 660)
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.25
        return lp_rapido(x, 3000) * env(len(t), 0.01, 0.1, 1, 0.3)
    if nombre == "pop":
        t = t_(0.12)
        return np.sin(2 * np.pi * (900 - t * 4000) * t) * np.exp(-t * 40) * 0.6
    if nombre == "whoosh":
        x = ruido(0.6)
        x = lp_rapido(x, 1500)
        return x * np.sin(np.linspace(0, np.pi, len(x))) ** 2 * 1.4
    if nombre in ("golpe", "golpeSuave", "libro"):
        t = t_(0.7)
        f = 40 + 70 * np.exp(-t * 18)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * (6 if nombre == "golpe" else 3.5))
        x += lp_rapido(ruido(0.7), 400) * np.exp(-t * 25) * 0.6
        return x * (0.9 if nombre == "golpe" else 0.6)
    if nombre == "pagina":
        x = lp_rapido(ruido(0.5), 2500) - lp_rapido(ruido(0.5), 300) * 0.5
        return x * np.sin(np.linspace(0, np.pi, len(x))) * 0.8
    if nombre == "rebobinar":
        t = t_(1.2)
        return np.sin(2 * np.pi * np.cumsum(300 + 900 * t) / SR) * 0.2 * np.sin(2 * np.pi * 14 * t) ** 2
    if nombre == "llanto":
        t = t_(1.6)
        f = 520 + 120 * np.sin(2 * np.pi * 2.2 * t)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.sin(2 * np.pi * 1.1 * t) ** 2) * 0.18
    if nombre == "suspiro":
        x = lp_rapido(ruido(1.2), 900)
        return x * np.sin(np.linspace(0, np.pi, len(x))) ** 1.5 * 0.8
    if nombre == "cera":
        x = ruido(1.3) - lp_rapido(ruido(1.3), 800)
        t = t_(1.3)
        return x * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 7 * t))) * 0.25
    if nombre == "telefono":
        t = t_(1.4)
        x = np.sin(2 * np.pi * 1300 * t) * np.sign(np.sin(2 * np.pi * 20 * t)).clip(0) * (t % 0.7 < 0.45)
        return x * 0.18
    if nombre == "cumple":
        out = np.zeros(int(3.2 * SR))
        notas = [(67, 0.3), (67, 0.15), (69, 0.45), (67, 0.45), (72, 0.45), (71, 0.9)]
        t0 = 0
        for m, d in notas:
            poner(out, campana(m + 12, d + 0.3, 0.6), t0)
            t0 += d
        return out
    if nombre == "vinilo":
        x = np.zeros(int(2 * SR))
        idx = RNG.integers(0, len(x), 120)
        x[idx] = RNG.uniform(-0.4, 0.4, 120)
        return x
    if nombre == "ding":
        return campana(88, 1.2, 0.8)
    if nombre in ("brillo", "magia"):
        out = np.zeros(int(1.6 * SR))
        for k, m in enumerate([84, 88, 91, 96, 100] if nombre == "brillo" else [76, 79, 83, 86, 88, 91, 95]):
            poner(out, campana(m, 0.8, 0.35), k * 0.07)
        return out
    if nombre == "latigo":
        t = t_(0.3)
        return (ruido(0.3) - lp_rapido(ruido(0.3), 2000)) * np.exp(-t * 20) * 0.9
    if nombre == "tambor":
        t = t_(0.4)
        return (np.sin(2 * np.pi * np.cumsum(90 + 60 * np.exp(-t * 20)) / SR) * np.exp(-t * 10) + ruido(0.4) * np.exp(-t * 30) * 0.3) * 0.8
    if nombre == "lavadora":
        t = t_(2.6)
        return lp_rapido(ruido(2.6), 200) * (0.6 + 0.4 * np.sin(2 * np.pi * 6 * t)) * 1.2 + np.sin(2 * np.pi * 55 * t) * 0.1
    if nombre == "tictac":
        out = np.zeros(int(2.5 * SR))
        for k in range(20):
            poner(out, (ruido(0.02) * np.exp(-np.arange(int(0.02 * SR)) / SR * 200)) * 0.5, k * 0.12)
        return out
    if nombre == "caida":
        out = np.zeros(int(1.5 * SR))
        for k in range(9):
            poner(out, sfx_sintetico("pop") * 0.5 + caja(0.2)[: int(0.12 * SR)], 0.1 + k * 0.11 + RNG.uniform(0, 0.05))
        return out
    if nombre == "cristal":
        t = t_(1.2)
        x = (ruido(1.2) - lp_rapido(ruido(1.2), 4000)) * np.exp(-t * 6)
        for k in range(10):
            poner(x, campana(int(RNG.integers(94, 106)), 0.5, 0.18), RNG.uniform(0.02, 0.6))
        return x * 0.8
    if nombre == "rugido":
        t = t_(1.0)
        return lp_rapido(ruido(1.0), 300) * np.sin(np.linspace(0, np.pi, len(t))) * 2.0
    if nombre == "pajaros":
        out = np.zeros(int(2.5 * SR))
        for k in range(6):
            tt = t_(0.18)
            poner(out, np.sin(2 * np.pi * np.cumsum(3200 + 1400 * np.sin(2 * np.pi * 18 * tt)) / SR) * np.sin(np.linspace(0, np.pi, len(tt))) * 0.12, k * 0.35 + RNG.uniform(0, 0.1))
        return out
    if nombre == "calculadora":
        out = np.zeros(int(1.2 * SR))
        for k in range(5):
            poner(out, np.sin(2 * np.pi * 1800 * t_(0.05)) * 0.2, k * 0.16)
        return out
    if nombre == "impresora":
        t = t_(5.5)
        return (lp_rapido(ruido(5.5), 1500) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 9 * t)))) * 0.18
    if nombre == "sello":
        return sfx_sintetico("golpe")
    if nombre == "sorpresa":
        t = t_(0.5)
        return np.sin(2 * np.pi * np.cumsum(300 + 500 * t) / SR) * np.exp(-t * 5) * 0.4
    if nombre == "error":
        t = t_(0.6)
        return np.sign(np.sin(2 * np.pi * 150 * t)) * 0.15 * env(len(t), 0.01, 0.1, 0.8, 0.1)
    if nombre == "tela":
        return sfx_sintetico("whoosh") * 0.6
    if nombre == "grito":
        t = t_(1.0)
        return np.sin(2 * np.pi * np.cumsum(700 - 300 * t) / SR) * np.sin(np.linspace(0, np.pi, len(t))) * 0.12
    if nombre == "congelar":
        t = t_(0.25)
        return (ruido(0.25) * np.exp(-t * 30) + np.sin(2 * np.pi * 2000 * t) * np.exp(-t * 40) * 0.3) * 0.6
    if nombre == "lluvia":
        x = lp_rapido(ruido(4.0), 3500) - lp_rapido(ruido(4.0), 500) * 0.6
        return x * env(len(x), 0.6, 0.1, 1, 0.8) * 0.5
    if nombre == "disparo":
        out = np.zeros(int(1.6 * SR))
        for k, d in enumerate([0, 0.22, 0.38, 0.9]):
            t = t_(0.35)
            x = lp_rapido(ruido(0.35), 1800) * np.exp(-t * 18) + np.sin(2 * np.pi * np.cumsum(60 + 120 * np.exp(-t * 30)) / SR) * np.exp(-t * 12) * 0.8
            poner(out, x * (0.9 - k * 0.15), d)
        return lp_rapido(out, 2500)
    if nombre == "sirena":
        t = t_(3.0)
        f = 700 + 300 * np.sin(2 * np.pi * 0.8 * t)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.2 * env(len(t), 0.4, 0.1, 1, 0.6)
    if nombre == "motor":
        t = t_(2.5)
        f = 45 + 25 * np.clip(t, 0, 1)
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3 + lp_rapido(ruido(2.5), 300) * 0.5
        return lp_rapido(x, 600) * env(len(t), 0.2, 0.1, 1, 0.5)
    if nombre == "latido":
        out = np.zeros(int(2.6 * SR))
        for k in range(3):
            for d, v in ((0, 1.0), (0.22, 0.7)):
                t = t_(0.3)
                poner(out, np.sin(2 * np.pi * np.cumsum(55 + 30 * np.exp(-t * 20)) / SR) * np.exp(-t * 14) * v, k * 0.85 + d)
        return out
    if nombre == "rascado":
        t = t_(0.5)
        x = np.sin(2 * np.pi * np.cumsum(900 - 1500 * t + 400 * np.sin(2 * np.pi * 9 * t)) / SR) * 0.3 + (ruido(0.5) - lp_rapido(ruido(0.5), 2000)) * 0.3
        return x * np.exp(-t * 3)
    if nombre == "risas":
        out = np.zeros(int(2.0 * SR))
        for voz_ in range(4):
            base = 180 + voz_ * 55
            for k in range(5):
                t = t_(0.14)
                f = base * (1.2 if k % 2 == 0 else 1.0)
                x = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t) + 0.3 * np.sin(2 * np.pi * 3 * f * t)) * np.sin(np.linspace(0, np.pi, len(t))) * 0.12
                poner(out, x, voz_ * 0.05 + k * 0.2 + RNG.uniform(0, 0.03))
        return out
    if nombre == "tijeras":
        out = np.zeros(int(0.9 * SR))
        for k in range(3):
            t = t_(0.06)
            poner(out, (ruido(0.06) - lp_rapido(ruido(0.06), 3000)) * np.exp(-t * 60), k * 0.25)
        return out
    if nombre == "puerta":
        t = t_(1.4)
        return np.sin(2 * np.pi * np.cumsum(220 + 90 * np.sin(2 * np.pi * 1.3 * t)) / SR) * np.sign(np.sin(2 * np.pi * 30 * t)).clip(0) * 0.12 * env(len(t), 0.1, 0.1, 1, 0.3)
    if nombre == "pasos":
        out = np.zeros(int(2.4 * SR))
        for k in range(6):
            t = t_(0.12)
            poner(out, lp_rapido(ruido(0.12), 700) * np.exp(-t * 40), k * 0.4)
        return out
    if nombre == "trueno":
        t = t_(2.6)
        x = lp_rapido(ruido(2.6), 260) * np.exp(-t * 1.5) * 2.2
        c = (ruido(0.25) - lp_rapido(ruido(0.25), 1500)) * np.exp(-np.arange(int(0.25 * SR)) / SR * 22) * 0.7
        x[: len(c)] += c
        x *= 0.75 + 0.25 * np.sin(2 * np.pi * 5 * t)
        return x / np.abs(x).max() * 1.05
    if nombre == "crece":
        t = t_(0.9)
        return (np.sin(2 * np.pi * np.cumsum(240 + 520 * t ** 1.5) / SR) * 0.35 + (ruido(0.9) - lp_rapido(ruido(0.9), 1200)) * (np.sin(2 * np.pi * 17 * t) > 0.3) * 0.18) * np.sin(np.linspace(0, np.pi, len(t))) ** 0.5
    if nombre == "rebuzno":
        out = np.zeros(int(1.7 * SR))
        for d, f, L in ((0, 620, 0.32), (0.38, 300, 0.4), (0.85, 600, 0.3), (1.2, 280, 0.42)):
            t = t_(L)
            poner(out, lp_rapido(np.sign(np.sin(2 * np.pi * np.cumsum(f + 25 * np.sin(2 * np.pi * 24 * t)) / SR)) * 0.4 + ruido(L) * 0.12, 1700) * np.sin(np.linspace(0, np.pi, len(t))), d)
        return out
    if nombre == "madera":
        t = t_(0.16)
        return np.sin(2 * np.pi * np.cumsum(420 + 500 * np.exp(-t * 60)) / SR) * np.exp(-t * 38) * 0.8
    if nombre == "balido":
        t = t_(0.8)
        f = 430 + 22 * np.sign(np.sin(2 * np.pi * 13 * t))
        return lp_rapido(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 1500) * np.sin(np.linspace(0, np.pi, len(t))) * 0.35
    if nombre == "cascabel":
        out = np.zeros(int(1.5 * SR))
        for k in range(6):
            for m in (100, 103, 107):
                poner(out, campana(m + int(RNG.integers(0, 2)), 0.25, 0.2), k * 0.2 + RNG.uniform(0, 0.02))
        return out
    if nombre == "ladrido":
        out = np.zeros(int(0.8 * SR))
        for d in (0, 0.32):
            t = t_(0.17)
            x = np.sign(np.sin(2 * np.pi * np.cumsum(520 - 1500 * t) / SR)) * 0.4 + ruido(0.17) * 0.3
            poner(out, lp_rapido(x, 1800) * np.sin(np.linspace(0, np.pi, len(t))), d)
        return out
    if nombre == "viento":
        x = lp_rapido(ruido(3.0), 700)
        return x * (0.6 + 0.4 * np.sin(np.linspace(0, 9, len(x)))) * env(len(x), 0.6, 0.1, 1, 0.8)
    if nombre == "zumbido":
        t = t_(2.0)
        return (np.sin(2 * np.pi * 60 * t) + 0.3 * np.sin(2 * np.pi * 120 * t)) * 0.15 * env(len(t), 0.3, 0.1, 1, 0.5)
    return np.zeros(1)


def cargar_sfx(nombre: str, carpeta: Path | None, cache: dict) -> np.ndarray:
    if nombre in cache:
        return cache[nombre]
    x = None
    if carpeta and nombre in EFECTOS_ARCHIVO and (carpeta / EFECTOS_ARCHIVO[nombre]).exists():
        try:
            x = leer_audio(carpeta / EFECTOS_ARCHIVO[nombre])
            x = x / (np.abs(x).max() + 1e-9) * 0.7
            if len(x) > SR * 2.5:  # los efectos largos se cortan con fundido
                x = x[: int(SR * 2.5)] * np.concatenate([np.ones(int(SR * 2.0)), np.linspace(1, 0, int(SR * 2.5) - int(SR * 2.0))])
        except Exception:  # noqa: BLE001
            x = None
    if x is None:
        x = sfx_sintetico(nombre)
        if np.abs(x).max() > 0:
            x = x / np.abs(x).max() * 0.7
    cache[nombre] = x.astype(np.float64)
    return cache[nombre]


# ============================================================================ mezcla
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("info")
    ap.add_argument("voz")
    ap.add_argument("salida")
    ap.add_argument("--sfx", help="carpeta con efectos (mp3) que sustituyen a los sintéticos")
    a = ap.parse_args()
    info = json.loads(Path(a.info).read_text(encoding="utf-8"))
    total = float(info["total"])
    n = int(total * SR) + SR
    voz = np.zeros(n)
    planos = info["tiempos"]["planos"]
    dvoz = Path(a.voz)
    for i, p in enumerate(planos):
        f = dvoz / f"plano-{i:03d}.mp3"
        if f.exists():
            poner(voz, leer_audio(f).astype(np.float64), float(p["inicio"]))
    # música por tramos, con fundidos de 0.6 s entre temas
    mus = np.zeros(n)
    for k, tr in enumerate(info["musica"]):
        d0, d1 = float(tr["desde"]), float(tr["hasta"])
        if tr["tema"] in ("ninguna", None) or d1 - d0 < 0.2:
            continue
        x = tema_audio(tr["tema"], d1 - d0 + 0.8, semilla=k)
        fi, fo = int(0.25 * SR), int(0.8 * SR)
        x[:fi] *= np.linspace(0, 1, fi)
        x[-fo:] *= np.linspace(1, 0, fo)
        poner(mus, x, d0)
    # ducking: la música baja cuando hay voz
    ventana = int(0.05 * SR)
    pot = np.sqrt(np.convolve(voz ** 2, np.ones(ventana) / ventana, mode="same"))
    hay = (pot > 0.01).astype(float)
    hay = np.convolve(hay, np.ones(int(0.3 * SR)) / int(0.3 * SR), mode="same").clip(0, 1)
    mus *= (1 - 0.55 * hay)
    # efectos
    sfx = np.zeros(n)
    carpeta = Path(a.sfx) if a.sfx else None
    cache: dict = {}
    for ev in info["eventos"]:
        x = cargar_sfx(ev["sfx"], carpeta, cache)
        poner(sfx, x, float(ev["t"]), float(ev.get("vol", 1)) * 0.55)
    # normalizaciones relativas
    def rms(x):
        v = x[np.abs(x) > 1e-4]
        return float(np.sqrt((v ** 2).mean())) if v.size else 1.0
    voz *= 0.25 / rms(voz)
    mus *= 0.075 / max(rms(mus), 1e-6)
    mezcla = voz + mus + sfx
    pico = np.abs(mezcla).max()
    if pico > 0.98:
        mezcla *= 0.98 / pico
    est = np.stack([mezcla, mezcla], axis=1).astype(np.float32)
    import wave
    with wave.open(a.salida, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((est.clip(-1, 1) * 32767).astype(np.int16).tobytes())
    print(f"audio: {a.salida} ({total:.1f} s, {len(info['eventos'])} efectos, {len(info['musica'])} tramos de música)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
