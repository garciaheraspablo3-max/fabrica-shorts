#!/usr/bin/env node
/* Renderiza un episodio del motor SVG con Chromium (Playwright) fotograma a fotograma.
 *
 *  node largos/render.js --ep edgar --texto                       -> JSON con el texto de voz de cada plano
 *  node largos/render.js --ep edgar --voz voz.json --info info.json -> tiempos + eventos de sonido + música
 *  node largos/render.js --ep edgar --voz voz.json --fotos 1.5,20 --dir fotos/
 *  node largos/render.js --ep edgar --voz voz.json --planos --dir fotos/   (un fotograma por plano)
 *  node largos/render.js --ep edgar --voz voz.json --video salida.mp4 [--fps 30] [--workers 4] [--desde s --hasta s]
 * voz.json: [{dur, palabras:[{w,t}]}] por plano (de edge-tts); si falta, se estiman los tiempos. */
"use strict";
const path = require("path");
const fs = require("fs");
const { spawn } = require("child_process");
const { chromium } = require("playwright");

function args() {
  const a = {}, v = process.argv.slice(2);
  for (let i = 0; i < v.length; i++) {
    if (!v[i].startsWith("--")) continue;
    const k = v[i].slice(2);
    if (i + 1 < v.length && !v[i + 1].startsWith("--")) a[k] = v[++i]; else a[k] = true;
  }
  return a;
}
const A = args();
const EP = A.ep || "edgar";
const URL_ = "file://" + path.resolve(__dirname, "motor", "index.html") + "?ep=" + EP;

async function abrir(browser, voz) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  page.on("console", m => { if (m.type() === "error" || m.type() === "warning") console.error("[página]", m.text()); });
  page.on("pageerror", e => console.error("[página] error:", e.message));
  await page.goto(URL_);
  await page.waitForFunction(() => window.EPISODIO_LISTO === true, null, { timeout: 30000 });
  await page.evaluate(async (voz) => {
    iniciarDefs();
    await document.fonts.ready;
    for (const f of ["40px Lilita", "400 40px Fredoka", "600 40px Fredoka", "700 40px Fredoka", "40px Mano", "500 40px Lora", "700 40px Lora", "italic 700 40px Lora", "italic 500 40px Lora", "40px Rotulador"]) { try { await document.fonts.load(f); } catch (e) { } }
    await document.fonts.ready;
    const faltan = [...document.fonts].filter(f => f.status !== "loaded").map(f => f.family + " " + f.weight);
    if (faltan.length) console.error("fuentes sin cargar: " + faltan.join(", "));
    construirTiempos(voz);
  }, voz);
  return page;
}

async function main() {
  const voz = A.voz && fs.existsSync(A.voz) ? JSON.parse(fs.readFileSync(A.voz, "utf8")) : null;
  const browser = await chromium.launch({ args: ["--disable-gpu", "--font-render-hinting=none"] });
  try {
    const page = await abrir(browser, voz);
    if (A.texto) {
      const tx = await page.evaluate(() => textos());
      process.stdout.write(JSON.stringify(tx, null, 1));
      return;
    }
    if (A.info) {
      const info = await page.evaluate(() => ({ total: duracionTotal(), tiempos: TIEMPOS, eventos: eventosSonido(), musica: tramosMusica(), planos: resumenPlanos(), titulo: EP.titulo }));
      fs.writeFileSync(A.info, JSON.stringify(info, null, 1));
      console.error(`info: ${info.planos.length} planos, ${info.total.toFixed(1)} s, ${info.eventos.length} sonidos`);
    }
    if (A.fotos || A.planos) {
      const dir = A.dir || "fotos";
      fs.mkdirSync(dir, { recursive: true });
      let tiempos;
      if (A.planos) {
        tiempos = await page.evaluate((k) => TIEMPOS.planos.map(p => p.inicio + Math.min(p.dur - 0.05, p.dur * k)), parseFloat(A.k || "0.7"));
        if (A.solo) { const [a, b] = A.solo.split("-").map(Number); tiempos = tiempos.slice(a, (b || a) + 1).map((t, j) => [a + j, t]); }
        else tiempos = tiempos.map((t, j) => [j, t]);
      } else tiempos = String(A.fotos).split(",").map(Number).map((t, j) => [j, t]);
      for (const [j, t] of tiempos) {
        await page.evaluate(t => render(t), t);
        const nombre = path.join(dir, A.planos ? `plano-${String(j).padStart(3, "0")}.png` : `t-${t.toFixed(2)}.png`);
        await page.screenshot({ path: nombre, type: "png" });
      }
      console.error(`${tiempos.length} fotos en ${dir}`);
    }
    if (A.video) await video(browser, page, voz);
  } finally {
    await browser.close();
  }
}

async function video(browser, page0, voz) {
  const fps = parseFloat(A.fps || "30");
  const total = await page0.evaluate(() => duracionTotal());
  const desde = parseFloat(A.desde || "0"), hasta = Math.min(total, parseFloat(A.hasta || String(total)));
  const nfr = Math.floor((hasta - desde) * fps);
  const workers = Math.max(1, parseInt(A.workers || "4"));
  const trozo = Math.ceil(nfr / workers);
  const tmp = A.video + ".partes";
  fs.mkdirSync(tmp, { recursive: true });
  const t0 = Date.now();
  let hechos = 0;
  const partes = [];
  const tareas = [];
  for (let w = 0; w < workers; w++) {
    const f0 = w * trozo, f1 = Math.min(nfr, f0 + trozo);
    if (f0 >= f1) break;
    const salida = path.join(tmp, `parte-${w}.mp4`);
    partes.push(salida);
    tareas.push((async () => {
      const page = w === 0 ? page0 : await abrir(browser, voz);
      const ff = spawn("ffmpeg", ["-y", "-v", "error", "-f", "image2pipe", "-framerate", String(fps), "-c:v", "mjpeg", "-i", "-",
        "-c:v", "libx264", "-preset", A.preset || "medium", "-crf", A.crf || "18", "-pix_fmt", "yuv420p", "-r", String(fps), salida], { stdio: ["pipe", "inherit", "inherit"] });
      const fin = new Promise((res, rej) => ff.on("close", c => c === 0 ? res() : rej(new Error("ffmpeg " + c))));
      for (let f = f0; f < f1; f++) {
        const t = desde + f / fps;
        await page.evaluate(t => render(t), t);
        const buf = await page.screenshot({ type: "jpeg", quality: 93 });
        if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once("drain", r));
        hechos++;
        if (hechos % 300 === 0) {
          const s = (Date.now() - t0) / 1000;
          console.error(`  ${hechos}/${nfr} fotogramas (${(hechos / s).toFixed(1)} f/s, quedan ~${Math.round((nfr - hechos) / (hechos / s))} s)`);
        }
      }
      ff.stdin.end();
      await fin;
    })());
  }
  await Promise.all(tareas);
  const lista = path.join(tmp, "lista.txt");
  fs.writeFileSync(lista, partes.map(p => `file '${path.resolve(p)}'`).join("\n"));
  await new Promise((res, rej) => {
    const ff = spawn("ffmpeg", ["-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", A.video], { stdio: "inherit" });
    ff.on("close", c => c === 0 ? res() : rej(new Error("concat " + c)));
  });
  fs.rmSync(tmp, { recursive: true, force: true });
  console.error(`vídeo: ${A.video} (${nfr} fotogramas en ${((Date.now() - t0) / 1000).toFixed(0)} s)`);
}

main().catch(e => { console.error(e); process.exit(1); });
