/* Fondos (decorados). Cada uno devuelve SVG en coordenadas de mundo 1920x1080 (con margen para la cámara). */
"use strict";

defs(`
  <linearGradient id="gCieloDia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc4f0"/><stop offset="1" stop-color="#d9f0ff"/></linearGradient>
  <linearGradient id="gCieloNublado" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8f9bab"/><stop offset="1" stop-color="#c9d0d9"/></linearGradient>
  <linearGradient id="gCieloNoche" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1430"/><stop offset="1" stop-color="#2d2f5c"/></linearGradient>
  <linearGradient id="gCieloAtardecer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b2d6b"/><stop offset="0.55" stop-color="#e0748a"/><stop offset="1" stop-color="#ffc37a"/></linearGradient>
  <linearGradient id="gCieloAmanecer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6d8fd1"/><stop offset="0.6" stop-color="#f4b8a8"/><stop offset="1" stop-color="#ffe1a8"/></linearGradient>
  <linearGradient id="gSuelo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.18"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
  <radialGradient id="gLuzBombilla" cx="50%" cy="0%" r="100%"><stop offset="0" stop-color="#fff3c4" stop-opacity="0.55"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></radialGradient>
  <radialGradient id="gFoco" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff6d0" stop-opacity="0.9"/><stop offset="1" stop-color="#fff6d0" stop-opacity="0"/></radialGradient>
  <linearGradient id="gRayo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff4c8" stop-opacity="0.55"/><stop offset="1" stop-color="#fff4c8" stop-opacity="0"/></linearGradient>
  <pattern id="pPapel" width="160" height="160" patternUnits="userSpaceOnUse"><rect width="160" height="160" fill="#f1e6cf"/><circle cx="30" cy="40" r="1.4" fill="#d9c9a6"/><circle cx="120" cy="90" r="1.2" fill="#d9c9a6"/><circle cx="80" cy="140" r="1" fill="#d9c9a6"/><circle cx="140" cy="20" r="1.3" fill="#e0d2b2"/></pattern>
  <pattern id="pMadera" width="400" height="90" patternUnits="userSpaceOnUse"><rect width="400" height="90" fill="#8a5a3c"/><path d="M0,30 C80,24 160,38 400,28 M0,62 C120,70 240,56 400,66" stroke="#7a4d32" stroke-width="4" fill="none"/><rect y="86" width="400" height="4" fill="#6b4029"/></pattern>
  <pattern id="pBaldosa" width="120" height="120" patternUnits="userSpaceOnUse"><rect width="120" height="120" fill="#d8d3c7"/><rect x="0" y="0" width="60" height="60" fill="#cfc9bc"/><rect x="60" y="60" width="60" height="60" fill="#cfc9bc"/></pattern>
  <pattern id="pRayasPared" width="80" height="80" patternUnits="userSpaceOnUse"><rect width="80" height="80" fill="#4a3d66"/><rect width="40" height="80" fill="#443860"/></pattern>
`);

