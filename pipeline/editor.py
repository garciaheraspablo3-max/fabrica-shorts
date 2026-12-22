"""Monta el Short: recorte vertical 9:16, logo, subtítulos sincronizados, recortes/memes, sonidos y música.

Uso:  python pipeline/editor.py --trabajo trabajo [--salida trabajo/short.mp4]
Necesita en trabajo/: plan.json (guion.py), voz.json (voz.py) y recursos.json (recursos.py).
Escribe el MP4 (H.264 + AAC, 1080x1920, 30 fps) y trabajo/montaje.json con tiempos y problemas.
"""
from __future__ import annotations

import argparse
import re
import sys
import textwrap
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline import camara
from pipeline.planos import t_escalado, construir_capas, construir_planos, rellenar_huecos, sfx_automaticos
from pipeline.comun import canal as cfg_canal
from pipeline.comun import cargar_ajustes, ejecutar, guardar_json, leer_json, log
from pipeline.inspeccion import area_util, inspeccionar

PUNTUACION = (".", ",", ";", ":", "!", "?", "…")


# ------------------------------------------------------------------ tiempos ---

def calcular_tiempos(plan: dict, voz: dict | None, aj: dict) -> list[dict]:
    """Duración real de cada escena. Si la voz no cabe, se alarga el corte del clip (la voz no se toca)."""
    v = aj["voz"]
    por_indice = {e["indice"]: e for e in (voz or {}).get("escenas", [])}
    if (voz or {}).get("motor") == "usuario":
        # voz grabada por el usuario: el vídeo sigue a la voz, sin huecos (cada escena dura lo que su trozo de voz).
        # Las horas t= del guion (sonidos, memes) se escalan a la nueva duración de su escena.
        t, out = 0.0, []
        n = len(plan["escenas"])
        intro_s = float(aj.get("intro", {}).get("duracion_s", 3.0))
        for k, e in enumerate(plan["escenas"]):
            planificada = e["fin"] - e["inicio"]
            dur = por_indice.get(e["indice"], {}).get("duracion", 0.0) or planificada
            if k == n - 1:
                dur += 0.6      # un poco de aire al final
            out.append({"indice": e["indice"], "t0": round(t, 3), "dur": round(dur, 3), "cola": camara.DURACION_TRANSICION if k < n - 1 else 0.0,
                        "planificada": planificada, "voz": por_indice.get(e["indice"], {}).get("duracion", 0.0),
                        "alargada_s": 0.0, "necesaria": dur, "escala_t": round(dur / planificada, 4) if planificada else 1.0,
                        "palabras": por_indice.get(e["indice"], {}).get("palabras", [])})
            if k == 0 and planificada > intro_s + 0.5 and dur > intro_s + 0.5:
                # la intro (campo + planta) dura lo mismo siempre: lo que el guion pone dentro de ella no se mueve
                out[-1]["fijo_s"] = intro_s
            t += dur
        return out
    t, out = 0.0, []
    for e in plan["escenas"]:
        planificada = e["fin"] - e["inicio"]
        dv = por_indice.get(e["indice"], {}).get("duracion", 0.0)
        necesaria = dv + v["retraso_inicio_s"] + v["margen_final_s"] if dv else 0.0
        dur = max(planificada, necesaria)
        if e["indice"] == 0:
            dur = max(dur, float(aj.get("ritmo", {}).get("primer_corte_s", 0)))   # plano largo inicial
        cola = camara.DURACION_TRANSICION if e["indice"] < len(plan["escenas"]) - 1 else 0.0
        out.append({"indice": e["indice"], "t0": round(t, 3), "dur": round(dur, 3), "cola": cola, "planificada": planificada,
                    "voz": dv, "alargada_s": round(max(0.0, dur - planificada), 3), "necesaria": necesaria})
        t += dur
    # si unas escenas se alargaron, las que tienen aire de sobra (su voz acaba antes) se acortan para no pasar de DURACION
    exceso = t - (plan.get("duracion") or t)
    minimo_primera = float(aj.get("ritmo", {}).get("primer_corte_s", 0))
    for x in sorted(out, key=lambda x: -(x["dur"] - max(x["necesaria"], 3.5))):
        if exceso <= 0.01:
            break
        suelo = max(x["necesaria"], 3.5, minimo_primera if x["indice"] == 0 else 0.0)
        quita = min(exceso, max(0.0, x["dur"] - suelo))
        if quita > 0:
            x["dur"] = round(x["dur"] - quita, 3)
            x["acortada_s"] = round(quita, 3)
            exceso -= quita
    t = 0.0
    for x in out:
        x["t0"] = round(t, 3)
        x["alargada_s"] = round(max(0.0, x["dur"] - x["planificada"]), 3)
        t += x["dur"]
    return out


# ------------------------------------------------------------------ vídeo ---
def _par(x: float) -> int:
    return int(round(x / 2) * 2)


def geometria(encuadre: str, aw: int, ah: int, planta: dict | None, ex: float, W: int, H: int):
    """Filtros del encuadre y centro de la planta en el lienzo W x H (normalizado), o None si no se conoce."""
    px = planta["x"] if planta else None
    py = planta["y"] if planta else None
    if encuadre == "general":
        gw = _par(aw * 0.60)
        gx0 = int(aw * 0.22)
        fh = _par(ah * W / gw)
        y0 = (H - fh) // 2
        f = (f"split[g1][g2];[g2]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},scale={W // 4}:{H // 4},boxblur=4:2,"
             f"scale={W}:{H},eq=brightness=-0.10:saturation=0.8[bg];[g1]crop={gw}:{ah}:{gx0}:0,scale={W}:{fh},setsar=1[fg];[bg][fg]overlay=0:{y0}")
        centro = None if px is None else (max(0.05, min(0.95, (px * aw - gx0) / gw)), (y0 + py * fh) / H)
        return f, centro
    ww = _par(ah * W / H)
    if px is None:
        x0 = (0.6 if encuadre == "lateral" else ex) * (aw - ww)
    else:
        x0 = px * aw - (0.3 if encuadre == "lateral" else 0.5) * ww
    x0 = int(max(0, min(aw - ww, x0)))
    f = f"crop={ww}:{ah}:{x0}:0,scale={W}:{H}:flags=lanczos,setsar=1"
    centro = None if px is None else (max(0.1, min(0.9, (px * aw - x0) / ww)), max(0.1, min(0.9, py)))
    return f, centro


def inicio_fuente(ci: dict, desplazamiento: float, largo: float) -> float:
    """Segundo del clip donde empieza un plano. Sin pausas: continuo desde el inicio de la escena. Si el clip tenía pantallas de
    pausa/menú, solo se usan sus trozos limpios (ci['segmentos']), repartidos entre los planos."""
    segs = ci.get("segmentos")
    if not segs:
        return round(ci["inicio"] + desplazamiento, 3)
    total = sum(b - a for a, b in segs)
    pos = desplazamiento % total
    for a, b in segs:
        if pos <= b - a + 1e-9:
            ini = a + pos
            return round(max(a, min(ini, b - largo)), 3)
        pos -= b - a
    return round(segs[0][0], 3)


