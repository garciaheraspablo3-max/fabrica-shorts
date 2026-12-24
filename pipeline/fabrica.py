"""Orquestador de un Short completo, con puntos de control para reanudar si una etapa falla.

Uso:
  python pipeline/fabrica.py pvz --guion 001-lanzaguisantes.txt            # Drive real (necesita los secretos)
  python pipeline/fabrica.py pvz --guion 001-lanzaguisantes.txt --local DIR --motor-voz prueba --sin-release   # pruebas
Etapas: guion -> recursos -> voz -> montaje -> calidad -> release. Cada una se salta si ya se hizo con el mismo guion
(usa --desde ETAPA para forzar a repetir desde una etapa). Cada script también se puede ejecutar por separado.
"""
from __future__ import annotations

import argparse
import shutil
import hashlib
import sys
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline import calidad, clips, editor, guion, recursos, release, voz, zongirasol
from pipeline.comun import RAIZ, canal as cfg_canal
from pipeline.comun import guardar_json, leer_json, log, slug
from pipeline.drive import abrir_fuente

ETAPAS = ["guion", "recursos", "voz", "clips", "montaje", "calidad", "release"]
MARCA = "<!-- INFORMES -->"


def registrar_en_progreso(md: str, ruta: Path = RAIZ / "PROGRESO.md") -> None:
    if not ruta.exists():
        return
    s = ruta.read_text(encoding="utf-8")
    if MARCA not in s:
        s += f"\n## Informes automáticos\n{MARCA}\n"
    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    s = s.replace(MARCA, f"{MARCA}\n\n#### {ahora}\n\n{md}", 1)
    ruta.write_text(s, encoding="utf-8")


def informe_edicion(m: dict) -> str:
    """Lista legible de lo aplicado en cada plano (clip, encuadre, movimiento, zoom, transición, sonidos, capas, pausas)."""
    L = ["", f"**Planos ({len(m.get('planos', []))}; plano largo inicial y luego un corte cada 1-2 s):**", "",
         "| Plano | t inicio | Dur. | Escena | Clip (entrada/) y tramo | Encuadre | Movimiento base | Eventos de cámara (s dentro del plano) | Transición de entrada |", "|---|---|---|---|---|---|---|---|---|"]
    for p in m.get("planos", []):
        tr = p["tramo"] or [0, 0]
        L.append(f"| {p['indice']} | {p['t0']:.2f} | {p['dur']:.2f} | {p['escena']} | `{p['clip']}` {tr[0]:.1f}–{tr[1]:.1f} s | {p['encuadre']} | {p['movimiento']} | {'; '.join([f"{z.get('tipo', 'zoom')} {z['inicio']:g}" for z in p['zooms']] + [f"desplazamiento {'izq.' if sl['dir'] == 'izq' else 'der.'} {sl['inicio']:g}" for sl in p.get('slides', [])]) or '—'} | {p['transicion_entrada'] or '—'} |")
    L += ["", f"Transiciones distintas usadas: **{len(m.get('transiciones_usadas', []))}** ({', '.join(m.get('transiciones_usadas', []))}).", "",
          "**Capas de imagen (hora exacta en el vídeo):**", "", "| Capa | Archivo | Desde | Hasta | Posición |", "|---|---|---|---|---|"]
    for c in m.get("capas", []):
        pos = f"centro {c['centro']} = (0, {c['desde_centro_pantalla'][1]}) desde el centro; tamaño {c['tam']}; esquina sup. izq. {c['esquina_sup_izq']}" if c.get("centro") else ""
        L.append(f"| {c['tipo']} | {c['archivo']} | {c['t_on']:.2f} s | {c['t_off']:.2f} s | {pos} |")
    L += ["", f"**Sonidos ({len(m.get('sonidos', []))}; hora exacta desde el inicio de su escena y del vídeo):**", "", "| Escena | Sonido | t escena | instante de la acción | arranque del archivo | golpe del sonido (s en el archivo, tipo) | Vol. guion | Motivo |", "|---|---|---|---|---|---|---|---|"]
    for x in m.get("sonidos", []):
        L.append(f"| {x['escena']} | {x['nombre']} | {x['t_escena']:.2f} s | {x['inicio']:.2f} s | {x['arranque']:.2f} s | {x['golpe_en_archivo']:.2f} s ({x['tipo_golpe']}) | {x['volumen_guion'] if x['volumen_guion'] is not None else 'auto'} | {x['motivo']} |")
    L += ["", "**Revisión de pausas/menús (OCR) en cada tramo:**", ""]
    for p in m.get("pausas", []):
        L.append(f"- {p['escena']} · `{p['clip']}` {p['original'][0]:.1f}–{p['original'][1]:.1f} s: {p['estado']}")
    mz = m.get("mezcla", {})
    L += ["", f"Mezcla: pico de voz {mz.get('voz_max_db')} dB · pico de efectos tras bajar con la voz {mz.get('fx_max_db')} dB · volumen medio: voz {mz.get('voz_media_db')} dB, efectos {mz.get('fx_media_db')} dB, música {mz.get('musica_media_db')} dB.", ""]
    return "\n".join(L)