const F = {
  // marco común: rectángulo grande con margen
  base(color) { return S.rect(-300, -300, W + 600, H + 600, color); },
  noche(op = 0.5) { return S.rect(-300, -300, W + 600, H + 600, "#141a46", 0, "none", 0, `opacity="${op}" style="mix-blend-mode:multiply"`); },
  nube(x, y, s = 1, color = "#fff", op = 1) {
    return S.g(S.circ(0, 0, 50, color) + S.circ(55, -20, 62, color) + S.circ(120, 0, 48, color) + S.rect(-10, 0, 140, 45, color, 22), `translate(${x},${y}) scale(${s})`, `opacity="${op}"`);
  },
  ventana(x, y, w, h, cielo = "gCieloDia", extra = "") {
    let s = S.rect(x - 14, y - 14, w + 28, h + 28, "#e9e2d2", 6, TINTA, 6);
    s += S.rect(x, y, w, h, `url(#${cielo})`, 2, TINTA, 5);
    s += extra;
    s += S.rect(x + w / 2 - 5, y, 10, h, "#e9e2d2", 0, TINTA, 4) + S.rect(x, y + h / 2 - 5, w, 10, "#e9e2d2", 0, TINTA, 4);
    s += S.rect(x - 24, y + h + 8, w + 48, 18, "#d8cfbb", 4, TINTA, 5);
    return s;
  },
  suelo(y, color, extra = "") { return S.rect(-300, y, W + 600, H - y + 300, color) + S.rect(-300, y, W + 600, 6, TINTA) + S.rect(-300, y + 6, W + 600, 90, "url(#gSuelo)") + extra; },
  zocalo(y, color) { return S.rect(-300, y - 30, W + 600, 30, color) + S.rect(-300, y - 30, W + 600, 4, TINTA, 0, "none", 0, `opacity="0.4"`); },
  cuadro(x, y, w, h, interior, rot = 0, marco = "#6b4a33") {
    return S.g(S.rect(-w / 2 - 12, -h / 2 - 12, w + 24, h + 24, marco, 4, TINTA, 5) + S.rect(-w / 2, -h / 2, w, h, "#f4efe4", 2, TINTA, 3) + interior, `translate(${x},${y}) rotate(${rot})`);
  },
  estanteria(x, y, w, h, contenido = "", color = "#a8744f") {
    let s = S.rect(x, y, w, h, color, 4, TINTA, 6);
    s += S.rect(x + 12, y + 12, w - 24, h - 24, "#5e3d28", 2);
    s += contenido;
    return s;
  },
  caja(x, y, w, h, rot = 0, color = "#c9945f", texto = "", abierta = false) {
    let g = S.rect(-w / 2, -h, w, h, color, 4, TINTA, 6);
    g += S.rect(-w / 2, -h, w, h * 0.18, "#000", 2, "none", 0, `opacity="0.08"`);
    g += S.rect(-w * 0.08, -h, w * 0.16, h, "#e9d29b", 0, "none", 0, `opacity="0.7"`);
    if (abierta) g += S.path(`M${-w / 2},${-h} L${-w / 2 - 20},${-h - 40} L${-w * 0.05},${-h - 30} L0,${-h} Z`, color, TINTA, 5) + S.path(`M${w / 2},${-h} L${w / 2 + 20},${-h - 40} L${w * 0.05},${-h - 30} L0,${-h} Z`, color, TINTA, 5);
    if (texto) g += S.texto(0, -h * 0.42, texto, Math.min(30, w / (texto.length * 0.5)), "#7a3a2a", { fuente: "Rotulador", peso: 400 });
    return S.g(g, `translate(${x},${y}) rotate(${rot})`);
  },
};

// ----------------------------------------------------------------------------------- HOSPITAL (nacimiento)
definirFondo("hospital", (o) => {
  let s = F.base("#bfe0dc");
  s += S.rect(-300, -300, W + 600, 520, "#cdeae6");
  s += F.ventana(1250, 170, 420, 330, "gCieloNublado", F.nube(1300, 300, 0.9, "#7d8796") + F.nube(1480, 250, 1.1, "#6f7a8a") + F.nube(1380, 420, 0.8, "#8c96a4") +
    (o.lluvia ? Array.from({ length: 22 }, (_, i) => S.linea(1260 + (i * 47) % 400, 190 + (i * 83) % 290, 1250 + (i * 47) % 400, 220 + (i * 83) % 290, "#9fb3c9", 3)).join("") : ""));
  s += F.zocalo(820, "#9ccbc4");
  s += F.suelo(820, "url(#pBaldosa)");
  // lámpara quirúrgica
  s += S.rect(930, -300, 16, 380, "#9aa3ad", 0, TINTA, 4);
  s += S.path("M780,140 C800,60 1080,60 1100,140 Z", "#e3e8ee", TINTA, 7) + S.elip(940, 140, 160, 26, "#fff9da", TINTA, 6);
  s += S.path("M780,150 L640,820 L1240,820 L1100,150 Z", "url(#gRayo)");
  // monitor
  s += S.rect(220, 330, 230, 170, "#3d4752", 14, TINTA, 6) + S.rect(240, 350, 190, 120, "#0e2b22", 6);
  s += S.path("M250,410 L300,410 L315,370 L335,450 L350,410 L420,410", "none", "#4be08a", 5);
  s += S.rect(318, 500, 16, 320, "#9aa3ad", 0, TINTA, 4) + S.rect(250, 800, 150, 20, "#7b858f", 8, TINTA, 4);
  // cortina
  s += S.path("M1720,60 C1700,300 1760,560 1720,820 L1900,820 L1900,60 Z", "#8fb7d9", TINTA, 6) + S.path("M1760,80 C1750,300 1790,560 1770,800 M1820,80 C1810,300 1850,560 1830,800", "none", "#7aa3c6", 5);
  return s;
});

