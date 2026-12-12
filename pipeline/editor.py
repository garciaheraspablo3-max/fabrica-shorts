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
from pipeline.comun import canal as cfg_canal
from pipeline.comun import cargar_ajustes, ejecutar, guardar_json, leer_json, log
from pipeline.inspeccion import area_util, inspeccionar

PUNTUACION = (".", ",", ";", ":", "!", "?", "…")


# ------------------------------------------------------------------ tiempos ---
def calcular_tiempos(plan: dict, voz: dict | None, aj: dict) -> list[dict]:
    """Duración real de cada escena. Si la voz no cabe, se alarga el corte del clip (la voz no se toca)."""
    v = aj["voz"]
    por_indice = {e["indice"]: e for e in (voz or {}).get("escenas", [])}
    t, out = 0.0, []
    for e in plan["escenas"]:
        planificada = e["fin"] - e["inicio"]
        dv = por_indice.get(e["indice"], {}).get("duracion", 0.0)
        necesaria = dv + v["retraso_inicio_s"] + v["margen_final_s"] if dv else 0.0
        dur = max(planificada, necesaria)
        cola = camara.DURACION_TRANSICION if e["indice"] < len(plan["escenas"]) - 1 else 0.0
        out.append({"indice": e["indice"], "t0": round(t, 3), "dur": round(dur, 3), "cola": cola, "planificada": planificada,
                    "voz": dv, "alargada_s": round(max(0.0, dur - planificada), 3)})
        t += dur
    return out


def huecos_imagenes(e: dict, dur: float, aj: dict) -> list[dict]:
    """Cuándo aparece cada recorte/ficha/meme dentro de la escena (segundos relativos al inicio de la escena)."""
    im = aj["imagenes"]
    lista = [(k, e[k]) for k in ("recorte", "almanaque", "meme") if e.get(k)]
    if not lista:
        return []
    ini = min(im["aparicion_s"], max(0.0, dur / 3))
    hueco = max(0.8, (dur - ini - 0.2) / len(lista))
    out, t = [], ini
    for tipo, nombre in lista:
        fin = min(t + hueco, dur - 0.05)
        if tipo == "meme":
            fin = min(fin, t + im["duracion_meme_max_s"])
        out.append({"tipo": tipo, "archivo": nombre, "t_on": round(t, 3), "t_off": round(fin, 3)})
        t += hueco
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


