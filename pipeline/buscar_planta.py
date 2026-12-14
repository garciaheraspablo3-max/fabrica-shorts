"""Busca una planta en los vídeos de entrada/ con una imagen de plantilla (recortes/NOMBRE.png) y propone tramos.

Uso:
  python pipeline/buscar_planta.py --canal pvz --recorte lanzaguisantes.png --salida salida/planta
        [--cada 1.0] [--umbral 0.70] [--min-tramo 5] [--n 7] [--local DIR]
Método: de cada vídeo se quita el borde negro, se toma 1 fotograma cada --cada s y se busca la plantilla (con su
transparencia como máscara) a varios tamaños con OpenCV (matchTemplate, TM_CCOEFF_NORMED). Se ignora la franja
superior (barra de cartas). Un tramo es una racha de fotogramas por encima del umbral y de >= --min-tramo s.
Escribe informe-lanzaguisantes.txt (nombre configurable), puntuaciones.json y hojas de evidencia PNG. No renderiza Shorts.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from multiprocessing import Pool
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from pipeline.comun import canal as cfg_canal
from pipeline.comun import ejecutar, log
from pipeline.drive import abrir_fuente
from pipeline.inspeccion import inspeccionar

ANCHO = 960
ALTURAS = [44, 56, 68, 80, 92, 104, 118]   # alto de la plantilla (px, en fotograma de 960 de ancho)
IGNORAR_ARRIBA = 0.14                        # fracción superior (barra de cartas, soles)


def cargar_plantilla(ruta: Path):
    im = Image.open(ruta).convert("RGBA")
    a = np.asarray(im)[:, :, 3]
    ys, xs = np.where(a > 16)
    if len(xs) == 0:  # sin transparencia útil
        recorte = im.convert("RGB")
        return np.asarray(recorte)[:, :, ::-1].copy(), np.full(recorte.size[::-1], 255, np.uint8)
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    arr = np.asarray(im)
    return arr[:, :, 2::-1].copy(), (arr[:, :, 3] > 128).astype(np.uint8) * 255


def area_de_juego(video: Path, dur: float) -> tuple[int, int, int, int]:
    """(ancho, alto, x, y) del área sin barras negras (ffmpeg cropdetect sobre unos segundos del medio)."""
    r = ejecutar(["ffmpeg", "-v", "info", "-ss", f"{dur * 0.3:.1f}", "-t", "25", "-i", video, "-vf", "fps=2,cropdetect=limit=24:round=2:reset=0",
                  "-f", "null", "-"], check=False)
    cs = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", r.stderr or "")
    if not cs:
        i = inspeccionar(video)["video"]
        return i["ancho"], i["alto"], 0, 0
    w, h, x, y = (int(v) for v in max(set(cs), key=cs.count))
    return w, h, x, y


def puntuar_frame(frame: np.ndarray, plantillas) -> tuple[float, tuple]:
    y0 = int(frame.shape[0] * IGNORAR_ARRIBA)
    zona = frame[y0:]
    mejor, donde = -1.0, (0, 0, 0, 0)
    for t, m in plantillas:
        if t.shape[0] >= zona.shape[0] or t.shape[1] >= zona.shape[1]:
            continue
        r = cv2.matchTemplate(zona, t, cv2.TM_CCOEFF_NORMED, mask=m)
        r = np.nan_to_num(r, nan=-1.0, posinf=-1.0, neginf=-1.0)
        _, mx, _, loc = cv2.minMaxLoc(r)
        if mx > mejor:
            mejor, donde = float(mx), (loc[0], loc[1] + y0, t.shape[1], t.shape[0])
    return mejor, donde


def fuego_en_fila(frame: np.ndarray) -> tuple[float, int]:
    """Fracción del ancho del campo cubierta por llamas en la franja horizontal (una fila de césped) que más tiene.
    La explosión del jalapeño quema una fila entera: llamas amarillas/naranjas muy brillantes de lado a lado."""
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    m = ((h >= 3) & (h <= 30) & (s >= 140) & (v >= 225)).astype(np.uint8)
    H, W = m.shape
    y0 = int(H * IGNORAR_ARRIBA)
    x0, x1 = int(W * 0.12), int(W * 0.97)
    alto = max(8, (H - y0) // 6)
    mejor, fila = 0.0, -1
    for y in range(y0, H - alto, alto // 2):
        banda = m[y:y + alto, x0:x1]
        cols = (banda.sum(axis=0) >= max(2, alto * 0.12))
        # columnas con llama agrupadas en bloques de 8 px para no premiar puntos sueltos
        n = cols[: len(cols) // 8 * 8].reshape(-1, 8).any(axis=1).mean()
        if n > mejor:
            mejor, fila = float(n), y
    return mejor, fila


def procesar_video(args) -> dict:
    ruta, nombre, tpl, msk, cada = args
    info = inspeccionar(ruta)
    dur = info["duracion"]
    w, h, x, y = area_de_juego(ruta, dur)
    hh = 2 * round(h * ANCHO / w / 2)
    plantillas = []
    for alto in ALTURAS:
        f = alto / tpl.shape[0]
        t = cv2.resize(tpl, (max(8, round(tpl.shape[1] * f)), alto), interpolation=cv2.INTER_AREA)
        m = cv2.resize(msk, (t.shape[1], alto), interpolation=cv2.INTER_NEAREST)
        plantillas.append((t, m))
    cmd = ["ffmpeg", "-v", "error", "-i", str(ruta), "-vf", f"fps=1/{cada},crop={w}:{h}:{x}:{y},scale={ANCHO}:{hh}",
           "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    import subprocess
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n, muestras = 0, []
    tam = ANCHO * hh * 3
    while True:
        buf = p.stdout.read(tam)
        if len(buf) < tam:
            break
        frame = np.frombuffer(buf, np.uint8).reshape(hh, ANCHO, 3)
        s, d = puntuar_frame(frame, plantillas)
        f, fb = fuego_en_fila(frame)
        muestras.append({"t": round(n * cada, 2), "s": round(s, 4), "caja": d, "f": round(f, 3), "fila": fb})
        n += 1
    p.wait()
    return {"video": nombre, "duracion": dur, "area": [w, h, x, y], "muestras": muestras}


def tramos(muestras: list[dict], umbral: float, cada: float, minimo: float, hueco: float = 1.5) -> list[dict]:
    out, actual = [], []
    for m in muestras:
        if m["s"] >= umbral:
            if actual and m["t"] - actual[-1]["t"] > hueco + cada:
                out.append(actual); actual = []
            actual.append(m)
    if actual:
        out.append(actual)
    res = []
    for g in out:
        dur = g[-1]["t"] - g[0]["t"] + cada
        if dur >= minimo:
            cx = np.median([a["caja"][0] for a in g]); cy = np.median([a["caja"][1] for a in g])
            estable = sum(abs(a["caja"][0] - cx) < 40 and abs(a["caja"][1] - cy) < 40 for a in g) / len(g)
            top = max(g, key=lambda a: a["s"])
            res.append({"inicio": g[0]["t"], "fin": round(g[-1]["t"] + cada, 2), "media": round(float(np.mean([a["s"] for a in g])), 4),
                        "maxima": top["s"], "t_max": top["t"], "caja_max": top["caja"], "estable": round(estable, 2)})
    return res


def _fuente(n):
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)
    except OSError:
        return ImageFont.load_default()


def frame_en(ruta: Path, t: float, area) -> np.ndarray:
    w, h, x, y = area
    hh = 2 * round(h * ANCHO / w / 2)
    import subprocess
    out = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", str(ruta), "-frames:v", "1", "-vf",
                          f"crop={w}:{h}:{x}:{y},scale={ANCHO}:{hh}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(out, np.uint8).reshape(hh, ANCHO, 3).copy()


def hoja_evidencia(items: list[dict], rutas: dict, destino: Path, titulo: str, plantilla_png: Path | None):
    """items: {video, t, caja, texto}. Cada celda: fotograma con la caja de la mejor coincidencia."""
    ancho, cols = 480, 3
    celdas = []
    for it in items:
        fr = frame_en(rutas[it["video"]], it["t"], it["area"])
        x, y, w, h = it["caja"]
        cv2.rectangle(fr, (x, y), (x + w, y + h), (0, 0, 255), 3)
        im = Image.fromarray(fr[:, :, ::-1]).resize((ancho, int(fr.shape[0] * ancho / fr.shape[1])))
        celdas.append((im, it["texto"]))
    alto_c = max(c[0].height for c in celdas) + 56 if celdas else 100
    filas = -(-len(celdas) // cols)
    img = Image.new("RGB", (cols * (ancho + 8) + 8, 60 + filas * alto_c), (20, 20, 24))
    d = ImageDraw.Draw(img)
    d.text((10, 14), titulo, font=_fuente(24), fill=(255, 255, 255))
    if plantilla_png and plantilla_png.exists():
        tp = Image.open(plantilla_png).convert("RGBA"); tp.thumbnail((50, 50))
        img.paste(tp, (img.width - 60, 5), tp)
    for i, (im, txt) in enumerate(celdas):
        x, y = 8 + (i % cols) * (ancho + 8), 60 + (i // cols) * alto_c
        img.paste(im, (x, y))
        for k, linea in enumerate(txt.split("\n")):
            d.text((x + 2, y + im.height + 3 + 20 * k), linea, font=_fuente(16), fill=(255, 230, 0) if k else (255, 255, 255))
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.save(destino)


def _stem(recorte: str) -> str:
    """Nombre del recorte sin extensión ni acentos (jalapeño.png -> jalapeno), para los nombres de archivo de salida."""
    from pipeline.comun import normalizar
    return normalizar(Path(recorte).stem)


def mmss(s: float) -> str:
    return f"{int(s) // 60}:{s - 60 * (int(s) // 60):04.1f}"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--canal", default="pvz")
    p.add_argument("--recorte", default="lanzaguisantes.png")
    p.add_argument("--salida", default="salida/planta")
    p.add_argument("--informe", default="informe-lanzaguisantes.txt")
    p.add_argument("--cada", type=float, default=1.0)
    p.add_argument("--umbral", type=float, default=0.70)
    p.add_argument("--min-tramo", type=float, default=5.0)
    p.add_argument("--n", type=int, default=7)
    p.add_argument("--procesos", type=int, default=4)
    p.add_argument("--local")
    p.add_argument("--escenas", type=int, default=0, help="elegir un tramo por escena (vídeos distintos) y escribir tramos-<planta>.json")
    p.add_argument("--primero", default="", help="vídeo con el que empezar (primera escena)")
    p.add_argument("--ventana", type=float, default=8.0, help="duración de cada tramo elegido (s)")
    p.add_argument("--antes", type=float, default=2.5, help="segundos antes de que aparezca la planta")
    p.add_argument("--fuego", type=float, default=0.0, help="si >0: también busca explosiones (fila en llamas) con esta cobertura mínima (0-1)")
    p.add_argument("--antes-fuego", type=float, default=3.0, help="segundos antes de la explosión")
    a = p.parse_args(argv)
    c = cfg_canal(a.canal)
    fuente = abrir_fuente(a.local)
    out = Path(a.salida)
    out.mkdir(parents=True, exist_ok=True)
    tp = fuente.descargar(f"{c['carpeta']}/recursos/{c['recursos']['recortes']}", a.recorte, Path("trabajo/planta"))
    if not tp:
        raise SystemExit(f"No existe el recorte {a.recorte}")
    tpl, msk = cargar_plantilla(tp)
    log(f"Plantilla {a.recorte}: {tpl.shape[1]}x{tpl.shape[0]} px (tras recortar el borde transparente)")
    ruta_e = f"{c['carpeta']}/{c['entrada']}"
    videos = [i for i in fuente.listar(ruta_e) if not i["is_dir"] and i["name"].lower().endswith((".mp4", ".webm", ".mov", ".mkv"))]
    rutas = {}
    for it in videos:
        rutas[it["name"]] = fuente.descargar(ruta_e, it["name"], Path("trabajo/entrada"))
    log(f"{len(rutas)} vídeos descargados; buscando…")
    with Pool(a.procesos) as pool:
        resultados = pool.map(procesar_video, [(r, n, tpl, msk, a.cada) for n, r in rutas.items()], chunksize=1)
    (out / "puntuaciones.json").write_text(json.dumps(resultados))

    L = [f"INFORME DE BÚSQUEDA: {_stem(a.recorte)}", "",
         f"Plantilla: recursos/recortes/{a.recorte}. Método: coincidencia de plantilla (OpenCV TM_CCOEFF_NORMED con máscara) a {len(ALTURAS)} tamaños,",
         f"1 fotograma cada {a.cada:g} s, sin bordes negros, ignorando el {IGNORAR_ARRIBA:.0%} superior (barra de cartas).",
         f"Umbral de 'buena coincidencia': {a.umbral:.2f} (escala 0-1). Tramo mínimo: {a.min_tramo:g} s.", "",
         "== RESUMEN POR VÍDEO ==", "(máx = mejor puntuación de un fotograma; p90 = percentil 90; tramos = rachas ≥ umbral y ≥ tramo mínimo)", ""]
    mejores, evidencia_top = [], []
    for r in resultados:
        ss = np.array([m["s"] for m in r["muestras"]]) if r["muestras"] else np.array([0.0])
        tr = tramos(r["muestras"], a.umbral, a.cada, a.min_tramo)
        r["tramos"] = tr
        L.append(f"{r['video']}  [{r['duracion']:.0f} s, área de juego {r['area'][0]}x{r['area'][1]}]  máx {ss.max():.3f} · p90 {np.percentile(ss, 90):.3f} · tramos: {len(tr)}")
        for t in sorted(tr, key=lambda t: -t["media"]):
            L.append(f"    {mmss(t['inicio'])}–{mmss(t['fin'])} ({t['fin']-t['inicio']:.0f} s) media {t['media']:.3f} máx {t['maxima']:.3f} estable {t['estable']:.0%}")
            mejores.append({**t, "video": r["video"], "area": r["area"]})
        best = max(r["muestras"], key=lambda m: m["s"]) if r["muestras"] else None
        if best:
            evidencia_top.append({"video": r["video"], "t": best["t"], "caja": best["caja"], "area": r["area"],
                                  "texto": f"{r['video']}\nmejor fotograma {mmss(best['t'])} · puntuación {best['s']:.3f}"})
    # un tramo por vídeo (el mejor), ordenados por calidad (puntuación media; desempate: estabilidad)
    por_video = {}
    for t in mejores:
        if t["video"] not in por_video or (t["media"], t["estable"]) > (por_video[t["video"]]["media"], por_video[t["video"]]["estable"]):
            por_video[t["video"]] = t
    elegidos = sorted(por_video.values(), key=lambda t: (-t["media"], -t["estable"]))[: a.n]
    L += ["", f"== {a.n} TRAMOS PROPUESTOS (vídeos distintos, de mejor a peor) ==", ""]
    if not elegidos:
        L.append("Ningún tramo supera el umbral. Mira la hoja de diagnóstico (mejor fotograma de cada vídeo) para decidir el umbral.")
    for i, t in enumerate(elegidos, 1):
        L.append(f"{i}. {t['video']}  inicio {t['inicio']:.1f} s ({mmss(t['inicio'])})  fin {t['fin']:.1f} s ({mmss(t['fin'])})  "
                 f"duración {t['fin']-t['inicio']:.0f} s  puntuación media {t['media']:.3f} (máx {t['maxima']:.3f}, estable {t['estable']:.0%})")
    if len(elegidos) < a.n:
        L.append(f"\nAVISO: solo hay {len(elegidos)} vídeos con tramo válido; no se llega a {a.n}.")
    L += ["", f"Nada se ha renderizado. Hojas de evidencia: diagnostico-{_stem(a.recorte)}.png (mejor fotograma de cada vídeo) y tramos-{_stem(a.recorte)}.png (tramos propuestos).", ""]
    (out / a.informe).write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))
    areas = {r["video"]: r["area"] for r in resultados}
    hoja_evidencia(evidencia_top, rutas, out / f"diagnostico-{_stem(a.recorte)}.png", "Mejor coincidencia de cada vídeo (caja roja)", tp)
    if elegidos:
        hoja_evidencia([{"video": t["video"], "t": t["t_max"], "caja": t["caja_max"], "area": t["area"],
                         "texto": f"{i}. {t['video']}\n{mmss(t['inicio'])}–{mmss(t['fin'])} · media {t['media']:.3f}"} for i, t in enumerate(elegidos, 1)],
                       rutas, out / f"tramos-{_stem(a.recorte)}.png", "Tramos propuestos (fotograma de mejor coincidencia)", tp)
    Image.open(tp).convert("RGBA").save(out / f"plantilla-{_stem(a.recorte)}.png")
    if a.escenas:
        por_escena(resultados, rutas, a, out, tp)


def por_escena(resultados: list[dict], rutas: dict, a, out: Path, tp: Path):
    """Un tramo de --ventana s por escena, de vídeos distintos, empezando por --primero. Cada tramo empieza --antes s antes de
    que aparezca la planta (para ver cómo la ponen y lo que hace) y se descarta si tiene una pantalla de pausa (OCR)."""
    from pipeline import pausas
    from pipeline.comun import normalizar
    stem = _stem(a.recorte)
    candidatos = {}
    for r in resultados:
        cs = []
        for t in r.get("tramos", []):
            ini = max(0.0, t["inicio"] - a.antes)
            fin = min(r["duracion"], ini + a.ventana)
            ini = max(0.0, fin - a.ventana)
            cs.append({"video": r["video"], "inicio": round(ini, 1), "fin": round(fin, 1), "puntuacion": t["media"], "maxima": t["maxima"],
                       "t_planta": t["inicio"], "t_max": t["t_max"], "caja": t["caja_max"], "area": r["area"], "tipo": "planta (recorte)",
                       "fin_tramo": min(r["duracion"], t["fin"])})
        # explosiones: fotogramas con una fila de llamas muy por encima de lo normal en ese vídeo
        fs = [m.get("f", 0.0) for m in r["muestras"]]
        base = float(np.median(fs)) if fs else 0.0
        picos = [m for m in r["muestras"] if m.get("f", 0) - base >= a.fuego] if a.fuego > 0 else []
        grupos = []
        for m in picos:
            if grupos and m["t"] - grupos[-1][-1]["t"] <= 1.5:
                grupos[-1].append(m)
            else:
                grupos.append([m])
        for g in grupos:
            top = max(g, key=lambda m: m["f"])
            t_exp = g[0]["t"]
            ini = max(0.0, t_exp - a.antes_fuego)
            fin = min(r["duracion"], ini + a.ventana)
            ini = max(0.0, fin - a.ventana)
            # si el recorte del jalapeño se vio justo antes, mejor (es la planta y no otra explosión)
            antes = [m["s"] for m in r["muestras"] if t_exp - 3.0 <= m["t"] <= t_exp]
            cs.append({"video": r["video"], "inicio": round(ini, 1), "fin": round(fin, 1), "puntuacion": round(min(1.0, top["f"] - base), 3),
                       "maxima": round(max(antes, default=0.0), 3), "t_planta": None, "t_explosion": t_exp, "t_max": top["t"],
                       "caja": [0, max(0, top["fila"]), ANCHO, 60], "area": r["area"], "tipo": "explosión (fila en llamas)"})
        cs.sort(key=lambda c: (-c["puntuacion"], -c["maxima"]))
        if cs:
            candidatos[r["video"]] = cs
    orden = sorted(candidatos, key=lambda v: (-candidatos[v][0]["puntuacion"]))
    if a.primero:
        pv = next((v for v in candidatos if normalizar(v) == normalizar(a.primero)), None)
        if pv:
            orden.remove(pv); orden.insert(0, pv)
        else:
            log(f"AVISO: {a.primero} no tiene ningún tramo con el {stem} por encima del umbral; se empieza por el mejor vídeo.")
    # ventanas posibles de cada vídeo: si la planta se ve mucho rato, varias ventanas seguidas dentro del tramo (cada media ventana)
    def ventanas(c):
        out_v, ini = [], c["inicio"]
        fin_t = max(c["fin"], c.get("fin_tramo") or 0.0)
        while ini + a.ventana <= fin_t + 0.01 and len(out_v) < 12:
            out_v.append({**c, "inicio": round(ini, 1), "fin": round(ini + a.ventana, 1)})
            ini += a.ventana / 2
        return out_v or [c]
    validas, descartes = {}, []
    for v in orden:
        for c in candidatos[v][:6]:
            for w in ventanas(c):
                if any(not (w["fin"] <= x["inicio"] or w["inicio"] >= x["fin"]) for x in validas.get(v, [])):
                    continue          # no solapar con otra ventana ya elegida del mismo vídeo
                mal = pausas.revisar_tramo(Path(rutas[v]), w["inicio"], w["fin"])
                if mal:
                    descartes.append(f"{v} {w['inicio']:.1f}-{w['fin']:.1f} s: GAME PAUSED/menú en t={[m['t'] for m in mal][:4]}")
                    continue
                validas.setdefault(v, []).append(w)
                if len(validas[v]) >= 3:
                    break
            if len(validas.get(v, [])) >= 3:
                break
    # primero una ventana de cada vídeo (empezando por --primero); si faltan, se repiten vídeos pero nunca en escenas seguidas
    elegidos, ronda = [], 0
    while len(elegidos) < a.escenas and any(len(validas.get(v, [])) > ronda for v in orden):
        for v in orden:
            if len(elegidos) >= a.escenas:
                break
            if len(validas.get(v, [])) > ronda:
                elegidos.append(validas[v][ronda])
        ronda += 1
    for i in range(1, len(elegidos)):      # separar repetidos seguidos
        if elegidos[i]["video"] == elegidos[i - 1]["video"]:
            j = next((k for k in range(i + 1, len(elegidos)) if elegidos[k]["video"] != elegidos[i - 1]["video"]
                      and (k + 1 >= len(elegidos) or elegidos[k + 1]["video"] != elegidos[i]["video"])), None)
            if j is not None:
                elegidos[i], elegidos[j] = elegidos[j], elegidos[i]
    L = [f"TRAMOS POR ESCENA ({stem}): un tramo de {a.ventana:g} s por escena, vídeos distintos, empezando {a.antes:g} s antes de que aparezca la planta.",
         f"Puntuación = coincidencia media con el recorte {a.recorte} (0-1) mientras se ve la planta. Tramos con pantalla de pausa descartados (OCR).", ""]
    for i, c in enumerate(elegidos, 1):
        cuando = (f"la planta aparece a los {c['t_planta']:.1f} s" if c.get("t_planta") is not None
                  else f"la fila arde a los {c['t_explosion']:.1f} s; recorte antes: {c['maxima']:.3f}")
        L.append(f"{i}. {c['video']}  inicio {c['inicio']:.1f} s  fin {c['fin']:.1f} s  puntuación {c['puntuacion']:.3f} · {c.get('tipo', '')} ({cuando})")
    if len(elegidos) < a.escenas:
        L.append(f"\nAVISO: solo {len(elegidos)} tramos válidos para {a.escenas} escenas.")
    if descartes:
        L += ["", "Descartados por pausa:"] + ["  " + d for d in descartes]
    (out / f"escenas-{stem}.txt").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))
    (out / f"tramos-escenas-{stem}.json").write_text(json.dumps(elegidos, ensure_ascii=False, indent=1), encoding="utf-8")
    if elegidos:
        hoja_evidencia([{"video": c["video"], "t": c["t_max"], "caja": c["caja"], "area": c["area"],
                         "texto": f"{i}. {c['video']}\n{c['inicio']:.1f}-{c['fin']:.1f} s · punt. {c['puntuacion']:.3f}"} for i, c in enumerate(elegidos, 1)],
                       rutas, out / f"escenas-{stem}.png", f"Tramos por escena: {stem}", tp)


if __name__ == "__main__":
    main()
