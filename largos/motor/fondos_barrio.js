/* Fondos y objetos de Puerto Ciprés (historia original). Mismo sistema que fondos.js. */
"use strict";

defs(`
  <linearGradient id="gCieloLS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f29e5c"/><stop offset="0.6" stop-color="#ffcf8a"/><stop offset="1" stop-color="#ffe7b8"/></linearGradient>
  <linearGradient id="gCieloLluvia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5262"/><stop offset="1" stop-color="#8c94a2"/></linearGradient>
  <linearGradient id="gCieloNocheLS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c0f24"/><stop offset="0.7" stop-color="#2a2550"/><stop offset="1" stop-color="#4a3360"/></linearGradient>
  <linearGradient id="gAtardecerLS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b2c6b"/><stop offset="0.5" stop-color="#e86a5a"/><stop offset="1" stop-color="#ffc26a"/></linearGradient>
  <linearGradient id="gAsfalto" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4650"/><stop offset="1" stop-color="#33303a"/></linearGradient>
  <linearGradient id="gHumo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a8f84" stop-opacity="0"/><stop offset="1" stop-color="#7a7068" stop-opacity="0.85"/></linearGradient>
  <radialGradient id="gSirenaR" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff2a3a" stop-opacity="0.7"/><stop offset="1" stop-color="#ff2a3a" stop-opacity="0"/></radialGradient>
  <radialGradient id="gSirenaA" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2a6aff" stop-opacity="0.7"/><stop offset="1" stop-color="#2a6aff" stop-opacity="0"/></radialGradient>
  <radialGradient id="gFarola" cx="50%" cy="0%" r="100%"><stop offset="0" stop-color="#ffd98a" stop-opacity="0.55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
  <pattern id="pMoqueta" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#5a2f3a"/><circle cx="15" cy="15" r="3" fill="#6b3a46"/><circle cx="45" cy="45" r="3" fill="#6b3a46"/></pattern>
  <pattern id="pMarmol" width="240" height="240" patternUnits="userSpaceOnUse"><rect width="240" height="240" fill="#e8e2d6"/><rect width="120" height="120" fill="#ddd5c6"/><rect x="120" y="120" width="120" height="120" fill="#ddd5c6"/><path d="M0,60 C60,40 100,90 240,50" stroke="#cfc6b4" stroke-width="3" fill="none"/></pattern>
  <pattern id="pLadrillo" width="120" height="60" patternUnits="userSpaceOnUse"><rect width="120" height="60" fill="#b8664a"/><rect x="2" y="2" width="56" height="26" fill="#c47355"/><rect x="62" y="2" width="56" height="26" fill="#bd6b4e"/><rect x="-28" y="32" width="56" height="26" fill="#bd6b4e"/><rect x="32" y="32" width="56" height="26" fill="#c47355"/><rect x="92" y="32" width="56" height="26" fill="#c47355"/></pattern>
`);