// ----------------------------------------------------------------------------------- CUARTO DE EDGAR
definirFondo("cuarto", (o) => {
  const nino = o.edad === "nino";
  let s = F.base("url(#pRayasPared)");
  s += F.ventana(1260, 160, 360, 300, o.noche ? "gCieloNoche" : "gCieloNublado",
    (o.noche ? S.circ(1540, 230, 34, "#f4f1d0") : F.nube(1300, 300, 0.8, "#7d8796") + F.nube(1450, 250, 1, "#6f7a8a")) +
    Array.from({ length: 18 }, (_, i) => S.linea(1270 + (i * 53) % 340, 180 + (i * 71) % 260, 1262 + (i * 53) % 340, 206 + (i * 71) % 260, "#9fb3c9", 3)).join(""));
  // pósteres
  s += F.cuadro(420, 300, 220, 290, S.rect(-110, -145, 220, 290, "#16141c") + S.circ(0, -40, 60, "#3a3546") + S.texto(0, 70, "LOS LUNES", 30, "#c9c3d9", { fuente: "Rotulador", peso: 400 }) + S.texto(0, 110, "TRISTES", 34, "#9b2c44", { fuente: "Rotulador", peso: 400 }), -3, "#111");
  s += F.cuadro(780, 250, 170, 120, S.rect(-85, -60, 170, 120, "#2b2838") + S.path("M-60,30 L-20,-30 L10,10 L30,-10 L60,30 Z", "#5c5670") + S.circ(40, -30, 12, "#c9c3d9"), 4, "#111");
  if (nino) s += F.cuadro(780, 470, 150, 110, S.rect(-75, -55, 150, 110, "#fff") + S.path("M-40,20 C-50,-20 -10,-30 0,-10 C10,-40 50,-20 40,20 Z", "#2a2a2a"), -6, "#c9a");
  s += F.zocalo(830, "#2c2440");
  s += F.suelo(830, "#3b3247");
  // alfombra
  s += S.elip(900, 940, 420, 70, "#5a2a3e", TINTA, 6) + S.elip(900, 940, 330, 50, "none", "#7d3a55", 6);
  // cama
  s += S.rect(80, 600, 560, 250, "#2a2433", 16, TINTA, 7) + S.rect(60, 520, 50, 340, "#1c1824", 10, TINTA, 6);
  s += S.path("M110,640 C200,600 520,610 640,650 L640,760 L110,760 Z", "#4a2f4f", TINTA, 6) + S.rect(130, 590, 150, 70, "#d9d1e3", 26, TINTA, 6);
  // escritorio con tocadiscos
  s += S.rect(1300, 640, 420, 28, "#3a2c2a", 6, TINTA, 6) + S.rect(1320, 668, 26, 170, "#2c2120", 4, TINTA, 5) + S.rect(1674, 668, 26, 170, "#2c2120", 4, TINTA, 5);
  s += S.rect(1380, 580, 200, 62, "#5a4636", 8, TINTA, 5) + S.elip(1470, 590, 70, 14, "#111", TINTA, 4) + S.circ(1470, 588, 8, "#9b2c44");
  // lucecitas
  for (let i = 0; i < 14; i++) s += S.circ(60 + i * 130, 80 + Math.sin(i) * 18, 11, i % 2 ? "#6b5a8a" : "#9b2c44", TINTA, 3);
  s += S.path("M40,70 " + Array.from({ length: 15 }, (_, i) => `L${60 + i * 130},${80 + Math.sin(i) * 18}`).join(" "), "none", TINTA, 3);
  if (o.noche) s += F.noche(0.45);
  return s;
});

// ----------------------------------------------------------------------------------- CLASE
definirFondo("clase", (o) => {
  let s = F.base("#f0d9a8");
  s += S.rect(-300, -300, W + 600, 480, "#f4e2b9");
  s += S.rect(360, 140, 1000, 420, "#355e4a", 10, "#6b4a33", 18) + S.rect(360, 140, 1000, 420, "none", 10, TINTA, 4);
  s += S.g(S.texto(860, 250, "MI FAMILIA", 70, "#f4f1e6", { fuente: "Mano", peso: 400 }) + S.path("M640,280 L1080,280", "none", "#f4f1e6", 4, `opacity="0.7"`), "", `class="rotulo"`);
  s += S.path("M480,420 C520,360 600,360 640,420 M760,460 l60,-80 l60,80 z", "none", "#f4f1e6", 5, `opacity="0.5"`);
  s += S.rect(380, 560, 960, 20, "#8a5a3c", 4, TINTA, 4);
  // dibujos colgados
  const dib = [["#ffd23f", "sol"], ["#ff7aa0", "casa"], ["#7ed6ff", "flor"]];
  dib.forEach(([c, tipo], i) => {
    const x = 1480 + i * 140, y = 200 + (i % 2) * 30;
    let g = S.rect(-55, -70, 110, 140, "#fff", 2, TINTA, 4);
    if (tipo === "sol") g += S.circ(0, -10, 26, c, TINTA, 3) + Array.from({ length: 8 }, (_, k) => S.linea(Math.cos(k * 0.8) * 34, -10 + Math.sin(k * 0.8) * 34, Math.cos(k * 0.8) * 46, -10 + Math.sin(k * 0.8) * 46, c, 4)).join("");
    if (tipo === "casa") g += S.rect(-30, -10, 60, 50, c, 2, TINTA, 3) + S.path("M-38,-10 L0,-46 L38,-10 Z", "#c23b3b", TINTA, 3);
    if (tipo === "flor") g += S.linea(0, 40, 0, -10, "#3a9a4a", 5) + S.circ(0, -20, 20, c, TINTA, 3) + S.circ(0, -20, 8, "#ffd23f");
    s += S.g(g, `translate(${x},${y}) rotate(${(i - 1) * 6})`) + S.circ(x, y - 70, 6, "#c23b3b");
  });
  s += F.ventana(40, 160, 250, 330, "gCieloDia", F.nube(60, 260, 0.6) + S.circ(240, 210, 30, "#ffe27a"));
  s += F.zocalo(820, "#b88a5a");
  s += F.suelo(820, "url(#pMadera)");
  return s;
});

