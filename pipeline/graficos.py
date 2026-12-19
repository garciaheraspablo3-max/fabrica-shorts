"""Gráficos y efectos de pantalla por estilo de Short (config/estilos.yaml → ajustes['graficos'] y ajustes['efectos_video']).

graficos.items: imágenes dibujadas con PIL y superpuestas con hora:
  gen: silueta   → la planta en negro con un «?» (adivinanza)            {recorte}
  gen: contador  → número grande en un círculo con una etiqueta encima  {numero, etiqueta, color}
  gen: podio     → planta sobre un escalón de podio con el número       {numero, recorte, nombre, color}
  gen: barra     → barra de progreso de N partes, con k llenas           {partes, llenas, color, texto, ancho}
  gen: tarjeta   → tarjeta de opción (planta + número + nombre)          {numero, recorte, nombre, color}
  gen: marca     → X roja o tick verde enormes                           {tipo: x|tick, color}
  Cuándo: escena (nombre o INTRO), hasta (escena en la que termina; por defecto la misma), desfase (s), palabra (sale al decirla).
  Dónde: x, y (centro; con anim crece, x es el borde izquierdo). Animación: pop, izq, der, crece, nada.
efectos_video:
  desenfoque: {desde: escena|INTRO_FIN, hasta: escena, fuerza, oscurecer}   la imagen de juego borrosa y oscura (las capas no)
  revelar:    {escena, zoom, dur, flash}                                     al empezar esa escena: fuera desenfoque, zoom de golpe y destello
  bordes:     [{escenas: [...], color, grosor}]                              marco de color alrededor del vídeo
"""
from __future__ import annotations

from pathlib import Path

from pipeline.duelo import _circulo, _fuente, _planta, _sombra, _texto, tarjeta

GENERADORES = ("silueta", "contador", "podio", "barra", "tarjeta", "marca", "planta")


def activo(aj: dict) -> bool:
    return bool((aj.get("graficos") or {}).get("items"))


def recortes(aj: dict) -> list[str]:
    return list(dict.fromkeys(i["recorte"] for i in (aj.get("graficos") or {}).get("items", []) if i.get("recorte")))


def _rgb(col: str) -> tuple[int, int, int]:
    h = col.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _guardar(im, destino: Path) -> str:
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.save(destino)
    return str(destino)


