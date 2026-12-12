"""Orquestador de un Short completo, con puntos de control para reanudar si una etapa falla.

Uso:
  python pipeline/fabrica.py pvz --guion 001-lanzaguisantes.txt            # Drive real (necesita los secretos)
  python pipeline/fabrica.py pvz --guion 001-lanzaguisantes.txt --local DIR --motor-voz prueba --sin-release   # pruebas
Etapas: guion -> recursos -> voz -> montaje -> calidad -> release. Cada una se salta si ya se hizo con el mismo guion
(usa --desde ETAPA para forzar a repetir desde una etapa). Cada script también se puede ejecutar por separado.
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline import calidad, editor, guion, recursos, release, voz
from pipeline.comun import RAIZ, canal as cfg_canal
from pipeline.comun import guardar_json, leer_json, log, slug
from pipeline.drive import abrir_fuente

ETAPAS = ["guion", "recursos", "voz", "montaje", "calidad", "release"]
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


def _estado(trabajo: Path) -> dict:
    ruta = trabajo / "estado.json"
    return leer_json(ruta) if ruta.exists() else {"huella": None, "hechas": []}


def ejecutar_short(canal: str, archivo: str, trabajo: Path, local: str | None, motor_voz: str | None,
                   sin_release: bool, desde: str | None, progreso: bool, prerelease: bool = False) -> int:
    cfg = cfg_canal(canal)
    trabajo.mkdir(parents=True, exist_ok=True)
    fuente = abrir_fuente(local, None)
    estado = _estado(trabajo)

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
        guardar_json(plan, trabajo / "plan.json")
        for a in avisos:
            log("AVISO:", a)

    try:
        paso("guion", e_guion)
    except ValueError as e:
        md = f"### {archivo}: ❌ FALLO\n\nEl guion no es válido: {e}\n"
        _cerrar(md, trabajo, progreso)
        return 2
    plan = leer_json(trabajo / "plan.json")

    paso("recursos", lambda: recursos.resolver(plan, canal, fuente, trabajo))
    paso("voz", lambda: voz.generar(plan, trabajo, motor_voz))
    salida = trabajo / "short.mp4"
    paso("montaje", lambda: editor.montar(trabajo, salida, canal))

    montaje = leer_json(trabajo / "montaje.json")
    res = calidad.comprobar(salida, plan["duracion"], trabajo, montaje)
    guardar_json(res, trabajo / "calidad.json")
    titulo = f"{cfg['prefijo_release']}-{slug(plan['archivo'])}"
    md = calidad.a_markdown(res, titulo)
    largas = [f"{plan['escenas'][t['indice']]['nombre']} (+{t['alargada_s']:.1f} s)" for t in montaje["tiempos"] if t["alargada_s"] > 0.05]
    if largas:
        md += f"\n- Escenas alargadas porque la voz no cabía: {', '.join(largas)}\n"
    md += "\n**Clips de entrada/ usados:**\n" + "".join(
        f"- {c['escena']}: `{c['archivo']}` {c['tramo'][0]:.1f}–{c['tramo'][1]:.1f} s (área de juego sin barras negras: {c['area_juego']})\n"
        for c in montaje["clips"] if c["archivo"])
    md += f"\n- Escenas: {len(plan['escenas'])} · duración montada: {montaje['duracion_montaje']:.1f} s · voz: {leer_json(trabajo/'voz.json')['motor']}\n"
    (trabajo / "calidad.md").write_text(md, encoding="utf-8")
    log(md)
    estado["hechas"].append("calidad")
    guardar_json(estado, trabajo / "estado.json")

    if res["estado"] == "fallo":
        _cerrar(md + "\nNo se sube al Release porque falló la calidad.\n", trabajo, progreso)
        return 2
    if not sin_release:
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
    p.add_argument("--desde", choices=ETAPAS, help="repetir desde esta etapa")
    p.add_argument("--registrar-progreso", action="store_true", help="añadir el informe a PROGRESO.md")
    a = p.parse_args(argv)
    trabajo = Path(a.trabajo or f"trabajo/{a.canal}-{Path(a.guion).stem}")
    raise SystemExit(ejecutar_short(a.canal, a.guion, trabajo, a.local, a.motor_voz, a.sin_release, a.desde, a.registrar_progreso, a.prerelease))


if __name__ == "__main__":
    main()