// ----------------------------------------------------------------------------------- CUMPLEAÑOS
definirFondo("cumple", (o) => {
  let s = F.base("#f6cfd8");
  s += S.rect(-300, -300, W + 600, 1200, "#f9dbe2");
  for (let x = -200; x < 2200; x += 120) s += S.rect(x, -300, 60, 1120, "#f4c6d1", 0, "none", 0, `opacity="0.6"`);
  // guirnalda
  let band = "";
  for (let i = 0; i < 12; i++) band += S.path(`M${120 + i * 145},${120 + Math.sin(i * 0.6) * 10} l72,0 l-36,70 z`, ["#ff5a7a", "#ffd23f", "#4fc3f7", "#7ed957"][i % 4], TINTA, 4);
  s += S.path("M100,120 Q960,190 1840,120", "none", TINTA, 4) + band;
  s += S.g(S.texto(960, 330, "¡FELIZ CUMPLE!", 96, "#ff5a7a", { fuente: "Lilita", peso: 400, borde: "#fff", bordeAncho: 16 }), "", `class="rotulo"`);
  // globos
  const globos = [[200, 420, "#ff5a7a"], [300, 380, "#ffd23f"], [1640, 400, "#4fc3f7"], [1740, 450, "#7ed957"], [1550, 470, "#b98cff"]];
  for (const [x, y, c] of globos) s += S.path(`M${x},${y + 52} q-10,80 10,160 q-10,60 0,130`, "none", "#666", 3) + S.elip(x, y, 46, 56, c, TINTA, 6) + S.elip(x - 14, y - 20, 10, 16, "#fff", "none", 0, `opacity="0.5"`);
  s += F.zocalo(820, "#e7a8b8");
  s += F.suelo(820, "url(#pMadera)");
  return s;
});

// ----------------------------------------------------------------------------------- COCINA / CASA
definirFondo("cocina", (o) => {
  let s = F.base("#e8d6b0");
  for (let x = -300; x < 2200; x += 70) s += S.rect(x, -300, 35, 1200, "#e1cca2", 0, "none", 0, `opacity="0.6"`);
  s += F.ventana(760, 170, 380, 280, o.noche ? "gCieloNoche" : o.atardecer ? "gCieloAtardecer" : "gCieloDia", o.noche ? S.circ(1060, 230, 30, "#f4f1d0") : F.nube(790, 270, 0.7));
  // armario alto
  s += S.rect(120, 120, 420, 320, "#9b6b4a", 8, TINTA, 6) + S.rect(140, 140, 180, 280, "#a97a57", 6, TINTA, 4) + S.rect(340, 140, 180, 280, "#a97a57", 6, TINTA, 4) +
    S.circ(305, 290, 9, "#e8c14a", TINTA, 3) + S.circ(355, 290, 9, "#e8c14a", TINTA, 3);
  // encimera
  s += S.rect(1300, 560, 700, 270, "#9b6b4a", 6, TINTA, 6) + S.rect(1280, 540, 740, 30, "#d8d2c4", 6, TINTA, 6);
  s += S.rect(1380, 600, 200, 200, "#a97a57", 6, TINTA, 4) + S.rect(1600, 600, 200, 200, "#a97a57", 6, TINTA, 4);
  s += S.rect(1440, 440, 120, 100, "#c9c3b8", 10, TINTA, 5) + S.rect(1460, 460, 80, 60, "#2b2b2b", 4);
  // reloj de pared
  s += S.circ(960, 70, 50, "#fff", TINTA, 6) + S.linea(960, 70, 960, 40, TINTA, 5) + S.linea(960, 70, 984, 80, TINTA, 5);
  s += F.zocalo(830, "#b8955f");
  s += F.suelo(830, "url(#pBaldosa)");
  if (o.noche) s += F.noche(0.38);
  return s;
});

