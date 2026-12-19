"""Recorta con chroma las fotos del girasol (media/girasol) a PNG con transparencia.

- Color de fondo = mediana del borde de la imagen.
- Solo se borra el verde CONECTADO al borde (flood fill), así el casco y la punta
  del micro (verdes, pero más oscuros y rodeados de la cabeza) no se tocan.
- Tolerancia estrecha en CbCr + luminancia; despill solo en la franja del contorno.
- Comprueba restos verdes sobre negro y blanco y genera una hoja de control.

Salida: clips/girasol/POSE.png, trabajo/girasol.json, render/hojas/girasol_chroma.jpg
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

BASE = Path(__file__).resolve().parent.parent
SAL = BASE / "clips" / "girasol"

# nombre en Drive -> (código del PROMPT, pose)  (identificado mirando las fotos)
POSES = {
    "file_00000000d0bc81f49ca78e73b4177758.png": ("8532", "saludando"),
    "file_00000000d9208210b8c2197a817c8d41.png": ("8533", "pensando_interrogacion"),
    "file_000000004f8c821099eb06175064a03a.png": ("8534", "enfadado_humo"),
    "file_00000000b2d081f4ab5cb2cda6c52378.png": ("8535", "pulgares_arriba"),
    "file_00000000b93482108e6064bdca0c4041.png": ("1576", "pensando"),
    "338608bd-a1af-4bd7-be93-8cb6c4a6312a.jpg": ("1579", "mano_extendida"),
    "8a454cbf-6acd-4d55-83e8-b14864dee7a7.jpg": ("1580", "enfadado_brazos_cruzados"),
}


def ycc(rgb):
    return cv2.cvtColor(rgb, cv2.COLOR_RGB2YCrCb).astype(np.float32)


def recortar(path):
    rgb = np.array(Image.open(path).convert("RGB"))
    h, w, _ = rgb.shape
    borde = np.concatenate([rgb[:8].reshape(-1, 3), rgb[-8:].reshape(-1, 3),
                            rgb[:, :8].reshape(-1, 3), rgb[:, -8:].reshape(-1, 3)])
    key = np.median(borde, axis=0)
    Y = ycc(rgb)
    k = ycc(key.reshape(1, 1, 3).astype(np.uint8))[0, 0]
    d = np.sqrt((Y[..., 1] - k[1]) ** 2 + (Y[..., 2] - k[2]) ** 2)
    dy = np.abs(Y[..., 0] - k[0])
    # distancia típica del fondo (para JPG con verde poco uniforme)
    dfondo = np.percentile(np.sqrt(((ycc(borde.reshape(-1, 1, 3))[:, 0, 1:] - k[1:]) ** 2).sum(1)), 99)
    t0 = max(10.0, dfondo + 3)        # por debajo: fondo seguro
    t1 = t0 + 22                       # por encima: sujeto seguro
    fondo_cand = ((d < t1) & (dy < 70)).astype(np.uint8)
    # solo lo conectado al borde
    n, lab = cv2.connectedComponents(fondo_cand, connectivity=4)
    ids = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    conectado = np.isin(lab, list(ids))
    a = np.clip((d - t0) / (t1 - t0), 0, 1)
    a = np.where(conectado, a, 1.0)
    # rellena huecos pequeños de fondo encerrado que también son verde puro (entre brazos y cuerpo)
    puro = (d < t0) & ~conectado
    n2, lab2, st, _ = cv2.connectedComponentsWithStats(puro.astype(np.uint8), connectivity=4)
    for i in range(1, n2):
        if st[i, cv2.CC_STAT_AREA] > 400:   # hueco grande de verde puro = fondo
            a[lab2 == i] = 0.0
    # 2º criterio: verde muy saturado y brillante (resplandor del fondo, huecos entre dedos/brazo).
    # El casco y el micro son verde oscuro (G 150-200, dominancia 90-135) y quedan fuera.
    f = rgb.astype(np.float32)
    dom = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
    a_dom = np.where(f[..., 1] > 205, np.clip((185 - dom) / 40, 0, 1), 1.0)
    a = np.minimum(a, a_dom)
    # 3º: resplandor verde-lima (generado por IA alrededor de la cabeza en 1580): G muy alto,
    # poco azul, rojo bastante menor que G. Solo si toca el fondo ya quitado.
    lima = (f[..., 1] > 215) & (f[..., 1] - f[..., 0] > 70) & (f[..., 2] < 80)
    semilla = (a < 0.5) | lima
    n3, lab3 = cv2.connectedComponents(semilla.astype(np.uint8), connectivity=8)
    conect3 = np.isin(lab3, np.unique(lab3[a < 0.5]))
    a = np.where(lima & conect3, np.minimum(a, np.clip((215 - (f[..., 1] - f[..., 0])) / 145, 0, 1) * 0), a)
    a[:2, :] = a[-2:, :] = 0
    a[:, :2] = a[:, -2:] = 0
    a = cv2.GaussianBlur(a.astype(np.float32), (3, 3), 0)
    # despill solo en la franja del contorno (a menos de 6 px del fondo)
    fondo = (a < 0.5).astype(np.uint8)
    franja = cv2.dilate(fondo, np.ones((13, 13), np.uint8)).astype(bool) & (a > 0)
    out = rgb.astype(np.float32)
    r, g, b = out[..., 0], out[..., 1], out[..., 2]
    lim = np.maximum(r, b)
    g2 = np.where(franja & (g > lim), lim, g)
    out[..., 1] = g2
    rgba = np.dstack([np.clip(out, 0, 255), a * 255]).astype(np.uint8)
    return rgba, key, (t0, t1)


def restos(rgba):
    """Píxeles visibles (alfa>0.1) con verde dominante cerca del contorno = halo."""
    a = rgba[..., 3] / 255.0
    r, g, b = [rgba[..., i].astype(int) for i in range(3)]
    fondo = (a < 0.5).astype(np.uint8)
    franja = cv2.dilate(fondo, np.ones((9, 9), np.uint8)).astype(bool) & (a > 0.1)
    verde = (g > r + 40) & (g > b + 40)
    return float((verde & franja).sum() / max(1, franja.sum())), float(((a > 0.05) & (a < 0.95)).mean())


def sobre(rgba, color):
    a = rgba[..., 3:4] / 255.0
    return (rgba[..., :3] * a + np.array(color) * (1 - a)).astype(np.uint8)


def main():
    SAL.mkdir(parents=True, exist_ok=True)
    info, filas = {}, []
    for nombre, (cod, pose) in POSES.items():
        src = BASE / "media" / "girasol" / nombre
        if not src.exists():
            print("FALTA", nombre); continue
        rgba, key, (t0, t1) = recortar(src)
        halo, semi = restos(rgba)
        ys, xs = np.where(rgba[..., 3] > 20)
        caja = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
        img = Image.fromarray(rgba).crop((caja[0], caja[1], caja[2] + 1, caja[3] + 1))
        dst = SAL / f"{cod}_{pose}.png"
        img.save(dst)
        limpio = halo < 0.01
        info[cod] = {"pose": pose, "origen": nombre, "png": str(dst.relative_to(BASE)),
                     "tam": img.size, "fondo_rgb": [int(v) for v in key], "umbral": [round(float(t0), 1), round(float(t1), 1)],
                     "halo_verde": round(halo, 4), "semitransparente": round(semi, 4), "limpio": bool(limpio)}
        print(cod, pose, img.size, "halo", round(halo, 4), "limpio" if limpio else "REVISAR")
        filas.append((cod, pose, np.array(img)))
    # hoja: cada pose sobre negro y blanco + zoom de la cabeza (casco/micro)
    tw = 260
    H = Image.new("RGB", (tw * 3 * len(filas) // 2 + 20, 10), "gray")
    tiles = []
    for cod, pose, arr in filas:
        for col in [(0, 0, 0), (255, 255, 255)]:
            im = Image.fromarray(sobre(arr, col)); im.thumbnail((tw, 420)); tiles.append((im, f"{cod} {pose[:14]}"))
        head = arr[: int(arr.shape[0] * 0.25)]
        im = Image.fromarray(sobre(head, (255, 255, 255))); im.thumbnail((tw, 420)); tiles.append((im, f"{cod} cabeza"))
    cols = 9
    rows = (len(tiles) + cols - 1) // cols
    H = Image.new("RGB", (cols * (tw + 6), rows * 445), (128, 128, 128))
    d = ImageDraw.Draw(H)
    for i, (im, t) in enumerate(tiles):
        x, y = (i % cols) * (tw + 6), (i // cols) * 445
        H.paste(im, (x, y)); d.text((x + 4, y + 425), t, fill="yellow")
    (BASE / "render" / "hojas").mkdir(parents=True, exist_ok=True)
    H.save(BASE / "render" / "hojas" / "girasol_chroma.jpg", quality=88)
    (BASE / "trabajo").mkdir(exist_ok=True)
    (BASE / "trabajo" / "girasol.json").write_text(json.dumps(info, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
