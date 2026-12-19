"""Estadísticas por fotograma de un vídeo (vía ffmpeg -> numpy).

Uso: python scripts/analizar_frames.py ALIAS --fps 10 [--crop w:h:x:y]
Guarda trabajo/stats/ALIAS.npz con: t, luma, diff, verde, miniaturas (48x27 RGB).
"""
import argparse, subprocess, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from fuentes import ruta, BASE

W, H = 96, 54


def leer(path, fps, crop=None, w=W, h=H):
    vf = []
    if crop:
        vf.append(f"crop={crop}")
    vf += [f"fps={fps}", f"scale={w}:{h}:flags=area"]
    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-vf", ",".join(vf),
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def stats(fr):
    f = fr.astype(np.float32)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    luma = (0.299 * r + 0.587 * g + 0.114 * b)
    verde = ((g > 90) & (g > r * 1.35) & (g > b * 1.35)).mean(axis=(1, 2))
    lm = luma.mean(axis=(1, 2))
    d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2, 3))
    diff = np.concatenate([[0], d])
    # diferencia de histograma (robusta a movimiento) para detectar cortes
    hist = np.stack([np.histogram(x, bins=32, range=(0, 255))[0] for x in luma]).astype(np.float32)
    hist /= hist.sum(1, keepdims=True)
    hd = np.concatenate([[0], np.abs(np.diff(hist, axis=0)).sum(1)])
    return lm, diff, verde, hd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("alias")
    ap.add_argument("--fps", type=float, default=10)
    ap.add_argument("--crop")
    a = ap.parse_args()
    fr = leer(ruta(a.alias), a.fps, a.crop)
    lm, diff, verde, hd = stats(fr)
    t = np.arange(len(fr)) / a.fps
    out = BASE / "trabajo" / "stats"
    out.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out / f"{a.alias}.npz", t=t, luma=lm, diff=diff, verde=verde, hd=hd, mini=fr, fps=a.fps)
    print(a.alias, len(fr), "fotogramas")


if __name__ == "__main__":
    main()
