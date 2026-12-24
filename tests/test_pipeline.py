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
from pipeline import calidad, editor, fabrica, generar_guiones, guion, voz
from pipeline.comun import cargar_yaml
from pipeline.drive import FuenteLocal, arbol

SONIDOS_GTA = {  # GTA_Comparaciones/recursos/efectos-sonidos en Drive (árbol del 13-12-2026)
    "FAHHHHH.mp3", "Piuww.mp3", "a-few-moments-later.mp3", "aaaaauuuuhhh.mp3", "alpha-wolf-song.mp3",
    "anime-pop-sfx.mp3", "anime-wowwwwww.mp3", "awkward.mp3", "bobesponja-fail.mp3", "bongo-run.mp3",
    "bruh.mp3", "calamardo-andando.mp3", "camera-shutter-sfx.mp3", "cartoon-boing.mp3", "coconut-sfx.mp3",
    "ddlc-select-sfx.mp3", "death-note-fortnite.mp3", "dun-dun-duuuunnnn.mp3", "explosion-2.mp3", "explosion-minecraft.mp3",
    "explosion.mp3", "flash-bang-meme.mp3", "flash-camera-sfx.mp3", "funny-whoosh-sfx.mp3", "gunshoot-meme.mp3",
    "iphone-notificacion.mp3", "its-raining-tacos-song.mp3", "love-meeee-song.mp3", "mario-jump-sound.mp3", "michaeljackson-heee.mp3",
    "minecraft-drop-sfx.mp3", "minecraft-eat.mp3", "minecraft-hit.mp3", "minecraft-xp.mp3", "money-sound-effect.mp3",
    "oh-my-gooood.mp3", "pedo.mp3", "pistol-shoot-sfx.mp3", "pop-sfx.mp3", "quack-cartoon.mp3",
    "reload-gun-sound.mp3", "respect-gta.mp3", "roblox-dead-ohhh.mp3", "roblox-sfx.mp3", "siuuuu-cr7.mp3",
    "slap-hard.mp3", "slip-sfx.mp3", "spin-sfx.mp3", "thud.mp3", "thunder.mp3",
    "transition-sfx.mp3", "transition.mp3", "vine-boom.mp3", "weeeeee.mp3", "what-the-hell-meme.mp3",
    "whoosh-sfx-2.mp3", "whoosh-wind-sfx.mp3", "whoosh.mp3", "windows-xp-critical-error.mp3", "wrong-answer.mp3",
}


class TestGuion(unittest.TestCase):
    def test_formato_completo(self):
        plan, avisos = guion.construir_plan(material_prueba.GUION)
        self.assertEqual(plan["archivo"], "001-lanzaguisantes")
        self.assertEqual(plan["duracion"], 21.0)
        self.assertEqual(plan["logo"]["archivo"], "logo-pvz-1.png")
        self.assertEqual((plan["logo"]["vertical"], plan["logo"]["horizontal"]), ("superior", "derecha"))
        self.assertEqual(len(plan["escenas"]), 3)
        e0 = plan["escenas"][0]
        self.assertEqual(e0["clip"], {"archivo": "gameplay-1.mp4", "inicio": 2.0, "fin": 7.0})
        self.assertEqual(e0["recorte"], "lanzaguisantes.png")  # "(opcional)" no forma parte del nombre
        self.assertTrue(e0["zoom"])
        self.assertEqual(plan["escenas"][2]["sonidos"][0]["volumen"], 60)

    def test_sonidos_automaticos(self):
        plan, _ = guion.construir_plan(material_prueba.GUION)
        trans = [s["archivo"] for e in plan["escenas"] for s in e["sfx"] if s["cuando"] == "transicion"]
        self.assertEqual(trans, ["transition.mp3", "transition-sfx.mp3"])
        pops = [s["archivo"] for e in plan["escenas"] for s in e["sfx"] if s["cuando"] == "imagen"]
        self.assertEqual(pops, ["pop-sfx.mp3", "anime-pop-sfx.mp3"])
        zooms = [s["archivo"] for e in plan["escenas"] for s in e["sfx"] if s["cuando"] == "zoom"]
        self.assertEqual(zooms, ["funny-whoosh-sfx.mp3"])

    def test_errores_claros(self):
        with self.assertRaises(ValueError):
            guion.construir_plan("ARCHIVO: x\nDURACION: 10s\n")
        with self.assertRaises(ValueError):
            guion.construir_plan("ARCHIVO: x\n[00-04] A\nCLIP: a.mp4 desde 1\n")

    def test_voz_multilinea_y_blancos(self):
        plan, _ = guion.construir_plan("ARCHIVO: x\nDURACION: 5s\n\n[00-05] A\nVOZ: hola\n  mundo\nRECORTE: -\n")
        self.assertEqual(plan["escenas"][0]["voz"], "hola mundo")
        self.assertIsNone(plan["escenas"][0]["recorte"])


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
        g = d / "PvZ/guiones/001-lanzaguisantes.txt"
        g.write_text(g.read_text().replace("DURACION: 21s", "DURACION: 38s"))
        codigo, trabajo = self.correr("dur", d)
        self.assertEqual(codigo, 2)
        self.assertEqual(json.loads((trabajo / "calidad.json").read_text())["estado"], "fallo")

    def test_arbol_avisa_de_nombres(self):
        lineas, raros = arbol(FuenteLocal(self.drive))
        self.assertTrue(any("GTA_Comparaciones/recursos" in r for r in raros))  # faltan carpetas en el material de prueba


