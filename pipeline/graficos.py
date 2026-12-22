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
  gen: texto     → rótulo suelto (p. ej. «VS»)                           {texto, tam, color}
  gen: opcion    → planta encima de su botón A/B/C                       {letra, recorte, color, silueta}
  gen: flecha    → bocadillo de comentarios con una flecha               {color}
  gen: chat      → panel de chat falso (cabecera con la planta)          {recorte, nombre, estado, ancho, alto}
  gen: burbuja   → mensaje del chat                                      {texto, lado: mio|suyo, hora, visto}
  gen: cronometro→ cronómetro animado                                    {vueltas_s, ritmo, etiqueta, color}
  gen: reloj     → reloj de agujas animado con la hora debajo            {claves: [[escena, desfase, "8:00"], ...], sin_hora}
  gen: boton     → botón grande que se pulsa solo                        {letra, color, pulsa: [0.5, 2.4]}
  Extras: encima (por delante de los memes), oscila (px, va y viene), mudo (entra sin sonido).
efectos_video:
  brillo:     [{escenas: [...], brillo, contraste, saturacion, gamma}]       esa escena más luminosa
  desenfoque: {desde: escena|INTRO_FIN, hasta: escena, fuerza, oscurecer}   la imagen de juego borrosa y oscura (las capas no)
  revelar:    {escena, zoom, dur, flash}                                     al empezar esa escena: fuera desenfoque, zoom de golpe y destello
  bordes:     [{escenas: [...], color, grosor}]                              marco de color alrededor del vídeo
