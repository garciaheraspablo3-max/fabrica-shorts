"""Utilidades comunes: configuración, rutas, ejecución de comandos, texto."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
CONFIG = RAIZ / "config"


def cargar_yaml(nombre: str) -> dict:
    with open(CONFIG / nombre, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _mezclar(base: dict, extra: dict) -> dict:
    out = dict(base)
    for k, v in (extra or {}).items():
        out[k] = _mezclar(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def estilo_actual() -> dict:
    """Variación de estilo de un Short concreto (config/estilos.yaml, por ARCHIVO del guion), para que no todos salgan iguales.
    El Short en curso se indica con la variable de entorno FABRICA_ARCHIVO (la pone fabrica.py)."""
    import os
    archivo = os.environ.get("FABRICA_ARCHIVO")
    if not archivo or not (CONFIG / "estilos.yaml").exists():
        return {}
    return (cargar_yaml("estilos.yaml") or {}).get(archivo) or {}


def cargar_ajustes() -> dict:
    return _mezclar(cargar_yaml("ajustes.yaml"), estilo_actual().get("ajustes"))


def cargar_canales() -> dict:
    return cargar_yaml("canales.yaml")


def canal(nombre: str) -> dict:
    canales = cargar_canales()["canales"]
    if nombre not in canales:
        raise SystemExit(f"Canal desconocido: {nombre!r}. Canales: {', '.join(canales)}")
    return _mezclar(canales[nombre], estilo_actual().get("canal"))


def log(*partes) -> None:
    print(*partes, flush=True)


def ejecutar(cmd: list, *, capturar: bool = True, check: bool = True, cwd=None) -> subprocess.CompletedProcess:
    """Ejecuta un comando. En caso de error muestra el final de stderr (nunca secretos: no se pasan)."""
    r = subprocess.run([str(c) for c in cmd], capture_output=capturar, text=True, cwd=cwd, stdin=subprocess.DEVNULL)
    if check and r.returncode != 0:
        cola = (r.stderr or "")[-2500:]
        raise RuntimeError(f"Falló {cmd[0]} (código {r.returncode}):\n{cola}")
    return r


def normalizar(texto: str) -> str:
    """minúsculas, sin acentos, sin espacios: para comparar nombres."""
    t = unicodedata.normalize("NFKD", texto)
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r"[\s_]+", "-", t.strip())


def slug(texto: str) -> str:
    t = normalizar(texto)
    return re.sub(r"[^a-z0-9\-]+", "", t).strip("-")


def guardar_json(obj, ruta: Path) -> None:
    Path(ruta).parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def leer_json(ruta: Path):
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)


def salir_con_error(msg: str, codigo: int = 1):
    print(f"ERROR: {msg}", file=sys.stderr, flush=True)
    raise SystemExit(codigo)