def renderizar_escena(e: dict, tiempo: dict, ci: dict, rutas: dict, ajustes: dict, canal: dict, destino: Path, problemas: list) -> dict:
    W, H, FPS = ajustes["video"]["ancho"], ajustes["video"]["alto"], ajustes["video"]["fps"]
    dur, cola = tiempo["dur"], tiempo["cola"]
    largo = dur + cola
    clip = e.get("clip")
    ruta_clip = rutas.get(clip["archivo"]) if clip else None
    sin_clip = not ruta_clip
    lenta = e.get("movimiento") == "lenta"
    entradas, filtros = [], []
    centro_planta = None
    if sin_clip:
        entradas += ["-f", "lavfi", "-t", f"{largo}", "-i", f"color=c=0x16213e:s={W}x{H}:r={FPS}"]
        filtros.append("[0:v]setsar=1,format=yuv420p[base]")
        area = None
    else:
        aw, ah, ax, ay = ci["area"]
        area = ci["area"]
        inicio = ci["inicio"]
        entradas += ["-ss", f"{inicio}", "-t", f"{largo * (0.5 if lenta else 1.0) + 0.5:.3f}", "-i", ruta_clip]
        geo, centro_planta = geometria(e["encuadre"], aw, ah, ci.get("planta"), canal.get("encuadre_x", 0.5), W, H)
        pre = "setpts=2.0*(PTS-STARTPTS)," if lenta else ""
        filtros.append(f"[0:v]{pre}fps={FPS},tpad=stop_mode=clone:stop_duration={largo + 1},crop={aw}:{ah}:{ax}:{ay},{geo}[base]")
    cam = camara.filtro_camara(largo, e["movimiento"], e["zooms"], centro_planta, FPS, W, H)
    filtros.append(f"[base]{cam}[cam]" if cam else "[base]null[cam]")
    actual = "cam"
    huecos, k, im = [], 1, ajustes["imagenes"]
    for h in huecos_imagenes(e, dur, ajustes):
        ruta = rutas.get(h["archivo"])
        if not ruta:
            continue  # fallback: sin recorte / sin meme (ya registrado como error en recursos.py)
        entradas += ["-loop", "1", "-framerate", str(FPS), "-t", f"{largo}", "-i", ruta]
        ancho_max = int(W * im["ancho_max_relativo"] * (1.08 if h["tipo"] == "meme" else 1))
        alto_max = int(H * im["alto_max_relativo"] * (1.15 if h["tipo"] == "meme" else 1))
        y0 = int(H * im["zona_superior_relativa"])
        filtros.append(f"[{k}:v]scale={ancho_max}:{alto_max}:force_original_aspect_ratio=decrease,format=rgba,"
                       f"fade=t=in:st={h['t_on']}:d=0.18:alpha=1[im{k}]")
        filtros.append(f"[{actual}][im{k}]overlay=x=(W-w)/2:y={y0}+({alto_max}-h)/2:enable='between(t,{h['t_on']},{h['t_off']})'[o{k}]")
        actual = f"o{k}"
        huecos.append(h)
        k += 1
    filtros.append(f"[{actual}]format=yuv420p[v]")
    salida = destino / f"escena_{e['indice']:02d}.mp4"
    script = destino / f"escena_{e['indice']:02d}.filtro"
    script.write_text(";\n".join(filtros))
    ejecutar(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex_script", script, "-map", "[v]", "-an",
              "-t", f"{largo}", "-r", FPS, "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", salida])
    if ruta_clip:
        disponible = inspeccionar(ruta_clip)["duracion"] - ci["inicio"]
        necesario = largo * (0.5 if lenta else 1.0)
        if disponible < necesario - 0.05:
            problemas.append({"nivel": "aviso", "msg": f"Escena {e['nombre']}: el clip solo tiene {max(disponible, 0):.1f}s desde inicio={ci['inicio']} "
                                                       f"y hacen falta {necesario:.1f}s; se congela el último fotograma."})
    return {"archivo": str(salida), "sin_clip": sin_clip, "huecos": huecos, "area": area, "centro_planta": centro_planta,
            "clip": (clip["archivo"] if clip else None), "tramo": ([ci["inicio"], round(ci["inicio"] + largo * (0.5 if lenta else 1.0), 2)] if clip and ci else None)}


