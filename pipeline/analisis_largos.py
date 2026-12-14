"""Analiza los vídeos LARGOS de referencia (unos 7 min) de Drive para copiar su estilo de edición.

Uso:
  python pipeline/analisis_largos.py --ruta "videos-largo/referencia" --salida salida/largos

Si la ruta no existe tal cual, busca en todo Drive una carpeta cuyo nombre contenga "largo"
y, dentro, una que empiece por "referencia".

Por cada vídeo (solo lectura de Drive) guarda en <salida>/<nn-nombre>/:
  - transcripcion.txt  la narración con su minuto:segundo (Whisper 'small', idioma detectado)
  - hoja-XX.jpg        hojas de contacto: un fotograma cada PASO segundos con su marca de tiempo
  - cortes.jpg         un fotograma tras cada corte de escena (los primeros 72)
  - analisis.json      duración, resolución, cortes, ritmo, sonoridad, actividad de audio
Y <salida>/resumen.md con la tabla comparativa.
"""
from __future__ import annotations

import argparse
import statistics
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.analisis_referencias import (EXT_VIDEO, analizar_audio, audio_pcm, cortes_de_escena, fotograma_en,
                                           hoja_contacto, listar_videos, sonoridad)
from pipeline.comun import guardar_json, log, normalizar, slug
from pipeline.drive import abrir_fuente
from pipeline.inspeccion import inspeccionar


def mmss(t: float) -> str:
    return f"{int(t // 60)}:{int(t % 60):02d}"


def localizar(fuente, ruta: str) -> str:
    """Devuelve la ruta real de la carpeta de referencias (tolera nombres algo distintos)."""
    try:
        fuente.listar(ruta)
        return ruta
    except FileNotFoundError:
        pass

    def buscar(base: str, nivel: int) -> str | None:
        for it in fuente.listar(base):
            if not it["is_dir"]:
                continue
            sub = f"{base}/{it['name']}" if base else it["name"]
            if "largo" in normalizar(it["name"]):
                for h in fuente.listar(sub):
                    if h["is_dir"] and normalizar(h["name"]).startswith("referen"):
                        return f"{sub}/{h['name']}"
                return sub
            if nivel < 3:
                r = buscar(sub, nivel + 1)
                if r:
                    return r
        return None

    r = buscar("", 0)
    if not r:
        raise SystemExit(f"ERROR: no encuentro {ruta!r} ni ninguna carpeta con 'largo' en Drive.")
    log(f"Carpeta encontrada: {r}")
    return r


def transcribir(ruta: Path, modelo) -> tuple[str, list[dict]]:
    import subprocess

    import numpy as np
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                           check=True, capture_output=True).stdout
    segs, info = modelo.transcribe(np.frombuffer(crudo, dtype=np.float32).copy(), beam_size=5, vad_filter=True)
    out = [{"inicio": round(s.start, 2), "fin": round(s.end, 2), "texto": s.text.strip()} for s in segs]
    return info.language, out


