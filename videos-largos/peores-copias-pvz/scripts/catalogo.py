"""Junta memes y sonidos en catalogo.json y hace las hojas de contacto por categoría.

python scripts/catalogo.py
Entrada: trabajo/memes_extraidos.json (extraer_memes.py), trabajo/sfx_extraidos.json (sfx_cortar.py)
Salida : catalogo.json, render/hojas/memes_CATEGORIA_N.jpg, render/hojas/sonidos.jpg
"""
import datetime, json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
from fuentes import BASE, MEMES
from hoja import hoja_de, FUENTE
from extraer_memes import rgba, frame
from segmentar import RANGOS

DESCARTADO = {
    "8495": "intro y explicación del pack (0:00-2:13), promo del canal (8:04-8:18), saludos/comentarios y despedida (11:28-fin)",
    "8503": "youtuber hablando, descuento y discord (0:00-2:22) y tutorial de cómo descargar (8:40-fin)",
    "8496": "intro 'apóyame' (0:00-0:40) y tutorial/descripción final (9:24-fin)",
    "8501": "pantalla de suscríbete final (9:53-fin)",
    "8500": "la imagen entera (solo se usa el audio)",
    "8494": "tarjetas negras numeradas con 'link in description', barras de colores entre animaciones y 'thanks for watching' (4:05-fin)",
    "8502": "nada (todo son memes)",
    "8491": "rótulo de intro (0:00-0:07), barras de colores entre clips y créditos/cierre (3:00-fin)",
    "8488": "bandas negras laterales (recorte 1536x864)",
    "8490": "bandas negras laterales (recorte 1538x864)",
    "8493": "nada", "8492": "nada",
}
LOGOS_PACK = {
    "8501": "clips de TV/cine: muchos llevan la mosca de la cadena (Nick, Disney XD, Cartoon Network...) en una esquina; revisar antes de usar",
    "8491": "algunos clips con mosca de cadena en una esquina",
    "8502": "algunos clips con mosca de cadena o marca de agua",
    "8496": "vídeos de redes: algunos con texto o subtítulos incrustados",
    "8503": "imágenes de internet: varias con texto incrustado (anotado en la descripción)",
}
COLOR_CR = {"alto": (255, 90, 90), "medio": (255, 210, 80), "bajo": (230, 230, 230)}


