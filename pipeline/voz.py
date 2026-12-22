"""Genera la narración (VOZ:) de cada escena y mide su duración real y el tiempo de cada palabra.

Motores (ajustes.yaml -> voz.motor, o --motor):
  edge    edge-tts, voz es-ES-AlvaroNeural (gratis, necesita internet)
  piper   piper con un modelo es_ES gratuito (alternativa si edge falla)
  prueba  voz sintética de pitidos, SOLO para tests sin internet. No es voz humana.

Uso:  python pipeline/voz.py --trabajo trabajo [--motor edge]
Lee trabajo/plan.json y escribe trabajo/voz/voz_NN.* y trabajo/voz.json
"""
from __future__ import annotations

import argparse
import asyncio
import json
import math
import re
import shutil
import struct
import subprocess
import sys
import wave
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import cargar_ajustes, ejecutar, guardar_json, leer_json, log
from pipeline.inspeccion import inspeccionar


def palabras_de(texto: str) -> list[str]:
    return [w for w in re.split(r"\s+", texto.strip()) if w]


def repartir_palabras(texto: str, duracion: float) -> list[dict]:
    """Reparte las palabras en el tiempo según su longitud (cuando el motor no da tiempos por palabra)."""
    ws = palabras_de(texto)
    if not ws:
        return []
    ini, fin = 0.05, max(0.2, duracion - 0.08)
    pesos = [len(w) + 2 + (3 if re.search(r"[,.;:!?¿¡]$", w) else 0) for w in ws]
    total, t, out = sum(pesos), ini, []
    for w, p in zip(ws, pesos):
        d = (fin - ini) * p / total
        out.append({"texto": w, "inicio": round(t, 3), "fin": round(t + d, 3)})
        t += d
    return out


def _alinear(texto: str, eventos: list[dict], duracion: float) -> list[dict]:
    """Asocia los tiempos del motor con las palabras reales del guion (para que el subtítulo lleve su puntuación)."""
    ws = palabras_de(texto)
    if eventos and len(eventos) == len(ws):
        return [{"texto": w, "inicio": e["inicio"], "fin": e["fin"]} for w, e in zip(ws, eventos)]
    return repartir_palabras(texto, duracion)


