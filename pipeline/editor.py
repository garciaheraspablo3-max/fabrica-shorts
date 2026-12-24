"""Monta el Short: recorte vertical 9:16, logo, subtítulos sincronizados, recortes/memes, sonidos y música.

Uso:  python pipeline/editor.py --trabajo trabajo [--salida trabajo/short.mp4]
Necesita en trabajo/: plan.json (guion.py), voz.json (voz.py) y recursos.json (recursos.py).
Escribe el MP4 (H.264 + AAC, 1080x1920, 30 fps) y trabajo/montaje.json con tiempos y problemas.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import textwrap
import unicodedata
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import canal as cfg_canal
from pipeline.comun import cargar_ajustes, ejecutar, guardar_json, leer_json, log
from pipeline.inspeccion import inspeccionar

PUNTUACION = (".", ",", ";", ":", "!", "?", "…")


# ------------------------------------------------------------------ tiempos ---
def calcular_tiempos(plan: dict, voz: dict | None, aj: dict) -> list[dict]:
    """Duración real de cada escena. Si la voz no cabe, se alarga el corte del clip (la voz no se toca)."""
    v = aj["voz"]
    por_indice = {e["indice"]: e for e in (voz or {}).get("escenas", [])}
    t, out = 0.0, []
    for e in plan["escenas"]:
        planificada = e["fin"] - e["inicio"]
        ve = por_indice.get(e["indice"], {})
        dv = ve.get("duracion", 0.0)
        if ve.get("exacta"):   # voz grabada ya cortada a la medida de la escena: no se alarga nada
            necesaria = min(dv, planificada)
        else:
            necesaria = dv + ve.get("retraso", v["retraso_inicio_s"]) + v["margen_final_s"] if dv else 0.0
        dur = max(planificada, necesaria)
        out.append({"indice": e["indice"], "t0": round(t, 3), "dur": round(dur, 3), "planificada": planificada,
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
def renderizar_escena(e: dict, tiempo: dict, rutas: dict, ajustes: dict, canal: dict, destino: Path, problemas: list) -> dict:
    W, H, FPS = ajustes["video"]["ancho"], ajustes["video"]["alto"], ajustes["video"]["fps"]
    dur = tiempo["dur"]
    entradas, filtros = [], []
    clip = e.get("clip")
    ruta_clip = rutas.get(clip["archivo"]) if clip else None
    sin_clip = not ruta_clip
    vel = (clip or {}).get("velocidad", 1.0) or 1.0
    acel = f"setpts=(PTS-STARTPTS)/{vel:g}," if abs(vel - 1.0) > 1e-3 else ""  # CLIP ... velocidad=1.3
    if sin_clip:
        entradas += ["-f", "lavfi", "-t", f"{dur}", "-i", f"color=c=0x16213e:s={W}x{H}:r={FPS}"]
        filtros.append(f"[0:v]setsar=1,format=yuv420p[b0]")
    elif ajustes.get("layout", {}).get("modo") == "banda":
        # gameplay nítido en una banda central + el mismo clip, recortado 9:16 y desenfocado, rellenando todo el fondo
        lay = ajustes["layout"]
        ex = canal.get("encuadre_x", 0.5)
        bh, by = int(H * lay["banda_alto_relativo"]) // 2 * 2, int(H * lay["banda_y_relativa"])
        pw, ph = max(2, W // 8), max(2, H // 8)
        entradas += ["-ss", f"{clip['inicio']}", "-i", ruta_clip]
        arriba = lay.get("clip_recorte_arriba", 0)  # el gameplay trae el título de la comparación quemado arriba: se recorta
        corte = f"crop=iw:ih*{1 - arriba:.4f}:0:ih*{arriba:.4f}," if arriba else ""
        filtros.append(f"[0:v]{acel}fps={FPS},{corte}tpad=stop_mode=clone:stop_duration={dur + 1},split=2[ca][cb]")
        filtros.append(
            f"[ca]crop=w='min(iw\\,ih*9/16)':h='min(ih\\,iw*16/9)':x='(iw-ow)*{ex}':y='(ih-oh)/2',"
            f"scale={pw}:{ph},boxblur={lay['desenfoque']}:2,scale={W}:{H}:flags=bicubic,"
            f"eq=brightness=-{lay['oscurecer_fondo']}:saturation=1.1,setsar=1[fondo]")
        filtros.append(
            f"[cb]crop=w='min(iw\\,ih*{W}/{bh})':h='min(ih\\,iw*{bh}/{W})':x='(iw-ow)*{ex}':y='(ih-oh)/2',"
            f"scale={W}:{bh}:flags=lanczos,setsar=1[banda]")
        filtros.append(f"[fondo][banda]overlay=0:{by}:format=auto,format=yuv420p[b0]")
    else:
        ex = canal.get("encuadre_x", 0.5)
        entradas += ["-ss", f"{clip['inicio']}", "-i", ruta_clip]
        filtros.append(
            f"[0:v]{acel}fps={FPS},crop=w='min(iw\\,ih*9/16)':h='min(ih\\,iw*16/9)':x='(iw-ow)*{ex}':y='(ih-oh)/2',"
            f"scale={W}:{H}:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration={dur + 1}[b0]")
    actual = "b0"
    if e.get("zoom"):
        z = ajustes["zoom"]
        filtros.append(f"[{actual}]zoompan=z='1+{z['intensidad']}*min(on/{FPS}/{z['duracion_s']}\\,1)':"
                       f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}[bz]")
        actual = "bz"
    huecos = []
    k = 1
    im = ajustes["imagenes"]
    for h in huecos_imagenes(e, dur, ajustes):
        ruta = rutas.get(h["archivo"])
        if not ruta:
            continue  # fallback: sin recorte / sin meme (ya registrado como error en recursos.py)
        entradas += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur}", "-i", ruta]
        ancho_max = int(W * im["ancho_max_relativo"] * (1.08 if h["tipo"] == "meme" else 1))
        alto_max = int(H * im["alto_max_relativo"] * (1.15 if h["tipo"] == "meme" else 1))
        y0 = int(H * im["zona_superior_relativa"])
        filtros.append(
            f"[{k}:v]scale={ancho_max}:{alto_max}:force_original_aspect_ratio=decrease,format=rgba,"
            f"fade=t=in:st={h['t_on']}:d=0.18:alpha=1[im{k}]")
        filtros.append(
            f"[{actual}][im{k}]overlay=x=(W-w)/2:y={y0}+({alto_max}-h)/2:enable='between(t,{h['t_on']},{h['t_off']})'[o{k}]")
        actual = f"o{k}"
        huecos.append(h)
        k += 1
    filtros.append(f"[{actual}]format=yuv420p[v]")
    salida = destino / f"escena_{e['indice']:02d}.mp4"
    ejecutar(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex", ";".join(filtros), "-map", "[v]", "-an",
              "-t", f"{dur}", "-r", FPS, "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", salida])
    # el clip se acabó antes de tiempo: se congela el último fotograma
    if ruta_clip:
        disponible = (inspeccionar(ruta_clip)["duracion"] - clip["inicio"]) / vel
        if disponible < dur - 0.05:
            problemas.append({"nivel": "aviso", "msg": f"Escena {e['nombre']}: el clip solo tiene {max(disponible,0):.1f}s desde inicio={clip['inicio']} "
                                                       f"y la escena dura {dur:.1f}s; se congela el último fotograma."})
    return {"archivo": str(salida), "sin_clip": sin_clip, "huecos": huecos}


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


def _texto_sub(txt: str, s: dict) -> str:
    """Estilo del texto: GTA = minúsculas, sin tildes ni signos ("¿Qué pasa?" -> "que pasa"); PvZ = MAYÚSCULAS."""
    txt = _limpio(txt)
    if not s.get("minusculas"):
        return txt.upper()
    t = unicodedata.normalize("NFKD", txt.lower().replace("ñ", "\0"))   # la ñ se queda ("años", no "anos")
    t = "".join(c for c in t if not unicodedata.combining(c)).replace("\0", "ñ")
    t = re.sub(r"[^a-z0-9ñ ]+", "", t.replace("-", " "))
    return re.sub(r"\s+", " ", t).strip()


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


def generar_ass(plan: dict, tiempos: list[dict], voz: dict | None, aj: dict) -> tuple[str, int]:
    s, d = aj["subtitulos"], aj["subtitulos"]["texto_destacado"]
    W, H = aj["video"]["ancho"], aj["video"]["alto"]
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Voz,{s['fuente']},{s['tamano']},{_ass_color(s['color_texto'])},{_ass_color(s['color_resalte'])},{_ass_color(s['color_borde'])},&H80000000,{0 if s.get('minusculas') else -1},0,0,0,100,100,0,0,1,{s['grosor_borde']},{s.get('sombra', 3)},2,60,60,{s['margen_inferior']},1
Style: Destacado,{s['fuente']},{d['tamano']},{_ass_color(d['color_texto'])},{_ass_color(d['color_texto'])},{_ass_color(d['color_caja'])},{_ass_color(d['color_caja'])},-1,0,0,0,100,100,0,0,3,16,0,8,{d['margen_lateral']},{d['margen_lateral']},{d['margen_superior']},1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    lineas, n = [], 0
    por_indice = {e["indice"]: e for e in (voz or {}).get("escenas", [])}
    retraso = aj["voz"]["retraso_inicio_s"]
    resalte = s.get("resalte", True)
    pos = f"{{\\an5\\pos({W // 2},{int(H * s['posicion_y_relativa'])})}}" if s.get("posicion_y_relativa") else ""
    for e, t in zip(plan["escenas"], tiempos):
        if e.get("texto", "").strip():
            tx = "\\N".join(textwrap.wrap(_limpio(e["texto"]).upper(), d["max_caracteres"]))
            lineas.append(f"Dialogue: 0,{_t(t['t0'] + 0.2)},{_t(t['t0'] + t['dur'] - 0.1)},Destacado,,0,0,0,,{tx}")
            n += 1
        palabras = por_indice.get(e["indice"], {}).get("palabras", [])
        base = t["t0"] + por_indice.get(e["indice"], {}).get("retraso", retraso)
        bloques = trocear(palabras, s["max_palabras"], s["max_caracteres"])
        for b, bloque in enumerate(bloques):
            siguiente_bloque = base + bloques[b + 1][0]["inicio"] if b + 1 < len(bloques) else t["t0"] + t["dur"]
            if not resalte:  # un solo subtítulo por bloque (como los Shorts de referencia): aparece entero y se queda hasta el siguiente
                txt = _texto_sub(" ".join(x["texto"] for x in bloque), s)
                if txt:
                    ini = base + bloque[0]["inicio"]
                    fin = min(max(base + bloque[-1]["fin"] + 0.12, ini + 0.3), siguiente_bloque)
                    lineas.append(f"Dialogue: 1,{_t(ini)},{_t(fin)},Voz,,0,0,0,,{pos}{txt}")
                    n += 1
                continue
            for k, w in enumerate(bloque):
                ini = base + w["inicio"]
                fin = base + bloque[k + 1]["inicio"] if k + 1 < len(bloque) else min(base + w["fin"] + 0.12, siguiente_bloque)
                partes = []
                for j, x in enumerate(bloque):
                    txt = _texto_sub(x["texto"], s)
                    partes.append(f"{{\\c{_ass_color(s['color_resalte'])}}}{txt}{{\\c{_ass_color(s['color_texto'])}}}" if j == k else txt)
                lineas.append(f"Dialogue: 1,{_t(ini)},{_t(fin)},Voz,,0,0,0,,{pos}{' '.join(partes)}")
                n += 1
    return cab + "\n".join(lineas) + "\n", n


# -------------------------------------------------------------------- audio ---
def eventos_audio(plan, tiempos, voz, huecos_por_escena, rutas, aj, problemas) -> tuple[list[dict], list[dict]]:
    """(voces, efectos) con inicio en segundos del vídeo final."""
    a = aj["audio"]
    por_indice = {e["indice"]: e for e in (voz or {}).get("escenas", [])}
    voces, efectos = [], []
    for e, t in zip(plan["escenas"], tiempos):
        v = por_indice.get(e["indice"])
        if v and v.get("archivo"):
            voces.append({"archivo": v["archivo"], "inicio": t["t0"] + v.get("retraso", aj["voz"]["retraso_inicio_s"]), "vol": a["volumen_voz"], "max": None})
        h = huecos_por_escena.get(e["indice"], [])
        t_img = next((x["t_on"] for x in h if x["tipo"] in ("recorte", "almanaque")), None)
        t_meme = next((x["t_on"] for x in h if x["tipo"] == "meme"), None)
        for s in e.get("sfx", []):
            ruta = rutas.get(s["archivo"])
            if not ruta:
                continue
            c = s["cuando"]
            rel = {"transicion": -0.12, "zoom": 0.0, "imagen": t_img, "meme": t_meme, "inicio": 0.3, "logo": 0.05}.get(c, 0.0)
            if rel is None:
                rel = 0.3
            if s.get("en") is not None:  # SONIDO: x.mp3 en=2.5 -> a los 2,5 s de empezar la escena
                rel = min(float(s["en"]), max(0.0, t["dur"] - 0.3))
            vol = a["volumen_voz"] * s["volumen"] / 100 if s["volumen"] is not None else a["volumen_sfx"]
            tipo = "meme" if s["origen"] == "guion" else ("pop" if c in ("logo", "imagen") else "transicion")
            factor = (s["volumen"] / a.get("volumen_meme_por_defecto", 100)) if (tipo == "meme" and s["volumen"] is not None) else 1.0
            fundido = {"fundido_s": a.get("meme_fundido_s", 0.8), "max_fundido": a["meme_max_s"]} if (tipo == "meme" and a.get("meme_max_s")) else {}
            efectos.append({"archivo": ruta, "inicio": max(0.0, t["t0"] + rel), "vol": vol, "tipo": tipo, "factor": factor, **fundido,
                            "max": None if s["origen"] == "guion" else a["sfx_max_s"]})
    # sonido original del gameplay (coches, golpes...) por debajo de la música, si el canal lo pide
    vol_clip = a.get("volumen_clip", 0) or 0
    if vol_clip > 0:
        con_audio: dict[str, bool] = {}
        for e, t in zip(plan["escenas"], tiempos):
            clip = e.get("clip")
            ruta = rutas.get(clip["archivo"]) if clip else None
            if ruta and ruta not in con_audio:
                try:
                    con_audio[ruta] = inspeccionar(ruta)["audio"] is not None
                except Exception:
                    con_audio[ruta] = False
            if ruta and con_audio[ruta]:  # un gameplay sin pista de audio simplemente no aporta sonido
                vel = clip.get("velocidad", 1.0) or 1.0
                efectos.append({"archivo": ruta, "inicio": t["t0"], "desde": clip["inicio"], "vol": vol_clip,
                                "max": round(t["dur"] * vel, 3), "velocidad": vel})
    return voces, efectos


_MEDIAS: dict[str, tuple[float, float]] = {}


def nivel_db(ruta, segundos: float = 90.0) -> tuple[float, float]:
    """(volumen medio, pico) en dBFS de un audio (los primeros 'segundos'); se guarda para no medir dos veces."""
    clave = str(ruta)
    if clave not in _MEDIAS:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-t", f"{segundos}", "-i", str(ruta), "-vn", "-af", "volumedetect", "-f", "null", "-"],
                           capture_output=True, text=True)
        med = re.search(r"mean_volume:\s*(-?[\d.]+)", r.stderr)
        pico = re.search(r"max_volume:\s*(-?[\d.]+)", r.stderr)
        _MEDIAS[clave] = (float(med.group(1)) if med else -20.0, float(pico.group(1)) if pico else 0.0)
    return _MEDIAS[clave]


def volumen_nivelado(archivo, tipo: str, ref_db: float, a: dict, factor: float = 1.0) -> float | None:
    """Volumen para que el sonido quede a niveles_db[tipo] dB respecto a la voz (medio), sin que su pico pase de
    ref + pico_max_db. Así un whoosh grabado muy fuerte suena igual que uno flojo. None = el canal no nivela ese tipo."""
    niveles = a.get("niveles_db") or {}
    if tipo not in niveles:
        return None
    media, pico = nivel_db(archivo)
    if media < -80:
        return 0.0
    g = ref_db + niveles[tipo] - media
    if tipo != "musica":  # la música es continua: su pico lo controla el limitador final, no se limita aquí
        g = min(g, ref_db + a.get("pico_max_db", 6.0) - pico)
    g = max(-40.0, min(15.0, g))
    return round(10 ** (g / 20) * factor, 4)


def mezclar_audio(voces, efectos, musica, total: float, aj: dict, salida: Path, problemas: list) -> Path:
    a = aj["audio"]
    ref_db = -19.0  # nivel medio de referencia (el de la voz, si la hay)
    if a.get("niveles_db") and voces:
        medias = sorted(nivel_db(v["archivo"])[0] for v in voces if Path(v["archivo"]).exists())
        medias = [m for m in medias if m > -60]
        if medias:
            ref_db = medias[len(medias) // 2]
    entradas = ["-f", "lavfi", "-t", f"{total}", "-i", "anullsrc=r=48000:cl=stereo"]
    filtros = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo[base]"]
    idx = 1

    def agregar(ev, etiqueta):
        nonlocal idx
        try:
            if inspeccionar(ev["archivo"])["audio"] is None:
                raise ValueError("sin pista de audio")
        except Exception as ex:
            problemas.append({"nivel": "error", "msg": f"Audio no utilizable {Path(ev['archivo']).name}: {ex}"})
            return False
        if ev.get("tipo"):
            nivelado = volumen_nivelado(ev["archivo"], ev["tipo"], ref_db, a, ev.get("factor", 1.0))
            if nivelado is not None:
                log(f"  Nivel {ev['tipo']:<10} {Path(ev['archivo']).name}: medio {nivel_db(ev['archivo'])[0]:.1f} dB -> volumen x{nivelado:g}")
                ev = {**ev, "vol": nivelado}
        if ev.get("desde") is not None:  # tramo de un archivo largo (sonido del propio gameplay)
            entradas.extend(["-ss", f"{ev['desde']}", "-t", f"{ev['max']}", "-i", ev["archivo"]])
        else:
            entradas.extend(["-i", ev["archivo"]])
        ms = int(round(ev["inicio"] * 1000))
        if ev.get("fundido_s") and ev.get("desde") is None:   # meme largo: se corta y se apaga poco a poco
            dur = inspeccionar(ev["archivo"])["duracion"] or 0
            if dur > ev["max_fundido"]:
                ev = {**ev, "max": ev["max_fundido"]}
                f = min(ev["fundido_s"], ev["max_fundido"] / 2)
                ev["_fade"] = f"afade=t=out:st={ev['max_fundido'] - f:.2f}:d={f:.2f},"
        recorte = f"atrim=0:{ev['max']},asetpts=PTS-STARTPTS," if ev.get("max") else ""
        recorte += ev.get("_fade", "")
        if abs((ev.get("velocidad") or 1.0) - 1.0) > 1e-3:
            vel = ev["velocidad"]
            while vel < 0.5:   # atempo no baja de 0.5: se encadenan varios
                recorte += "atempo=0.5,"
                vel /= 0.5
            recorte += f"atempo={vel:g},"
        filtros.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,{recorte}volume={ev['vol']:.3f},adelay={ms}|{ms}[{etiqueta}]")
        idx += 1
        return True

    nv = [f"v{i}" for i, ev in enumerate(voces) if agregar(ev, f"v{i}")]
    nf = [f"f{i}" for i, ev in enumerate(efectos) if agregar(ev, f"f{i}")]
    grupos = ["base"]
    if nv:
        filtros.append("".join(f"[{x}]" for x in nv) + f"amix=inputs={len(nv)}:normalize=0:duration=longest[voz]")
    if nf:
        filtros.append("".join(f"[{x}]" for x in nf) + f"amix=inputs={len(nf)}:normalize=0:duration=longest[fx]")
        grupos.append("fx")
    if musica:
        try:
            inspeccionar(musica)
            entradas.extend(["-stream_loop", "-1", "-i", musica])
            vol_mus = volumen_nivelado(musica, "musica", ref_db, a)
            vol_mus = a["volumen_musica"] if vol_mus is None else vol_mus
            log(f"  Música {Path(musica).name}: medio {nivel_db(musica)[0]:.1f} dB -> volumen x{vol_mus:g} (voz {ref_db:.1f} dB)")
            filtros.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{total},volume={vol_mus}[mus]")
            idx += 1
            if nv:
                filtros.append("[voz]asplit=2[vozm][vozs]")
                # la voz se alarga con silencio hasta el final: si no, la música se cortaría donde acaba la última frase
                filtros.append(f"[vozs]apad,atrim=0:{total}[vozsc]")
                filtros.append(f"[mus][vozsc]sidechaincompress=threshold=0.02:ratio={a.get('ducking_ratio', 10)}:attack=15:release=400[musd]")
                grupos.append("musd")
            else:
                grupos.append("mus")
        except Exception as ex:
            problemas.append({"nivel": "aviso", "msg": f"Música no utilizable: {ex}"})
    if nv:
        grupos.append("vozm" if musica and "musd" in grupos else "voz")
    filtros.append("".join(f"[{g}]" for g in grupos) + f"amix=inputs={len(grupos)}:normalize=0:duration=first[mix]")
    filtros.append(f"[mix]loudnorm=I={a['lufs']}:TP=-1.5:LRA=11,alimiter=limit=0.94,aresample=48000,atrim=0:{total}[out]")
    ejecutar(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex", ";".join(filtros), "-map", "[out]",
              "-t", f"{total}", "-c:a", "pcm_s16le", salida])
    return salida


# --------------------------------------------------------------- logo + año ---
def _ruta_fuente(nombre: str) -> str | None:
    try:
        r = subprocess.run(["fc-match", "-f", "%{file}|%{family}", nombre], capture_output=True, text=True)
        ruta, _, fam = (r.stdout or "").partition("|")
        if ruta and nombre.lower() in fam.lower():
            return ruta
    except OSError:
        pass
    return next((f for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",) if Path(f).exists()), None)


def logo_con_anio(ruta: str, anio, destino: Path, aj: dict) -> Path:
    """Logo del juego con el año escrito debajo (los PNG de Drive no lo llevan): blanco, grueso, con borde negro."""
    from PIL import Image, ImageDraw, ImageFont
    v, lay = aj["video"], aj["layout"]["logo_juego"]
    caja_w, caja_h = int(v["ancho"] * lay["caja_ancho_relativo"]), int(v["alto"] * lay["caja_alto_relativo"])
    tam, borde = lay.get("anio_tamano", 56), lay.get("anio_borde", 6)
    fuente_ruta = _ruta_fuente(aj["subtitulos"]["fuente"])
    try:
        fuente = ImageFont.truetype(fuente_ruta, tam) if fuente_ruta else ImageFont.load_default()
    except OSError:
        fuente = ImageFont.load_default()
    logo = Image.open(ruta).convert("RGBA")
    alto_anio = int(tam * 1.2) + borde if anio else 0
    logo.thumbnail((caja_w, max(10, caja_h - alto_anio)), Image.LANCZOS)
    lienzo = Image.new("RGBA", (caja_w, logo.height + alto_anio), (0, 0, 0, 0))
    lienzo.paste(logo, ((caja_w - logo.width) // 2, 0), logo)
    if anio:
        d = ImageDraw.Draw(lienzo)
        d.text((caja_w // 2, logo.height + alto_anio // 2), str(anio), font=fuente, anchor="mm", fill=(255, 255, 255, 255),
               stroke_width=borde, stroke_fill=(0, 0, 0, 255))
    destino.parent.mkdir(parents=True, exist_ok=True)
    lienzo.save(destino)
    return destino


# ------------------------------------------------------------------- montaje ---
POS_LOGO = {("superior", "derecha"): "W-w-{m}:{m}", ("superior", "izquierda"): "{m}:{m}",
            ("inferior", "derecha"): "W-w-{m}:H-h-{m}", ("inferior", "izquierda"): "{m}:H-h-{m}"}


def _alto_imagen(ruta: str) -> int:
    from PIL import Image
    with Image.open(ruta) as im:
        return im.height


def montar(trabajo: Path, salida: Path, canal_nombre: str | None = None) -> dict:
    plan = leer_json(trabajo / "plan.json")
    aj = cargar_ajustes(canal_nombre or plan.get("canal"))
    voz = leer_json(trabajo / "voz.json") if (trabajo / "voz.json").exists() else None
    res = leer_json(trabajo / "recursos.json") if (trabajo / "recursos.json").exists() else {"rutas": {}, "errores": [], "avisos": [], "musica": None}
    canal = cfg_canal(canal_nombre or plan.get("canal", "pvz"))
    rutas = res["rutas"]
    problemas: list[dict] = [{"nivel": "error", "msg": m} for m in res["errores"]] + [{"nivel": "aviso", "msg": m} for m in res["avisos"]]
    if voz is None:
        problemas.append({"nivel": "error", "msg": "No hay voz.json: el Short no tiene narración."})
    tmp = trabajo / "montaje"
    tmp.mkdir(parents=True, exist_ok=True)

    tiempos = calcular_tiempos(plan, voz, aj)
    total = round(sum(t["dur"] for t in tiempos), 3)
    log(f"Duración total del montaje: {total:.1f}s (guion: {plan['duracion']:.0f}s)")
    escenas = []
    # ENCUADRE: en el guion mueve el recorte horizontal de todo el Short (ej. 0.6 = un poco más de la parte derecha)
    encuadre_canal = {**canal, "encuadre_x": plan["encuadre_x"]} if plan.get("encuadre_x") is not None else canal
    for e, t in zip(plan["escenas"], tiempos):
        if t["alargada_s"] > 0.05:
            log(f"  Escena {e['nombre']}: alargada {t['alargada_s']:.1f}s para que quepa la voz")
        escenas.append(renderizar_escena(e, t, rutas, aj, encuadre_canal, tmp, problemas))
        if escenas[-1]["sin_clip"]:
            problemas.append({"nivel": "error", "msg": f"Escena {e['nombre']}: sin clip de gameplay (fondo de relleno)."})
    lista = tmp / "lista.txt"
    lista.write_text("".join(f"file '{Path(x['archivo']).resolve()}'\n" for x in escenas))
    unido = tmp / "unido.mp4"
    ejecutar(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", unido])

    ass_txt, n_subs = generar_ass(plan, tiempos, voz, aj)
    ass = tmp / "subtitulos.ass"
    ass.write_text(ass_txt, encoding="utf-8")

    huecos = {e["indice"]: x["huecos"] for e, x in zip(plan["escenas"], escenas)}
    voces, efectos = eventos_audio(plan, tiempos, voz, huecos, rutas, aj, problemas)
    audio = mezclar_audio(voces, efectos, res.get("musica"), total, aj, tmp / "mezcla.wav", problemas)

    v = aj["video"]
    entradas = ["-i", unido]
    cadena = []
    ultimo = "0:v"
    logo = plan.get("logo")
    ruta_logo = rutas.get(logo["archivo"]) if logo else None
    if ruta_logo:
        entradas += ["-i", ruta_logo]
        m = aj["logo"]["margen"]
        pos = POS_LOGO.get((logo["vertical"], logo["horizontal"]), POS_LOGO[("superior", "derecha")]).format(m=m)
        cadena.append(f"[1:v]scale={int(v['ancho'] * aj['logo']['ancho_relativo'])}:-1,format=rgba[lg]")
        cadena.append(f"[0:v][lg]overlay={pos}[vl]")
        ultimo = "vl"
    n_in = 2 if ruta_logo else 1
    lay = aj.get("layout", {}).get("logo_juego")
    logos_juego = 0
    for e, t in zip(plan["escenas"], tiempos):  # logo del juego (JUEGO:) arriba y centrado, solo durante su escena
        ruta = rutas.get(e["juego"]["logo"]) if e.get("juego") and lay else None
        if not ruta:
            continue
        cw, ch = int(v["ancho"] * lay["caja_ancho_relativo"]), int(v["alto"] * lay["caja_alto_relativo"])
        t0, t1 = t["t0"], t["t0"] + t["dur"]
        if lay.get("anio") and e["juego"].get("anio"):
            ruta = str(logo_con_anio(ruta, e["juego"]["anio"], tmp / f"logo_{e['indice']:02d}.png", aj))
            ch = _alto_imagen(ruta)  # la imagen ya viene al tamaño de la caja (ancho) y con el año debajo
        entradas += ["-loop", "1", "-framerate", str(v["fps"]), "-t", f"{total}", "-i", ruta]
        cadena.append(f"[{n_in}:v]scale={cw}:{ch}:force_original_aspect_ratio=decrease,format=rgba,"
                      f"fade=t=in:st={t0}:d={lay['aparicion_s']}:alpha=1[lj{n_in}]")
        cadena.append(f"[{ultimo}][lj{n_in}]overlay=x=(W-w)/2:y={int(v['alto'] * lay['y_relativa'])}:"
                      f"enable='between(t,{t0},{t1})'[vj{n_in}]")
        ultimo = f"vj{n_in}"
        n_in += 1
        logos_juego += 1
    cadena.append(f"[{ultimo}]ass=filename={ass}[vf]")
    entradas += ["-i", audio]
    idx_audio = n_in
    salida.parent.mkdir(parents=True, exist_ok=True)
    ejecutar(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex", ";".join(cadena), "-map", "[vf]", "-map", f"{idx_audio}:a",
              "-r", v["fps"], "-c:v", "libx264", "-preset", v["preset"], "-crf", v["crf"], "-pix_fmt", "yuv420p",
              "-c:a", "aac", "-b:a", v["audio_bitrate"], "-ar", "48000", "-movflags", "+faststart", "-t", f"{total}", salida])

    info = {"salida": str(salida), "duracion_montaje": total, "duracion_guion": plan["duracion"],
            "tiempos": tiempos, "subtitulos": n_subs, "escenas_sin_clip": [e["nombre"] for e, x in zip(plan["escenas"], escenas) if x["sin_clip"]],
            "logo_aplicado": bool(ruta_logo), "logos_de_juego": logos_juego, "efectos_de_sonido": len(efectos), "voces": len(voces),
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
