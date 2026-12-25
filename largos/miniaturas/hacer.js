// node hacer.js -> noel.jpg y pinocho.jpg (1920x1080)
const { chromium } = require("playwright"), path = require("path");
(async () => { const b = await chromium.launch(); await Promise.all(["noel", "pinocho"].map(async m => {
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); p.on("pageerror", e => console.error(m, e.message));
  await p.goto("file://" + path.join(__dirname, "mini.html") + "?m=" + m); await p.evaluate(() => document.fonts.load("40px Lilita").then(() => document.fonts.ready));
  await p.screenshot({ path: path.join(__dirname, m + ".jpg"), type: "jpeg", quality: 90 }); })); await b.close(); })();
