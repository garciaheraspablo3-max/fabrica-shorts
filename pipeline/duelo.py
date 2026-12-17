"""Montaje "duelo / elige una" (p. ej. 009-duelo-explosivos): en vez de la planta sola de la intro salen las opciones
numeradas (1, 2, 3) una a una; en cada escena OPCION su número grande abajo con la planta y el nombre; en el CIERRE
vuelven las tres opciones, cada una cuando la voz dice su número.

Se activa con ajustes['duelo'] (config/estilos.yaml del Short):
  duelo:
    opciones:
      - {escena: OPCION 1, numero: "1", recorte: petacereza.png, nombre: PETACEREZA, color: "#FF4D5E", palabra_cierre: uno}
    cierre: CIERRE
Las imágenes se dibujan aquí con PIL (recorte de Drive + número + nombre). Si falta un recorte, la tarjeta sale solo
con el número y el nombre (y el informe lo avisa).
"""
from __future__ import annotations

from pathlib import Path

from pipeline.comun import RAIZ

FUENTE = RAIZ / "assets" / "LuckiestGuy-Regular.ttf"


def activo(aj: dict) -> bool:
    return bool((aj.get("duelo") or {}).get("opciones"))


def recortes(aj: dict) -> list[str]:
    return [o["recorte"] for o in aj["duelo"]["opciones"] if o.get("recorte")] if activo(aj) else []


def _fuente(tam: int):
    from PIL import ImageFont
    return ImageFont.truetype(str(FUENTE), tam)


def _texto(d, xy, txt, tam, relleno="#FFFFFF", borde=10, anchor="mm"):
    d.text(xy, txt, font=_fuente(tam), fill=relleno, stroke_width=borde, stroke_fill="#000000", anchor=anchor)


def _circulo(d, cx, cy, r, color, numero, tam):
    d.ellipse([cx - r - 9, cy - r - 9, cx + r + 9, cy + r + 9], fill="#000000")
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color, outline="#FFFFFF", width=10)
    _texto(d, (cx, cy + tam * 0.06), numero, tam, borde=8)


def _planta(ruta: str | None, caja_w: int, caja_h: int):
    from PIL import Image
    if not ruta or not Path(ruta).exists():
        return None
    im = Image.open(ruta).convert("RGBA")
    bb = im.getbbox()
    if bb:
        im = im.crop(bb)
    k = min(caja_w / im.width, caja_h / im.height)
    return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)


def _sombra(im, radio=12, opacidad=200):
    """Contorno negro alrededor de la planta, para que se lea sobre cualquier fondo."""
    from PIL import Image, ImageFilter
    base = Image.new("RGBA", (im.width + 2 * radio, im.height + 2 * radio), (0, 0, 0, 0))
    base.alpha_composite(im, (radio, radio))
    a = base.split()[-1].point(lambda v: 255 if v > 60 else 0).filter(ImageFilter.MaxFilter(radio * 2 + 1))
    s = Image.new("RGBA", base.size, (0, 0, 0, 0))
    s.putalpha(a.point(lambda v: opacidad if v > 0 else 0))
    s.alpha_composite(base)
    return s