def renderizar_plano(p: dict, e: dict, ci: dict, rutas: dict, ajustes: dict, canal: dict, destino: Path, problemas: list) -> dict:
    """Un plano = un trozo continuo del clip de la escena, con su encuadre y su movimiento de cámara. Sin superposiciones (van al final)."""
    W, H, FPS = ajustes["video"]["ancho"], ajustes["video"]["alto"], ajustes["video"]["fps"]
    dur, cola = p["dur"], p["cola"]
    largo = dur + cola
    clip = e.get("clip")
    ruta_clip = rutas.get(clip["archivo"]) if clip else None
    sin_clip = not ruta_clip
    if e.get("clip2") and ruta_clip and rutas.get(e["clip2"]["archivo"]) and ci.get("segundo"):
        return renderizar_partida(p, e, ci, rutas, ajustes, destino, problemas)
    entradas, filtros = [], []
    centro_planta = None
    inicio = None
    if sin_clip:
        entradas += ["-f", "lavfi", "-t", f"{largo}", "-i", f"color=c=0x16213e:s={W}x{H}:r={FPS}"]
        filtros.append("[0:v]setsar=1,format=yuv420p[base]")
        area = None
    else:
        aw, ah, ax, ay = ci["area"]
        area = ci["area"]
        inicio = inicio_fuente(ci, p["t0"] - p["t0_escena"], largo + 0.5)
        entradas += ["-ss", f"{inicio}", "-t", f"{largo + 0.5:.3f}", "-i", ruta_clip]
        geo, centro_planta = geometria(p["encuadre"], aw, ah, ci.get("planta"), canal.get("encuadre_x", 0.5), W, H)
        filtros.append(f"[0:v]fps={FPS},tpad=stop_mode=clone:stop_duration={largo + 1},crop={aw}:{ah}:{ax}:{ay},{geo}[base]")
    cam = camara.filtro_camara(largo, p["movimiento"], p["zooms"], centro_planta, FPS, W, H, slides=p.get("slides"))
    filtros.append(f"[base]{cam}[cam]" if cam else "[base]null[cam]")
    filtros.append("[cam]format=yuv420p[v]")
    salida = destino / f"plano_{p['indice']:02d}.mp4"
    script = destino / f"plano_{p['indice']:02d}.filtro"
    script.write_text(";\n".join(filtros))
    ejecutar(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex_script", script, "-map", "[v]", "-an",
              "-t", f"{largo}", "-r", FPS, "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", salida])
    if ruta_clip:
        disponible = inspeccionar(ruta_clip)["duracion"] - inicio
        if disponible < largo - 0.05:
            problemas.append({"nivel": "aviso", "msg": f"Plano {p['indice']} ({e['nombre']}): el clip solo tiene {max(disponible, 0):.1f}s desde {inicio} "
                                                       f"y hacen falta {largo:.1f}s; se congela el último fotograma."})
    return {"archivo": str(salida), "sin_clip": sin_clip, "area": area, "centro_planta": centro_planta,
            "clip": (clip["archivo"] if clip else None), "tramo": ([inicio, round(inicio + largo, 2)] if inicio is not None else None)}


def renderizar_partida(p: dict, e: dict, ci: dict, rutas: dict, ajustes: dict, destino: Path, problemas: list) -> dict:
    """Pantalla partida: el clip de la escena en la mitad izquierda y 'clip2' en la derecha, con una línea en medio.
    Ocupan la parte de arriba (ajustes['partida']['alto']); debajo queda un fondo liso para el dibujo del estilo (chat)."""
    W, H, FPS = ajustes["video"]["ancho"], ajustes["video"]["alto"], ajustes["video"]["fps"]
    cfg = ajustes.get("partida") or {}
    alto, fondo = _par(cfg.get("alto", H)), str(cfg.get("fondo", "#0B141A")).lstrip("#")
    largo = p["dur"] + p["cola"]
    entradas, filtros, tramos = [], [], []
    for k, (nombre, c) in enumerate(((e["clip"]["archivo"], ci), (e["clip2"]["archivo"], ci["segundo"]))):
        aw, ah, ax, ay = c["area"]
        ini = round(c["inicio"] + p["t0"] - p["t0_escena"], 3)
        disponible = inspeccionar(rutas[nombre])["duracion"] - ini
        if disponible < largo - 0.05:
            problemas.append({"nivel": "aviso", "msg": f"Plano {p['indice']} ({e['nombre']}): {nombre} solo tiene {max(disponible, 0):.1f}s y hacen falta {largo:.1f}s; se congela el último fotograma."})
        zoom = float(cfg.get("zoom", 1.0))
        ch = _par(ah / zoom)
        cw = _par(ch * (W / 2) / alto)
        f = c.get("planta") or {"x": 0.5, "y": 0.5}
        x0, y0 = int(max(0, min(aw - cw, f["x"] * aw - cw / 2))), int(max(0, min(ah - ch, f["y"] * ah - ch / 2)))
        entradas += ["-ss", f"{ini}", "-t", f"{largo + 0.5:.3f}", "-i", rutas[nombre]]
        filtros.append(f"[{k}:v]fps={FPS},tpad=stop_mode=clone:stop_duration={largo + 1},crop={aw}:{ah}:{ax}:{ay},crop={cw}:{ch}:{x0}:{y0},"
                       f"scale={W // 2}:{alto}:flags=lanczos,setsar=1[m{k}]")
        tramos.append([ini, round(ini + largo, 2)])
    filtros.append(f"[m0][m1]hstack=shortest=1,pad={W}:{H}:0:0:color=0x{fondo},drawbox=x={W // 2 - 6}:y=0:w=12:h={H}:color=white@1:t=fill,"
                   f"drawbox=x=0:y={alto - 6}:w={W}:h=12:color=white@1:t=fill,format=yuv420p[v]")
    salida = destino / f"plano_{p['indice']:02d}.mp4"
    ejecutar(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex", ";".join(filtros), "-map", "[v]", "-an", "-t", f"{largo}", "-r", FPS,
              "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", salida])
    return {"archivo": str(salida), "sin_clip": False, "area": ci["area"], "centro_planta": None,
            "clip": f"{e['clip']['archivo']} | {e['clip2']['archivo']} (de {tramos[1][0]:g} a {tramos[1][1]:g} s)", "tramo": tramos[0]}


# ------------------------------------------------------------ capas de imagen ---
def _tam(ruta: str) -> tuple[int, int]:
    from PIL import Image
    with Image.open(ruta) as im:
        return im.size