# --------------------------------------------------------------- subtítulos ---
def _ass_color(hex_rgb: str) -> str:
    h = hex_rgb.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def _t(seg: float) -> str:
    seg = max(0.0, seg)
    cs = int(round(seg * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def _limpio(s: str) -> str:
    return s.replace("{", "(").replace("}", ")").replace("\\", "").replace("\n", " ")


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


def generar_ass(plan: dict, tiempos: list[dict], voz: dict | None, aj: dict, y_texto: int) -> tuple[str, int]:
    """Texto principal ARRIBA (debajo del logo, y_texto) y subtítulos ABAJO centrados en una banda oscura. Nada en el centro."""
    s, d = aj["subtitulos"], aj["subtitulos"]["texto_destacado"]
    W, H = aj["video"]["ancho"], aj["video"]["alto"]
    yc = int(s["banda_y"] + s["banda_alto"] / 2)
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Voz,{s['fuente']},{s['tamano']},{_ass_color(s['color_texto'])},{_ass_color(s['color_resalte'])},{_ass_color(s['color_borde'])},&H80000000,-1,0,0,0,100,100,0,0,1,{s['grosor_borde']},3,5,60,60,0,1
Style: Destacado,{s['fuente']},{d['tamano']},{_ass_color(d['color_texto'])},{_ass_color(d['color_texto'])},{_ass_color(d['color_caja'])},{_ass_color(d['color_caja'])},-1,0,0,0,100,100,0,0,3,16,0,8,{d['margen_lateral']},{d['margen_lateral']},{y_texto},1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    lineas, n = [], 0
    por_indice = {e["indice"]: e for e in (voz or {}).get("escenas", [])}
    retraso = aj["voz"]["retraso_inicio_s"]
    for e, t in zip(plan["escenas"], tiempos):
        if e.get("texto", "").strip():
            limpio = _limpio(e["texto"]).upper()
            n_lineas = -(-len(limpio) // d["max_caracteres"])
            ancho = max(max(len(w) for w in limpio.split()), -(-len(limpio) // n_lineas))   # nunca se parte una palabra
            tx = "\\N".join(textwrap.wrap(limpio, ancho, break_long_words=False))  # líneas equilibradas
            lineas.append(f"Dialogue: 0,{_t(t['t0'] + 0.2)},{_t(t['t0'] + t['dur'] - 0.1)},Destacado,,0,0,0,,{tx}")
            n += 1
        palabras = por_indice.get(e["indice"], {}).get("palabras", [])
        base = t["t0"] + retraso
        bloques = trocear(palabras, s["max_palabras"], s["max_caracteres"])
        for b, bloque in enumerate(bloques):
            siguiente_bloque = base + bloques[b + 1][0]["inicio"] if b + 1 < len(bloques) else t["t0"] + t["dur"]
            for k, w in enumerate(bloque):
                ini = base + w["inicio"]
                fin = base + bloque[k + 1]["inicio"] if k + 1 < len(bloque) else min(base + w["fin"] + 0.12, siguiente_bloque)
                partes = []
                for j, x in enumerate(bloque):
                    txt = _limpio(x["texto"]).upper()
                    partes.append(f"{{\\c{_ass_color(s['color_resalte'])}}}{txt}{{\\c{_ass_color(s['color_texto'])}}}" if j == k else txt)
                lineas.append(f"Dialogue: 1,{_t(ini)},{_t(fin)},Voz,,0,0,0,,{{\\an5\\pos({W // 2},{yc})}}{' '.join(partes)}")
                n += 1
    return cab + "\n".join(lineas) + "\n", n


# -------------------------------------------------------------------- audio ---
def resolver_sonidos(plan, tiempos, huecos_por_escena, rutas, aj) -> tuple[list[dict], list[dict]]:
    """Hora exacta de cada efecto (s del vídeo final), con el motivo (acción con la que coincide)."""
    a = aj["audio"]
    efectos, avisos = [], []
    for e, t in zip(plan["escenas"], tiempos):
        h = huecos_por_escena.get(e["indice"], [])
        t_img = next((x["t_on"] for x in h if x["tipo"] in ("recorte", "almanaque")), None)
        if t_img is None and h:
            t_img = h[0]["t_on"]
        acciones = [("corte", 0.0)] if e["indice"] > 0 else []
        acciones += [(f"zoom:{i}", z["inicio"]) for i, z in enumerate(e["zooms"])] + [("texto", 0.2)] + [(f"imagen:{x['tipo']}", x["t_on"]) for x in h]
        for s in e["sfx"]:
            ruta = rutas.get(s["archivo"])
            if not ruta:
                continue
            an = s["ancla"]
            if an == "corte":
                rel, motivo = -0.05, "arranca justo antes del corte (transición)"
            elif an.startswith("zoom"):
                i = int(an.split(":")[1])
                rel = e["zooms"][i]["inicio"] - (0.05 if s["origen"] == "auto" else 0.0)
                motivo = f"coincide con el {'golpe de zoom' if e['zooms'][i].get('rapido') else 'zoom'} (t={e['zooms'][i]['inicio']:.2f} s de la escena)"
            elif an == "texto":
                rel, motivo = 0.2, "coincide con la aparición del texto principal"
            elif an == "imagen":
                rel = t_img if t_img is not None else 0.5
                motivo = "coincide con la aparición del recorte/ficha/meme"
            elif an == "t":
                rel = s["t"]
                cerca = [n for n, x in acciones if abs(x - rel) <= 0.3]
                motivo = f"hora fijada en el guion (t={rel:g}); " + (f"coincide con {cerca[0]}" if cerca else "NO coincide con ninguna acción")
                if not cerca:
                    avisos.append(f"Escena {e['nombre']}: el sonido {s['archivo']} con t={rel:g} no coincide con ningún zoom, texto, imagen o corte.")
            else:
                rel, motivo = max(0.3, t["dur"] - 1.2), "cerca del final de la escena"
            vol = a["volumen_voz"] * s["volumen"] / 100 * a["escala_sfx_guion"] if s["volumen"] is not None else a["volumen_sfx"]
            if an != "t":   # que dos efectos no arranquen a la vez: el segundo se retrasa un poco
                while any(abs((t["t0"] + rel) - x["inicio"]) < 0.06 for x in efectos if x["escena"] == e["nombre"]):
                    rel += 0.18
                    motivo += " (desplazado 0,18 s para no solaparse con otro efecto)"
            efectos.append({"archivo": ruta, "nombre": s["archivo"], "escena": e["nombre"], "inicio": max(0.0, round(t["t0"] + rel, 3)),
                            "t_escena": round(rel, 3), "vol": vol, "volumen_guion": s["volumen"], "origen": s["origen"], "motivo": motivo,
                            "max": None if s["origen"] == "guion" else a["sfx_max_s"], "normalizar": True})
    return efectos, avisos


def mezclar_audio(voz, tiempos, plan, efectos, musica, total: float, aj: dict, salida: Path, problemas: list, tmp: Path) -> dict:
    a = aj["audio"]
    por_indice = {e["indice"]: e for e in (voz or {}).get("escenas", [])}
    voces = [{"archivo": por_indice[e["indice"]]["archivo"], "inicio": t["t0"] + aj["voz"]["retraso_inicio_s"], "vol": a["volumen_voz"], "max": None}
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
        ms = int(round(ev["inicio"] * 1000))
        recorte = f"atrim=0:{ev['max']},asetpts=PTS-STARTPTS," if ev.get("max") else ""
        filtros.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,{recorte}volume={ev['vol']:.3f},adelay={ms}|{ms}[{etiqueta}]")
        idx += 1
        return True

    nv = [f"v{i}" for i, ev in enumerate(voces) if agregar(ev, f"v{i}")]
    nf = [f"f{i}" for i, ev in enumerate(efectos) if agregar(ev, f"f{i}")]
    grupos = ["base"]
    usos_voz = ["vozm", "vozst"] + (["vozs1"] if nf else []) + (["vozs2"] if (musica and nv) else [])
    if nv:
        filtros.append("".join(f"[{x}]" for x in nv) + f"amix=inputs={len(nv)}:normalize=0:duration=longest[voz]")
        filtros.append(f"[voz]asplit={len(usos_voz)}" + "".join(f"[{u}]" for u in usos_voz))
        grupos.append("vozm")
    if nf:
        filtros.append("".join(f"[{x}]" for x in nf) + f"amix=inputs={len(nf)}:normalize=0:duration=longest[fx]")
        if nv:   # los efectos bajan solos cuando habla la voz
            filtros.append("[fx][vozs1]sidechaincompress=threshold=0.015:ratio=8:attack=5:release=250:makeup=1[fxd]")
            filtros.append("[fxd]asplit=2[fxm][fxst]")
            grupos.append("fxm")
        else:
            filtros.append("[fx]asplit=2[fxm][fxst]")
            grupos.append("fxm")
    if musica:
        try:
            inspeccionar(musica)
            entradas.extend(["-stream_loop", "-1", "-i", musica])
            filtros.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{total},volume={a['volumen_musica']}[mus]")
            idx += 1
            if nv:
                filtros.append("[mus][vozs2]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=400[musd]")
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
    ejecutar(cmd)
    out = {"archivo": salida}
    for nombre in ("voz", "fx"):
        p = tmp / f"stem_{nombre}.wav"
        if p.exists():
            r = ejecutar(["ffmpeg", "-v", "info", "-i", p, "-af", "volumedetect", "-f", "null", "-"], check=False)
            m = re.search(r"max_volume:\s*(-?[\d.]+) dB", r.stderr or "")
            out[f"{nombre}_max_db"] = float(m.group(1)) if m else None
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
    escenas = []
    for e, t in zip(plan["escenas"], tiempos):
        if t["alargada_s"] > 0.05:
            log(f"  Escena {e['nombre']}: alargada {t['alargada_s']:.1f}s para que quepa la voz")
        ci = clips["escenas"].get(str(e["indice"]))
        if e.get("clip") and not ci and rutas.get(e["clip"]["archivo"]):
            ci = {"inicio": e["clip"]["inicio"], "area": list(area_util(rutas[e["clip"]["archivo"]], e["clip"]["inicio"])), "planta": None}
        x = renderizar_escena(e, t, ci or {}, rutas, aj, canal, tmp, problemas)
        escenas.append(x)
        log(f"  {e['nombre']}: CLIP {x['clip']} {x['tramo'][0]:.1f}-{x['tramo'][1]:.1f} s · encuadre {e['encuadre']} · movimiento {e['movimiento']}"
            f" · zoom {[(z['inicio'], z['escala']) for z in e['zooms']]} · centro planta {x['centro_planta']}" if x["clip"] else f"  {e['nombre']}: sin clip")
        if x["sin_clip"]:
            problemas.append({"nivel": "error", "msg": f"Escena {e['nombre']}: sin clip de gameplay (fondo de relleno)."})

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

    ass_txt, n_subs = generar_ass(plan, tiempos, voz, aj, y_texto)
    ass = tmp / "subtitulos.ass"
    ass.write_text(ass_txt, encoding="utf-8")

    huecos = {e["indice"]: x["huecos"] for e, x in zip(plan["escenas"], escenas)}
    efectos, av_sonidos = resolver_sonidos(plan, tiempos, huecos, rutas, aj)
    problemas += [{"nivel": "aviso", "msg": m_} for m_ in av_sonidos]
    mezcla = mezclar_audio(voz, tiempos, plan, efectos, res.get("musica"), total, aj, tmp / "mezcla.wav", problemas, tmp)

    # --- ensamblado final: transiciones (xfade) + banda oscura + logo + subtítulos, en una sola pasada
    n = len(escenas)
    entradas = []
    for x in escenas:
        entradas += ["-i", x["archivo"]]
    cadena = []
    if n == 1:
        ultimo = "0:v"
    else:
        acc = "0:v"
        for i in range(1, n):
            xf = camara.TRANSICIONES[plan["escenas"][i]["transicion"]]
            cadena.append(f"[{acc}][{i}:v]xfade=transition={xf}:duration={camara.DURACION_TRANSICION}:offset={tiempos[i]['t0']}[x{i}]")
            acc = f"x{i}"
        ultimo = acc
    s_ = aj["subtitulos"]
    cadena.append(f"[{ultimo}]drawbox=x=0:y={s_['banda_y']}:w=iw:h={s_['banda_alto']}:color=black@{s_['banda_opacidad']}:t=fill[vb]")
    ultimo = "vb"
    idx = n
    if ruta_logo:
        entradas += ["-i", ruta_logo]
        pos = POS_LOGO.get((logo["vertical"], logo["horizontal"]), POS_LOGO[("superior", "derecha")]).format(m=m)
        cadena.append(f"[{idx}:v]scale={lw}:-1,format=rgba[lg]")
        cadena.append(f"[{ultimo}][lg]overlay={pos}[vl]")
        ultimo = "vl"
        idx += 1
    cadena.append(f"[{ultimo}]ass=filename={ass}[vf]")
    entradas += ["-i", mezcla["archivo"]]
    script = tmp / "final.filtro"
    script.write_text(";\n".join(cadena))
    v = aj["video"]
    salida.parent.mkdir(parents=True, exist_ok=True)
    ejecutar(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex_script", script, "-map", "[vf]", "-map", f"{idx}:a",
              "-r", FPS, "-c:v", "libx264", "-preset", v["preset"], "-crf", v["crf"], "-pix_fmt", "yuv420p",
              "-c:a", "aac", "-b:a", v["audio_bitrate"], "-ar", "48000", "-movflags", "+faststart", "-t", f"{total}", salida])

    info = {"salida": str(salida), "duracion_montaje": total, "duracion_guion": plan["duracion"],
            "tiempos": tiempos, "subtitulos": n_subs,
            "escenas_sin_clip": [e["nombre"] for e, x in zip(plan["escenas"], escenas) if x["sin_clip"]],
            "escenas_info": [{"escena": e["nombre"], "t0": t["t0"], "dur": t["dur"], "clip": x["clip"], "tramo": x["tramo"], "area_juego": x["area"],
                              "encuadre": e["encuadre"], "movimiento": e["movimiento"], "zooms": e["zooms"], "centro_planta_lienzo": x["centro_planta"],
                              "transicion_entrada": e["transicion"], "imagenes": x["huecos"]}
                             for e, t, x in zip(plan["escenas"], tiempos, escenas)],
            "sonidos": [{k: ef[k] for k in ("escena", "nombre", "t_escena", "inicio", "volumen_guion", "origen", "motivo")} | {"ganancia": round(ef["vol"], 3)} for ef in efectos],
            "mezcla": {k: v_ for k, v_ in mezcla.items() if k != "archivo"},
            "pausas": clips.get("pausas", []),
            "logo_aplicado": bool(ruta_logo), "y_texto_principal": y_texto,
            "banda_subtitulos": [s_["banda_y"], s_["banda_y"] + s_["banda_alto"]],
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
