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

from pipeline.comun import canal as cfg_canal
from pipeline.comun import guardar_json, leer_json, log

EXT_IMAGEN = (".png", ".jpg", ".jpeg", ".webp")


def _rutas_candidatas(c: dict, campo: str) -> list[str]:
    base = c["carpeta"]
    primera = c["campo_a_carpeta"].get(campo)
    rutas = []
    if primera == c["entrada"]:
        rutas.append(f"{base}/{c['entrada']}")
    elif primera:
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
        for campo in ("recorte", "almanaque", "meme"):
            if e.get(campo):
                out.append((campo.upper(), e[campo], e["nombre"], "error"))
        for s in e.get("sfx", []):
            out.append(("SONIDO", s["archivo"], e["nombre"], "error" if s["origen"] == "guion" else "aviso"))
    return out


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
    # música de fondo opcional
    musica = None
    try:
        sonidos = f"{c['carpeta']}/recursos/{c['recursos']['sonidos']}"
        for it in fuente.listar(sonidos):
            if not it["is_dir"] and any(it["name"].lower().startswith(pref) for pref in c.get("musica_prefijos", [])):
                p = fuente.descargar(sonidos, it["name"], destino)
                if p:
                    musica = str(p)
                    break
    except (FileNotFoundError, KeyError):
        pass
    if not musica:
        avisos.append("No hay música de fondo (archivo que empiece por 'musica' en sonidos/); el Short irá sin ella.")
    res = {"rutas": rutas, "musica": musica, "errores": errores, "avisos": avisos + list(fuente.avisos)}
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