def tarjeta(o: dict, ruta: str | None, destino: Path, ancho=330, alto=560) -> Path:
    """Opción para la intro y el cierre: planta arriba, número en círculo y nombre debajo."""
    from PIL import Image, ImageDraw
    pad = 20
    lienzo = Image.new("RGBA", (ancho + 2 * pad, alto), (0, 0, 0, 0))
    pl = _planta(ruta, ancho - 20, alto - 250)
    base_planta = alto - 230
    if pl:
        pl = _sombra(pl)
        lienzo.alpha_composite(pl, ((lienzo.width - pl.width) // 2, max(0, base_planta - pl.height)))
    else:
        d0 = ImageDraw.Draw(lienzo)
        _texto(d0, (lienzo.width // 2, base_planta // 2 + 20), "?", 260, relleno=o.get("color", "#FFE600"), borde=12)
    d = ImageDraw.Draw(lienzo)
    _circulo(d, lienzo.width // 2, alto - 150, 70, o.get("color", "#FFE600"), str(o["numero"]), 120)
    nombre = o.get("nombre", "")
    tam = 62
    while tam > 30 and _fuente(tam).getlength(nombre) > lienzo.width - 10:
        tam -= 2
    _texto(d, (lienzo.width // 2, alto - 38), nombre, tam, borde=8)
    destino.parent.mkdir(parents=True, exist_ok=True)
    lienzo.save(destino)
    return destino


def insignia(o: dict, ruta: str | None, destino: Path, W=1080) -> Path:
    """Franja de cada OPCION (abajo): número enorme en círculo + planta + nombre, sobre una cinta del color de la opción."""
    from PIL import Image, ImageDraw
    alto = 360
    lienzo = Image.new("RGBA", (W - 60, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(lienzo)
    col = o.get("color", "#FFE600")
    rgb = tuple(int(col.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    d.rounded_rectangle([90, 95, lienzo.width - 10, alto - 45], radius=48, fill=rgb + (215,), outline="#000000", width=10)
    _circulo(d, 150, alto // 2 + 25, 125, col, str(o["numero"]), 230)
    pl = _planta(ruta, 230, 300)
    x_txt = 300
    if pl:
        pl = _sombra(pl)
        lienzo.alpha_composite(pl, (lienzo.width - pl.width - 25, alto - 40 - pl.height))
        hueco = lienzo.width - pl.width - 40 - x_txt
    else:
        hueco = lienzo.width - 30 - x_txt
    nombre = o.get("nombre", "")
    tam = 110
    while tam > 40 and _fuente(tam).getlength(nombre) > hueco:
        tam -= 2
    _texto(d, (x_txt, alto // 2 + 30), nombre, tam, borde=10, anchor="lm")
    destino.parent.mkdir(parents=True, exist_ok=True)
    lienzo.save(destino)
    return destino


def generar(aj: dict, rutas: dict, carpeta: Path) -> tuple[dict, list[str]]:
    """Dibuja las imágenes del duelo y devuelve {nombre_logico: ruta} para añadir a rutas, y los avisos."""
    nuevas, avisos = {}, []
    if not activo(aj):
        return nuevas, avisos
    for i, o in enumerate(aj["duelo"]["opciones"], 1):
        r = rutas.get(o.get("recorte"))
        if o.get("recorte") and not r:
            avisos.append(f"Falta el recorte {o['recorte']!r} de la opción {o['numero']}: su tarjeta sale sin la planta (solo número y nombre).")
        nuevas[f"duelo-tarjeta-{i}.png"] = str(tarjeta(o, r, carpeta / f"duelo-tarjeta-{i}.png"))
        nuevas[f"duelo-insignia-{i}.png"] = str(insignia(o, r, carpeta / f"duelo-insignia-{i}.png"))
    return nuevas, avisos


def capas(plan: dict, tiempos: list[dict], aj: dict, total: float) -> list[dict]:
    """Capas con hora: tarjetas en la intro (una a una), insignia en cada OPCION y tarjetas en el CIERRE con su número."""
    from pipeline.planos import t_escalado
    du, it = aj["duelo"], aj["intro"]
    ops = du["opciones"]
    n = len(ops)
    W = aj["video"]["ancho"]
    out = []
    xs = [round(W * (2 * k + 1) / (2 * n)) for k in range(n)]
    d_intro = float(it["duracion_s"])
    t_ini = float(du.get("intro_desde_s", 0.25))
    paso = float(du.get("intro_paso_s", 0.45))
    for k, o in enumerate(ops):
        out.append({"tipo": "duelo-tarjeta", "archivo": f"duelo-tarjeta-{k + 1}.png", "t_on": round(t_ini + k * paso, 2),
                    "t_off": d_intro, "x": xs[k], "y": int(du.get("intro_y", 1020)), "escena": "INTRO", "salida": False})
    por_nombre = {e["nombre"]: (e, t) for e, t in zip(plan["escenas"], tiempos)}
    for k, o in enumerate(ops):
        if o.get("escena") in por_nombre:
            _, t = por_nombre[o["escena"]]
            ini = max(t["t0"], d_intro) + 0.05
            out.append({"tipo": "duelo-insignia", "archivo": f"duelo-insignia-{k + 1}.png", "t_on": round(ini, 2),
                        "t_off": round(min(t["t0"] + t["dur"], total - 0.05), 2), "x": W // 2, "y": int(du.get("insignia_y", 1530)),
                        "escena": o["escena"]})
    if du.get("cierre") in por_nombre:
        _, t = por_nombre[du["cierre"]]
        fin = round(total - 0.05, 2)
        for k, o in enumerate(ops):
            tt = t_escalado(0.3 + 0.45 * k, t, o.get("palabra_cierre"))
            out.append({"tipo": "duelo-tarjeta", "archivo": f"duelo-tarjeta-{k + 1}.png", "t_on": round(t["t0"] + tt, 2), "t_off": fin,
                        "x": xs[k], "y": int(du.get("cierre_y", 1480)), "escena": du["cierre"], "salida": True, "escala": du.get("cierre_escala", 0.85)})
    return out


def filtro(k: int, c: dict, ruta: str, iw: int, ih: int) -> tuple[list[str], str]:
    """Pop (con rebote) de una tarjeta, o entrada deslizando desde la izquierda de la insignia."""
    t_on, t_off = c["t_on"], c["t_off"]
    u = f"(t-{t_on})"
    anim = f"setpts=PTS-STARTPTS+{t_on}/TB"
    bw = int(iw * c.get("escala", 1.0)) // 2 * 2
    if c["tipo"] == "duelo-tarjeta":
        s = f"if(lt({u},0.12),0.2+1.1*{u}/0.12,if(lt({u},0.3),1.3-0.3*({u}-0.12)/0.18,1))"
        sal = f"min(1,max(0.02,({t_off}-t)/0.15))" if c.get("salida", True) else "1"
        f = (f"[{k}:v]format=rgba,scale={bw}:-2:flags=bicubic,{anim},"
             f"scale=w='max(2,trunc({bw}*({s})*({sal})/2)*2)':h=-2:eval=frame:flags=bilinear[ic{k}]")
        ov = f"overlay=x='{c['x']}-w/2':y='{c['y']}-h/2':enable='between(t,{t_on},{t_off})':eof_action=pass"
        return [f], ov
    # insignia: entra deslizando desde la izquierda con un pequeño rebote y sale encogiéndose
    sal = f"min(1,max(0.02,({t_off}-t)/0.15))"
    f = (f"[{k}:v]format=rgba,scale={bw}:-2:flags=bicubic,{anim},"
         f"scale=w='max(2,trunc({bw}*({sal})/2)*2)':h=-2:eval=frame:flags=bilinear[ic{k}]")
    offx = f"if(lt({u},0.22),-1100*pow(1-{u}/0.22,2),if(lt({u},0.34),25*sin(PI*({u}-0.22)/0.12),0))"
    ov = f"overlay=x='{c['x']}-w/2+{offx}':y='{c['y']}-h/2':enable='between(t,{t_on},{t_off})':eof_action=pass"
    return [f], ov
