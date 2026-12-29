"""Une los 6 audios de narración, normaliza la voz y saca tiempos de frase y palabra.

1. Orden fijo (PROMPT): parte1-parte2, parte3, parte3b, parte4, parte5, parte6*.
2. Entre partes se deja PAUSA_ENTRE_PARTES s de silencio (los mp3 no traen silencio
   al principio ni al final; dentro de cada parte se respetan sus pausas tal cual).
3. Voz: loudnorm a dos pasadas -16 LUFS, pico real -1 dBTP, 48 kHz.
4. Tiempos: el texto exacto está en narracion_tts.txt. Se parte en cláusulas
   (. ? ! … , ; :) y se alinean los cortes de cláusula con las pausas detectadas
   (silencedetect) por programación dinámica, usando como predicción la proporción
   de letras. Dentro de cada cláusula las palabras se reparten por número de letras.
   Es una aproximación (no hay reconocimiento de voz); las frases suelen quedar a
   ±0,2 s, las palabras dentro de la frase pueden bailar algo más.

Salida: trabajo/voz.wav, trabajo/narracion_tiempos.json, render/hojas/narracion.txt
"""
import json
import re
import subprocess
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parent.parent
NAR = BASE / "media" / "narracion"
PAUSA_ENTRE_PARTES = 0.8
ORDEN = [("parte1-parte2", ["PARTE 1", "PARTE 2"]), ("parte3", ["PARTE 3:"]), ("parte3b", ["PARTE 3b"]),
         ("parte4", ["PARTE 4"]), ("parte5", ["PARTE 5"]), ("parte6", ["PARTE 6"])]
# cómo se escribe en pantalla lo que el texto TTS escribe "como suena"
MOSTRAR = [(r"\bDeif\b", "Dave"), (r"\bequis de\b", "XD"), (r"\bxd\b", "XD"), (r"\bpvz\b", "PvZ"),
           (r"\bzomgirasolecitos\b", "ZonGirasolecitos")]


def archivo(stem):
    c = sorted(NAR.glob(stem + "*.mp3")) if stem == "parte6" else [NAR / f"{stem}.mp3"]
    c = [p for p in c if p.exists()]
    if not c:
        raise SystemExit(f"FALTA el audio {stem}.mp3 en media/narracion")
    return c[0]


def duracion(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]).strip())


