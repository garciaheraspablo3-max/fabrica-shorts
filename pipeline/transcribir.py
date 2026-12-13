"""Transcribe con Whisper (faster-whisper, modelo 'small', CPU) los audios de una carpeta que aún no tengan
<audio>.palabras.json, y guarda ese JSON: [{"texto", "inicio", "fin"}, ...] (segundos del audio).

Uso:  python pipeline/transcribir.py voces [--forzar]
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path


def transcribir(audio: Path, modelo) -> list[dict]:
    import numpy as np
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                           check=True, capture_output=True).stdout
    segs, _ = modelo.transcribe(np.frombuffer(crudo, dtype=np.float32).copy(), language="es",
                                word_timestamps=True, beam_size=5, vad_filter=False)
    return [{"texto": w.word.strip(), "inicio": round(w.start, 3), "fin": round(w.end, 3)}
            for sg in segs for w in (sg.words or [])]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()
    pend = [p for ext in ("mp3", "wav", "m4a") for p in sorted(Path(a.carpeta).rglob(f"*.{ext}"))
            if a.forzar or not p.with_suffix(".palabras.json").exists()]
    if not pend:
        print("No hay audios nuevos que transcribir.")
        return
    from faster_whisper import WhisperModel
    modelo = WhisperModel("small", device="cpu", compute_type="int8")
    for p in pend:
        palabras = transcribir(p, modelo)
        p.with_suffix(".palabras.json").write_text(json.dumps(palabras, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{p}: {len(palabras)} palabras")
        print(" ".join(w["texto"] for w in palabras))


if __name__ == "__main__":
    main()
