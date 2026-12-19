"""Montaje COMPLETO de "Probando las peores copias de PvZ".

La duración la marca la voz (trabajo/voz.wav). Cada cosa se coloca en el inicio real de su
palabra (trabajo/narracion_tiempos.json). Uso:
    python scripts/montaje.py                 # render completo -> render/peores_copias_pvz.mp4
    python scripts/montaje.py --desde 90 --hasta 150 --salida render/trozo.mp4   # un trozo para revisar
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import motor as M  # noqa: E402
from fuentes import ruta  # noqa: E402

BASE = M.BASE
W, H = M.W, M.H
NAR = json.loads((BASE / "trabajo" / "narracion_tiempos.json").read_text())
T_TOTAL = NAR["voz_final"]["duracion"]
GIR = BASE / "clips" / "girasol"
PVZ = BASE / "media" / "gameplay_pvz_normal"
SFX = BASE / "clips" / "sfx"
SFX2 = BASE / "media" / "shorts_efectos-sonido"
DAVE = BASE / "media" / "shorts_dave"
MUS = BASE / "media" / "musica"
FONDOS = sorted((BASE / "media" / "fondos").glob("*"))
CARPETA = BASE / "media" / "gameplays" / "carpeta_4_juegos.jpg"

AMARILLO, ROJO, VERDE, BLANCO = (255, 225, 53), (235, 35, 35), (60, 200, 80), (255, 255, 255)

# encuadres 16:9 (o la franja del juego) de cada grabación: w:h:x:y en píxeles de la fuente
ENCUADRE = {"2538": "1671:940:330:110", "2539": "1690:950:560:110", "2545": "1618:910:500:120",
            "2541": "1080:488:0:956", "2542": "2400:1080:0:0", "2546": "2400:1080:0:0"}
# iconos en la foto de la carpeta (1536x1024)
ICONOS = {"sandbox_arriba": (524, 250, 690, 416), "sandbox_lado": (850, 250, 1024, 416),
          "juntar": (512, 544, 680, 714), "angry": (860, 544, 1030, 714)}


AVISOS = []

# ============================================================ utilidades de tiempo
def palabra(w, despues=0.0, n=1):
    """Inicio de la n-ésima palabra que empieza por `w` a partir del segundo `despues`."""
    k = 0
    for c in NAR["clausulas"]:
        for p in c["palabras"]:
            if p["ini"] >= despues - 0.8 and re.sub(r"[^\wáéíóúñ]", "", p["w"].lower()).startswith(w.lower()):
                k += 1
                if k == n:
                    if n == 1 and p["ini"] - despues > 2.0 and despues > 0:
                        AVISOS.append(f"palabra '{w}' pedida ~{despues} hallada en {p['ini']:.2f}")
                    return p["ini"]
    raise KeyError(f"no encuentro '{w}' después de {despues}")


def frase(texto, despues=0.0):
    """(ini, fin) de la cláusula que contiene `texto`."""
    for c in NAR["clausulas"]:
        if c["ini"] >= despues - 0.05 and texto.lower() in c["texto"].lower():
            return c["ini"], c["fin"]
    raise KeyError(texto)


# ============================================================ fuentes de imagen extra
class Marcas:
    """Dibuja recuadros (coordenadas del fotograma de la fuente) que aparecen con un pequeño pop."""

    def __init__(self, fuente, marcas):
        self.f, self.marcas = fuente, marcas   # (lt0, lt1, (x0,y0,x1,y1), color, texto)

    def __call__(self, lt):
        im = self.f(lt)
        act = [m for m in self.marcas if m[0] <= lt < m[1]]
        if not act:
            return im
        im = im.convert("RGBA").copy()
        d = ImageDraw.Draw(im)
        for lt0, lt1, (x0, y0, x1, y1), col, txt in act:
            k = min(1, (lt - lt0) / 0.18)
            g = 1 + 0.25 * (1 - M.ease_out(k))
            cx, cy, w2, h2 = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 * g, (y1 - y0) / 2 * g
            grosor = max(6, int(min(im.size) / 90))
            d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=14, outline=(0, 0, 0, 255),
                                width=grosor + 6)
            d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=14, outline=(*col, 255), width=grosor)
            if txt:
                f = M.fuente(max(28, int(min(im.size) / 16)))
                tw = d.textlength(txt, font=f) / 2 + 12
                m = im.size[0] * 0.07
                tx = min(max(cx, tw + m), im.size[0] - tw - m)
                ty = cy - h2 - 8 if cy - h2 - 8 > f.size + 10 else cy + h2 + 8 + f.size
                d.text((tx, ty), txt, font=f, fill=(*col, 255), anchor="md", stroke_width=6,
                       stroke_fill=(0, 0, 0, 255))
        return im

    def cerrar(self):
        self.f.cerrar()


class Borde:
    def __init__(self, fuente, grosor=10, color=BLANCO):
        self.f, self.g, self.c = fuente, grosor, color

    def __call__(self, lt):
        im = self.f(lt).convert("RGBA")
        out = Image.new("RGBA", (im.width + 2 * self.g, im.height + 2 * self.g), (*self.c, 255))
        out.paste(im, (self.g, self.g))
        return out

    def cerrar(self):
        self.f.cerrar()


class Emborronar:
    def __init__(self, img, t_ini, t_fin, radio=22):
        self.a = img
        self.b = img.filter(ImageFilter.GaussianBlur(radio))
        self.t_ini, self.t_fin = t_ini, t_fin

    def __call__(self, lt):
        x = min(max((lt - self.t_ini) / (self.t_fin - self.t_ini), 0), 1)
        return Image.blend(self.a, self.b, x) if 0 < x < 1 else (self.b if x >= 1 else self.a)

    def cerrar(self):
        pass


class FotoCarpeta:
    """La foto de la carpeta a 1080 de alto con recuadros numerados que van apareciendo."""

    def __init__(self, recuadros=(), titulo=None):
        im = Image.open(CARPETA).convert("RGBA")
        self.k = 1080 / im.height
        self.img = im.resize((round(im.width * self.k), 1080), Image.LANCZOS)
        self.rec = recuadros      # [(lt0, clave, texto, color)]
        self.titulo = titulo      # (lt0, color) recuadro sobre "PvZ"

    def __call__(self, lt):
        act = [r for r in self.rec if r[0] <= lt]
        if not act and not (self.titulo and self.titulo[0] <= lt):
            return self.img
        im = self.img.copy()
        d = ImageDraw.Draw(im)
        k = self.k
        if self.titulo and self.titulo[0] <= lt:
            d.rounded_rectangle((690 * k, 50 * k, 850 * k, 140 * k), radius=16, outline=(*self.titulo[1], 255), width=9)
        for lt0, clave, txt, col in act:
            x0, y0, x1, y1 = [v * k for v in ICONOS[clave]]
            y1 += 70 * k      # incluye el nombre
            p = M.ease_out((lt - lt0) / 0.2)
            g = (1 - p) * 30
            d.rounded_rectangle((x0 - 40 - g, y0 - 22 - g, x1 + 40 + g, y1 + 10 + g), radius=22,
                                outline=(0, 0, 0, 255), width=16)
            d.rounded_rectangle((x0 - 40 - g, y0 - 22 - g, x1 + 40 + g, y1 + 10 + g), radius=22,
                                outline=(*col, 255), width=10)
            if txt:
                d.text((x0 - 58 - g, (y0 + y1) / 2), txt, font=M.fuente(72), fill=(*col, 255), anchor="rm",
                       stroke_width=7, stroke_fill=(0, 0, 0, 255))
        return im

    def cerrar(self):
        pass


def icono(clave, alto=360):
    im = Image.open(CARPETA).convert("RGBA").crop(ICONOS[clave])
    return M.Fija(im.resize((round(im.width * alto / im.height), alto), Image.LANCZOS))


_fondos_cache = {}
_ultimo_fondo = [-1]


def fondo():
    """Siguiente foto de fondo (nunca la misma dos veces seguidas), a 16:9 sin deformar."""
    i = (_ultimo_fondo[0] + 1) % len(FONDOS)
    _ultimo_fondo[0] = i
    if i not in _fondos_cache:
        im = Image.open(FONDOS[i]).convert("RGB")
        k = max(W / im.width, H / im.height) * 1.06
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        x0, y0 = (im.width - W) // 2, (im.height - H) // 2
        im = im.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(2.2))
        # oscurece un poco para que los textos y el girasol destaquen
        im = Image.blend(im, Image.new("RGB", im.size, (0, 0, 0)), 0.18)
        _fondos_cache[i] = M.Fija(im.convert("RGBA"))
    return _fondos_cache[i]


def girasol_img(cod, alto=1250):
    return M.imagen(next(GIR.glob(f"{cod}_*.png")), alto=alto)


def mapea(alias, fx, fy):
    """Fracción (fx, fy) del encuadre -> píxel del fotograma 1920x1080 cuando se ajusta 'cubrir'."""
    cw, ch, _, _ = [int(v) for v in ENCUADRE[alias].split(":")]
    k = max(W / cw, H / ch)
    return fx * cw * k - (cw * k - W) / 2, fy * ch * k - (ch * k - H) / 2


def rect(alias, fx0, fy0, fx1, fy1):
    x0, y0 = mapea(alias, fx0, fy0)
    x1, y1 = mapea(alias, fx1, fy1)
    return (x0, y0, x1, y1)


# ============================================================ el montaje
class Plan:
    def __init__(self):
        self.C, self.S, self.musica, self.subs_y = [], [], [], []
        self.memes = []
        self.pvz_real = 0.0

    # --- capas
    def capa(self, t0, t1, fuente, anim=None, z=0, nombre=""):
        if t1 - t0 > 0.01:
            self.C.append(M.Capa(t0, t1, fuente, anim, z=z, nombre=nombre))

    def sfx(self, t, arch, lufs=-20, ini=0, dur=None):
        p = arch if isinstance(arch, Path) else (SFX / f"{arch}.wav" if arch.startswith("sfx_") else SFX2 / arch)
        if not p.exists():
            raise FileNotFoundError(p)
        self.S.append((t, p, lufs, ini, dur))

    def video(self, alias, t0, t1, src0, vel=1.0, anim=None, z=0, marcas=None, crop=None, tmap=None,
              ajuste="cubrir", tam=(W, H), audio=None, filtro=None):
        """Gameplay de una copia en pantalla completa. vel = velocidad (8 = x8)."""
        crop = crop or ENCUADRE.get(alias)
        tm = tmap or (lambda lt: src0 + lt * vel)
        src1 = tm(t1 - t0)
        path = ruta(alias) if alias[:2].isdigit() and len(alias) == 4 else Path(alias)
        f = M.Video(path, min(src0, src1), max(src0, src1) + 0.1, tam, crop=crop, tmap=tm, ajuste=ajuste,
                    filtro=filtro)
        if marcas:
            f = Marcas(f, marcas)
        self.capa(t0, t1, f, anim or M.zoom(1.0, 1.04), z=z, nombre=alias)
        if audio is not None and vel == 1.0 and tmap is None:
            self.musica.append((t0, t1, path, src0, audio, 0.15, 0.25))
        if alias.startswith(str(PVZ)):
            self.pvz_real += t1 - t0
        return f

    def x8(self, t0, t1, texto="x8"):
        self.capa(t0, t1, M.rotulo(f">> {texto}", 96, relleno=AMARILLO, fondo=(0, 0, 0, 170), grosor=6),
                  M.golpe(M.pop(W - 230, 110), 0.0, 0.0), z=60)
        self.sfx(t0, "sfx_54_rebobinar", -26, 0, 0.8)

    def texto(self, t0, t1, txt, cx=W / 2, cy=H / 2, tam=110, color=BLANCO, rot=0, fondo_c=None, z=55,
              sonido=None, anim=None):
        self.capa(t0, t1, M.rotulo(txt, tam, relleno=color, grosor=max(6, tam // 11), rot=rot, fondo=fondo_c),
                  anim or M.pop(cx, cy), z=z)
        if sonido:
            self.sfx(t0, *sonido) if isinstance(sonido, tuple) else self.sfx(t0, sonido, -20)

    def sello(self, t0, t1, txt, cx=W / 2, cy=H / 2 - 40, tam=220, color=ROJO, rot=-10, sonido="sfx_52_golpe"):
        self.capa(t0, t1, M.rotulo(txt, tam, relleno=color, grosor=14, rot=rot),
                  M.temblor(M.pop(cx, cy, 1.0, entra=0.16), 0.1, 0.3, 14), z=58)
        if sonido:
            self.sfx(t0, sonido, -18)

    def meme(self, mid, t0, t1=None, cx=W / 2, cy=H / 2, ancho=None, alto=None, lufs=-21, sonido=True, z=35,
             anim=None, ini=0.0):
        f, k = M.meme(mid, alto=alto, ancho=ancho or (900 if not (alto) else None), ini=ini)
        d = k["duracion"] - ini
        t1 = t1 if t1 is not None else t0 + d
        self.capa(t0, t1, f, anim or M.pop(cx, cy), z=z, nombre=mid)
        if sonido and k.get("tiene_audio"):
            self.sfx(t0, BASE / k["archivo"], lufs, ini, min(d, t1 - t0))
        self.memes.append(mid)

    def girasol(self, cod, t0, t1, lado="der", alto=1250, entra=True, sale=False, z=20, sonido=True):
        x = {"der": 1500, "izq": 420, "centro": W / 2}[lado]
        fuera = {"der": W + 450, "izq": -450, "centro": W / 2}[lado]
        y = 540 + alto * 0.5 - 520 + 40
        if lado == "centro":
            anim = M.desliza((x, H + alto / 2), (x, y), hacia=(x, H + alto / 2) if sale else None)
        else:
            anim = M.desliza((fuera, y), (x, y), hacia=(fuera, y) if sale else None) if entra else M.quieto(x, y)
        self.capa(t0, t1, girasol_img(cod, alto), anim, z=z, nombre="girasol_" + cod)
        if sonido and entra:
            self.sfx(t0, "whoosh.mp3", -25)

    def fondo(self, t0, t1, z=0):
        self.capa(t0, t1, fondo(), M.zoom(1.0, 1.05), z=z, nombre="fondo")

    def telefono(self, alias, t0, t1, src0, vel=1.0, crop=None, anim=None, marcas=None, tmap=None, cx=W / 2,
                 audio=None):
        """Grabación vertical: el móvil en el centro y la misma imagen desenfocada de fondo."""
        tm = tmap or (lambda lt: src0 + lt * vel)
        src1 = tm(t1 - t0)
        p = ruta(alias)
        a, b = min(src0, src1), max(src0, src1) + 0.1
        if crop is None:      # vertical a pantalla completa (1080x2400)
            tam = (486, 1080)
        else:
            cw, ch = [int(v) for v in crop.split(":")[:2]]
            tam = (round(cw * 1080 / ch) // 2 * 2, 1080)
        fondo_v = M.Video(p, a, b, (W, H), crop=crop, tmap=tm, filtro="boxblur=40:4,eq=brightness=-0.18")
        self.capa(t0, t1, fondo_v, M.quieto(), z=0, nombre=alias)
        f = M.Video(p, a, b, tam, crop=crop, tmap=tm, ajuste="estirar")
        if marcas:
            f = Marcas(f, marcas)
        self.capa(t0, t1, Borde(f, 6, (20, 20, 20)), anim or M.quieto(cx, H / 2), z=2, nombre=alias)
        if audio is not None and vel == 1.0 and tmap is None:
            self.musica.append((t0, t1, p, src0, audio, 0.15, 0.25))
        return tam

    def flash(self, t, color=BLANCO, dur=0.18, z=45):
        self.capa(t, t + dur, M.color(color), M.fundido(M.quieto(), sale=dur), z=z)

    def titulo_copia(self, t0, t1, n, nombre, clave):
        """Tarjeta de presentación de cada copia: icono + 'COPIA n' + nombre."""
        self.fondo(t0, t1)
        self.capa(t0, t1, M.color((0, 0, 0)), M.quieto(a=0.35), z=1)
        self.capa(t0, t1, icono(clave, 420), M.golpe(M.pop(560, 520, 1.0, entra=0.3), 0.0, 0.0), z=30)
        self.texto(t0 + 0.15, t1, f"COPIA {n}", 1270, 380, 120, AMARILLO)
        self.texto(t0 + 0.35, t1, nombre, 1270, 560, 96, BLANCO)
        self.flash(t0)
        self.sfx(t0, "transition.mp3", -20)
        self.sfx(t0 + 0.15, "sfx_68_bong", -21)

    def subtitulos_arriba(self, t0, t1, y=130):
        self.subs_y.append((t0, t1, y))


# ============================================================ secciones
def intro(P):
    """0 - 77 s (igual que la prueba aprobada, con fondos reales y subtítulo movido en la carpeta)."""
    C = P
    # 0. ALERTA
    C.capa(0, 1.66, M.color((0, 0, 0)))
    C.texto(0.05, 1.66, "¡ALERTA!", W / 2, 420, 170, ROJO)
    C.texto(0.55, 1.66, "VIDEOJUEGOS PELIGROSOS", W / 2, 640, 96)
    C.sfx(0.0, "sfx_05_sonido_alerta", -19, 0, 1.6)
    # 1. bomba 2545
    t0, t_exp = 1.66, 5.66

    def tmap_bomba(lt):
        t = t0 + lt
        if t < t_exp:
            return 3.0 + lt
        if t < t_exp + 0.55:
            return 7.0
        return min(7.0 + (t - t_exp - 0.55), 8.4)
    F, s1 = (1460, 849), 1.35
    anim = M.zoom(1.0, s1, W / 2, H / 2, F[0] - (F[0] - W / 2) * s1, F[1] - (F[1] - H / 2) * s1)
    anim = M.temblor(M.golpe(anim, t_exp - t0, 0.12, 0.3), t_exp - t0, 0.45, 22)
    C.video("2545", t0, 9.59, 3.0, tmap=tmap_bomba, anim=anim)
    C.flash(t_exp, dur=0.12)
    C.sfx(t_exp, "vine-boom.mp3", -15)
    C.capa(7.13, 9.59, M.color((0, 0, 0)), M.fundido(M.quieto(a=0.35), entra=0.3), z=5)
    # 2. girasol enfadado
    t_suelo = palabra("suelo", 7.1)
    g = M.desliza((W + 400, 1240), (1420, 1110), t=0.35)
    C.capa(7.13, 9.59, girasol_img("1580"), M.temblor(g, t_suelo - 7.13, 0.4, 26), z=20)
    C.sfx(7.13, "whoosh.mp3", -24)
    C.sfx(t_suelo, "thud.mp3", -17)
    # 3. PvZ de verdad
    C.video(str(PVZ / "Gameplay Nivel Día 2.mp4"), 9.59, 12.15, 60.0, crop=None,
            anim=M.fundido(M.zoom(1.0, 1.08), entra=0.15))
    C.texto(9.75, 12.15, "EL ORIGINAL", W / 2, 110, 90, fondo_c=(30, 150, 50, 235))
    C.capa(10.0, 12.15, girasol_img("8535", 1150), M.desliza((W + 400, 1180), (1560, 1080)), z=20)
    C.sfx(9.75, "sfx_29_ding", -21)
    # 4. 2539: NO / copias dentro de copias
    C.video("2539", 12.15, 18.14, 160.0, anim=M.zoom(1.0, 1.06))
    t_no = palabra("NO", 12.1)
    C.sello(t_no, 14.9, "NO", tam=260, rot=-12, sonido=None)
    C.sfx(t_no, "sfx_23_incorrecto", -18)
    t_c1 = palabra("copia", 14.9)
    C.texto(t_c1, 18.14, "COPIA", 400, 190, 150, AMARILLO, rot=8, sonido=("sfx_51_pop", -20))
    tc = t_c1
    for k in range(3):
        tc = palabra("copia", tc + 0.3)
        s = 0.62 ** (k + 1)
        v = M.Video(ruta("2539"), 160.0 + (tc - 12.15), 160.0 + (tc - 12.15) + 7, (W, H), crop=ENCUADRE["2539"])
        C.capa(tc, 18.14, Borde(v, 14), M.pop(W / 2 + 60 * (k + 1), H / 2 + 30 * (k + 1), s, entra=0.2), z=10 + k)
        C.sfx(tc, "sfx_51_pop", -20 + k)
    # 5. foto borrosa del original (solo hasta "dijo:")
    out = BASE / "trabajo" / "prueba60_pvz.png"
    if not out.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "213", "-i", str(PVZ / "Nivel.1-4Dia.mp4"),
                        "-frames:v", "1", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
                        str(out)], check=True)
    foto = Image.open(out).convert("RGBA")
    t_borr = palabra("foto", 18.1)
    C.capa(18.14, 22.43, Emborronar(foto, t_borr - 18.14, t_borr - 18.14 + 0.9), M.zoom(1.0, 1.1))
    C.pvz_real += 22.43 - 18.14
    C.capa(18.4, 22.43, girasol_img("8533", 1200), M.desliza((-400, 1200), (420, 1100), hacia=(-500, 1100)), z=20)
    C.sfx(18.4, "whoosh.mp3", -24)
    # 6. "Esto lo hago yo en cinco minutos" sobre foto de fondo
    C.fondo(22.43, 24.52)
    C.meme("8495_141", 22.43, 24.52, W / 2, H / 2 - 40, ancho=1300, lufs=-20)
    C.texto(palabra("cinco", 22.4), 24.52, "EN 5 MINUTOS", W / 2, 140, 110, AMARILLO)
    # 7. Hola, soy ZonGirasol (girasol a la izquierda, texto a la derecha)
    C.fondo(24.52, 27.72)
    C.capa(24.52, 27.72, girasol_img("8532", 1300), M.desliza((-500, 1250), (620, 1160)), z=20)
    C.capa(24.9, 27.72, M.rotulo("ZonGirasol", 150, relleno=AMARILLO, grosor=12), M.desliza((W + 700, 430), (1320, 430)),
           z=50)
    t_vida = palabra("jugarme", 24.5)
    C.texto(t_vida, 27.72, "me juego la vida", 1320, 600, 70)
    C.sfx(24.52, "whoosh.mp3", -22)
    C.sfx(t_vida, "sfx_33_drama", -22)
    # 8. mosaico de las 4 copias
    C.capa(27.72, 34.77, M.color((15, 15, 15)))
    celdas = [("2541", 116.0, "1080:488:0:956", "cubrir"), ("2544", 98.0, "472:1080:664:0", "contener"),
              ("2538", 26.0, ENCUADRE["2538"], "cubrir"), ("2539", 30.0, ENCUADRE["2539"], "cubrir")]
    pos = [(W / 4 + 10, H / 4 + 10), (3 * W / 4 - 10, H / 4 + 10), (W / 4 + 10, 3 * H / 4 - 10),
           (3 * W / 4 - 10, 3 * H / 4 - 10)]
    for k, ((al, ini, cr, aj), p) in enumerate(zip(celdas, pos)):
        tk = 27.85 + 0.55 * k
        v = M.Video(ruta(al), ini, ini + 8, (920, 518), crop=cr, ajuste=aj)
        C.capa(tk, 34.77, Borde(v, 6), M.pop(*p, 1.0, entra=0.22), z=5 + k, nombre=al)
        C.sfx(tk, "sfx_51_pop", -22)
    t_inst = palabra("instalarlas", 31)
    C.capa(t_inst, 34.77, girasol_img("8535", 1250), M.desliza((W / 2, H + 700), (W / 2, 1150)), z=20)
    C.sfx(t_inst, "whoosh.mp3", -22)
    # 9. Y casi me arrepiento
    C.fondo(34.77, 36.21)
    C.capa(34.77, 36.21, girasol_img("1576", 1300), M.golpe(M.quieto(W / 2, 1150), 0.15, 0.15, 0.35), z=20)
    C.sfx(34.80, "sfx_33_drama", -17)
    # 10. susto de mi vida
    C.capa(36.21, 39.86, M.color((10, 10, 10)))
    t_susto = palabra("susto", 36.2)
    C.meme("8495_m04274", 36.21, t_susto, ancho=1500, anim=M.zoom(1.0, 1.12), lufs=-22)
    C.meme("8495_083", t_susto, 39.86, ancho=1500, anim=M.golpe(M.quieto(W / 2, H / 2), 0.0, 0.1, 0.3), lufs=-19)
    C.sfx(36.3, "sfx_42_latidos", -19, 0, 3.5)
    # 11. icono de Angry Plants (foto de la carpeta), clic. Subtítulos arriba para no tapar los nombres
    carp = M.imagen(CARPETA, ancho=W)
    Fi = (947 * W / 1536, 627 * W / 1536)
    s1 = 2.6
    C.capa(39.86, 41.38, carp, M.zoom(1.0, s1, W / 2, H / 2, W / 2 - (Fi[0] - W / 2) * s1,
                                     H / 2 - (Fi[1] - carp.img.height / 2) * s1))
    # subtítulos en el hueco oscuro entre las dos filas de iconos, siguiendo el zoom
    zc = M.zoom(1.0, s1, W / 2, H / 2, W / 2 - (Fi[0] - W / 2) * s1, H / 2 - (Fi[1] - carp.img.height / 2) * s1)
    hueco = -10.0     # centro del hueco entre filas respecto al centro de la foto (medido en fotogramas)

    def y_hueco(t, zc=zc, hueco=hueco):
        cx, cy, sc, _ = zc(min(max(t - 39.86, 0), 1.52), 1.52)
        return cy + hueco * sc
    C.subs_y.append((39.86, 41.38, y_hueco))
    C.sfx(40.75, "sfx_46_click", -18)
    # 12. pantalla blanca en cámara lenta (sin música)
    tb = 41.38
    blanca = M.Video(ruta("2541"), 3.6, 6.95, (W, 868), crop="1080:488:0:956", ajuste="estirar",
                     tmap=lambda lt: 3.6 + lt * 0.27)
    Fb = (1680, 540 - 434 + 6)
    t_barra = palabra("barrita", 44)

    def anim_blanca(lt, d):
        t = tb + lt
        x = M.ease_in_out((t - t_barra + 0.3) / 2.2)
        s = 1.0 + 1.1 * x
        if t > 49.6:
            y = M.ease_in_out((t - 49.6) / 0.8)
            s = s + (1.0 - s) * y
        return Fb[0] - (Fb[0] - W / 2) * s, Fb[1] - (Fb[1] - H / 2) * s, s, 1.0
    C.capa(tb, 60.81, blanca, anim_blanca, nombre="2541")
    C.flash(tb, dur=0.25)
    C.sfx(tb, "sfx_64_suspenso", -22)
    C.sfx(42.9, "sfx_42_latidos", -24, 0, 6.0)
    t_sin = palabra("Sin", 46)
    C.sfx(t_sin + 0.2, "sfx_26_grillos", -22, 0, 2.8)
    C.capa(t_sin, 49.6, M.rotulo("SIN MÚSICA - SIN SONIDO - SIN NADA", 72, relleno=(40, 40, 40), borde=BLANCO,
                                 grosor=6), M.pop(W / 2, 830), z=50)
    C.capa(49.68, 53.7, girasol_img("8533", 1150), M.desliza((W + 400, 1180), (1560, 1080), hacia=(W + 500, 1080)),
           z=20)
    t_fant = palabra("fantasma", 51)
    C.meme("8495_139", t_fant - 0.1, t_fant + 1.1, 760, H / 2, ancho=1100, lufs=-18)
    # 13. Ya está: errores de Windows, trollface
    t_ya = palabra("Ya", 54.9)
    C.meme("8490_m00000", t_ya, t_ya + 4.25, ancho=W + 40, anim=M.quieto(W / 2, H / 2), lufs=-20, z=30)
    C.sfx(t_ya, "windows-xp-critical-error.mp3", -18)
    t_ruso = palabra("ruso", 56)
    C.meme("8495_038", t_ruso - 0.15, t_ruso + 1.75, 1450, 470, ancho=900, z=36, sonido=False)
    C.sfx(t_ruso - 0.15, "sfx_47_risa_india_mutahar", -21, 0, 1.8)
    t_mejor = palabra("mejor", 58)
    C.capa(t_mejor, 60.81, girasol_img("8534", 1250), M.desliza((-500, 1200), (480, 1120)), z=40)
    C.sfx(t_mejor, "whoosh.mp3", -22)

    # ---- resto de la intro (60,8 - 77,3)
    t = palabra("Pero", 60.5)                       # "Pero no."
    C.capa(60.81, 61.63, M.color((0, 0, 0)))
    C.sfx(60.81, "sfx_55_scratch_2", -18)
    C.texto(60.85, 61.63, "PERO NO", W / 2, H / 2, 160, AMARILLO)
    a, b = frase("Resulta que el juego")             # cargaba lentísimo: GameMonetize Loading a cámara lenta
    C.video("2541", 61.63, 64.58, 11.5, vel=0.6, anim=M.zoom(1.0, 1.15))
    C.texto(palabra("lentísimo", 62), 64.58, "CARGABA LENTÍSIMO", W / 2, 140, 100, AMARILLO)
    C.sfx(62.0, "sfx_26_grillos", -26, 0, 2.0)
    # "Era una copia malísima, sí, pero mi corazón ya no volvió a ser el mismo."
    C.fondo(64.58, 68.69)
    C.girasol("1576", 64.58, 68.69, "izq")
    t_cor = palabra("corazón", 65)
    C.sfx(t_cor, "sfx_42_latidos", -21, 0, 3.0)
    C.texto(t_cor, 68.69, "CORAZÓN: ROTO", 1300, 420, 110, ROJO)
    # "Necesito un marcapasos con forma de girasol, XD."
    C.fondo(68.69, 72.03)
    C.girasol("8535", 68.69, 72.03, "izq", entra=False, sonido=False)
    C.meme("8495_047", palabra("marcapasos", 68.6), 72.03, 1330, 470, ancho=760, lufs=-24)
    C.texto(palabra("marcapasos", 68.6), 72.03, "MARCAPASOS", 1330, 820, 100, AMARILLO)
    C.sfx(palabra("XD", 70), "sfx_15_badum_tssss", -20)
    # "Así que hoy vamos a probar las CUATRO PEORES COPIAS..." -> título del vídeo
    C.capa(72.03, 77.31, M.color((12, 12, 12)))
    for k, ((al, ini, cr, aj), p) in enumerate(zip(celdas, pos)):
        v = M.Video(ruta(al), ini + 10, ini + 18, (920, 518), crop=cr, ajuste=aj)
        C.capa(72.03 + 0.12 * k, 77.31, Borde(v, 6), M.pop(*p, 1.0, entra=0.2), z=5 + k, nombre=al)
    C.capa(72.03, 77.31, M.color((0, 0, 0)), M.quieto(a=0.45), z=9)
    t_cua = palabra("CUATRO", 72)
    C.capa(t_cua, 77.31, M.rotulo("PROBANDO LAS\nPEORES COPIAS\nDE PVZ", 130, relleno=AMARILLO, grosor=12),
           M.golpe(M.pop(1180, 470, 1.0, entra=0.25), 0.0, 0.0), z=50)
    C.capa(72.03, 77.31, girasol_img("1579", 1250), M.desliza((-500, 1200), (400, 1120)), z=20)
    C.sfx(t_cua, "sfx_27_ovacion", -22, 0, 3.5)
    C.sfx(t_cua, "vine-boom.mp3", -19)


def carpeta(P):
    """77,3 - 91,9: la foto de la carpeta con zoom lento y recuadros."""
    t0, t1 = 77.31, 91.94
    t_pvz = palabra("PvZ", 78)
    t_4 = palabra("4", 79)
    claves = ["sandbox_arriba", "sandbox_lado", "juntar", "angry"]
    rec = [(t_4 - t0 + 0.25 * k, c, str(k + 1), AMARILLO) for k, c in enumerate(claves)]
    f = FotoCarpeta(rec, titulo=(t_pvz - t0, AMARILLO))
    P.capa(t0, 90.04, f, M.zoom(1.0, 1.15, W / 2 + 120, 497, W / 2 + 120, 570))
    P.girasol("1576", t0, 90.04, "izq", alto=1150)
    for k in range(4):
        P.sfx(t_4 + 0.25 * k, "sfx_51_pop", -21)
    t_mal = palabra("malditas", 82)
    P.texto(t_mal, 84.54, "MALDITAS", 1130, 500, 150, ROJO, rot=-8)
    P.sfx(t_mal, "sfx_33_drama", -21)
    # el móvil las quiere borrar: diálogo dibujado
    t_bor = palabra("borrar", 85)
    P.capa(t_bor - 0.4, 87.72, M.rotulo("¿Eliminar 4 aplicaciones?\n\nCANCELAR        ELIMINAR", 64,
                                        relleno=(30, 30, 30), borde=(255, 255, 255), grosor=2,
                                        fondo=(245, 245, 245, 250), pad=50), M.pop(1180, 520), z=50)
    P.sfx(t_bor - 0.4, "iphone-notificacion.mp3", -20)
    P.texto(palabra("menos", 87.7), 90.04, "MENOS MALO  >>>  MÁS LOCO", 1130, 500, 84, AMARILLO,
            fondo_c=(0, 0, 0, 215))
    # ¡EMPEZAMOS!
    P.fondo(90.04, 91.94)
    P.flash(90.04)
    P.girasol("8535", 90.04, 91.94, "der", sonido=False)
    P.texto(90.04, 91.94, "¡EMPEZAMOS!", 720, 470, 170, AMARILLO)
    P.sfx(90.04, "sfx_11_corneta_de_aire", -20)


def angry(P):
    """91,9 - 231: Angry Plants."""
    P.titulo_copia(91.94, 95.66, 1, "ANGRY PLANTS", "angry")
    t_enf = palabra("enfadadas", 94)
    P.capa(t_enf, 95.66, girasol_img("8534", 900), M.desliza((W + 400, 1000), (1720, 960)), z=40)
    # "Ya el nombre da miedo."
    P.capa(95.66, 97.09, M.color((0, 0, 0)))
    P.meme("8495_149", 95.66, 97.09, ancho=1500, anim=M.zoom(1.0, 1.25), lufs=-22)
    P.sfx(95.7, "sfx_65_suspenso_6", -21, 0, 1.4)
    # plantas quietas
    P.video("2541", 97.09, 102.55, 64.5, anim=M.zoom(1.0, 1.12, W / 2, H / 2, W / 2 + 250, H / 2))
    P.texto(palabra("quietas", 98.7), 102.55, "QUIETAS", 1350, 200, 130, AMARILLO)
    P.meme("8503_220", palabra("mejor", 101), 102.55, 1500, 640, alto=420)
    # la ficha del juego (vertical): zoom a la descripción
    t0 = 102.55
    t_ole = palabra("oleadas", 104)
    dx0, dy0, dx1, dy1 = 0, 1205 / 2400 * 1080, 486, 1290 / 2400 * 1080
    marcas = [(t_ole - t0, 113.01 - t0, (8, dy0, 478, dy1), AMARILLO, "")]
    P.telefono("2541", t0, 113.01, 10.2, vel=0.0, marcas=marcas,
               anim=M.zoom(1.0, 2.3, W / 2, H / 2, W / 2, H / 2 - ((dy0 + dy1) / 2 - 540) * 2.3))
    P.texto(palabra("Oleadas", 107.9), 113.01, "OLEADAS", 400, 300, 130, AMARILLO, rot=-6)
    P.sfx(palabra("Oleadas", 107.9), "sfx_29_ding", -20)
    t_g = palabra("Guardad", 110)
    P.meme("8495_134", t_g, 113.01, 1550, 560, ancho=700, lufs=-24)
    P.sfx(palabra("duele", 111), "sfx_33_drama", -21)
    # el tráiler
    t0 = 113.01
    items = [("girasol", 114.5, (0.08, 0.32, 0.18, 0.5)), ("girasol", 115.1, (0.14, 0.42, 0.25, 0.6)),
             ("guisante", 115.9, (0.12, 0.58, 0.24, 0.8)), ("calabaza", 116.5, (0.22, 0.68, 0.36, 0.9)),
             ("zombi", 117.5, (0.6, 0.12, 0.8, 0.88))]
    marcas = []
    for k, (w, desp, r) in enumerate(items):
        tw = palabra(w, desp)
        marcas.append((tw - t0, 121.9 - t0, rect("2541", *r), [AMARILLO, AMARILLO, VERDE, (255, 150, 40), ROJO][k], w.upper()))
        P.sfx(tw, "sfx_51_pop", -21)
    P.video("2541", t0, 122.06, 21.6, vel=0.3, marcas=marcas, anim=M.zoom(1.0, 1.05))
    P.texto(palabra("flipo", 113), 116.0, "EL TRÁILER", W / 2, 110, 100, AMARILLO)
    t_hist = palabra("mejor", 119.8)
    P.meme("8495_023", t_hist, 122.06, W / 2, 760, ancho=1300, lufs=-22, z=34)
    # me emociono / juego del año
    P.fondo(122.06, 126.18)
    P.girasol("8535", 122.06, 126.18, "izq")
    P.capa(palabra("juego", 124), 126.18, M.rotulo("JUEGO DEL AÑO", 120, relleno=(40, 30, 0), borde=AMARILLO,
                                                  grosor=4, fondo=(255, 205, 40, 245), pad=40),
           M.golpe(M.pop(1260, 470), 0.0, 0.0), z=50)
    P.sfx(palabra("juego", 124), "sfx_44_moneda_mario_bros", -20)
    # Qué error
    P.fondo(126.18, 128.49)
    P.girasol("1580", 126.18, 128.49, "der", entra=False, sonido=False)
    P.meme("8495_102", 126.18, 128.49, 640, 560, ancho=1100, lufs=-23)
    P.sfx(palabra("grandísimo", 127), "sfx_71_musica_titanic_fail_flauta", -21, 0, 1.8)
    # la tienda: 2 plantas y 7 candados; luego tráiler contra realidad
    t0 = 128.49
    t_dos = palabra("dos", 129.5)
    t_siete = palabra("siete", 134)
    marcas = [(t_dos - t0, 134.2 - t0, rect("2541", 0.16, 0.35, 0.385, 0.54), VERDE, "2"),
              (t_siete - t0, 137.52 - t0, rect("2541", 0.16, 0.53, 0.5, 0.85), ROJO, "7")]
    P.video("2541", t0, 137.52, 30.5, vel=0.8, marcas=marcas, anim=M.zoom(1.0, 1.22, W / 2, H / 2, W / 2 + 350, H / 2 + 40))
    P.sello(palabra("Dos", 130.8), 133.8, "SOLO 2", 1450, 420, 150, VERDE, rot=-6, sonido="sfx_68_bong")
    P.sello(palabra("candados", 135.9), 137.52, "7 CANDADOS", 1400, 300, 120, ROJO, rot=6)
    # tráiler vs realidad
    t0 = 137.52
    izq = M.Video(ruta("2541"), 21.6, 22.6, (940, 520), crop=ENCUADRE["2541"], tmap=lambda lt: 21.6)
    der = M.Video(ruta("2541"), 31.0, 32.0, (940, 520), crop=ENCUADRE["2541"], tmap=lambda lt: 31.0)
    P.capa(t0, 141.85, M.color((15, 15, 15)))
    P.capa(t0, 141.85, Borde(izq, 6), M.pop(W / 4 + 5, H / 2 + 20), z=5)
    P.capa(t0 + 0.3, 141.85, Borde(der, 6), M.pop(3 * W / 4 - 5, H / 2 + 20), z=5)
    P.texto(t0, 141.85, "LO QUE PROMETE", W / 4, 180, 80, VERDE)
    P.texto(t0 + 0.3, 141.85, "LO QUE HAY", 3 * W / 4, 180, 80, ROJO)
    P.sfx(palabra("maceta", 139), "sfx_38_fail", -20)
    # empieza el nivel y no pasa nada / café x8
    P.video("2541", 141.85, 143.78, 45.0)
    P.video("2542", 143.78, 145.97, 16.0)
    t_cafe = palabra("café", 145.9)
    P.video("2542", 145.97, 149.46, 18.2, vel=8.0)
    P.x8(145.97, 152.38)
    P.video("2541", 149.46, 152.38, 50.0, vel=8.0)
    P.meme("8493_m00000", 145.97, 152.38, 1600, 330, ancho=560, sonido=False, z=36,
           anim=M.quieto(1640, 390))
    P.sfx(145.97, "sfx_26_grillos", -27, 0, 6.0)
    lista = [("café", 145.9, "CAFÉ 1"), ("otro", 147.8, "CAFÉ 2"), ("abuela", 148.5, "LLAMO A LA ABUELA"),
             ("cumplo", 149.4, "CUMPLO AÑOS")]
    ts = [palabra(w, d) for w, d, _ in lista] + [152.38]
    for k, (w, desp, txt) in enumerate(lista):
        tw = ts[k]
        P.texto(tw, min(tw + 1.7, ts[k + 1]), txt, 560, 330 + 0 * 1, 90, AMARILLO, sonido=("sfx_51_pop", -22))
    P.texto(palabra("zombi", 151), 152.38, "0 ZOMBIS", W / 2, 700, 110, ROJO)
    # cuando llega es uno
    t0 = 152.38
    marcas = [(palabra("uno", 152.4) - t0, 157.02 - t0, rect("2541", 0.82, 0.12, 0.98, 0.62), ROJO, "1")]
    P.video("2541", t0, 157.02, 75.0, marcas=marcas)
    P.sello(palabra("oleada", 155.1), 157.02, "OLEADA = 1 ZOMBI", W / 2, 520, 120, AMARILLO, rot=-5)
    P.sfx(palabra("puto", 155.1), "sfx_21_bruh", -19)
    # viene lentísimo... cita previa
    t0 = 157.02
    P.video("2541", t0, 162.72, 79.5, vel=0.5, anim=M.zoom(1.3, 1.6, 690, H / 2 + 150, 400, H / 2 + 250))
    P.texto(palabra("lentísimo", 157), 160.7, "x0,5 (LENTÍSIMO)", 520, 130, 80, BLANCO)
    P.sello(palabra("cita", 160.7), 162.72, "CON CITA PREVIA", W / 2, 520, 110, AMARILLO, rot=-4,
            sonido="sfx_46_click")
    # película de acción: bandas de cine y cámara lenta
    t0 = 162.72
    P.video("2541", t0, 171.46, 138.0, vel=0.95, anim=M.zoom(1.05, 1.3, W / 2, H / 2, W / 2 - 300, H / 2))
    barras = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(barras).rectangle((0, 0, W, 120), fill=(0, 0, 0, 255))
    ImageDraw.Draw(barras).rectangle((0, H - 120, W, H), fill=(0, 0, 0, 255))
    P.capa(palabra("película", 164), 171.46, M.Fija(barras), M.fundido(M.quieto(), entra=0.3), z=40)
    P.sfx(palabra("épica", 167), "sfx_35_dark_souls_jefe_final", -19, 0, 4.0)
    P.texto(palabra("épica", 167), 168.9, "MÚSICA ÉPICA", W / 2, 200, 90, AMARILLO)
    t_uno = palabra("uno", 169.9)
    P.texto(palabra("solo", 168.9), 171.46, "1 ZOMBI", 1500, 300, 110, ROJO)
    P.sfx(palabra("pobre", 170), "sfx_14_awww", -21)
    # soles = estrellas, cortacéspedes = coches
    t0 = 171.46
    t_est = palabra("estrellas", 173)
    t_coc = palabra("coches", 177)
    marcas = [(t_est - t0, 177.19 - t0, rect("2541", 0.06, 0.0, 0.3, 0.14), AMARILLO, "ESTRELLAS"),
              (t_coc - t0, 182.85 - t0, rect("2541", 0.1, 0.27, 0.22, 0.82), (80, 160, 255), "COCHES")]
    P.video("2541", t0, 182.85, 102.0, marcas=marcas, anim=M.zoom(1.0, 1.08))
    P.texto(t_est, 177.19, "SOL = ESTRELLA", 1350, 560, 100, AMARILLO, sonido=("sfx_44_moneda_mario_bros", -21))
    P.meme("8503_173", palabra("otro", 175.5), 177.19, 1550, 820, alto=380)
    P.meme("8503_235", palabra("eres", 180.1), 182.85, 1500, 600, alto=520)
    P.sfx(t_coc, "sfx_45_salto_mario_bros", -22)
    # ¡Decídete, coño!
    P.fondo(182.85, 184.10)
    P.capa(182.85, 184.10, girasol_img("8534", 1300), M.temblor(M.golpe(M.quieto(W / 2, 1150), 0.0, 0.12, 0.3), 0.0, 0.5, 20),
           z=20)
    P.sfx(182.85, "sfx_19_bonk", -19)
    P.texto(palabra("coño", 183.3), 184.10, "¡DECÍDETE!", W / 2, 150, 130, ROJO)
    # LOS ANUNCIOS
    P.capa(184.10, 185.82, M.color((0, 0, 0)))
    P.texto(palabra("anuncios", 185), 185.82, "LOS ANUNCIOS", W / 2, H / 2, 170, ROJO, sonido=("sfx_43_musica_dramatica", -20))
    P.texto(184.15, 185.82, "lo mejor del juego:", W / 2, 330, 70)
    # pasas un nivel y anuncio / empiezas otro y anuncio
    P.video("2546", 185.82, 186.4, 5.0)
    P.video("2546", 186.4, 187.09, 11.0)
    P.sello(186.4, 187.09, "ANUNCIO", tam=200, sonido=None)
    P.sfx(186.4, "windows-xp-critical-error.mp3", -19)
    P.video("2546", 187.09, 188.0, 31.0)
    P.video("2546", 188.0, 188.70, 25.0)
    P.sello(188.0, 188.70, "ANUNCIO", tam=200, rot=8, sonido=None)
    P.sfx(188.0, "windows-xp-critical-error.mp3", -19)
    # saltar en 0 segundos... y no puedes
    t0 = 188.70
    P.video("2542", t0, 194.07, 9.6, vel=1.0, anim=M.zoom(1.0, 2.6, W / 2, H / 2, W / 2 - 700 * 2.6 + 700, H / 2 - 450 * 2.6 + 450))
    P.texto(palabra("0", 189), 194.07, "0 SEGUNDOS", 600, 300, 120, AMARILLO)
    t_np = palabra("puedes", 194.0)
    P.video("2542", 194.07, 195.16, 15.6, tmap=lambda lt: 15.6, anim=M.zoom(1.6, 1.6, W / 2 - 400, H / 2 - 300))
    P.sfx(194.1, "sfx_46_click", -18)
    P.sfx(194.35, "sfx_23_incorrecto", -18)
    P.sello(194.3, 195.16, "NO PUEDES", tam=170)
    P.meme("8503_124", 195.16, 197.09, W / 2, H / 2, alto=760)
    P.capa(195.16, 197.09, M.color((0, 0, 0)), z=0)
    # anuncio larguísimo x8 + barra LOADING
    t0 = 197.09
    P.video("2541", t0, 199.0, 38.5, vel=3.0)
    P.video("2546", 199.0, 205.35, 24.0, vel=1.0, tmap=lambda lt: 24.0 + lt * 0.9)
    P.x8(t0, 205.35)
    placa = Image.new("RGBA", (960, 280), (0, 0, 0, 0))
    ImageDraw.Draw(placa).rounded_rectangle((0, 0, 959, 279), radius=30, fill=(235, 235, 235, 255),
                                            outline=(255, 255, 255, 255), width=6)
    P.capa(t0, 205.35, M.Fija(placa), M.pop(W / 2, 460), z=35)
    P.meme("8494_005", t0, 205.35, W / 2, 470, ancho=1100, anim=M.quieto(W / 2, 470), z=36)
    lista = [("bocadillo", 197.5, "HAGO UN BOCADILLO"), ("comí", 199, "ME LO COMO"),
             ("Medicina", 200.5, "EMPIEZO MEDICINA"), ("terminé", 203, "NO LA TERMINO")]
    ts = [palabra(w, d) for w, d, _ in lista] + [205.35]
    for k, (w, desp, txt) in enumerate(lista):
        tw = ts[k]
        P.texto(tw, min(tw + 1.8, ts[k + 1]), txt, W / 2, 820, 90, AMARILLO, sonido=("sfx_51_pop", -22))
    P.meme("8503_066", palabra("Medicina", 200.5), palabra("terminé", 203), 1600, 760, alto=420)
    P.sello(palabra("anuncio", 205.3), 206.42, "OTRO ANUNCIO", tam=150, sonido=None)
    P.sfx(palabra("anuncio", 205.3), "windows-xp-critical-error.mp3", -19)
    # anuncio de otro juego que anuncia otro juego (pantallas dentro de pantallas)
    t0 = 206.42
    P.video("2546", t0, 211.72, 60.0, anim=M.zoom(1.0, 1.05))
    capas_n = [("2542", 120.0, palabra("juego", 207.7)), ("2541", 116.0, palabra("juego", 209.7)),
               ("2546", 92.0, palabra("Esto", 211.5) - 0.3)]
    for k, (al, src, tk) in enumerate([("2546", 60.0, palabra("juego", 206.4))] + capas_n[:2]):
        s = 0.7 ** (k + 1)
        v = M.Video(ruta(al), src, src + 8, (W, H), crop=ENCUADRE[al])
        P.capa(tk, 211.72, Borde(v, 14), M.pop(W / 2 + 50 * k, H / 2 + 20 * k, s, entra=0.2), z=10 + k)
        P.capa(tk, 211.72, M.rotulo("ANUNCIO", 60, relleno=ROJO, grosor=6),
               M.pop(W / 2 + 50 * k, H / 2 + 20 * k - H * s / 2 - 10), z=20 + k)
        P.sfx(tk, "sfx_51_pop", -20)
    # máquina de anuncios
    P.fondo(211.72, 216.27)
    P.girasol("1580", 211.72, 216.27, "izq")
    t_maq = palabra("máquina", 213)
    P.texto(t_maq, 216.27, "MÁQUINA DE\nANUNCIOS", 1300, 380, 120, ROJO)
    P.meme("8495_122", t_maq, 216.27, 1300, 640, ancho=1200, lufs=-24, z=30)
    P.sfx(t_maq, "money-sound-effect.mp3", -20)
    # perder y ganar cuestan lo mismo
    t0 = 216.27
    P.video("2546", t0, 217.93, 7.0)
    P.video("2546", 217.93, 219.79, 11.0, vel=1.0)
    P.texto(palabra("Perder", 216.2), 219.79, "PERDER = ANUNCIO", W / 2, 360, 100, ROJO)
    P.texto(palabra("ganar", 216.5), 219.79, "GANAR = ANUNCIO", W / 2, 520, 100, ROJO)
    P.sfx(palabra("eterno", 218), "sfx_43_musica_dramatica", -22, 0, 2.0)
    # opinión rápida
    P.fondo(219.79, 227.23)
    P.girasol("8533", 219.79, 227.23, "izq")
    P.texto(219.9, 227.23, "MI OPINIÓN", 1300, 170, 110, AMARILLO)
    P.texto(palabra("más", 221), 227.23, "+ ANUNCIOS QUE JUEGO", 1300, 330, 72, ROJO)
    P.texto(palabra("muchas", 224), 227.23, "+ PLANTAS", 1300, 470, 80, VERDE, sonido=("sfx_51_pop", -22))
    P.texto(palabra("pocos", 224.9), 227.23, "- ZOMBIS", 1300, 590, 80, ROJO, sonido=("sfx_51_pop", -22))
    P.texto(palabra("demasiada", 225.5), 227.23, "+++ PUBLICIDAD", 1300, 710, 90, ROJO, sonido=("sfx_68_bong", -21))
    # vamos antes de otro anuncio: huida
    P.fondo(227.23, 231.35)
    P.girasol("8534", 227.23, 231.35, "der", entra=False, sonido=False)
    P.meme("8495_159", 227.23, 230.0, 640, 520, ancho=1000, lufs=-25)
    P.sfx(227.3, "sfx_74_why_are_you_running", -21, 0, 2.6)
    P.texto(palabra("anuncio", 229.5), 231.35, "¡HUYE!", 640, 160, 130, AMARILLO)


def juntar(P):
    """231,3 - 308,8: el juego de fusionar plantas (2544, vertical)."""
    P.titulo_copia(231.35, 234.04, 2, "JUNTAR PLANTAS", "juntar")
    CR = "472:1080:664:0"
    t0 = 234.04
    P.telefono("2544", t0, 240.88, 168.0, crop=CR, cx=1150, audio=-30)
    P.girasol("8533", t0, 240.88, "izq", alto=1150)
    P.texto(palabra("iguales", 235), 238.39, "2 IGUALES = 1 MÁS FUERTE", 1150, 140, 70, AMARILLO)
    for k, (w, desp) in enumerate([("Nivel", 238.3), ("nivel", 239.0), ("nivel", 239.7)]):
        tw = palabra(w, desp)
        P.texto(tw, 240.88, f"NIVEL {k + 1}", 1620, 360 + 170 * k, 90, [VERDE, AMARILLO, ROJO][k],
                sonido=("sfx_44_moneda_mario_bros", -21))
    # calcetines / magia de lavadora
    P.fondo(240.88, 247.0)
    P.girasol("1576", 240.88, 247.0, "der")
    P.texto(palabra("calcetines", 241), 247.0, "1 CALCETÍN + 1 CALCETÍN\n= CALCETINES NUEVOS", 700, 380, 74)
    t_mag = palabra("Magia", 245.5)
    P.texto(t_mag, 247.0, "MAGIA DE LAVADORA", 700, 700, 96, AMARILLO)
    P.sfx(t_mag, "sfx_73_desaparecer", -20)
    # abajo los cuadraditos, arriba el caminito
    t0 = 247.0
    t_ab = palabra("cuadraditos", 247.5)
    t_cam = palabra("caminito", 249)
    marcas = [(t_ab - t0, 252.41 - t0, (20, 0.55 * 1080, 452, 0.88 * 1080), VERDE, ""),
              (t_cam - t0, 252.41 - t0, (20, 0.1 * 1080, 452, 0.52 * 1080), ROJO, "")]
    P.telefono("2544", t0, 252.41, 172.0, crop=CR, marcas=marcas, audio=-30)
    P.texto(t_ab, 252.41, "PLANTAS ABAJO", 450, 750, 80, VERDE)
    P.texto(t_cam, 252.41, "ZOMBIS ARRIBA", 1470, 330, 80, ROJO)
    # abuelo jugando al dominó
    t0 = 252.41
    P.telefono("2544", t0, 256.97, 178.0, crop=CR, cx=1200, anim=M.zoom(1.0, 1.35, 1200, H / 2, 1200, H / 2 - 260),
               audio=-30)
    P.girasol("8532", t0, 256.97, "izq", alto=1150)
    P.texto(palabra("dominó", 255), 256.97, "MODO ABUELO", 1200, 140, 90, AMARILLO, sonido=("sfx_52_golpe", -22))
    # chispas, fuego y números
    t0 = 256.97
    P.telefono("2544", t0, 264.25, 98.0, crop=CR, audio=-28, anim=M.zoom(1.0, 1.2))
    P.texto(palabra("chispas", 257.5), 264.25, "CHISPAS", 470, 300, 90, AMARILLO, sonido=("sfx_51_pop", -22))
    P.texto(palabra("fuego", 258.8), 264.25, "FUEGO", 470, 470, 90, (255, 130, 40), sonido=("sfx_51_pop", -22))
    P.texto(palabra("números", 259.3), 264.25, "NÚMEROS", 470, 640, 90, BLANCO, sonido=("sfx_51_pop", -22))
    P.meme("8503_153", palabra("suben", 263), 264.25, 1500, 520, alto=560)
    P.sfx(palabra("suben", 263), "sfx_44_moneda_mario_bros", -20)
    # si suben es bueno: exámenes
    P.fondo(264.25, 267.43)
    P.girasol("8535", 264.25, 267.43, "der")
    P.meme("8503_080", palabra("exámenes", 265.3), 267.43, 640, 520, alto=640)
    P.sfx(palabra("XD", 266.5), "sfx_15_badum_tssss", -20)
    # gano el nivel: WIN
    t0 = 267.43
    t_win = palabra("WIN", 268.5)
    src = lambda lt: min(56.9 + lt, 58.7) if lt < 2.4 else 58.7  # noqa: E731
    wy0, wy1 = 0.33 * 1080, 0.41 * 1080
    my0, my1 = 0.43 * 1080, 0.48 * 1080
    t_marca = palabra("marca", 274.5)
    marcas = [(t_win - t0, 272.0 - t0, (40, wy0, 440, wy1), AMARILLO, "WIN"),
              (t_marca - t0, 279.59 - t0, (40, my0, 440, my1), ROJO, "")]
    # zoom a la marca de agua cuando la nombra
    def anim_win(lt, d):
        t = t0 + lt
        x = M.ease_in_out((t - t_marca + 0.6) / 1.2)
        s = 1.0 + 1.2 * x
        fy = (my0 + my1) / 2
        return W / 2, H / 2 - (fy - 540) * (s - 1) * 1.0, s, 1.0
    P.telefono("2544", t0, 279.59, 56.9, crop=CR, tmap=src, marcas=marcas, anim=anim_win)
    P.sfx(t_win, "sfx_27_ovacion", -21, 0, 3.0)
    P.texto(palabra("girasoles", 270.4), 272.03, "CON GIRASOLES Y TODO", 1500, 200, 64, AMARILLO)
    P.texto(t_marca, 279.59, "MARCA DEL JUEGO", 1500, 200, 80, ROJO)
    P.meme("8503_017", palabra("copia", 276.5), 277.79, 420, 520, alto=520)
    P.sello(palabra("agua", 278.5), 279.59, "MARCA DE AGUA", 1450, 760, 90, ROJO, rot=-6)
    # copiar en un examen y firmar
    P.fondo(279.59, 282.39)
    P.girasol("8533", 279.59, 282.39, "izq")
    P.texto(palabra("copiar", 280), 282.39, "COPIAR EL EXAMEN...", 1250, 380, 80)
    P.texto(palabra("firmar", 280.8), 282.39, "...Y FIRMARLO", 1250, 560, 100, AMARILLO, sonido=("sfx_19_bonk", -21))
    # el cofre
    t0 = 282.39
    P.telefono("2544", t0, 288.81, 112.0, crop=CR, vel=1.15, anim=M.zoom(1.0, 1.25, W / 2, H / 2, W / 2, H / 2 - 260))
    P.texto(palabra("cofre", 282.6), 288.81, "EL COFRE", 1500, 200, 100, AMARILLO)
    P.girasol("8535", palabra("ilusión", 283), 288.81, "izq", alto=1100)
    P.sfx(palabra("suspense", 285.8), "sfx_32_redoble", -20, 0, 2.6)
    P.sfx(palabra("corazón", 286.9), "sfx_42_latidos", -21, 0, 1.6)
    P.sfx(palabra("madre", 287.7), "anime-wowwwwww.mp3", -20)
    # pantalla negra cortada
    P.capa(288.81, 296.41, M.color((0, 0, 0)))
    P.girasol("8533", 288.81, 296.41, "der", alto=1100)
    P.sello(palabra("cortado", 292.9), 296.41, "ESCENA CORTADA", 650, 420, 110, AMARILLO, rot=-5,
            sonido="sfx_55_scratch_2")
    P.texto(palabra("respiro", 295), 296.41, "(respirando)", 650, 640, 70, (160, 160, 160))
    # opinión rápida
    P.fondo(296.41, 308.84)
    P.girasol("1576", 296.41, 308.84, "izq")
    P.texto(296.5, 308.84, "MI OPINIÓN", 1300, 170, 110, AMARILLO)
    P.texto(palabra("fácil", 298.5), 308.84, "+ FÁCIL DE ENTENDER", 1300, 340, 76, VERDE, sonido=("sfx_51_pop", -22))
    P.texto(palabra("juntar", 300.5), 308.84, "- NO ES PLANTAS CONTRA ZOMBIS", 1300, 470, 62, ROJO,
            sonido=("sfx_51_pop", -22))
    P.texto(palabra("máster", 305.5), 308.84, "+ SIN MÁSTER EN PUBLICIDAD", 1300, 600, 66, VERDE,
            sonido=("sfx_51_pop", -22))
    P.meme("8503_168", palabra("máster", 305.5), 308.84, 1300, 840, alto=360)


def arriba(P):
    """308,8 - 397,5: el sandbox visto desde arriba (2538, sin sonido: los efectos los pongo yo)."""
    P.titulo_copia(308.84, 312.79, 3, "SANDBOX DESDE ARRIBA", "sandbox_arriba")
    P.video("2538", 312.79, 317.65, 10.0, anim=M.zoom(1.0, 1.08))
    P.texto(palabra("juguete", 314.5), 317.65, "UN JUGUETE", W / 2, 140, 100, AMARILLO)
    # píxeles gordos + sin niveles / tienda / nada
    t0 = 317.65
    P.video("2538", t0, 323.05, 15.0, anim=M.zoom(1.0, 2.2, W / 2, H / 2, W / 2 - 200, H / 2 + 100))
    P.texto(palabra("píxeles", 318.5), 320.64, "PÍXELES GORDOS", W / 2, 150, 100, AMARILLO)
    for k, (w, desp) in enumerate([("niveles", 320.6), ("tienda", 321.5), ("nada", 322.1)]):
        tw = palabra(w, desp)
        P.texto(tw, 323.05, "SIN " + w.upper(), 500 + 460 * k, 520 + 0, 84, ROJO, rot=-5 + 5 * k,
                sonido=("sfx_23_incorrecto", -25))
    # bichitos blancos corriendo
    t0 = 323.05
    t_bich = palabra("bichitos", 323.5)
    P.video("2538", t0, 327.57, 12.0, anim=M.zoom(1.0, 1.15))
    P.texto(t_bich, 327.57, "BICHITOS BLANCOS", W / 2, 150, 100, BLANCO)
    P.sfx(palabra("corren", 325), "bongo-run.mp3", -21)
    P.sfx(palabra("dinero", 326.3), "money-sound-effect.mp3", -21)
    # me enfado conmigo mismo
    P.fondo(327.57, 329.99)
    P.girasol("1580", 327.57, 329.99, "der")
    P.texto(palabra("enfado", 328), 329.99, "ME ENFADO CONMIGO", 700, 520, 90, ROJO)
    # fila de TNT
    t0 = 329.99
    t_tnt = palabra("TNT", 331)
    marcas = [(t_tnt - t0, 334.45 - t0, (860, 170, 1250, 850), ROJO, "TNT")]
    P.video("2538", t0, 334.45, 25.5, marcas=marcas, anim=M.zoom(1.0, 1.1))
    P.meme("8503_079", palabra("nada", 330.3), palabra("pone", 331.5), 1550, 520, alto=420)
    # ¿qué puede salir mal? todo
    t0 = 334.45
    P.video("2538", t0, 337.70, 31.0, vel=0.6, anim=M.zoom(1.0, 1.1))
    P.sello(palabra("Todo", 335.7), 337.70, "TODO", tam=230, sonido="vine-boom.mp3")
    # explota una, otra, todas (cámara lenta en la gorda de 0:34)
    t0 = 337.70
    tm = lambda lt: 32.8 + lt * (0.6 if lt < 2.5 else 0.35)  # noqa: E731
    P.video("2538", t0, 340.68, 32.8, tmap=lambda lt: 32.8 + lt * 0.55, anim=M.temblor(M.zoom(1.05, 1.25), 0.3, 2.6, 16))
    for w, desp, n in [("Explota", 337.6, 1), ("explota", 338.4, 1), ("explotan", 339.0, 1)]:
        tw = palabra(w, desp)
        P.sfx(tw, "explosion.mp3" if n else "explosion-2.mp3", -17)
        P.flash(tw, (255, 200, 120), 0.12)
    P.sfx(palabra("explotan", 339.0) + 0.3, "explosion-2.mp3", -16)
    # seis problemas a la vez
    t0 = 340.68
    P.video("2538", t0, 345.18, 34.0, vel=0.5, anim=M.zoom(1.2, 1.3))
    P.meme("8503_035", palabra("seis", 342.5), 345.18, 1450, 520, alto=620)
    P.texto(palabra("seis", 342.5), 345.18, "6 PROBLEMAS", 520, 160, 100, AMARILLO)
    # cajas rojas, rayas amarillas, zombis azules
    t0 = 345.18
    P.video("2538", t0, 351.48, 62.0, anim=M.zoom(1.0, 1.2))
    P.texto(palabra("cajas", 345.3), 351.48, "CAJAS ROJAS", 400, 140, 76, ROJO, sonido=("sfx_51_pop", -22))
    P.texto(palabra("rayas", 346.9), 351.48, "RAYAS AMARILLAS", 960, 250, 76, AMARILLO, sonido=("sfx_51_pop", -22))
    P.texto(palabra("azules", 347.8), 351.48, "ZOMBIS AZULES", 1520, 140, 76, (90, 160, 255), sonido=("sfx_51_pop", -22))
    P.meme("8503_276", palabra("idea", 349.5), 351.48, 1500, 600, alto=520)
    P.sfx(68.8 - 62.0 + t0, "explosion-minecraft.mp3", -20)
    # llega la horda + concierto
    t0 = 351.48
    P.video("2538", t0, 360.66, 86.0, vel=1.2, anim=M.zoom(1.0, 1.18))
    P.texto(palabra("horda", 352), 355.64, "LA HORDA", W / 2, 150, 130, ROJO, sonido=("sfx_33_drama", -19))
    P.sfx(86.0 + (89.3 - 86.0) / 1.2 * 0 + t0 + (89.3 - 86.0) / 1.2, "explosion.mp3", -19)
    P.meme("8495_025", palabra("concierto", 359.5), 361.09, W / 2, 760, ancho=1500, lufs=-22)
    # DAVE
    t0 = 361.09
    crop_d = "1671:940:729:110"
    k = W / 1671
    dcx, dcy = (2230 - 729) * k, (800 - 110) * k
    s = 2.4
    P.video("2538", t0, 363.38, 75.3, vel=0.7, crop=crop_d,
            marcas=[(0.35, 2.29, (dcx - 190, dcy - 190, dcx + 190, dcy + 190), AMARILLO, "DAVE")],
            anim=M.zoom(1.0, s, W / 2, H / 2, W / 2 - (dcx - W / 2) * s, H / 2 - (dcy - H / 2) * s - 60))
    P.capa(t0 + 0.4, 363.38, M.imagen(DAVE / "dave-normal.png", alto=520), M.pop(380, 640), z=40)
    P.sfx(t0 + 0.35, "anime-wowwwwww.mp3", -19)
    P.sfx(palabra("XD", 362.4), "sfx_15_badum_tssss", -21)
    # el móvil pide vacaciones
    t0 = 363.38
    P.video("2538", t0, 365.67, 144.0, anim=M.zoom(1.0, 1.08))
    P.meme("8495_043", palabra("vacaciones", 364), 365.67, 1500, 560, ancho=700, lufs=-22)
    P.texto(palabra("vacaciones", 364), 365.67, "MÓVIL: DE VACACIONES", 560, 150, 80, AMARILLO)
    # no todo es bueno: el minuto muerto a x8 + tumbleweed
    t0 = 365.67
    P.video("2538", t0, 367.67, 104.0)
    P.texto(palabra("ojo", 365.9), 367.67, "PERO OJO...", W / 2, 150, 110, ROJO)
    P.video("2538", 367.67, 370.2, 106.0, vel=8.0)
    P.video("2538", 370.2, 371.79, 160.0, vel=8.0)
    P.x8(367.67, 371.79)
    P.meme("8492_m00000", palabra("campo", 370), 376.27, 1520, 600, alto=880, lufs=-27, z=34)
    P.sfx(370.06, "sfx_26_grillos", -24, 0, 3.0)
    P.video("2538", 371.79, 376.27, 176.0)
    P.sello(palabra("cortado", 372.5), 374.0, "CORTADO", 700, 520, 170, AMARILLO, sonido="sfx_55_scratch_2")
    P.texto(palabra("pintura", 374.5), 376.27, "ZZZ...", 600, 300, 150, BLANCO)
    # sin sonido (la música se calla) y los efectos los pongo yo
    t0 = 376.27
    P.video("2538", t0, 382.79, 150.0, vel=1.0, anim=M.zoom(1.0, 1.1))
    t_son = palabra("sonido", 377.5)
    P.texto(t_son, 382.79, "SONIDO: 0", W / 2, 150, 120, ROJO)
    t0 = 382.79
    P.video("2538", t0, 386.53, 82.5, anim=M.zoom(1.05, 1.2))
    t_ef = palabra("efectos", 382.7)
    for k, a in enumerate(["explosion.mp3", "sfx_19_bonk", "vine-boom.mp3", "sfx_07_cuack"]):
        P.sfx(t_ef + 0.45 * k, a, -19)
    P.meme("8495_117", palabra("gracias", 385.5), 386.53, 1450, 500, ancho=800, lufs=-22)
    # final: guisantes y pinchos contra la horda
    t0 = 386.53
    P.video("2538", t0, 397.52, 198.0, anim=M.zoom(1.0, 1.12))
    P.texto(palabra("nadie", 392.8), 397.52, "NO GANA NADIE", W / 2, 150, 110, AMARILLO)
    P.sfx(390.0, "explosion-2.mp3", -21)
    P.meme("8503_014", palabra("caos", 394.5), 397.52, 1500, 600, alto=520)


def lado(P):
    """397,5 - 503: el sandbox de lado (2539, con su sonido)."""
    P.titulo_copia(397.52, 402.30, 4, "SANDBOX DE LADO", "sandbox_lado")
    P.capa(palabra("favorito", 400.5), 402.30, girasol_img("8535", 1000), M.desliza((W + 400, 1100), (1620, 1030)),
           z=40)
    P.texto(palabra("favorito", 400.5), 402.30, "MI FAVORITO", 1270, 760, 90, VERDE)
    P.video("2539", 402.30, 403.96, 5.0)
    # 6, 10, 20, 25 guisantes
    t0 = 403.96
    P.video("2539", t0, 412.29, 6.0, vel=2.2, audio=None, anim=M.zoom(1.0, 1.08))
    P.x8(t0, 412.29, "x2")
    for k, (w, desp, n) in enumerate([("seis", 406, 6), ("diez", 407, 10), ("veinte", 407.7, 20), ("veinticinco", 409, 25)]):
        tw = palabra(w, desp)
        P.texto(tw, 412.29 if k == 3 else palabra(["diez", "veinte", "veinticinco"][k], desp + 0.3), str(n),
                1650, 330, 260, AMARILLO, sonido=("sfx_44_moneda_mario_bros", -20))
    P.texto(palabra("fila", 410), 412.29, "TODOS EN FILA", W / 2, 150, 100, BLANCO)
    # reunión de vecinos
    P.video("2539", 412.29, 415.91, 24.0, audio=-28)
    P.texto(palabra("reunión", 412.5), 415.91, "REUNIÓN DE VECINOS", W / 2, 150, 100, AMARILLO)
    # lluvia de pistolas
    t0 = 415.91
    P.video("2539", t0, 421.79, 28.0, audio=-28, anim=M.zoom(1.0, 1.15))
    t_pis = palabra("pistolas", 417)
    P.meme("8495_028", t_pis, t_pis + 1.3, W / 2, H / 2, ancho=W, lufs=-24, z=30)
    P.texto(t_pis, 421.79, "PISTOLAS MORADAS", W / 2, 150, 100, (200, 120, 255))
    P.sfx(palabra("coge", 420.5), "reload-gun-sound.mp3", -19)
    # merece un premio / psicólogo
    P.fondo(421.79, 426.43)
    P.girasol("8533", 421.79, 426.43, "izq")
    P.meme("8494_021", palabra("premio", 423.2), 424.66, 1300, 420, ancho=1100)
    P.sfx(palabra("premio", 423.2), "sfx_48_nice", -21)
    P.meme("8503_094", palabra("psicólogo", 424.7), 426.43, 1300, 560, alto=520)
    P.sfx(palabra("XD", 425.4), "sfx_15_badum_tssss", -21)
    # zombis con corona: torre
    P.video("2539", 426.43, 430.54, 48.0, audio=-28, anim=M.zoom(1.0, 1.15, W / 2, H / 2, W / 2 - 200, H / 2 + 100))
    P.texto(palabra("torre", 429.4), 430.54, "TORRE DE ZOMBIS", W / 2, 150, 100, AMARILLO)
    # ¡anuncio! en mitad de la pelea
    t0 = 430.54
    P.video("2539", t0, 432.38, 52.2, audio=-28)
    t_an = palabra("anuncio", 432.3)
    P.video("2539", 432.38, 434.72, 54.6, tmap=lambda lt: 54.6 + min(lt, 1.2))
    P.sello(t_an, 434.72, "¡ANUNCIO!", tam=200, sonido=None)
    P.sfx(t_an, "windows-xp-critical-error.mp3", -18)
    P.capa(t_an + 0.3, 434.72, girasol_img("8534", 1100), M.desliza((W + 400, 1150), (1600, 1080)), z=40)
    # no uno cortito: tarjeta del banco
    t0 = 434.72
    P.video("2546", t0, 438.93, 86.0, tmap=lambda lt: 86.0 + lt * 0.8)
    P.texto(palabra("cortito", 435), 438.93, "NO ES CORTITO", W / 2, 300, 100, AMARILLO)
    P.meme("8503_052", palabra("tarjeta", 437), 438.93, W / 2, 620, alto=560)
    P.sfx(palabra("tarjeta", 437), "money-sound-effect.mp3", -21)
    # uno cada minuto
    P.video("2539", 438.93, 440.25, 116.0, tmap=lambda lt: 116.0 + min(lt, 1.0))
    P.sello(palabra("minuto", 439.3), 440.25, "1 CADA MINUTO", tam=150, rot=6)
    # otro juego que anuncia otro juego / buscador de anuncios
    t0 = 440.25
    P.capa(t0, 443.90, M.color((12, 12, 12)))
    for k, (al, src) in enumerate([("2539", 116.0), ("2546", 25.0), ("2542", 64.0)]):
        tk = t0 + 0.8 * k
        s = 0.8 ** (k + 1)
        v = M.Video(ruta(al), src, src + 5, (W, H), crop=ENCUADRE[al])
        P.capa(tk, 443.90, Borde(v, 14), M.pop(W / 2 + 40 * k, H / 2 + 20 * k, s, entra=0.2), z=5 + k)
        P.sfx(tk, "sfx_51_pop", -20)
    P.texto(palabra("Angry", 442.6), 443.90, "COMO EN ANGRY PLANTS", W / 2, 120, 80, ROJO)
    P.fondo(443.90, 448.07)
    P.girasol("1580", 443.90, 448.07, "izq")
    P.texto(palabra("buscador", 445.2), 448.07, "BUSCADOR DE ANUNCIOS\n(CON GUISANTES)", 1280, 420, 86, ROJO)
    P.meme("8495_061", palabra("buscador", 445.2), 448.07, 1280, 760, ancho=520, lufs=-24)
    # vuelve el juego: explosión con rayos amarillos (con su sonido fuerte)
    t0 = 448.07
    P.video("2539", t0, 456.98, 68.5, audio=-20, anim=M.temblor(M.zoom(1.0, 1.15), 72.0 - 68.5, 1.0, 22))
    P.flash(t0 + 72.0 - 68.5, (255, 240, 150), 0.2)
    P.texto(palabra("explosión", 449.5), 454.46, "RAYOS AMARILLOS", W / 2, 150, 100, AMARILLO)
    P.texto(palabra("olvido", 455.5), 456.98, "ANUNCIO OLVIDADO", W / 2, 150, 90, VERDE)
    # físicas: se apilan, se tambalean, se caen
    t0 = 456.98
    P.video("2539", t0, 465.48, 96.0, audio=-28, anim=M.zoom(1.0, 1.2, W / 2, H / 2, W / 2 - 250, H / 2 + 80))
    P.texto(palabra("físicas", 457.5), 465.48, "LAS FÍSICAS", W / 2, 140, 100, AMARILLO)
    for k, (w, desp) in enumerate([("apilan", 459), ("tambalean", 460), ("caen", 461), ("levantan", 461.3)]):
        tw = palabra(w, desp)
        P.texto(tw, 465.48 if k == 3 else tw + 1.5, "SE " + w.upper(), 420 + 360 * k, 860, 64, BLANCO,
                sonido=("sfx_63_squeaky", -24))
    P.texto(palabra("borrachos", 462.5), 465.48, "CASTILLO HUMANO", W / 2, 300, 90, AMARILLO)
    # deporte olímpico: medalla
    P.fondo(465.48, 468.82)
    P.girasol("8532", 465.48, 468.82, "izq")
    P.meme("8495_024", palabra("medalla", 467.5), 468.82, 1300, 560, ancho=1000, lufs=-23)
    P.texto(palabra("olímpico", 466), 468.82, "ORO OLÍMPICO", 1300, 170, 100, AMARILLO, sonido=("sfx_40_mision_completa_gta", -24))
    # al final: conos volando, ejército de guisantes, guerra mundial
    t0 = 468.82
    P.video("2539", t0, 483.99, 160.0, audio=-26, anim=M.zoom(1.0, 1.15))
    P.texto(palabra("conos", 470.7), 475.0, "CONOS VOLANDO", W / 2, 150, 100, (255, 150, 40))
    t_g = palabra("Tercera", 478.7)
    P.texto(t_g, 483.99, "TERCERA GUERRA MUNDIAL\n(CON VERDURAS)", W / 2, 220, 90, ROJO)
    P.meme("8495_101", t_g, t_g + 1.3, 1500, 600, ancho=900, lufs=-24)
    P.meme("8495_121", t_g + 1.3, 483.99, 1500, 600, ancho=900, lufs=-24)
    P.sfx(palabra("ejército", 475), "sfx_60_escopetazo", -21)
    # la bomba roja otra vez (2545 con su sonido)
    t0 = 483.99
    t_cae = palabra("cae", 486.8)
    t_ad = palabra("adiós", 489)
    # fuente: 4,3 s cuando dice "cae"; explosión (6,6 s) cuando dice "adiós"
    a1 = (6.6 - 4.3) / (t_ad - t_cae)

    def tm_bomba(lt):
        t = t0 + lt
        if t < t_cae:
            return 4.3 - (t_cae - t) * 0.6
        return min(4.3 + (t - t_cae) * a1, 9.0) if t < t_ad else min(6.6 + (t - t_ad), 21.0)
    P.video("2545", t0, 493.19, 0, tmap=tm_bomba,
            anim=M.temblor(M.zoom(1.0, 1.25, W / 2, H / 2, 1460 - (1460 - W / 2) * 1.25, 849 - (849 - H / 2) * 1.25),
                           t_ad - t0, 0.6, 24))
    P.flash(t_ad, dur=0.15)
    P.sfx(t_ad, "vine-boom.mp3", -16)
    P.sfx(t_ad, "explosion.mp3", -18)
    P.texto(palabra("principio", 485.2), 486.85, "COMO AL PRINCIPIO", W / 2, 150, 90, AMARILLO)
    P.texto(t_cae, t_ad, "1 BOMBA ROJA", W / 2, 150, 110, ROJO)
    for k, (w, desp) in enumerate([("aviso", 490.6), ("manual", 491.3), ("tutorial", 492)]):
        tw = palabra(w, desp)
        P.texto(tw, 493.19, "SIN " + w.upper(), 420 + 540 * k, 880, 80, AMARILLO, sonido=("sfx_51_pop", -22))
    # el banco: un momentito
    P.capa(493.19, 496.89, M.color((0, 0, 0)))
    P.meme("8502_013", palabra("momentito", 494), 496.89, W / 2, H / 2, ancho=W, anim=M.quieto(W / 2, H / 2),
           lufs=-22, z=30)
    P.texto(493.25, palabra("momentito", 494), "«UN MOMENTITO»", W / 2, H / 2, 130, AMARILLO)
    # 9 de 10
    P.fondo(496.89, 503.80)
    P.girasol("8535", 496.89, 503.80, "izq")
    P.sello(palabra("nueve", 497.5), 503.80, "9/10", 1300, 420, 300, VERDE, rot=-8, sonido="sfx_27_ovacion")
    P.meme("8503_133", palabra("plantas", 500.5), 503.80, 1350, 820, alto=380)


def ranking(P):
    """503,8 - fin: notas y despedida."""
    P.fondo(503.80, 505.99)
    P.capa(503.80, 505.99, M.color((0, 0, 0)), M.quieto(a=0.3), z=1)
    P.texto(palabra("notas", 504.5), 505.99, "LAS NOTAS", W / 2, H / 2, 200, AMARILLO)
    P.sfx(503.9, "sfx_32_redoble", -20, 0, 2.0)
    tarjetas = [(505.99, 513.74, "angry", "ANGRY PLANTS", "2/10", ROJO, ("2541", 116.0), ("dos", 506.5)),
                (513.74, 522.17, "sandbox_arriba", "SANDBOX DESDE ARRIBA", "5/10", (255, 150, 40), ("2538", 82.0),
                 ("cinco", 514.5)),
                (522.17, 529.30, "juntar", "JUNTAR PLANTAS", "7/10", AMARILLO, ("2544", 52.0), ("siete", 522.8)),
                (529.30, 539.92, "sandbox_lado", "SANDBOX DE LADO", "9/10", VERDE, ("2539", 70.0), ("nueve", 529.8))]
    for t0, t1, clave, nombre, nota, col, (al, src), (w, desp) in tarjetas:
        P.fondo(t0, t1)
        P.capa(t0, t1, M.color((0, 0, 0)), M.quieto(a=0.25), z=1)
        if al == "2544":
            v = M.Video(ruta(al), src, src + 12, (424, 970), crop="472:1080:664:0", ajuste="estirar")
            P.capa(t0, t1, Borde(v, 8), M.pop(1000, 520), z=5, nombre=al)
            P.capa(t0, t1, icono(clave, 200), M.pop(840, 150), z=30)
            P.texto(t0 + 0.1, t1, nombre, 1580, 640, 64, BLANCO)
            pos_nota = (1580, 330)
        else:
            v = M.Video(ruta(al), src, src + 12, (1000, 562), crop=ENCUADRE[al])
            P.capa(t0, t1, Borde(v, 8), M.pop(1250, 470), z=5, nombre=al)
            P.capa(t0, t1, icono(clave, 200), M.pop(790, 230), z=30)
            P.texto(t0 + 0.1, t1, nombre, 1250, 830, 70, BLANCO)
            pos_nota = (1650, 260)
        P.girasol("1576", t0, t1, "izq", alto=900, entra=(t0 == 505.99), sonido=False)
        tw = palabra(w, desp)
        P.sello(tw, t1, nota, pos_nota[0], pos_nota[1], 240, col, rot=-10, sonido="sfx_68_bong")
    # chistes dentro del ranking
    P.meme("8495_062", palabra("virus", 511), 513.74, 1250, 470, ancho=1000, lufs=-25, z=40)
    P.sfx(palabra("maravilla", 512.5), "sfx_26_grillos", -24, 0, 1.2)
    P.texto(palabra("absolutamente", 519.5), 522.17, "NADA", 1250, 470, 200, ROJO, z=45)
    P.meme("8503_064", palabra("ciencia", 538.8), 539.92, 1250, 470, alto=520, z=40)
    P.sfx(palabra("ciencia", 538.8), "sfx_29_ding", -20)
    # ninguno llega al original: PvZ de verdad
    t0 = 539.92
    P.video(str(PVZ / "Plantas Carnívoras.mp4"), t0, 542.05, 8.0, crop=None, anim=M.zoom(1.0, 1.08))
    P.texto(t0 + 0.1, 542.05, "EL ORIGINAL", W / 2, 110, 90, fondo_c=(30, 150, 50, 235))
    P.sfx(t0, "sfx_29_ding", -21)
    # alguno me ha hecho reír: la carpeta otra vez
    t0 = 542.05
    f = FotoCarpeta([(0.2 + 0.2 * k, c, "", VERDE) for k, c in enumerate(["sandbox_arriba", "sandbox_lado", "juntar", "angry"])])
    P.capa(t0, 546.67, f, M.zoom(1.25, 1.0, W / 2 + 120, H / 2 + 60, W / 2 + 120, H / 2 + 30))
    P.girasol("8535", t0, 546.67, "izq", alto=1150)
    # el móvil pide el divorcio
    P.fondo(546.67, 548.84)
    P.girasol("1580", 546.67, 548.84, "der", alto=1250)
    P.texto(palabra("divorcio", 547.5), 548.84, "DIVORCIO", 650, 300, 150, ROJO)
    P.meme("8503_241", palabra("divorcio", 547.5), 548.84, 650, 640, alto=440)
    P.sfx(palabra("divorcio", 547.5), "sfx_14_awww", -21)
    # segunda parte: comentarios
    P.fondo(548.84, 553.33)
    P.girasol("8532", 548.84, 553.33, "izq")
    P.texto(palabra("segunda", 549.5), 553.33, "¿SEGUNDA PARTE?", 1300, 330, 110, AMARILLO)
    P.texto(palabra("comentarios", 551), 553.33, "DÍMELO EN LOS COMENTARIOS", 1300, 520, 66, BLANCO)
    # like, suscríbete, regad las plantas
    P.fondo(553.33, 557.65)
    P.girasol("8535", 553.33, 557.65, "der")
    P.meme("8495_011", 553.33, 557.65, 700, 470, ancho=1200, lufs=-24)
    P.texto(palabra("regad", 555.3), 557.65, "¡REGAD VUESTRAS PLANTAS!", 700, 820, 76, VERDE)
    # hasta la próxima: apretón de manos
    P.fondo(557.65, T_TOTAL)
    P.capa(557.65, T_TOTAL, girasol_img("1579", 1300), M.desliza((W / 2, H + 700), (W / 2 - 200, 1160)), z=20)
    P.texto(557.7, T_TOTAL, "¡HASTA LA PRÓXIMA!", 1220, 320, 110, AMARILLO)
    P.sfx(557.65, "sfx_69_musica_final_feliz", -21)


def musica(P):
    """Una canción por parte, con fundidos de 1,5 s; ninguna se repite seguida ni se corta en seco.
    (t0, t1, archivo, segundo de inicio en la canción, lufs, fundido entrada, fundido salida)"""
    m = MUS
    P.musica += [
        (1.66, 41.2, m / "mii-channel-light-music-remix.opus", 0.0, -25, 0.4, 2.0),     # intro (animada)
        # 41,2 - 60,8: pantalla blanca, sin música (lo dice la narración)
        (60.8, 92.6, m / "nintendo-dsi-shop-theme.opus", 0.0, -26, 1.5, 1.5),          # resto intro + carpeta
        (91.1, 165.5, m / "shop-miitomo.opus", 0.0, -26, 1.5, 2.0),                      # Angry Plants
        # 164 - 171: "música épica" (efecto de Dark Souls)
        (170.5, 231.8, m / "lost-woods-zelda.opus", 0.0, -26, 1.5, 1.5),                 # anuncios
        (230.3, 309.4, m / "spongebob-song.opus", 0.0, -27, 1.5, 1.5),                   # juntar plantas
        (307.9, 377.3, m / "wii-party-soundtrack-3.opus", 0.0, -24, 1.5, 1.0),           # sandbox arriba (explosiones)
        # 377 - 382,8: "este juego no tiene sonido": silencio
        (382.7, 398.3, m / "wii-party-soundtrack-3.opus", 69.4, -24, 0.3, 1.5),          # vuelve la misma (es la misma parte)
        (396.8, 504.3, m / "mii-channel-light-music-remix.opus", 42.0, -25, 1.5, 1.5),   # sandbox de lado (bomba)
        (502.8, T_TOTAL, m / "nintendo-dsi-shop-theme.opus", 35.0, -26, 1.5, 2.5),       # ranking y despedida
    ]


def construir():
    P = Plan()
    for sec in (intro, carpeta, angry, juntar, arriba, lado, ranking, musica):
        sec(P)
    # subtítulos (con las zonas donde suben arriba)
    subs = M.capas_subtitulos(NAR["clausulas"], 0, T_TOTAL)
    for c in subs:
        for a, b, y in P.subs_y:
            if a - 0.05 <= c.t0 < b:
                k = min(1.0, (W - 160) / c.fuente.img.width)
                if callable(y):
                    base = M.pop(W / 2, 0, k * 0.85, entra=0.12, sale=0.0)

                    def f(lt, d, base=base, y=y, t0=c.t0):
                        x, _, sc, al = base(lt, d)
                        return x, y(t0 + lt), sc, al
                    c.anim = f
                else:
                    c.anim = M.pop(W / 2, y, k, entra=0.12, sale=0.0)
    P.C += subs
    return P


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde", type=float, default=0.0)
    ap.add_argument("--hasta", type=float, default=None)
    ap.add_argument("--salida", default=str(BASE / "render" / "peores_copias_pvz.mp4"))
    ap.add_argument("--preset", default="medium")
    a = ap.parse_args()
    hasta = a.hasta or T_TOTAL
    P = construir()
    trabajo = BASE / "trabajo"
    audio = trabajo / f"mezcla_{a.desde:.0f}_{hasta:.0f}.wav"
    print(f"capas: {len(P.C)}  sonidos: {len(P.S)}  música/juego: {len(P.musica)}  PvZ real: {P.pvz_real:.1f} s")
    M.mezclar(trabajo / "voz.wav", P.S, P.musica, a.desde, hasta, audio)
    M.renderizar(P.C, a.desde, hasta, a.salida, audio=audio, preset=a.preset)
    cat = M.catalogo()[0]
    usados = {}
    for mid in P.memes:
        usados[mid] = {"descripcion": cat[mid]["descripcion"], "riesgo_copyright": cat[mid]["riesgo_copyright"]}
    info = {"memes": usados, "repetidos": sorted({m for m in P.memes if P.memes.count(m) > 1}),
            "pvz_real_segundos": round(P.pvz_real, 1), "duracion": hasta - a.desde}
    (trabajo / "montaje_usados.json").write_text(json.dumps(info, indent=1, ensure_ascii=False))
    print("hecho", a.salida, json.dumps({k: v for k, v in info.items() if k != "memes"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