def silueta(it: dict, ruta: str | None, destino: Path) -> str:
    from PIL import Image, ImageDraw, ImageFilter
    alto = int(it.get("alto", 900))
    pl = _planta(ruta, int(it.get("ancho", 760)), alto - 80)
    if pl is None:
        lienzo = Image.new("RGBA", (700, alto), (0, 0, 0, 0))
    else:
        a = pl.split()[-1].point(lambda v: 255 if v > 60 else 0)
        negro = Image.new("RGBA", pl.size, (12, 12, 18, 255))
        negro.putalpha(a)
        pad = 40
        lienzo = Image.new("RGBA", (pl.width + 2 * pad, pl.height + 2 * pad + 80), (0, 0, 0, 0))
        brillo = Image.new("RGBA", lienzo.size, (0, 0, 0, 0))
        g = Image.new("RGBA", pl.size, (255, 255, 255, 0))
        g.putalpha(a)
        brillo.alpha_composite(g, (pad, pad))
        brillo = brillo.filter(ImageFilter.GaussianBlur(14))
        al = brillo.split()[-1].point(lambda v: min(255, v * 2))
        brillo.putalpha(al)
        lienzo.alpha_composite(brillo)
        lienzo.alpha_composite(negro, (pad, pad))
    d = ImageDraw.Draw(lienzo)
    _texto(d, (lienzo.width // 2, lienzo.height // 2 - 20), "?", int(it.get("tam_interrogacion", 360)), relleno=it.get("color", "#FFE600"), borde=16)
    return _guardar(lienzo, destino)


def contador(it: dict, destino: Path) -> str:
    from PIL import Image, ImageDraw
    r = int(it.get("radio", 120))
    et = it.get("etiqueta", "")
    W = 2 * r + 120
    lienzo = Image.new("RGBA", (W, 2 * r + 110), (0, 0, 0, 0))
    d = ImageDraw.Draw(lienzo)
    _circulo(d, W // 2, 90 + r, r, it.get("color", "#FFE600"), str(it["numero"]), int(r * 1.75))
    if et:
        _texto(d, (W // 2, 48), et, 70, borde=9)
    return _guardar(lienzo, destino)


def podio(it: dict, ruta: str | None, destino: Path) -> str:
    """Escalón de podio (oro/plata/bronce) con el número enorme y la planta encima, y el nombre en el escalón."""
    from PIL import Image, ImageDraw
    ancho, alto = int(it.get("ancho", 330)), int(it.get("alto", 620))
    col = it.get("color", "#FFD23F")
    rgb = _rgb(col)
    lienzo = Image.new("RGBA", (ancho + 20, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(lienzo)
    esc_h = int(alto * 0.45)
    y0 = alto - esc_h
    oscuro = tuple(int(c * 0.7) for c in rgb)
    d.rounded_rectangle([10, y0, ancho + 10, alto - 4], radius=26, fill=rgb + (255,), outline="#000000", width=10)
    d.rectangle([22, y0 + 14, ancho - 2, y0 + 40], fill=tuple(min(255, int(c * 1.15)) for c in rgb) + (255,))
    d.rectangle([22, alto - 50, ancho - 2, alto - 22], fill=oscuro + (255,))
    _texto(d, (lienzo.width // 2, y0 + esc_h * 0.45), str(it["numero"]), int(esc_h * 0.72), borde=12)
    nombre = it.get("nombre", "")
    tam = 58
    while tam > 26 and _fuente(tam).getlength(nombre) > ancho - 30:
        tam -= 2
    _texto(d, (lienzo.width // 2, alto - 62), nombre, tam, borde=7)
    pl = _planta(ruta, ancho - 30, y0 - 20)
    if pl:
        pl = _sombra(pl)
        lienzo.alpha_composite(pl, ((lienzo.width - pl.width) // 2, max(0, y0 + 12 - pl.height)))
    return _guardar(lienzo, destino)


def barra(it: dict, destino: Path) -> str:
    """Barra de progreso: fondo oscuro con N casillas; las k primeras llenas del color. Con llenas=-1 solo una casilla (la k-ésima)."""
    from PIL import Image, ImageDraw
    ancho, alto = int(it.get("ancho", 640)), int(it.get("alto", 64))
    n, k = int(it.get("partes", 3)), int(it.get("llenas", 0))
    sola = it.get("casilla")
    lienzo = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(lienzo)
    if sola is None:
        d.rounded_rectangle([0, 0, ancho - 1, alto - 1], radius=alto // 2, fill=(20, 20, 28, 200), outline="#000000", width=6)
    paso = (ancho - 16) / n
    for i in range(n):
        if sola is not None and i != int(sola) - 1:
            continue
        if sola is None and i >= k:
            continue
        x0, x1 = 8 + i * paso + 3, 8 + (i + 1) * paso - 3
        d.rounded_rectangle([x0, 8, x1, alto - 9], radius=(alto - 16) // 2, fill=_rgb(it.get("color", "#36D96B")) + (255,), outline="#FFFFFF", width=4)
        if it.get("texto"):
            _texto(d, ((x0 + x1) / 2, alto / 2 + 2), str(it["texto"][i] if isinstance(it["texto"], list) else it["texto"]), int(alto * 0.62), borde=5)
    if sola is not None:   # solo esa casilla, recortada: así «crece» desde su borde izquierdo
        x0 = int(8 + (int(sola) - 1) * paso)
        lienzo = lienzo.crop((x0, 0, int(8 + int(sola) * paso) + 1, alto))
    return _guardar(lienzo, destino)


def marca(it: dict, destino: Path) -> str:
    from PIL import Image, ImageDraw
    t = int(it.get("tam", 380))
    lienzo = Image.new("RGBA", (t, t), (0, 0, 0, 0))
    d = ImageDraw.Draw(lienzo)
    g = int(t * 0.16)
    if it.get("tipo", "x") == "x":
        col = it.get("color", "#FF2A2A")
        for borde, c, w in ((True, "#000000", g + 22), (False, col, g)):
            d.line([(t * 0.15, t * 0.15), (t * 0.85, t * 0.85)], fill=c, width=w)
            d.line([(t * 0.85, t * 0.15), (t * 0.15, t * 0.85)], fill=c, width=w)
    else:
        col = it.get("color", "#2BD957")
        pts = [(t * 0.12, t * 0.55), (t * 0.4, t * 0.82), (t * 0.9, t * 0.2)]
        d.line(pts, fill="#000000", width=g + 22, joint="curve")
        d.line(pts, fill=col, width=g, joint="curve")
    return _guardar(lienzo, destino)


def planta(it: dict, ruta: str | None, destino: Path) -> str:
    """La planta sola (recorte de Drive) con contorno negro."""
    from PIL import Image
    pl = _planta(ruta, int(it.get("ancho", 760)), int(it.get("alto", 800)))
    im = _sombra(pl) if pl else Image.new("RGBA", (10, 10), (0, 0, 0, 0))
    return _guardar(im, destino)


def generar(aj: dict, rutas: dict, carpeta: Path) -> tuple[dict, list[str]]:
    nuevas, avisos = {}, []
    if not activo(aj):
        return nuevas, avisos
    for k, it in enumerate(aj["graficos"]["items"]):
        nombre = f"grafico-{k:02d}-{it['gen']}.png"
        r = rutas.get(it.get("recorte"))
        if it.get("recorte") and not r:
            avisos.append(f"Falta el recorte {it['recorte']!r} del gráfico {it['gen']} ({it.get('escena')}): sale sin la planta.")
        destino = carpeta / nombre
        g = it["gen"]
        if g == "silueta":
            nuevas[nombre] = silueta(it, r, destino)
        elif g == "contador":
            nuevas[nombre] = contador(it, destino)
        elif g == "podio":
            nuevas[nombre] = podio(it, r, destino)
        elif g == "barra":
            nuevas[nombre] = barra(it, destino)
        elif g == "tarjeta":
            nuevas[nombre] = str(tarjeta(it, r, destino))
        elif g == "planta":
            nuevas[nombre] = planta(it, r, destino)
        elif g == "marca":
            nuevas[nombre] = marca(it, destino)
        else:
            avisos.append(f"Gráfico desconocido {g!r} (opciones: {', '.join(GENERADORES)}).")
    return nuevas, avisos


def _ventana(nombre: str, por_nombre: dict, d_intro: float, total: float) -> tuple[float, float] | None:
    if nombre == "INTRO":
        return 0.0, d_intro
    if nombre == "FIN":
        return total, total
    if nombre not in por_nombre:
        return None
    _, t = por_nombre[nombre]
    return t["t0"], t["t0"] + t["dur"]


def capas(plan: dict, tiempos: list[dict], aj: dict, total: float) -> list[dict]:
    from pipeline.planos import t_escalado
    d_intro = float(aj["intro"]["duracion_s"])
    por_nombre = {e["nombre"]: (e, t) for e, t in zip(plan["escenas"], tiempos)}
    out = []
    for k, it in enumerate(aj["graficos"]["items"]):
        v = _ventana(it.get("escena", "INTRO"), por_nombre, d_intro, total)
        h = _ventana(it.get("hasta", it.get("escena", "INTRO")), por_nombre, d_intro, total)
        if not v or not h:
            continue
        ini = v[0]
        if it.get("escena") != "INTRO":
            ini = max(ini, d_intro if it.get("tras_intro", True) else 0.0)
        if it.get("palabra") and it.get("escena") in por_nombre:
            _, t = por_nombre[it["escena"]]
            ini = t["t0"] + t_escalado(None, t, it["palabra"])
        ini += float(it.get("desfase", 0.0))
        fin = min(h[1] if it.get("hasta") != "FIN" else total, total - 0.04)
        if fin - ini < 0.2:
            continue
        x = int(it.get("x", 540))
        if it["gen"] == "barra" and it.get("casilla") is not None:
            x += int(8 + (int(it["casilla"]) - 1) * (int(it.get("ancho", 640)) - 16) / int(it.get("partes", 3)))
        out.append({"tipo": "grafico", "archivo": f"grafico-{k:02d}-{it['gen']}.png", "t_on": round(ini, 2), "t_off": round(fin, 2),
                    "x": x, "y": int(it.get("y", 960)), "anim": it.get("anim", "pop"), "escala": float(it.get("escala", 1.0)),
                    "salida": bool(it.get("salida", True)), "escena": it.get("escena", "INTRO"), "gen": it["gen"],
                    "ancla": "izq" if it["gen"] == "barra" else "centro"})
    return out


def filtro(k: int, c: dict, ruta: str, iw: int, ih: int) -> tuple[list[str], str]:
    t_on, t_off = c["t_on"], c["t_off"]
    u = f"(t-{t_on})"
    anim_pts = f"setpts=PTS-STARTPTS+{t_on}/TB"
    bw = max(2, int(iw * c.get("escala", 1.0)) // 2 * 2)
    sal = f"min(1,max(0.02,({t_off}-t)/0.15))" if c.get("salida", True) else "1"
    a = c.get("anim", "pop")
    en = f"enable='between(t,{t_on},{t_off})':eof_action=pass"
    if a == "pop":
        s = f"if(lt({u},0.12),0.2+1.1*{u}/0.12,if(lt({u},0.3),1.3-0.3*({u}-0.12)/0.18,1))"
        f = f"[{k}:v]format=rgba,scale={bw}:-2:flags=bicubic,{anim_pts},scale=w='max(2,trunc({bw}*({s})*({sal})/2)*2)':h=-2:eval=frame:flags=bilinear[ic{k}]"
        return [f], f"overlay=x='{c['x']}-w/2':y='{c['y']}-h/2':{en}"
    if a == "crece":   # de izquierda a derecha desde x
        s = f"min(1,max(0.01,{u}/0.45))"
        f = f"[{k}:v]format=rgba,scale={bw}:-2:flags=bicubic,{anim_pts},scale=w='max(2,trunc({bw}*({s})/2)*2)':h=ih:eval=frame:flags=bilinear[ic{k}]"
        return [f], f"overlay=x='{c['x']}':y='{c['y']}-h/2':{en}"
    f = f"[{k}:v]format=rgba,scale={bw}:-2:flags=bicubic,{anim_pts},scale=w='max(2,trunc({bw}*({sal})/2)*2)':h=-2:eval=frame:flags=bilinear[ic{k}]"
    if a in ("izq", "der"):
        sg = -1 if a == "izq" else 1
        offx = f"if(lt({u},0.25),{sg}*1100*pow(1-{u}/0.25,2),if(lt({u},0.37),{-sg}*25*sin(PI*({u}-0.25)/0.12),0))"
        return [f], f"overlay=x='{c['x']}-w/2+{offx}':y='{c['y']}-h/2':{en}"
    if c.get("ancla") == "izq":
        return [f], f"overlay=x='{c['x']}':y='{c['y']}-h/2':{en}"
    return [f], f"overlay=x='{c['x']}-w/2':y='{c['y']}-h/2':{en}"


def tiempos_efectos(plan: dict, tiempos: list[dict], aj: dict, total: float) -> dict:
    """Horas concretas de los efectos de pantalla (para el filtro y para el informe)."""
    ev = aj.get("efectos_video") or {}
    d_intro = float(aj["intro"]["duracion_s"])
    por_nombre = {e["nombre"]: (e, t) for e, t in zip(plan["escenas"], tiempos)}
    out = {}
    de = ev.get("desenfoque")
    if de:
        a = d_intro if de.get("desde", "INTRO_FIN") == "INTRO_FIN" else (_ventana(de["desde"], por_nombre, d_intro, total) or (d_intro,))[0]
        b = (_ventana(de.get("hasta", "FIN"), por_nombre, d_intro, total) or (total, total))[1]
        if ev.get("revelar") and ev["revelar"].get("escena") in por_nombre:
            b = min(b, por_nombre[ev["revelar"]["escena"]][1]["t0"])
        out["desenfoque"] = {"desde": round(max(0.0, a - 0.05), 3), "hasta": round(b, 3), "fuerza": int(de.get("fuerza", 22)), "oscurecer": float(de.get("oscurecer", -0.12))}
    rv = ev.get("revelar")
    if rv and rv.get("escena") in por_nombre:
        out["revelar"] = {"t": round(por_nombre[rv["escena"]][1]["t0"], 3), "zoom": float(rv.get("zoom", 1.35)), "dur": float(rv.get("dur", 0.6)), "flash": float(rv.get("flash", 0.85))}
    bordes = []
    for b in ev.get("bordes") or []:
        for nombre in b.get("escenas", []):
            v = _ventana(nombre, por_nombre, d_intro, total)
            if v:
                bordes.append({"desde": round(max(v[0], d_intro if b.get("tras_intro", True) else 0), 3), "hasta": round(v[1], 3), "color": b.get("color", "#FF2A2A"), "grosor": int(b.get("grosor", 24)), "escena": nombre})
    if bordes:
        out["bordes"] = bordes
    return out


def cadena_efectos(etiqueta: str, ef: dict, W: int, H: int, fps: int) -> tuple[list[str], str]:
    """Filtros sobre la imagen de juego ya montada (antes de memes, gráficos y subtítulos)."""
    cad, ult, n = [], etiqueta, 0

    def paso(f):
        nonlocal ult, n
        n += 1
        cad.append(f"[{ult}]{f}[ef{n}]")
        ult = f"ef{n}"

    de = ef.get("desenfoque")
    if de:
        en = f"enable='between(t,{de['desde']},{de['hasta']})'"
        paso(f"boxblur=luma_radius={de['fuerza']}:luma_power=2:chroma_radius={max(2, de['fuerza'] // 2)}:chroma_power=2:{en}")
        if de["oscurecer"]:
            paso(f"eq=brightness={de['oscurecer']}:saturation=0.75:{en}")
    rv = ef.get("revelar")
    if rv:
        T, Z, D = rv["t"], rv["zoom"], rv["dur"]
        z = f"if(between(in_time,{T},{T + D}),{Z}-({Z}-1)*(in_time-{T})/{D},1)"
        paso(f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={fps}")
        paso(f"eq=brightness='{rv['flash']}*max(0,1-(t-{T})/0.35)*gte(t,{T})':eval=frame")
    for b in ef.get("bordes", []):
        col = b["color"].lstrip("#")
        paso(f"drawbox=x=0:y=0:w=iw:h=ih:color=0x{col}@1:t={b['grosor']}:enable='between(t,{b['desde']},{b['hasta']})'")
    return cad, ult