def tablero(h, w, c=16):
    y, x = np.mgrid[0:h, 0:w]
    v = np.where(((x // c) + (y // c)) % 2 == 0, 200, 150).astype(np.uint8)
    return np.stack([v, v, v], -1)


def miniatura(r):
    t = r.get("duracion", 0) / 2
    if r["tipo"] == "imagen":
        return Image.open(BASE / r["archivo"]).convert("RGB")
    if r.get("es_verde"):
        k = rgba(BASE / r["archivo_chroma"], t, None, decoder="libvpx-vp9")
        if k is not None:
            a = k[..., 3:4] / 255.0
            im = k[..., :3] * a + tablero(*k.shape[:2]) * (1 - a)
            return Image.fromarray(im.astype(np.uint8))
    return Image.fromarray(frame(BASE / r["archivo"], t))


def encajar(im, w, h):
    """Mete la imagen en un lienzo w x h sin deformarla."""
    im = im.copy()
    im.thumbnail((w, h))
    lienzo = Image.new("RGB", (w, h), (20, 20, 20))
    lienzo.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
    return lienzo


def onda(path, w=300, h=60):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
                         capture_output=True).stdout
    x = np.abs(np.frombuffer(raw, np.float32))
    im = Image.new("RGB", (w, h), (25, 25, 35))
    if len(x):
        b = np.array_split(x, w)
        d = ImageDraw.Draw(im)
        for i, s in enumerate(b):
            v = float(s.max()) if len(s) else 0
            d.line([(i, h / 2 - v * h / 2), (i, h / 2 + v * h / 2)], fill=(90, 200, 255))
    return im


def main():
    memes = json.loads((BASE / "trabajo" / "memes_extraidos.json").read_text())
    sfx = json.loads((BASE / "trabajo" / "sfx_extraidos.json").read_text())
    for r in memes:
        r["logos_o_marcas"] = r.pop("notas", "") or ""
        if r["fuente"] in LOGOS_PACK:
            r["aviso_pack"] = LOGOS_PACK[r["fuente"]]
        r.pop("volumen_max_db", None)
    memes.sort(key=lambda r: (r["categoria"], r["id"]))
    cat = {
        "descripcion": "Catálogo de memes, efectos y sonidos para los vídeos largos del canal de PvZ. "
                       "Rutas relativas a videos-largos/peores-copias-pvz/. Los archivos (clips/, media/) no están en git.",
        "generado": datetime.date.today().isoformat(),
        "campos": {
            "id": "identificador único (pack_segmento)",
            "archivo": "clip MP4 (H.264+AAC) o PNG para imágenes fijas",
            "archivo_chroma": "solo si es_verde: WebM VP9 con canal alfa, fondo verde ya quitado",
            "chroma_limpio": "false = quedan bordes verdes o el sujeto queda semitransparente: no usar sin revisar",
            "emociones": "etiquetas para elegir meme según la frase",
            "riesgo_copyright": "alto (Nickelodeon, Disney, Dragon Ball, Simpson, pelis, juegos...), medio (memes de "
                                "gente real / youtubers), bajo (animaciones genéricas, emojis, efectos)",
            "texto_ofensivo": "true = lleva tacos o insultos escritos",
            "logos_o_marcas": "logos, marcas de agua o texto de otro youtuber vistos en el clip",
        },
        "fuentes": {a: {"archivo": p, "categoria_principal": next((r["categoria"] for r in memes if r["fuente"] == a), "sonidos"),
                        "rango_usado_s": RANGOS.get(a), "descartado": DESCARTADO[a]} for a, p in MEMES.items()},
        "resumen": {},
        "clips": memes,
        "sonidos": sfx,
    }
    res = {}
    for r in memes:
        res.setdefault(r["categoria"], {"clips": 0, "verdes": 0, "chroma_no_limpio": 0, "copyright_alto": 0})
        d = res[r["categoria"]]
        d["clips"] += 1
        d["verdes"] += bool(r.get("es_verde"))
        d["chroma_no_limpio"] += bool(r.get("es_verde") and not r.get("chroma_limpio"))
        d["copyright_alto"] += r["riesgo_copyright"] == "alto"
    res["sonidos"] = {"clips": len(sfx), "copyright_alto": sum(s["riesgo_copyright"] == "alto" for s in sfx)}
    cat["resumen"] = res
    (BASE / "catalogo.json").write_text(json.dumps(cat, indent=1, ensure_ascii=False))
    print(json.dumps(res, indent=1, ensure_ascii=False))

    # hojas de contacto por categoría (color de la etiqueta = riesgo de copyright; X = chroma no limpio)
    hojas = BASE / "render" / "hojas"
    hojas.mkdir(parents=True, exist_ok=True)
    for c in sorted({r["categoria"] for r in memes}):
        rs = [r for r in memes if r["categoria"] == c]
        por = 120
        for p in range(0, len(rs), por):
            items = []
            for r in rs[p:p + por]:
                et = r["id"].split("_", 1)[1] if c != "cortos" else r["id"]
                et = f"{r['fuente']}_{et}"[:15] + (" X" if r.get("es_verde") and not r.get("chroma_limpio") else "")
                items.append((encajar(miniatura(r), 192, 108), et, COLOR_CR[r["riesgo_copyright"]]))
            hoja_de(items, hojas / f"memes_{c}_{p // por + 1}.jpg", columnas=10, ancho=192,
                    titulo=f"{c} ({p + 1}-{min(p + por, len(rs))} de {len(rs)})  etiqueta: blanco=copyright bajo, "
                           f"amarillo=medio, rojo=alto; X=chroma no limpio; fondo de cuadros=transparente")
    items = [(onda(BASE / s["archivo"]), f"{s['id'][4:6]} {s['nombre'][:24]}", COLOR_CR[s["riesgo_copyright"]])
             for s in sfx]
    hoja_de(items, hojas / "sonidos.jpg", columnas=5, ancho=300,
            titulo="Sonidos de 8500 (forma de onda tras normalizar). Color = riesgo de copyright")


if __name__ == "__main__":
    main()