def silencios(p, ruido="-35dB", d=0.15):
    out = subprocess.run(["ffmpeg", "-v", "info", "-i", str(p), "-af", f"silencedetect=n={ruido}:d={d}",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return list(zip(s, e))


def textos():
    t = (BASE / "narracion_tts.txt").read_text()
    bloques = re.split(r"^===== (.+?) =====\s*$", t, flags=re.M)
    sec = {bloques[i].strip(): bloques[i + 1].strip() for i in range(1, len(bloques), 2)}
    res = {}
    for stem, claves in ORDEN:
        partes = []
        for k in claves:
            m = [v for n, v in sec.items() if n.startswith(k)]
            if not m:
                raise SystemExit(f"No encuentro la sección {k} en narracion_tts.txt")
            partes.append((next(n for n in sec if n.startswith(k)), m[0]))
        res[stem] = partes
    return res


def clausulas(texto):
    """Lista de (texto, fuerza): fuerza 2 = fin de frase, 1 = coma/punto y coma."""
    texto = re.sub(r"\s+", " ", texto)
    trozos = re.findall(r"[^.!?…,;:]+(?:[.!?…]+[»\"]?|[,;:]|$)", texto)
    out = []
    for tr in trozos:
        tr = tr.strip()
        if not tr:
            continue
        f = 2 if re.search(r"[.!?…]+[»\"]?$", tr) else 1 if re.search(r"[,;:]$", tr) else 2
        if out and len(re.sub(r"\W", "", tr)) < 3:      # trocito sin letras: pégalo al anterior
            out[-1] = (out[-1][0] + " " + tr, max(out[-1][1], f))
        else:
            out.append((tr, f))
    return out


def letras(s):
    return len(re.sub(r"[^\wáéíóúüñÁÉÍÓÚÜÑ]", "", s)) + 0.6 * len(s.split())


def alinear(cl, sil, dur):
    """Asigna a cada fin de cláusula (menos el último) un hueco de silencio o ninguno."""
    hablado = dur - sum(e - s for s, e in sil)
    L = np.array([letras(c) for c, _ in cl])
    cum = np.cumsum(L) / L.sum()
    gaps = [((s + e) / 2, s, e) for s, e in sil if 0.05 < s and e < dur - 0.05]

    def t_habla(x):   # tiempo real en que se ha hablado una fracción x del habla (saltando silencios)
        objetivo, t, acum = x * hablado, 0.0, 0.0
        for s, e in sil:
            if acum + (s - t) >= objetivo:
                return t + (objetivo - acum)
            acum += s - t
            t = e
        return t + (objetivo - acum)

    pred = [t_habla(c) for c in cum[:-1]]
    n, m = len(pred), len(gaps)
    INF = 1e9
    # dp[i][j]: coste usando las i primeras fronteras y los j primeros huecos
    dp = np.full((n + 1, m + 1), INF)
    bt = np.zeros((n + 1, m + 1), dtype=int)
    dp[0, :] = 0
    for i in range(1, n + 1):
        fuerza = cl[i - 1][1]
        salto = 2.5 if fuerza == 2 else 0.6
        for j in range(0, m + 1):
            # frontera sin hueco
            best, arg = dp[i - 1, j] + salto, -1
            if j > 0:
                g = gaps[j - 1]
                c = dp[i - 1, j - 1] + abs(pred[i - 1] - g[0]) * 1.0 - (0.3 if fuerza == 2 else 0)
                if c < best:
                    best, arg = c, 1
                # hueco sin frontera (pausa interna): coste según su largo
                c2 = dp[i, j - 1] + (0.8 if g[2] - g[1] > 0.38 else 0.15)
                if c2 < best:
                    best, arg = c2, 2
            dp[i, j], bt[i, j] = best, arg
    # reconstruir
    i, j = n, int(np.argmin(dp[n]))
    asig = [None] * n
    while i > 0:
        a = bt[i, j]
        if a == 1:
            asig[i - 1] = gaps[j - 1]; i -= 1; j -= 1
        elif a == 2:
            j -= 1
        else:
            i -= 1
    # tiempos: inicio y fin de cada cláusula
    bordes = []
    for k in range(n):
        if asig[k]:
            bordes.append((asig[k][1], asig[k][2]))
        else:
            bordes.append(None)
    # interpolar las fronteras sin hueco entre anclas
    t_ini = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    t_fin = sil[-1][0] if sil and sil[-1][1] > dur - 0.05 else dur
    anclas = [(0, t_ini)] + [(k + 1, b[1]) for k, b in enumerate(bordes) if b] + [(n + 1, None)]
    res = []
    ini = t_ini
    for k in range(n + 1):
        if k < n and bordes[k]:
            fin, sig = bordes[k]
        elif k == n:
            fin, sig = t_fin, None
        else:
            # buscar ancla siguiente
            k2 = next((q for q in range(k + 1, n) if bordes[q]), None)
            fin_a = bordes[k2][0] if k2 is not None else t_fin
            peso = L[k:(k2 + 1 if k2 is not None else n + 1)]
            fin = ini + (fin_a - ini) * L[k] / peso.sum()
            sig = fin
        res.append((ini, fin))
        ini = sig
    return res, sum(1 for b in bordes if b), n


def silabas(s):
    """Núcleos vocálicos aproximados (la voz TTS va a ritmo casi constante por sílaba)."""
    s = s.lower()
    n = len(re.findall(r"[aeiouáéíóúü]+", s))
    n += len(re.findall(r"\d", s)) * 2          # números se leen largos
    return max(1, n) + 0.15 * len(re.findall(r"[,;:]", s))


def alinear2(cl, sil, dur):
    """Programación dinámica por duración: cada tramo de habla entre dos pausas elegidas debe
    durar lo que sus sílabas / velocidad. Las fronteras de frase sin pausa se penalizan."""
    gaps = [(s, e) for s, e in sil if 0.05 < s and e < dur - 0.05]
    t_ini = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    t_fin = sil[-1][0] if sil and sil[-1][1] > dur - 0.05 else dur
    # puntos de corte: 0 = inicio, 1..m = huecos, m+1 = final
    ini_pt = [t_ini] + [e for s, e in gaps] + [None]
    fin_pt = [None] + [s for s, e in gaps] + [t_fin]
    m = len(gaps)
    hab = [0.0]
    for k in range(m):    # tiempo de habla (sin pausas) hasta el hueco k+1
        prev = t_ini if k == 0 else gaps[k - 1][1]
        hab.append(hab[-1] + gaps[k][0] - prev)
    hab_total = hab[-1] + (t_fin - (gaps[-1][1] if gaps else t_ini))
    def habla(a, b):     # habla entre punto a (inicio tras hueco a) y punto b (antes de hueco b)
        hb = hab_total if b == m + 1 else hab[b]
        return hb - hab[a]
    S = np.array([silabas(c) for c, _ in cl])
    rate = hab_total / S.sum()
    n = len(cl)
    INF = 1e18
    dp = np.full((n + 1, m + 2), INF)
    bt = {}
    dp[0, 0] = 0
    for i in range(1, n + 1):
        for j in range(1, m + 2):
            best, arg = INF, None
            for k in range(max(0, i - 4), i):
                sk = S[k:i].sum() * rate
                # fronteras internas sin pausa
                pen = sum(1.5 if cl[q][1] == 2 else 0.25 for q in range(k, i - 1))
                for g in range(max(0, j - 8), j):
                    if dp[k, g] >= INF:
                        continue
                    d = habla(g, j)
                    if d <= 0.05:
                        continue
                    skipped = j - g - 1
                    c = dp[k, g] + (d - sk) ** 2 / max(0.3, sk) * 4 + pen + skipped * 0.6
                    if c < best:
                        best, arg = c, (k, g)
            dp[i, j], bt[(i, j)] = best, arg
    # reconstrucción
    i, j = n, m + 1
    tramos = []
    while i > 0:
        k, g = bt[(i, j)]
        tramos.append((k, i, g, j))
        i, j = k, g
    tramos.reverse()
    res = [None] * n
    ancladas = 0
    for k, i, g, j in tramos:
        a, b = ini_pt[g], fin_pt[j]
        # huecos saltados dentro del tramo: repartir el habla real (sin pausas) por sílabas
        pts = [(a, None)]
        for q in range(g + 1, j):
            pts.append(gaps[q - 1])
        segs = []
        t = a
        for q in range(g + 1, j):
            segs.append((t, gaps[q - 1][0])); t = gaps[q - 1][1]
        segs.append((t, b))
        tot = sum(y - x for x, y in segs)
        def t_de(frac):
            obj = frac * tot
            for x, y in segs:
                if obj <= y - x:
                    return x + obj
                obj -= y - x
            return segs[-1][1]
        cum = np.concatenate([[0], np.cumsum(S[k:i])]) / S[k:i].sum()
        for q in range(k, i):
            res[q] = (t_de(cum[q - k]), t_de(cum[q - k + 1]))
        ancladas += 1
    return res, len(tramos) - 1, n - 1


def palabras(texto, ini, fin):
    ws = texto.split()
    L = np.array([silabas(w) + 0.25 for w in ws])
    c = np.concatenate([[0], np.cumsum(L)]) / L.sum()
    return [{"w": w, "ini": round(ini + (fin - ini) * c[i], 3), "fin": round(ini + (fin - ini) * c[i + 1], 3)}
            for i, w in enumerate(ws)]


def mostrar(s):
    for a, b in MOSTRAR:
        s = re.sub(a, b, s, flags=re.I)
    return s


def main():
    tx = textos()
    trabajo = BASE / "trabajo"
    trabajo.mkdir(exist_ok=True)
    piezas, info, t0 = [], {"pausa_entre_partes": PAUSA_ENTRE_PARTES, "partes": [], "clausulas": []}, 0.0
    for idx, (stem, _) in enumerate(ORDEN):
        p = archivo(stem)
        dur = duracion(p)
        sil = silencios(p)
        secciones = tx[stem]
        cl = []
        for nombre, texto in secciones:
            for c, f in clausulas(texto):
                cl.append((c, f, nombre))
        tiempos, ancladas, fronteras = alinear2([(c, f) for c, f, _ in cl], sil, dur)
        info["partes"].append({"audio": p.name, "inicio": round(t0, 3), "duracion": round(dur, 3),
                               "secciones": [n for n, _ in secciones], "pausas_detectadas": len(sil),
                               "fronteras_ancladas_a_pausa": f"{ancladas}/{fronteras}"})
        for (c, f, nombre), (a, b) in zip(cl, tiempos):
            info["clausulas"].append({"parte": stem, "seccion": nombre, "texto": c, "pantalla": mostrar(c),
                                      "ini": round(t0 + a, 3), "fin": round(t0 + b, 3),
                                      "palabras": palabras(mostrar(c), t0 + a, t0 + b)})
        piezas.append(p)
        t0 += dur + (PAUSA_ENTRE_PARTES if idx < len(ORDEN) - 1 else 0)
        print(f"{p.name:22s} {dur:7.2f}s  pausas={len(sil):3d}  fronteras ancladas {ancladas}/{fronteras}")
    info["duracion_total"] = round(t0, 3)
    # concatenar + normalizar
    entradas, filtro = [], []
    for i, p in enumerate(piezas):
        entradas += ["-i", str(p)]
        filtro.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]")
    cad = ""
    for i in range(len(piezas)):
        cad += f"[a{i}]"
        if i < len(piezas) - 1:
            filtro.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{PAUSA_ENTRE_PARTES}[s{i}]")
            cad += f"[s{i}]"
    filtro.append(f"{cad}concat=n={2 * len(piezas) - 1}:v=0:a=1[cat]")
    crudo = trabajo / "voz_cruda.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", ";".join(filtro),
                    "-map", "[cat]", "-c:a", "pcm_s16le", str(crudo)], check=True)
    med = subprocess.run(["ffmpeg", "-v", "info", "-i", str(crudo), "-af",
                          "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    j = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
    voz = trabajo / "voz.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(crudo), "-af",
                    f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
                    f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:"
                    "linear=true,alimiter=limit=0.84:attack=2:release=50:level=false,aresample=48000",
                    "-c:a", "pcm_s16le", str(voz)], check=True)
    fin = subprocess.run(["ffmpeg", "-v", "info", "-i", str(voz), "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    info["voz_final"] = {"lufs": float(re.findall(r"I:\s+(-?[\d.]+) LUFS", fin)[-1]),
                         "pico_dbfs": float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", fin)[-1]),
                         "duracion": duracion(voz)}
    print("voz final", info["voz_final"], "total", info["duracion_total"])
    (trabajo / "narracion_tiempos.json").write_text(json.dumps(info, indent=1, ensure_ascii=False))
    with open(BASE / "render" / "hojas" / "narracion.txt", "w") as f:
        for c in info["clausulas"]:
            f.write(f"{c['ini']:8.2f} {c['fin']:8.2f}  {c['pantalla']}\n")


if __name__ == "__main__":
    main()
