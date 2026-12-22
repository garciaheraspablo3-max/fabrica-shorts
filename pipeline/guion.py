"""Lee un guion .txt (solo lee, nunca genera guiones) y lo convierte en un plan de edición JSON.

Uso:
  python pipeline/guion.py --canal pvz --archivo 001-lanzaguisantes.txt [--local DIR_TIPO_DRIVE] [--trabajo trabajo/001]
  python pipeline/guion.py --canal pvz --archivo 001-lanzaguisantes.txt --texto guion.txt   # leer un .txt ya descargado

Formato aceptado: ver README. Cabecera (ARCHIVO, TEMA, FORMATO, DURACION, LOGO) y escenas
"[00-04] NOMBRE" con VOZ, TEXTO, CLIP, RECORTE, ALMANAQUE, MEME y SONIDO.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline import camara
from pipeline.comun import canal as cfg_canal
from pipeline.comun import cargar_ajustes, guardar_json, log, normalizar, salir_con_error

CABECERA = {"ARCHIVO", "TEMA", "FORMATO", "DURACION", "LOGO"}
CAMPOS_ESCENA = {"VOZ", "TEXTO", "CLIP", "RECORTE", "ALMANAQUE", "MEME", "SONIDO", "ZOOM", "MOVIMIENTO", "ENCUADRE", "TRANSICION"}
RE_CLAVE = re.compile(r"^\s*([A-Za-zÁÉÍÓÚáéíóú]+)\s*:\s*(.*?)\s*$")
RE_ESCENA = re.compile(r"^\s*\[\s*(\d+(?:[.,]\d+)?)\s*-\s*(\d+(?:[.,]\d+)?)\s*\]\s*(.*?)\s*$")
RE_CLIP = re.compile(r"^(?P<n>.+?)\s+inicio\s*=\s*(?P<i>\d+(?:[.,]\d+)?)\s+fin\s*=\s*(?P<f>\d+(?:[.,]\d+)?)"
                     r"(?:\s+foco\s*=\s*(?P<fx>0?\.\d+|0|1)\s*,\s*(?P<fy>0?\.\d+|0|1))?\s*$", re.I)   # foco=x,y: dónde centrar el zoom (0-1)
RE_CLAVEVALOR = re.compile(r"\b(volumen|t|inicio|fin|escala|centro|x|y|palabra)\s*=\s*([^\s]+)", re.I)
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
    plan: dict = {"archivo": None, "tema": None, "formato": "9:16", "duracion": None, "logo": None, "escenas": []}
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
                      "voz": "", "texto": "", "clip": None, "recorte": None, "almanaque": None, "meme": None, "sonidos": [],
                      "zooms": [], "movimiento": None, "encuadre": None, "transicion": None}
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
            elif clave == "CLIP" and re.match(r"^\s*BUSCAR\b", valor, re.I):
                # "CLIP: BUSCAR planta=jalapeno": el tramo sale de la búsqueda automática (tramos/<canal>/<ARCHIVO>.json)
                mb = re.search(r"planta\s*=\s*(\S+)", valor, re.I)
                escena["clip"] = None
                escena["clip_buscar"] = mb.group(1) if mb else (plan.get("tema") or "")
            elif clave == "CLIP":
                mm = RE_CLIP.match(valor)
                if not mm:
                    raise ValueError(f"Línea {n}: CLIP debe ser 'archivo.mp4 inicio=12.0 fin=16.0' (recibido: {valor!r})")
                i, f = _num(mm.group("i")), _num(mm.group("f"))
                if f <= i:
                    raise ValueError(f"Línea {n}: en CLIP, fin debe ser mayor que inicio.")
                escena["clip"] = {"archivo": mm.group("n").strip(), "inicio": i, "fin": f}
                if mm.group("fx") is not None:
                    escena["clip"]["foco"] = {"x": float(mm.group("fx")), "y": float(mm.group("fy"))}
            elif clave == "SONIDO":
                v = _limpio_recurso(valor)
                if v:
                    kv = {k.lower(): x for k, x in RE_CLAVEVALOR.findall(v)}
                    nombre = RE_CLAVEVALOR.split(v)[0].strip()
                    try:
                        escena["sonidos"].append({"archivo": nombre, "volumen": _num(kv["volumen"]) if "volumen" in kv else None,
                                                  "t": _num(kv["t"]) if "t" in kv else None, "palabra": kv.get("palabra")})
                    except ValueError:
                        raise ValueError(f"Línea {n}: SONIDO con valores no numéricos: {valor!r}")
            elif clave == "ZOOM":
                kv = {k.lower(): x for k, x in RE_CLAVEVALOR.findall(valor)}
                try:
                    ini = _num(kv.get("inicio", "0.3"))
                    fin = _num(kv["fin"]) if "fin" in kv else ini + 1.5
                    esc = _num(kv.get("escala", "1.15"))
                    centro = {"tipo": "planta"}
                    c = kv.get("centro", "planta").lower()
                    if "x" in kv and "y" in kv:
                        centro = {"tipo": "xy", "x": _num(kv["x"]), "y": _num(kv["y"])}
                    elif "," in c:
                        cx, cy = c.split(",", 1)
                        centro = {"tipo": "xy", "x": _num(cx), "y": _num(cy)}
                    elif c.startswith("cent"):
                        centro = {"tipo": "centro"}
                except ValueError:
                    raise ValueError(f"Línea {n}: ZOOM no válido: {valor!r} (ejemplo: inicio=1.0 fin=3.0 escala=1.15 centro=planta)")
                if fin <= ini:
                    raise ValueError(f"Línea {n}: en ZOOM, fin debe ser mayor que inicio.")
                if not (camara.ESCALA_MIN <= esc <= camara.ESCALA_MAX):
                    avisos.append(f"Línea {n}: ZOOM escala {esc} fuera de 1.0–1.2; se ajusta.")
                    esc = max(camara.ESCALA_MIN, min(camara.ESCALA_MAX, esc))
                escena["zooms"].append({"inicio": ini, "fin": fin, "escala": esc, "centro": centro})
            elif clave == "MOVIMIENTO":
                m = camara.nombre_movimiento(valor)
                if not m:
                    raise ValueError(f"Línea {n}: MOVIMIENTO desconocido {valor!r}. Opciones: " + ", ".join(camara.MOVIMIENTOS.values()))
                escena["movimiento"] = m
            elif clave == "ENCUADRE":
                m = camara.nombre_encuadre(valor)
                if not m:
                    raise ValueError(f"Línea {n}: ENCUADRE desconocido {valor!r}. Opciones: general, acercamiento, lateral")
                escena["encuadre"] = m
            elif clave == "TRANSICION":
                m = camara.nombre_transicion(valor)
                if not m:
                    raise ValueError(f"Línea {n}: TRANSICION desconocida {valor!r}. Opciones: " + ", ".join(camara.TRANSICIONES))
                escena["transicion"] = m
            elif clave == "MEME":     # "MEME: archivo.jpg t=5.2" -> el meme aparece a los 5,2 s de la escena
                v = _limpio_recurso(valor)
                kv = {k.lower(): x for k, x in RE_CLAVEVALOR.findall(v or "")}
                escena["meme"] = RE_CLAVEVALOR.split(v)[0].strip() if v else None
                try:
                    escena["meme_t"] = _num(kv["t"]) if "t" in kv else None
                    escena["meme_palabra"] = kv.get("palabra")     # "palabra=bestia": sale cuando la voz dice esa palabra
                except ValueError:
                    raise ValueError(f"Línea {n}: MEME con t no numérico: {valor!r}")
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


def construir_plan(texto: str) -> tuple[dict, list[str]]:
    plan, avisos = parsear(texto)
    # palabra= puesta desde config/estilos.yaml (palabra_por_archivo) para memes y sonidos que no la llevan en el guion
    ppa = cargar_ajustes().get("palabra_por_archivo") or {}
    def _en_voz(e, pal):   # solo si esa palabra se dice en ESTA escena (un sonido repetido en otra escena se queda con su t=)
        import unicodedata
        n = lambda w: "".join(c for c in unicodedata.normalize("NFD", w.lower()) if c.isalnum() and not unicodedata.combining(c))
        return n(pal) in {n(w) for w in (e.get("voz") or "").split()}
    for e in plan["escenas"]:
        if e.get("meme") in ppa and not e.get("meme_palabra") and _en_voz(e, ppa[e["meme"]]):
            e["meme_palabra"] = ppa[e["meme"]]
        for sx in e.get("sonidos", []):
            if sx["archivo"] in ppa and not sx.get("palabra") and _en_voz(e, ppa[sx["archivo"]]):
                sx["palabra"] = ppa[sx["archivo"]]
    avisos += camara.planificar_edicion(plan, cargar_ajustes())
    # intro: la planta y su ficha del almanaque salen del propio guion (RECORTE / ALMANAQUE) o, si no, del nombre del recorte
    rec = next((e["recorte"] for e in plan["escenas"] if e.get("recorte")), None)
    alm = next((e["almanaque"] for e in plan["escenas"] if e.get("almanaque")), None)
    if rec and not alm:
        alm = rec   # mismo nombre de archivo en almanaque/ (p. ej. lanzaguisantes.png)
    plan["intro_recorte"], plan["intro_almanaque"] = rec, alm
    resolver_busquedas(plan, avisos)
    return plan, avisos


def resolver_busquedas(plan: dict, avisos: list[str]) -> None:
    """Escenas con 'CLIP: BUSCAR planta=X': su tramo sale de tramos/<canal>/<ARCHIVO>.json (lista de {escena, video, inicio, fin}),
    que se guarda en el repo tras enseñar al usuario la lista de la búsqueda."""
    pend = [e for e in plan["escenas"] if e.get("clip_buscar") and not e.get("clip")]
    if not pend:
        return
    from pipeline.comun import RAIZ
    import json
    cand = sorted((RAIZ / "tramos").glob(f"*/{plan['archivo']}.json"))
    if not cand:
        avisos.append(f"CLIP BUSCAR: falta tramos/<canal>/{plan['archivo']}.json (hay que hacer antes la búsqueda de la planta).")
        return
    tramos = json.loads(cand[0].read_text(encoding="utf-8"))
    por_nombre = {t.get("escena"): t for t in tramos if t.get("escena")}
    libres = [t for t in tramos if not t.get("escena")]
    for e in pend:
        t = por_nombre.get(e["nombre"]) or (libres.pop(0) if libres else None)
        if not t:
            avisos.append(f"CLIP BUSCAR de {e['nombre']}: no hay tramo en {cand[0].name}.")
            continue
        e["clip"] = {"archivo": t["video"], "inicio": float(t["inicio"]), "fin": float(t["fin"])}
        if t.get("foco"):
            e["clip"]["foco"] = t["foco"]
        if t.get("eventos"):
            e["clip"]["eventos"] = [float(x) for x in t["eventos"]]     # explosiones visibles (segundo del vídeo de origen)
        if t.get("encuadre"):     # general | acercamiento | lateral: encuadre elegido a mano para que se vea la acción
            e["clip"]["encuadre"] = t["encuadre"]
        if t.get("segundo"):      # pantalla partida: este tramo va en la mitad izquierda y 'segundo' en la derecha
            s2 = t["segundo"]
            e["clip2"] = {"archivo": s2["video"], "inicio": float(s2["inicio"]), "fin": float(s2["fin"]), "foco": s2.get("foco")}
        e["clip_buscado"] = {k: t[k] for k in ("puntuacion", "video") if k in t}


def leer_guion(canal: str, archivo: str, fuente, destino: Path) -> Path:
    c = cfg_canal(canal)
    ruta = fuente.descargar(f"{c['carpeta']}/{c['guiones']}", archivo, destino)
    if not ruta:   # guion que el usuario pasó por el chat: copia literal en el repositorio (guiones/<canal>/)
        repo = Path(__file__).resolve().parent.parent / "guiones" / canal / archivo
        if repo.exists():
            log(f"El guion {archivo} no está en Drive ({c['carpeta']}/{c['guiones']}); se usa la copia del repositorio guiones/{canal}/{archivo}.")
            return repo
        salir_con_error(f"No existe el guion {archivo} en {c['carpeta']}/{c['guiones']} ni en guiones/{canal}/ del repositorio.")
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
        plan, avisos = construir_plan(ruta.read_text(encoding="utf-8-sig"))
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
