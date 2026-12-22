"""Descarga los recursos que cita el plan. Si falta uno NO se detiene: lo anota como error y el Short queda en "revisar".

Uso:  python pipeline/recursos.py --canal pvz --trabajo trabajo [--local DIR_TIPO_DRIVE]
Escribe trabajo/recursos.json con las rutas locales, los errores y los avisos.
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import canal as cfg_canal
from pipeline.comun import guardar_json, leer_json, log, normalizar

REPO_LOGOS = Path(__file__).resolve().parent.parent / "recursos" / "logos"
EXT_IMAGEN = (".png", ".jpg", ".jpeg", ".webp")
EXT_AUDIO = (".mp3", ".opus", ".ogg", ".wav", ".m4a", ".aac", ".flac")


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
        if e.get("juego"):
            out.append(("LOGO", e["juego"]["logo"], e["nombre"], "error"))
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
        if not p and campo == "LOGO" and (REPO_LOGOS / nombre).is_file():
            p, donde = REPO_LOGOS / nombre, "repositorio"  # logos que no están en Drive (ej. GTA 1, sacado del gameplay)
        if p:
            rutas[nombre] = str(p)
            esperada = _rutas_candidatas(c, campo)[0]
            if donde not in (esperada, "repositorio"):
                avisos.append(f"{campo} {nombre!r} estaba en {donde} y no en {esperada}.")
        else:
            msg = f"Falta {campo} {nombre!r} (escena {escena}); se usa el fallback."
            (errores if gravedad == "error" else avisos).append(msg)
    # música de fondo opcional
    musica = None
    try:
        clave = c.get("musica_carpeta", "sonidos")
        carpeta = f"{c['carpeta']}/recursos/{c['recursos'][clave]}"
        prefijos = [x.lower() for x in c.get("musica_prefijos", [])]
        cand = sorted((it for it in fuente.listar(carpeta)
                       if not it["is_dir"] and it["name"].lower().endswith(EXT_AUDIO)
                       and (not prefijos or any(it["name"].lower().startswith(pref) for pref in prefijos))),
                      key=lambda it: it["name"].lower())
        elegido = None
        pedida = plan.get("musica")
        if pedida:
            elegido = next((it for it in cand if it["name"] == pedida or normalizar(it["name"]) == normalizar(pedida)), None)
            if not elegido:
                avisos.append(f"MUSICA {pedida!r} no está en {carpeta}; se elige otra.")
        if not elegido and cand:  # sin petición: la primera (PvZ) o una repartida según el guion (GTA, para variar entre Shorts)
            elegido = cand[int(hashlib.sha1(str(plan.get("archivo")).encode()).hexdigest(), 16) % len(cand)] if "musica_carpeta" in c else cand[0]
        if elegido:
            p = fuente.descargar(carpeta, elegido["name"], destino)
            musica = str(p) if p else None
    except (FileNotFoundError, KeyError):
        pass
    if not musica:
        avisos.append("No hay música de fondo (carpeta de música del canal); el Short irá sin ella.")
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
