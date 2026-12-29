"""Construye gameplay_momentos.json, corta los clips y hace una hoja de contacto por grabación.

python scripts/construir_gameplay.py [--sin-cortar]

Entrada: scripts/anotaciones/gameplay.txt (revisado a ojo) + trabajo/gameplay_stats/*.json (analizar_gameplay.py)
Salida : gameplay_momentos.json, clips/gameplay/ALIAS/*.mp4, render/hojas/gameplay_ALIAS.jpg
"""
import argparse, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fuentes import ruta, BASE, GAMEPLAYS
from hoja import frame_en, hoja_de, mmss

COPIA = {
    "2538": "Sandbox de arriba (Sandbox Play...)",
    "2539": "Sandbox de lado con guisantes armados (Plants VS Zo...)",
    "2545": "Sandbox de lado con guisantes armados (Plants VS Zo...)",
    "2541": "Angry Plants",
    "2542": "Angry Plants",
    "2546": "Angry Plants",
    "2544": "Juego de fusionar plantas (Plants vs Zo..., icono verde)",
}
CROP = {"2544": "472:1080:664:0"}
CROP_RECOMENDADO = {"2541": "1080:488:0:956"}
EVENTOS = ("WIN", "FAIL", "BOSS", "cofre", "Ad Break", "explos", "bomba", "TNT", "fuego", "NEW PLANTS", "DAVE")
COLOR = {"momento": "lime", "muerto": "gray", "anuncio": "orange", "especial": "cyan", "fuera": "red"}


def leer():
    out = []
    for l in (BASE / "scripts" / "anotaciones" / "gameplay.txt").read_text().splitlines():
        if not l.strip() or l.startswith("#"):
            continue
        a, rango, tipo, motivo = [p.strip() for p in l.split("|", 3)]
        i, f = (float(x) for x in rango.split("-"))
        out.append({"alias": a, "inicio": i, "fin": f, "tipo": tipo, "motivo": motivo})
    return out


def puntuar(m, st):
    seg = [x for x in st if m["inicio"] <= x["t"] < m["fin"]]
    if not seg:
        return 0.0
    base = sum(x["punt"] for x in seg) / len(seg)          # movimiento relativo (0..3) + fuego
    juego = sum(x["estado"] == "juego" for x in seg) / len(seg)
    bonus = 1.5 * sum(e.lower() in m["motivo"].lower() for e in EVENTOS)
    return round(min(10.0, 2.0 * base * juego + bonus + 2.0 * juego), 1)


def cortar(m, idx):
    a = m["alias"]
    carpeta = BASE / "clips" / "gameplay" / a
    carpeta.mkdir(parents=True, exist_ok=True)
    out = carpeta / f"{a}_{idx:02d}_{m['tipo']}_{int(m['inicio']):03d}-{int(m['fin']):03d}.mp4"
    if not out.exists():
        vf = [f"crop={CROP[a]}"] if a in CROP else []
        cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{m['inicio']:.2f}", "-i", str(ruta(a)),
               "-t", f"{m['fin'] - m['inicio']:.2f}"]
        if vf:
            cmd += ["-vf", ",".join(vf)]
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
        subprocess.run(cmd, check=True)
    return str(out.relative_to(BASE))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sin-cortar", action="store_true")
    args = ap.parse_args()
    ms = leer()
    stats = {a: json.load(open(BASE / "trabajo" / "gameplay_stats" / f"{a}.json")) for a in GAMEPLAYS}
    avisos = []
    for m in ms:
        m["duracion"] = round(m["fin"] - m["inicio"], 2)
        m["archivo"] = GAMEPLAYS[m["alias"]]
        m["copia"] = COPIA[m["alias"]]
        if m["tipo"] == "momento":
            m["puntuacion"] = puntuar(m, stats[m["alias"]])
            if not 3 <= m["duracion"] <= 20:
                avisos.append(f"{m['alias']} {m['inicio']}-{m['fin']}: dura {m['duracion']} s (fuera de 3-20 s)")
            st = stats[m["alias"]]
            bordes = [st[min(len(st) - 1, int(m["inicio"]))]["estado"], st[min(len(st) - 1, int(m["fin"]) - 1)]["estado"]]
            m["bordes_limpios"] = all(b in ("juego", "muerto") for b in bordes) or "Ad Break" in m["motivo"]
    for a in GAMEPLAYS:
        n = sum(1 for m in ms if m["alias"] == a and m["tipo"] == "momento")
        if not 3 <= n <= 8:
            avisos.append(f"{a}: {n} momentos (se pedían 3-8)")
    if not args.sin_cortar:
        trabajos = [(m, i) for i, m in enumerate(ms) if m["tipo"] != "fuera"]
        with ThreadPoolExecutor(3) as ex:
            for (m, i), arch in zip(trabajos, ex.map(lambda x: cortar(*x), trabajos)):
                m["clip"] = arch
    # ranking dentro de cada grabación
    for a in GAMEPLAYS:
        mom = sorted([m for m in ms if m["alias"] == a and m["tipo"] == "momento"], key=lambda m: -m["puntuacion"])
        for k, m in enumerate(mom):
            m["ranking"] = k + 1
    salida = {
        "descripcion": "Momentos de mis grabaciones. Tiempos en segundos del archivo original de media/. "
                       "tipo: momento = lo mejor jugando; muerto = acelerar x4/x8; anuncio; especial = pantallas útiles "
                       "para el guion; fuera = no usar.",
        "archivos": {a: {"archivo": GAMEPLAYS[a], "copia": COPIA[a], "recorte_aplicado_a_los_clips": CROP.get(a),
                         "zona_de_juego_recomendada": CROP_RECOMENDADO.get(a)} for a in GAMEPLAYS},
        "momentos": [{k: m[k] for k in ("alias", "archivo", "copia", "tipo", "inicio", "fin", "duracion", "puntuacion",
                                        "ranking", "motivo", "bordes_limpios", "clip") if k in m} for m in ms],
        "avisos": avisos,
    }
    (BASE / "gameplay_momentos.json").write_text(json.dumps(salida, indent=1, ensure_ascii=False))
    DUR = {a: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                    str(ruta(a))], capture_output=True, text=True).stdout) for a in GAMEPLAYS}
    # hojas de contacto: cada tramo con su principio, mitad y final
    for a in GAMEPLAYS:
        items = []
        for m in sorted([m for m in ms if m["alias"] == a], key=lambda m: m["inicio"]):
            for f, et in ((0.02, "ini"), (0.5, "mitad"), (0.98, "fin")):
                t = min(m["inicio"] + (m["fin"] - m["inicio"]) * f, DUR[a] - 0.3)
                im = frame_en(ruta(a), t, w=320, crop=CROP.get(a))
                pt = f" {m['puntuacion']}" if "puntuacion" in m else ""
                items.append((im, f"{m['tipo'][:4]}{pt} {mmss(t)[:-2]}", COLOR[m["tipo"]]))
        hoja_de(items, BASE / "render" / "hojas" / f"gameplay_{a}.jpg", columnas=6 if a not in ("2544", "2541") else 9,
                ancho=200 if a not in ("2544", "2541") else 150,
                titulo=f"{a} - {COPIA[a]}  (verde=elegido, gris=tiempo muerto, naranja=anuncio, cian=especial, rojo=fuera)")
    print(len(ms), "tramos;", sum(m["tipo"] == "momento" for m in ms), "momentos")
    for x in avisos:
        print("AVISO:", x)


if __name__ == "__main__":
    main()
