"""Analiza las canciones de media/musica y escribe catalogo_musica.json.

Por canción: duración, sonoridad integrada (ebur128), energía por tramos de 5 s,
tempo estimado (autocorrelación del flujo espectral), carácter y un indicio de voz.

El carácter sale de reglas sobre las medidas (no de oído):
  tranquila: energía media baja y tempo < 110 o poca variación
  animada:   tempo >= 110 y energía media
  épica:     energía alta y mucha dinámica (subidas fuertes)
  tensa:     tonalidad grave dominante y poca energía en agudos
El indicio de voz mira la modulación de 3-8 Hz de la banda 300-3400 Hz del canal
central (L+R) frente al lateral (L-R): es solo un aviso, hay que escucharlo.
"""
import json
import re
import subprocess
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parent.parent
SR = 22050


def decodificar(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2)
    return x


def lufs(path):
    out = subprocess.run(["ffmpeg", "-v", "info", "-i", str(path), "-af", "ebur128=peak=true",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", out)
    lra = re.findall(r"LRA:\s+([\d.]+) LU", out)
    pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", out)
    return float(i[-1]), float(lra[-1]), float(pk[-1])


def stft_mag(m, n=2048, hop=512):
    win = np.hanning(n).astype(np.float32)
    frames = np.lib.stride_tricks.sliding_window_view(m, n)[::hop] * win
    return np.abs(np.fft.rfft(frames, axis=1)), hop / SR


def tempo(mag, dt):
    flux = np.maximum(0, np.diff(np.log1p(mag), axis=0)).sum(1)
    flux -= np.convolve(flux, np.ones(16) / 16, "same")
    flux = np.maximum(flux, 0)
    ac = np.correlate(flux, flux, "full")[len(flux) - 1:]
    lags = np.arange(len(ac)) * dt
    ok = (lags > 60 / 190) & (lags < 60 / 60)
    best = lags[ok][np.argmax(ac[ok])]
    bpm = 60 / best
    # fuerza del pulso: pico de autocorrelación / energía
    fuerza = float(ac[ok].max() / ac[0])
    return round(bpm, 1), round(fuerza, 3)


def voz(x):
    mid, side = x[:, 0] + x[:, 1], x[:, 0] - x[:, 1]
    res = {}
    for nom, s in (("centro", mid), ("lados", side)):
        mag, dt = stft_mag(s)
        f = np.fft.rfftfreq(2048, 1 / SR)
        banda = mag[:, (f > 300) & (f < 3400)].sum(1)
        env = banda - np.convolve(banda, np.ones(43) / 43, "same")
        spec = np.abs(np.fft.rfft(env))
        fm = np.fft.rfftfreq(len(env), dt)
        res[nom] = float(spec[(fm > 3) & (fm < 8)].sum() / (spec[(fm > 0.5) & (fm < 20)].sum() + 1e-9))
    # mid/side energía en banda vocal
    def e(s):
        mag, _ = stft_mag(s)
        f = np.fft.rfftfreq(2048, 1 / SR)
        return mag[:, (f > 300) & (f < 3400)].mean()
    res["centro_vs_lados"] = float(e(mid) / (e(side) + 1e-9))
    return res


def main():
    out = {"descripcion": "Análisis automático de media/musica (scripts/analizar_musica.py). "
                          "Energía en dB RMS por tramos de 5 s. El carácter sale de reglas sobre las medidas; "
                          "el indicio de voz es heurístico y hay que confirmarlo escuchando.",
           "canciones": {}}
    for p in sorted((BASE / "media" / "musica").iterdir()):
        x = decodificar(p)
        m = x.mean(1)
        dur = len(m) / SR
        I, lra, pk = lufs(p)
        seg = int(5 * SR)
        rms = [20 * np.log10(np.sqrt(np.mean(m[i:i + seg] ** 2)) + 1e-9) for i in range(0, len(m) - SR, seg)]
        mag, dt = stft_mag(m)
        bpm, fuerza = tempo(mag, dt)
        f = np.fft.rfftfreq(2048, 1 / SR)
        tot = mag.sum(1) + 1e-9
        grave = float((mag[:, f < 250].sum(1) / tot).mean())
        agudo = float((mag[:, f > 4000].sum(1) / tot).mean())
        centroid = float((mag * f).sum(1).mean() / mag.sum(1).mean())
        v = voz(x)
        rms_a = np.array(rms)
        e_med, e_rng = float(np.median(rms_a)), float(np.percentile(rms_a, 95) - np.percentile(rms_a, 5))
        # tramos: agrupa 5 s consecutivos en baja/media/alta respecto a la propia canción
        q1, q2 = np.percentile(rms_a, [33, 66])
        nivel = ["baja" if r < q1 else "media" if r < q2 else "alta" for r in rms_a]
        tramos = []
        for i, n in enumerate(nivel):
            if tramos and tramos[-1]["nivel"] == n:
                tramos[-1]["fin"] = (i + 1) * 5
            else:
                tramos.append({"ini": i * 5, "fin": (i + 1) * 5, "nivel": n})
        if e_rng > 9 and e_med > -20:
            car = "épica"
        elif bpm >= 115 and fuerza > 0.15:
            car = "animada"
        elif grave > 0.45 and agudo < 0.03:
            car = "tensa"
        else:
            car = "tranquila"
        indicio_voz = v["centro"] > 0.42 and v["centro_vs_lados"] > 3
        out["canciones"][p.stem] = {
            "archivo": str(p.relative_to(BASE)), "duracion": round(dur, 1),
            "lufs": I, "lra": lra, "pico_dbfs": pk, "tempo_bpm": float(bpm), "fuerza_pulso": float(fuerza),
            "energia_mediana_db": round(e_med, 1), "rango_dinamico_db": round(e_rng, 1),
            "brillo_hz": round(centroid), "proporcion_graves": round(grave, 3),
            "energia_5s_db": [round(float(r), 1) for r in rms], "tramos": tramos,
            "caracter_auto": car, "indicio_voz": bool(indicio_voz),
            "voz_medidas": {k: round(float(val), 3) for k, val in v.items()},
        }
        print(f"{p.stem:32s} {dur:6.1f}s I={I} LRA={lra} bpm={bpm} pulso={fuerza} med={e_med:.1f} rng={e_rng:.1f} "
              f"brillo={centroid:.0f} grave={grave:.2f} car={car} voz={v}")
    (BASE / "catalogo_musica.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