def analizar(ruta: Path, carpeta: Path, paso: float, modelo) -> dict:
    carpeta.mkdir(parents=True, exist_ok=True)
    tmp = carpeta / "tmp"
    tmp.mkdir(exist_ok=True)
    info = inspeccionar(ruta)
    dur = info["duracion"]
    log(f"  · {info['archivo']}: {dur:.0f} s")
    cortes = cortes_de_escena(ruta)
    lim = [0.0] + [c for c in cortes if 0 < c < dur] + [dur]
    planos = [b - a for a, b in zip(lim, lim[1:]) if b - a > 0.05]
    audio = {"sonoridad": sonoridad(ruta), **analizar_audio(audio_pcm(ruta))} if info["audio"] else {}
    audio.pop("picos_sfx", None)

    # Hojas de contacto: un fotograma cada `paso` segundos, 24 por hoja (6x4).
    marcas = [i * paso for i in range(int(dur // paso) + 1)]
    fotos = [(fotograma_en(ruta, t, tmp / f"p_{n:04d}.png", 480), mmss(t)) for n, t in enumerate(marcas)]
    fotos = [(f, m) for f, m in fotos if f]
    hojas = []
    for k in range(0, len(fotos), 24):
        tr = fotos[k:k + 24]
        h = hoja_contacto([f for f, _ in tr], [m for _, m in tr], carpeta / f"hoja-{k // 24 + 1:02d}.jpg", columnas=6, ancho=480)
        if h:
            hojas.append(h.name)
    # Fotograma tras cada corte (primeros 72).
    cf = [(fotograma_en(ruta, c + 0.1, tmp / f"c_{n:03d}.png", 320), mmss(c)) for n, c in enumerate(cortes[:72])]
    cf = [(f, m) for f, m in cf if f]
    if cf:
        hoja_contacto([f for f, _ in cf], [m for _, m in cf], carpeta / "cortes.jpg", columnas=8, ancho=320)
    for f in tmp.glob("*.png"):
        f.unlink()
    tmp.rmdir()

    idioma, segs = ("", [])
    if modelo is not None and info["audio"]:
        idioma, segs = transcribir(ruta, modelo)
        (carpeta / "transcripcion.txt").write_text(
            f"# {info['archivo']} (idioma: {idioma})\n\n" + "\n".join(f"[{mmss(s['inicio'])}] {s['texto']}" for s in segs) + "\n",
            encoding="utf-8")
    palabras = sum(len(s["texto"].split()) for s in segs)
    res = {
        "archivo": info["archivo"], "duracion": dur,
        "resolucion": [info["video"]["ancho"], info["video"]["alto"]] if info["video"] else None,
        "fps": info["video"]["fps"] if info["video"] else None,
        "cortes": cortes, "n_cortes": len(cortes),
        "plano_mediano_s": round(statistics.median(planos), 2) if planos else None,
        "plano_medio_s": round(statistics.mean(planos), 2) if planos else None,
        "cortes_por_min": round(len(cortes) / max(dur / 60, 0.01), 1),
        "audio": audio, "idioma": idioma, "palabras": palabras,
        "palabras_por_min": round(palabras / max(dur / 60, 0.01), 1), "hojas": hojas, "segmentos": segs,
    }
    guardar_json(res, carpeta / "analisis.json")
    return res


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ruta", default="videos-largo/referencia")
    p.add_argument("--salida", default="salida/largos")
    p.add_argument("--local")
    p.add_argument("--cache")
    p.add_argument("--paso", type=float, default=5.0, help="segundos entre fotogramas de las hojas")
    p.add_argument("--sin-whisper", action="store_true")
    a = p.parse_args(argv)

    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    fuente = abrir_fuente(a.local, a.cache)
    ruta = localizar(fuente, a.ruta)
    videos = [(c, i) for c, i in listar_videos(fuente, ruta) if i["name"].lower().endswith(EXT_VIDEO)]
    if not videos:
        raise SystemExit(f"ERROR: no hay vídeos en {ruta}")
    log(f"{len(videos)} vídeos en {ruta}")
    modelo = None
    if not a.sin_whisper:
        from faster_whisper import WhisperModel
        modelo = WhisperModel("small", device="cpu", compute_type="int8")

    res, fallos = [], []
    for n, (carpeta, it) in enumerate(videos, 1):
        try:
            f = fuente.descargar(carpeta, it["name"], salida / "descargas")
            r = analizar(f, salida / f"{n:02d}-{slug(Path(it['name']).stem)[:40]}", a.paso, modelo)
            r["carpeta"] = carpeta
            res.append(r)
        except Exception as e:  # noqa: BLE001
            fallos.append(f"{it['name']}: {e}")
            log(f"  ! {it['name']}: {e}")

    L = [f"# Vídeos largos de referencia ({ruta})", "",
         "| # | Vídeo | Duración | Res. | Cortes | Cortes/min | Plano mediano | LUFS | Idioma | Palabras/min |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for n, r in enumerate(res, 1):
        L.append(f"| {n} | {r['archivo']} | {mmss(r['duracion'])} | {'x'.join(map(str, r['resolucion'] or []))} | {r['n_cortes']} | "
                 f"{r['cortes_por_min']} | {r['plano_mediano_s']} s | {r['audio'].get('sonoridad', {}).get('lufs')} | "
                 f"{r['idioma']} | {r['palabras_por_min']} |")
    if fallos:
        L += ["", "## Fallos", *[f"- {x}" for x in fallos]]
    (salida / "resumen.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    log("\n".join(L))
    return 0 if res else 1


if __name__ == "__main__":
    raise SystemExit(main())