// ----------------------------------------------------------------------------------- piezas
function palmera(x, y, h = 520, t = 0, s = 1) {
  let g = "";
  const curva = 40;
  g += S.path(`M-14,0 C-10,${-h * 0.4} ${curva - 8},${-h * 0.75} ${curva - 6},${-h} L${curva + 8},${-h} C${curva + 6},${-h * 0.75} 12,${-h * 0.4} 16,0 Z`, "#8a6a4a", TINTA, 5);
  for (let i = 1; i < 9; i++) g += S.path(`M${U.f(-12 + i * curva / 9)},${U.f(-h * i / 9)} l${U.f(24)},-6`, "none", "#6e5236", 3);
  const cx = curva, cy = -h;
  for (let i = 0; i < 7; i++) {
    const a = -170 + i * 50 + Math.sin(t * 1.3 + i) * 4;
    const r = U.rad(a), L = 170;
    const ex = cx + Math.cos(r) * L, ey = cy + Math.sin(r) * L * 0.6 + 50;
    const mx = cx + Math.cos(r) * L * 0.5, my = cy + Math.sin(r) * L * 0.4 - 30;
    g += S.path(`M${cx},${cy} Q${U.f(mx)},${U.f(my - 20)} ${U.f(ex)},${U.f(ey)} Q${U.f(mx)},${U.f(my + 16)} ${cx},${cy + 8} Z`, i % 2 ? "#2f7d3a" : "#3c9447", TINTA, 4);
  }
  g += S.circ(cx - 8, cy + 10, 10, "#5a3a24", TINTA, 3) + S.circ(cx + 10, cy + 12, 10, "#5a3a24", TINTA, 3);
  return S.g(g, `translate(${x},${y}) scale(${s})`);
}
function casaBarrio(x, y, w, color, o = {}) {
  const h = o.h || 300;
  let s = S.rect(x, y - h, w, h, color, 4, TINTA, 6);
  s += S.path(`M${x - 30},${y - h + 6} L${x + w / 2},${y - h - 130} L${x + w + 30},${y - h + 6} Z`, o.techo || "#6b4a3a", TINTA, 6);
  s += S.path(`M${x - 30},${y - h + 6} L${x + w + 30},${y - h + 6}`, "none", TINTA, 6);
  // porche
  s += S.rect(x + w * 0.1, y - h * 0.5, w * 0.8, 16, "#e9e2d2", 3, TINTA, 4);
  for (let k = 0; k < 4; k++) s += S.rect(x + w * 0.12 + k * w * 0.24, y - h * 0.5, 12, h * 0.5, "#e9e2d2", 2, TINTA, 3);
  // puerta y ventanas
  const luz = o.luz ? "#ffd98a" : "#9fc6dc";
  s += S.rect(x + w * 0.42, y - 170, w * 0.16, 170, "#5a3a2a", 4, TINTA, 5);
  s += S.rect(x + w * 0.12, y - h + 50, w * 0.22, 90, luz, 3, TINTA, 5) + S.rect(x + w * 0.66, y - h + 50, w * 0.22, 90, luz, 3, TINTA, 5);
  s += S.rect(x + w * 0.12, y - 150, w * 0.2, 80, luz, 3, TINTA, 5) + S.rect(x + w * 0.68, y - 150, w * 0.2, 80, luz, 3, TINTA, 5);
  if (o.luz) s += S.rect(x + w * 0.12 - 30, y - h + 20, w * 0.22 + 60, 150, "url(#gFoco)", 0, "none", 0, `opacity="0.35"`);
  s += S.rect(x - 10, y - 8, w + 20, 8, "#d9d2c0", 0, TINTA, 3);
  if (o.verja) for (let k = 0; k < w / 30; k++) s += S.rect(x - 40 + k * 30, y - 70, 8, 70, "#f2efe6", 2, TINTA, 2);
  return s;
}
function farolaCalle(x, y, h = 560) {
  return S.rect(x - 8, y - h, 16, h, "#3a3a44", 4, TINTA, 4) + S.path(`M${x},${y - h} q60,-30 110,0`, "none", "#3a3a44", 12) + S.path(`M${x},${y - h} q60,-30 110,0`, "none", TINTA, 3) +
    S.rect(x + 92, y - h - 4, 40, 18, "#ffe08a", 6, TINTA, 4);
}
function aro(x, y) { // canasta de baloncesto
  return S.rect(x - 8, y - 420, 16, 420, "#7a7a84", 3, TINTA, 4) + S.rect(x - 80, y - 520, 160, 110, "#f4f4f4", 6, TINTA, 5) + S.rect(x - 30, y - 490, 60, 44, "none", 2, "#d9433b", 5) +
    S.elip(x, y - 420, 40, 9, "none", "#e8773a", 6) + S.path(`M${x - 36},${y - 418} l12,40 h48 l12,-40`, "none", "#f4f4f4", 3);
}
function cielo(o) {
  if (o.hora === "noche") return F.base("url(#gCieloNocheLS)") + [[200, 120], [600, 80], [1100, 140], [1500, 70], [1800, 160], [900, 60]].map(([a, b]) => S.circ(a, b, 3, "#fff", "none", 0, `opacity="0.7"`)).join("");
  if (o.hora === "atardecer") return F.base("url(#gAtardecerLS)") + S.circ(1500, 560, 120, "#ffdd8a", "none", 0, `opacity="0.85"`);
  if (o.hora === "lluvia") return F.base("url(#gCieloLluvia)");
  return F.base("url(#gCieloLS)") + S.circ(1580, 200, 80, "#fff3c4", "none", 0, `opacity="0.8"`);
}
function lluvia(t, op = 0.55, n = 90) {
  let s = "";
  for (let i = 0; i < n; i++) {
    const x = U.azar(i * 1.7) * (W + 600) - 300, v = 1400 + U.azar(i * 3.1) * 600;
    const y = ((U.azar(i * 5.3) * (H + 400) + t * v) % (H + 400)) - 300;
    s += S.linea(x, y, x - 14, y + 50, "#cfd9ea", 3, `opacity="${op}"`);
  }
  return s;
}
// coches (de lado, mirando a la derecha). tipo: 'sedan' | 'poli' | 'lowrider'
function coche(x, y, color = "#2f9e4f", o = {}) {
  const s = o.s || 1, flip = o.flip ? -1 : 1;
  let g = "";
  g += S.path("M-250,-40 L-240,-110 L-120,-118 L-70,-190 L110,-190 L170,-118 L250,-104 L262,-40 Z", color, TINTA, 6);
  g += S.path("M-58,-176 L-110,-120 L-6,-120 L-6,-176 Z", o.cristal || "#9fd0e8", TINTA, 4) + S.path("M10,-176 L10,-120 L150,-120 L104,-176 Z", o.cristal || "#9fd0e8", TINTA, 4);
  if (o.ventanillaBajada) g += S.path("M10,-176 L10,-150 L128,-150 L104,-176 Z", "#1c1c22");
  g += S.path("M-240,-76 L258,-76", "none", "#000", 4, `opacity="0.25"`) + S.rect(-260, -56, 520, 22, "#cfd2da", 6, TINTA, 4);
  g += S.rect(232, -96, 30, 16, "#ffe08a", 4, TINTA, 3) + S.rect(-256, -96, 22, 16, "#e0443a", 4, TINTA, 3);
  if (o.tipo === "poli") {
    g += S.path("M-238,-110 L-120,-118 L-70,-190 L110,-190 L170,-118 L250,-104 L252,-76 L-240,-76 Z", "none", TINTA, 0);
    g += S.rect(-120, -110, 280, 34, "#f4f4f4", 2, "none") + S.texto(20, -84, "POLICÍA", 30, "#1d2236", { fuente: "Lilita" });
    const f = o.t !== undefined ? Math.sin(o.t * 12) > 0 : true;
    g += S.rect(-40, -212, 40, 22, f ? "#ff2a3a" : "#7a1a22", 4, TINTA, 3) + S.rect(0, -212, 40, 22, f ? "#2a3a7a" : "#2a6aff", 4, TINTA, 3);
  }
  for (const rx of [-160, 160]) {
    const giro = o.t !== undefined && o.vel ? o.t * o.vel : 0;
    g += S.circ(rx, -34, 46, "#1c1c22", TINTA, 5) + S.circ(rx, -34, 24, o.tipo === "lowrider" ? "#e8c14a" : "#b9bcc6", TINTA, 4);
    for (let k = 0; k < 4; k++) { const a = giro + k * Math.PI / 2; g += S.linea(rx, -34, rx + Math.cos(a) * 22, -34 + Math.sin(a) * 22, TINTA, 3); }
  }
  return S.g(S.elip(0, 4, 270, 16, "#000", "none", 0, `opacity="0.25"`) + g, `translate(${U.f(x)},${U.f(y)}) scale(${U.f(s * flip)},${s})`);
}
function bici(x, y, s = 1, giro = 0, color = "#d9433b") {
  let g = "";
  for (const rx of [-70, 70]) {
    g += S.circ(rx, -50, 48, "none", TINTA, 8) + S.circ(rx, -50, 48, "none", "#55525e", 3);
    for (let k = 0; k < 3; k++) { const a = giro + k * Math.PI / 3; g += S.linea(rx - Math.cos(a) * 44, -50 - Math.sin(a) * 44, rx + Math.cos(a) * 44, -50 + Math.sin(a) * 44, "#8a8794", 2); }
  }
  g += S.path("M-70,-50 L-10,-50 L30,-120 L-30,-120 Z M-10,-50 L-40,-140 M30,-120 L70,-50 M30,-120 L36,-160 L64,-164", "none", TINTA, 12);
  g += S.path("M-70,-50 L-10,-50 L30,-120 L-30,-120 Z M-10,-50 L-40,-140 M30,-120 L70,-50 M30,-120 L36,-160 L64,-164", "none", color, 6);
  g += S.rect(-62, -150, 44, 14, "#222", 6, TINTA, 3);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) scale(${s})`);
}
function moto(x, y, s = 1, giro = 0) {
  let g = "";
  for (const rx of [-110, 120]) {
    g += S.circ(rx, -54, 54, "#1c1c22", TINTA, 5) + S.circ(rx, -54, 22, "#b9bcc6", TINTA, 4);
    for (let k = 0; k < 3; k++) { const a = giro + k * 2.1; g += S.linea(rx, -54, rx + Math.cos(a) * 20, -54 + Math.sin(a) * 20, TINTA, 3); }
  }
  g += S.path("M-120,-70 L-40,-120 L60,-120 L120,-70 L60,-80 L-40,-80 Z", "#b52f2f", TINTA, 6);
  g += S.path("M-90,-130 L20,-132 L30,-112 L-90,-110 Z", "#222", TINTA, 4) + S.path("M60,-120 L96,-170 L112,-168", "none", TINTA, 8) + S.circ(132, -110, 14, "#ffe08a", TINTA, 4);
  g += S.rect(-50, -86, 100, 30, "#6a6a74", 6, TINTA, 4) + S.path("M-60,-60 L-150,-50", "none", "#9a9aa4", 10);
  return S.g(S.elip(0, 2, 200, 12, "#000", "none", 0, `opacity="0.25"`) + g, `translate(${U.f(x)},${U.f(y)}) scale(${s})`);
}
function tele(x, y, s = 1, pantalla = "", o = {}) {
  let g = S.rect(-260, -190, 520, 340, "#2a2730", 20, TINTA, 7) + S.rect(-230, -164, 460, 288, "#0f1418", 8, TINTA, 4);
  g += `<clipPath id="clipTele"><rect x="-230" y="-164" width="460" height="288" rx="8"/></clipPath><g clip-path="url(#clipTele)">${pantalla}</g>`;
  g += S.path("M-200,-150 L-120,-150", "none", "#fff", 6, `opacity="0.15"`);
  if (!o.sinPatas) g += S.path("M-120,150 L-160,220 M120,150 L160,220", "none", TINTA, 12);
  return S.g(g, `translate(${x},${y}) scale(${s})`);
}
function relojDigital(x, y, txt, s = 1) {
  let g = S.rect(-130, -60, 260, 120, "#1a1820", 18, TINTA, 6) + S.rect(-110, -42, 220, 84, "#0b0a0e", 10);
  g += S.texto(0, 26, "88:88", 74, "#2a0a0e", { fuente: "Lilita" }) + S.texto(0, 26, txt, 74, "#ff3344", { fuente: "Lilita" });
  return S.g(g, `translate(${x},${y}) scale(${s})`);
}
function lapida(x, y, s = 1, txt = "") {
  let g = S.path("M-70,0 L-70,-150 C-70,-210 70,-210 70,-150 L70,0 Z", "#8c8f98", TINTA, 6) + S.path("M-46,-150 C-46,-180 46,-180 46,-150", "none", "#a6a9b2", 6);
  if (txt) g += S.texto(0, -100, txt, 26, "#4a4c54", { fuente: "Lora", peso: 700 });
  g += S.path("M-30,-60 h60 M-30,-40 h60", "none", "#6e717a", 4);
  return S.g(g, `translate(${x},${y}) scale(${s})`);
}
function paraguas(x, y, s = 1, color = "#1d1b22", rot = 0) {
  const g = S.path("M-130,0 C-130,-90 130,-90 130,0 q-21.7,-16 -43.3,0 q-21.7,-16 -43.3,0 q-21.7,-16 -43.3,0 q-21.7,-16 -43.3,0 q-21.7,-16 -43.3,0 q-21.7,-16 -43.3,0 Z", color, TINTA, 5) +
    S.linea(0, -70, 0, 160, TINTA, 6) + S.path("M0,160 q0,20 -18,16", "none", TINTA, 6);
  return S.g(g, `translate(${x},${y}) rotate(${rot}) scale(${s})`);
}
function silla(x, y, s = 1, color = "#c99a5b") {
  const g = S.rect(-50, -110, 100, 16, color, 4, TINTA, 5) + S.rect(-46, -230, 14, 136, color, 3, TINTA, 4) + S.rect(32, -230, 14, 136, color, 3, TINTA, 4) +
    S.rect(-46, -230, 92, 20, color, 4, TINTA, 4) + S.rect(-46, -170, 92, 14, color, 4, TINTA, 4) + S.rect(-44, -96, 12, 96, color, 3, TINTA, 4) + S.rect(32, -96, 12, 96, color, 3, TINTA, 4);
  return S.g(g, `translate(${x},${y}) scale(${s})`);
}
function mesaGrande(x, y, w = 700, color = "#a8744f", mantel = null) {
  let s = S.rect(x - w / 2 + 30, y - 230, 26, 230, color, 4, TINTA, 5) + S.rect(x + w / 2 - 56, y - 230, 26, 230, color, 4, TINTA, 5);
  s += S.rect(x - w / 2, y - 250, w, 34, color, 8, TINTA, 6);
  if (mantel) s += S.path(`M${x - w / 2 - 10},${y - 252} h${w + 20} v80 q-${w / 8},20 -${w / 4},0 t-${w / 4},0 t-${w / 4},0 t-${w / 4 + 20},0 z`, mantel, TINTA, 5);
  return s;
}

// ----------------------------------------------------------------------------------- FONDOS
// Cementerio bajo la lluvia (entierro)
definirFondo("cementerio", (o) => {
  let s = cielo({ hora: "lluvia" });
  s += S.path("M-300,640 C200,600 600,660 1000,620 C1400,590 1800,640 2300,610 L2300,1400 L-300,1400 Z", "#4f6a4a");
  for (let i = 0; i < 7; i++) s += S.path(`M${-200 + i * 380},640 l40,-160 l40,160 Z`, "#2f4a34", TINTA, 4);
  for (let i = 0; i < 9; i++) s += lapida(-120 + i * 280 + (i % 2) * 60, 700 + (i % 3) * 20, 0.55);
  s += F.suelo(900, "#5c7a52") + S.rect(-300, 900, W + 600, 40, "#000", 0, "none", 0, `opacity="0.08"`);
  // tumba abierta con flores
  s += S.rect(760, 905, 420, 70, "#3b2a20", 10, TINTA, 5) + lapida(1220, 910, 0.95, "");
  for (let k = 0; k < 6; k++) s += S.circ(1140 + k * 30, 912, 12, ["#f2f2f2", "#ffd23f", "#f2869a"][k % 3], TINTA, 3);
  s += F.noche(0.35);
  return s;
});

// Calle de Los Naranjos: callejón sin salida con casas, palmeras y canasta. hora: dia|atardecer|noche; desp (parallax)
definirFondo("barrio", (o) => {
  const d = o.desp || 0;
  let s = cielo(o);
  // ciudad lejana
  let lejos = "";
  for (let i = 0; i < 14; i++) { const h = 120 + U.azar(i * 4.4) * 220; lejos += S.rect(-400 + i * 200, 560 - h, 170, h + 40, o.hora === "noche" ? "#1e1b33" : "#c98a6a", 0, "none", 0, `opacity="0.55"`); }
  s += S.g(lejos, `translate(${U.f(-U.mod(d * 0.15, 200))},0)`);
  let casas = "";
  const colores = ["#e8d6a8", "#b9d3c2", "#e6b9a0", "#cfc4e0", "#e8d6a8"];
  for (let k = -1; k < 4; k++) {
    const px = k * 640;
    casas += palmera(px + 30, 760, 560, o.t || 0, 0.9) + casaBarrio(px + 120, 760, 420, colores[(k + 5) % 5], { luz: o.hora === "noche", verja: true, techo: k % 2 ? "#7a4a3a" : "#5a4a5a" });
  }
  s += S.g(casas, `translate(${U.f(-U.mod(d * 0.6, 640) + (o.casaX || 0))},0)`);
  if (o.aro) s += aro(1700, 900);
  // acera y calle
  s += S.rect(-300, 760, W + 600, 60, "#cfc8b8") + S.rect(-300, 760, W + 600, 6, TINTA) + S.rect(-300, 816, W + 600, 10, "#9a9488");
  s += S.rect(-300, 826, W + 600, 600, "url(#gAsfalto)");
  let rayas = "";
  for (let k = -2; k < 12; k++) rayas += S.rect(k * 240 - U.mod(d, 240), 960, 120, 14, "#e8d98a", 4, "none", 0, `opacity="0.8"`);
  s += rayas;
  if (o.grafiti) s += S.texto(560, 740, "NARANJOS", 54, NARANJA, { fuente: "Rotulador", rot: -4, borde: "#fff", bordeAncho: 4 });
  if (o.hora === "noche") s += F.noche(0.25) + S.g(farolaCalle(1400 - U.mod(d * 0.6, 640), 830) + S.path(`M${1530 - U.mod(d * 0.6, 640)},300 l-140,540 h300 z`, "url(#gFarola)"), "");
  if (o.humo) s += S.rect(-300, 300, W + 600, 900, "url(#gHumo)", 0, "none", 0, `opacity="${U.f(o.humo)}"`);
  return s;
});

// Patio trasero (cumpleaños, barbacoa)
definirFondo("patio", (o) => {
  let s = cielo(o);
  s += palmera(1650, 700, 520, o.t || 0, 0.9) + palmera(150, 720, 460, o.t || 0, 0.8);
  for (let k = 0; k < 30; k++) s += S.rect(-300 + k * 90, 520, 80, 220, "#c49a6a", 4, TINTA, 4); // valla
  s += S.rect(-300, 560, W + 600, 18, "#a87d50", 0, TINTA, 3);
  s += F.suelo(740, "#7cae5a") + S.rect(-300, 740, W + 600, 600, "#000", 0, "none", 0, `opacity="0.04"`);
  if (o.guirnalda) for (let k = 0; k < 16; k++) s += S.path(`M${-100 + k * 130},180 l30,50 l30,-50 z`, ["#d9433b", "#ffd23f", NARANJA, "#7ed6ff"][k % 4], TINTA, 3);
  if (o.guirnalda) s += S.path("M-200,180 Q960,260 2100,180", "none", TINTA, 3);
  if (o.hora === "noche") s += F.noche(0.4);
  return s;
});

// Cuarto de Tocho (cama, espejo, ventana)
definirFondo("cuarto", (o) => {
  const noche = o.hora === "noche";
  let s = F.base("#6a8a7a") + S.rect(-300, -300, W + 600, 500, "#5e7c6e");
  s += F.ventana(300, 210, 360, 300, noche ? "gCieloNocheLS" : "gCieloLS", noche ? S.circ(560, 300, 30, "#fff3c4") : palmera(520, 520, 260, o.t || 0, 0.6));
  s += F.cuadro(1000, 300, 200, 150, S.texto(0, 18, "NARANJOS", 34, NARANJA, { fuente: "Rotulador" }), -3);
  if (o.espejo) {
    s += S.rect(1300, 180, 300, 560, "#c9a56a", 20, TINTA, 7) + S.rect(1324, 204, 252, 512, "#bfe3ef", 12, TINTA, 4);
    s += S.path("M1350,260 l60,-40 M1350,330 l120,-80", "none", "#fff", 10, `opacity="0.5"`);
  }
  s += F.zocalo(920, "#4a6050") + F.suelo(920, "#8a6a4a");
  if (o.cama) s += S.rect(-120, 700, 640, 160, "#3a5a8a", 20, TINTA, 6) + S.rect(-140, 600, 60, 300, "#7a5a3a", 10, TINTA, 6) + S.rect(-80, 670, 200, 60, "#f2f2f2", 26, TINTA, 5) + S.rect(-120, 840, 640, 80, "#7a5a3a", 6, TINTA, 6);
  if (noche) s += F.noche(0.55);
  return s;
});

// Salón de la casa (cuna, cocina al fondo, tele)
definirFondo("salon", (o) => {
  let s = F.base("#e6c9a0") + S.rect(-300, -300, W + 600, 520, "#dcbb90");
  for (let k = 0; k < 20; k++) s += S.rect(-300 + k * 140, -300, 70, 1220, "#d9b98c", 0, "none", 0, `opacity="0.5"`);
  s += F.ventana(1260, 200, 380, 300, "gCieloLS", palmera(1460, 520, 280, o.t || 0, 0.6));
  s += F.cuadro(600, 300, 220, 160, S.circ(0, 0, 50, NARANJA) + S.texto(0, 14, "♥", 40, "#fff", {}), 2);
  if (o.nevera) s += S.rect(120, 420, 240, 500, "#f2f2ee", 20, TINTA, 6) + S.path("M120,600 h240", "none", TINTA, 5) + S.rect(320, 470, 14, 90, "#999", 6, TINTA, 3) + S.rect(320, 640, 14, 120, "#999", 6, TINTA, 3);
  s += F.zocalo(920, "#b48a5a") + F.suelo(920, "#9a6a46");
  if (o.hora === "noche") s += F.noche(0.5);
  return s;
});

// Aparcamiento de noche 
definirFondo("parking", (o) => {
  let s = F.base("url(#gCieloNocheLS)");
  for (let i = 0; i < 12; i++) { const h = 200 + U.azar(i * 2.2) * 300; s += S.rect(-300 + i * 220, 640 - h, 200, h, "#15132a", 0, TINTA, 3); for (let j = 0; j < 6; j++) if (U.azar(i * 9 + j) > 0.5) s += S.rect(-280 + i * 220 + (j % 3) * 60, 660 - h + 40 + Math.floor(j / 3) * 60, 30, 30, "#ffd98a", 2, "none", 0, `opacity="0.7"`); }
  s += S.rect(-300, 640, W + 600, 800, "#2c2a33");
  for (let k = 0; k < 10; k++) s += S.path(`M${-200 + k * 300},1100 L${-100 + k * 300},700`, "none", "#e8e2c8", 8, `opacity="0.35"`);
  s += farolaCalle(300, 900, 620) + S.path("M430,290 l-160,620 h320 z", "url(#gFarola)");
  if (o.sirena !== false) {
    const f = Math.sin((o.t || 0) * 9);
    s += S.circ(1400, 600, 600, "url(#gSirenaR)", "none", 0, `opacity="${U.f(Math.max(0, f) * 0.8)}"`) + S.circ(1400, 600, 600, "url(#gSirenaA)", "none", 0, `opacity="${U.f(Math.max(0, -f) * 0.8)}"`);
  }
  return s;
});

// Autoservicio de comida rápida (ventanilla)
definirFondo("autoservicio", (o) => {
  let s = cielo(o);
  s += S.rect(-300, 140, W + 600, 820, "url(#pLadrillo)") + S.rect(-300, 140, W + 600, 820, "none", 0, TINTA, 6);
  s += S.rect(-300, 120, W + 600, 70, "#e8c14a", 0, TINTA, 6) + S.g(S.texto(960, 172, "BOCATAS PACO · AUTOSERVICIO", 48, "#7a2a1a", { fuente: "Lilita" }), "", 'class="rotulo"');
  s += S.rect(1020, 300, 620, 380, "#2a2a30", 12, TINTA, 7) + S.rect(1040, 320, 580, 340, "#ffe9b0", 8, TINTA, 4) + S.rect(1000, 660, 660, 40, "#b9bcc6", 4, TINTA, 5);
  s += S.g(S.rect(300, 280, 460, 360, "#2a2a30", 16, TINTA, 6) + S.texto(530, 350, "MENÚ", 56, "#ffd23f", { fuente: "Lilita" }) +
    ["Bocata gigante", "Bocata gigante", "Bravas dobles", "Calamares…", "y un batido"].map((l, i) => S.texto(340, 420 + i * 46, l, 36, "#f4f0e0", { fuente: "Mano", ancla: "start" })).join(""), "", 'class="rotulo"');
  s += S.rect(-300, 960, W + 600, 400, "url(#gAsfalto)") + S.rect(-300, 960, W + 600, 6, TINTA);
  return s;
});

// Vías del tren (persecución)
definirFondo("vias", (o) => {
  const d = o.desp || 0;
  let s = cielo(o);
  let lejos = "";
  for (let i = 0; i < 16; i++) { const h = 140 + U.azar(i * 7.1) * 260; lejos += S.rect(-400 + i * 190, 620 - h, 170, h, "#b07a62", 0, "none", 0, `opacity="0.55"`); }
  s += S.g(lejos, `translate(${U.f(-U.mod(d * 0.1, 190))},0)`);
  let postes = "";
  for (let k = -1; k < 8; k++) postes += S.rect(k * 400, 300, 16, 420, "#5a4a3a", 3, TINTA, 4) + S.rect(k * 400 - 60, 320, 136, 14, "#5a4a3a", 3, TINTA, 3);
  s += S.g(postes + S.path("M-400,330 Q-200,370 0,330 T400,330 T800,330 T1200,330 T1600,330 T2000,330 T2400,330 T2800,330", "none", TINTA, 3), `translate(${U.f(-U.mod(d * 0.5, 400))},0)`);
  s += S.rect(-300, 700, W + 600, 700, "#a08a6a") + S.rect(-300, 700, W + 600, 6, TINTA);
  let traviesas = "";
  for (let k = -2; k < 30; k++) traviesas += S.rect(k * 90, 860, 40, 90, "#6a4a32", 3, TINTA, 3);
  s += S.g(traviesas, `translate(${U.f(-U.mod(d, 90))},0)`);
  s += S.rect(-300, 872, W + 600, 14, "#9a9aa4", 2, TINTA, 3) + S.rect(-300, 920, W + 600, 14, "#9a9aa4", 2, TINTA, 3);
  if (o.hora === "noche") s += F.noche(0.4);
  return s;
});

// Restaurante (mesa con mantel; teléfono debajo)
definirFondo("restaurante", (o) => {
  let s = F.base("#7a3a3a") + S.rect(-300, -300, W + 600, 560, "#8a4444");
  for (let k = 0; k < 14; k++) s += S.rect(-300 + k * 180, -300, 90, 1220, "#823f3f", 0, "none", 0, `opacity="0.6"`);
  s += F.ventana(240, 160, 420, 300, "gCieloLS", palmera(420, 460, 260, o.t || 0, 0.6)) + F.ventana(1260, 160, 420, 300, "gCieloLS", "");
  s += S.g(S.rect(760, 120, 400, 90, "#2a2a30", 14, TINTA, 5) + S.texto(960, 182, "LA PARRILLA", 50, "#ff7a6a", { fuente: "Lilita" }), "", 'class="rotulo"');
  s += F.zocalo(920, "#4a2222") + S.rect(-300, 920, W + 600, 600, "url(#pBaldosa)") + S.rect(-300, 920, W + 600, 6, TINTA);
  return s;
});

// Sala enorme y vacía de la torre (mármol, ventanales, ciudad de noche)
definirFondo("salaTorre", (o) => {
  let s = F.base("#2a2436");
  for (let k = 0; k < 4; k++) {
    s += S.rect(-200 + k * 600, 120, 520, 700, "url(#gCieloNocheLS)", 4, TINTA, 6);
    for (let i = 0; i < 6; i++) { const h = 100 + U.azar(k * 9 + i) * 300; s += S.rect(-190 + k * 600 + i * 86, 820 - h, 74, h, "#15132a"); for (let j = 0; j < 4; j++) if (U.azar(k * 31 + i * 7 + j) > 0.45) s += S.rect(-180 + k * 600 + i * 86 + (j % 2) * 34, 840 - h + Math.floor(j / 2) * 40, 18, 18, "#ffd98a", 1, "none", 0, `opacity="0.75"`); }
    if (o.humo) s += S.rect(-200 + k * 600, 420, 520, 400, "url(#gHumo)", 0, "none", 0, `opacity="${U.f(o.humo)}"`);
    s += S.rect(-200 + k * 600, 120, 520, 700, "none", 4, "#b89a5a", 10) + S.rect(56 + k * 600, 120, 10, 700, "#b89a5a");
  }
  s += S.rect(-300, 820, W + 600, 700, "url(#pMarmol)") + S.rect(-300, 820, W + 600, 8, TINTA) + S.rect(-300, 828, W + 600, 200, "url(#gSuelo)");
  if (o.alfombra) s += S.path("M560,1100 L760,880 L1160,880 L1360,1100 Z", "#7a1a2a", TINTA, 5) + S.path("M600,1080 L780,896 L1140,896 L1320,1080 Z", "none", "#e8c14a", 4);
  return s;
});

// Exterior de la torre de noche (pisos que se iluminan). pisos: nº de plantas encendidas desde abajo
definirFondo("torre", (o) => {
  let s = F.base("url(#gCieloNocheLS)");
  for (let i = 0; i < 14; i++) { const h = 160 + U.azar(i * 3.7) * 300; s += S.rect(-300 + i * 190, 1000 - h, 170, h, "#14122a", 0, TINTA, 3); }
  const n = 16, alto = 50;
  s += S.rect(720, 1000 - n * alto - 80, 480, n * alto + 80, "#24203a", 6, TINTA, 7);
  s += S.rect(800, 1000 - n * alto - 160, 320, 90, "#2c2844", 6, TINTA, 6) + S.texto(960, 1000 - n * alto - 100, "TORRE ÁMBAR", 40, "#e8c14a", { fuente: "Lora", peso: 700 });
  const enc = o.pisos || 0;
  for (let p = 0; p < n; p++) for (let v = 0; v < 6; v++) {
    const luz = p < enc;
    s += S.rect(746 + v * 76, 1000 - (p + 1) * alto + 8, 56, 32, luz ? "#ffe9a0" : "#3a3456", 3, TINTA, 2);
  }
  if (enc > 0 && enc <= n) s += S.rect(720, 1000 - enc * alto, 480, alto, "#ff3a3a", 0, "none", 0, `opacity="0.25"`);
  s += S.rect(-300, 1000, W + 600, 400, "#1a1826");
  return s;
});

// El bar Casa Rosa quemado, de noche y con lluvia. o.entero: el bar antes del incendio. o.fuego (0..1): llamas.
definirFondo("barQuemado", (o) => {
  const entero = o.entero, fuego = o.fuego || 0, t = o.t || 0;
  let s = cielo({ hora: entero ? "noche" : "lluvia" });
  let lejos = "";
  for (let i = 0; i < 14; i++) { const h = 120 + U.azar(i * 4.4) * 220; lejos += S.rect(-400 + i * 200, 560 - h, 170, h + 40, "#2a2c3a", 0, "none", 0, `opacity="0.6"`); }
  s += lejos + casaBarrio(-120, 760, 420, "#b9b2a4", { luz: !!entero, verja: true }) + casaBarrio(1640, 760, 420, "#a9b8b0", { luz: !!entero, verja: true });
  // fachada del bar
  const muro = entero ? "#e6b9a0" : "#3a3236";
  s += S.rect(520, 250, 880, 510, muro, 8, TINTA, 7);
  if (!entero) for (let k = 0; k < 7; k++) s += S.path(`M${560 + k * 120},250 q${30 + U.azar(k) * 40},${90 + U.azar(k + 2) * 80} ${-10 + U.azar(k * 3) * 30},${200 + U.azar(k + 5) * 120} l40,-40 z`, "#17151a", "none", 0, `opacity="0.85"`);
  // toldo
  s += S.path("M500,420 L1420,420 L1440,500 L480,500 Z", entero ? "#c8323c" : "#3a2226", TINTA, 6);
  if (entero) for (let k = 0; k < 8; k++) s += S.path(`M${500 + k * 115},420 l57,0 l8,80 l-73,0 z`, "#f4f2ec", "none", 0, `opacity="0.85"`);
  // ventanas y puerta
  for (const vx of [600, 1120]) {
    s += S.rect(vx, 540, 200, 160, entero ? "#ffe9a0" : "#0f0d12", 6, TINTA, 6);
    if (!entero) s += S.path(`M${vx},540 l40,50 l30,-30 l40,60 l30,-50 l60,40 v-70 z`, "#cfe3ef", TINTA, 3, `opacity="0.55"`);
  }
  s += S.rect(880, 520, 160, 240, entero ? "#7a4a2a" : "#141116", 6, TINTA, 6);
  // letrero
  s += S.g(S.rect(700, 290, 520, 100, entero ? "#2a2a30" : "#1a1719", 14, TINTA, 6) +
    (entero ? S.texto(960, 362, "CASA ROSA", 64, "#ff8fb8", { fuente: "Lilita" }) : S.texto(960, 362, "CA A RO A", 64, "#4a3a3e", { fuente: "Lilita" })), "", 'class="rotulo"');
  if (!entero) {
    s += S.path("M480,700 L1440,640", "none", "#ffd23f", 18) + S.path("M480,700 L1440,640", "none", TINTA, 2, `stroke-dasharray="60 60" opacity="0.8"`);
    for (let i = 0; i < 4; i++) { const k = U.mod(t * 0.12 + i / 4, 1); s += S.circ(760 + i * 150 + Math.sin(t + i) * 30, 260 - k * 300, 60 + k * 120, "#5a5458", "none", 0, `opacity="${U.f(0.35 * (1 - k))}"`); }
  }
  if (fuego > 0) {
    let ll = "";
    for (let k = 0; k < 9; k++) {
      const fx = 560 + k * 100, h = (140 + U.azar(k) * 160) * fuego * (0.8 + 0.2 * Math.sin(t * 9 + k * 2));
      ll += S.path(`M${fx - 60},740 Q${fx - 40},${U.f(740 - h * 0.6)} ${fx},${U.f(740 - h)} Q${fx + 40},${U.f(740 - h * 0.6)} ${fx + 60},740 Z`, "#ff7a1a", "#d94a10", 4);
      ll += S.path(`M${fx - 30},740 Q${fx - 20},${U.f(740 - h * 0.4)} ${fx},${U.f(740 - h * 0.6)} Q${fx + 20},${U.f(740 - h * 0.4)} ${fx + 30},740 Z`, "#ffd23f");
    }
    s += ll + S.rect(-300, -300, W + 600, H + 600, "#ff7a1a", 0, "none", 0, `opacity="${U.f(0.16 * fuego)}"`);
  }
  s += S.rect(-300, 760, W + 600, 60, "#8f897c") + S.rect(-300, 760, W + 600, 6, TINTA) + S.rect(-300, 816, W + 600, 10, "#6a655c");
  s += S.rect(-300, 826, W + 600, 600, "url(#gAsfalto)");
  s += F.noche(entero ? 0.25 : 0.35);
  return s;
});