# -------------------------------------------------------------- motores ---
async def _edge(texto: str, destino: Path, aj: dict) -> list[dict]:
    import edge_tts
    kw = dict(rate=aj["velocidad"], pitch=aj["tono"])
    try:
        com = edge_tts.Communicate(texto, aj["voz_edge"], boundary="WordBoundary", **kw)
    except TypeError:  # versiones antiguas sin 'boundary'
        com = edge_tts.Communicate(texto, aj["voz_edge"], **kw)
    eventos = []
    with open(destino, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                ini = ch["offset"] / 1e7
                eventos.append({"texto": ch["text"], "inicio": round(ini, 3), "fin": round(ini + ch["duration"] / 1e7, 3)})
    if destino.stat().st_size < 500:
        raise RuntimeError("edge-tts devolvió un audio vacío")
    return eventos


def _piper(texto: str, destino: Path, aj: dict) -> list[dict]:
    exe = shutil.which("piper")
    if not exe:
        raise RuntimeError("piper no está instalado")
    modelo = aj["piper_modelo"]
    ruta = Path(modelo)
    if not ruta.exists():
        ruta = Path.home() / ".local/share/piper" / f"{modelo}.onnx"
    if not ruta.exists():
        raise RuntimeError(f"No se encuentra el modelo de piper: {ruta}")
    import subprocess
    r = subprocess.run([exe, "--model", str(ruta), "--output_file", str(destino)], input=texto, text=True, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError("piper falló: " + r.stderr[-300:])
    return []


def _prueba(texto: str, destino: Path, aj: dict) -> list[dict]:
    """Pitidos por palabra con ritmo parecido al habla (≈ 2.6 palabras/s). Solo para pruebas."""
    sr, ws, eventos, muestras, t = 24000, palabras_de(texto), [], [], 0.0
    for i, w in enumerate(ws):
        d = max(0.18, 0.075 * len(w) + 0.10)
        frec = 180 + (hash(w) % 120)
        n = int(sr * d)
        muestras += [int(9000 * math.sin(2 * math.pi * frec * k / sr) * min(1, k / 300, (n - k) / 300)) for k in range(n)]
        eventos.append({"texto": w, "inicio": round(t, 3), "fin": round(t + d, 3)})
        t += d
        pausa = int(sr * 0.06)
        muestras += [0] * pausa
        t += 0.06
    with wave.open(str(destino), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(struct.pack(f"<{len(muestras)}h", *muestras))
    return eventos


def sintetizar(texto: str, base: Path, aj: dict, motor: str) -> tuple[Path, list[dict], str]:
    """Devuelve (archivo, eventos_por_palabra, motor_usado). Prueba edge 3 veces y luego piper."""
    errores = []
    orden = [motor] + (["piper"] if motor == "edge" else [])
    for m in orden:
        for intento in range(3 if m == "edge" else 1):
            try:
                if m == "edge":
                    destino = base.with_suffix(".mp3")
                    ev = asyncio.run(_edge(texto, destino, aj))
                elif m == "piper":
                    destino = base.with_suffix(".wav")
                    ev = _piper(texto, destino, aj)
                else:
                    destino = base.with_suffix(".wav")
                    ev = _prueba(texto, destino, aj)
                return destino, ev, m
            except Exception as e:
                errores.append(f"{m} (intento {intento+1}): {type(e).__name__}: {str(e)[:150]}")
                if m == "edge" and intento < 2:
                    import time; time.sleep(2 * (intento + 1))
    raise RuntimeError("No se pudo generar la voz. " + " | ".join(errores))


def _pct(v: str) -> int:
    m = re.match(r"^([+-]?\d+)%$", str(v).strip())
    return int(m.group(1)) if m else 0


# ------------------------------------------------------- voz grabada por el usuario ---
RAIZ = Path(__file__).resolve().parent.parent


def _norm(w: str) -> str:
    import unicodedata
    w = unicodedata.normalize("NFD", w.lower())
    return "".join(c for c in w if c.isalnum() and not unicodedata.combining(c))


def voz_del_usuario(plan: dict) -> Path | None:
    """MP3/WAV con la voz que el usuario quiere para este guion: voces/<canal>/<ARCHIVO>.(mp3|wav|m4a) del repositorio."""
    for ext in ("mp3", "wav", "m4a"):
        p = RAIZ / "voces" / plan.get("canal", "pvz") / f"{plan['archivo']}.{ext}"
        if p.exists():
            return p
    return None


def transcribir(audio: Path, trabajo: Path) -> list[dict]:
    """Palabras con su segundo exacto (Whisper 'small', gratis y local; el modelo se descarga la primera vez).
    Si existe <audio>.palabras.json se usa esa transcripción ya hecha."""
    cache = audio.with_suffix(".palabras.json")
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    from faster_whisper import WhisperModel
    modelo = WhisperModel("small", device="cpu", compute_type="int8")
    # el audio se decodifica con ffmpeg (16 kHz mono) y se pasa ya en memoria: así no depende de la versión de PyAV
    import numpy as np
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                           check=True, capture_output=True).stdout
    segs, _ = modelo.transcribe(np.frombuffer(crudo, dtype=np.float32).copy(), language="es", word_timestamps=True, beam_size=5, vad_filter=False)
    palabras = [{"texto": w.word.strip(), "inicio": round(w.start, 3), "fin": round(w.end, 3)} for sg in segs for w in (sg.words or [])]
    (Path(trabajo) / "voz" / "transcripcion.json").write_text(json.dumps(palabras, ensure_ascii=False, indent=1), encoding="utf-8")
    return palabras


def alinear_con_guion(textos: list[str], reconocidas: list[dict], dur_audio: float) -> tuple[list[list[dict]], float]:
    """Asigna a cada palabra del guion (de cada escena) su tiempo en el audio. Devuelve (palabras por escena, fracción reconocida)."""
    import difflib
    guion = [(i, w) for i, t in enumerate(textos) for w in palabras_de(t)]
    g = [_norm(w) for _, w in guion]
    r = [_norm(x["texto"]) for x in reconocidas]
    mapa = {}
    sm = difflib.SequenceMatcher(None, g, r, autojunk=False)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            mapa[a + k] = b + k
    tiempos = [None] * len(guion)
    for gi, ri in mapa.items():
        tiempos[gi] = (reconocidas[ri]["inicio"], reconocidas[ri]["fin"])
    # palabras del guion que el reconocedor oyó distinto (p. ej. «pegote» → «begote»): toman el tiempo de lo que se oyó
    # en su sitio, y esas palabras oídas NO se añaden como palabras de más (si no, el subtítulo saldría repetido)
    # Si lo dicho es otra frase distinta (más de 2 palabras cambiadas, p. ej. el usuario grabó otro gancho), los subtítulos
    # llevan LO QUE SE DICE: esas palabras del guion se quitan y las oídas entran como subtítulo en la escena de ese trozo.
    sustituidas, omitidas, habladas = set(), set(), {}
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op != "replace":
            continue
        if max(a2 - a1, b2 - b1) > 2:
            omitidas.update(range(a1, a2))
            for q in range(b1, b2):
                habladas[q] = guion[a1][0]
            continue
        ini, fin = reconocidas[b1]["inicio"], reconocidas[b2 - 1]["fin"]
        paso = (fin - ini) / (a2 - a1)
        for q in range(a1, a2):
            tiempos[q] = (round(ini + (q - a1) * paso, 3), round(ini + (q - a1 + 1) * paso, 3))
        sustituidas.update(range(b1, b2))
    # frase del guion que NO se dice en el audio (varias palabras seguidas sin hueco donde quepan): no lleva subtítulo
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == "delete" and a2 - a1 >= 3:
            hueco = (reconocidas[b1]["inicio"] if b1 < len(reconocidas) else dur_audio) - (reconocidas[b1 - 1]["fin"] if b1 > 0 else 0.0)
            if hueco / (a2 - a1) < 0.15:
                omitidas.update(range(a1, a2))
    # palabras no reconocidas: se reparten entre las vecinas que sí
    for q in omitidas:     # para repartir las no reconocidas: las omitidas ocupan el tiempo de lo que se dijo en su lugar
        tiempos[q] = tiempos[q] or None
    k = 0
    while k < len(guion):
        if tiempos[k] is not None:
            k += 1
            continue
        j = k
        while j < len(guion) and tiempos[j] is None:
            j += 1
        ini = tiempos[k - 1][1] if k > 0 else 0.0
        fin = tiempos[j][0] if j < len(guion) else dur_audio
        paso = max(0.05, (fin - ini) / (j - k))
        for q in range(k, j):
            tiempos[q] = (round(ini + (q - k) * paso, 3), round(ini + (q - k + 1) * paso, 3))
        k = j
    por_escena = [[] for _ in textos]
    for q, ((i, w), (a, b)) in enumerate(zip(guion, tiempos)):
        if q not in omitidas:
            por_escena[i].append({"texto": w, "inicio": a, "fin": b})
    # palabras que se dicen en la voz pero no están en el guion (p. ej. «te lo explico» al final):
    # también llevan subtítulo, en la escena de la palabra del guion anterior (o de la siguiente si van al principio)
    usadas, inv = set(mapa.values()) | sustituidas, {ri: gi for gi, ri in mapa.items()}
    for ri, x in enumerate(reconocidas):
        if ri in usadas or not _norm(x["texto"]):
            continue
        if ri in habladas:
            i = habladas[ri]
            por_escena[i].append({"texto": x["texto"], "inicio": x["inicio"], "fin": x["fin"], "extra": True, "dicha": True})
            por_escena[i].sort(key=lambda w: w["inicio"])
            continue
        ant = next((inv[q] for q in range(ri - 1, -1, -1) if q in inv), None)
        sig = next((inv[q] for q in range(ri + 1, len(reconocidas)) if q in inv), None)
        gi = ant if ant is not None else sig
        if gi is None:
            continue
        i = guion[gi][0]
        por_escena[i].append({"texto": x["texto"], "inicio": x["inicio"], "fin": x["fin"], "extra": True})
        por_escena[i].sort(key=lambda w: w["inicio"])
    return por_escena, (len(mapa) / len(guion) if guion else 0.0)


def generar_con_voz_usuario(plan: dict, trabajo: Path, audio: Path) -> dict:
    destino = Path(trabajo) / "voz"
    destino.mkdir(parents=True, exist_ok=True)
    dur_audio = inspeccionar(audio)["duracion"]
    original, factor = audio, 1.0
    objetivo = plan.get("duracion")
    aire = 0.6                                   # el Short dura la voz + 0,6 s
    if objetivo and dur_audio + aire > objetivo + 0.05:
        # la voz no cabe en la DURACION del guion: se acelera lo justo (sin cambiar el tono), sin tocar el texto
        factor = dur_audio / (objetivo - aire)
        maximo = cargar_ajustes().get("voz_usuario", {}).get("aceleracion_max", 1.15)
        if factor > maximo:
            raise SystemExit(f"La voz {audio.name} dura {dur_audio:.1f} s y el guion pide {objetivo:g} s: habría que acelerarla x{factor:.2f} "
                             f"(más de x{maximo:g}) y no se entendería bien. Avisa al usuario antes de renderizar.")
        acelerada = destino / "voz_acelerada.wav"
        ejecutar(["ffmpeg", "-y", "-v", "error", "-i", audio, "-af", f"atempo={factor:.4f}", "-ar", "48000", acelerada])
        log(f"  Voz del usuario acelerada x{factor:.3f} ({dur_audio:.2f} s -> {dur_audio / factor:.2f} s) para que el Short dure {objetivo:g} s.")
        audio, dur_audio = acelerada, inspeccionar(acelerada)["duracion"]
    reconocidas = transcribir(audio, trabajo)
    escenas = [e for e in plan["escenas"]]
    por_escena, frac = alinear_con_guion([e["voz"] for e in escenas], reconocidas, dur_audio)
    corr = {_norm(k): v for k, v in (cargar_ajustes().get("correcciones_voz") or {}).items()}   # p. ej. explicó → explico (palabras fuera del guion)
    cambios = {_norm(k): v for k, v in (cargar_ajustes().get("cambios_voz") or {}).items()}   # el guion pone una palabra y la voz dice otra: manda la voz
    for ws in por_escena:
        for w in ws:
            if not w.get("extra") and _norm(w["texto"]) in cambios:
                w["texto"] = cambios[_norm(w["texto"])]
            if w.get("extra") and _norm(w["texto"]) in corr:
                fin = re.sub(r"^[\w¿¡]+", "", w["texto"].lstrip("¿¡"))   # conserva la puntuación final
                w["texto"] = corr[_norm(w["texto"])] + (fin if not fin[:1].isalnum() else "")
    log(f"  Voz del usuario {audio.name} ({dur_audio:.1f} s): {len(reconocidas)} palabras reconocidas; {frac:.0%} de las palabras del guion encontradas.")
    if frac < 0.6:
        raise SystemExit(f"La voz {audio.name} no coincide con el texto del guion (solo se encontró el {frac:.0%} de las palabras). "
                         "Revisa que sea el audio de este guion.")
    inicios = [ws[0]["inicio"] if ws else None for ws in por_escena]
    out = {"motor": "usuario", "archivo_usuario": str(original.relative_to(RAIZ)), "palabras_encontradas": round(frac, 3), "escenas": [],
           "aceleracion": round(factor, 4), "oido": " ".join(x["texto"] for x in reconocidas)}
    for k, (e, ws) in enumerate(zip(escenas, por_escena)):
        if not ws:
            out["escenas"].append({"indice": e["indice"], "archivo": None, "duracion": 0.0, "palabras": [], "motor": None})
            continue
        a = 0.0 if k == 0 else max(0.0, inicios[k] - 0.06)
        sig = next((x for x in inicios[k + 1:] if x is not None), None)
        b = (sig - 0.06) if sig is not None else min(dur_audio, max(w["fin"] for w in ws) + 0.35)
        archivo = destino / f"voz_{e['indice']:02d}.wav"
        ejecutar(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", audio, "-ar", "48000", archivo])
        rel = [{"texto": w["texto"], "inicio": round(max(0.0, w["inicio"] - a), 3), "fin": round(max(0.05, w["fin"] - a), 3)} for w in ws]
        out["escenas"].append({"indice": e["indice"], "archivo": str(archivo), "duracion": round(b - a, 3), "palabras": rel, "motor": "usuario",
                               "tiempos_reales": True, "tramo_en_audio": [round(a, 3), round(b, 3)]})
        log(f"  Escena {e['indice']+1} {e['nombre']}: voz del usuario {a:.2f}-{b:.2f} s ({b - a:.2f} s)")
    out["duracion_total"] = round(sum(x["duracion"] for x in out["escenas"]), 3)
    guardar_json(out, Path(trabajo) / "voz.json")
    return out


def generar(plan: dict, trabajo: Path, motor: str | None = None) -> dict:
    propia = voz_del_usuario(plan)
    if propia:      # el usuario pasó su propia voz para este guion: se usa esa (no se genera ninguna)
        return generar_con_voz_usuario(plan, trabajo, propia)
    return _generar_tts(plan, trabajo, motor)


def _generar_tts(plan: dict, trabajo: Path, motor: str | None = None) -> dict:
    """Voz de cada escena. Si con la velocidad normal la voz no cabe en la duración del guion, se repite TODO a una
    velocidad un poco mayor (la misma para todas las escenas, para que suene igual), hasta velocidad_max."""
    aj = dict(cargar_ajustes()["voz"])
    motor = motor or aj["motor"]
    out = _generar(plan, trabajo, motor, aj)
    objetivo = plan.get("duracion")
    if objetivo and motor == "edge":
        n = sum(1 for e in out["escenas"] if e["archivo"])
        disponible = objetivo - 0.3 - n * (aj["retraso_inicio_s"] + aj["margen_final_s"])
        for _ in range(2):
            total = sum(e["duracion"] for e in out["escenas"])
            if total <= disponible or disponible <= 0:
                break
            base = _pct(aj["velocidad"])
            nueva = min(int(aj.get("velocidad_max", "+35%").strip("%+")), base + int(math.ceil((total / disponible - 1) * 100 * (1 + base / 100))) + 3)
            if nueva <= base:
                break
            log(f"  La voz dura {total:.1f} s y en {objetivo:g} s solo caben {disponible:.1f} s de voz: se repite toda a velocidad +{nueva}% (antes {aj['velocidad']}).")
            aj["velocidad"] = f"+{nueva}%"
            out = _generar(plan, trabajo, motor, aj)
    out["velocidad"] = aj["velocidad"]
    guardar_json(out, Path(trabajo) / "voz.json")
    return out


def _generar(plan: dict, trabajo: Path, motor: str, aj: dict) -> dict:
    destino = Path(trabajo) / "voz"
    destino.mkdir(parents=True, exist_ok=True)
    out = {"motor": motor, "escenas": []}
    for e in plan["escenas"]:
        texto = e["voz"].strip()
        if not texto:
            out["escenas"].append({"indice": e["indice"], "archivo": None, "duracion": 0.0, "palabras": [], "motor": None})
            continue
        archivo, eventos, usado = sintetizar(texto, destino / f"voz_{e['indice']:02d}", aj, motor)
        dur = inspeccionar(archivo)["duracion"]
        out["escenas"].append({"indice": e["indice"], "archivo": str(archivo), "duracion": round(dur, 3),
                               "palabras": _alinear(texto, eventos, dur), "motor": usado,
                               "tiempos_reales": bool(eventos and len(eventos) == len(palabras_de(texto)))})
        log(f"  Escena {e['indice']+1} {e['nombre']}: voz {dur:.2f}s ({usado}, velocidad {aj['velocidad']})")
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--trabajo", default="trabajo")
    p.add_argument("--motor", choices=["edge", "piper", "prueba"])
    a = p.parse_args(argv)
    plan = leer_json(Path(a.trabajo) / "plan.json")
    generar(plan, Path(a.trabajo), a.motor)


if __name__ == "__main__":
    main()