// ----------------------------------------------------------------------------------- STARR PARK (exterior)
function noria(cx, cy, r, t, color = "#ff5a7a") {
  let s = S.circ(cx, cy, r, "none", "#e8e1f2", 14) + S.circ(cx, cy, r, "none", TINTA, 4);
  for (let k = 0; k < 12; k++) {
    const a = k * Math.PI / 6 + t * 0.15;
    s += S.linea(cx, cy, cx + Math.cos(a) * r, cy + Math.sin(a) * r, "#e8e1f2", 6);
  }
  for (let k = 0; k < 12; k++) {
    const a = k * Math.PI / 6 + t * 0.15;
    const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r;
    s += S.rect(x - 20, y, 40, 34, ["#ff5a7a", "#ffd23f", "#4fc3f7", "#7ed957"][k % 4], 8, TINTA, 4);
  }
  s += S.circ(cx, cy, 24, color, TINTA, 5);
  s += S.path(`M${cx},${cy} L${cx - r * 0.6},${cy + r + 120} M${cx},${cy} L${cx + r * 0.6},${cy + r + 120}`, "none", "#cfc6e0", 14);
  return s;
}
definirFondo("parque", (o) => {
  const cielo = o.noche ? "gCieloNoche" : o.atardecer ? "gCieloAtardecer" : o.amanecer ? "gCieloAmanecer" : "gCieloDia";
  let s = S.rect(-300, -300, W + 600, 1200, `url(#${cielo})`);
  if (!o.noche) s += F.nube(200, 160, 1.1, "#fff", 0.9) + F.nube(900, 110, 0.8, "#fff", 0.8) + F.nube(1500, 190, 1.2, "#fff", 0.9);
  else for (let i = 0; i < 40; i++) s += S.circ((i * 197) % 1920, (i * 131) % 420, 2 + (i % 3), "#fff", "none", 0, `opacity="${0.4 + (i % 4) * 0.15}"`);
  // montaña rusa
  s += S.path("M-100,640 C100,300 260,300 380,520 C460,660 560,260 700,300 C800,330 820,560 900,640", "none", "#e85a4f", 14) + S.path("M-100,640 C100,300 260,300 380,520 C460,660 560,260 700,300 C800,330 820,560 900,640", "none", TINTA, 4);
  for (let x = 0; x < 900; x += 70) s += S.linea(x, 640, x, 420 + Math.sin(x / 90) * 80, "#d7cbe4", 8);
  s += noria(1520, 330, 210, 0);
  // carpa
  s += S.path("M980,650 L1110,430 L1240,650 Z", "#ffd23f", TINTA, 6) + S.path("M1110,430 L1060,650 M1110,430 L1160,650", "none", "#ff5a7a", 16) + S.path("M1110,430 L1110,390", "none", TINTA, 5) + S.path("M1110,392 l30,10 l-30,10z", "#ff5a7a", TINTA, 3);
  // suelo / camino
  s += S.rect(-300, 640, W + 600, 600, "#7fc37a") + S.rect(-300, 640, W + 600, 6, TINTA);
  s += S.path("M600,1080 C760,800 860,700 900,640 L1020,640 C1060,700 1160,800 1320,1080 Z", "#e8d7b0", TINTA, 5);
  // arco de entrada
  s += S.rect(560, 360, 40, 300, "#8f63d1", 6, TINTA, 6) + S.rect(1320, 360, 40, 300, "#8f63d1", 6, TINTA, 6);
  s += S.path("M540,380 C700,250 1220,250 1380,380 L1380,430 C1220,300 700,300 540,430 Z", "#b07cff", TINTA, 6);
  s += S.g(S.texto(960, 360, "STARR PARK", 74, "#ffd23f", { fuente: "Lilita", peso: 400, borde: TINTA, bordeAncho: 12 }), "", `class="rotulo"`);
  s += estrella(620, 330, 34, "#ffd23f", TINTA, 5) + estrella(1300, 330, 34, "#ffd23f", TINTA, 5);
  if (o.noche) s += F.noche(0.25);
  return s;
});

