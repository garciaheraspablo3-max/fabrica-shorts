"""Analiza los Shorts de referencia (solo lee de Drive) y extrae su "receta" de edición medible.

Uso:
  python pipeline/analisis_referencias.py --ruta "GTA_Comparaciones/referencias" --salida salida/analisis
  python pipeline/analisis_referencias.py --local DIR_TIPO_DRIVE --ruta GTA_Comparaciones/referencias --salida salida/analisis

Por cada vídeo mide (solo con ffmpeg + numpy + pillow):
  - duración, resolución, fps, audio
  - cortes de escena (marcas de tiempo) y ritmo: duración media/mediana de plano, cortes por segundo
  - sonoridad (LUFS), picos de efectos de sonido (golpes de energía) y proporción de tiempo con voz/sonido
  - maquetación: línea divisoria horizontal estable (pantalla partida), banda de subtítulos
    (filas con texto amarillo/blanco con borde) y barras negras
  - hojas de contacto (fotogramas en cada corte) para verlos con los ojos
Escribe: <salida>/analisis.json, <salida>/analisis.md, <salida>/hojas/*.jpg y <salida>/resumen.md
(resumen agregado de todos los vídeos: la "receta" de estilo con valores medios).
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import ejecutar, guardar_json, log, slug
from pipeline.drive import abrir_fuente
from pipeline.inspeccion import inspeccionar

EXT_VIDEO = (".mp4", ".webm", ".mov", ".mkv", ".m4v")
SR = 16000          # audio para el análisis
VENTANA = 0.02      # s por ventana de energía
UMBRAL_ESCENA = 0.30


# --------------------------------------------------------------------------- Drive
def listar_videos(fuente, ruta: str, nivel: int = 0, max_nivel: int = 4) -> list[tuple[str, dict]]:
    """Todos los vídeos bajo `ruta` (recursivo). Devuelve (ruta_carpeta, item)."""
    out: list[tuple[str, dict]] = []
    for it in sorted(fuente.listar(ruta), key=lambda i: i["name"].lower()):
        if it["is_dir"]:
            if nivel < max_nivel:
                out += listar_videos(fuente, f"{ruta}/{it['name']}", nivel + 1, max_nivel)
        elif it["name"].lower().endswith(EXT_VIDEO):
            out.append((ruta, it))
    return out


# --------------------------------------------------------------------------- ffmpeg
def cortes_de_escena(ruta: Path, umbral: float = UMBRAL_ESCENA) -> list[float]:
    r = ejecutar(["ffmpeg", "-hide_banner", "-nostats", "-i", ruta, "-an",
                  "-vf", f"select='gt(scene,{umbral})',showinfo", "-f", "null", "-"], check=False)
    ts = [float(m.group(1)) for m in re.finditer(r"pts_time:([0-9.]+)", r.stderr or "")]
    return sorted(set(round(t, 3) for t in ts))


def sonoridad(ruta: Path) -> dict:
    r = ejecutar(["ffmpeg", "-hide_banner", "-nostats", "-i", ruta, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], check=False)
    txt = r.stderr or ""
    ult = txt.rfind("Summary:")
    res = txt[ult:] if ult >= 0 else ""
    def num(patron):
        m = re.search(patron, res)
        return float(m.group(1)) if m else None
    return {"lufs": num(r"I:\s+(-?[0-9.]+) LUFS"), "rango_lu": num(r"LRA:\s+(-?[0-9.]+) LU"),
            "pico_dbtp": num(r"Peak:\s+(-?[0-9.]+) dBFS")}


def audio_pcm(ruta: Path) -> np.ndarray:
    import subprocess  # salida binaria: no sirve ejecutar(), que devuelve texto
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                       capture_output=True)
    return np.frombuffer(p.stdout, dtype=np.int16).astype(np.float32) / 32768.0 if p.stdout else np.zeros(0, np.float32)


def analizar_audio(pcm: np.ndarray) -> dict:
    """Envolvente de energía -> actividad (voz/sonido) y picos de efectos (golpes de energía)."""
    if pcm.size < SR:
        return {"actividad": 0.0, "picos_sfx": [], "picos_por_s": 0.0}
    n = int(SR * VENTANA)
    nv = pcm.size // n
    rms = np.sqrt((pcm[: nv * n].reshape(nv, n) ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    suelo = np.percentile(db, 10)
    actividad = float((db > max(suelo + 12, -50)).mean())
    # picos: subida brusca de energía respecto a los 0.3 s anteriores (efectos, golpes, memes)
    k = int(0.3 / VENTANA)
    picos = []
    ult = -1e9
    for i in range(k, nv):
        base = db[i - k:i].mean()
        if db[i] - base > 9 and db[i] > -38 and (i * VENTANA - ult) > 0.35:
            picos.append(round(i * VENTANA, 2))
            ult = i * VENTANA
    dur = pcm.size / SR
    return {"actividad": round(actividad, 3), "picos_sfx": picos, "picos_por_s": round(len(picos) / max(dur, 1), 3)}


def extraer_fotogramas(ruta: Path, carpeta: Path, fps: float = 2.0, ancho: int = 270) -> list[Path]:
    carpeta.mkdir(parents=True, exist_ok=True)
    for f in carpeta.glob("f_*.png"):
        f.unlink()
    ejecutar(["ffmpeg", "-v", "error", "-i", ruta, "-an", "-vf", f"fps={fps},scale={ancho}:-2", carpeta / "f_%04d.png"], check=False)
    return sorted(carpeta.glob("f_*.png"))


def fotograma_en(ruta: Path, t: float, destino: Path, ancho: int = 360) -> Path | None:
    ejecutar(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", ruta, "-frames:v", "1", "-vf", f"scale={ancho}:-2", destino], check=False)
    return destino if destino.exists() else None


# --------------------------------------------------------------------------- maquetación
def maquetacion(fotogramas: list[Path]) -> dict:
    """Línea divisoria horizontal, barras negras y banda de subtítulos a partir de fotogramas pequeños."""
    if not fotogramas:
        return {}
    pasos = max(1, len(fotogramas) // 60)
    imgs = [np.asarray(Image.open(f).convert("RGB"), dtype=np.float32) for f in fotogramas[::pasos]]
    h, w = imgs[0].shape[:2]
    grises = np.stack([i.mean(axis=2) for i in imgs])                      # N,h,w
    # borde horizontal estable: diferencia entre filas contiguas, constante en el tiempo y a lo ancho
    dif = np.abs(np.diff(grises, axis=1))                                  # N,h-1,w
    fuerte = (dif > 28).mean(axis=2)                                       # N,h-1  fracción del ancho con borde
    persistencia = (fuerte > 0.80).mean(axis=0)                            # fracción de fotogramas con borde casi total
    cand = [(int(y), float(p)) for y, p in enumerate(persistencia) if p > 0.6]
    divisor = None
    if cand:
        y, p = max(cand, key=lambda c: c[1])
        divisor = {"fila_relativa": round((y + 1) / h, 3), "persistencia": round(p, 2)}
    # barras negras arriba/abajo
    fila_media = grises.mean(axis=(0, 2))
    def barra(filas):
        n = 0
        for v in filas:
            if v < 12:
                n += 1
            else:
                break
        return round(n / h, 3)
    barras = {"superior": barra(fila_media), "inferior": barra(fila_media[::-1])}
    # texto amarillo (subtítulo resaltado) y blanco con borde: filas con muchos píxeles de ese color
    rgb = np.stack(imgs)                                                   # N,h,w,3
    amarillo = ((rgb[..., 0] > 200) & (rgb[..., 1] > 170) & (rgb[..., 2] < 90))
    blanco = ((rgb.min(axis=3) > 235))
    def banda(mascara, minimo):
        por_fila = mascara.mean(axis=(0, 2))
        if por_fila.max() < minimo:
            return None
        umbral = por_fila.max() * 0.35
        filas = np.where(por_fila > umbral)[0]
        return {"desde_relativa": round(filas.min() / h, 3), "hasta_relativa": round((filas.max() + 1) / h, 3),
                "centro_relativo": round(float(np.average(np.arange(h), weights=por_fila)) / h, 3),
                "presencia": round(float(mascara.any(axis=(1, 2)).mean()), 2)}
    return {"divisor": divisor, "barras_negras": barras,
            "texto_amarillo": banda(amarillo, 0.0008), "texto_blanco": banda(blanco, 0.01),
            "tamano_analisis": [w, h]}


def movimiento_zoom(fotogramas: list[Path]) -> dict:
    """Estima 'zooms/sacudidas' como cambios fuertes entre fotogramas consecutivos que no son cortes."""
    if len(fotogramas) < 3:
        return {}
    pasos = max(1, len(fotogramas) // 200)
    prev = None
    difs = []
    for f in fotogramas[::pasos]:
        a = np.asarray(Image.open(f).convert("L").resize((48, 85)), dtype=np.float32)
        if prev is not None:
            difs.append(float(np.abs(a - prev).mean()))
        prev = a
    d = np.array(difs)
    return {"cambio_medio": round(float(d.mean()), 2), "cambio_p90": round(float(np.percentile(d, 90)), 2)}


# --------------------------------------------------------------------------- hojas de contacto
def hoja_contacto(rutas: list[Path], marcas: list[str], destino: Path, columnas: int = 6, ancho: int = 360) -> Path | None:
    if not rutas:
        return None
    imgs = []
    for r in rutas:
        im = Image.open(r).convert("RGB")
        im = im.resize((ancho, int(im.height * ancho / im.width)))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 76, 16], fill=(0, 0, 0))
        d.text((3, 2), marcas[len(imgs)], fill=(255, 255, 0))
        imgs.append(im)
    filas = (len(imgs) + columnas - 1) // columnas
    alto = max(i.height for i in imgs)
    hoja = Image.new("RGB", (columnas * ancho, filas * alto), (20, 20, 20))
    for n, im in enumerate(imgs):
        hoja.paste(im, ((n % columnas) * ancho, (n // columnas) * alto))
    destino.parent.mkdir(parents=True, exist_ok=True)
    hoja.save(destino, quality=82)
    return destino


# --------------------------------------------------------------------------- un vídeo
def analizar_video(ruta: Path, salida: Path, nombre: str) -> dict:
    info = inspeccionar(ruta)
    dur = info["duracion"]
    log(f"  · {info['archivo']}: {dur:.1f}s")
    cortes = cortes_de_escena(ruta)
    limites = [0.0] + [c for c in cortes if 0 < c < dur] + [dur]
    planos = [round(b - a, 2) for a, b in zip(limites, limites[1:]) if b - a > 0.05]
    audio = {"sonoridad": sonoridad(ruta), **analizar_audio(audio_pcm(ruta))} if info["audio"] else {}
    tmp = salida / "tmp" / nombre
    frames = extraer_fotogramas(ruta, tmp)
    res = {
        "archivo": info["archivo"], "duracion": dur, "resolucion": [info["video"]["ancho"], info["video"]["alto"]] if info["video"] else None,
        "fps": info["video"]["fps"] if info["video"] else None, "audio_info": info["audio"],
        "cortes": cortes, "n_planos": len(planos), "planos_s": planos,
        "plano_medio_s": round(statistics.mean(planos), 2) if planos else None,
        "plano_mediano_s": round(statistics.median(planos), 2) if planos else None,
        "cortes_por_s": round(len(cortes) / max(dur, 1), 3),
        "audio": audio, "maquetacion": maquetacion(frames), "movimiento": movimiento_zoom(frames),
    }
    # hojas de contacto: un fotograma justo después de cada corte (máx. 48) o, si no hay cortes, uno cada 2 s
    puntos = [0.05] + [c + 0.08 for c in cortes]
    if len(puntos) < 8:
        puntos = [min(dur - 0.1, i * 2.0) for i in range(max(1, int(dur // 2) + 1))]
    paso = max(1, len(puntos) // 48)
    puntos = puntos[::paso][:48]
    sueltos = []
    for n, t in enumerate(puntos):
        f = fotograma_en(ruta, t, tmp / f"c_{n:03d}.png")
        if f:
            sueltos.append((f, f"{t:5.1f}s"))
    hojas = []
    for k in range(0, len(sueltos), 24):
        trozo = sueltos[k:k + 24]
        h = hoja_contacto([p for p, _ in trozo], [m for _, m in trozo], salida / "hojas" / f"{nombre}-{k // 24 + 1}.jpg")
        if h:
            hojas.append(h.name)
    res["hojas"] = hojas
    for f in tmp.glob("*.png"):
        f.unlink()
    return res


# --------------------------------------------------------------------------- informes
def _med(valores):
    v = [x for x in valores if x is not None]
    return round(statistics.median(v), 2) if v else None


def resumen_md(res: list[dict]) -> str:
    if not res:
        return "# Receta de estilo\n\nNo se analizó ningún vídeo.\n"
    cps = [r["cortes_por_s"] for r in res]
    L = ["# Receta de estilo (medianas de todos los Shorts de referencia)", "",
         f"- Vídeos analizados: **{len(res)}** · duración mediana: **{_med([r['duracion'] for r in res])} s** "
         f"(mín {min(r['duracion'] for r in res):.0f} s, máx {max(r['duracion'] for r in res):.0f} s)",
         f"- Ritmo: **{_med(cps)} cortes/s** · plano mediano **{_med([r['plano_mediano_s'] for r in res])} s**",
         f"- Sonoridad mediana: **{_med([r['audio'].get('sonoridad', {}).get('lufs') for r in res if r['audio']])} LUFS**",
         f"- Efectos de sonido (picos de energía): **{_med([r['audio'].get('picos_por_s') for r in res if r['audio']])} por segundo**",
         f"- Tiempo con voz/sonido activo: **{_med([r['audio'].get('actividad') for r in res if r['audio']])}** (0-1)", ""]
    div = [r["maquetacion"].get("divisor") for r in res if r["maquetacion"].get("divisor")]
    L.append(f"- Pantalla partida (línea divisoria estable): {len(div)}/{len(res)} vídeos"
             + (f", fila mediana a **{_med([d['fila_relativa'] for d in div])}** de la altura" if div else ""))
    am = [r["maquetacion"].get("texto_amarillo") for r in res if r["maquetacion"].get("texto_amarillo")]
    bl = [r["maquetacion"].get("texto_blanco") for r in res if r["maquetacion"].get("texto_blanco")]
    if am:
        L.append(f"- Texto amarillo: en {len(am)}/{len(res)} vídeos, centro a **{_med([a['centro_relativo'] for a in am])}** de la altura")
    if bl:
        L.append(f"- Texto blanco: en {len(bl)}/{len(res)} vídeos, centro a **{_med([a['centro_relativo'] for a in bl])}** de la altura")
    L += ["", "| Vídeo | s | Res. | Cortes | Plano med. | Cortes/s | LUFS | SFX/s | Divisor | Hojas |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in res:
        a, m = r["audio"], r["maquetacion"]
        L.append(f"| {r['archivo']} | {r['duracion']:.0f} | {'x'.join(map(str, r['resolucion'] or []))} | {len(r['cortes'])} | {r['plano_medio_s']} | "
                 f"{r['cortes_por_s']} | {a.get('sonoridad', {}).get('lufs')} | {a.get('picos_por_s')} | "
                 f"{(m.get('divisor') or {}).get('fila_relativa', '-')} | {', '.join(r['hojas'])} |")
    return "\n".join(L) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ruta", default="GTA_Comparaciones/referencias", help="carpeta de Drive con los Shorts de referencia (se recorre entera)")
    p.add_argument("--salida", default="salida/analisis")
    p.add_argument("--local", help="directorio con estructura de Drive (pruebas)")
    p.add_argument("--cache", help="caché de descargas")
    p.add_argument("--max", type=int, default=25, help="máximo de vídeos a analizar")
    p.add_argument("--max-mb", type=float, default=200, help="se omiten los archivos más grandes de esto")
    a = p.parse_args(argv)

    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    fuente = abrir_fuente(a.local, a.cache)
    try:
        videos = listar_videos(fuente, a.ruta)
    except FileNotFoundError:
        raise SystemExit(f"ERROR: no existe la carpeta {a.ruta} en Drive. Revisa el árbol de Drive (workflow 'Prueba de Drive').")
    omitidos = [(r, i) for r, i in videos if i["size"] / 1e6 > a.max_mb]
    videos = [(r, i) for r, i in videos if i["size"] / 1e6 <= a.max_mb][: a.max]
    if not videos:
        raise SystemExit(f"ERROR: no se encontró ningún vídeo bajo {a.ruta}.")
    log(f"{len(videos)} vídeos de referencia en {a.ruta}" + (f" ({len(omitidos)} omitidos por tamaño)" if omitidos else ""))

    resultados, fallos = [], []
    for n, (carpeta, it) in enumerate(videos, 1):
        try:
            ruta = fuente.descargar(carpeta, it["name"], salida / "descargas")
            r = analizar_video(ruta, salida, f"{n:02d}-{slug(Path(it['name']).stem)[:40]}")
            r["carpeta"] = carpeta
            resultados.append(r)
            ruta.unlink(missing_ok=True)
        except Exception as e:  # un vídeo roto no debe tirar el análisis entero
            fallos.append(f"{it['name']}: {e}")
            log(f"  ! {it['name']}: {e}")
    guardar_json(resultados, salida / "analisis.json")
    md = resumen_md(resultados)
    if fallos:
        md += "\n## No se pudieron analizar\n" + "\n".join(f"- {f}" for f in fallos) + "\n"
    if omitidos:
        md += "\n## Omitidos por tamaño\n" + "\n".join(f"- {r}/{i['name']} ({i['size']/1e6:.0f} MB)" for r, i in omitidos) + "\n"
    (salida / "resumen.md").write_text(md, encoding="utf-8")
    log(md)
    return 0 if resultados else 1


if __name__ == "__main__":
    raise SystemExit(main())
