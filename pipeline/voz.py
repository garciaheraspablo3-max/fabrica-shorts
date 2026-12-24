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
import math
import re
import shutil
import struct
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


# ------------------------------------------------ voz grabada (MP3 del usuario) ---
RAIZ = Path(__file__).resolve().parent.parent


def voz_grabada(plan: dict) -> tuple[Path, Path] | None:
    """(audio, transcripción) si existe voces/<canal>/<ARCHIVO>.mp3|wav|m4a con su <ARCHIVO>.palabras.json al lado."""
    for ext in ("mp3", "wav", "m4a"):
        audio = RAIZ / "voces" / (plan.get("canal") or "") / f"{plan['archivo']}.{ext}"
        if audio.exists() and audio.with_suffix(".palabras.json").exists():
            return audio, audio.with_suffix(".palabras.json")
    return None


def generar_con_voz_grabada(plan: dict, trabajo: Path, audio: Path, transcripcion: Path) -> dict:
    """El guion ya se escribió con los tiempos de esta voz (generar_guiones.py): la voz es una sola toma que empieza
    en el segundo 0 del Short. Se corta en los límites de las escenas, así cada trozo va justo al principio de su escena
    (sin retraso) y, puestos uno tras otro, suenan como el MP3 original. Los subtítulos usan los tiempos de Whisper."""
    destino = Path(trabajo) / "voz"
    destino.mkdir(parents=True, exist_ok=True)
    palabras = leer_json(transcripcion)
    dur_audio = inspeccionar(audio)["duracion"]
    out = {"motor": "grabada", "archivo_grabado": str(audio.relative_to(RAIZ)), "escenas": []}
    escenas = plan["escenas"]
    # Primero a WAV entero y luego se corta: saltar (-ss) dentro de un MP3 deja muda la primera décima de cada trozo
    # y se comía media palabra cuando el corte caía en mitad de una.
    completo = destino / "completa.wav"
    ejecutar(["ffmpeg", "-y", "-v", "error", "-i", audio, "-ar", "48000", "-ac", "1", completo])
    for k, e in enumerate(escenas):
        a = e["inicio"]
        b = e["fin"] if k + 1 < len(escenas) else max(e["fin"], dur_audio)
        b = min(b, dur_audio)
        ws = [w for w in palabras if a <= w["inicio"] < b or (k + 1 == len(escenas) and w["inicio"] >= b)]
        if b - a < 0.05:
            out["escenas"].append({"indice": e["indice"], "archivo": None, "duracion": 0.0, "palabras": [], "motor": None})
            continue
        archivo = destino / f"voz_{e['indice']:02d}.wav"
        ejecutar(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", completo, "-c:a", "pcm_s16le", archivo])
        rel = [{"texto": w["texto"], "inicio": round(max(0.0, w["inicio"] - a), 3), "fin": round(max(0.05, w["fin"] - a), 3)} for w in ws]
        out["escenas"].append({"indice": e["indice"], "archivo": str(archivo), "duracion": round(b - a, 3), "palabras": rel,
                               "motor": "grabada", "tiempos_reales": True, "retraso": 0.0, "exacta": True})
        log(f"  Escena {e['indice']+1} {e['nombre']}: voz grabada {a:.2f}-{b:.2f} s, {len(rel)} palabras")
    guardar_json(out, Path(trabajo) / "voz.json")
    return out


def generar(plan: dict, trabajo: Path, motor: str | None = None) -> dict:
    grabada = voz_grabada(plan)
    if grabada and motor != "prueba":
        return generar_con_voz_grabada(plan, trabajo, *grabada)
    aj = cargar_ajustes()["voz"]
    motor = motor or aj["motor"]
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
        log(f"  Escena {e['indice']+1} {e['nombre']}: voz {dur:.2f}s ({usado})")
    guardar_json(out, Path(trabajo) / "voz.json")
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
