"""Sintetiza la narración de un episodio largo, plano a plano, con edge-tts (voz de España).

Uso:  python largos/voz_largo.py textos.json carpeta_salida [--voz es-ES-AlvaroNeural] [--velocidad +4%]
textos.json: lista con el texto de cada plano ("" = plano sin voz), de `node largos/render.js --texto`.
Escribe <salida>/plano-NNN.mp3 y <salida>/voz.json = [{dur, palabras:[{w,t}]}] (t en s desde el inicio del plano).
"""
from __future__ import annotations

import argparse
import asyncio
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path


def norm(p: str) -> str:
    """Igual que U.norm del motor: minúsculas, sin tildes, solo [a-z0-9ñ]."""
    p = unicodedata.normalize("NFD", p.lower())
    p = "".join(ch for ch in p if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9ñ]", "", p)


def duracion(ruta: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


async def sintetizar(texto: str, destino: Path, voz: str, velocidad: str, tono: str) -> list[dict]:
    import edge_tts
    for intento in range(6):
        try:
            com = edge_tts.Communicate(texto, voz, rate=velocidad, pitch=tono, boundary="WordBoundary")
            palabras, audio = [], bytearray()
            async for ch in com.stream():
                if ch["type"] == "audio":
                    audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    palabras.append({"w": norm(ch["text"]), "t": round(ch["offset"] / 1e7, 3)})
            if not audio:
                raise RuntimeError("audio vacío")
            destino.write_bytes(bytes(audio))
            return [p for p in palabras if p["w"]]
        except Exception as e:  # noqa: BLE001
            espera = 2 + intento * 3
            print(f"  ! edge-tts ({e}); reintento en {espera} s", file=sys.stderr)
            await asyncio.sleep(espera)
    raise RuntimeError(f"edge-tts falló: {texto[:40]}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("textos")
    ap.add_argument("salida")
    ap.add_argument("--voz", default="es-ES-AlvaroNeural")
    ap.add_argument("--velocidad", default="+4%")
    ap.add_argument("--tono", default="-2Hz")
    a = ap.parse_args()
    textos = json.loads(Path(a.textos).read_text(encoding="utf-8"))
    out = Path(a.salida)
    out.mkdir(parents=True, exist_ok=True)
    res = []
    for i, tx in enumerate(textos):
        if not tx.strip():
            res.append({"dur": 0, "palabras": []})
            continue
        mp3 = out / f"plano-{i:03d}.mp3"
        # «comillas» y signos raros fuera para la síntesis (se leen igual)
        limpio = tx.replace("«", "").replace("»", "")
        palabras = asyncio.run(sintetizar(limpio, mp3, a.voz, a.velocidad, a.tono))
        d = duracion(mp3)
        res.append({"dur": round(d, 3), "palabras": palabras})
        print(f"{i:3d} {d:5.2f}s {len(palabras):2d} palabras  {tx[:60]}")
    (out / "voz.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"total voz: {sum(r['dur'] for r in res):.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
