"""PRUEBA de los primeros 60 s (intro). No monta el vídeo entero.

Plan por frases (tiempos reales de trabajo/narracion_tiempos.json):
  0,0-1,7   negro + ALERTA / VIDEOJUEGOS PELIGROSOS + sirena
  1,7-7,1   2545: muro de zombis y bomba; congelado en la explosión + vine boom
  7,1-9,6   entra el girasol enfadado (1580) sobre el cráter; "al suelo" -> golpe
  9,6-12,1  PvZ de verdad (2 s) con "EL ORIGINAL"; girasol pulgares arriba (8535)
  12,1-18,1 2539 con sello NO y COPIA; copias dentro de copias
  18,1-22,4 PvZ de verdad congelado que se emborrona ("foto borrosa"); girasol pensando (8533)
  22,4-24,5 meme gafas "deal with it" ("Esto lo hago yo en cinco minutos")
  24,5-27,7 césped + girasol saludando (8532) + rótulo ZonGirasol
  27,7-34,8 mosaico de las 4 copias; girasol pulgares arriba en "instalarlas"
  34,8-36,2 "Y casi me arrepiento": girasol pensando (1576) + drama
  36,2-39,9 meme nervioso sudando + latidos; hombre que salta asustado en "susto"
  39,9-41,4 icono de Angry Plants (foto de la carpeta), clic
  41,4-55,0 2541 pantalla blanca en cámara lenta (x0,27), zoom a la barrita; sin música
  52,0      meme fantasma en "fantasma"
  55,0-59,3 errores de Windows + pantallazo azul ("Ya está")
  57,5      trollface en "señor ruso"
  58,6-60   girasol enfadado con humo (8534)
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import motor as M  # noqa: E402
from fuentes import ruta  # noqa: E402

BASE = M.BASE
W, H = M.W, M.H
T_FIN = 60.0
NAR = json.loads((BASE / "trabajo" / "narracion_tiempos.json").read_text())
GIR = BASE / "clips" / "girasol"
PVZ = BASE / "media" / "gameplay_pvz_normal"
SFX = BASE / "clips" / "sfx"
SFX2 = BASE / "media" / "shorts_efectos-sonido"
MUS = BASE / "media" / "musica"


def palabra(w, despues=0.0):
    """Inicio de la primera palabra que empieza por w a partir del segundo `despues`."""
    for c in NAR["clausulas"]:
        for p in c["palabras"]:
            if p["ini"] >= despues - 0.05 and re.sub(r"[^\wáéíóúñ]", "", p["w"].lower()).startswith(w.lower()):
                return p["ini"]
    raise KeyError(w)


def girasol(cod, alto=1250):
    f = next(GIR.glob(f"{cod}_*.png"))
    return M.imagen(f, alto=alto)


def cesped():
    """Fondo de césped a cuadros (dibujado, sin copyright)."""
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    c = 160
    for y in range(0, H + c, c):
        for x in range(0, W + c, c):
            par = ((x // c) + (y // c)) % 2
            d.rectangle((x, y, x + c, y + c), fill=(86, 170, 48) if par else (104, 188, 58))
    im = im.filter(ImageFilter.GaussianBlur(3))
    # viñeta suave
    v = Image.new("L", (W, H), 0)
    ImageDraw.Draw(v).ellipse((-300, -250, W + 300, H + 250), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(160))
    im = Image.composite(im, Image.new("RGB", (W, H), (30, 70, 20)), v)
    return M.Fija(im.convert("RGBA"))


def con_borde(fuente, grosor=10, color=(255, 255, 255)):
    class B:
        def __call__(self, lt):
            im = fuente(lt).convert("RGBA")
            out = Image.new("RGBA", (im.width + 2 * grosor, im.height + 2 * grosor), (*color, 255))
            out.paste(im, (grosor, grosor))
            return out

        def cerrar(self):
            fuente.cerrar()
    return B()


def foto_pvz():
    """Un fotograma del PvZ de verdad (nítido y borroso) para la 'foto borrosa'."""
    import subprocess
    out = BASE / "trabajo" / "prueba60_pvz.png"
    if not out.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "213", "-i", str(PVZ / "Nivel.1-4Dia.mp4"),
                        "-frames:v", "1", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
                        str(out)], check=True)
    return Image.open(out).convert("RGBA")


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


def plan():
    C, S = [], []        # capas, sonidos (t, archivo, lufs, ini, dur)
    add = C.append

    # --- 0. ALERTA
    add(M.Capa(0, 1.66, M.color((0, 0, 0)), z=0))
    add(M.Capa(0.05, 1.66, M.rotulo("¡ALERTA!", 170, relleno=(235, 30, 30), grosor=12), M.pop(W / 2, 420), z=50))
    add(M.Capa(0.55, 1.66, M.rotulo("VIDEOJUEGOS PELIGROSOS", 96), M.pop(W / 2, 640), z=50))
    S.append((0.0, SFX / "sfx_05_sonido_alerta.wav", -19, 0, 1.6))

    # --- 1. bomba 2545
    t0 = 1.66
    t_exp = t0 + 4.0          # fuente 7,0 s = explosión
    def tmap_bomba(lt):
        t = t0 + lt
        if t < t_exp:
            return 3.0 + lt
        if t < t_exp + 0.55:
            return 7.0
        return min(7.0 + (t - t_exp - 0.55), 8.4)
    bomba = M.Video(ruta("2545"), 3.0, 8.4, (W, H), crop="1618:910:500:120", tmap=tmap_bomba)
    F = (1460, 849)
    s1 = 1.35
    anim = M.zoom(1.0, s1, W / 2, H / 2, F[0] - (F[0] - W / 2) * s1, F[1] - (F[1] - H / 2) * s1)
    anim = M.temblor(M.golpe(anim, t_exp - t0, 0.12, 0.3), t_exp - t0, 0.45, 22)
    add(M.Capa(t0, 9.59, bomba, anim, z=0, nombre="2545"))
    add(M.Capa(t_exp, t_exp + 0.12, M.color((255, 255, 255)), M.fundido(M.quieto(), sale=0.12), z=40))
    S.append((t_exp, SFX2 / "vine-boom.mp3", -15, 0, None))
    # oscurece el cráter cuando entra el girasol
    add(M.Capa(7.13, 9.59, M.color((0, 0, 0)), M.fundido(M.quieto(a=0.35), entra=0.3), z=5))

    # --- 2. girasol enfadado (1580): "se me cayó el móvil al suelo"
    g = M.desliza((W + 400, 1240), (1420, 1110), t=0.35)
    t_suelo = palabra("suelo", 7.1)
    add(M.Capa(7.13, 9.59, girasol("1580"), M.temblor(g, t_suelo - 7.13, 0.4, 26), z=20))
    S.append((7.13, SFX2 / "whoosh.mp3", -24, 0, None))
    S.append((t_suelo, SFX2 / "thud.mp3", -17, 0, None))

    # --- 3. PvZ de verdad: "PvZ es mi juego favorito"
    real = M.Video(PVZ / "Gameplay Nivel Día 2.mp4", 60.0, 62.8, (W, H))
    add(M.Capa(9.59, 12.15, real, M.fundido(M.zoom(1.0, 1.08), entra=0.15), z=0, nombre="pvz_real"))
    add(M.Capa(9.75, 12.15, M.rotulo("EL ORIGINAL", 90, fondo=(30, 150, 50, 235), grosor=6), M.pop(W / 2, 110),
               z=50))
    add(M.Capa(10.0, 12.15, girasol("8535", 1150), M.desliza((W + 400, 1180), (1560, 1080)), z=20))
    S.append((9.75, SFX / "sfx_29_ding.wav", -21, 0, None))

    # --- 4. 2539: "esto NO es Plantas contra Zombis" / copias dentro de copias
    lado = lambda ini: M.Video(ruta("2539"), ini, ini + 7, (W, H), crop="1920:910:240:120")  # noqa: E731
    add(M.Capa(12.15, 18.14, lado(160.0), M.zoom(1.0, 1.06), z=0, nombre="2539"))
    t_no = palabra("NO", 12.1)
    add(M.Capa(t_no, 14.9, M.rotulo("NO", 260, relleno=(235, 30, 30), grosor=14, rot=-12),
               M.pop(W / 2, H / 2 - 40, 1.0, entra=0.18), z=50))
    S.append((t_no, SFX / "sfx_23_incorrecto.wav", -18, 0, None))
    t_c1 = palabra("copia", 14.9)
    add(M.Capa(t_c1, 18.14, M.rotulo("COPIA", 150, relleno=(255, 225, 53), grosor=12, rot=8),
               M.pop(400, 190, 1.0, entra=0.18), z=50))
    S.append((t_c1, SFX / "sfx_51_pop.wav", -20, 0, None))
    t_cs = [palabra("copia", t_c1 + 0.5)]
    t_cs.append(palabra("copia", t_cs[-1] + 0.3))
    t_cs.append(palabra("copia", t_cs[-1] + 0.3))
    for k, tc in enumerate(t_cs):
        s = 0.62 ** (k + 1)
        add(M.Capa(tc, 18.14, con_borde(lado(160.0 + (tc - 12.15)), 14), M.pop(W / 2 + 60 * (k + 1), H / 2 + 30 * (k + 1), s,
                                                                               entra=0.2), z=10 + k))
        S.append((tc, SFX / "sfx_51_pop.wav", -20 + k, 0, None))

    # --- 5. foto borrosa del original + girasol pensando con ?
    foto = foto_pvz()
    t_borr = palabra("foto", 18.1)
    add(M.Capa(18.14, 24.52, Emborronar(foto, t_borr - 18.14, t_borr - 18.14 + 0.9), M.zoom(1.0, 1.1), z=0))
    add(M.Capa(18.4, 22.43, girasol("8533", 1200), M.desliza((-400, 1200), (420, 1100), hacia=(-500, 1100)), z=20))
    S.append((18.4, SFX2 / "whoosh.mp3", -24, 0, None))

    # --- 6. "Esto lo hago yo en cinco minutos": gafas deal with it
    gafas, _ = M.meme("8495_141", ancho=1300)
    add(M.Capa(22.43, 24.52, gafas, M.pop(W / 2, H / 2 - 40), z=30, nombre="8495_141"))
    S.append((22.43, BASE / M.catalogo()[0]["8495_141"]["archivo"], -20, 0, 2.1))
    t_min = palabra("cinco", 22.4)
    add(M.Capa(t_min, 24.52, M.rotulo("EN 5 MINUTOS", 110, relleno=(255, 225, 53), grosor=10), M.pop(W / 2, 140),
               z=50))

    # --- 7. Hola, soy ZonGirasol
    add(M.Capa(24.52, 27.72, cesped(), z=0))
    add(M.Capa(24.52, 27.72, girasol("8532", 1300), M.desliza((-500, 1250), (620, 1160)), z=20))
    add(M.Capa(24.9, 27.72, M.rotulo("ZonGirasol", 150, relleno=(255, 225, 53), grosor=12),
               M.desliza((W + 700, 430), (1320, 430)), z=50))
    t_vida = palabra("jugarme", 24.5)
    add(M.Capa(t_vida, 27.72, M.rotulo("me juego la vida", 70, grosor=8), M.pop(1320, 600), z=50))
    S.append((24.52, SFX2 / "whoosh.mp3", -22, 0, None))
    S.append((t_vida, SFX / "sfx_33_drama.wav", -22, 0, None))

    # --- 8. mosaico de las 4 copias
    add(M.Capa(27.72, 34.77, M.color((15, 15, 15)), z=0))
    celdas = [("2541", 116.0, "1080:488:0:956", "cubrir"), ("2544", 98.0, "472:1080:664:0", "contener"),
              ("2538", 26.0, "1618:910:400:120", "cubrir"), ("2539", 30.0, "1920:910:240:120", "cubrir")]
    pos = [(W / 4 + 10, H / 4 + 10), (3 * W / 4 - 10, H / 4 + 10), (W / 4 + 10, 3 * H / 4 - 10),
           (3 * W / 4 - 10, 3 * H / 4 - 10)]
    for k, ((al, ini, cr, aj), p) in enumerate(zip(celdas, pos)):
        tk = 27.85 + 0.55 * k
        v = M.Video(ruta(al), ini, ini + 8, (920, 518), crop=cr, ajuste=aj)
        add(M.Capa(tk, 34.77, con_borde(v, 6), M.pop(*p, 1.0, entra=0.22), z=5 + k, nombre=al))
        S.append((tk, SFX / "sfx_51_pop.wav", -22, 0, None))
    t_inst = palabra("instalarlas", 31)
    add(M.Capa(t_inst, 34.77, girasol("8535", 1250), M.desliza((W / 2, H + 700), (W / 2, 1150)), z=20))
    S.append((t_inst, SFX2 / "whoosh.mp3", -22, 0, None))

    # --- 9. Y casi me arrepiento
    add(M.Capa(34.77, 36.21, cesped(), z=0))
    add(M.Capa(34.77, 36.21, girasol("1576", 1300), M.golpe(M.quieto(W / 2, 1150), 0.15, 0.15, 0.35), z=20))
    S.append((34.80, SFX / "sfx_33_drama.wav", -17, 0, None))

    # --- 10. susto de mi vida: meme nervioso + latidos
    add(M.Capa(36.21, 39.86, M.color((10, 10, 10)), z=0))
    nerv, _ = M.meme("8495_m04274", ancho=1500)
    t_susto = palabra("susto", 36.2)
    add(M.Capa(36.21, t_susto, nerv, M.zoom(1.0, 1.12), z=30, nombre="8495_m04274"))
    salto, _ = M.meme("8495_083", ancho=1500)
    add(M.Capa(t_susto, 39.86, salto, M.golpe(M.quieto(W / 2, H / 2), 0.0, 0.1, 0.3), z=30, nombre="8495_083"))
    S.append((t_susto, BASE / M.catalogo()[0]["8495_083"]["archivo"], -19, 0, 1.1))
    S.append((36.3, SFX / "sfx_42_latidos.wav", -19, 0, 3.5))

    # --- 11. abro el juego: icono de Angry Plants (foto de la carpeta), clic
    Fi = (947 * W / 1536, 627 * W / 1536)   # icono en coordenadas de la foto escalada a 1920 de ancho
    carp = M.imagen(ruta_foto_carpeta(), ancho=W)
    cy0 = H / 2
    s1 = 2.6
    add(M.Capa(39.86, 41.38, carp, M.zoom(1.0, s1, W / 2, cy0, W / 2 - (Fi[0] - W / 2) * s1,
                                          cy0 - (Fi[1] - carp.img.height / 2) * s1), z=0))
    t_click = 40.75
    S.append((t_click, SFX / "sfx_46_click.wav", -18, 0, None))

    # --- 12. pantalla blanca de 2541 en cámara lenta (sin música)
    tb = 41.38
    blanca = M.Video(ruta("2541"), 3.6, 6.95, (W, 868), crop="1080:488:0:956", ajuste="estirar",
                     tmap=lambda lt: 3.6 + lt * 0.27)
    Fb = (1680, 540 - 434 + 6)
    t_barra = palabra("barrita", 44)
    def anim_blanca(lt, d):
        t = tb + lt
        x = M.ease_in_out((t - t_barra + 0.3) / 2.2)
        s = 1.0 + 1.1 * x
        if t > 49.6:   # vuelve a plano general
            y = M.ease_in_out((t - 49.6) / 0.8)
            s = s + (1.0 - s) * y
        return Fb[0] - (Fb[0] - W / 2) * s, Fb[1] - (Fb[1] - H / 2) * s, s, 1.0
    add(M.Capa(tb, T_FIN, blanca, anim_blanca, z=0, nombre="2541_blanca"))
    add(M.Capa(tb, tb + 0.25, M.color((255, 255, 255)), M.fundido(M.quieto(), sale=0.25), z=40))
    S.append((tb, SFX / "sfx_64_suspenso.wav", -22, 0, None))
    S.append((42.9, SFX / "sfx_42_latidos.wav", -24, 0, 6.0))
    t_sin = palabra("Sin", 46)
    S.append((t_sin + 0.2, SFX / "sfx_26_grillos.wav", -22, 0, 2.8))
    add(M.Capa(t_sin, 49.6, M.rotulo("SIN MÚSICA - SIN SONIDO - SIN NADA", 72, relleno=(40, 40, 40), borde=(255, 255, 255),
                                     grosor=6), M.pop(W / 2, 830), z=50))
    # girasol mirando la pantalla + fantasma
    add(M.Capa(49.68, 53.7, girasol("8533", 1150), M.desliza((W + 400, 1180), (1560, 1080), hacia=(W + 500, 1080)),
               z=20))
    t_fant = palabra("fantasma", 51)
    fant, _ = M.meme("8495_139", ancho=1100)
    add(M.Capa(t_fant - 0.1, t_fant + 1.1, fant, M.pop(760, H / 2), z=30, nombre="8495_139"))
    S.append((t_fant - 0.1, BASE / M.catalogo()[0]["8495_139"]["archivo"], -18, 0, 1.2))

    # --- 13. "Ya está": errores de Windows + pantallazo azul, trollface en "señor ruso"
    t_ya = palabra("Ya", 54.9)
    err, _ = M.meme("8490_m00000", ancho=W + 40)
    add(M.Capa(t_ya, t_ya + 4.25, err, M.quieto(W / 2, H / 2), z=30, nombre="8490_m00000"))
    S.append((t_ya, BASE / M.catalogo()[0]["8490_m00000"]["archivo"], -20, 0, 4.25))
    S.append((t_ya, SFX2 / "windows-xp-critical-error.mp3", -18, 0, None))
    t_ruso = palabra("ruso", 56)
    troll, _ = M.meme("8495_038", ancho=900)
    add(M.Capa(t_ruso - 0.15, t_ruso + 1.75, troll, M.pop(1450, 470), z=35, nombre="8495_038"))
    S.append((t_ruso - 0.15, SFX / "sfx_47_risa_india_mutahar.wav", -21, 0, 1.8))
    t_fotos = palabra("mejor", 58)
    add(M.Capa(t_fotos, T_FIN, girasol("8534", 1250), M.desliza((-500, 1200), (480, 1120)), z=40))
    S.append((t_fotos, SFX2 / "whoosh.mp3", -22, 0, None))

    # --- subtítulos
    C += M.capas_subtitulos(NAR["clausulas"], 0, T_FIN)

    # --- música: animada (mii-channel remix) desde la bomba hasta "de repente"; luego silencio (lo dice el guion)
    musica = [(1.66, 41.2, MUS / "mii-channel-light-music-remix.opus", 0.0, -25, 0.4, 2.0)]
    return C, S, musica


def ruta_foto_carpeta():
    return BASE / "media" / "gameplays" / "carpeta_4_juegos.jpg"


def main():
    C, S, musica = plan()
    trabajo = BASE / "trabajo"
    audio = trabajo / "prueba60_audio.wav"
    M.mezclar(trabajo / "voz.wav", S, musica, 0, T_FIN, audio)
    salida = BASE / "render" / "prueba_60s.mp4"
    M.renderizar(C, 0, T_FIN, salida, audio=audio)
    print("hecho", salida)
    usados = sorted({c.nombre for c in C if c.nombre and c.nombre[:4].isdigit() and "_" in c.nombre})
    cat = M.catalogo()[0]
    sons = sorted({Path(s[1]).stem for s in S})
    info = {"memes": {u: {"descripcion": cat[u]["descripcion"], "riesgo_copyright": cat[u]["riesgo_copyright"]}
                      for u in usados if u in cat},
            "sonidos": sons, "musica": [Path(m[2]).stem for m in musica]}
    (trabajo / "prueba60_usados.json").write_text(json.dumps(info, indent=1, ensure_ascii=False))
    print(json.dumps(info, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
