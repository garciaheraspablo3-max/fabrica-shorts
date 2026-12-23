"""Corta los memes en clips a partir de las anotaciones revisadas a ojo.

python scripts/extraer_memes.py            -> clips/memes/..., trabajo/memes_extraidos.json
python scripts/extraer_memes.py --solo 8495

Anotaciones: scripts/anotaciones/ALIAS.txt, una línea por clip:
    ids | descripción | etiquetas | opciones
  ids: "12" (un segmento), "3-9" (juntar segmentos), "m 110-115.6" (tiempos a mano, en s)
  opciones: X (descartar), cr=alto|medio|bajo, verde=1, crop=w:h:x:y, ofensivo=1, nota=texto libre
"""
import argparse, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
from fuentes import BASE, ruta
from segmentar import VERDES, FIJAS

ANOT = BASE / "scripts" / "anotaciones"
SALIDA = BASE / "clips" / "memes"
CATEGORIA = {
    "8495": "pantalla_verde", "8494": "pantalla_verde", "8493": "cortos", "8488": "cortos", "8490": "cortos",
    "8492": "cortos", "8503": "imagenes", "8496": "reacciones", "8501": "dibujos_pelis",
    "8502": "mezcla", "8491": "mezcla",
}


def leer_anotaciones(archivo):
    alias = archivo.stem if archivo.stem != "cortos" else None
    segs = {}
    out = []
    for linea in archivo.read_text().splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        if linea.startswith("alias="):
            alias = linea.split("=", 1)[1].strip()
            continue
        partes = [p.strip() for p in linea.split("|")]
        ids, desc, tags, opts = (partes + ["", "", ""])[:4]
        o = {"cr": "bajo", "X": False, "verde": None, "crop": None, "ofensivo": False, "nota": ""}
        m = re.search(r"nota=(.*)$", opts)
        if m:
            o["nota"] = m.group(1).strip()
            opts = opts[:m.start()]
        for tok in opts.split():
            if tok == "X":
                o["X"] = True
            elif "=" in tok:
                k, v = tok.split("=", 1)
                o[k] = (v == "1") if k in ("verde", "ofensivo") else v
        if alias not in segs:
            p = BASE / "trabajo" / "segmentos" / f"{alias}.json"
            segs[alias] = {d["n"]: d for d in json.loads(p.read_text())} if p.exists() else {}
        if ids.startswith("m "):
            a, b = ids[2:].split("-")
            ini, fin, nombre = float(a), float(b), f"m{int(float(a) * 10):05d}"
        else:
            a, _, b = ids.partition("-")
            a, b = int(a), int(b or a)
            ini, fin, nombre = segs[alias][a]["ini"], segs[alias][b]["fin"], f"{a:03d}"
            if b != a:
                nombre += f"-{b:03d}"
        out.append({"alias": alias, "nombre": nombre, "ini": ini, "fin": fin, "desc": desc,
                    "tags": [t.strip() for t in tags.split(",") if t.strip()], **o})
    return out


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def frame(path, t, vf=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(path), "-frames:v", "1"]
    if vf:
        cmd += ["-vf", vf]
    cmd += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    w, h = dims(path, vf)
    return np.frombuffer(raw, np.uint8).reshape(h, w, 3)


_DIMS = {}


def dims(path, vf=None):
    k = (str(path), vf)
    if k not in _DIMS:
        r = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                "-of", "csv=p=0", str(path)]).stdout.strip().split(",")
        w, h = int(r[0]), int(r[1])
        if vf and vf.startswith("crop="):
            w, h = map(int, vf[5:].split(":")[:2])
        _DIMS[k] = (w, h)
    return _DIMS[k]


def mascara_verde(img):
    f = img.astype(np.int32)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    return (g > 90) & (g > r + 40) & (g > b + 40)


def color_fondo(img, minimo=0.05):
    m = mascara_verde(img)
    if m.mean() < minimo:
        return None, float(m.mean())
    c = np.median(img[m], axis=0).astype(int)
    return "0x%02X%02X%02X" % tuple(c), float(m.mean())


def rgba(path, t, filtro, decoder=None):
    w, h = dims(path)
    cmd = ["ffmpeg", "-v", "error"] + (["-c:v", decoder] if decoder else []) + ["-ss", f"{t:.3f}", "-i", str(path),
           "-frames:v", "1"] + (["-vf", filtro + ",format=rgba"] if filtro else []) + ["-f", "rawvideo", "-pix_fmt", "rgba", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 4) if len(raw) == w * h * 4 else None


def restos_verdes(k):
    f = k.astype(np.int32)
    r, g, b, a = f[..., 0], f[..., 1], f[..., 2], f[..., 3]
    verdoso = (a > 40) & (g > 45) & (g > r + 25) & (g > b + 25)
    return float(verdoso.mean())


def volumen(path):
    r = sh(["ffmpeg", "-v", "info", "-i", str(path), "-vn", "-af", "volumedetect", "-f", "null", "-"]).stderr
    m = re.search(r"max_volume: (-?[\d.]+) dB", r)
    return float(m.group(1)) if m else None