// Fachada de la tienda de regalos con el cartel de "Se busca personal"
definirFondo("fachada", (o) => {
  let s = S.rect(-300, -300, W + 600, 1200, "url(#gCieloDia)") + F.nube(300, 150, 1) + F.nube(1500, 120, 0.9);
  s += noria(1700, 280, 170, 0) + S.rect(-300, 720, W + 600, 600, "#7fc37a");
  s += S.rect(300, 200, 1320, 620, "#f3e3c3", 10, TINTA, 7);
  for (let x = 300; x < 1620; x += 110) s += S.rect(x, 200, 55, 620, "#ecd7b0", 0, "none", 0, `opacity="0.7"`);
  s += S.path("M260,240 L1660,240 L1600,140 L320,140 Z", "#ff5a7a", TINTA, 7);
  for (let x = 320; x < 1600; x += 80) s += S.path(`M${x},240 q40,50 80,0`, x % 160 ? "#fff" : "#ff5a7a", TINTA, 5);
  s += S.g(S.rect(560, 64, 800, 120, "#8f63d1", 16, TINTA, 7) + S.texto(960, 152, "TIENDA DE REGALOS", 70, "#ffd23f", { fuente: "Lilita", peso: 400, borde: TINTA, bordeAncho: 10 }), "", `class="rotulo"`);
  // escaparate
  s += S.rect(380, 380, 560, 340, "#bfe6ff", 6, TINTA, 7);
  s += peluche(500, 660, 1, "#ffb3c7") + peluche(640, 660, 1, "#b3e5ff") + peluche(780, 660, 1, "#c8f7a6") + estrella(640, 480, 50, "#ffd23f");
  s += S.path("M400,400 L480,400 L400,480 Z M820,700 L920,600 L920,700 Z", "#fff", "none", 0, `opacity="0.5"`);
  // puerta
  s += S.rect(1080, 360, 300, 460, "#8a5a3c", 8, TINTA, 7) + S.rect(1110, 390, 240, 260, "#bfe6ff", 4, TINTA, 5) + S.circ(1340, 620, 12, "#e8c14a", TINTA, 4);
  s += S.rect(300, 812, 1320, 14, TINTA);
  return s;
});

// ----------------------------------------------------------------------------------- TIENDA DE REGALOS (interior)
function estantePeluches(x, y, w, filas = 3, semilla = 0, caidos = 0) {
  const colores = ["#ffb3c7", "#b3e5ff", "#c8f7a6", "#ffe08a", "#d9b8ff", "#ffc49b"];
  let s = F.estanteria(x, y, w, filas * 150 + 30, "", "#b07a52");
  for (let f = 0; f < filas; f++) {
    const yy = y + 160 + f * 150;
    s += S.rect(x + 12, yy, w - 24, 14, "#8a5a3c", 2, TINTA, 4);
    for (let k = 0; k < Math.floor((w - 40) / 90); k++) {
      const n = semilla + f * 7 + k;
      if (caidos && U.azar(n) < caidos) continue;
      const tipo = n % 3;
      const cx = x + 64 + k * 90;
      if (tipo === 0) s += peluche(cx, yy - 6, 0.85, colores[n % colores.length]);
      else if (tipo === 1) s += estrella(cx, yy - 42, 34, colores[(n + 2) % colores.length], TINTA, 5, (n % 5) * 8);
      else s += S.rect(cx - 30, yy - 80, 60, 80, colores[(n + 4) % colores.length], 6, TINTA, 5) + estrella(cx, yy - 42, 16, "#fff", TINTA, 3);
    }
  }
  return s;
}
function cajaRegistradora(x, y, s = 1, abierta = false) {
  let g = S.rect(-110, -40, 220, 90, "#c7cbd6", 10, TINTA, 6);
  g += S.path("M-90,-40 L-70,-150 L70,-150 L90,-40 Z", "#9aa1b2", TINTA, 6);
  g += S.rect(-60, -200, 120, 54, "#2b3340", 8, TINTA, 5) + S.texto(0, -162, "$0.00", 28, "#6bf09a", { fuente: "Fredoka", peso: 600 });
  for (let r = 0; r < 3; r++) for (let k = 0; k < 4; k++) g += S.rect(-62 + k * 32, -132 + r * 28, 26, 20, "#eef0f5", 4, TINTA, 3);
  g += abierta ? S.rect(-100, 40, 200, 50, "#9aa1b2", 6, TINTA, 5) + billetes(-40, 60, 0.6) + moneda(40, 60, 14) : "";
  return S.g(g, `translate(${x},${y}) scale(${s})`);
}
definirFondo("tienda", (o) => {
  let s = F.base("#f6e7c6");
  for (let x = -300; x < 2200; x += 120) s += S.rect(x, -300, 60, 1200, "#f2dfb8", 0, "none", 0, `opacity="0.8"`);
  // banderines
  let band = "";
  for (let i = 0; i < 13; i++) band += S.path(`M${40 + i * 150},70 l70,0 l-35,60 z`, ["#ff5a7a", "#ffd23f", "#4fc3f7", "#b07cff"][i % 4], TINTA, 4);
  s += S.path("M20,70 L1900,70", "none", TINTA, 4) + band;
  // cartel
  s += S.g(S.rect(640, 120, 640, 110, "#8f63d1", 14, TINTA, 7) + S.texto(960, 198, "STARR PARK · REGALOS", 56, "#ffd23f", { fuente: "Lilita", peso: 400, borde: TINTA, bordeAncho: 10 }), "", `class="rotulo"`);
  // ventana al parque
  s += F.ventana(1440, 160, 380, 300, o.noche ? "gCieloNoche" : "gCieloDia", o.noche ? S.circ(1760, 220, 26, "#f4f1d0") : noria(1640, 330, 110, 0));
  // estanterías
  const caidos = o.destrozada ? 0.55 : 0;
  s += estantePeluches(40, 260, 520, 3, 1, caidos);
  s += estantePeluches(1360, 500, 520, 2, 9, caidos);
  if (o.escaparateRoto) s += S.path("M1440,160 L1560,300 L1500,330 L1640,460 M1560,300 L1700,240 M1500,330 L1450,420", "none", "#fff", 5);
  // pósteres de brawlers (siluetas genéricas con estrellas)
  s += S.g(F.cuadro(700, 420, 150, 200, S.rect(-75, -100, 150, 200, "#4fc3f7") + estrella(0, -10, 50, "#ffd23f") + S.texto(0, 80, "¡OFERTA!", 26, "#fff", { fuente: "Lilita", peso: 400, borde: TINTA, bordeAncho: 6 }), -4, "#ff5a7a"), "", `class="rotulo"`);
  s += F.zocalo(830, "#d8b98a");
  s += F.suelo(830, "url(#pBaldosa)");
  if (o.destrozada) {
    s += F.caja(260, 1000, 160, 120, -12, "#c9945f", "", true) + F.caja(1540, 1010, 190, 130, 8) + F.caja(1700, 1020, 130, 90, -20);
    s += peluche(700, 1000, 0.9, "#b3e5ff", 70) + peluche(1180, 990, 0.8, "#ffe08a", -110) + estrella(1000, 1030, 30, "#ffb3c7", TINTA, 5, 20) + estrella(420, 900, 26, "#c8f7a6", TINTA, 5, 50);
  }
  if (o.noche) s += F.noche(o.alarma ? 0.55 : 0.5);
  return s;
});

