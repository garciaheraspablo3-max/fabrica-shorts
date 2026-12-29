"""Paso 2 de los sonidos de 8500: corta cada efecto por su rótulo, quita silencios y normaliza.

Normalización: ganancia lineal (sin compresor) hasta -18 LUFS con pico máximo -1 dBFS.
Si el efecto es tan corto que no se puede medir la sonoridad, se lleva el pico a -3 dBFS.
Salida: clips/sfx/sfx_NN_nombre.wav y trabajo/sfx_extraidos.json
"""
import json, re, subprocess, sys, unicodedata
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from fuentes import ruta, BASE

F = ruta("8500")
SR = 48000
OBJ_LUFS, PICO_MAX = -18.0, -1.0


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")


def audio(a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(F), "-vn",
                          "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


def recortar(x, umbral_db=-45):
    env = np.abs(x).max(1)
    v = int(0.01 * SR)
    blk = env[: len(env) // v * v].reshape(-1, v).max(1)
    on = np.where(20 * np.log10(blk + 1e-9) > umbral_db)[0]
    if not len(on):
        return None
    i0, i1 = max(0, on[0] - 1) * v, min(len(x), (on[-1] + 3) * v)
    return x[i0:i1]


def lufs(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
    return float(m[-1]) if m else None


def main():
    tr = json.load(open(BASE / "trabajo" / "sfx_tramos.json"))
    nombres = [l.split("|") for l in (BASE / "scripts" / "anotaciones" / "sfx_8500.txt").read_text().splitlines()
               if l.strip() and not l.startswith("#")]
    assert len(nombres) == len(tr["rotulos"]), (len(nombres), len(tr["rotulos"]))
    out = BASE / "clips" / "sfx"
    out.mkdir(parents=True, exist_ok=True)
    regs = []
    for k, ((a, b), (nom, tags, cr)) in enumerate(zip(tr["rotulos"], nombres)):
        nom = nom.strip()
        # el sonido puede empezar un poco antes que el rótulo: margen de 0.15 s
        x = audio(max(0, a - 0.15), b + 0.05)
        x = recortar(x)
        reg = {"id": f"sfx_{k:02d}_{slug(nom)}", "fuente": "8500", "nombre": nom, "rotulo_en_pantalla": [a, b],
               "emociones": [t.strip() for t in tags.split(",") if t.strip()], "riesgo_copyright": cr.strip(),
               "tipo": "sonido", "es_verde": False, "tiene_audio": True,
               "notas": "Rótulo de CreadorX en pantalla; solo se usa el audio"}
        if x is None:
            reg["error"] = "sin sonido"
            regs.append(reg)
            continue
        tmp = out / "_tmp.wav"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(tmp)],
                       input=x.tobytes())
        pico = 20 * np.log10(np.abs(x).max() + 1e-9)
        L = lufs(tmp) if len(x) > 0.45 * SR else None
        if L is not None and L > -70:
            gan = min(OBJ_LUFS - L, PICO_MAX - pico)
            modo = "lufs"
        else:
            gan, modo = -3.0 - pico, "pico"
        dst = out / f"{reg['id']}.wav"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp), "-af", f"volume={gan:.2f}dB",
                        "-c:a", "pcm_s16le", str(dst)])
        tmp.unlink()
        reg.update(archivo=str(dst.relative_to(BASE)), duracion=round(len(x) / SR, 2),
                   lufs_original=L, pico_original_db=round(float(pico), 1), ganancia_db=round(float(gan), 1),
                   normalizado=modo, lufs_final=lufs(dst) if modo == "lufs" else None)
        regs.append(reg)
    json.dump(regs, open(BASE / "trabajo" / "sfx_extraidos.json", "w"), indent=1, ensure_ascii=False)
    print(len(regs), "sonidos;", sum("error" in r for r in regs), "sin sonido")


if __name__ == "__main__":
    main()
