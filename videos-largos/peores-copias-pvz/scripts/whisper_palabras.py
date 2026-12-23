"""Tiempos de palabra con Whisper (faster-whisper, modelo "small") sobre trabajo/voz.wav.

El texto sigue siendo el del guion (narracion_tiempos.json); de Whisper solo se toman los TIEMPOS:
se alinean las palabras de Whisper con las del guion (difflib sobre palabras normalizadas) y cada palabra
emparejada toma el inicio/fin que oye Whisper. Las no emparejadas se reparten entre sus vecinas.
Guarda copia en trabajo/narracion_tiempos_acustico.json y el resultado bruto en trabajo/whisper_palabras.json.

Uso:  python scripts/whisper_palabras.py            (transcribe si no existe el bruto, y aplica)
"""
import difflib
import json
import re
import shutil
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
T = BASE / "trabajo"
NAR = T / "narracion_tiempos.json"
BRUTO = T / "whisper_palabras.json"
COPIA = T / "narracion_tiempos_acustico.json"


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", w)


def transcribir():
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8", download_root=str(T / "modelos"))
    guion = " ".join(c["texto"] for c in json.loads(NAR.read_text())["clausulas"])
    import subprocess
    import numpy as np
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(T / "voz.wav"), "-ac", "1", "-ar", "16000", "-f", "f32le",
                          "-"], check=True, capture_output=True).stdout
    audio = np.frombuffer(pcm, np.float32)
    segs, _ = m.transcribe(audio, language="es", word_timestamps=True, beam_size=5,
                           initial_prompt=guion[:600], vad_filter=False)
    out = []
    for s in segs:
        for w in s.words:
            out.append({"w": w.word.strip(), "ini": round(w.start, 3), "fin": round(w.end, 3),
                        "p": round(w.probability, 3)})
        print(f"{s.end:7.1f}s", s.text[:70], flush=True)
    BRUTO.write_text(json.dumps(out, ensure_ascii=False, indent=0))


def aplicar():
    if not COPIA.exists():
        shutil.copy(NAR, COPIA)
    nar = json.loads(COPIA.read_text())
    wh = json.loads(BRUTO.read_text())
    mias = [p for c in nar["clausulas"] for p in c["palabras"]]
    a = [norm(p["w"]) for p in mias]
    b = [norm(p["w"]) for p in wh]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    par = {}
    for i, j, n in sm.get_matching_blocks():
        for k in range(n):
            par[i + k] = j + k
    # emparejar también sustituciones 1 a 1 (p. ej. "XD" frente a "equis de" no; "4" frente a "cuatro" sí)
    for tag, i0, i1, j0, j1 in sm.get_opcodes():
        if tag == "replace" and i1 - i0 == j1 - j0:
            for k in range(i1 - i0):
                par[i0 + k] = j0 + k
    dif = []
    for i, p in enumerate(mias):
        if i in par:
            q = wh[par[i]]
            if abs(q["ini"] - p["ini"]) < 1.5:      # descarta emparejamientos absurdos
                dif.append(q["ini"] - p["ini"])
                p["ini"], p["fin"] = q["ini"], q["fin"]
                p["fuente"] = "whisper"
    # las no emparejadas: entre la anterior y la siguiente emparejadas, conservando su orden
    n = len(mias)
    for i in range(n):
        if mias[i].get("fuente") != "whisper":
            prev = mias[i - 1]["fin"] if i else 0.0
            nxt = next((mias[j]["ini"] for j in range(i + 1, n) if mias[j].get("fuente") == "whisper"), None)
            if nxt is not None and not (prev <= mias[i]["ini"] <= nxt):
                mias[i]["ini"] = max(prev, min(mias[i]["ini"], nxt - 0.05))
            mias[i]["fin"] = max(mias[i]["fin"], mias[i]["ini"] + 0.05)
    for i in range(1, n):        # monótono
        if mias[i]["ini"] < mias[i - 1]["ini"]:
            mias[i]["ini"] = mias[i - 1]["ini"] + 0.01
    for c in nar["clausulas"]:
        c["ini"] = c["palabras"][0]["ini"]
        c["fin"] = max(c["fin"] if False else 0, c["palabras"][-1]["fin"])
    NAR.write_text(json.dumps(nar, ensure_ascii=False, indent=1))
    import statistics as st
    ok = sum(1 for p in mias if p.get("fuente") == "whisper")
    ad = sorted(abs(d) for d in dif)
    print(f"palabras: {n}  con tiempo de Whisper: {ok} ({ok / n:.0%})")
    print(f"diferencia con los tiempos acústicos: media {st.mean(ad) * 1000:.0f} ms, "
          f"p90 {ad[int(len(ad) * 0.9)] * 1000:.0f} ms, máx {ad[-1] * 1000:.0f} ms")




def combinar(umbral=0.35):
    """Mejor de los dos. Medido sobre los arranques de voz tras pausa, el tiempo acústico es más preciso
    (error medio 95 ms frente a 149 ms de Whisper, que a ratos va 0,4-0,5 s adelantado). Así que se queda el
    acústico, salvo donde ambos difieren más de `umbral` s y SOLO Whisper cae en un arranque real de voz."""
    import subprocess
    import numpy as np
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(T / "voz.wav"), "-ac", "1", "-ar", "16000", "-f", "f32le",
                          "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(pcm, np.float32)
    n = len(x) // 160
    e = 10 * np.log10(np.array([np.mean(x[i * 160:i * 160 + 480] ** 2) + 1e-10 for i in range(n)]))
    act = e > np.percentile(e, 20) + 12
    onsets = np.array([j / 100 for j in range(10, n) if act[j] and not act[j - 10:j].any()])
    wh = json.loads(NAR.read_text())
    ac = json.loads(COPIA.read_text())
    pw = [p for c in wh["clausulas"] for p in c["palabras"]]
    pa = [p for c in ac["clausulas"] for p in c["palabras"]]
    cambios = 0
    for a, w in zip(pa, pw):
        if w.get("fuente") == "whisper" and abs(w["ini"] - a["ini"]) > umbral and len(onsets):
            dw, da = np.min(np.abs(onsets - w["ini"])), np.min(np.abs(onsets - a["ini"]))
            if dw < 0.08 and da > 0.15:        # Whisper cae en un arranque de voz real y el acústico no
                t = float(onsets[np.argmin(np.abs(onsets - w["ini"]))])
                a["ini"], a["fin"] = round(t, 3), max(round(w["fin"], 3), round(t, 3) + 0.05)
                cambios += 1
    for i in range(1, len(pa)):
        if pa[i]["ini"] < pa[i - 1]["ini"]:
            pa[i]["ini"] = pa[i - 1]["ini"] + 0.01
    for c in ac["clausulas"]:
        c["ini"] = min(c["ini"], c["palabras"][0]["ini"])
        c["fin"] = max(c["fin"], c["palabras"][-1]["fin"])
    NAR.write_text(json.dumps(ac, ensure_ascii=False, indent=1))
    print(f"combinado: {cambios} palabras corregidas con Whisper (difería > {umbral} s); el resto, tiempo acústico")


if __name__ == "__main__":
    if not BRUTO.exists():
        transcribir()
    aplicar()
    combinar()
