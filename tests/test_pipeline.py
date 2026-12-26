"""Pruebas del sistema con material sintético (sin Drive ni internet).  Ejecutar:  python -m unittest discover -s tests -v"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import material_prueba
from pipeline import calidad, fabrica, guion
from pipeline.drive import FuenteLocal, arbol


class TestGuion(unittest.TestCase):
    def test_formato_completo(self):
        plan, avisos = guion.construir_plan(material_prueba.GUION)
        self.assertEqual(plan["archivo"], "001-lanzaguisantes")
        self.assertEqual(plan["duracion"], 24.0)
        self.assertEqual(plan["logo"]["archivo"], "logo-pvz-1.png")
        self.assertEqual((plan["logo"]["vertical"], plan["logo"]["horizontal"]), ("superior", "derecha"))
        self.assertEqual(len(plan["escenas"]), 3)
        e0 = plan["escenas"][0]
        self.assertEqual(e0["clip"], {"archivo": "gameplay-1.mp4", "inicio": 2.0, "fin": 7.0})
        self.assertEqual(e0["recorte"], "lanzaguisantes.png")  # "(opcional)" no forma parte del nombre
        self.assertTrue(e0["zooms"])
        self.assertEqual(plan["escenas"][2]["sonidos"][0]["volumen"], 60)
        self.assertEqual(e0["movimiento"], "golpe")
        self.assertEqual(e0["zooms"][0]["escala"], 1.2)
        self.assertEqual(e0["sonidos"][0]["t"], 0.8)

    def test_planos_ritmo(self):
        from pipeline import camara, planos
        from pipeline.comun import cargar_ajustes
        aj = cargar_ajustes()
        plan = {"escenas": [{"indice": i, "nombre": n} for i, n in enumerate("ABCDE")]}
        tiempos = [{"indice": i, "t0": a, "dur": d} for i, (a, d) in enumerate([(0, 8), (8, 8), (16, 8), (24, 8), (32, 7)])]
        P = planos.construir_planos(plan, tiempos, aj)
        self.assertEqual((P[0]["t0"], P[0]["dur"], P[1]["t0"]), (0, 8, 8))          # plano largo de 0 a 8 s
        self.assertEqual(len(P) - 1, 7)                                               # solo 7 cortes
        self.assertAlmostEqual(sum(p["dur"] for p in P), 39, 2)
        self.assertTrue(all(a["movimiento"] != b["movimiento"] or a["zooms"] or b["zooms"] for a, b in zip(P, P[1:])))   # un zoom ya es un movimiento distinto
        zz = [z for p in P for z in p["zooms"]]
        self.assertTrue(2 <= len(zz) <= 5)                                            # 2 zooms + hasta 2 extra + el último plano, lentos y sin volver atrás
        self.assertTrue(all(z["sin_vuelta"] and z["fin"] - z["inicio"] >= 1.5 for z in zz))
        self.assertFalse(any(p["movimiento"].startswith("zoom") for p in P))
        tr = [p["transicion"] for p in P[1:]]
        self.assertEqual(len(set(tr)), 7)                                             # 7 distintas, una por corte
        self.assertTrue(all(t in camara.TRANSICIONES for t in tr))
        self.assertGreaterEqual(sum(len(p["slides"]) for p in P), 6)                  # desplazamientos laterales dentro de los planos
        ev = planos.sfx_automaticos(P, [], aj, 39)
        self.assertEqual(sum("corte a plano" in x["motivo"] for x in ev), 7)

    def test_reglas_de_camara(self):
        from pipeline import camara
        plan, avisos = guion.construir_plan(material_prueba.GUION.replace("MOVIMIENTO: golpe de zoom", "MOVIMIENTO: golpe de zoom\n").replace(
            "[08-16] DATO", "[08-16] DATO\nMOVIMIENTO: golpe de zoom").replace("[16-24] CIERRE", "[16-24] CIERRE\nMOVIMIENTO: golpe de zoom"))
        esc = plan["escenas"]
        self.assertLessEqual(sum(e["movimiento"] == "golpe" for e in esc), 2)
        for a, b in zip(esc, esc[1:]):
            self.assertNotEqual(a["movimiento"], b["movimiento"])
            self.assertNotEqual(a["encuadre"], b["encuadre"])
        trans = [e["transicion"] for e in esc[1:]]
        self.assertNotEqual(trans[0], trans[1])
        self.assertTrue(any("golpe" in a for a in avisos))

    def test_errores_claros(self):
        with self.assertRaises(ValueError):
            guion.construir_plan("ARCHIVO: x\nDURACION: 10s\n")
        with self.assertRaises(ValueError):
            guion.construir_plan("ARCHIVO: x\n[00-04] A\nCLIP: a.mp4 desde 1\n")

    def test_voz_multilinea_y_blancos(self):
        plan, _ = guion.construir_plan("ARCHIVO: x\nDURACION: 5s\n\n[00-05] A\nVOZ: hola\n  mundo\nRECORTE: -\n")
        self.assertEqual(plan["escenas"][0]["voz"], "hola mundo")
        self.assertIsNone(plan["escenas"][0]["recorte"])


class TestTexto(unittest.TestCase):
    def test_no_parte_palabras(self):
        import textwrap
        for t in ["SIGUE EL LANZAGUISANTES", "UN DISPARO CADA ~1,5 S", "100 SOLES. ¿POR QUÉ PRIMERO?"]:
            n = -(-len(t) // 20)
            lineas = textwrap.wrap(t, max(max(len(w) for w in t.split()), -(-len(t) // n)), break_long_words=False)
            self.assertEqual(" ".join(lineas), t)
            self.assertTrue(all(len(x) > 2 for x in lineas), lineas)


class TestPunteaPunta(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.drive = material_prueba.crear(cls.tmp / "drive")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def correr(self, nombre, drive=None, guion_txt=None):
        trabajo = self.tmp / nombre
        d = drive or self.drive
        return fabrica.ejecutar_short("pvz", guion_txt or "001-lanzaguisantes.txt", trabajo, str(d), "prueba", True, None, False), trabajo

    def test_short_completo_ok(self):
        codigo, trabajo = self.correr("ok")
        self.assertEqual(codigo, 0)
        res = json.loads((trabajo / "calidad.json").read_text())
        self.assertEqual(res["estado"], "ok", res)
        info = res["info"]
        montaje = json.loads((trabajo / "montaje.json").read_text())
        pausas = {p["escena"]: p for p in montaje["pausas"]}
        self.assertIn("tramo cambiado", pausas["DATO"]["estado"])          # el tramo con "GAME PAUSED" se sustituyó
        self.assertEqual(pausas["GANCHO"]["estado"], "sin pausa")
        self.assertTrue(all(p["centro_planta_lienzo"] for p in montaje["planos"]))  # planta localizada en todos los planos
        self.assertEqual((info["video"]["ancho"], info["video"]["alto"]), (1080, 1920))

    def test_reanuda_sin_repetir(self):
        _, trabajo = self.correr("reanudar")
        antes = (trabajo / "voz.json").stat().st_mtime_ns
        self.correr("reanudar")
        self.assertEqual(antes, (trabajo / "voz.json").stat().st_mtime_ns)

    def test_recursos_faltantes_dejan_revisar(self):
        d = material_prueba.crear(self.tmp / "drive_faltan", con_faltantes=True)
        codigo, trabajo = self.correr("faltan", d)
        res = json.loads((trabajo / "calidad.json").read_text())
        self.assertEqual(codigo, 0)
        self.assertEqual(res["estado"], "revisar")
        self.assertTrue(any("meme-sorpresa.png" in m for m in res["problemas_recursos"]))  # error de recurso, sin parar
        self.assertTrue(any("pop-sfx.mp3" in m for m in res["avisos"]))  # sonido automático ausente: aviso

    def test_duracion_fuera_de_rango_falla(self):
        d = material_prueba.crear(self.tmp / "drive_dur")
        g = d / "pvz/guiones/001-lanzaguisantes.txt"
        g.write_text(g.read_text().replace("DURACION: 24s", "DURACION: 38s"))
        codigo, trabajo = self.correr("dur", d)
        self.assertEqual(codigo, 2)
        self.assertEqual(json.loads((trabajo / "calidad.json").read_text())["estado"], "fallo")

    def test_arbol_avisa_de_nombres(self):
        lineas, raros = arbol(FuenteLocal(self.drive))
        self.assertTrue(any("GTA-Comparaciones/recursos" in r for r in raros))  # faltan carpetas en el material de prueba


class TestZonGirasol(unittest.TestCase):
    """Montaje nuevo del canal pvz (tabla de planos por frase)."""

    def test_solo_zongirasol(self):
        from pipeline import zongirasol as z
        from pipeline.comun import cargar_canales
        cs = cargar_canales()["canales"]
        self.assertEqual([k for k, c in cs.items() if c.get("montaje") == "zongirasol"], ["pvz"])
        self.assertFalse(z.corresponde(cs["gta-comparaciones"], "gta-comparaciones", "cualquiera"))
        self.assertTrue(z.corresponde(cs["pvz"], "pvz", "007-lanzamaiz"))
        for f in (z.RAIZ / "guiones/pvz").glob("*.txt"):           # los Shorts ya hechos siguen con su montaje
            self.assertEqual(z.corresponde(cs["pvz"], "pvz", f.stem), z.ruta_tabla("pvz", f.stem).exists())
        with self.assertRaises(SystemExit):                          # Short nuevo sin tabla: se para y avisa
            z.corresponde(cs["pvz"], "pvz", "999-nuevo")

    def test_silencios_y_tiempos(self):
        from pipeline import zongirasol as z
        tr = z.tramos_de_voz(10, [[2.0, 2.5], [6.0, 7.0], [9.0, 9.4]], 9.0, [6.5])
        self.assertEqual(len(tr), 2)                                  # el silencio de la pausa a propósito se deja
        self.assertAlmostEqual(sum(b - a for a, b in tr), 9 - 0.5 + z.SILENCIO_QUEDA, 3)
        self.assertAlmostEqual(z.a_tiempo_nuevo(3.0, tr), 2.5 + z.SILENCIO_QUEDA, 3)

    def test_evento_en_su_palabra(self):
        from pipeline import zongirasol as z
        cam = [{"s": "inicio", "x": 0.5, "y": 0.5, "ancho": 400}]
        voz = {"dur": 3.0, "frases": [{"i": 0, "texto": "uno dos tres", "palabras": [
            {"texto": "uno", "ini": 0.0, "fin": 0.5}, {"texto": "dos", "ini": 1.0, "fin": 1.4}, {"texto": "tres", "ini": 2.0, "fin": 3.0}]}]}
        tabla = {"frases": [{"texto": "uno dos tres", "planos": [
            {"accion": "a", "archivo": "v", "camara": cam, "empieza_s": 5.0},
            {"accion": "b", "archivo": "v", "camara": cam, "desde": "dos", "palabra": "tres", "evento_s": 20.0}]}]}
        pl, total = z.linea_de_tiempo(tabla, voz)
        self.assertLessEqual(total - voz["dur"], 0.3)
        self.assertAlmostEqual(pl[1]["t_evento"], 2.0, 2)
        self.assertEqual(pl[0]["t1"], pl[1]["t0"])
        self.assertEqual(z.repetidos(pl, []), [])
        self.assertTrue(z.repetidos(pl, [("x", "v", 19.0, 19.5)]))

    def test_subtitulos_y_memes(self):
        from pipeline import zongirasol as z
        ws = [{"texto": t, "ini": k, "fin": k + 1} for k, t in enumerate("Los zombis de pe uve zeta no tienen ningún sentido.".split())]
        bl = z.bloques_de({"palabras": ws}, {})
        self.assertTrue(all(1 <= len(b["palabras"]) <= 3 for b in bl))
        self.assertIn("PvZ", " ".join(z._escrito(w) for b in bl for w in b["palabras"]))
        reg = {"usados": [{"video": "a", "fecha": "", "meme": "x.jpg"}], "bloqueados": [{"contiene": "calamardo", "durante_shorts": 10, "shorts_desde_entonces": []}]}
        m = lambda a, d=1.0: {"archivo": a, "t0": 0, "t1": d}
        self.assertFalse(z.problemas_memes([m("y.jpg")], "b", reg))
        for malo in ([m("x.jpg")], [m("calamardo-loco.jpg")], [m("y.jpg", 1.5)], [m("1"), m("2"), m("3")]):
            self.assertTrue(z.problemas_memes(malo, "b", reg))

    def test_animacion_con_piezas(self):
        from pipeline import animacion as a
        from pipeline import zongirasol as z
        voz = {"dur": 1.0, "frases": [{"i": 0, "texto": "salta ya", "palabras": [{"texto": "salta", "ini": 0.0, "fin": 0.4}, {"texto": "ya", "ini": 0.6, "fin": 1.0}]}]}
        nuez = {"pieza": "nuez", "claves": [{"t": 0, "x": 300, "y": 1080}, {"t": "ya-0.1", "y": 700}, {"t": "ya+0.1", "y": 1080}]}
        tabla = {"frases": [{"texto": "salta ya", "planos": [{"accion": "salto", "palabra": "ya", "animado": {"camara": [{"t": 0, "x": 540, "y": 960, "zoom": 1}], "actores": [nuez]}}]}]}
        pl, _ = z.linea_de_tiempo(tabla, voz)
        an = pl[0]["an"]
        self.assertAlmostEqual(a.pose(an["actores"][0]["claves"], 0.5)["y"], 700)
        self.assertEqual(a.pose(an["actores"][0]["claves"], 0.9)["x"], 300)          # lo que una clave no nombra se queda igual
        self.assertEqual(a.dibujar(an, 0.5).shape, (1920, 1080, 3))
        nuez["claves"][1]["t"] = "ya+0.3"                                            # poses desordenadas: avisa
        with self.assertRaises(SystemExit):
            z.linea_de_tiempo(tabla, voz)


if __name__ == "__main__":
    unittest.main()
