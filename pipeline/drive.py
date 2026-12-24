"""Google Drive (solo lectura) con la cuenta de servicio, y una fuente local equivalente para pruebas.

Secretos (variables de entorno, nunca se imprimen):
  GOOGLE_SERVICE_ACCOUNT_JSON   contenido JSON de la cuenta de servicio
  GOOGLE_DRIVE_FOLDER_ID        ID de la carpeta FabricaShorts

Uso:
  python pipeline/drive.py arbol                                   # lista todo y avisa de nombres raros
  python pipeline/drive.py listar --ruta PvZ/entrada
  python pipeline/drive.py descargar --ruta PvZ/entrada --archivo x.mp4 --destino trabajo/
  python pipeline/drive.py descargar --ruta PvZ/entrada --el-mas-pequeno --destino trabajo/

Nunca modifica ni borra nada en Drive: el permiso pedido es solo de lectura.
Las descargas se guardan en una caché (.cache/drive) y no se repiten si el archivo no cambió.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.comun import RAIZ, cargar_canales, log, normalizar, salir_con_error

API = "https://www.googleapis.com/drive/v3"
CARPETA = "application/vnd.google-apps.folder"
DOC_GOOGLE = "application/vnd.google-apps.document"
CACHE_DEFECTO = RAIZ / ".cache" / "drive"


def _segura(ruta: str) -> list[str]:
    return [p for p in ruta.replace("\\", "/").split("/") if p]


class Avisos(list):
    """Lista de avisos sin repetidos."""

    def append(self, x):
        if x not in self:
            super().append(x)


class FuenteBase:
    """Interfaz común: listar(ruta) y descargar(ruta, nombre, destino)."""

    avisos: list[str]

    def listar(self, ruta: str) -> list[dict]:
        raise NotImplementedError

    def descargar(self, ruta: str, nombre: str, destino: Path) -> Path | None:
        raise NotImplementedError

    def buscar(self, ruta: str, nombre: str) -> dict | None:
        """Busca un archivo por nombre exacto; si no, por nombre normalizado (anotando el aviso)."""
        try:
            items = self.listar(ruta)
        except FileNotFoundError:
            return None
        for it in items:
            if it["name"] == nombre and not it["is_dir"]:
                return it
        n = normalizar(nombre)
        for it in items:
            if not it["is_dir"] and normalizar(it["name"]) == n:
                self.avisos.append(f"Nombre distinto en Drive: pedido {nombre!r}, encontrado {it['name']!r} en {ruta}")
                return it
        # imagen pedida con otra extensión (p. ej. mazorcañon.png en el guion y mazorcañon.webp en Drive): se usa tal cual, sin renombrar
        IMG = (".png", ".jpg", ".jpeg", ".webp")
        base, ext = os.path.splitext(nombre)
        if ext.lower() in IMG:
            nb = normalizar(base)
            for pref in IMG:
                for it in items:
                    b2, e2 = os.path.splitext(it["name"])
                    if not it["is_dir"] and e2.lower() == pref and normalizar(b2) == nb:
                        self.avisos.append(f"Extensión distinta en Drive: pedido {nombre!r}, se usa {it['name']!r} de {ruta} (sin renombrar)")
                        return it
        return None


class Drive(FuenteBase):
    def __init__(self, cache_dir: Path | None = None, raiz_id: str | None = None):
        try:
            from google.auth.transport.requests import AuthorizedSession
            from google.oauth2 import service_account
        except ImportError:
            salir_con_error("Falta instalar dependencias: pip install -r requirements.txt")
        bruto = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON", "")
        if not bruto.strip():
            salir_con_error("Falta el secreto GOOGLE_SERVICE_ACCOUNT_JSON.")
        try:
            info = json.loads(bruto)
        except json.JSONDecodeError:
            # No se muestra el contenido para no filtrar el secreto.
            salir_con_error("GOOGLE_SERVICE_ACCOUNT_JSON no es un JSON válido.")
        creds = service_account.Credentials.from_service_account_info(
            info, scopes=["https://www.googleapis.com/auth/drive.readonly"]
        )
        self._s = AuthorizedSession(creds)
        self.raiz_id = raiz_id or os.environ.get("GOOGLE_DRIVE_FOLDER_ID", "").strip()
        if not self.raiz_id:
            salir_con_error("Falta el secreto GOOGLE_DRIVE_FOLDER_ID.")
        self.cache = Path(cache_dir or CACHE_DEFECTO)
        self.cache.mkdir(parents=True, exist_ok=True)
        self._manifiesto_ruta = self.cache / "manifiesto.json"
        self._manifiesto = json.loads(self._manifiesto_ruta.read_text()) if self._manifiesto_ruta.exists() else {}
        self._ids: dict[str, str] = {}
        self._listados: dict[str, list[dict]] = {}
        self.avisos = Avisos()
        self.descargados = 0
        self.reutilizados = 0
        self._raiz_resuelta: str | None = None

    # -- HTTP con reintentos ---------------------------------------------
    def _get(self, url, **kw):
        for intento in range(5):
            try:
                r = self._s.get(url, timeout=120, **kw)
            except Exception as e:  # red
                if intento == 4:
                    salir_con_error(f"Error de red con Drive: {type(e).__name__}")
                time.sleep(2 ** intento)
                continue
            if r.status_code in (429, 500, 502, 503, 504) and intento < 4:
                time.sleep(2 ** intento)
                continue
            if r.status_code == 404:
                salir_con_error("Drive devolvió 404: el ID no existe o la cuenta de servicio no tiene acceso.")
            if r.status_code in (401, 403):
                salir_con_error(f"Drive devolvió {r.status_code}: permisos insuficientes o credenciales no válidas.")
            r.raise_for_status()
            return r
        raise RuntimeError("inalcanzable")

    def _hijos(self, carpeta_id: str) -> list[dict]:
        if carpeta_id in self._listados:
            return self._listados[carpeta_id]
        items, token = [], None
        while True:
            params = {
                "q": f"'{carpeta_id}' in parents and trashed=false",
                "fields": "nextPageToken,files(id,name,mimeType,size,md5Checksum,modifiedTime)",
                "pageSize": 1000,
                "supportsAllDrives": "true",
                "includeItemsFromAllDrives": "true",
            }
            if token:
                params["pageToken"] = token
            d = self._get(f"{API}/files", params=params).json()
            for f in d.get("files", []):
                items.append({
                    "id": f["id"], "name": f["name"], "mime": f["mimeType"],
                    "is_dir": f["mimeType"] == CARPETA,
                    "size": int(f.get("size", 0) or 0),
                    "version": f.get("md5Checksum") or f.get("modifiedTime", ""),
                })
            token = d.get("nextPageToken")
            if not token:
                break
        items.sort(key=lambda x: x["name"])
        self._listados[carpeta_id] = items
        return items

    def _raiz(self) -> str:
        if self._raiz_resuelta:
            return self._raiz_resuelta
        raiz = self.raiz_id
        nombre = cargar_canales()["drive"].get("raiz_nombre", "")
        hijos = self._hijos(raiz)
        if nombre:
            for h in hijos:
                if h["is_dir"] and h["name"] == nombre:
                    self.avisos.append(f"El ID apunta a un padre de {nombre}; se descendió a esa carpeta.")
                    raiz = h["id"]
                    break
        self._raiz_resuelta = raiz
        return raiz

    def _carpeta_id(self, ruta: str) -> str:
        partes = _segura(ruta)
        clave = "/".join(partes)
        if clave in self._ids:
            return self._ids[clave]
        actual = self._raiz()
        recorrido = []
        for p in partes:
            recorrido.append(p)
            hijos = [h for h in self._hijos(actual) if h["is_dir"]]
            hit = next((h for h in hijos if h["name"] == p), None)
            if hit is None:
                hit = next((h for h in hijos if normalizar(h["name"]) == normalizar(p)), None)
                if hit:
                    self.avisos.append(f"Carpeta con nombre distinto: pedido {p!r}, en Drive {hit['name']!r}")
            if hit is None:
                raise FileNotFoundError("/".join(recorrido))
            actual = hit["id"]
        self._ids[clave] = actual
        return actual

    # -- interfaz ----------------------------------------------------------
    def listar(self, ruta: str) -> list[dict]:
        return self._hijos(self._carpeta_id(ruta))

    def descargar(self, ruta: str, nombre: str, destino: Path) -> Path | None:
        it = self.buscar(ruta, nombre)
        if not it:
            return None
        destino = Path(destino)
        destino.mkdir(parents=True, exist_ok=True)
        salida = destino / it["name"].replace("/", "-")      # en Drive un nombre puede llevar «/»; en el disco no
        en_cache = self.cache / "archivos" / it["id"]
        previo = self._manifiesto.get(it["id"])
        if previo and previo.get("version") == it["version"] and en_cache.exists():
            self.reutilizados += 1
        else:
            en_cache.parent.mkdir(parents=True, exist_ok=True)
            if it["mime"] == DOC_GOOGLE:  # un guion guardado como Documento de Google
                r = self._get(f"{API}/files/{it['id']}/export", params={"mimeType": "text/plain"}, stream=True)
            else:
                r = self._get(f"{API}/files/{it['id']}", params={"alt": "media", "supportsAllDrives": "true"}, stream=True)
            tmp = en_cache.with_suffix(".part")
            with open(tmp, "wb") as f:
                for trozo in r.iter_content(1 << 20):
                    f.write(trozo)
            tmp.replace(en_cache)
            self._manifiesto[it["id"]] = {"version": it["version"], "nombre": it["name"]}
            self._manifiesto_ruta.write_text(json.dumps(self._manifiesto))
            self.descargados += 1
        if salida.exists() or salida.is_symlink():
            salida.unlink()
        try:
            os.link(en_cache, salida)  # sin copiar bytes
        except OSError:
            shutil.copy2(en_cache, salida)
        return salida


class FuenteLocal(FuenteBase):
    """Directorio local con la misma estructura que Drive (para pruebas)."""

    def __init__(self, base: Path):
        self.base = Path(base)
        self.avisos = Avisos()
        self.descargados = 0
        self.reutilizados = 0

    def _dir(self, ruta: str) -> Path:
        d = self.base.joinpath(*_segura(ruta))
        if not d.is_dir():
            raise FileNotFoundError(ruta)
        return d

    def listar(self, ruta: str) -> list[dict]:
        out = []
        for p in sorted(self._dir(ruta).iterdir()):
            out.append({"id": str(p), "name": p.name, "mime": "", "is_dir": p.is_dir(),
                        "size": p.stat().st_size if p.is_file() else 0, "version": str(p.stat().st_mtime_ns)})
        return out

    def descargar(self, ruta: str, nombre: str, destino: Path) -> Path | None:
        it = self.buscar(ruta, nombre)
        if not it:
            return None
        Path(destino).mkdir(parents=True, exist_ok=True)
        salida = Path(destino) / it["name"]
        shutil.copy2(it["id"], salida)
        self.descargados += 1
        return salida


def abrir_fuente(local: str | None = None, cache_dir: str | None = None) -> FuenteBase:
    return FuenteLocal(Path(local)) if local else Drive(Path(cache_dir) if cache_dir else None)


# -- estructura esperada y comprobación de nombres -------------------------------
def estructura_esperada() -> dict[str, set[str]]:
    esperado: dict[str, set[str]] = {}
    for c in cargar_canales()["canales"].values():
        base = c["carpeta"]
        esperado[base] = {c["entrada"], c["guiones"], "recursos"}
        esperado[base] |= set(c.get("otras_carpetas", []))
        esperado[f"{base}/recursos"] = set(c["recursos"].values())
    return esperado


def arbol(fuente: FuenteBase) -> tuple[list[str], list[str]]:
    """Devuelve (líneas del árbol, nombres que no coinciden con la estructura esperada)."""
    esperado = estructura_esperada()
    lineas: list[str] = []
    raros: list[str] = []

    def recorrer(ruta: str, nivel: int):
        try:
            items = fuente.listar(ruta)
        except FileNotFoundError:
            lineas.append("  " * nivel + "(no encontrada)")
            return
        for it in items:
            if it["is_dir"]:
                lineas.append("  " * nivel + f"{it['name']}/")
                if ruta in esperado and it["name"] not in esperado[ruta]:
                    raros.append(f"Carpeta inesperada: {ruta}/{it['name']}")
                recorrer(f"{ruta}/{it['name']}" if ruta else it["name"], nivel + 1)
            else:
                mb = it["size"] / 1e6
                lineas.append("  " * nivel + f"{it['name']}  ({mb:.1f} MB)")
                n = it["name"]
                if " " in n or n != n.lower() or not n.isascii():
                    raros.append(f"Nombre de archivo fuera de convención: {ruta}/{n}")

    for canal in cargar_canales()["canales"].values():
        lineas.append(f"{canal['carpeta']}/")
        recorrer(canal["carpeta"], 1)
        for esperada in [f"{canal['carpeta']}/{canal['entrada']}", f"{canal['carpeta']}/{canal['guiones']}"] + \
                [f"{canal['carpeta']}/recursos/{v}" for v in canal["recursos"].values()]:
            try:
                fuente.listar(esperada)
            except FileNotFoundError:
                raros.append(f"Falta la carpeta esperada: {esperada}")
    return lineas, raros


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for nombre in ("arbol", "listar", "descargar"):
        s = sub.add_parser(nombre)
        s.add_argument("--local", help="usar un directorio local en vez de Drive (pruebas)")
        s.add_argument("--cache", help="carpeta de caché de descargas")
        if nombre == "arbol":
            s.add_argument("--salida", help="guardar el árbol en este archivo .md")
        else:
            s.add_argument("--ruta", required=True, help="p. ej. PvZ/entrada")
        if nombre == "descargar":
            s.add_argument("--archivo")
            s.add_argument("--el-mas-pequeno", action="store_true", help="descarga el archivo más pequeño de la carpeta")
            s.add_argument("--destino", default="trabajo")
    a = p.parse_args(argv)
    f = abrir_fuente(a.local, a.cache)

    if a.cmd == "arbol":
        lineas, raros = arbol(f)
        texto = ["# Contenido de Drive", "", "```"] + lineas + ["```", ""]
        texto += ["## Nombres a revisar (no se renombra nada)", ""] + ([f"- {r}" for r in raros] or ["- Ninguno"])
        if f.avisos:
            texto += ["", "## Avisos"] + [f"- {x}" for x in f.avisos]
        salida = "\n".join(texto)
        print(salida)
        if a.salida:
            Path(a.salida).parent.mkdir(parents=True, exist_ok=True)
            Path(a.salida).write_text(salida + "\n", encoding="utf-8")
    elif a.cmd == "listar":
        try:
            for it in f.listar(a.ruta):
                print(("[carpeta] " if it["is_dir"] else "") + it["name"] + ("" if it["is_dir"] else f"  ({it['size']/1e6:.1f} MB)"))
        except FileNotFoundError:
            salir_con_error(f"No existe la ruta {a.ruta} en Drive.")
    else:
        nombre = a.archivo
        if a.el_mas_pequeno:
            archivos = [i for i in f.listar(a.ruta) if not i["is_dir"]]
            if not archivos:
                salir_con_error(f"{a.ruta} no tiene archivos.")
            nombre = min(archivos, key=lambda i: i["size"])["name"]
        if not nombre:
            salir_con_error("Indica --archivo o --el-mas-pequeno.")
        ruta = f.descargar(a.ruta, nombre, Path(a.destino))
        if not ruta:
            salir_con_error(f"No se encontró {nombre} en {a.ruta}.")
        log(f"Descargado: {ruta} ({ruta.stat().st_size/1e6:.1f} MB; "
            f"{'caché' if f.reutilizados else 'nuevo'})")
        for x in f.avisos:
            log("AVISO:", x)


if __name__ == "__main__":
    main()