// Mostrador (se pinta aparte para poder poner personajes detrás)
function mostrador(x, y, w = 760, registradora = true, abierta = false) {
  let s = "";
  if (registradora) s += cajaRegistradora(x + w * 0.7, y, 0.9, abierta);
  s += S.rect(x, y, w, 280, "#b07a52", 10, TINTA, 7) + S.rect(x - 20, y - 26, w + 40, 34, "#d8b98a", 8, TINTA, 6);
  s += S.rect(x + 30, y + 40, w - 60, 200, "#9b6b4a", 6, TINTA, 4);
  s += estrella(x + w / 2, y + 140, 60, "#ffd23f", TINTA, 6);
  return s;
}

// ----------------------------------------------------------------------------------- ALMACÉN
definirFondo("almacen", (o) => {
  let s = F.base("#5b5062");
  for (let x = -300; x < 2200; x += 160) s += S.rect(x, -300, 6, 1200, "#4c4253");
  s += S.rect(-300, -300, W + 600, 380, "#4c4253");
  // bombilla
  s += S.linea(960, -300, 960, 90, "#222", 4) + S.circ(960, 110, 26, "#fff2b0", TINTA, 5);
  s += S.path("M940,120 L420,1080 L1500,1080 L980,120 Z", "url(#gRayo)");
  // estanterías metálicas con cajas
  const est = (x) => {
    let g = S.rect(x, 140, 16, 700, "#8a8f9a", 2, TINTA, 4) + S.rect(x + 404, 140, 16, 700, "#8a8f9a", 2, TINTA, 4);
    for (let k = 0; k < 4; k++) {
      const yy = 300 + k * 170;
      g += S.rect(x, yy, 420, 14, "#a3a8b3", 2, TINTA, 4);
      g += F.caja(x + 90, yy, 130 - k * 6, 110 - (k % 2) * 20, 0, ["#c9945f", "#b98552", "#d1a06a"][k % 3]);
      g += F.caja(x + 270, yy, 150, 130 - (k % 3) * 20, 0, ["#b98552", "#d1a06a", "#c9945f"][k % 3]);
    }
    return g;
  };
  s += est(40) + est(1460);
  s += F.zocalo(860, "#3f3646");
  s += F.suelo(860, "#6e6574");
  // polvo flotando
  for (let i = 0; i < 30; i++) s += S.circ(700 + (i * 97) % 520, 260 + (i * 61) % 600, 2 + (i % 3), "#fff6d0", "none", 0, `opacity="0.5"`);
  return s;
});

