"""Lee un guion .txt (solo lee, nunca genera guiones) y lo convierte en un plan de edición JSON.

Uso:
  python pipeline/guion.py --canal pvz --archivo 001-lanzaguisantes.txt [--local DIR_TIPO_DRIVE] [--trabajo trabajo/001]
  python pipeline/guion.py --canal pvz --archivo 001-lanzaguisantes.txt --texto guion.txt   # leer un .txt ya descargado

Formato aceptado: ver README. Cabecera (ARCHIVO, TEMA, FORMATO, DURACION, LOGO, MUSICA) y escenas
"[00-04] NOMBRE" con VOZ, TEXTO, CLIP, RECORTE, ALMANAQUE, MEME, SONIDO y JUEGO (GTA: logo del juego arriba).
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import RAIZ
from pipeline.comun import canal as cfg_canal
from pipeline.comun import cargar_ajustes, guardar_json, log, normalizar, salir_con_error

CABECERA = {"ARCHIVO", "TEMA", "FORMATO", "DURACION", "LOGO", "MUSICA", "ENCUADRE"}
CAMPOS_ESCENA = {"VOZ", "TEXTO", "CLIP", "RECORTE", "ALMANAQUE", "MEME", "SONIDO", "JUEGO"}
RE_CLAVE = re.compile(r"^\s*([A-Za-zÁÉÍÓÚáéíóú]+)\s*:\s*(.*?)\s*$")
RE_ESCENA = re.compile(r"^\s*\[\s*(\d+(?:[.,]\d+)?)\s*-\s*(\d+(?:[.,]\d+)?)\s*\]\s*(.*?)\s*$")
RE_CLIP = re.compile(r"^(?P<n>.+?)\s+inicio\s*=\s*(?P<i>\d+(?:[.,]\d+)?)\s+fin\s*=\s*(?P<f>\d+(?:[.,]\d+)?)"
                     r"(?:\s+velocidad\s*=\s*(?P<v>\d+(?:[.,]\d+)?))?\s*$", re.I)
RE_SONIDO = re.compile(r"^(?P<n>.+?)((?:\s+(?:volumen|en)\s*=\s*\d+(?:[.,]\d+)?)*)\s*$", re.I)
RE_SONIDO_OPC = re.compile(r"(volumen|en)\s*=\s*(\d+(?:[.,]\d+)?)", re.I)
RE_PAREN = re.compile(r"\s*\(([^)]*)\)\s*$")


def _num(s: str) -> float:
    return float(s.replace(",", "."))


def _limpio_recurso(valor: str) -> str | None:
    v = RE_PAREN.sub("", valor).strip() if valor.strip().lower().endswith("(opcional)") else valor.strip()
    return None if v.lower() in ("", "-", "ninguno", "ninguna", "no") else v


def _posicion_logo(aclaracion: str) -> dict:
    a = normalizar(aclaracion)
    vert = "inferior" if "inferior" in a else "superior"
    horiz = "izquierda" if "izquierda" in a else "derecha"
    return {"vertical": vert, "horizontal": horiz, "toda_la_duracion": "toda" in a or "duracion" in a or not a}


def parsear(texto: str) -> tuple[dict, list[str]]:
    """Devuelve (plan, avisos). Lanza ValueError con mensajes claros si el guion no es utilizable."""
    avisos: list[str] = []
    plan: dict = {"archivo": None, "tema": None, "formato": "9:16", "duracion": None, "logo": None, "musica": None, "escenas": []}
    escena: dict | None = None
    ultimo_campo: tuple[dict, str] | None = None  # para líneas de continuación de VOZ/TEXTO
    texto = texto.lstrip("﻿")

    for n, linea in enumerate(texto.splitlines(), 1):
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        m = RE_ESCENA.match(linea)
        if m:
            ini, fin = _num(m.group(1)), _num(m.group(2))
            if fin <= ini:
                raise ValueError(f"Línea {n}: la escena [{m.group(1)}-{m.group(2)}] termina antes de empezar.")
            escena = {"indice": len(plan["escenas"]), "inicio": ini, "fin": fin, "nombre": m.group(3) or f"ESCENA{len(plan['escenas'])+1}",
                      "voz": "", "texto": "", "clip": None, "recorte": None, "almanaque": None, "meme": None, "juego": None, "sonidos": []}
            plan["escenas"].append(escena)
            ultimo_campo = None
            continue
        m = RE_CLAVE.match(linea)
        clave = m.group(1).upper().replace("Ó", "O") if m else None
        if m and escena is None and clave in CABECERA:
            valor = m.group(2)
            if clave == "ARCHIVO":
                plan["archivo"] = valor.strip()
            elif clave == "TEMA":
                plan["tema"] = valor.strip()
            elif clave == "FORMATO":
                plan["formato"] = valor.strip()
            elif clave == "DURACION":
                mm = re.match(r"(\d+(?:[.,]\d+)?)\s*s?$", valor.strip(), re.I)
                if not mm:
                    raise ValueError(f"Línea {n}: DURACION no válida: {valor!r} (ejemplo: 38s)")
                plan["duracion"] = _num(mm.group(1))
            elif clave == "ENCUADRE":   # 0 = se ve la parte izquierda del gameplay, 0.5 = centro, 1 = la derecha
                mm = re.match(r"(\d+(?:[.,]\d+)?)$", valor.strip())
                if not mm or not 0 <= _num(mm.group(1)) <= 1:
                    raise ValueError(f"Línea {n}: ENCUADRE debe ser un número entre 0 y 1 (0.5 = centro): {valor!r}")
                plan["encuadre_x"] = _num(mm.group(1))
            elif clave == "MUSICA":
                plan["musica"] = _limpio_recurso(valor)
            elif clave == "LOGO":
                paren = RE_PAREN.search(valor)
                nombre = RE_PAREN.sub("", valor).strip()
                plan["logo"] = {"archivo": nombre, **_posicion_logo(paren.group(1) if paren else "")} if nombre else None
            continue
        if m and escena is not None and clave in CAMPOS_ESCENA:
            valor = m.group(2)
            if clave in ("VOZ", "TEXTO"):
                escena[clave.lower()] = valor
                ultimo_campo = (escena, clave.lower())
            elif clave == "CLIP":
                mm = RE_CLIP.match(valor)
                if not mm:
                    raise ValueError(f"Línea {n}: CLIP debe ser 'archivo.mp4 inicio=12.0 fin=16.0' (recibido: {valor!r})")
                i, f = _num(mm.group("i")), _num(mm.group("f"))
                if f <= i:
                    raise ValueError(f"Línea {n}: en CLIP, fin debe ser mayor que inicio.")
                vel = _num(mm.group("v")) if mm.group("v") else 1.0
                if not 0.25 <= vel <= 2.0:   # por debajo de 0.5 solo para pantallas casi fijas (mapas)
                    raise ValueError(f"Línea {n}: en CLIP, velocidad debe estar entre 0.25 y 2.")
                escena["clip"] = {"archivo": mm.group("n").strip(), "inicio": i, "fin": f}
                if vel != 1.0:
                    escena["clip"]["velocidad"] = vel
            elif clave == "SONIDO":
                v = _limpio_recurso(valor)
                if v:
                    mm = RE_SONIDO.match(v)
                    opc = {k.lower(): _num(x) for k, x in RE_SONIDO_OPC.findall(mm.group(2) or "")}
                    escena["sonidos"].append({"archivo": mm.group("n").strip(),
                                              "volumen": opc.get("volumen"), "en": opc.get("en")})
            else:
                escena[clave.lower()] = _limpio_recurso(valor)
            if clave not in ("VOZ", "TEXTO"):
                ultimo_campo = None
            continue
        if m and clave not in CABECERA and clave not in CAMPOS_ESCENA and re.match(r"^[A-Z]{3,}$", clave or ""):
            avisos.append(f"Línea {n}: campo desconocido {clave!r}, se ignora.")
            ultimo_campo = None
            continue
        if ultimo_campo:  # continuación de VOZ o TEXTO en varias líneas
            e, campo = ultimo_campo
            e[campo] = (e[campo] + " " + linea.strip()).strip()
        else:
            avisos.append(f"Línea {n}: no se entiende, se ignora: {linea.strip()[:60]!r}")

    if not plan["escenas"]:
        raise ValueError("El guion no tiene ninguna escena '[00-04] NOMBRE'.")
    if not plan["archivo"]:
        raise ValueError("Falta la línea ARCHIVO:")
    if plan["duracion"] is None:
        plan["duracion"] = plan["escenas"][-1]["fin"]
        avisos.append("Falta DURACION; se toma el fin de la última escena.")
    if plan["formato"].replace(" ", "") != "9:16":
        avisos.append(f"FORMATO {plan['formato']!r}: el sistema siempre genera 9:16.")
    if not any(e["voz"].strip() for e in plan["escenas"]):
        avisos.append("Ninguna escena tiene VOZ: el Short saldrá sin narración.")
    # escenas ordenadas y sin solapes
    for a, b in zip(plan["escenas"], plan["escenas"][1:]):
        if b["inicio"] < a["fin"] - 1e-6:
            avisos.append(f"Las escenas {a['nombre']} y {b['nombre']} se solapan en el guion; se montan una detrás de otra.")
    return plan, avisos


def planificar_sonidos(plan: dict, ajustes: dict) -> None:
    """Añade a cada escena la lista 'sfx' (efectos automáticos y los indicados con SONIDO)."""
    a = ajustes["audio"]
    z = ajustes["zoom"]["escenas_que_empiezan_por"]
    t_i = p_i = 0
    for e in plan["escenas"]:
        sfx = []
        e["zoom"] = any(e["nombre"].upper().startswith(p.upper()) for p in z)
        if e["indice"] > 0:
            sfx.append({"archivo": a["transiciones"][t_i % len(a["transiciones"])], "cuando": "transicion", "volumen": None, "origen": "auto"})
            t_i += 1
        if e["recorte"] or e["almanaque"]:
            sfx.append({"archivo": a["recorte_ficha"][p_i % len(a["recorte_ficha"])], "cuando": "imagen", "volumen": None, "origen": "auto"})
            p_i += 1
        elif e.get("juego") and a.get("pop_en_logo", False):
            sfx.append({"archivo": a["recorte_ficha"][p_i % len(a["recorte_ficha"])], "cuando": "logo", "volumen": None, "origen": "auto"})
            p_i += 1
        con_transicion = any(x["cuando"] == "transicion" for x in sfx)
        if e["zoom"] and not (con_transicion and a.get("zoom_sin_transicion")):  # GTA: un solo sonido por corte
            sfx.append({"archivo": a["zoom"][0], "cuando": "zoom", "volumen": None, "origen": "auto"})
        for s in e["sonidos"]:
            vol = s["volumen"] if s["volumen"] is not None else a["volumen_meme_por_defecto"]
            sfx.append({"archivo": s["archivo"], "cuando": "meme" if e["meme"] else "inicio", "volumen": vol, "origen": "guion",
                        "en": s.get("en")})
        e["sfx"] = sfx


def resolver_juego(valor: str, juegos: dict) -> dict | None:
    """JUEGO: san-andreas | sa | gta-6 | 6 | archivo.png -> {"nombre", "logo", "anio"} (None si no se reconoce)."""
    n = normalizar(valor)
    for nombre, j in (juegos or {}).items():
        if n in {nombre, *map(lambda x: normalizar(str(x)), j.get("alias", []))} or n == normalizar(j["logo"]):
            return {"nombre": nombre, "logo": j["logo"], "anio": j.get("anio")}
    return None


def construir_plan(texto: str, canal: str | None = None) -> tuple[dict, list[str]]:
    plan, avisos = parsear(texto)
    juegos = cfg_canal(canal).get("juegos", {}) if canal else {}
    for e in plan["escenas"]:
        if not e.get("juego"):
            continue
        j = resolver_juego(e["juego"], juegos)
        if j:
            e["juego"] = j
        elif e["juego"].lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            e["juego"] = {"nombre": e["juego"], "logo": e["juego"], "anio": None}
        else:
            avisos.append(f"Escena {e['nombre']}: JUEGO {e['juego']!r} no es un juego conocido; se busca un logo con ese nombre.")
            e["juego"] = {"nombre": e["juego"], "logo": e["juego"], "anio": None}
    planificar_sonidos(plan, cargar_ajustes(canal))
    return plan, avisos


def leer_guion(canal: str, archivo: str, fuente, destino: Path) -> Path:
    c = cfg_canal(canal)
    ruta = fuente.descargar(f"{c['carpeta']}/{c['guiones']}", archivo, destino)
    if not ruta:  # no está en Drive: se busca en guiones/<canal>/ del repositorio (los guiones generados viven ahí)
        local = RAIZ / "guiones" / canal / archivo
        if local.exists():
            destino.mkdir(parents=True, exist_ok=True)
            ruta = destino / archivo
            shutil.copy2(local, ruta)
    if not ruta:
        salir_con_error(f"No existe el guion {archivo} en {c['carpeta']}/{c['guiones']} (Drive) ni en guiones/{canal}/ (repositorio).")
    return ruta


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--canal", required=True)
    p.add_argument("--archivo", required=True, help="nombre del .txt en guiones/")
    p.add_argument("--texto", help="ruta a un .txt local (no descarga de Drive)")
    p.add_argument("--local", help="directorio con estructura de Drive (pruebas)")
    p.add_argument("--trabajo", default="trabajo")
    a = p.parse_args(argv)
    trabajo = Path(a.trabajo)
    trabajo.mkdir(parents=True, exist_ok=True)
    if a.texto:
        ruta = Path(a.texto)
    else:
        from pipeline.drive import abrir_fuente
        ruta = leer_guion(a.canal, a.archivo, abrir_fuente(a.local), trabajo)
    try:
        plan, avisos = construir_plan(ruta.read_text(encoding="utf-8-sig"), a.canal)
    except ValueError as e:
        salir_con_error(f"Guion no válido ({a.archivo}): {e}")
    plan["canal"] = a.canal
    plan["avisos_guion"] = avisos
    guardar_json(plan, trabajo / "plan.json")
    log(f"Plan guardado en {trabajo/'plan.json'}: {len(plan['escenas'])} escenas, duración objetivo {plan['duracion']:.0f}s")
    for av in avisos:
        log("AVISO:", av)


if __name__ == "__main__":
    main()
