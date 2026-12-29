"""Motor de montaje: compone capas fotograma a fotograma (numpy/PIL) y mezcla el audio con ffmpeg.

Una capa = intervalo [t0, t1) + fuente (devuelve una imagen RGBA/RGB para un tiempo local)
+ animación (devuelve cx, cy, escala, alfa para un tiempo local). Los vídeos se leen en
streaming con ffmpeg (solo hacia delante), así la memoria no crece con la duración.
"""
import json
import math
import re
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = Path(__file__).resolve().parent.parent
W, H, FPS = 1920, 1080, 30
FUENTE_TXT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"


# ---------------------------------------------------------------- utilidades
def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


@lru_cache(maxsize=64)
def fuente(tam):
    return ImageFont.truetype(FUENTE_TXT, tam)


def probe_dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]).strip())


# ---------------------------------------------------------------- fuentes de imagen
class Video:
    """Lee un tramo [ini, fin] de un vídeo a 30 fps ya escalado a `tam` (ancho, alto).

    tmap(lt) -> segundo de la fuente (permite cámara lenta, congelar, acelerar).
    Solo admite peticiones no decrecientes en tiempo (lo normal en un render).
    """

    def __init__(self, path, ini, fin, tam, crop=None, alfa=False, tmap=None, ajuste="cubrir", filtro=None):
        self.path, self.ini, self.fin = str(path), ini, fin
        self.w, self.h = tam
        self.alfa = alfa
        self.tmap = tmap or (lambda lt: ini + lt)
        self.ajuste, self.crop, self.filtro = ajuste, crop, filtro
        self.proc, self.idx, self.ultimo = None, -1, None
        self.nc = 4 if alfa else 3

    def _abrir(self):
        vf = []
        if self.crop:
            vf.append(f"crop={self.crop}")
        if self.ajuste == "cubrir":
            vf.append(f"scale={self.w}:{self.h}:force_original_aspect_ratio=increase,crop={self.w}:{self.h}")
        elif self.ajuste == "contener":
            vf.append(f"scale={self.w}:{self.h}:force_original_aspect_ratio=decrease,"
                      f"pad={self.w}:{self.h}:(ow-iw)/2:(oh-ih)/2:color=black@0")
        else:
            vf.append(f"scale={self.w}:{self.h}")
        if self.filtro:
            vf.append(self.filtro)
        vf.append(f"fps={FPS}")
        vf.append("format=rgba" if self.alfa else "format=rgb24")
        dec = ["-c:v", "libvpx-vp9"] if self.path.endswith(".webm") and self.alfa else []
        cmd = ["ffmpeg", "-v", "error", "-ss", f"{self.ini:.3f}", "-t", f"{self.fin - self.ini + 0.2:.3f}", *dec,
               "-i", self.path, "-vf", ",".join(vf), "-an", "-f", "rawvideo", "-"]
        self.proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.tam_frame = self.w * self.h * self.nc

    def __call__(self, lt):
        src = min(max(self.tmap(lt), self.ini), self.fin)
        i = int(round((src - self.ini) * FPS))
        if self.proc is None:
            self._abrir()
        while self.idx < i:
            buf = self.proc.stdout.read(self.tam_frame)
            if len(buf) < self.tam_frame:
                break
            self.ultimo = np.frombuffer(buf, np.uint8).reshape(self.h, self.w, self.nc)
            self.idx += 1
        if self.ultimo is None:
            return Image.new("RGBA", (self.w, self.h), (0, 0, 0, 255))
        return Image.fromarray(self.ultimo, "RGBA" if self.alfa else "RGB")

    def cerrar(self):
        if self.proc:
            self.proc.kill()
            self.proc = None


