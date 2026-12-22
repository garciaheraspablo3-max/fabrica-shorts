"""Descarga los recursos que cita el plan. Si falta uno NO se detiene: lo anota como error y el Short queda en "revisar".

Uso:  python pipeline/recursos.py --canal pvz --trabajo trabajo [--local DIR_TIPO_DRIVE]
Escribe trabajo/recursos.json con las rutas locales, los errores y los avisos.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import cargar_ajustes
from pipeline.comun import canal as cfg_canal
from pipeline.comun import guardar_json, leer_json, log

EXT_IMAGEN = (".png", ".jpg", ".jpeg", ".webp")


def _rutas_candidatas(c: dict, campo: str) -> list[str]:
    base = c["carpeta"]
    primera = c["campo_a_carpeta"].get(campo)
    rutas = []
    if primera == c["entrada"]:
        rutas.append(f"{base}/{c['entrada']}")
    elif primera in c["recursos"]:
        rutas.append(f"{base}/recursos/{c['recursos'][primera]}")
    for k, v in c["recursos"].items():
        r = f"{base}/recursos/{v}"
        if r not in rutas:
            rutas.append(r)
    return rutas


def _buscar(fuente, c, campo, nombre, destino: Path):
    for ruta in _rutas_candidatas(c, campo):
        try:
            ya = fuente.buscar(ruta, nombre)
        except FileNotFoundError:
            continue
        if ya:
            p = fuente.descargar(ruta, ya["name"], destino)
            if p:
                return p, ruta
    return None, None


def necesidades(plan: dict) -> list[tuple[str, str, str, str]]:
    """(campo, nombre, escena, gravedad) de todo lo que usa el plan."""
    out = []
    if plan.get("logo"):
        out.append(("LOGO", plan["logo"]["archivo"], "cabecera", "error"))
    for e in plan["escenas"]:
        if e.get("clip"):
            out.append(("CLIP", e["clip"]["archivo"], e["nombre"], "error"))
        if e.get("clip2"):
            out.append(("CLIP", e["clip2"]["archivo"], e["nombre"] + " (mitad derecha)", "error"))
        for campo in ("recorte", "almanaque", "meme"):
            if e.get(campo):
                out.append((campo.upper(), e[campo], e["nombre"], "error"))
        for s in e.get("sfx", []):
            out.append(("SONIDO", s["archivo"], e["nombre"], "error" if s["origen"] == "guion" else "aviso"))
    aj = cargar_ajustes()
    a = aj["audio"]
    from pipeline import duelo
    for nombre in duelo.recortes(aj):
        out.append(("RECORTE", nombre, "duelo (opciones)", "aviso"))
    from pipeline import graficos
    for nombre in graficos.recortes(aj):
        out.append(("RECORTE", nombre, "gráficos del estilo", "aviso"))
    for nombre in aj["memes"]["extra"][: aj["memes"]["cuantos_extra"]]:
        out.append(("MEME", nombre, "meme extra", "aviso"))
    automaticos = a["transiciones"] + a["recorte_ficha"] + a["zoom"] + a["relleno"] + aj["memes"]["sonidos"]
    for nombre in dict.fromkeys(automaticos):
        out.append(("SONIDO", nombre, "efectos automáticos", "aviso"))
    return out


def comprobar(plan: dict, canal: str, fuente) -> list[dict]:
    """Solo comprueba que existe cada recurso (sin descargar). Devuelve una fila por recurso."""
    c = cfg_canal(canal)
    filas, vistos = [], set()
    for campo, nombre, escena, gravedad in necesidades(plan):
        if (campo, nombre) in vistos:
            continue
        vistos.add((campo, nombre))
        fila = {"campo": campo, "nombre": nombre, "escena": escena, "gravedad": gravedad, "existe": False, "encontrado": None, "ruta": None}
        for ruta in _rutas_candidatas(c, campo):
            try:
                it = fuente.buscar(ruta, nombre)
            except FileNotFoundError:
                continue
            if it:
                fila.update(existe=True, encontrado=it["name"], ruta=ruta, size=it["size"])
                break
        filas.append(fila)
    return filas


def resolver(plan: dict, canal: str, fuente, trabajo: Path) -> dict:
    c = cfg_canal(canal)
    destino = Path(trabajo) / "recursos"
    rutas: dict[str, str] = {}
    errores, avisos, vistos = [], [], set()
    for campo, nombre, escena, gravedad in necesidades(plan):
        if (campo, nombre) in vistos:
            continue
        vistos.add((campo, nombre))
        p, donde = _buscar(fuente, c, campo, nombre, destino)
        if p:
            rutas[nombre] = str(p)
            esperada = _rutas_candidatas(c, campo)[0]
            if donde != esperada:
                avisos.append(f"{campo} {nombre!r} estaba en {donde} y no en {esperada}.")
        else:
            msg = f"Falta {campo} {nombre!r} (escena {escena}); se usa el fallback."
            (errores if gravedad == "error" else avisos).append(msg)
    # música de fondo (opcional)
    musica = None
    if c.get("musica_archivo") and "musica" in c["recursos"]:
        carpeta_m = f"{c['carpeta']}/recursos/{c['recursos']['musica']}"
        p = fuente.descargar(carpeta_m, c["musica_archivo"], destino)
        if p:
            musica = str(p)
    if not musica:
        avisos.append(f"No se encontró la música de fondo {c.get('musica_archivo')!r}; el Short irá sin ella.")
    res = {"rutas": rutas, "musica": musica, "errores": errores, "avisos": avisos + list(fuente.avisos),
           "origen": {n: Path(p).name for n, p in rutas.items()}}
    guardar_json(res, Path(trabajo) / "recursos.json")
    return res


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--canal", required=True)
    p.add_argument("--trabajo", default="trabajo")
    p.add_argument("--local")
    a = p.parse_args(argv)
    from pipeline.drive import abrir_fuente
    plan = leer_json(Path(a.trabajo) / "plan.json")
    res = resolver(plan, a.canal, abrir_fuente(a.local), Path(a.trabajo))
    log(f"Recursos: {len(res['rutas'])} descargados, {len(res['errores'])} errores, {len(res['avisos'])} avisos")
    for x in res["errores"]:
        log("ERROR:", x)
    for x in res["avisos"]:
        log("AVISO:", x)


if __name__ == "__main__":
    main()