// ----------------------------------------------------------------------------------- CALLE (de noche, volver a casa)
definirFondo("calle", (o) => {
  // o.desp: desplazamiento horizontal (px) para travelling con parallax; cada capa se mueve a su ritmo
  const desp = o.desp || 0;
  const cielo = o.noche ? "gCieloNoche" : o.amanecer ? "gCieloAmanecer" : "gCieloAtardecer";
  let s = S.rect(-300, -300, W + 600, 1200, `url(#${cielo})`);
  if (o.noche) {
    const d0 = desp * 0.04;
    for (let i = 0; i < 40; i++) s += S.circ(U.mod((i * 197) - d0, 1920), (i * 131) % 400, 2 + (i % 3), "#fff", "none", 0, `opacity="0.6"`);
  }
  // capa lejana: siluetas de edificios (parallax 0.35)
  if (o.desp !== undefined) {
    const d1 = desp * 0.35, per = 1500;
    const col = o.noche ? "#2a2540" : "#b58aa6";
    for (let k = Math.floor((d1 - 400) / per); k <= Math.floor((d1 + W + 400) / per); k++) {
      const bx = k * per - d1;
      [[0, 260, 180], [200, 200, 140], [360, 300, 220], [600, 230, 160], [780, 330, 200], [1000, 210, 170], [1190, 280, 240]].forEach(([x, h, w], j) => {
        s += S.rect(bx + x, 820 - h - 200, w, h + 200, col, 0, "none", 0, `opacity="0.85"`);
        if (o.noche) for (let v = 0; v < 3; v++) if ((j + v + k) % 2) s += S.rect(bx + x + 30 + v * 40, 820 - h - 160 + v * 60, 18, 24, "#ffe08a", 2, "none", 0, `opacity="0.6"`);
      });
    }
  }
  const casas = [[60, 360, 420, "#c9a7d9"], [540, 300, 380, "#9fc3d9"], [980, 380, 360, "#d9b59f"], [1400, 320, 460, "#a7d9b5"]];
  const per = 1920;
  for (let k = Math.floor((desp - 200) / per); k <= Math.floor((desp + W + 200) / per); k++) {
    const ox = k * per - desp;
    casas.forEach(([x0, y, w, c], j) => {
      const x = x0 + ox;
      if (x > W + 300 || x + w < -300) return;
      const cc = k === 0 ? c : casas[U.mod(j + k, 4)][3];
      s += S.rect(x, y, w, 820 - y, cc, 4, TINTA, 6) + S.path(`M${x - 30},${y} L${x + w / 2},${y - 140} L${x + w + 30},${y} Z`, "#7a4a5a", TINTA, 6);
      s += S.rect(x + 50, y + 80, 90, 90, o.noche ? "#ffe08a" : "#bfe6ff", 4, TINTA, 5) + S.rect(x + w - 140, y + 80, 90, 90, o.noche ? "#ffe08a" : "#bfe6ff", 4, TINTA, 5);
      s += S.rect(x + w / 2 - 50, 820 - 170, 100, 170, "#6b4a33", 4, TINTA, 5);
    });
    // farola
    const fx = 920 + ox;
    s += S.rect(fx, 300, 14, 520, "#2b2b33", 4, TINTA, 4) + S.path(`M${fx - 30},300 L${fx + 44},300 L${fx + 30},260 L${fx - 16},260 Z`, "#3a3a44", TINTA, 4);
    if (o.noche) s += S.path(`M${fx - 20},300 L${fx - 160},820 L${fx + 180},820 L${fx + 34},300 Z`, "url(#gRayo)");
  }
  s += S.rect(-300, 820, W + 600, 400, "#5d5a66") + S.rect(-300, 820, W + 600, 6, TINTA) + S.rect(-300, 820, W + 600, 50, "#8a8792");
  for (let x = -440 - U.mod(desp, 220); x < 2100; x += 220) s += S.rect(x, 960, 120, 14, "#e8e4ee", 4);
  if (o.noche) s += F.noche(0.3);
  return s;
});

// ----------------------------------------------------------------------------------- FONDOS PLANOS PARA GRÁFICOS
definirFondo("mesa", (o) => S.rect(-300, -300, W + 600, H + 600, "url(#pMadera)") + S.rect(-300, -300, W + 600, H + 600, "url(#vinetaFuerte)"));
definirFondo("papel", (o) => S.rect(-300, -300, W + 600, H + 600, "url(#pPapel)"));
definirFondo("oscuro", (o) => S.rect(-300, -300, W + 600, H + 600, o.color || "#14111c") + S.circ(960, 540, 700, "url(#gFoco)", "none", 0, `opacity="${o.foco === undefined ? 0.12 : o.foco}"`));
definirFondo("liso", (o) => S.rect(-300, -300, W + 600, H + 600, o.color || "#f4ecd8"));
defs(`<radialGradient id="vinetaFuerte" cx="50%" cy="50%" r="70%"><stop offset="40%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity="0.55"/></radialGradient>`);
