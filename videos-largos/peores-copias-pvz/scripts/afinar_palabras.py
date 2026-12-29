"""Afina los tiempos de cada palabra con el propio audio de la voz (trabajo/voz.wav).

narracion.py coloca cada cláusula entre pausas reales, pero dentro de la cláusula reparte las palabras
por sílabas. Aquí se miden los núcleos silábicos de verdad (picos de energía de la banda de voz) y se
emparejan, en orden, con las sílabas del texto (programación dinámica). El inicio de cada palabra es el
núcleo de su primera sílaba menos el ataque de la consonante. También se ajustan el inicio y el fin de
cada cláusula al primer y último sonido real.

Uso:  python scripts/afinar_palabras.py        (reescribe trabajo/narracion_tiempos.json; copia en *_sin_afinar.json)
"""
import json
import re
import subprocess
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parent.parent
TR = BASE / "trabajo"
SR = 16000
HOP = 0.01
ATAQUE = 0.07          # la consonante empieza ~70 ms antes del pico de la vocal
ESPECIALES = {"xd": 3, "pvz": 4, "dave": 1, "4": 2, "0": 2}


def sil_palabra(w):
    s = re.sub(r"[^\wáéíóúüñ]", "", w.lower())
    if s in ESPECIALES:
        return ESPECIALES[s]
    n = len(re.findall(r"[aeiouáéíóúü]+", s))
    n += sum(2 for _ in re.findall(r"\d", s))
    return max(1, n)


def envolvente():
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(TR / "voz.wav"), "-ac", "1", "-ar", str(SR),
                            "-f", "f32le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(crudo, dtype=np.float32)
    n, h = int(0.03 * SR), int(HOP * SR)
    nf = (len(x) - n) // h
    idx = np.arange(n)[None, :] + h * np.arange(nf)[:, None]
    fr = x[idx] * np.hanning(n)[None, :]
    esp = np.abs(np.fft.rfft(fr, axis=1))
    fq = np.fft.rfftfreq(n, 1 / SR)
    banda = esp[:, (fq > 300) & (fq < 2500)].sum(axis=1)
    e = 20 * np.log10(banda + 1e-6)
    k = np.array([0.25, 0.5, 0.25])
    return np.convolve(e, k, mode="same")


def picos(e, a, b):
    """Picos (t, prominencia_dB) dentro de [a, b] segundos."""
    i0, i1 = max(1, int(a / HOP)), min(len(e) - 2, int(b / HOP))
    seg = e[i0:i1 + 1]
    if len(seg) < 3:
        return [], -120
    techo = seg.max()
    out = []
    for i in range(i0, i1 + 1):
        if e[i] >= e[i - 1] and e[i] > e[i + 1] and e[i] > techo - 28:
            # prominencia: altura sobre el valle más alto a ambos lados (ventana 0,15 s)
            w = int(0.15 / HOP)
            iz = e[max(i0, i - w):i + 1].min()
            de = e[i:min(i1, i + w) + 1].min()
            prom = e[i] - max(iz, de)
            if prom > 1.5:
                out.append((i * HOP, prom))
    # fusiona picos a menos de 70 ms (se queda el más prominente)
    fus = []
    for t, p in out:
        if fus and t - fus[-1][0] < 0.07:
            if p > fus[-1][1]:
                fus[-1] = (t, p)
        else:
            fus.append((t, p))
    return fus, techo


def voz_activa(e, a, b, techo):
    """Primer y último instante con voz (energía > techo - 30 dB) dentro de [a, b]."""
    i0, i1 = max(0, int(a / HOP)), min(len(e) - 1, int(b / HOP))
    act = np.where(e[i0:i1 + 1] > techo - 30)[0]
    if not len(act):
        return a, b
    return (i0 + act[0]) * HOP, (i0 + act[-1]) * HOP