"""
from __future__ import annotations

from pathlib import Path

from pipeline.duelo import _circulo, _fuente, _planta, _sombra, _texto, tarjeta

GENERADORES = ("silueta", "contador", "podio", "barra", "tarjeta", "marca", "planta", "texto", "opcion", "flecha", "chat", "burbuja", "cronometro", "reloj", "boton")
ANIMADOS = ("cronometro", "reloj", "boton")     # un PNG por fotograma (ver animar)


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


def texto(it: dict, destino: Path) -> str:
    from PIL import Image, ImageDraw
    t = int(it.get("tam", 300))
    w = int(_fuente(t).getlength(str(it["texto"]))) + 80
    im = Image.new("RGBA", (w, int(t * 1.25) + 40), (0, 0, 0, 0))
    _texto(ImageDraw.Draw(im), (w // 2, im.height // 2 + t * 0.05), str(it["texto"]), t, relleno=it.get("color", "#FFFFFF"), borde=int(it.get("borde", 16)))
    return _guardar(im, destino)


def _dibujar_boton(letra: str, col: str, hundido: float, tam: int = 300):
    """Botón de goma visto de frente: canto oscuro abajo y tapa de color que baja al pulsarlo (hundido 0..1)."""
    from PIL import Image, ImageDraw
    rgb = _rgb(col)
    canto = int(tam * 0.15)
    im = Image.new("RGBA", (tam + 40, tam + canto + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r, x0, y0 = int(tam * 0.26), 20, 20
    b = int(canto * 0.8 * hundido)
    d.rounded_rectangle([x0 - 10, y0 + b - 10, x0 + tam + 10, y0 + tam + canto + 10], radius=r + 8, fill="#000000")
    d.rounded_rectangle([x0, y0 + canto, x0 + tam, y0 + tam + canto], radius=r, fill=tuple(int(c * 0.55) for c in rgb) + (255,))
    claro = tuple(min(255, int(c + (255 - c) * 0.25 * hundido)) for c in rgb)
    d.rounded_rectangle([x0, y0 + b, x0 + tam, y0 + tam + b], radius=r, fill=claro + (255,), outline="#FFFFFF", width=max(6, tam // 30))
    d.rounded_rectangle([x0 + tam * 0.16, y0 + b + tam * 0.08, x0 + tam * 0.84, y0 + b + tam * 0.15], radius=int(tam * 0.04), fill=tuple(int(c + (255 - c) * 0.55) for c in claro) + (255,))
    _texto(d, (x0 + tam / 2, y0 + b + tam * 0.57), letra, int(tam * 0.7), borde=max(6, tam // 26))
    return im


def opcion(it: dict, ruta: str | None, destino: Path) -> str:
    from PIL import Image
    ancho, alto = int(it.get("ancho", 300)), int(it.get("alto", 560))
    bt = _dibujar_boton(str(it["letra"]), it.get("color", "#FFD23F"), 0.0, int(it.get("tam_boton", 210)))
    im = Image.new("RGBA", (max(ancho, bt.width), alto), (0, 0, 0, 0))
    pl = _planta(ruta, ancho - 30, alto - bt.height - 10)
    if pl:
        if it.get("silueta"):
            a = pl.split()[-1].point(lambda v: 255 if v > 60 else 0)
            pl = Image.new("RGBA", pl.size, (12, 12, 18, 255))
            pl.putalpha(a)
        else:
            pl = _sombra(pl, 8)
        im.alpha_composite(pl, ((im.width - pl.width) // 2, max(0, alto - bt.height + 6 - pl.height)))
    im.alpha_composite(bt, ((im.width - bt.width) // 2, alto - bt.height))
    return _guardar(im, destino)


def flecha(it: dict, destino: Path) -> str:
    """Bocadillo de comentarios (tres puntos) y una flecha gorda hacia la derecha, donde está el botón de comentarios."""
    from PIL import Image, ImageDraw
    W, H, col = 560, 260, it.get("color", "#FFE600")
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 30, 230, 190], radius=60, fill="#FFFFFF", outline="#000000", width=12)
    d.polygon([(60, 180), (60, 245), (125, 184)], fill="#FFFFFF", outline="#000000", width=12)
    d.rectangle([56, 160, 120, 178], fill="#FFFFFF")
    for x in (70, 120, 170):
        d.ellipse([x - 15, 95, x + 15, 125], fill="#222222")
    pts = [(255, 80), (400, 80), (400, 20), (545, 115), (400, 210), (400, 150), (255, 150)]
    d.polygon(pts, fill=col)
    d.line(pts + [pts[0], pts[1]], fill="#000000", width=13, joint="curve")
    if it.get("angulo"):       # solo gira la flecha (el bocadillo se queda derecho)
        fl = im.crop((236, 0, W, H)).rotate(float(it["angulo"]), expand=True, resample=Image.BICUBIC)
        sal = Image.new("RGBA", (250 + fl.width, fl.height + 60), (0, 0, 0, 0))
        sal.alpha_composite(im.crop((0, 0, 236, H)), (0, sal.height - H))
        sal.alpha_composite(fl, (236, 0))
        im = sal
    return _guardar(im, destino)


def _letra(tam: int, negrita: bool = False):
    from PIL import ImageFont
    p = Path("/usr/share/fonts/truetype/dejavu") / ("DejaVuSans-Bold.ttf" if negrita else "DejaVuSans.ttf")
    return ImageFont.truetype(str(p), tam) if p.exists() else _fuente(tam)


def chat(it: dict, ruta: str | None, destino: Path) -> str:
    """Media pantalla de un chat falso: fondo oscuro y cabecera con la planta como foto de perfil."""
    from PIL import Image, ImageDraw
    W, H = int(it.get("ancho", 534)), int(it.get("alto", 790))
    im = Image.new("RGBA", (W, H), (11, 20, 26, 255))
    d = ImageDraw.Draw(im)
    for y in range(140, H, 90):
        for x in range(30 + (y // 90 % 2) * 45, W, 90):
            d.ellipse([x, y, x + 9, y + 9], fill=(20, 33, 41, 255))
    d.rectangle([0, 0, W, 124], fill=(32, 44, 51, 255))
    d.ellipse([16, 12, 116, 112], fill=it.get("color", "#FFFFFF"), outline="#FFFFFF", width=4)
    pl = _planta(ruta, 82, 82)
    if pl:
        im.alpha_composite(pl, (66 - pl.width // 2, 62 - pl.height // 2))
    tam = 44
    while tam > 22 and _letra(tam, True).getlength(it.get("nombre", "")) > W - 145:
        tam -= 1
    d.text((130, 46), it.get("nombre", ""), font=_letra(tam, True), fill="#FFFFFF", anchor="lm")
    d.text((130, 92), it.get("estado", ""), font=_letra(28), fill=it.get("color_estado", "#9DB0BA"), anchor="lm")
    return _guardar(im, destino)


def burbuja(it: dict, destino: Path) -> str:
    from PIL import Image, ImageDraw
    mio = it.get("lado", "mio") == "mio"
    f, fh = _letra(int(it.get("tam", 48)), True), _letra(26)
    tw = int(f.getlength(str(it["texto"])))
    pie = str(it.get("hora", ""))
    W, H = max(tw + 60, 210), int(it.get("tam", 48)) + 84
    im = Image.new("RGBA", (W + 24, H + 6), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = it.get("color") or ("#00805F" if mio else "#2A3942")
    x0 = 4 if mio else 20
    d.rounded_rectangle([x0, 3, x0 + W, H], radius=26, fill=col)
    d.polygon([(x0 + W - 30, 3), (x0 + W + 18, 3), (x0 + W - 6, 34)] if mio else [(x0 + 30, 3), (x0 - 18, 3), (x0 + 6, 34)], fill=col)
    d.text((x0 + 26, 18 + int(it.get("tam", 48)) // 2), str(it["texto"]), font=f, fill="#FFFFFF", anchor="lm")
    ticks = 58 if mio else 0
    d.text((x0 + W - 20 - ticks, H - 26), pie, font=fh, fill="#C9D6DB", anchor="rm")
    if mio:
        c = "#53BDEB" if it.get("visto", True) else "#C9D6DB"
        for dx in (0, 15):
            xx = x0 + W - 62 + dx
            d.line([(xx, H - 27), (xx + 9, H - 17), (xx + 27, H - 38)], fill=c, width=5, joint="curve")
    return _guardar(im, destino)


# ------------------------------------------------------------ gráficos animados ---
def _aguja(d, cx, cy, ang, largo, ancho, col, cola=0.0):
    """ang en vueltas (0 = arriba, sentido horario)."""
    import math
    s, c = math.sin(2 * math.pi * ang), -math.cos(2 * math.pi * ang)
    d.line([(cx - s * cola, cy - c * cola), (cx + s * largo, cy + c * largo)], fill=col, width=int(ancho))
    d.ellipse([cx + s * largo - ancho / 2, cy + c * largo - ancho / 2, cx + s * largo + ancho / 2, cy + c * largo + ancho / 2], fill=col)


def cuadro_cronometro(it: dict, u: float):
    import math
    from PIL import Image, ImageDraw
    vs, ritmo, col = float(it.get("vueltas_s", 1.0)), float(it.get("ritmo", 1.0)), it.get("color", "#FF3B30")
    W, H, cx, cy, R = 520, 640, 260, 330, 225
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([cx - 34, 38, cx + 34, 120], radius=12, fill="#000000")
    d.rounded_rectangle([cx - 24, 48, cx + 24, 116], radius=8, fill="#D9DEE3")
    d.rounded_rectangle([cx - 62, 14, cx + 62, 66], radius=18, fill="#000000")
    d.rounded_rectangle([cx - 52, 24, cx + 52, 56], radius=12, fill=col)
    d.ellipse([cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12], fill="#000000")
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=col)
    ri = R - 34
    d.ellipse([cx - ri - 5, cy - ri - 5, cx + ri + 5, cy + ri + 5], fill="#000000")
    d.ellipse([cx - ri, cy - ri, cx + ri, cy + ri], fill="#FFFFFF")
    v = u * vs
    clara = tuple(int(c + (255 - c) * 0.6) for c in _rgb(col))
    if v % 1 > 0.004:      # sector ya recorrido
        d.pieslice([cx - ri, cy - ri, cx + ri, cy + ri], -90, -90 + 360 * (v % 1), fill=clara)
    for k in range(60):
        a = 2 * math.pi * k / 60
        g = k % 5 == 0
        r0, r1 = ri - (30 if g else 16), ri - 5
        d.line([(cx + math.sin(a) * r0, cy - math.cos(a) * r0), (cx + math.sin(a) * r1, cy - math.cos(a) * r1)], fill="#111111", width=9 if g else 4)
    if vs > 0.8:           # va tan rápido que deja estela
        for q in range(4, 0, -1):
            tono = tuple(int(c + (255 - c) * (0.25 + 0.15 * q)) for c in _rgb(col))
            _aguja(d, cx, cy, v - q * 0.035, ri - 34, 14, tono)
    _aguja(d, cx, cy, v, ri - 30, 16, "#111111", cola=36)
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=col, outline="#111111", width=6)
    s = u * ritmo
    _pl = f"{int(s) // 60:02d}:{int(s) % 60:02d}.{int(s * 100) % 100:02d}"
    d.rounded_rectangle([cx - 190, cy + 172, cx + 190, cy + 292], radius=30, fill="#111111", outline="#FFFFFF", width=8)
    for k, ch in enumerate(_pl):           # cada cifra en su sitio, para que no tiemble
        d.text((cx - 148 + k * 42.5, cy + 236), ch, font=_fuente(74), fill=it.get("color_cifras", "#7CFF6B"), anchor="mm")
    if it.get("etiqueta"):
        _texto(d, (cx + 168, cy - 178), str(it["etiqueta"]), 84, relleno="#FFFFFF", borde=11)
    return im


def _hora(h: str) -> float:
    a, b = str(h).split(":")
    return int(a) + int(b) / 60


def cuadro_reloj(it: dict, hora: float):
    import math
    from PIL import Image, ImageDraw
    W, H, cx, cy, R = 460, 590, 230, 230, 205
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    dia = max(0.0, min(1.0, (hora % 24 - 6) / 1.5, (20.5 - hora % 24) / 1.5))     # 1 = de día, 0 = de noche
    mez = lambda n, m: tuple(int(a * (1 - dia) + b * dia) for a, b in zip(n, m))
    cara, tinta = mez((38, 24, 84), (255, 250, 230)), mez((255, 255, 255), (30, 20, 50))
    d.ellipse([cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12], fill="#000000")
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=it.get("color", "#8E44FF"))
    r = R - 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=cara, outline="#000000", width=6)
    # sol o luna dentro de la esfera
    sx, sy, sr = cx, cy + 78, 26
    if dia > 0.5:
        for k in range(8):
            a = math.pi * k / 4
            d.line([(sx + math.cos(a) * 32, sy + math.sin(a) * 32), (sx + math.cos(a) * 44, sy + math.sin(a) * 44)], fill="#FFB300", width=8)
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill="#FFC928", outline="#E08A00", width=4)
    else:
        d.ellipse([sx - sr - 4, sy - sr - 4, sx + sr + 4, sy + sr + 4], fill="#FFF3B0")
        d.ellipse([sx - sr + 12, sy - sr - 10, sx + sr + 18, sy + sr - 2], fill=cara)
    for k in range(12):
        a = 2 * math.pi * k / 12
        r0 = r - (34 if k % 3 == 0 else 20)
        d.line([(cx + math.sin(a) * r0, cy - math.cos(a) * r0), (cx + math.sin(a) * (r - 8), cy - math.cos(a) * (r - 8))], fill=tinta, width=12 if k % 3 == 0 else 6)
    _aguja(d, cx, cy, (hora % 12) / 12, r * 0.52, 20, tinta, cola=20)
    _aguja(d, cx, cy, hora % 1, r * 0.78, 12, "#FF3B5C", cola=28)
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=tinta)
    if not it.get("sin_hora"):
        m = int(round(hora * 60)) % 1440
        d.rounded_rectangle([cx - 165, cy + R - 8, cx + 165, cy + R + 124], radius=34, fill="#111111", outline="#FFFFFF", width=8)
        d.text((cx, cy + R + 64), f"{m // 60}:{m % 60:02d}", font=_fuente(104), fill="#FFFFFF", anchor="mm")
    return im


def cuadro_boton(it: dict, u: float):
    from PIL import Image, ImageDraw
    hundido, onda = 0.0, None
    for t in it.get("pulsa", [0.5, 2.4]):
        x = u - float(t)
        if 0 <= x < 0.36:     # baja en 0,08 s, se queda y sube
            hundido = max(hundido, x / 0.08 if x < 0.08 else (1.0 if x < 0.2 else 1 - (x - 0.2) / 0.16))
        if 0.06 <= x < 0.5:
            onda = (x - 0.06) / 0.44
    b = _dibujar_boton(str(it["letra"]), it.get("color", "#FFD23F"), max(0.0, min(1.0, hundido)), 300)
    im = Image.new("RGBA", (b.width + 160, b.height + 160), (0, 0, 0, 0))
    if onda is not None:      # onda que sale del botón al pulsarlo
        g = int(78 * onda)
        ImageDraw.Draw(im).rounded_rectangle([80 - g, 80 - g, im.width - 80 + g, im.height - 80 + g], radius=80 + g, outline=(255, 255, 255, int(255 * (1 - onda))), width=14)
    im.alpha_composite(b, (80, 80))
    return im


def _hora_en(it: dict, t: float, por_nombre: dict, d_intro: float, total: float) -> float:
    """Hora del reloj en el segundo t del vídeo: va de clave en clave ([escena, desfase, 'h:mm']) con arranque y frenada suaves."""
    ks = []
    for esc, desf, h in it["claves"]:
        v = _ventana(esc, por_nombre, d_intro, total)
        if v:
            ks.append((v[0] + float(desf), _hora(h)))
    ks.sort()
    if t <= ks[0][0]:
        return ks[0][1]
    for (a, ha), (b, hb) in zip(ks, ks[1:]):
        if t < b:
            x = (t - a) / max(b - a, 1e-6)
            return ha + (hb - ha) * (x * x * (3 - 2 * x))
    return ks[-1][1]


def animar(capas_: list[dict], plan: dict, tiempos: list[dict], aj: dict, carpeta: Path, fps: int) -> None:
    """Dibuja los fotogramas de los gráficos animados, ya con su hora real, y apunta la secuencia en la capa."""
    d_intro = float(aj["intro"]["duracion_s"])
    por_nombre = {e["nombre"]: (e, t) for e, t in zip(plan["escenas"], tiempos)}
    total = tiempos[-1]["t0"] + tiempos[-1]["dur"]
    for c in capas_:
        if c.get("tipo") != "grafico" or c["gen"] not in ANIMADOS:
            continue
        it = aj["graficos"]["items"][c["item"]]
        d = carpeta / f"anim-{c['item']:02d}"
        d.mkdir(parents=True, exist_ok=True)
        for viejo in d.glob("*.png"):
            viejo.unlink()
        for n in range(int((c["t_off"] - c["t_on"] + 0.2) * fps) + 1):
            u = n / fps
            if c["gen"] == "cronometro":
                im = cuadro_cronometro(it, u)
            elif c["gen"] == "reloj":
                im = cuadro_reloj(it, _hora_en(it, c["t_on"] + u, por_nombre, d_intro, total))
            else:
                im = cuadro_boton(it, u)
            im.save(d / f"{n:05d}.png", compress_level=1)
        c["secuencia"] = str(d / "%05d.png")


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
        elif g == "texto":
            nuevas[nombre] = texto(it, destino)
        elif g == "opcion":
            nuevas[nombre] = opcion(it, r, destino)
        elif g == "flecha":
            nuevas[nombre] = flecha(it, destino)
        elif g == "chat":
            nuevas[nombre] = chat(it, r, destino)
        elif g == "burbuja":
            nuevas[nombre] = burbuja(it, destino)
        elif g == "cronometro":
            nuevas[nombre] = _guardar(cuadro_cronometro(it, 0.0), destino)
        elif g == "reloj":
            nuevas[nombre] = _guardar(cuadro_reloj(it, _hora(it["claves"][0][2])), destino)
        elif g == "boton":
            nuevas[nombre] = _guardar(cuadro_boton(it, 0.0), destino)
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
                    "salida": bool(it.get("salida", True)), "escena": it.get("escena", "INTRO"), "gen": it["gen"], "item": k, **{q: it[q] for q in ("encima", "oscila", "mudo") if it.get(q)},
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
    if c.get("oscila"):
        c = {**c, "x": f"{c['x']}+{c['oscila']}*sin(2*PI*{u}*1.6)"}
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
    brillo = []
    for b in ev.get("brillo") or []:
        for nombre in b.get("escenas", []):
            v = _ventana(nombre, por_nombre, d_intro, total)
            if v:
                brillo.append({"desde": round(v[0] + 0.25, 3), "hasta": round(v[1] + 0.1, 3), "escena": nombre, "brillo": float(b.get("brillo", 0.05)),
                               "contraste": float(b.get("contraste", 1.05)), "saturacion": float(b.get("saturacion", 1.15)), "gamma": float(b.get("gamma", 1.2))})
    if brillo:
        out["brillo"] = brillo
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

    for b in ef.get("brillo", []):
        paso(f"eq=brightness={b['brillo']}:contrast={b['contraste']}:saturation={b['saturacion']}:gamma={b['gamma']}:enable='between(t,{b['desde']},{b['hasta']})'")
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