class TestGTA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.drive = material_prueba.crear_gta(cls.tmp / "drive")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_juegos_y_alias(self):
        plan, avisos = guion.construir_plan(material_prueba.GUION_GTA, "gta-comparaciones")
        juegos = [e["juego"]["logo"] if e["juego"] else None for e in plan["escenas"]]
        self.assertEqual(juegos, [None, "gta-3-logo.png", "gta-vice-city-logo.png", "gta-san-andreas-logo.png",
                                  "gta-4-logo.png", "gta-5-logo.png", "gta-6-logo.png"])
        self.assertEqual(plan["escenas"][3]["juego"]["anio"], 2004)
        self.assertFalse(any("no es un juego conocido" in a for a in avisos))

    def test_estilo_subtitulos_gta(self):
        s = {"minusculas": True}
        self.assertEqual(editor._texto_sub("¿Qué pasa en el océano?", s), "que pasa en el oceano")
        self.assertEqual(editor._texto_sub("¿Qué pasa?", {}), "¿QUÉ PASA?")  # PvZ no cambia

    def test_short_gta_completo(self):
        trabajo = self.tmp / "gta"
        codigo = fabrica.ejecutar_short("gta-comparaciones", "001-avion-gta.txt", trabajo, str(self.drive), "prueba", True, None, False)
        self.assertEqual(codigo, 0)
        res = json.loads((trabajo / "calidad.json").read_text())
        self.assertEqual(res["estado"], "ok", res)
        montaje = json.loads((trabajo / "montaje.json").read_text())
        self.assertEqual(montaje["logos_de_juego"], 6)  # un logo por cada escena con JUEGO
        self.assertTrue(montaje["musica"])             # música elegida de musica-fondo-shorts/

    def test_guiones_generados_son_validos(self):
        datos = cargar_yaml("comparaciones-gta.yaml")
        self.assertGreaterEqual(len(datos["comparaciones"]), 8)
        for c in datos["comparaciones"]:
            plan, avisos = guion.construir_plan(generar_guiones.generar(c, datos["ajustes"]), "gta-comparaciones")
            esperados = generar_guiones.juegos_de(c)                       # 5 o 6 juegos
            self.assertEqual(len(plan["escenas"]), 3 + len(esperados), c["id"])   # 3 del gancho + un plano por juego
            juegos = [e["juego"]["nombre"] for e in plan["escenas"] if e["juego"]]
            self.assertEqual(juegos, [j for j in generar_guiones.ORDEN if j in esperados], c["id"])  # cronológico, GTA VI al final
            grabada = generar_guiones.leer_voz(c["id"])
            voces = 3 + len(esperados) if grabada else (3 if datos["ajustes"].get("gancho_con_voz", True) else 0)
            self.assertEqual(sum(1 for e in plan["escenas"] if e["voz"]), voces, c["id"])  # voz grabada en todas; si no, solo en el gancho
            if grabada:  # todas las palabras de la voz están en el guion, una vez y en orden, y cada juego empieza cuando se nombra
                self.assertEqual(" ".join(e["voz"] for e in plan["escenas"]), " ".join(w["texto"] for w in grabada), c["id"])
                for e in ([] if c.get("voz_cortes") else plan["escenas"][3:]):
                    self.assertTrue(generar_guiones._norm(e["voz"].split()[0]) in ("en", "y"), f"{c['id']} {e['nombre']}: {e['voz'][:20]}")
            for e in plan["escenas"]:  # los sonidos meme existen en Drive con ese nombre (lista de efectos-sonidos)
                for s in e["sonidos"]:
                    self.assertIn(s["archivo"], SONIDOS_GTA, f"{c['id']} {e['nombre']}")
            for e in plan["escenas"]:  # clips largos acelerados: la escena dura (fin - inicio) / velocidad
                cl = e["clip"]
                self.assertAlmostEqual(e["fin"] - e["inicio"], (cl["fin"] - cl["inicio"]) / cl.get("velocidad", 1.0), delta=0.15)
            if not voces:
                avisos = [x for x in avisos if not x.startswith("Ninguna escena tiene VOZ")]
            self.assertEqual(avisos, [], c["id"])

    def test_voz_grabada_cortada_sin_huecos(self):
        """Los trozos de la voz, puestos uno tras otro, son el MP3 original (sin silencios en los cortes)."""
        import array
        import subprocess
        import wave
        audio = voz.RAIZ / "voces" / "gta-comparaciones" / "018-mapa.mp3"
        texto = (voz.RAIZ / "guiones" / "gta-comparaciones" / "018-mapa.txt").read_text(encoding="utf-8")
        plan, _ = guion.construir_plan(texto, "gta-comparaciones")
        out = voz.generar_con_voz_grabada(plan, self.tmp / "corte", audio, audio.with_suffix(".palabras.json"))
        crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "1", "-ar", "48000", "-f", "s16le", "-"],
                               check=True, capture_output=True).stdout
        original = array.array("h", crudo)
        for e, v in zip(plan["escenas"], out["escenas"]):
            with wave.open(v["archivo"]) as f:
                trozo = array.array("h", f.readframes(4800))   # primera décima
            i = round(e["inicio"] * 48000)
            self.assertLess(max(abs(x - y) for x, y in zip(trozo, original[i:i + 4800])), 50, e["nombre"])

    def test_guion_ajustado_a_voz_grabada(self):
        palabras, t = [], 0.0
        texto = ("Qué pasa al robar un coche? En GTA 3 nada. En Vice City poco. En San Andreas algo. "
                 "En GTA 4 más. En GTA 5 mucho. Y en GTA 6 todo. Fin.").split()
        for w in texto:
            palabras.append({"texto": w, "inicio": round(t, 2), "fin": round(t + 0.3, 2)})
            t += 0.6 if w.endswith((".", "?")) else 0.35
        cortes = generar_guiones.cortes_por_voz(palabras)
        self.assertEqual(len(cortes), 6)
        self.assertEqual(cortes, sorted(cortes))
        c = cargar_yaml("comparaciones-gta.yaml")["comparaciones"][0]
        aj = cargar_yaml("comparaciones-gta.yaml")["ajustes"]
        plan, avisos = guion.construir_plan(generar_guiones.generar_con_voz(c, aj, palabras), "gta-comparaciones")
        self.assertEqual(avisos, [])
        for e, corte in zip(plan["escenas"][3:], cortes):
            self.assertAlmostEqual(e["inicio"], corte, delta=0.01)
            self.assertLessEqual(e["clip"].get("velocidad", 1.0), generar_guiones.VEL_MAX)

    def test_guiones_del_repositorio_estan_al_dia(self):
        datos = cargar_yaml("comparaciones-gta.yaml")
        for c in datos["comparaciones"]:
            ruta = Path(__file__).resolve().parent.parent / "guiones" / "gta-comparaciones" / f"{c['id']}.txt"
            self.assertEqual(ruta.read_text(encoding="utf-8"), generar_guiones.generar(c, datos["ajustes"]), f"{c['id']}: regenera con generar_guiones.py")

    def test_guion_se_lee_del_repositorio_si_no_esta_en_drive(self):
        ruta = guion.leer_guion("gta-comparaciones", "001-robar-coche.txt", FuenteLocal(self.drive), self.tmp / "g")
        self.assertTrue(ruta.exists())

    def test_arbol_gta_sin_carpetas_inesperadas(self):
        _, raros = arbol(FuenteLocal(self.drive))
        self.assertFalse(any("GTA_Comparaciones/recursos" in r for r in raros), raros)


if __name__ == "__main__":
    unittest.main()