def _estado(trabajo: Path) -> dict:
    ruta = trabajo / "estado.json"
    return leer_json(ruta) if ruta.exists() else {"huella": None, "hechas": []}


def _short_zongirasol(canal, cfg, archivo, fuente, trabajo, sin_release, progreso, borrador) -> int:
    """Montaje nuevo de ZonGirasol. Las tablas marcadas como "prueba" nunca se publican: solo salen como borrador."""
    r = zongirasol.montar(canal, cfg, archivo, fuente, trabajo)
    log(r["md"])
    if not sin_release:
        nombre = f"{cfg['prefijo_release']}-{slug(archivo)}"
        if borrador or r["prueba"] or r["fallo"]:
            base = ("rechazado-" if r["fallo"] else "borrador-") + nombre + "-nuevo"
            archivos = []
            for origen, sufijo in ((r["video"], ".mp4"), (r["hojas"][0], "-inicio.png"), (r["hojas"][1], "-completo.png")):
                archivos.append(Path(shutil.copy(origen, trabajo / f"{base}{sufijo}")))
            archivos.append(trabajo / f"{base}-informe.md")
            archivos[-1].write_text(r["md"], encoding="utf-8")
            r["md"] += f"\nBORRADOR (no publicado): {release.subir_borrador('informes-sistema', archivos)}\n"
        else:
            mp4 = Path(shutil.copy(r["video"], trabajo / f"{nombre}.mp4"))
            r["md"] += f"\nRelease: {release.publicar(nombre, nombre, [mp4], r['md'], prerelease=True)}\n"
    _cerrar(r["md"], trabajo, progreso)
    return 2 if r["fallo"] else 0