class VideoMem(Video):
    """Como Video, pero carga el tramo entero en memoria la primera vez: admite cualquier orden de
    tiempos (cámara lenta que vuelve atrás, ping-pong, bucle). bucle: None | "bucle" | "pingpong"
    (el tiempo de la fuente que sale de [ini, fin] se repite en vez de quedarse en el último fotograma)."""

    def __init__(self, *a, bucle=None, **k):
        super().__init__(*a, **k)
        self.bucle, self.frames = bucle, None

    def _cargar(self):
        self._abrir()
        self.frames = []
        while True:
            buf = self.proc.stdout.read(self.tam_frame)
            if len(buf) < self.tam_frame:
                break
            self.frames.append(np.frombuffer(buf, np.uint8).reshape(self.h, self.w, self.nc))
        self.proc.kill()
        self.proc = None

    def __call__(self, lt):
        if self.frames is None:
            self._cargar()
        n = len(self.frames)
        if n == 0:
            return Image.new("RGBA", (self.w, self.h), (0, 0, 0, 255))
        i = int(round((self.tmap(lt) - self.ini) * FPS))
        if self.bucle == "bucle":
            i %= n
        elif self.bucle == "pingpong" and n > 1:
            i %= 2 * n - 2
            i = i if i < n else 2 * n - 2 - i
        i = min(max(i, 0), n - 1)
        return Image.fromarray(self.frames[i], "RGBA" if self.alfa else "RGB")

    def cerrar(self):
        super().cerrar()
        self.frames = None


class Fija:
    def __init__(self, img):
        self.img = img

    def __call__(self, lt):
        return self.img

    def cerrar(self):
        pass


def imagen(path, alto=None, ancho=None, desenfoque=0):
    im = Image.open(path).convert("RGBA")
    if alto:
        im = im.resize((round(im.width * alto / im.height), alto), Image.LANCZOS)
    elif ancho:
        im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    if desenfoque:
        im = im.filter(ImageFilter.GaussianBlur(desenfoque))
    return Fija(im)


def color(rgb, tam=(W, H)):
    f = Fija(Image.new("RGBA", tam, (*rgb, 255)))
    f.liso = True            # color liso (para detectar pantallas vacías)
    return f


