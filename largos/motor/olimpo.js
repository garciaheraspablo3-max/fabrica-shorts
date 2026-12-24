/* Reparto y decorados de la mitología griega (diseños propios). Usa las cabezas y utilidades de navidad.js. */
"use strict";
const ORO = "#e3b341", ORO_OSC = "#a87a1e", MARMOL = "#f3efe6", CIELO_Z = "#3f8fd0", TORMENTA = "#3e4a68";
defs(`
  <linearGradient id="gEgeo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f9fe0"/><stop offset="1" stop-color="#d8f1ff"/></linearGradient>
  <linearGradient id="gGuerra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c1838"/><stop offset="0.6" stop-color="#5a2f52"/><stop offset="1" stop-color="#c25a3e"/></linearGradient>
  <linearGradient id="gCronos" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#171226"/><stop offset="1" stop-color="#46305c"/></linearGradient>
  <radialGradient id="gTripa" cx="50%" cy="50%" r="75%"><stop offset="0" stop-color="#e08a8a"/><stop offset="1" stop-color="#7a2f48"/></radialGradient>
  <linearGradient id="gDorado" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fb4ea"/><stop offset="0.7" stop-color="#ffe9bd"/><stop offset="1" stop-color="#ffd08a"/></linearGradient>
`);
function rayo(x, y, s = 1, rot = 0, brillo = 1) {
  return S.g((brillo ? S.circ(0, 0, 150, "url(#gFoco)", "none", 0, `opacity="${brillo * 0.8}"`) : "") + S.path("M20,-130 L-52,14 L-6,10 L-30,130 L56,-26 L8,-20 L62,-130 Z", "#ffe45a", TINTA, 7) + S.path("M26,-112 L-20,-14", "none", "#fffbe0", 7), `translate(${U.f(x)},${U.f(y)}) rotate(${rot}) scale(${s})`);
}
function cabezaOl(o, h) {
  let s = "";
  if (h.rizos) for (const [x, y, r] of [[-84, -130, 28], [84, -130, 28], [-88, -86, 22], [88, -86, 22], [-62, -180, 32], [62, -180, 32], [0, -204, 36]]) s += S.circ(x, y, r, h.pelo, TINTA, GROSOR);
  if (h.larga) s += S.path("M-88,-130 C-120,-40 -104,40 -84,60 L84,60 C104,40 120,-40 88,-130 Z", h.pelo, TINTA, GROSOR);
  if (h.ciclope) {
    const c = o.cara || {};
    s += S.elip(-80, -96, 13, 19, h.piel, TINTA, GROSOR) + S.elip(80, -96, 13, 19, h.piel, TINTA, GROSOR) + S.path("M-84,-104 C-88,-176 -46,-204 0,-204 C46,-204 88,-176 84,-104 C84,-44 48,-10 0,-10 C-48,-10 -84,-44 -84,-104 Z", h.piel, TINTA, GROSOR);
    s += ojo(0, -118, 32, 32, { mirada: c.mirada || [0, 0], pupila: 16, piel: h.piel, parpadeo: parpadeo(o.t || 0, o.semilla || 1), brillo2: true }) + ceja(0, -166, 76, 0, 12, TINTA) + boca(c.boca || "sonrisa", 0, -46, 36) + S.path("M-9,-74 q9,10 18,0", "none", h.sombra, 6) + S.path("M-20,-204 C-36,-240 -6,-246 0,-222 C6,-246 36,-240 20,-204 Z", h.pelo, TINTA, 5);
    return s;
  }
  s += cabezaNav(o, h);
  if (h.rizos) for (const [x, y, r] of [[-66, -158, 23], [-36, -178, 25], [0, -184, 26], [36, -178, 25], [66, -158, 23]]) s += S.circ(x, y, r, h.pelo, TINTA, 5);
  if (h.rizos && !h.sinMechon) s += S.path("M10,-206 L-8,-176 L8,-178 L-2,-150 L26,-186 L10,-184 L26,-206 Z", "#fff6c8", TINTA, 4);
  if (o.bigote) s += S.path("M0,-66 C-22,-84 -58,-74 -70,-50 C-46,-40 -16,-44 0,-56 C16,-44 46,-40 70,-50 C58,-74 22,-84 0,-66 Z", "#6b3d26", TINTA, 5);
  if (h.corona === "laurel") { s += S.path("M-84,-150 Q0,-196 84,-150", "none", TINTA, 14) + S.path("M-84,-150 Q0,-196 84,-150", "none", ORO, 7); for (let i = 0; i < 8; i++) { const k = i / 7 * 2 - 1; s += S.g(S.path("M0,0 C-14,-14 -10,-32 0,-38 C10,-32 14,-14 0,0 Z", ORO, TINTA, 4), `translate(${U.f(k * 80)},${U.f(-172 + k * k * 22)}) rotate(${U.f(k * 44)})`); } }
  if (h.corona === "pinchos") s += S.path("M-86,-150 L-104,-236 L-58,-190 L-32,-262 L0,-196 L32,-262 L58,-190 L104,-236 L86,-150 Q0,-184 -86,-150 Z", "#8a6a3a", TINTA, GROSOR) + S.circ(0, -184, 11, "#c0392b", TINTA, 4);
  if (h.corona === "coral") s += S.path("M-70,-164 V-226 M-70,-196 L-92,-222 M0,-182 V-250 M0,-216 L-22,-240 M0,-216 L22,-240 M70,-164 V-226 M70,-196 L92,-222", "none", TINTA, 20) + S.path("M-70,-164 V-226 M-70,-196 L-92,-222 M0,-182 V-250 M0,-216 L-22,-240 M0,-216 L22,-240 M70,-164 V-226 M70,-196 L92,-222", "none", "#ff8a6a", 10);
  if (h.corona === "diadema") s += S.path("M-80,-152 Q0,-192 80,-152 L74,-136 Q0,-172 -74,-136 Z", ORO, TINTA, 5) + S.circ(0, -172, 10, h.gema || "#58c2b0", TINTA, 4);
  if (h.corona === "casco") s += S.path("M-14,-200 C-50,-300 90,-320 130,-190 C96,-226 60,-226 30,-196 Z", "#c0392b", TINTA, GROSOR) + S.path("M-92,-104 C-100,-204 -48,-224 0,-224 C48,-224 100,-204 92,-104 L70,-112 C68,-146 40,-160 0,-160 C-40,-160 -68,-146 -70,-112 Z", ORO, TINTA, GROSOR) + S.path("M-10,-164 L0,-122 L10,-164 Z", ORO, TINTA, 5);
  return s;
}
function torsoOl(o, geo, c) { // túnica con banda cruzada
  const P0 = geo.P, cy = geo.cuello[1], hy = geo.cadY, y0 = geo.hombros[0][1] - 10, sw = P0.hombroAncho + 8, hw = P0.caderaAncho + 14, L = c.largo || 40, b = c.barriga || 0;
  const d = `M${-sw},${U.f(y0 + 8)} Q${-sw},${U.f(cy + 4)} ${-sw + 24},${U.f(cy + 2)} L${sw - 24},${U.f(cy + 2)} Q${sw},${U.f(cy + 4)} ${sw},${U.f(y0 + 8)} C${sw + b},${U.f(hy - 80)} ${sw + b},${U.f(hy - 20)} ${hw + 14 + b / 2},${U.f(hy + L)} L${-hw - 14 - b / 2},${U.f(hy + L)} C${-sw - b},${U.f(hy - 20)} ${-sw - b},${U.f(hy - 80)} ${-sw},${U.f(y0 + 8)} Z`;
  let s = S.path(d, c.ropa, TINTA, GROSOR);
  s += S.path(`M${-hw * 0.5},${hy + 6} L${-hw * 0.6},${hy + L - 8} M0,${hy + 6} V${hy + L - 8} M${hw * 0.5},${hy + 6} L${hw * 0.6},${hy + L - 8}`, "none", c.pliegue || "#cfc7b4", 5);
  s += S.path(`M${-hw - 11 - b / 2},${hy + L - 12} H${hw + 11 + b / 2}`, "none", c.ribete || ORO, 9);
  if (c.armadura) s += S.path(`M${-sw + 6},${U.f(cy + 10)} L${sw - 6},${U.f(cy + 10)} L${hw + 6},${U.f(hy - 8)} Q0,${U.f(hy + 14)} ${-hw - 6},${U.f(hy - 8)} Z`, ORO, TINTA, GROSOR) + S.path(`M${-sw * 0.5},${cy + 52} Q${-sw * 0.25},${cy + 74} 0,${cy + 54} Q${sw * 0.25},${cy + 74} ${sw * 0.5},${cy + 52}`, "none", ORO_OSC, 6);
  else {
    s += S.path(`M${-sw + 2},${U.f(y0 + 14)} L${-sw + 40},${U.f(cy + 3)} L${hw + 6},${U.f(hy - 30)} L${hw + 4},${U.f(hy - 2)} Z`, c.banda, TINTA, 5) + S.circ(-sw + 24, y0 + 20, 12, ORO, TINTA, 4);
    s += S.path(`M${-hw - 6 - b * 0.7},${hy - 6} Q0,${hy + 10} ${hw + 6 + b * 0.7},${hy - 6}`, "none", TINTA, 18) + S.path(`M${-hw - 4 - b * 0.7},${hy - 6} Q0,${hy + 10} ${hw + 4 + b * 0.7},${hy - 6}`, "none", ORO, 9);
  }
  return s;
}
PROP.titan = Object.assign({}, PROP.noel, { hombroAncho: 74, brazo: 78, grosorBrazo: 38 });
PROP.dios = Object.assign({}, PROP.hombre, { hombroAncho: 60, grosorBrazo: 30 });
function hacerOl(id, base) {
  return o => {
    const h = base(o), cu = h.cuerpo;
    return figura(Object.assign({ id, semilla: id.length * 5 }, o, {
      prop: PROP[h.prop], traje: { piel: h.piel, pielSombra: h.sombra, manga: h.piel, manguita: cu.armadura ? ORO : cu.ropa, largoManguita: 0.35, pantalon: h.piel, zapato: "#8a5a34", suela: "#5a3a22" },
      cabeza: () => cabezaOl(o, h), torso: (o2, geo) => torsoOl(o, geo, cu), sinCuello: h.barba === "grande",
      objeto: (o2, geo) => { const m = geo.brazos[1][2]; return typeof o.lleva === "function" ? S.g(o.lleva(), `translate(${U.f(m[0])},${U.f(m[1])})${o.flip ? " scale(-1,1)" : ""}`) : ""; },
    }));
  };
}
const PIEL_Z = "#d19a68", SOMBRA_Z = "#a97243";
const zeusF = hacerOl("zeus", o => {
  const e = o.edad || "rey", b = { piel: PIEL_Z, sombra: SOMBRA_Z, pelo: TORMENTA, rizos: true, nariz: "#c98658" };
  if (e === "nino") return Object.assign(b, { prop: "ninoN", nino: true, cuerpo: { ropa: "#c9b48a", banda: "#8a6a44", ribete: "#8a6a44", largo: 26 } });
  if (e === "joven") return Object.assign(b, { prop: "dios", cuerpo: { ropa: MARMOL, banda: CIELO_Z, largo: 56 } });
  return Object.assign(b, { prop: "dios", barba: "grande", peloSombra: "#5d6b90", corona: "laurel", sinMechon: true, cuerpo: { ropa: MARMOL, banda: CIELO_Z, largo: 74 } });
});
const cronosF = hacerOl("cronos", () => ({ prop: "titan", piel: "#a58a9c", sombra: "#7a6074", pelo: "#2c2a33", peloSombra: "#4a4654", barba: "grande", nariz: "#94748a", rizos: true, sinMechon: true, corona: "pinchos", cuerpo: { ropa: "#5b3a78", banda: "#2f2440", pliegue: "#452a5e", ribete: "#8a6a3a", largo: 60, barriga: 34 } }));
const reaF = hacerOl("rea", () => ({ prop: "adulta", piel: "#c98e63", sombra: "#9d6640", pelo: "#6b3d26", peinado: "melena", larga: true, corona: "diadema", gema: "#7ac06a", cuerpo: { ropa: "#5d9a6a", banda: "#e8dcb8", pliegue: "#457a52", largo: 110 } }));
const metisF = hacerOl("metis", () => ({ prop: "adulta", piel: "#8f5c3e", sombra: "#6b4029", pelo: "#231a2c", peinado: "trenzas", corona: "diadema", cuerpo: { ropa: "#2f9a96", banda: "#d8f0ea", pliegue: "#227672", largo: 110 } }));
const ateneaF = hacerOl("atenea", () => ({ prop: "adulta", piel: "#b47a51", sombra: "#875433", pelo: "#231a2c", peinado: "melena", larga: true, corona: "casco", cuerpo: { ropa: "#e9e4f5", armadura: true, largo: 100 } }));
const HERM = {
  hestia: { piel: "#e0b08a", pelo: "#a5522e", peinado: "mono", ropa: "#d9743a", banda: "#ffe0b0", f: 1 }, demeter: { piel: "#c48a5c", pelo: "#caa04a", peinado: "trenzas", ropa: "#8fb04a", banda: "#f0e2a0", f: 1 },
  hera: { piel: "#8a5636", pelo: "#1f1a24", peinado: "melena", ropa: "#7a4aa0", banda: "#e8d0f5", f: 1, corona: "diadema" }, hades: { piel: "#c9c3d2", pelo: "#1b1822", peinado: "corto", ropa: "#2f2c3c", banda: "#6a5a90" },
  poseidon: { piel: "#c08a62", pelo: "#1f6a72", rizos: true, sinMechon: true, barba: "corta", ropa: "#2a8fa5", banda: "#c8f0ee", corona: "coral" },
};
const hermF = (n, o) => hacerOl(n, () => { const h = HERM[n]; return Object.assign({ sombra: "#8a5a3c", prop: h.f ? "adulta" : "dios" }, h, { cuerpo: { ropa: h.ropa, banda: h.banda, pliegue: "rgba(0,0,0,0.2)", largo: h.f ? 100 : 56 } }); })(o);
const prometeoF = hacerOl("prometeo", () => ({ prop: "dios", piel: "#dba77a", sombra: "#aa7448", pelo: "#c2552d", peinado: "remolino", barba: "corta", cuerpo: { ropa: "#c9702f", banda: "#ffdca0", pliegue: "#9a5220", largo: 50 } }));
const herreroF = hacerOl("herrero", () => ({ prop: "robusto", piel: "#b27a50", sombra: "#83522f", pelo: "#4a2a1c", peinado: "corto", barba: "corta", cuerpo: { ropa: "#7a5238", banda: "#3a2a22", pliegue: "#5a3a26", largo: 40 } }));
const ciclopeF = hacerOl("ciclope", o => ({ prop: "titan", ciclope: true, piel: ["#7fa58a", "#c98a6a", "#8a9ac0"][(o.n || 0) % 3], sombra: "#5a6a6a", pelo: "#3a2a22", cuerpo: { ropa: "#8a6a48", banda: "#5a4030", pliegue: "#6a4e34", largo: 40, barriga: 20 } }));
const humanoF = hacerOl("humano", o => { const i = o.n || 0; return { prop: i % 2 ? "adulta" : "hombre", piel: ["#e0b08a", "#8a5636", "#c48a5c", "#a86d48"][i % 4], sombra: "#8a5a3c", pelo: ["#3a2a22", "#1f1a24", "#a5522e", "#6b4428"][i % 4], peinado: ["corto", "trenzas", "remolino", "melena"][i % 4], cuerpo: { ropa: ["#d8c49a", "#b9c7a0", "#d0a890", "#b0bccb"][i % 4], banda: "#8a6a44", ribete: "#8a6a44", largo: 60 } }; });
function cabra(c, x, y, s = 1, o = {}) { // Amaltea: collar de flores y una paciencia infinita
  const m = Math.sin(c.t * 5) * 3; let g = [-100, -60, 50, 86].map(p => S.rect(p - 11, -100, 22, 100, "#efe6d2", 5, TINTA, 5) + S.rect(p - 11, -14, 22, 14, "#5a4634", 3, TINTA, 4)).join("");
  g += S.path("M-124,-150 q-36,-26 -20,-50 q24,10 34,34 z", "#efe6d2", TINTA, 5) + S.path("M-124,-170 C-134,-236 90,-240 104,-190 C116,-140 104,-84 60,-84 C0,-70 -110,-74 -124,-170 Z", "#efe6d2", TINTA, 7) + S.path("M-80,-90 q14,16 28,0 q14,16 28,0 q14,16 28,0", "none", "#cdbf9f", 6);
  g += S.path("M84,-160 L100,-280 C120,-326 206,-310 226,-262 C234,-232 200,-216 160,-216 L142,-150 Z", "#efe6d2", TINTA, 7) + S.path("M112,-300 C80,-350 60,-380 20,-372 M140,-310 C120,-366 90,-396 60,-398", "none", TINTA, 22) + S.path("M112,-300 C80,-350 60,-380 20,-372 M140,-310 C120,-366 90,-396 60,-398", "none", "#c9a878", 11);
  g += S.path("M104,-270 q-50,-6 -60,26 q36,16 62,-4 z", "#d8b0a0", TINTA, 5) + ojo(158, -274, 15, 16, { mirada: o.mirada || [0.3, 0], pupila: 7, piel: "#efe6d2", parpadeo: parpadeo(c.t, 6) }) + S.path(`M196,${-240 + m} q14,${6 - m} 26,-4`, "none", TINTA, 5) + S.path("M186,-216 l-2,44 l22,-40 z", "#d9ccb0", TINTA, 5);
  for (let i = 0; i < 5; i++) g += S.circ(92 + i * 15, -168 + i * 4 + (i % 2) * 8, 11, ["#ff8aa0", "#ffd95a", "#8ac0ff"][i % 3], TINTA, 4);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) scale(${o.flip ? -s : s},${s})`, `data-pj="amaltea"`);
}
function piedra(x, y, s = 1, manta = false, rot = 0) {
  let g = S.path("M-80,60 C-120,10 -84,-70 -20,-78 C50,-90 104,-30 92,30 C84,76 -40,90 -80,60 Z", "#8f8d96", TINTA, GROSOR) + S.path("M-40,-36 l18,16 l-6,22 M30,-30 l12,20", "none", "#6a6872", 5);
  if (manta) g += S.path("M-104,6 C-60,30 40,30 106,-6 C116,70 60,120 0,122 C-70,120 -112,70 -104,6 Z", "#d9c7a0", TINTA, GROSOR) + S.path("M-100,30 C-40,60 50,30 104,10 M-60,24 C-20,60 30,90 60,110", "none", "#a89468", 5);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) rotate(${U.f(rot)}) scale(${s})`);
}
function columna(x, y, h, w = 90, col = MARMOL, somb = "#d3cbb8") {
  let s = S.rect(x - w / 2, y - h, w, h, col, 0, TINTA, 6); for (const k of [-0.25, 0, 0.25]) s += S.rect(x + k * w - 4, y - h + 20, 8, h - 40, somb, 4);
  return s + S.rect(x - w * 0.72, y - h - 34, w * 1.44, 40, col, 6, TINTA, 6) + S.rect(x - w * 0.7, y - 26, w * 1.4, 30, col, 5, TINTA, 6);
}
function trono(x, y, s = 1, col = MARMOL) { return S.g(S.path("M-120,-90 L-130,-400 L0,-460 L130,-400 L120,-90 Z", col, TINTA, 8) + S.path("M-90,-120 L-98,-372 L0,-418 L98,-372 L90,-120 Z", CIELO_Z, TINTA, 5) + S.rect(-150, -130, 300, 130, col, 6, TINTA, 8) + S.rect(-170, -190, 44, 190, col, 6, TINTA, 7) + S.rect(126, -190, 44, 190, col, 6, TINTA, 7), `translate(${x},${y}) scale(${s})`); }
function lechuza(c, x, y, s = 1) { return S.g(S.path("M-40,0 C-60,-60 -44,-112 0,-112 C44,-112 60,-60 40,0 Z", "#a8794e", TINTA, 6) + S.path("M-20,-8 C-30,-50 30,-50 20,-8 Z", "#e2c79c", TINTA, 4) + S.path("M-38,-96 l-8,-30 l28,14 z M38,-96 l8,-30 l-28,14 z", "#a8794e", TINTA, 5) + S.circ(-17, -78, 19, "#fff", TINTA, 4) + S.circ(17, -78, 19, "#fff", TINTA, 4) + (parpadeo(c.t, 11) > 0.5 ? "" : S.circ(-15, -78, 8, TINTA) + S.circ(15, -78, 8, TINTA)) + S.path("M-6,-66 L0,-52 L6,-66 Z", ORO, TINTA, 3), `translate(${x},${y}) scale(${s})`); }
function tridente(x, y, s = 1) { const d = "M0,170 V-120 M-44,-150 V-90 Q-44,-60 0,-60 Q44,-60 44,-90 V-150 M0,-120 V-170"; return S.g(S.path(d, "none", TINTA, 24) + S.path(d, "none", "#4fc0c8", 12), `translate(${x},${y}) scale(${s})`); }
function cascoHades(x, y, s = 1) { return S.g(S.path("M-90,70 C-104,-70 -50,-104 0,-104 C50,-104 104,-70 90,70 L50,70 L44,-4 L14,-4 L10,40 L-10,40 L-14,-4 L-44,-4 L-50,70 Z", "#4a4660", TINTA, 7) + S.path("M0,-104 V-14", "none", "#8a7ac0", 8), `translate(${x},${y}) scale(${s})`); }
function hacha(x, y, s = 1, rot = 0) { return S.g(S.rect(-9, -170, 18, 240, "#8a5a34", 6, TINTA, 5) + S.path("M6,-160 C60,-190 96,-150 98,-110 C96,-76 60,-50 6,-84 Z", "#c5ccd6", TINTA, 6), `translate(${x},${y}) rotate(${rot}) scale(${s})`); }
function lanza(x, y, s = 1) { return S.g(S.rect(-6, -300, 12, 460, "#8a5a34", 4, TINTA, 5) + S.path("M0,-380 L24,-300 L0,-284 L-24,-300 Z", "#dfe4ea", TINTA, 5), `translate(${x},${y}) scale(${s})`); }
function mosca(c, x, y, s = 1) { const a = Math.sin(c.t * 60) * 20; return S.g(S.g(S.elip(-22, -20, 24, 12, "#dff2ff", TINTA, 3), `rotate(${a})`) + S.g(S.elip(22, -20, 24, 12, "#dff2ff", TINTA, 3), `rotate(${-a})`) + S.elip(0, 0, 20, 26, "#2f9a96", TINTA, 5) + S.circ(0, -26, 14, "#231a2c", TINTA, 3) + S.circ(-6, -28, 4, "#fff") + S.circ(6, -28, 4, "#fff"), `translate(${U.f(x)},${U.f(y)}) scale(${s})`); }
function copa(x, y, s = 1, col = "#7ac06a") { return S.g(S.path("M-44,-90 L44,-90 C44,-40 24,-26 8,-22 L8,-6 L30,4 H-30 L-8,-6 L-8,-22 C-24,-26 -44,-40 -44,-90 Z", ORO, TINTA, 6) + S.elip(0, -90, 44, 12, col, TINTA, 5), `translate(${x},${y}) scale(${s})`); }
function oleaje(t, y, col) { let d = `M-300,${y}`; for (let i = 0; i < 17; i++) d += ` q75,${U.f(-34 + Math.sin(t * 2 + i) * 14)} 150,0`; return S.path(d + " V1400 H-300 Z", col, TINTA, 6); }
// ----------------------------------------------------------------------------------- decorados
definirFondo("olimpo", o => {
  let s = S.rect(-300, -300, W + 600, H + 600, o.tormenta ? "#4a5470" : "url(#gDorado)");
  s += F.nube(60, 250, 1.8, o.tormenta ? "#6a7592" : "#fff", 0.85) + F.nube(1350, 170, 2.1, o.tormenta ? "#6a7592" : "#fff", 0.85) + F.nube(760, 110, 1.4, o.tormenta ? "#6a7592" : "#fff", 0.7);
  for (const x of [110, 420, 1500, 1810]) s += columna(x, 850, 620, 100);
  s += S.rect(-300, 150, 860, 70, MARMOL, 6, TINTA, 7) + S.rect(1390, 150, 860, 70, MARMOL, 6, TINTA, 7) + F.suelo(840, "#e6dcc6");
  for (let i = 0; i < 14; i++) s += S.path(`M${-200 + i * 180},848 L${-420 + i * 230},1300`, "none", "#cdc0a4", 4);
  return s + (o.trono === false ? "" : trono(960, 880, 1.0));
});
definirFondo("palacioC", () => { let s = S.rect(-300, -300, W + 600, H + 600, "url(#gCronos)"); for (const x of [90, 430, 1490, 1830]) s += columna(x, 850, 900, 120, "#4d3f66", "#392e4e"); s += F.suelo(840, "#33284a"); for (const x of [260, 1660]) s += S.path(`M${x - 40},560 h80 l-16,50 h-48 z`, "#8a6a3a", TINTA, 6) + S.path(`M${x - 30},560 q-10,-50 14,-70 q0,-30 22,-56 q0,40 22,64 q10,30 -4,62 z`, "#a86af0", TINTA, 5); return s; });
definirFondo("cuevaC", () => S.rect(-300, -300, W + 600, H + 600, "#4a3a40") + S.path("M420,840 C360,420 620,120 1000,130 C1400,140 1600,460 1520,840 Z", "url(#gEgeo)", TINTA, 8) + S.path("M480,720 q240,-30 480,0 t560,0 V840 H440 Z", "#2f86b8", TINTA, 5) + S.path("M1180,720 q80,-120 170,-60 q60,20 90,60 z", "#7fae62", TINTA, 5) + S.path("M600,-300 L640,190 L690,-300 Z M1000,-300 L1050,240 L1110,-300 Z M1330,-300 L1360,250 L1420,-300 Z", "#5d4a50", TINTA, 6) + F.suelo(836, "#7a6250"));
definirFondo("prado", o => S.rect(-300, -300, W + 600, H + 600, o.tormenta ? "#4a5470" : "url(#gEgeo)") + S.path("M-300,640 L300,330 L760,620 L1260,250 L1760,600 L2220,420 V900 H-300 Z", "#8fa9b8", TINTA, 5) + S.path("M1260,250 L1150,332 L1220,320 L1270,356 L1330,322 L1370,328 Z", "#fff") + S.path("M-300,740 C300,680 900,760 1400,710 C1800,680 2100,740 2220,720 V1400 H-300 Z", "#9dbb62", TINTA, 6) + [180, 560, 1420, 1780].map((x, i) => S.rect(x - 12, 720 + (i % 2) * 30, 24, 70, "#7a5a3c", 4, TINTA, 5) + S.circ(x, 690 + (i % 2) * 30, 62, "#6f8f4a", TINTA, 6) + S.circ(x - 44, 714 + (i % 2) * 30, 40, "#7d9f55", TINTA, 5)).join("") + S.path("M-300,900 C400,860 1200,930 2220,880 V1400 H-300 Z", "#b7cf78"));
definirFondo("guerra", () => S.rect(-300, -300, W + 600, H + 600, "url(#gGuerra)") + F.nube(100, 160, 2.4, "#33294a", 0.9) + F.nube(1200, 110, 2.8, "#33294a", 0.9) + S.path("M-300,760 L160,380 L520,720 L900,300 L1340,730 L1700,400 L2220,760 V1000 H-300 Z", "#3a2a42", TINTA, 6) + F.suelo(840, "#6a4238"));
definirFondo("tripa", () => { let s = S.rect(-300, -300, W + 600, H + 600, "url(#gTripa)"); for (let i = 0; i < 7; i++) s += S.path(`M${-300},${60 + i * 130} q300,${i % 2 ? 60 : -60} 700,0 t700,0 t700,0`, "none", "#a84a60", 14, `opacity="0.5"`); return s + S.path("M-300,900 C300,840 700,940 1100,890 C1500,850 1900,920 2220,880 V1400 H-300 Z", "#a9c04a", TINTA, 6) + [200, 700, 1300, 1700].map((x, i) => S.circ(x, 950 + (i % 2) * 40, 20 + i * 4, "#c9dc6a", TINTA, 4)).join(""); });
definirFondo("tartaro", () => S.rect(-300, -300, W + 600, H + 600, "#1b1426") + S.path("M-300,-300 H2220 V120 L1900,300 L1640,90 L1300,260 L960,60 L640,270 L320,100 L60,320 L-300,120 Z", "#35283f", TINTA, 7) + F.suelo(840, "#3f2f3c") + S.circ(960, 900, 560, "url(#gFuego)", "none", 0, `opacity="0.5"`));
definirFondo("aldeaG", () => {
  let s = S.rect(-300, -300, W + 600, H + 600, "#3b4458") + F.nube(150, 120, 2.6, "#59647c") + F.nube(900, 60, 3, "#4d576d") + F.nube(1500, 160, 2.6, "#59647c");
  s += S.path("M-300,700 C200,600 700,660 1100,610 C1500,570 1900,650 2220,620 V1400 H-300 Z", "#2b5f86", TINTA, 6) + S.path("M-300,780 C200,700 700,780 1000,740 C1400,700 1800,770 2220,730 V1400 H-300 Z", "#7f9a5c", TINTA, 6);
  for (const [x, y, w, h, cup] of [[60, 860, 260, 230, 0], [350, 850, 230, 300, 1], [600, 880, 250, 190, 0], [1240, 870, 250, 210, 0], [1500, 850, 230, 310, 1], [1750, 870, 270, 220, 0]]) {
    s += (cup ? S.path(`M${x + 20},${y - h} a${w / 2 - 20},${w / 2 - 20} 0 0 1 ${w - 40},0 Z`, "#3f7fc0", TINTA, 6) : "") + S.rect(x, y - h, w, h, "#e6e8ee", 6, TINTA, 7) + S.path(`M${x + w / 2 - 30},${y} v-80 a30,30 0 0 1 60,0 v80 Z`, "#3f7fc0", TINTA, 5);
    for (const k of [0.22, 0.78]) s += S.rect(x + w * k - 22, y - h + 34, 44, 50, "#ffd98a", 4, TINTA, 5);
  }
  return s + S.path("M-300,870 C300,840 900,900 1300,860 C1700,830 2000,880 2220,860 V1400 H-300 Z", "#a9b98a", TINTA, 6);
});