def emparejar(esperados, pk):
    """DP monótona: cada sílaba va a un pico (o se interpola); los picos sobrantes se saltan."""
    N, Mn = len(esperados), len(pk)
    INF = 1e9
    D = np.full((N + 1, Mn + 1), INF)
    B = np.zeros((N + 1, Mn + 1), dtype=int)   # 0 diag (asigna), 1 sílaba sin pico, 2 salta pico
    D[0, 0] = 0
    sig = 0.12
    for i in range(N + 1):
        for j in range(Mn + 1):
            if i == 0 and j == 0:
                continue
            best, arg = INF, 0
            if i > 0 and j > 0:
                t, p = pk[j - 1]
                c = D[i - 1, j - 1] + ((t - esperados[i - 1]) / sig) ** 2 * 0.5 - min(p, 12) * 0.08
                if c < best:
                    best, arg = c, 0
            if i > 0:
                c = D[i - 1, j] + 1.6
                if c < best:
                    best, arg = c, 1
            if j > 0:
                c = D[i, j - 1] + 0.25 + min(pk[j - 1][1], 12) * 0.06
                if c < best:
                    best, arg = c, 2
            D[i, j], B[i, j] = best, arg
    i, j = N, Mn
    asig = [None] * N
    while i > 0 or j > 0:
        a = B[i, j]
        if a == 0:
            asig[i - 1] = pk[j - 1][0]
            i, j = i - 1, j - 1
        elif a == 1:
            i -= 1
        else:
            j -= 1
    return asig


def main():
    info = json.loads((TR / "narracion_tiempos.json").read_text())
    copia = TR / "narracion_tiempos_sin_afinar.json"
    if not copia.exists():
        copia.write_text(json.dumps(info, indent=1, ensure_ascii=False))
    else:
        info = json.loads(copia.read_text())    # siempre se afina desde la versión original
    e = envolvente()
    cambios, n_pal, n_pico = [], 0, 0
    cls = info["clausulas"]
    for ci, c in enumerate(cls):
        a, b = c["ini"], c["fin"]
        prev_fin = cls[ci - 1]["fin"] if ci else 0.0
        sig_ini = cls[ci + 1]["ini"] if ci + 1 < len(cls) else b + 1
        ventana_a, ventana_b = max(prev_fin, a - 0.12), min(sig_ini, b + 0.12)
        pk, techo = picos(e, ventana_a, ventana_b)
        va, vb = voz_activa(e, ventana_a, ventana_b, techo)
        a2, b2 = max(ventana_a, va - 0.02), min(ventana_b, vb + 0.05)
        if b2 - a2 < 0.15:
            a2, b2 = a, b
        ws = c["palabras"]
        sils = [sil_palabra(w["w"]) for w in ws]
        N = sum(sils)
        # posiciones esperadas de cada núcleo: reparto uniforme del tramo de voz
        paso = (b2 - a2) / N
        esperados = [a2 + paso * (k + 0.45) for k in range(N)]
        pk = [(t, p) for t, p in pk if a2 - 0.02 <= t <= b2]
        asig = emparejar(esperados, pk)
        n_pico += sum(x is not None for x in asig)
        # interpola las sílabas sin pico entre sus vecinas
        tt = np.array([x if x is not None else np.nan for x in asig], dtype=float)
        ok = ~np.isnan(tt)
        if ok.sum() >= 2:
            tt = np.interp(np.arange(N), np.where(ok)[0], tt[ok])
        else:
            tt = np.array(esperados)
        k, inicios = 0, []
        for s in sils:
            inicios.append(tt[k] - ATAQUE)
            k += s
        inicios[0] = a2
        for i in range(1, len(inicios)):
            inicios[i] = min(max(inicios[i], inicios[i - 1] + 0.06), b2 - 0.05)
        for i, w in enumerate(ws):
            ini = round(inicios[i], 3)
            fin = round(inicios[i + 1] if i + 1 < len(ws) else b2, 3)
            cambios.append(abs(ini - w["ini"]))
            w["ini"], w["fin"] = ini, max(fin, ini + 0.05)
            n_pal += 1
        c["ini"], c["fin"] = round(a2, 3), round(b2, 3)
    info["palabras_afinadas_con_audio"] = True
    (TR / "narracion_tiempos.json").write_text(json.dumps(info, indent=1, ensure_ascii=False))
    ch = np.array(cambios)
    print(f"{n_pal} palabras; núcleos medidos para {n_pico} sílabas; "
          f"desplazamiento medio {ch.mean() * 1000:.0f} ms, p90 {np.percentile(ch, 90) * 1000:.0f} ms, "
          f"máx {ch.max() * 1000:.0f} ms")


if __name__ == "__main__":
    main()