def rotulo(texto, tam=120, relleno=(255, 255, 255), borde=(0, 0, 0), grosor=10, fondo=None, pad=30, rot=0):
    f = fuente(tam)
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    x0, y0, x1, y1 = [int(round(v)) for v in d0.multiline_textbbox((0, 0), texto, font=f, stroke_width=grosor, align="center")]
    pad = int(pad)
    im = Image.new("RGBA", (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if fondo:
        d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=pad, fill=fondo)
    d.multiline_text((pad - x0, pad - y0), texto, font=f, fill=relleno, stroke_width=grosor, stroke_fill=borde,
                     align="center")
    if rot:
        im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    f = Fija(im)
    f.texto = texto          # para las revisiones automáticas (etiqueta que repite el subtítulo)
    return f


def recuadro(w, h, color=(255, 40, 40), grosor=10):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((grosor // 2, grosor // 2, w - grosor // 2, h - grosor // 2), radius=18,
                                         outline=(*color, 255), width=grosor)
    return Fija(im)


# ---------------------------------------------------------------- animaciones
def quieto(cx=W / 2, cy=H / 2, s=1.0, a=1.0):
    return lambda lt, d: (cx, cy, s, a)


def pop(cx=W / 2, cy=H / 2, s=1.0, entra=0.25, sale=0.15):
    """Aparece rebotando y se va encogiendo."""
    def f(lt, d):
        if lt < entra:
            x = lt / entra
            k = 0.5 + 0.62 * ease_out(x) - 0.12 * math.sin(math.pi * x) * (x > 0.6)
            a = min(1, x * 2.5)
        else:
            k, a = 1.0, 1.0
        if d - lt < sale:
            y = (d - lt) / sale
            k *= 0.7 + 0.3 * y
            a = min(a, y)
        return cx, cy, s * k, a
    return f


def desliza(desde, hasta, s=1.0, t=0.35, sale=0.25, hacia=None):
    """Entra deslizando desde `desde` a `hasta` (cx, cy); opcionalmente sale hacia `hacia`."""
    def f(lt, d):
        x = ease_out(lt / t)
        cx = desde[0] + (hasta[0] - desde[0]) * x
        cy = desde[1] + (hasta[1] - desde[1]) * x
        if hacia and d - lt < sale:
            y = 1 - (d - lt) / sale
            y = y * y
            cx += (hacia[0] - hasta[0]) * y
            cy += (hacia[1] - hasta[1]) * y
        return cx, cy, s, 1.0
    return f


def zoom(s0, s1, cx0=W / 2, cy0=H / 2, cx1=None, cy1=None, curva=ease_in_out, fundido=0.0):
    cx1 = cx0 if cx1 is None else cx1
    cy1 = cy0 if cy1 is None else cy1

    def f(lt, d):
        x = curva(lt / d) if d > 0 else 1
        a = 1.0
        if fundido:
            a = min(1, lt / fundido, (d - lt) / fundido)
        return cx0 + (cx1 - cx0) * x, cy0 + (cy1 - cy0) * x, s0 + (s1 - s0) * x, a
    return f


def golpe(base, t_golpe, fuerza=0.08, dur=0.25):
    """Añade un 'punch' de zoom en t_golpe (local) a otra animación."""
    def f(lt, d):
        cx, cy, s, a = base(lt, d)
        x = lt - t_golpe
        if 0 <= x < dur:
            s *= 1 + fuerza * math.sin(math.pi * x / dur) * (1 - x / dur) * 2
        return cx, cy, s, a
    return f


def temblor(base, t_ini, dur=0.4, px=18):
    def f(lt, d):
        cx, cy, s, a = base(lt, d)
        x = lt - t_ini
        if 0 <= x < dur:
            k = px * (1 - x / dur)
            cx += k * math.sin(x * 97)
            cy += k * math.cos(x * 71)
        return cx, cy, s, a
    return f


def fundido(base, entra=0.0, sale=0.0):
    def f(lt, d):
        cx, cy, s, a = base(lt, d)
        if entra:
            a *= min(1, lt / entra)
        if sale:
            a *= min(1, max(0, (d - lt) / sale))
        return cx, cy, s, a
    return f


# ---------------------------------------------------------------- capas y composición
class Capa:
    def __init__(self, t0, t1, fuente, anim=None, z=0, nombre="", efecto=None):
        self.t0, self.t1, self.fuente, self.z, self.nombre = t0, t1, fuente, z, nombre
        self.anim = anim or quieto()
        self.efecto = efecto      # función (PIL img, lt) -> img (p. ej. blanco y negro)


def pegar(lienzo, img, cx, cy, s, a):
    """Pega img (escalada s, centrada en cx, cy) recortando antes de escalar (barato con zoom grande)."""
    if a <= 0.003 or s <= 0.001:
        return
    iw, ih = img.size
    tw, th = iw * s, ih * s
    x0, y0 = cx - tw / 2, cy - th / 2
    # intersección con el lienzo
    ix0, iy0 = max(0, x0), max(0, y0)
    ix1, iy1 = min(W, x0 + tw), min(H, y0 + th)
    if ix1 - ix0 < 1 or iy1 - iy0 < 1:
        return
    sx0, sy0 = (ix0 - x0) / s, (iy0 - y0) / s
    sx1, sy1 = (ix1 - x0) / s, (iy1 - y0) / s
    dw, dh = int(round(ix1 - ix0)), int(round(iy1 - iy0))
    if dw < 1 or dh < 1:
        return
    trozo = img.resize((dw, dh), Image.BICUBIC, box=(sx0, sy0, sx1, sy1))
    pos = (int(round(ix0)), int(round(iy0)))
    if trozo.mode == "RGBA":
        if a < 1:
            al = trozo.getchannel("A").point(lambda v: int(v * a))
            trozo.putalpha(al)
        lienzo.alpha_composite(trozo, pos)
    else:
        if a < 1:
            fondo = lienzo.crop((pos[0], pos[1], pos[0] + dw, pos[1] + dh))
            trozo = Image.blend(fondo.convert("RGB"), trozo, a).convert("RGBA")
        else:
            trozo = trozo.convert("RGBA")
        lienzo.paste(trozo, pos)


def componer(capas, t):
    lienzo = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    for c in sorted((c for c in capas if c.t0 <= t < c.t1), key=lambda c: c.z):
        lt, d = t - c.t0, c.t1 - c.t0
        img = c.fuente(lt)
        if c.efecto:
            img = c.efecto(img, lt)
        cx, cy, s, a = c.anim(lt, d)
        pegar(lienzo, img, cx, cy, s, a)
    return lienzo.convert("RGB")


def blanco_negro(img, lt):
    g = img.convert("L")
    return g.convert("RGBA") if img.mode == "RGBA" and False else Image.merge(img.mode, [g] * 3 + ([img.getchannel("A")] if img.mode == "RGBA" else []))


def renderizar(capas, t_ini, t_fin, salida, audio=None, crf=18, preset="medium"):
    n = int(round((t_fin - t_ini) * FPS))
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-"]
    if audio:
        cmd += ["-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    cmd += ["-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-movflags", "+faststart", "-shortest", str(salida)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        t = t_ini + i / FPS
        p.stdin.write(componer(capas, t).tobytes())
        for c in capas:      # libera lectores que ya pasaron
            if c.t1 < t - 0.5 and hasattr(c.fuente, "cerrar"):
                c.fuente.cerrar()
        if i % 150 == 0:
            print(f"  {t:6.1f}s / {t_fin:.1f}s", flush=True)
    p.stdin.close()
    p.wait()
    for c in capas:
        c.fuente.cerrar()


# ---------------------------------------------------------------- subtítulos
CLAVE = {"copia", "copias", "virus", "zombis", "zombi", "bomba", "blanca", "móvil", "fantasma", "ruso", "susto",
         "gigante", "anuncio", "anuncios", "plantas", "girasol", "carpeta", "juegos", "TNT", "Dave", "guisantes",
         "pistolas", "explosión", "nota", "nueve", "dos", "cinco", "siete", "marcapasos", "corazón", "zongirasol"}


FUNCION = {"y", "e", "o", "u", "ni", "que", "de", "del", "a", "al", "en", "con", "por", "para", "sin", "el", "la", "los",
           "las", "lo", "un", "una", "unos", "unas", "mi", "mis", "tu", "su", "se", "me", "te", "le", "les", "nos", "os",
           "es", "pero", "como", "si", "cuando", "porque", "muy", "tan", "ha", "he", "has", "han", "hay"}
SUB_MAX_CAR = 30


def _limpia(w):
    return re.sub(r"[^\wáéíóúüñ]", "", w.lower())


def trozos_subtitulos(clausulas, min_pal=3, max_pal=6, max_car=SUB_MAX_CAR):
    """Frases de 3-6 palabras: las cláusulas muy cortas se juntan con la siguiente si van seguidas, y
    nunca se corta después de una palabra de enlace ("uno," + "Y ahora llega lo" -> mal)."""
    # 1) bloques de habla: cláusulas unidas si la pausa entre ellas es corta
    bloques, cur = [], []
    for c in clausulas:
        ws = [dict(w) for w in c["palabras"]]
        if cur and ws[0]["ini"] - cur[-1]["fin"] < 0.45:
            cur += ws
        else:
            if cur:
                bloques.append(cur)
            cur = ws
    if cur:
        bloques.append(cur)
    out = []
    for ws in bloques:
        n = len(ws)
        if n <= max_pal and len(" ".join(w["w"] for w in ws)) <= max_car:
            out.append(ws)
            continue
        # 2) programación dinámica: trozos de min..max palabras con el mejor corte
        INF = 1e9
        best = [INF] * (n + 1)
        prev = [0] * (n + 1)
        best[0] = 0
        for j in range(1, n + 1):
            for i in range(max(0, j - max_pal), j):
                g = ws[i:j]
                txt = " ".join(w["w"] for w in g)
                if len(txt) > max_car and j - i > 1:
                    continue
                c = best[i] + 1.0
                k = j - i
                if k < min_pal:
                    c += 3.0 * (min_pal - k)
                c += 0.15 * abs(k - 4.5)
                ult = g[-1]["w"]
                if j < n:
                    if ult[-1] in ".!?»" or ult.endswith("..."):
                        c -= 4.0
                    elif ult[-1] in ",;:":
                        c -= 1.5
                    elif _limpia(ult) in FUNCION:
                        c += 6.0
                    pausa = ws[j]["ini"] - g[-1]["fin"]
                    c -= min(pausa, 0.5) * 4
                if any(w["w"][-1] in ".!?" for w in g[:-1]):
                    c += 8.0              # no mezclar el final de una frase con el principio de otra
                if c < best[j]:
                    best[j], prev[j] = c, i
        cortes, j = [], n
        while j > 0:
            cortes.append((prev[j], j))
            j = prev[j]
        for i, j in reversed(cortes):
            out.append(ws[i:j])
    subs = []
    for i, g in enumerate(out):
        ini = g[0]["ini"]
        fin = g[-1]["fin"]
        sig = out[i + 1][0]["ini"] if i + 1 < len(out) else fin + 0.4
        fin = min(sig, fin + 0.4)
        subs.append((ini, fin, [x["w"] for x in g]))
    return subs


def es_clave(w):
    limpio = re.sub(r"[^\wáéíóúüñÁÉÍÓÚÜÑ]", "", w)
    return (len(limpio) >= 2 and limpio.isupper()) or limpio.lower() in {k.lower() for k in CLAVE}


@lru_cache(maxsize=512)
def img_subtitulo(palabras, tam=84):
    f = fuente(tam)
    esp = f.getlength(" ")
    largos = [f.getlength(w) for w in palabras]
    ancho = int(sum(largos) + esp * (len(palabras) - 1)) + 60
    alto = tam + 64
    im = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    sombra = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    ds, d = ImageDraw.Draw(sombra), ImageDraw.Draw(im)
    x = 30
    for w, l in zip(palabras, largos):
        ds.text((x + 5, 29), w, font=f, fill=(0, 0, 0, 170), stroke_width=12, stroke_fill=(0, 0, 0, 170))
        x += l + esp
    sombra = sombra.filter(ImageFilter.GaussianBlur(5))
    x = 30
    for w, l in zip(palabras, largos):
        col = (255, 225, 53) if es_clave(w) else (255, 255, 255)
        d.text((x, 24), w, font=f, fill=col, stroke_width=11, stroke_fill=(0, 0, 0))
        x += l + esp
    return Image.alpha_composite(sombra, im)


SUB_Y = H - 110


def capas_subtitulos(clausulas, t_ini, t_fin, y=SUB_Y, z=100):
    capas = []
    for ini, fin, pal in trozos_subtitulos(clausulas):
        if fin <= t_ini or ini >= t_fin:
            continue
        im = img_subtitulo(tuple(pal))
        c = Capa(ini, fin, Fija(im), quieto(W / 2, y), z=z, nombre="sub")
        c.palabras = list(pal)
        capas.append(c)
    return capas


# ---------------------------------------------------------------- audio
@lru_cache(maxsize=None)
def lufs(path):
    out = subprocess.run(["ffmpeg", "-v", "info", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", out)
    v = float(m[-1]) if m else -20.0
    return v if v > -70 else -20.0


def mezclar(voz, sonidos, musica, t_ini, t_fin, salida, ducking=True):
    """sonidos: [(t, archivo, lufs_objetivo, ini_fuente, dur)]
    musica: [(t0, t1, archivo, ini_fuente, lufs_objetivo, fade_in, fade_out)]"""
    dur = t_fin - t_ini
    ent, fil, mus, efx = ["-i", str(voz)], [], [], []
    fil.append(f"[0:a]atrim={t_ini}:{t_fin},asetpts=PTS-STARTPTS,aresample=48000,"
               "aformat=channel_layouts=stereo,asplit=2[voz][llave]")
    k = 1
    for (t0, t1, arch, ini, obj, fi, fo) in musica:
        a, b = max(t0, t_ini), min(t1, t_fin)
        if b <= a:
            continue
        g = obj - lufs(arch)
        off = ini + (a - t0)
        ent += ["-i", str(arch)]
        largo = t1 - t0
        fil.append(f"[{k}:a]atrim={off}:{off + (b - a)},asetpts=PTS-STARTPTS,aresample=48000,"
                   f"aformat=channel_layouts=stereo,volume={g:.2f}dB,"
                   f"afade=t=in:st={max(0, t0 - a)}:d={fi}:curve=tri,"
                   f"afade=t=out:st={max(0, (t1 - fo) - a)}:d={fo},"
                   f"adelay={int((a - t_ini) * 1000)}:all=1[m{k}]")
        mus.append(f"[m{k}]")
        k += 1
    for (t, arch, obj, ini, d) in sonidos:
        if not (t_ini - (d or 5) < t < t_fin):
            continue
        g = obj - lufs(arch)
        ent += ["-i", str(arch)]
        tr = f"atrim={ini}:{ini + d}," if d else (f"atrim=start={ini}," if ini else "")
        fil.append(f"[{k}:a]{tr}asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                   f"volume={g:.2f}dB,afade=t=out:st={max(0, (d or 30) - 0.06)}:d=0.06,"
                   f"adelay={int(max(0, t - t_ini) * 1000)}:all=1[e{k}]")
        efx.append(f"[e{k}]")
        k += 1
    if mus:
        fil.append(f"{''.join(mus)}amix=inputs={len(mus)}:normalize=0:duration=longest[mu]")
        if ducking:
            fil.append("[mu][llave]sidechaincompress=threshold=0.03:ratio=8:attack=40:release=450:makeup=1[mud]")
        else:
            fil.append("[mu]anull[mud]")
            fil.append("[llave]anullsink")
        cola = ["[voz]", "[mud]"] + efx
    else:
        fil.append("[llave]anullsink")
        cola = ["[voz]"] + efx
    fil.append(f"{''.join(cola)}amix=inputs={len(cola)}:normalize=0:duration=first,"
               f"alimiter=limit=0.84:attack=3:release=60:level=false,atrim=0:{dur}[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(fil), "-map", "[out]",
                    "-c:a", "pcm_s16le", "-ar", "48000", str(salida)], check=True)


# ---------------------------------------------------------------- catálogo
@lru_cache(maxsize=1)
def catalogo():
    c = json.loads((BASE / "catalogo.json").read_text())
    return {k["id"]: k for k in c["clips"]}, {s["id"]: s for s in c["sonidos"]}


def meme(mid, alto=None, ancho=None, ini=0.0, dur=None, bucle=False, crop=None):
    """Fuente para un meme del catálogo: PNG, vídeo normal o vídeo con chroma (alfa)."""
    k = catalogo()[0][mid]
    if k["tipo"] == "imagen":
        return imagen(BASE / k["archivo"], alto=alto, ancho=ancho), k
    verde = k.get("es_verde") and k.get("archivo_chroma")
    path = BASE / (k["archivo_chroma"] if verde else k["archivo"])
    w0, h0 = k["ancho"], k["alto"]
    if crop:
        w0, h0 = [int(v) for v in crop.split(":")[:2]]
    if alto:
        tam = (round(w0 * alto / h0) // 2 * 2, alto // 2 * 2)
    else:
        ancho = ancho or w0
        tam = (ancho // 2 * 2, round(h0 * ancho / w0) // 2 * 2)
    d = dur or k["duracion"]
    if bucle:              # la capa dura más que el meme: se repite en bucle, nunca se queda congelado
        return VideoMem(path, ini, min(k["duracion"], ini + d), tam, alfa=bool(verde), ajuste="estirar",
                        bucle="bucle", crop=crop), k
    return Video(path, ini, min(k["duracion"], ini + d), tam, alfa=bool(verde), ajuste="estirar", crop=crop), k