def ejecutar_short(canal: str, archivo: str, trabajo: Path, local: str | None, motor_voz: str | None,
                   sin_release: bool, desde: str | None, progreso: bool, prerelease: bool = False, borrador: bool = False) -> int:
    cfg = cfg_canal(canal)
    trabajo.mkdir(parents=True, exist_ok=True)
    fuente = abrir_fuente(local, None)
    estado = _estado(trabajo)

    if zongirasol.corresponde(cfg, canal, Path(archivo).stem):     # solo ZonGirasol: montaje por tabla de planos
        return _short_zongirasol(canal, cfg, Path(archivo).stem, fuente, trabajo, sin_release, progreso, borrador)

    ruta_guion = guion.leer_guion(canal, archivo, fuente, trabajo)
    huella = hashlib.sha1(ruta_guion.read_bytes() + (motor_voz or "").encode()).hexdigest()
    if estado["huella"] != huella:
        estado = {"huella": huella, "hechas": []}  # guion nuevo o cambiado: todo desde cero
    if desde:
        estado["hechas"] = [e for e in estado["hechas"] if ETAPAS.index(e) < ETAPAS.index(desde)]

    def paso(nombre: str, fn):
        if nombre in estado["hechas"]:
            log(f"[{nombre}] ya hecho, se reutiliza.")
            return
        log(f"[{nombre}] ...")
        fn()
        estado["hechas"].append(nombre)
        guardar_json(estado, trabajo / "estado.json")

    def e_guion():
        plan, avisos = guion.construir_plan(ruta_guion.read_text(encoding="utf-8-sig"))
        plan["canal"], plan["avisos_guion"] = canal, avisos
        import os
        os.environ["FABRICA_ARCHIVO"] = plan["archivo"]     # estilo propio de este Short (config/estilos.yaml)
        plan, avisos2 = guion.construir_plan(ruta_guion.read_text(encoding="utf-8-sig"))   # rehecho con su estilo
        plan["canal"], plan["avisos_guion"] = canal, avisos2
        sin_tramo = [e["nombre"] for e in plan["escenas"] if e.get("clip_buscar") and not e.get("clip")]
        if sin_tramo:
            raise SystemExit(f"Las escenas {sin_tramo} tienen 'CLIP: BUSCAR' y aún no hay tramos elegidos (tramos/{canal}/{plan['archivo']}.json). "
                             "Primero se hace la búsqueda de la planta y se enseña la lista.")
        guardar_json(plan, trabajo / "plan.json")
        for a in avisos2:
            log("AVISO:", a)

    try:
        paso("guion", e_guion)
    except ValueError as e:
        md = f"### {archivo}: ❌ FALLO\n\nEl guion no es válido: {e}\n"
        _cerrar(md, trabajo, progreso)
        return 2
    plan = leer_json(trabajo / "plan.json")
    import os
    os.environ["FABRICA_ARCHIVO"] = plan["archivo"]

    paso("recursos", lambda: recursos.resolver(plan, canal, fuente, trabajo))
    paso("voz", lambda: voz.generar(plan, trabajo, motor_voz))
    voz_json = leer_json(trabajo / "voz.json")
    paso("clips", lambda: clips.revisar(plan, voz_json, leer_json(trabajo / "recursos.json")["rutas"], canal, fuente, trabajo))
    salida = trabajo / "short.mp4"
    paso("montaje", lambda: editor.montar(trabajo, salida, canal))

    montaje = leer_json(trabajo / "montaje.json")
    voz_json = leer_json(trabajo / "voz.json")
    objetivo = plan["duracion"]
    if voz_json.get("motor") == "usuario":    # con la voz del usuario el Short dura lo que su voz (más 0,6 s de aire)
        objetivo = round(voz_json["duracion_total"] + 0.6, 2)
    res = calidad.comprobar(salida, objetivo, trabajo, montaje)
    guardar_json(res, trabajo / "calidad.json")
    titulo = f"{cfg['prefijo_release']}-{slug(plan['archivo'])}"
    md = calidad.a_markdown(res, titulo)
    if voz_json.get("motor") == "usuario":
        md += (f"\n- Voz: la grabada por el usuario (`{voz_json['archivo_usuario']}`), cortada por escenas; se encontró el "
               f"{voz_json['palabras_encontradas']:.0%} de las palabras del guion en el audio. El Short dura lo que la voz ({objetivo:g} s).\n")
        if voz_json.get("oido"):
            md += f"- Lo que se oye en la voz (reconocimiento automático, puede tener errores): «{voz_json['oido']}»\n"
        if voz_json.get("aceleracion", 1.0) > 1.0005:
            md += f"- La voz se aceleró x{voz_json['aceleracion']:.3f} (sin cambiar el tono) para que el Short dure lo que pide el guion; subtítulos y sonidos van con la voz acelerada.\n"
    largas = [f"{plan['escenas'][t['indice']]['nombre']} (+{t['alargada_s']:.1f} s)" for t in montaje["tiempos"] if t["alargada_s"] > 0.05]
    if largas:
        md += f"\n- Escenas alargadas porque la voz no cabía: {', '.join(largas)}\n"
    md += informe_edicion(montaje)
    md += f"\n- Escenas: {len(plan['escenas'])} · duración montada: {montaje['duracion_montaje']:.1f} s · voz: {leer_json(trabajo/'voz.json')['motor']}\n"
    (trabajo / "calidad.md").write_text(md, encoding="utf-8")
    log(md)
    estado["hechas"].append("calidad")
    guardar_json(estado, trabajo / "estado.json")

    if res["estado"] == "fallo":
        if borrador and not sin_release and salida.exists():   # para poder mirar qué ha fallado: solo en el Release interno
            malo = trabajo / f"rechazado-{titulo}.mp4"
            shutil.copy(salida, malo)
            release.subir_borrador("informes-sistema", [malo])
        _cerrar(md + "\nNo se sube al Release porque falló la calidad.\n", trabajo, progreso)
        return 2
    if borrador and not sin_release:
        # No se toca el Release del Short: el borrador va al Release interno para que se pueda revisar antes de publicar
        base = trabajo / f"borrador-{titulo}"
        mp4 = base.with_suffix(".mp4")
        salida.rename(mp4)
        (trabajo / f"borrador-{titulo}-informe.md").write_text(md, encoding="utf-8")
        url = release.subir_borrador("informes-sistema", [mp4, trabajo / f"borrador-{titulo}-informe.md"])
        md += f"\nBORRADOR (no publicado en el Release del Short): {url}\n"
    elif not sin_release:
        notas = f"Estado: **{res['estado'].upper()}**\n\n{md}"
        url = release.publicar(titulo, titulo, [salida.rename(trabajo / f"{titulo}.mp4"), trabajo / "calidad.md"], notas,
                               prerelease=prerelease or res["estado"] == "revisar")
        md += f"\nRelease: {url}\n"
        estado["hechas"].append("release")
        guardar_json(estado, trabajo / "estado.json")
    _cerrar(md, trabajo, progreso)
    return 0


def _cerrar(md: str, trabajo: Path, progreso: bool):
    (trabajo / "informe.md").write_text(md, encoding="utf-8")
    if progreso:
        registrar_en_progreso(md)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("canal")
    p.add_argument("--guion", required=True, help="nombre del .txt, p. ej. 001-lanzaguisantes.txt")
    p.add_argument("--trabajo", help="carpeta de trabajo (por defecto trabajo/<canal>-<guion>)")
    p.add_argument("--local", help="directorio con estructura de Drive (pruebas)")
    p.add_argument("--motor-voz", choices=["edge", "piper", "prueba"])
    p.add_argument("--sin-release", action="store_true")
    p.add_argument("--prerelease", action="store_true", help="subir siempre como pre-release")
    p.add_argument("--borrador", action="store_true", help="subir solo un borrador al Release informes-sistema (no publica el Short)")
    p.add_argument("--desde", choices=ETAPAS, help="repetir desde esta etapa")
    p.add_argument("--registrar-progreso", action="store_true", help="añadir el informe a PROGRESO.md")
    a = p.parse_args(argv)
    trabajo = Path(a.trabajo or f"trabajo/{a.canal}-{Path(a.guion).stem}")
    raise SystemExit(ejecutar_short(a.canal, a.guion, trabajo, a.local, a.motor_voz, a.sin_release, a.desde, a.registrar_progreso, a.prerelease, a.borrador))


if __name__ == "__main__":
    main()