def procesar(c):
    src = ruta(c["alias"])
    cat = CATEGORIA[c["alias"]]
    cid = f"{c['alias']}_{c['nombre']}"
    carpeta = SALIDA / cat
    carpeta.mkdir(parents=True, exist_ok=True)
    margen = 0.05 if c["nombre"][0] != "m" else 0.0
    ini, fin = c["ini"] + margen, c["fin"] - margen
    dur = round(fin - ini, 2)
    vf = f"crop={c['crop']}" if c["crop"] else None
    reg = {"id": cid, "fuente": c["alias"], "archivo_fuente": str(ruta(c["alias"]).relative_to(BASE)),
           "inicio_fuente": round(ini, 2), "fin_fuente": round(fin, 2), "duracion": dur,
           "categoria": cat, "descripcion": c["desc"], "emociones": c["tags"],
           "riesgo_copyright": c["cr"], "texto_ofensivo": c["ofensivo"], "notas": c["nota"]}
    medio = (ini + fin) / 2
    if c["alias"] in FIJAS:
        out = carpeta / f"{cid}.png"
        if not out.exists():
            sh(["ffmpeg", "-y", "-v", "error", "-ss", f"{medio:.3f}", "-i", str(src), "-frames:v", "1", str(out)])
        # quitar bandas negras alrededor de la imagen
        im = np.asarray(Image.open(out).convert("RGB"))
        fil = np.where(im.max(axis=(1, 2)) > 25)[0]
        col = np.where(im.max(axis=(0, 2)) > 25)[0]
        if len(fil) and len(col):
            Image.fromarray(im[fil[0]:fil[-1] + 1, col[0]:col[-1] + 1]).save(out)
        reg.update(archivo=str(out.relative_to(BASE)), tipo="imagen", es_verde=False, tiene_audio=False)
        return reg
    out = carpeta / f"{cid}.mp4"
    if not out.exists():
        cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{ini:.3f}", "-i", str(src), "-t", f"{dur:.3f}"]
        if vf:
            cmd += ["-vf", vf + ",scale=trunc(iw/2)*2:trunc(ih/2)*2"]
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", str(out)]
        r = sh(cmd)
        if r.returncode:
            reg["error"] = r.stderr[-300:]
            return reg
    vol = volumen(out)
    reg.update(archivo=str(out.relative_to(BASE)), tipo="video",
               tiene_audio=bool(vol is not None and vol > -45), volumen_max_db=vol)
    img = frame(out, dur / 2)
    reg["ancho"], reg["alto"] = img.shape[1], img.shape[0]
    es_verde_pack = c["alias"] in VERDES or c["verde"]
    color, frac = color_fondo(img, 0.02 if c["verde"] else 0.05)
    reg["es_verde"] = bool(es_verde_pack and color is not None and (frac > 0.12 or c["verde"]))
    if c["verde"] is False:
        reg["es_verde"] = False
    if reg["es_verde"]:
        reg["color_fondo"] = color
        kout = carpeta / f"{cid}_chroma.webm"

        def medir(filtro):
            restos, semis = [], []
            for t in (dur * 0.25, dur * 0.5, dur * 0.75):
                k = rgba(out, t, filtro)
                if k is not None:
                    restos.append(restos_verdes(k))
                    al = k[..., 3]
                    semis.append(((al > 0) & (al < 200)).sum() / max((al > 0).sum(), 1))
            return (max(restos) if restos else 1.0), (float(np.median(semis)) if semis else 1.0)

        # se prueba una tolerancia normal y otra más estricta; se queda la que deja el sujeto más sólido
        mejor = None
        for sim in (0.28, 0.18):
            filtro = f"colorkey={color}:{sim}:0.08,despill=type=green:mix=0.6:expand=0.1,format=yuva420p"
            rv, semi = medir(filtro)
            if mejor is None or (semi < mejor[2] - 0.1 and rv < 0.004):
                mejor = (filtro, rv, semi, sim)
            if semi < 0.4 and rv < 0.004:
                break
        filtro, rv, semi, sim = mejor
        if not kout.exists():
            r = sh(["ffmpeg", "-y", "-v", "error", "-i", str(out), "-vf", filtro, "-c:v", "libvpx-vp9",
                    "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "30", "-deadline", "realtime", "-cpu-used", "8",
                    "-auto-alt-ref", "0", "-c:a", "libopus", "-b:a", "128k", str(kout)])
            if r.returncode:
                reg["error_chroma"] = r.stderr[-300:]
        reg["chroma_filtro"] = filtro
        reg["chroma_restos_verdes"] = round(rv, 4)
        reg["chroma_semitransparente"] = round(semi, 3)
        reg["chroma_limpio"] = bool(rv < 0.004 and semi < 0.4)
        reg["archivo_chroma"] = str(kout.relative_to(BASE))
    return reg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo", nargs="*")
    a = ap.parse_args()
    todos = []
    for f in sorted(p for p in ANOT.glob("*.txt") if not p.name.startswith(("sfx_", "gameplay"))):
        todos += leer_anotaciones(f)
    if a.solo:
        todos = [c for c in todos if c["alias"] in a.solo]
    activos = [c for c in todos if not c["X"]]
    print(len(todos), "anotados,", len(activos), "a extraer")
    with ThreadPoolExecutor(4) as ex:
        regs = list(ex.map(procesar, activos))
    destino = BASE / "trabajo" / "memes_extraidos.json"
    previos = json.loads(destino.read_text()) if destino.exists() and a.solo else []
    previos = [r for r in previos if r["fuente"] not in set(a.solo or [])]
    destino.write_text(json.dumps(previos + regs, indent=1, ensure_ascii=False))
    errores = [r for r in regs if "error" in r or "error_chroma" in r]
    print("hecho:", len(regs), "errores:", len(errores))
    for r in errores[:5]:
        print(r["id"], r.get("error", r.get("error_chroma")))


if __name__ == "__main__":
    main()
