"""Analiza vídeos de referencia (o un borrador): cortes, golpes de audio (onsets), movimiento de cámara y texto en pantalla.

Uso:
  python pipeline/analisis_video.py --canal pvz --ruta referencias/shorts-ejemplo --salida salida/referencias
  python pipeline/analisis_video.py --video borrador.mp4 --salida salida/borrador
Escribe NN-analisis.json, NN-hoja.png (fotogramas) y resumen.md. Todo con ffmpeg, numpy, OpenCV y tesseract (gratis y local).
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from multiprocessing import Pool
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import cv2
import numpy as np
from PIL import Image, ImageDraw

from pipeline.comun import canal as cfg_canal
from pipeline.comun import ejecutar, guardar_json, log, slug
from pipeline.inspeccion import inspeccionar


# ----------------------------------------------------------------- cortes ---
def detectar_cortes(video: Path, umbral: float = 0.28) -> list[float]:
    r = ejecutar(["ffmpeg", "-v", "info", "-i", video, "-vf", f"scale=320:-2,select='gt(scene,{umbral})',showinfo", "-an", "-f", "null", "-"], check=False)
    ts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr or "")]
    out = []
    for t in ts:
        if not out or t - out[-1] > 0.3:
            out.append(round(t, 2))
    return out


# ----------------------------------------------------------------- onsets ---
def audio_mono(video: Path, sr: int = 22050) -> np.ndarray:
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(p.stdout, np.float32)


def onsets(y: np.ndarray, sr: int = 22050, hop: int = 512, nfft: int = 1024) -> list[dict]:
    """Golpes de audio: flujo espectral positivo con selección de picos. Devuelve [{'t','fuerza'}]."""
    if len(y) < nfft * 4:
        return []
    ventana = np.hanning(nfft).astype(np.float32)
    n = 1 + (len(y) - nfft) // hop
    idx = np.arange(nfft)[None, :] + hop * np.arange(n)[:, None]
    mag = np.abs(np.fft.rfft(y[idx] * ventana, axis=1))
    logm = np.log1p(10 * mag)
    flujo = np.maximum(0, np.diff(logm, axis=0)).sum(axis=1)
    flujo = np.concatenate([[0], flujo])
    flujo = flujo - np.convolve(flujo, np.ones(21) / 21, mode="same")       # quita la tendencia
    flujo = np.maximum(flujo, 0)
    umbral = flujo.mean() + 1.2 * flujo.std()
    min_sep = int(0.12 * sr / hop)
    res, ultimo = [], -min_sep
    for i in range(2, len(flujo) - 2):
        if flujo[i] > umbral and flujo[i] == flujo[i - 2:i + 3].max() and i - ultimo >= min_sep:
            res.append({"t": round(i * hop / sr, 3), "fuerza": float(flujo[i])})
            ultimo = i
    if res:
        m = max(r["fuerza"] for r in res)
        for r in res:
            r["fuerza"] = round(r["fuerza"] / m, 3)
    return res


# ------------------------------------------------------------- movimiento ---
def movimiento(video: Path, inicio: float, fin: float, fps: float = 10.0, ancho: int = 320) -> dict:
    """Movimiento global de cámara entre inicio y fin (s): desplazamiento (% del ancho por s) y zoom (% por s)."""
    with tempfile.TemporaryDirectory() as t:
        ejecutar(["ffmpeg", "-y", "-v", "error", "-ss", f"{inicio}", "-t", f"{fin - inicio}", "-i", video, "-vf", f"fps={fps},scale={ancho}:-2,format=gray", f"{t}/f_%04d.png"])
        fr = [cv2.imread(str(p), cv2.IMREAD_GRAYSCALE) for p in sorted(Path(t).glob("f_*.png"))]
    tx, ty, sc = [], [], []
    for a, b in zip(fr, fr[1:]):
        pts = cv2.goodFeaturesToTrack(a, 200, 0.01, 8)
        if pts is None or len(pts) < 12:
            continue
        nxt, st, _ = cv2.calcOpticalFlowPyrLK(a, b, pts, None)
        ok = st.ravel() == 1
        if ok.sum() < 12:
            continue
        M, _ = cv2.estimateAffinePartial2D(pts[ok], nxt[ok], method=cv2.RANSAC, ransacReprojThreshold=2.0)
        if M is None:
            continue
        s = float(np.hypot(M[0, 0], M[1, 0]))
        if abs(s - 1) > 0.15:      # salto de plano (corte), se descarta
            continue
        h, w = a.shape
        # el desplazamiento se mide en el centro de la imagen
        cx, cy = w / 2, h / 2
        tx.append((M[0, 0] * cx + M[0, 1] * cy + M[0, 2] - cx) / w * 100 * fps)
        ty.append((M[1, 0] * cx + M[1, 1] * cy + M[1, 2] - cy) / w * 100 * fps)
        sc.append((s - 1) * 100 * fps)
    f = lambda v: round(float(np.mean(v)), 2) if v else None
    return {"inicio": inicio, "fin": fin, "pasos": len(tx), "tx_pct_s": f(tx), "ty_pct_s": f(ty), "zoom_pct_s": f(sc),
            "tx_abs_pct_s": f([abs(x) for x in tx]), "zoom_abs_pct_s": f([abs(x) for x in sc])}


# ------------------------------------------------------------------ texto ---
def texto_en_pantalla(video: Path, dur: float, cada: float = 1.5) -> list[dict]:
    """Posición vertical y altura de las palabras que lee el OCR (para saber dónde van los subtítulos y el título)."""
    out = []
    with tempfile.TemporaryDirectory() as t:
        ejecutar(["ffmpeg", "-y", "-v", "error", "-i", video, "-vf", f"fps=1/{cada},scale=540:-2", f"{t}/f_%04d.png"])
        for i, f in enumerate(sorted(Path(t).glob("f_*.png"))):
            r = subprocess.run(["tesseract", str(f), "stdout", "--psm", "11", "-l", "eng", "tsv"], capture_output=True, text=True)
            if r.returncode != 0:
                r = subprocess.run(["tesseract", str(f), "stdout", "--psm", "11", "tsv"], capture_output=True, text=True)
            H = Image.open(f).height
            for linea in r.stdout.splitlines()[1:]:
                c = linea.split("\t")
                if len(c) == 12 and c[11].strip() and float(c[10]) > 70 and len(c[11].strip()) > 2:
                    top, hh = int(c[7]), int(c[9])
                    out.append({"t": round(i * cada, 1), "texto": c[11].strip(), "y_pct": round((top + hh / 2) / H * 100, 1), "alto_pct": round(hh / H * 100, 1)})
    return out


# ------------------------------------------------------------------ hoja ---
def hoja(video: Path, cortes: list[float], dur: float, destino: Path, titulo: str):
    ts = sorted(set([round(x * 0.5, 2) for x in range(0, 21)] + [round((a + b) / 2, 2) for a, b in zip([10] + [c for c in cortes if c > 10], [c for c in cortes if c > 10] + [dur])]))
    ts = [t for t in ts if t < dur - 0.05][:50]
    cols, w = 8, 150
    ims = []
    with tempfile.TemporaryDirectory() as tmp:
        for i, t in enumerate(ts):
            ejecutar(["ffmpeg", "-y", "-v", "error", "-ss", f"{t}", "-i", video, "-frames:v", "1", "-vf", f"scale={w}:-2", f"{tmp}/{i}.png"], check=False)
            if (Path(tmp) / f"{i}.png").exists():
                ims.append((t, Image.open(f"{tmp}/{i}.png").convert("RGB")))
    if not ims:
        return
    h = ims[0][1].height
    filas = -(-len(ims) // cols)
    img = Image.new("RGB", (cols * (w + 2), 28 + filas * (h + 16)), (15, 15, 15))
    d = ImageDraw.Draw(img)
    d.text((6, 6), f"{titulo}  cortes: {cortes}", fill=(255, 255, 255))
    for i, (t, im) in enumerate(ims):
        x, y = (i % cols) * (w + 2), 28 + (i // cols) * (h + 16)
        img.paste(im, (x, y))
        d.text((x + 2, y + h + 2), f"{t:g}s", fill=(255, 220, 0))
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.save(destino)


# --------------------------------------------------------------- principal ---
def analizar(video: Path, nombre: str, destino: Path, ocr: bool = True) -> dict:
    info = inspeccionar(video)
    dur = info["duracion"]
    cortes = detectar_cortes(video)
    on = onsets(audio_mono(video))
    primero = cortes[0] if cortes else dur
    mov = movimiento(video, 0.0, max(1.0, min(primero, 8.0) - 0.2))
    movs = [movimiento(video, float(s), float(s) + 1.0) for s in range(0, int(min(dur, 12)))]
    intervalos = [round(b - a, 2) for a, b in zip(cortes, cortes[1:])]
    res = {"video": nombre, "duracion": dur, "resolucion": f"{info['video']['ancho']}x{info['video']['alto']}", "fps": info["video"]["fps"],
           "cortes": cortes, "n_cortes": len(cortes), "primer_corte": primero, "intervalos": intervalos,
           "intervalo_medio_tras_primero": round(float(np.mean(intervalos)), 2) if intervalos else None,
           "intervalo_mediano": round(float(np.median(intervalos)), 2) if intervalos else None,
           "onsets": on, "onsets_por_s": round(len(on) / dur, 2),
           "movimiento_plano_inicial": mov, "movimiento_por_segundo": movs}
    if ocr:
        res["texto"] = texto_en_pantalla(video, dur)
    guardar_json(res, destino / f"{slug(Path(nombre).stem)}-analisis.json")
    hoja(video, cortes, dur, destino / f"{slug(Path(nombre).stem)}-hoja.png", nombre)
    return res


def _num(nombre: str) -> int:
    m = re.search(r"(\d+)\.[A-Za-z0-9]+$", nombre)
    return int(m.group(1)) if m else 0


def _trabajo(args):
    ruta, nombre, destino, ocr = args[:4]
    if len(args) > 4 and args[4]:
        c = detectar_cortes(Path(ruta), args[4])
        Path(destino).mkdir(parents=True, exist_ok=True)
        guardar_json({"video": nombre, "umbral": args[4], "cortes": c, "n_cortes": len(c), "duracion": inspeccionar(Path(ruta))["duracion"]},
                     Path(destino) / f"{slug(Path(nombre).stem)}-cortes.json")
        return {"video": nombre, "solo_cortes": True}
    return analizar(Path(ruta), nombre, Path(destino), ocr)


def resumen_md(res: list[dict]) -> str:
    L = ["# Análisis de los vídeos de referencia", "",
         "| Vídeo | Dur. | Res. | Cortes | Primer corte | Intervalo medio tras el 1.º | Mediana | Onsets/s | Plano inicial: despl. x, y (% ancho/s) · zoom (%/s) |", "|---|---|---|---|---|---|---|---|---|"]
    for r in res:
        m = r["movimiento_plano_inicial"]
        L.append(f"| {r['video']} | {r['duracion']:.1f} | {r['resolucion']} | {r['n_cortes']} | {r['primer_corte']:.1f} s | {r['intervalo_medio_tras_primero']} s | {r['intervalo_mediano']} s | {r['onsets_por_s']} | "
                 f"{m['tx_pct_s']}, {m['ty_pct_s']} · {m['zoom_pct_s']} |")
    pm = [r["primer_corte"] for r in res]
    iv = [r["intervalo_medio_tras_primero"] for r in res if r["intervalo_medio_tras_primero"]]
    L += ["", f"**Resumen:** primer corte entre {min(pm):.1f} y {max(pm):.1f} s (mediana {float(np.median(pm)):.1f} s); intervalo medio entre cortes {float(np.mean(iv)):.2f} s; "
              f"{float(np.mean([r['onsets_por_s'] for r in res])):.2f} golpes de audio por segundo de media.", ""]
    for r in res:
        L += [f"## {r['video']}", f"- Cortes (s): {r['cortes']}", f"- Onsets (s, fuerza): {[(o['t'], o['fuerza']) for o in r['onsets'][:40]]}"]
        mv = r["movimiento_por_segundo"]
        L.append("- Movimiento por segundo (0-12 s): " + "; ".join(f"{int(m['inicio'])}s: x {m['tx_pct_s']} y {m['ty_pct_s']} z {m['zoom_pct_s']}" for m in mv))
        tx = r.get("texto", [])
        if tx:
            ys = [t["y_pct"] for t in tx]
            L.append(f"- Texto leído por OCR: {len(tx)} palabras; posición vertical (% desde arriba) mediana {float(np.median(ys)):.0f}, rango {min(ys):.0f}-{max(ys):.0f}; altura de letra mediana {float(np.median([t['alto_pct'] for t in tx])):.1f}% de la pantalla")
        L.append("")
    return "\n".join(L)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--canal", default="pvz")
    p.add_argument("--ruta", default="referencias/shorts-ejemplo", help="carpeta dentro de la carpeta del canal")
    p.add_argument("--video")
    p.add_argument("--salida", default="salida/referencias")
    p.add_argument("--sin-ocr", action="store_true")
    p.add_argument("--solo-cortes", type=float, metavar="UMBRAL", help="solo detectar cortes con este umbral de ffmpeg (0.05 = muy sensible)")
    p.add_argument("--local")
    p.add_argument("--solo", type=int, help="analizar solo el vídeo número N de la carpeta")
    a = p.parse_args(argv)
    out = Path(a.salida)
    if a.video:
        r = analizar(Path(a.video), Path(a.video).name, out, not a.sin_ocr)
        (out / "resumen.md").write_text(resumen_md([r]), encoding="utf-8")
        return
    from pipeline.drive import abrir_fuente
    c = cfg_canal(a.canal)
    fuente = abrir_fuente(a.local)
    ruta = f"{c['carpeta']}/{a.ruta}"
    vids = [i for i in fuente.listar(ruta) if not i["is_dir"] and i["name"].lower().endswith((".mp4", ".webm", ".mov"))]
    vids.sort(key=lambda i: _num(i["name"]))
    if a.solo:
        vids = [i for i in vids if _num(i["name"]) == a.solo]
    trabajos = []
    for it in vids:
        f = fuente.descargar(ruta, it["name"], Path("trabajo/referencias"))
        trabajos.append((str(f), it["name"], str(out), not a.sin_ocr, a.solo_cortes))
    log(f"{len(trabajos)} referencias descargadas; analizando…")
    res = [_trabajo(t) for t in trabajos]
    if res and not a.solo_cortes:
        (out / (f"resumen-{a.solo}.md" if a.solo else "resumen.md")).write_text(resumen_md(res), encoding="utf-8")
        log(f"listo: {[r['video'] for r in res]}")


if __name__ == "__main__":
    main()