def capa_filtro(k: int, c: dict, aj: dict, ruta: str, W: int, H: int, fps: int) -> tuple[list[str], str] | None:
    """Filtros de una capa de imagen en el vídeo final. Devuelve (filtros, 'sobre qué etiqueta') o None si no se puede dibujar."""
    it, rp, me = aj["intro"], aj["recorte_planta"], aj["memes"]
    t_on, t_off = c["t_on"], c["t_off"]
    u = f"(t-{t_on})"
    tipo = c["tipo"]
    anim = f"setpts=PTS-STARTPTS+{t_on}/TB"
    if tipo == "intro-campo":
        return ([f"[{k}:v]format=rgba,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},{anim}[ic{k}]"],
                f"overlay=0:0:enable='between(t,{t_on},{t_off})':eof_action=pass")
    iw, ih = _tam(ruta)
    if tipo == "grafico":
        from pipeline import graficos
        return graficos.filtro(k, c, ruta, iw, ih)
    if tipo.startswith("duelo-"):
        from pipeline import duelo
        return duelo.filtro(k, c, ruta, iw, ih)
    esc_exit = "1"
    if tipo == "intro-recorte":
        bh = it["recorte_alto"]; bw = bh * iw / ih
        if bw > it.get("recorte_ancho_max", 1e9):   # plantas anchas (p. ej. el mazorcañón): que no se salga de la pantalla
            bw = it["recorte_ancho_max"]; bh = bw * ih / iw
        e0, e1, e2 = it["pop_escala"]
        d, d1 = it["pop_s"], it.get("pop_subida_s", it["pop_s"] * 0.4)
        s = f"if(lt({u},{d1:.3f}),{e0}+({e1}-{e0})*{u}/{d1:.3f},if(lt({u},{d}),{e1}-({e1}-{e2})*({u}-{d1:.3f})/{d - d1:.3f},{e2}))"
        cx, cy = W / 2, it["recorte_centro_y"]
        fy = f"if(gt({u},{d}),{it['flotar_px']}*sin(2*PI*({u}-{d})/{it['flotar_periodo_s']}),0)"      # flota DESPUÉS del pop, no durante
        offx = "0"
    elif tipo == "recorte":
        bh = rp["alto"]; bw = bh * iw / ih
        d = rp["entrada_s"]
        s = f"if(lt({u},{d}),{rp['escala_inicial']}+(1-{rp['escala_inicial']})*{u}/{d},1)"
        esc_exit = f"min(1,max(0.02,({t_off}-t)/{rp['salida_s']}))"
        lado = c.get("lado", 1)
        cx, cy = W / 2 + lado * W * 0.17, rp["centro_y"]
        offx = f"{lado}*{W * 0.65:.0f}*pow(1-min(1,{u}/{d}),2)"      # entra deslizando desde ese lado
        fy = "0"
    else:   # meme
        bw = min(me["ancho_max"], me["alto_max"] * iw / ih)
        s = f"if(lt({u},0.2),0.8+0.2*{u}/0.2,1)"
        esc_exit = f"min(1,max(0.02,({t_off}-t)/0.15))"
        cx, cy, fy, offx = W / 2, H / 2 + me["desplazamiento_y"], "0", "0"      # x = 0, y = -550 desde el centro
    bw = int(bw)
    f = (f"[{k}:v]format=rgba,scale={bw}:-2:flags=bilinear,{anim},"
         f"scale=w='max(2,trunc({bw}*({s})*({esc_exit})/2)*2)':h=-2:eval=frame:flags=bilinear[ic{k}]")
    ov = f"overlay=x='{cx:.0f}-w/2+{offx}':y='{cy:.0f}-h/2+{fy}':enable='between(t,{t_on},{t_off})':eof_action=pass"
    return [f], ov


# --------------------------------------------------------------- subtítulos ---
def _ass_color(hex_rgb: str) -> str:
    h = hex_rgb.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def _t(seg: float) -> str:
    seg = max(0.0, seg)
    cs = int(round(seg * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def _clave_pal(s: str) -> str:
    import unicodedata
    s = unicodedata.normalize("NFD", str(s).lower())
    return "".join(ch for ch in s if ch.isalnum() and not unicodedata.combining(ch))


def _limpio(s: str) -> str:
    return s.replace("{", "(").replace("}", ")").replace("\\", "").replace("\n", " ")


_FUENTES: dict = {}


def ancho_px(texto: str, tam: int, aj: dict) -> float:
    """Ancho real del texto con la fuente de los subtítulos (para que ningún bloque se salga de la pantalla)."""
    from PIL import ImageFont
    ruta = Path(__file__).resolve().parent.parent / aj["subtitulos"]["carpeta_fuentes"] / "LuckiestGuy-Regular.ttf"
    f = _FUENTES.get(tam)
    if f is None:
        f = _FUENTES[tam] = ImageFont.truetype(str(ruta), tam)
    return f.getlength(texto)


def trocear(palabras: list[dict], max_pal: int, max_car: int) -> list[list[dict]]:
    bloques, actual = [], []
    for w in palabras:
        largo = sum(len(x["texto"]) + 1 for x in actual) + len(w["texto"])
        if actual and (len(actual) >= max_pal or largo > max_car):
            bloques.append(actual); actual = []
        actual.append(w)
        if w["texto"].endswith(PUNTUACION):
            bloques.append(actual); actual = []
    if actual:
        bloques.append(actual)
    return bloques


POP_REVELA = r"{\fscx70\fscy70\t(0,110,\fscx118\fscy118)\t(110,210,\fscx100\fscy100)}"
POP_BLOQUE = r"{\fscx86\fscy86\t(0,80,\fscx106\fscy106)\t(80,160,\fscx100\fscy100)}"


def _ajustar(texto: str, tam: int, aj: dict, maximo: float) -> str:
    """Etiqueta \\fs si el bloque no cabe a ese tamaño (el texto va en mayúsculas, sin etiquetas)."""
    w = ancho_px(texto, tam, aj)
    return f"{{\\fs{int(tam * maximo / w)}}}" if w > maximo else ""


def generar_ass(plan: dict, tiempos: list[dict], voz: dict | None, aj: dict, y_titulo: int) -> tuple[str, int, dict]:
    """Sin cajas de fondo y SIN texto principal (nada encima del logo). Intro (0-3 s): subtítulos bajo la planta, que se revelan con un pop; desde 3 s: subtítulos gruesos con borde negro al 76 % de la altura."""
    s, it = aj["subtitulos"], aj["intro"]
    W, H = aj["video"]["ancho"], aj["video"]["alto"]
    fin_intro = it["duracion_s"]
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Voz,{s['fuente']},{s['tamano']},{_ass_color(s['color_texto'])},{_ass_color(s['color_resalte'])},{_ass_color(s['color_borde'])},&H00000000,0,0,0,0,100,100,0,0,1,{s['grosor_borde']},0,5,60,60,0,1
Style: Intro,{s['fuente']},{it['sub_tamano']},{_ass_color(s['color_texto'])},{_ass_color(s['color_resalte'])},{_ass_color(s['color_borde'])},&H00000000,0,0,0,0,100,100,0,0,1,10,0,5,60,60,0,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    lineas, n = [], 0
    por_indice = {e["indice"]: e for e in (voz or {}).get("escenas", [])}
    retraso = 0.0 if (voz or {}).get("motor") == "usuario" else aj["voz"]["retraso_inicio_s"]
    palabras_intro, palabras_resto, resumen = [], [], {"intro_palabras": 0, "textos": []}
    for e, t in zip(plan["escenas"], tiempos):
        base = t["t0"] + retraso
        for w in por_indice.get(e["indice"], {}).get("palabras", []):
            (palabras_intro if base + w["inicio"] < fin_intro else palabras_resto).append({"texto": w["texto"], "ini": base + w["inicio"], "fin": base + w["fin"], "escena": e["indice"]})
    cajas = s.get("caja_escena") or {}      # recuadro de color detrás del subtítulo, distinto por escena
    nombre_de = {e["indice"]: e["nombre"] for e in plan["escenas"]}

    def caja(ini, fin, texto, tam, y, escena):
        """Recuadro redondeado con borde blanco, del ancho del bloque entero (no salta con cada palabra)."""
        nonlocal n
        color = cajas.get(nombre_de.get(escena)) or cajas.get("*")
        if not color:
            return
        maximo = s["ancho_max_px"]
        w0 = ancho_px(texto, tam, aj)
        k = min(1.0, maximo / w0)
        w, h = int(w0 * k + 70), int(tam * k * 0.86 + 56)
        r = 34
        c_ = r * 0.45
        forma = (f"m {r} 0 l {w - r} 0 b {w - c_:.0f} 0 {w} {c_:.0f} {w} {r} l {w} {h - r} b {w} {h - c_:.0f} {w - c_:.0f} {h} {w - r} {h} "
                 f"l {r} {h} b {c_:.0f} {h} 0 {h - c_:.0f} 0 {h - r} l 0 {r} b 0 {c_:.0f} {c_:.0f} 0 {r} 0")
        lineas.append(f"Dialogue: 0,{_t(ini)},{_t(fin)},Voz,Caja,0,0,0,,{{\\an5\\pos({W // 2},{y - int(tam * k * 0.04)})\\bord7\\3c&HFFFFFF&\\c{_ass_color(color)}\\p1}}{forma}{{\\p0}}")
    # --- intro: palabra a palabra (máquina de escribir con pop), franja pequeña bajo la planta
    bloques = trocear([{"texto": w["texto"], "inicio": w["ini"], "fin": w["fin"], "escena": w["escena"]} for w in palabras_intro], 3, 14)
    for b, bloque in enumerate(bloques):
        caja(bloque[0]["inicio"], min(fin_intro, bloques[b + 1][0]["inicio"] if b + 1 < len(bloques) else fin_intro, bloque[-1]["fin"] + 0.5 if b + 1 < len(bloques) else fin_intro),
             " ".join(_limpio(x["texto"]).upper() for x in bloque), it["sub_tamano"], it["sub_y"], bloque[0]["escena"])
        for k, w in enumerate(bloque):
            ini = w["inicio"]
            if k + 1 < len(bloque):
                fin = bloque[k + 1]["inicio"]
            elif b + 1 < len(bloques):
                fin = min(bloques[b + 1][0]["inicio"], w["fin"] + 0.5)   # el bloque siguiente empieza limpio
            else:
                fin = fin_intro
            fin = min(fin, fin_intro)
            previo = " ".join(_limpio(x["texto"]).upper() for x in bloque[:k])
            nuevo = _limpio(w["texto"]).upper()
            completo = (previo + " " if previo else "") + nuevo
            ajuste = _ajustar(" ".join(_limpio(x["texto"]).upper() for x in bloque), it["sub_tamano"], aj, s["ancho_max_px"])
            txt = ajuste + (previo + " " if previo else "") + POP_REVELA + f"{{\\c{_ass_color(s['color_resalte'])}}}" + nuevo
            lineas.append(f"Dialogue: 1,{_t(ini)},{_t(fin)},Intro,,0,0,0,,{{\\an5\\pos({W // 2},{it['sub_y']})}}{txt}")
            n += 1
            resumen["intro_palabras"] += 1
    # --- subtítulos normales (desde 3 s)
    colores_pal = {_clave_pal(k_): v_ for k_, v_ in (s.get("colores_palabra") or {}).items()}
    bloques = trocear([{"texto": w["texto"], "inicio": w["ini"], "fin": w["fin"], "escena": w["escena"]} for w in palabras_resto], s["max_palabras"], s["max_caracteres"])
    for b, bloque in enumerate(bloques):
        siguiente = bloques[b + 1][0]["inicio"] if b + 1 < len(bloques) else bloque[-1]["fin"] + 0.3
        ajuste = _ajustar(" ".join(_limpio(x["texto"]).upper() for x in bloque), s["tamano"], aj, s["ancho_max_px"])
        caja(max(bloque[0]["inicio"], fin_intro), min(bloque[-1]["fin"] + 0.12, siguiente), " ".join(_limpio(x["texto"]).upper() for x in bloque), s["tamano"], s["y_centro"], bloque[0]["escena"])
        for k, w in enumerate(bloque):
            ini = max(w["inicio"], fin_intro)
            fin = bloque[k + 1]["inicio"] if k + 1 < len(bloque) else min(w["fin"] + 0.12, siguiente)
            partes = []
            for j, x in enumerate(bloque):
                txt = _limpio(x["texto"]).upper()
                propio = colores_pal.get(_clave_pal(x["texto"]))   # palabras clave con su color (p. ej. rojo/verde)
                if j == k:
                    partes.append(f"{{\\c{_ass_color(propio or s['color_resalte'])}}}{txt}{{\\c{_ass_color(s['color_texto'])}}}")
                elif propio:
                    partes.append(f"{{\\c{_ass_color(propio)}}}{txt}{{\\c{_ass_color(s['color_texto'])}}}")
                else:
                    partes.append(txt)
            lineas.append(f"Dialogue: 1,{_t(ini)},{_t(fin)},Voz,,0,0,0,,{{\\an5\\pos({W // 2},{s['y_centro']})}}{POP_BLOQUE}{ajuste}{' '.join(partes)}")
            n += 1
    return cab + "\n".join(lineas) + "\n", n, resumen


# -------------------------------------------------------------------- audio ---
_GOLPES: dict = {}


def analizar_golpe(ruta: str) -> dict:
    """'Escucha' un efecto (envolvente de volumen cada 10 ms) y dice dónde está su golpe: 'inicio' del ataque y 'pico' (el momento más fuerte).
    Los efectos que crecen despacio (whoosh) se alinean por el pico; los secos (pop, bruh...) por el ataque."""
    if ruta in _GOLPES:
        return _GOLPES[ruta]
    import subprocess
    import numpy as np
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-vn", "-ac", "1", "-ar", "16000", "-t", "4", "-f", "f32le", "-"], capture_output=True)
    y = np.abs(np.frombuffer(p.stdout, np.float32))
    res = {"ataque": 0.0, "pico": 0.0, "ancla": 0.0, "duracion": len(y) / 16000, "tipo": "seco"}
    if len(y) > 800:
        n = len(y) // 160
        env = y[: n * 160].reshape(n, 160).max(axis=1)
        env = np.convolve(env, np.ones(3) / 3, mode="same")
        mx = float(env.max())
        if mx > 1e-4:
            ataque = int(np.argmax(env >= 0.3 * mx)) / 100
            pico = int(np.argmax(env)) / 100
            lento = pico - ataque > 0.25
            res.update(ataque=round(ataque, 2), pico=round(pico, 2), tipo="whoosh" if lento else "seco",
                       ancla=round(min(pico, 0.7) if lento else ataque, 2))
    _GOLPES[ruta] = res
    return res


def resolver_sonidos(plan, tiempos, planos, capas, rutas, aj, total) -> tuple[list[dict], list[dict]]:
    """Cada efecto con (1) el instante de la acción, (2) el 'golpe' del propio sonido medido (se escucha su envolvente) y (3) el arranque del
    archivo para que su golpe caiga justo en la acción. Dos efectos nunca quedan a menos de separacion_sonidos_s (salvo el de un meme)."""
    a, r = aj["audio"], aj["ritmo"]
    efectos, avisos = [], []
    acciones = [("corte", p["t0"]) for p in planos if p["indice"] > 0] + [(f"{z.get('tipo', 'zoom')}", p["t0"] + z["inicio"]) for p in planos for z in p["zooms"]] \
        + [("desplazamiento", p["t0"] + sl["inicio"]) for p in planos for sl in p["slides"]] + [(f"entrada de {c['tipo']}", c["t_on"]) for c in capas]

    def añadir(nombre, ruta, escena, instante, vol, vol_guion, origen, motivo, prio, max_s, meme=None):
        g = analizar_golpe(ruta)
        efectos.append({"archivo": ruta, "nombre": nombre, "escena": escena, "inicio": round(instante, 3), "arranque": round(max(0.0, instante - g["ancla"]), 3),
                        "golpe_en_archivo": g["ancla"], "tipo_golpe": g["tipo"], "t_escena": 0.0, "vol": vol, "volumen_guion": vol_guion, "origen": origen,
                        "motivo": motivo, "max": max_s, "normalizar": True, "prio": prio, **({"meme": meme} if meme else {})})

    def _sonido_meme(o):
        """El sonido de un meme se oye justo cuando aparece la imagen (se salta el silencio inicial del archivo) y más fuerte."""
        at = analizar_golpe(o["archivo"])["ataque"]
        o["arranque"] = round(max(0.0, o["inicio"] - at), 3)
        o["golpe_en_archivo"] = at
        o["vol"] = o["vol"] * 10 ** (a.get("ganancia_memes_db", 0) / 20)
        o["motivo"] += f" · se oye justo al aparecer (silencio inicial de {at:.2f} s saltado) y +{a.get('ganancia_memes_db', 0):g} dB"

    # 1) SONIDO del guion
    for e, t in zip(plan["escenas"], tiempos):
        imagenes = [c["t_on"] - t["t0"] for c in capas if c.get("escena") == e["nombre"] and c["tipo"] == "meme"]
        for sx in e["sfx"]:
            ruta = rutas.get(sx["archivo"])
            if sx["archivo"] in a.get("sonidos_excluidos", []):
                avisos.append(f"Escena {e['nombre']}: el sonido {sx['archivo']} del guion NO se usa (excluido a petición del usuario en config/ajustes.yaml).")
                continue
            if not ruta:
                continue
            an = sx["ancla"]
            fijo_ev = False
            if an == "inicio":
                rel, motivo = 0.3, "justo después del corte de entrada de la escena"
            elif an == "imagen":
                rel = imagenes[0] if imagenes else 0.5
                motivo = "coincide con la aparición del meme" if imagenes else "0,5 s tras el inicio de la escena"
            elif an == "t":
                rel = round(t_escalado(sx["t"], t, sx.get("palabra")), 3)
                cerca = [n for n, x in acciones if abs(t["t0"] + rel - x) <= 0.3]
                motivo = (f"en la palabra «{sx['palabra']}» de la voz (t={rel:g}); " if sx.get("palabra") else f"hora fijada en el guion (t={rel:g}); ") + (f"coincide con {cerca[0]}" if cerca else "NO coincide con ninguna acción")
                ev_clip = (e.get("clip") or {}).get("eventos") or []
                if sx["archivo"] in a.get("sonidos_al_evento", []) and ev_clip:
                    # explosión de verdad en la imagen (segundo del vídeo de origen, de la búsqueda): el sonido va con ella
                    rel_ev = [round(x - e["clip"]["inicio"], 3) for x in ev_clip if 0 <= x - e["clip"]["inicio"] <= t["dur"] + t.get("cola", 0)]
                    if rel_ev:
                        rel = min(rel_ev, key=lambda r_: abs(r_ - rel))
                        motivo, cerca = f"con la explosión que se ve en el vídeo (t={rel:g})", ["explosión"]
                        fijo_ev = True
                if not cerca:
                    avisos.append(f"Escena {e['nombre']}: el sonido {sx['archivo']} con t={rel:g} no coincide con ningún corte, zoom, desplazamiento o meme.")
            else:
                rel, motivo = max(0.3, t["dur"] - 1.2), "cerca del final de la escena"
            vol = a["volumen_voz"] * sx["volumen"] / 100 * a["escala_sfx_guion"] if sx["volumen"] is not None else a["volumen_sfx"]
            añadir(sx["archivo"], ruta, e["nombre"], t["t0"] + rel, vol, sx["volumen"], "guion", motivo, 0, None)
            efectos[-1]["t_escena"] = round(rel, 3)
            if fijo_ev:
                efectos[-1]["fijo"] = True
    # 2) sonido meme exacto para cada meme (el del guion si ya lo tiene)
    k_m = 0
    for c in sorted((c for c in capas if c["tipo"] == "meme"), key=lambda c: c["t_on"]):
        propio = next((o for o in efectos if o["origen"] == "guion" and abs(o["inicio"] - c["t_on"]) < 0.02), None)
        if propio:
            propio["motivo"] += f" · sonido meme de {c['archivo']}"
            propio["meme"] = c["archivo"]
            _sonido_meme(propio)
            continue
        nombre = aj["memes"]["sonidos"][k_m % len(aj["memes"]["sonidos"])]
        k_m += 1
        ruta = rutas.get(nombre)
        if not ruta:
            avisos.append(f"Falta el sonido meme {nombre!r} para el meme {c['archivo']}.")
            continue
        añadir(nombre, ruta, c.get("escena", "extra"), c["t_on"], a["volumen_sfx"], None, "auto", f"sonido meme: empieza justo cuando aparece el meme {c['archivo']}", 0, a["sfx_max_s"], meme=c["archivo"])
        _sonido_meme(efectos[-1])
    # 2b) los sonidos del guion tampoco quedan casi juntos: el segundo se retrasa hasta separacion_sonidos_s (salvo los de un meme)
    #     Los que van con algo que se ve (explosión, meme) no se mueven nunca: se mueven los demás.
    sep_g = r["separacion_sonidos_s"]
    colocados = [o for o in efectos if o["origen"] == "guion" and (o.get("meme") or o.get("fijo"))]
    for o in sorted((o for o in efectos if o["origen"] == "guion" and not (o.get("meme") or o.get("fijo"))), key=lambda o: o["inicio"]):
        choca = True
        while choca:
            otro = next((p_ for p_ in sorted(colocados, key=lambda p_: p_["inicio"]) if abs(o["inicio"] - p_["inicio"]) < sep_g - 0.01), None)
            choca = otro is not None
            if choca:
                nuevo = otro["inicio"] + sep_g
                o["arranque"] = round(o["arranque"] + nuevo - o["inicio"], 3)
                o["motivo"] += f" · retrasado {nuevo - o['inicio']:.2f} s para no pisar a {otro['nombre']}"
                o["inicio"] = round(nuevo, 3)
        colocados.append(o)
    # 3) automáticos por prioridad, descartando los que quedarían demasiado juntos a otro ya colocado
    sep = r["separacion_sonidos_s"]
    descartados = []
    cand = sfx_automaticos(planos, capas, aj, total)
    for x in sorted(cand, key=lambda x: (x["prio"], x["t"])):
        ruta = rutas.get(x["archivo"])
        if not ruta:
            avisos.append(f"Falta el sonido automático {x['archivo']!r} ({x['motivo']}).")
            continue
        if any(abs(x["t"] - o["inicio"]) < sep for o in efectos):
            descartados.append(f"{x['archivo']} a {x['t']:.2f} s ({x['motivo']})")
            continue
        añadir(x["archivo"], ruta, x["escena"], x["t"], a["volumen_sfx"], None, "auto", x["motivo"], x["prio"], a["sfx_max_s"])
    # 4) relleno si queda un hueco largo
    for x in rellenar_huecos([o["inicio"] for o in efectos], aj, total):
        ruta = rutas.get(x["archivo"])
        if ruta:
            añadir(x["archivo"], ruta, x["escena"], x["t"], a["volumen_sfx"], None, "auto", x["motivo"], 9, a["sfx_max_s"])
    por_escena = {e["nombre"]: t for e, t in zip(plan["escenas"], tiempos)}
    for x in efectos:
        x["t_escena"] = round(x["inicio"] - por_escena.get(x["escena"], {"t0": 0.0})["t0"], 3)
    efectos.sort(key=lambda x: x["inicio"])
    if descartados:
        avisos.append(f"{len(descartados)} efectos descartados por quedar a menos de {sep:g} s de otro: " + "; ".join(descartados[:12]))
    return efectos, avisos


def mezclar_audio(voz, tiempos, plan, efectos, musica, total: float, aj: dict, salida: Path, problemas: list, tmp: Path) -> dict:
    a = aj["audio"]
    por_indice = {e["indice"]: e for e in (voz or {}).get("escenas", [])}
    voces = [{"archivo": por_indice[e["indice"]]["archivo"], "inicio": t["t0"] + (0.0 if (voz or {}).get("motor") == "usuario" else aj["voz"]["retraso_inicio_s"]), "vol": a["volumen_voz"], "max": None}
             for e, t in zip(plan["escenas"], tiempos) if por_indice.get(e["indice"], {}).get("archivo")]
    entradas = ["-f", "lavfi", "-t", f"{total}", "-i", "anullsrc=r=48000:cl=stereo"]
    filtros = ["[0:a]aformat=sample_rates=48000:channel_layouts=stereo[base]"]
    idx = 1

    def agregar(ev, etiqueta):
        nonlocal idx
        try:
            if inspeccionar(ev["archivo"])["audio"] is None:
                raise ValueError("sin pista de audio")
        except Exception as ex:
            problemas.append({"nivel": "error", "msg": f"Audio no utilizable {Path(ev['archivo']).name}: {ex}"})
            return False
        entradas.extend(["-i", ev["archivo"]])
        if ev.get("normalizar"):   # cada efecto se lleva a un pico común (los hay muy fuertes) antes de aplicar su volumen
            r = ejecutar(["ffmpeg", "-v", "info", "-i", ev["archivo"], "-af", "volumedetect", "-f", "null", "-"], check=False)
            mm = re.search(r"max_volume:\s*(-?[\d.]+) dB", r.stderr or "")
            if mm:
                ev["vol"] = ev["vol"] * 10 ** ((a["pico_sfx_db"] - float(mm.group(1))) / 20)
                ev["pico_antes_db"] = float(mm.group(1))
        ajuste_db = (a.get("ajuste_por_sonido_db") or {}).get(Path(ev["archivo"]).name)
        if ajuste_db:     # sonidos concretos que el usuario pidió más bajos o más altos
            ev["vol"] = ev["vol"] * 10 ** (float(ajuste_db) / 20)
            ev["ajuste_db"] = float(ajuste_db)
        ms = int(round(ev.get("arranque", ev["inicio"]) * 1000))
        recorte = f"atrim=0:{ev['max']},asetpts=PTS-STARTPTS," if ev.get("max") else ""
        fd = (a.get("fundido_por_sonido") or {}).get(Path(ev["archivo"]).name)
        if fd:     # sonido largo: se corta y se apaga poco a poco (fundido de salida)
            dura, fs = float(fd["dura_s"]), float(fd["fundido_s"])
            if ev.get("max"):
                dura = min(dura, float(ev["max"]))
            recorte = f"atrim=0:{dura},asetpts=PTS-STARTPTS,afade=t=out:st={max(0.0, dura - fs):.3f}:d={fs},"
            ev["fundido"] = {"dura_s": dura, "fundido_s": fs}
        filtros.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,{recorte}volume={ev['vol']:.3f},adelay={ms}|{ms}[{etiqueta}]")
        idx += 1
        return True

    nv = [f"v{i}" for i, ev in enumerate(voces) if agregar(ev, f"v{i}")]
    nf_todos = [(f"f{i}", bool(ev.get("meme"))) for i, ev in enumerate(efectos) if agregar(ev, f"f{i}")]
    nf = [x for x, m in nf_todos if not m]
    nm = [x for x, m in nf_todos if m]       # sonidos de meme: no bajan con la voz (se tienen que oír)
    grupos = ["base"]
    usos_voz = ["vozm", "vozst"] + (["vozs1"] if (nf and nv) else []) + (["vozs2"] if (musica and nv) else [])
    if nv:
        norm_voz = f",loudnorm=I={a['voz_lufs']}:TP=-1.5:LRA=11,aresample=48000" if a.get("voz_lufs") else ""   # voz a un nivel fijo (cada MP3 viene a su volumen)
        filtros.append("".join(f"[{x}]" for x in nv) + f"amix=inputs={len(nv)}:normalize=0:duration=longest{norm_voz}[voz]")
        filtros.append(f"[voz]asplit={len(usos_voz)}" + "".join(f"[{u}]" for u in usos_voz))
        grupos.append("vozm")
    if nf or nm:
        bj = a.get("bajar_efectos_con_voz", {"umbral": 0.015, "ratio": 8})
        if nf:
            filtros.append("".join(f"[{x}]" for x in nf) + f"amix=inputs={len(nf)}:normalize=0:duration=longest[fx]")
            if nv:   # los efectos bajan un poco cuando habla la voz
                filtros.append(f"[fx][vozs1]sidechaincompress=threshold={bj['umbral']}:ratio={bj['ratio']}:attack=5:release=250:makeup=1[fxd]")
            else:
                filtros.append("[fx]anull[fxd]")
        partes = (["fxd"] if nf else []) + nm
        filtros.append("".join(f"[{x}]" for x in partes) + f"amix=inputs={len(partes)}:normalize=0:duration=longest[fxt]")
        filtros.append("[fxt]asplit=2[fxm][fxst]")
        grupos.append("fxm")
    if musica:
        try:
            inspeccionar(musica)
            entradas.extend(["-stream_loop", "-1", "-i", musica])
            # cada canción viene a su volumen: se lleva a un nivel fijo y después se aplica volumen_musica
            norm_mus = f",loudnorm=I={a['musica_lufs']}:TP=-2:LRA=11,aresample=48000" if a.get("musica_lufs") else ""
            filtros.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,asetpts=PTS-STARTPTS,atrim=0:{total}{norm_mus},volume={a['volumen_musica']}[mus]")
            idx += 1
            if nv:
                filtros.append(f"[mus][vozs2]sidechaincompress=threshold={a['bajar_musica_con_voz']['umbral']}:ratio={a['bajar_musica_con_voz']['ratio']}:attack=15:release=400[musd0]")
                filtros.append("[musd0]asplit=2[musd][musst]")
                grupos.append("musd")
            else:
                grupos.append("mus")
        except Exception as ex:
            problemas.append({"nivel": "aviso", "msg": f"Música no utilizable: {ex}"})
    filtros.append("".join(f"[{g}]" for g in grupos) + f"amix=inputs={len(grupos)}:normalize=0:duration=first[mix]")
    filtros.append(f"[mix]loudnorm=I={a['lufs']}:TP=-1.5:LRA=11,alimiter=limit=0.94,aresample=48000,atrim=0:{total}[out]")
    cmd = ["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex", ";".join(filtros), "-map", "[out]", "-t", f"{total}", "-c:a", "pcm_s16le", salida]
    if nv:
        cmd += ["-map", "[vozst]", "-c:a", "pcm_s16le", tmp / "stem_voz.wav"]
    if nf:
        cmd += ["-map", "[fxst]", "-c:a", "pcm_s16le", tmp / "stem_fx.wav"]
    if musica and nv and "[musst]" in ";".join(filtros):
        cmd += ["-map", "[musst]", "-c:a", "pcm_s16le", tmp / "stem_musica.wav"]
    ejecutar(cmd)
    out = {"archivo": salida}
    for nombre in ("voz", "fx", "musica"):
        p = tmp / f"stem_{nombre}.wav"
        if p.exists():
            r = ejecutar(["ffmpeg", "-v", "info", "-i", p, "-af", "volumedetect", "-f", "null", "-"], check=False)
            m = re.search(r"max_volume:\s*(-?[\d.]+) dB", r.stderr or "")
            mm = re.search(r"mean_volume:\s*(-?[\d.]+) dB", r.stderr or "")
            out[f"{nombre}_max_db"] = float(m.group(1)) if m else None
            out[f"{nombre}_media_db"] = float(mm.group(1)) if mm else None
    return out


# ------------------------------------------------------------------- montaje ---
POS_LOGO = {("superior", "derecha"): "W-w-{m}:{m}", ("superior", "izquierda"): "{m}:{m}",
            ("inferior", "derecha"): "W-w-{m}:H-h-{m}", ("inferior", "izquierda"): "{m}:H-h-{m}"}


def montar(trabajo: Path, salida: Path, canal_nombre: str | None = None) -> dict:
    aj = cargar_ajustes()
    plan = leer_json(trabajo / "plan.json")
    voz = leer_json(trabajo / "voz.json") if (trabajo / "voz.json").exists() else None
    res = leer_json(trabajo / "recursos.json") if (trabajo / "recursos.json").exists() else {"rutas": {}, "errores": [], "avisos": [], "musica": None}
    clips = leer_json(trabajo / "clips.json") if (trabajo / "clips.json").exists() else {"escenas": {}, "pausas": []}
    canal = cfg_canal(canal_nombre or plan.get("canal", "pvz"))
    rutas = res["rutas"]
    problemas: list[dict] = [{"nivel": "error", "msg": m} for m in res["errores"]] + [{"nivel": "aviso", "msg": m} for m in res["avisos"]]
    problemas += [{"nivel": "aviso", "msg": m} for m in plan.get("avisos_guion", [])]
    problemas += [{"nivel": "error", "msg": m} for m in clips.get("errores", [])]
    if voz is None:
        problemas.append({"nivel": "error", "msg": "No hay voz.json: el Short no tiene narración."})
    tmp = trabajo / "montaje"
    tmp.mkdir(parents=True, exist_ok=True)
    W, H, FPS = aj["video"]["ancho"], aj["video"]["alto"], aj["video"]["fps"]

    tiempos = calcular_tiempos(plan, voz, aj)
    total = round(sum(t["dur"] for t in tiempos), 3)
    log(f"Duración total del montaje: {total:.1f}s (guion: {plan['duracion']:.0f}s)")
    planos = construir_planos(plan, tiempos, aj)
    from pipeline.planos import DURACION_CORTE_SECO
    for i, pl in enumerate(planos):   # la cola de un plano dura lo que la transición del corte siguiente
        sig = planos[i + 1] if i < len(planos) - 1 else None
        pl["cola"] = 0.0 if sig is None else (DURACION_CORTE_SECO if sig["corte_seco"] else camara.duracion_transicion(sig["transicion"])) + 0.1   # +0,1 s de margen
    por_nombre = {e["nombre"]: e for e in plan["escenas"]}
    renders = []
    for pl in planos:
        e = por_nombre[pl["escena"]]
        ci = clips["escenas"].get(str(e["indice"]))
        if e.get("clip") and not ci and rutas.get(e["clip"]["archivo"]):
            ci = {"inicio": e["clip"]["inicio"], "area": list(area_util(rutas[e["clip"]["archivo"]], e["clip"]["inicio"])), "planta": None}
        x = renderizar_plano(pl, e, ci or {}, rutas, aj, canal, tmp, problemas)
        renders.append(x)
        log(f"  plano {pl['indice']:02d} {pl['t0']:.2f}+{pl['dur']:.2f}s [{pl['escena']}] CLIP {x['clip']} {x['tramo']} · {pl['encuadre']} · {pl['movimiento']} · transición {pl['transicion']}")
        if x["sin_clip"]:
            problemas.append({"nivel": "error", "msg": f"Escena {e['nombre']}: sin clip de gameplay (fondo de relleno)."})
    sin_clip = sorted({pl["escena"] for pl, x in zip(planos, renders) if x["sin_clip"]})

    # logo y posición del texto principal (debajo del logo)
    logo = plan.get("logo")
    ruta_logo = rutas.get(logo["archivo"]) if logo else None
    m = aj["logo"]["margen"]
    lw = int(W * aj["logo"]["ancho_relativo"])
    lh = 0
    if ruta_logo:
        from PIL import Image
        with Image.open(ruta_logo) as im:
            lh = int(lw * im.height / im.width)
    y_texto = m + lh + 28

    ass_txt, n_subs, ass_info = generar_ass(plan, tiempos, voz, aj, 0)
    ass = tmp / "subtitulos.ass"
    ass.write_text(ass_txt, encoding="utf-8")

    from pipeline import duelo
    nuevas_d, avisos_d = duelo.generar(aj, rutas, tmp / "duelo")
    from pipeline import graficos
    nuevas_g, avisos_g = graficos.generar(aj, rutas, tmp / "graficos")
    nuevas_d.update(nuevas_g)
    avisos_d += avisos_g
    rutas = {**rutas, **nuevas_d}
    problemas += [{"nivel": "aviso", "msg": m_} for m_ in avisos_d]
    capas = []
    for c in construir_capas(plan, tiempos, rutas, aj, total):
        if c["tipo"] == "intro-campo":
            capas.append(c)
        elif rutas.get(c["archivo"]):
            capas.append({**c, "archivo": rutas[c["archivo"]]})
        else:
            problemas.append({"nivel": "error" if c["tipo"] == "intro-recorte" else "aviso",
                              "msg": f"Falta la imagen {c['archivo']!r} ({c['tipo']}); no se dibuja."})
    graficos.animar(capas, plan, tiempos, aj, tmp / "graficos", FPS)
    nombres = {v: k for k, v in rutas.items()}
    capas_info = [{**c, "archivo": nombres.get(c["archivo"], Path(c["archivo"]).name)} for c in capas]
    for c in capas_info:
        if c["tipo"] == "meme":
            iw_, ih_ = _tam(next(x["archivo"] for x in capas if x["t_on"] == c["t_on"] and x["tipo"] == "meme"))
            bw_ = int(min(aj["memes"]["ancho_max"], aj["memes"]["alto_max"] * iw_ / ih_)); bh_ = int(bw_ * ih_ / iw_)
            cy_ = int(H / 2 + aj["memes"]["desplazamiento_y"])
            c.update(centro=[W // 2, cy_], desde_centro_pantalla=[0, aj["memes"]["desplazamiento_y"]], tam=[bw_, bh_],
                     esquina_sup_izq=[W // 2 - bw_ // 2, cy_ - bh_ // 2])
    efectos, av_sonidos = resolver_sonidos(plan, tiempos, planos, [{**c, "archivo": ci_["archivo"]} for c, ci_ in zip(capas, capas_info)], rutas, aj, total)
    problemas += [{"nivel": "aviso", "msg": m_} for m_ in av_sonidos]
    mezcla = mezclar_audio(voz, tiempos, plan, efectos, res.get("musica"), total, aj, tmp / "mezcla.wav", problemas, tmp)

    # --- ensamblado final: transiciones (xfade) + capas de imagen + logo + subtítulos, en una sola pasada
    n = len(renders)
    entradas = []
    for x in renders:
        entradas += ["-i", x["archivo"]]
    cadena = []
    if n == 1:
        ultimo = "0:v"
    else:
        acc = "0:v"
        for i in range(1, n):
            seco = planos[i]["corte_seco"]
            xf = "fade" if seco else camara.TRANSICIONES[planos[i]["transicion"]]
            dx = DURACION_CORTE_SECO if seco else camara.duracion_transicion(planos[i]["transicion"])
            if xf == "custom":
                xf = f"custom:expr='{camara.EXPR_PAGINA}'"
            cadena.append(f"[{acc}][{i}:v]xfade=transition={xf}:duration={dx}:offset={planos[i]['t0']}[x{i}]")
            acc = f"x{i}"
        ultimo = acc
    from pipeline import graficos
    efectos_pantalla = graficos.tiempos_efectos(plan, tiempos, aj, total)
    if efectos_pantalla:
        cad_e, ultimo = graficos.cadena_efectos(ultimo, efectos_pantalla, W, H, FPS)
        cadena += cad_e
    idx = n
    for c in capas:
        ruta_c = c["archivo"]
        r_ = capa_filtro(idx, c, aj, ruta_c, W, H, FPS)
        if not r_:
            continue
        filtros_c, ov = r_
        if c.get("secuencia"):     # gráfico animado: un PNG por fotograma
            entradas += ["-framerate", str(FPS), "-i", c["secuencia"]]
        else:
            entradas += ["-loop", "1", "-framerate", str(FPS), "-t", f"{c['t_off'] + 0.5:.2f}", "-i", ruta_c]
        cadena += filtros_c
        cadena.append(f"[{ultimo}][ic{idx}]{ov}[ov{idx}]")
        ultimo = f"ov{idx}"
        idx += 1
    if ruta_logo:
        entradas += ["-i", ruta_logo]
        pos = POS_LOGO.get((logo["vertical"], logo["horizontal"]), POS_LOGO[("superior", "derecha")]).format(m=m)
        cadena.append(f"[{idx}:v]scale={lw}:-1,format=rgba[lg]")
        cadena.append(f"[{ultimo}][lg]overlay={pos}[vl]")
        ultimo = "vl"
        idx += 1
    fuentes = (Path(__file__).resolve().parent.parent / aj["subtitulos"]["carpeta_fuentes"]).resolve()
    cadena.append(f"[{ultimo}]ass=filename={ass}:fontsdir={fuentes}[vf]")
    entradas += ["-i", mezcla["archivo"]]
    script = tmp / "final.filtro"
    script.write_text(";\n".join(cadena))
    v = aj["video"]
    salida.parent.mkdir(parents=True, exist_ok=True)
    ejecutar(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex_script", script, "-map", "[vf]", "-map", f"{idx}:a",
              "-r", FPS, "-c:v", "libx264", "-preset", v["preset"], "-crf", v["crf"], "-pix_fmt", "yuv420p",
              "-c:a", "aac", "-b:a", v["audio_bitrate"], "-ar", "48000", "-movflags", "+faststart", "-t", f"{total}", salida])

    esc_info = []
    for e, t in zip(plan["escenas"], tiempos):
        mios = [(pl, x) for pl, x in zip(planos, renders) if pl["escena"] == e["nombre"]]
        esc_info.append({"escena": e["nombre"], "t0": t["t0"], "dur": t["dur"], "planos": len(mios)})
    info = {"salida": str(salida), "duracion_montaje": total, "duracion_guion": plan["duracion"],
            "tiempos": tiempos, "subtitulos": n_subs, "ass": ass_info,
            "escenas_sin_clip": sin_clip,
            "escenas_info": esc_info,
            "planos": [{"indice": pl["indice"], "escena": pl["escena"], "t0": pl["t0"], "dur": pl["dur"], "clip": x["clip"], "tramo": x["tramo"],
                        "area_juego": x["area"], "encuadre": pl["encuadre"], "movimiento": pl["movimiento"], "zooms": pl["zooms"], "slides": pl["slides"],
                        "centro_planta_lienzo": x["centro_planta"], "transicion_entrada": pl["transicion"], "corte_seco": pl["corte_seco"]} for pl, x in zip(planos, renders)],
            "capas": capas_info, "efectos_pantalla": efectos_pantalla,
            "sonidos": [{k: ef[k] for k in ("escena", "nombre", "t_escena", "inicio", "arranque", "golpe_en_archivo", "tipo_golpe", "volumen_guion", "origen", "motivo")} | ({"meme": ef["meme"]} if ef.get("meme") else {}) | {"ganancia": round(ef["vol"], 3)} for ef in efectos],
            "mezcla": {k: v_ for k, v_ in mezcla.items() if k != "archivo"},
            "pausas": clips.get("pausas", []),
            "logo_aplicado": bool(ruta_logo), "texto_principal": False,
            "transiciones_usadas": sorted({p_["transicion"] for p_ in planos if p_["transicion"]}),
            "y_subtitulos": aj["subtitulos"]["y_centro"], "y_subtitulos_intro": aj["intro"]["sub_y"], "fuente": aj["subtitulos"]["fuente"],
            "efectos_de_sonido": len(efectos), "voces": len([1 for e in (voz or {}).get("escenas", []) if e.get("archivo")]),
            "musica": bool(res.get("musica")), "problemas": problemas}
    guardar_json(info, trabajo / "montaje.json")
    log(f"MP4 creado: {salida} ({salida.stat().st_size/1e6:.1f} MB), {len(problemas)} problemas/avisos")
    return info


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--trabajo", default="trabajo")
    p.add_argument("--salida")
    a = p.parse_args(argv)
    trabajo = Path(a.trabajo)
    montar(trabajo, Path(a.salida) if a.salida else trabajo / "short.mp4")


if __name__ == "__main__":
    main()
