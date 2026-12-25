/* Reparto, decorados y piezas de Navidad (diseños propios sobre la figura popular de Papá Noel).
 * Nico (bebé, niño, joven, viejo), Lía (niña, joven, abuela), Vera, duendes, el reno Ramón y el perro Croqueta. */
"use strict";
const GRANATE = "#b3262e", GRANATE_OSC = "#8a1a22", LANA = "#f6f1e4", PINO = "#2f6b4a", MOSTAZA = "#e3a72f", CIELOLANA = "#4f8fb8";

defs(`
  <linearGradient id="gPolar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1230"/><stop offset="0.6" stop-color="#1f3565"/><stop offset="1" stop-color="#3f6a94"/></linearGradient>
  <linearGradient id="gNieve" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eaf3fb"/><stop offset="1" stop-color="#b9d0e6"/></linearGradient>
  <radialGradient id="gFuego" cx="50%" cy="60%" r="60%"><stop offset="0" stop-color="#ffb84d" stop-opacity="0.75"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>
  <pattern id="pLadrillo" width="160" height="100" patternUnits="userSpaceOnUse"><rect width="160" height="100" fill="#8d4a3c"/><path d="M0,0 H160 M0,50 H160 M0,0 V50 M80,50 V100" stroke="#5e2d26" stroke-width="7"/></pattern>
  <pattern id="pPapelPared" width="120" height="120" patternUnits="userSpaceOnUse"><rect width="120" height="120" fill="#3f5f63"/><path d="M60,34 l8,16 l-16,0 z M60,46 l12,20 l-24,0 z" fill="#4c7074"/></pattern>
`);

// ----------------------------------------------------------------------------------- cabezas
function cabezaNav(o, h) {
  const cara = o.cara || {}, bl = cara.dormido ? 1 : parpadeo(o.t || 0, o.semilla || 1);
  const pelo = h.pelo; let s = "";
  // detrás de la cara
  if (h.peinado === "trenzas") for (const k of [-1, 1]) for (let i = 0; i < 3; i++) s += S.circ(k * (84 + i * 7), -64 + i * 30, 19 - i * 2, pelo, TINTA, 5);
  if (h.peinado === "melena" || h.peinado === "rizosV") s += S.path("M-88,-120 C-96,-196 -46,-214 0,-214 C46,-214 96,-196 88,-120 L94,-34 C60,-16 -60,-16 -94,-34 Z", pelo, TINTA, GROSOR);
  if (h.peinado === "mono") s += S.circ(0, -214, 36, pelo, TINTA, GROSOR);
  if (h.duende) for (const k of [-1, 1]) s += S.path(`M${k * 68},-120 L${k * 130},-146 C${k * 122},-104 ${k * 98},-78 ${k * 68},-84 Z`, h.piel, TINTA, GROSOR);
  else s += S.elip(-80, -100, 13, 19, h.piel, TINTA, GROSOR) + S.elip(80, -100, 13, 19, h.piel, TINTA, GROSOR);
  // cara
  s += S.path("M-80,-112 C-82,-172 -46,-194 0,-194 C46,-194 82,-172 80,-112 C80,-52 44,-14 0,-14 C-44,-14 -80,-52 -80,-112 Z", h.piel, TINTA, GROSOR);
  s += S.elip(-50, -72, 16, 10, "#e8716a", "none", 0, `opacity="${h.frio ? 0.75 : 0.45}"`) + S.elip(50, -72, 16, 10, "#e8716a", "none", 0, `opacity="${h.frio ? 0.75 : 0.45}"`);
  // barba (debajo de la nariz)
  if (h.barba === "grande") {
    s += S.path("M-82,-104 C-62,-84 -46,-74 -24,-70 C-8,-66 8,-66 24,-70 C46,-74 62,-84 82,-104 C98,-50 80,4 46,14 C40,36 16,46 0,62 C-16,46 -40,36 -46,14 C-80,4 -98,-50 -82,-104 Z", pelo, TINTA, GROSOR);
    s += S.path("M-54,-34 C-50,-14 -40,-2 -30,2 M54,-34 C50,-14 40,-2 30,2 M-10,14 C-6,26 0,32 4,40", "none", h.peloSombra, 5);
  }
  if (h.barba === "corta") s += S.path("M-80,-96 C-58,-66 -34,-68 0,-68 C34,-68 58,-66 80,-96 C80,-40 44,-4 0,-4 C-44,-4 -80,-40 -80,-96 Z", h.peloBarba || pelo, TINTA, GROSOR);
  // ojos y cejas
  const mir = cara.mirada || [0, 0], er = h.nino ? 18 : 14;
  const oo = { apertura: cara.apertura === undefined ? 1 : cara.apertura, parpadeo: bl, mirada: mir, piel: h.piel, pupila: h.nino ? 11 : 8.5, parpado: cara.parpado || 0, brillo2: h.nino };
  if (cara.feliz) s += S.path("M-46,-104 q16,-20 32,0 M14,-104 q16,-20 32,0", "none", TINTA, 7);
  else s += ojo(-30, -108, er, er + 2, oo) + ojo(30, -108, er, er + 2, oo);
  const ca = cara.ceja || 0, gc = h.barba === "grande" ? 13 : (h.nino ? 6 : 8), cc = h.colorCeja || pelo;
  if (gc === 13) s += ceja(-31, -139, 38, ca, 18, TINTA) + ceja(31, -139, 38, -ca, 18, TINTA);
  s += ceja(-31, -139, 36, ca, gc, cc) + ceja(31, -139, 36, -ca, gc, cc);
  if (h.arrugas) s += S.path("M-58,-92 q-8,6 -10,14 M58,-92 q8,6 10,14", "none", h.sombra, 4);
  // boca / bigote / nariz
  if (h.barba === "grande" || h.barba === "corta") {
    s += boca(cara.boca || "sonrisaLeve", 0, -40, 28);
    s += S.path("M0,-66 C-20,-78 -48,-70 -62,-48 C-44,-44 -16,-44 0,-56 C16,-44 44,-44 62,-48 C48,-70 20,-78 0,-66 Z", h.peloBarba || pelo, TINTA, 5);
  } else s += boca(cara.boca || "sonrisaLeve", 0, -46, h.nino ? 26 : 28);
  s += h.barba === "grande" ? S.elip(0, -84, 19, 15, h.nariz || "#e5877c", TINTA, 5) : S.path("M-7,-78 q8,9 15,0", "none", h.sombra, 6);
  if (h.pecas) for (const [x, y] of [[-48, -84], [-40, -78], [-56, -76], [48, -84], [40, -78], [56, -76]]) s += S.circ(x, y, 3, h.sombra);
  if (h.gafas) s += S.circ(-30, -106, 25, "#fff", "none", 0, `opacity="0.18"`) + S.circ(30, -106, 25, "#fff", "none", 0, `opacity="0.18"`) + S.circ(-30, -106, 25, "none", h.gafas, 5) + S.circ(30, -106, 25, "none", h.gafas, 5) + S.path("M-6,-108 q6,-6 12,0", "none", h.gafas, 5);
  // pelo por delante
  const copete = "M-84,-116 C-92,-190 -44,-212 0,-212 C48,-212 92,-190 84,-116 C74,-140 66,-154 50,-162 C24,-150 -16,-148 -52,-162 C-66,-152 -76,-138 -84,-116 Z";
  if (["trenzas", "melena", "mono", "corto"].includes(h.peinado)) s += S.path(copete, pelo, TINTA, GROSOR);
  if (h.peinado === "remolino") s += S.path(copete, pelo, TINTA, GROSOR) + S.path("M-12,-206 C-30,-244 14,-258 22,-232 C10,-238 4,-226 16,-206 Z", pelo, TINTA, 5);
  if (h.peinado === "mechon") s += S.path("M-14,-190 C-30,-226 18,-240 24,-212 C12,-218 6,-206 14,-190 Z", pelo, TINTA, 5);
  // gorro de lana con parche y borla
  if (h.gorro) {
    const v = Math.sin((o.t || 0) * 2.1) * 6, col = h.gorro;
    s += S.path(`M-82,-150 C-78,-226 -20,-262 42,-246 C94,-232 ${U.f(124 + v)},-190 ${U.f(122 + v)},-150 C104,-178 92,-186 76,-188 L82,-150 Z`, col, TINTA, GROSOR);
    s += S.path("M-30,-222 l34,-8 l6,30 l-34,8 z", h.parche || MOSTAZA, TINTA, 4) + S.path("M-34,-212 l8,-2 M-4,-198 l10,-2", "none", TINTA, 3);
    s += S.circ(122 + v, -140, 21, LANA, TINTA, 5);
    s += S.rect(-96, -170, 192, 36, LANA, 17, TINTA, GROSOR);
    for (let i = 0; i < 6; i++) s += S.path(`M${-70 + i * 28},-162 v20`, "none", "#d6cdb8", 4);
  }
  if (cara.sudor) s += S.path("M66,-150 q-10,16 0,22 q10,-6 0,-22z", "#8fd3ff", TINTA, 3);
  if (cara.lagrima) s += S.path("M-34,-88 q-9,20 0,27 q9,-7 0,-27z", "#8fd3ff", TINTA, 3);
  if (cara.hollin) for (const [x, y, r] of [[-52, -120, 12], [44, -88, 9], [22, -166, 10], [-20, -78, 7]]) s += S.circ(x, y, r, "#2a2630", "none", 0, `opacity="0.55"`);
  if (cara.migas) for (const [x, y] of [[-26, -30], [18, -22], [34, -36], [-6, -14]]) s += S.circ(x, y, 4, "#c98a4a", TINTA, 2);
  return s;
}
// ----------------------------------------------------------------------------------- cuerpo
function torsoNav(o, geo, c) {
  const P0 = geo.P, cy = geo.cuello[1], hy = geo.cadY, y0 = geo.hombros[0][1] - 10;
  const sw = P0.hombroAncho + 8, hw = P0.caderaAncho + 14, b = c.barriga || 0, bajo = c.largo || 10;
  const d = `M${-sw},${U.f(y0 + 8)} Q${-sw},${U.f(cy + 4)} ${-sw + 24},${U.f(cy + 2)} L${sw - 24},${U.f(cy + 2)} Q${sw},${U.f(cy + 4)} ${sw},${U.f(y0 + 8)} C${sw + b},${U.f(hy - 90)} ${sw + b},${U.f(hy - 20)} ${hw + b * 0.5 + bajo * 0.2},${U.f(hy + bajo)} L${-hw - b * 0.5 - bajo * 0.2},${U.f(hy + bajo)} C${-sw - b},${U.f(hy - 20)} ${-sw - b},${U.f(hy - 90)} ${-sw},${U.f(y0 + 8)} Z`;
  let s = S.path(d, c.ropa, TINTA, GROSOR);
  if (c.traje) {
    s += S.path(`M0,${U.f(cy + 8)} L0,${U.f(hy + bajo - 6)}`, "none", LANA, 24);
    for (const k of [0.25, 0.48]) s += S.circ(0, U.lerp(cy, hy + bajo, k), 8, MOSTAZA, TINTA, 4);
    s += S.rect(-hw - b * 0.5 - bajo * 0.2 - 8, hy + bajo - 16, 2 * (hw + b * 0.5 + bajo * 0.2 + 8), 28, LANA, 13, TINTA, GROSOR);
    const cin = hy - 22, cw = sw + b * 0.72; // cinturón de cuerda con llave
    s += S.path(`M${-cw},${cin} Q0,${cin + 20} ${cw},${cin}`, "none", TINTA, 22) + S.path(`M${-cw + 4},${cin} Q0,${cin + 20} ${cw - 4},${cin}`, "none", "#c99a5b", 12);
    s += S.circ(34, cin + 28, 11, "none", MOSTAZA, 6) + S.path(`M34,${cin + 39} v26 h10 M34,${cin + 54} h8`, "none", MOSTAZA, 6);
    s += S.path(`M${-sw + 8},${hy - 92} l34,-6 l4,32 l-34,6 z`, PINO, TINTA, 4);
  } else {
    if (c.rayas) for (let y = cy + 30; y < hy; y += 34) s += S.path(`M${-sw + 4},${U.f(y)} L${sw - 4},${U.f(y)}`, "none", c.rayas, 11);
    if (c.peto) s += S.path(`M${-sw * 0.55},${U.f(cy + 44)} L${sw * 0.55},${U.f(cy + 44)} L${hw},${U.f(hy + bajo)} L${-hw},${U.f(hy + bajo)} Z M${-sw * 0.5},${U.f(cy + 44)} L${-sw * 0.6},${U.f(cy + 6)} M${sw * 0.5},${U.f(cy + 44)} L${sw * 0.6},${U.f(cy + 6)}`, c.peto, TINTA, 5);
    s += S.path(d, "none", TINTA, GROSOR);
  }
  return s;
}
function bufanda(geo, col, fleco = "#fff") {
  const y = geo.cuello[1];
  return S.path(`M20,${y} L44,${y + 74} L14,${y + 80} L-2,${y} Z`, col, TINTA, 5) + S.path(`M20,${y + 76} v12 M34,${y + 74} v12`, "none", fleco, 4) + S.rect(-46, y - 16, 92, 30, col, 15, TINTA, 5);
}
PROP.ninoN = Object.assign({}, PROP.nino, { torso: 86 });
PROP.duende = Object.assign({}, PROP.nino, { cadera: 70, muslo: 35, pierna: 35, torso: 74, cabeza: 0.72 });
PROP.noel = Object.assign({}, PROP.robusto, { cadera: 128, muslo: 64, pierna: 62, hombroAncho: 62, grosorBrazo: 34, grosorPierna: 40, cabeza: 1.04, mano: 18 });
PROP.abuela = Object.assign({}, PROP.adulta, { cadera: 128, muslo: 64, pierna: 62, torso: 132 });
function hacerNav(id, base) {
  return (o) => {
    const h = base(o || {});
    const cu = h.cuerpo;
    return figura(Object.assign({ id, semilla: id.length * 3 }, o, {
      prop: PROP[h.prop],
      traje: { piel: cu.guantes || h.piel, pielSombra: h.sombra, manga: cu.manga || cu.ropa, pantalon: cu.pantalon, zapato: cu.zapato || "#3a2a22", suela: "#e9e2d2" },
      cabeza: () => cabezaNav(o, h),
      torso: (o2, geo) => torsoNav(o, geo, cu),
      cuello: (o2, geo) => (o.sinBufanda || !cu.bufanda) ? "" : (h.barba === "grande" ? "" : bufanda(geo, cu.bufanda)),
      objeto: (o2, geo) => { const m = geo.brazos[1][2]; return typeof o.lleva === "function" ? S.g(o.lleva(), `translate(${U.f(m[0])},${U.f(m[1])})${o.flip ? " scale(-1,1)" : ""}`) : ""; },
    }));
  };
}
const PIEL_N = "#f1c7a5", SOMBRA_N = "#cf9874", PIEL_L = "#a86d48", SOMBRA_L = "#83502f";
const nicoF = hacerNav("nico", (o) => {
  const e = o.edad || "viejo", piel = PIEL_N, sombra = SOMBRA_N;
  if (e === "nino") return { prop: "ninoN", nino: true, frio: true, piel, sombra, pelo: "#c8743a", peinado: "remolino", barba: null, cuerpo: { ropa: PINO, pantalon: "#5a4634", bufanda: o.sinBufanda ? null : GRANATE } };
  const color = o.traje || "rojo", ropa = color === "blanco" ? "#f3efe6" : color === "rosa" ? "#f29aa4" : GRANATE;
  if (e === "joven") return { prop: "robusto", frio: true, piel, sombra, pelo: "#c8743a", peinado: o.gorro ? null : "remolino", barba: "corta", gorro: o.gorro ? ropa : null, cuerpo: { ropa, traje: true, barriga: 8, largo: 30, pantalon: color === "rojo" ? GRANATE_OSC : ropa, zapato: "#3a2a22", guantes: PINO } };
  return { prop: "noel", frio: true, arrugas: true, piel, sombra, pelo: "#fbfaf5", peloSombra: "#d5d8dc", colorCeja: "#fbfaf5", peinado: "mechon", barba: "grande", gorro: o.gorro === false ? null : GRANATE,
    cuerpo: { ropa: GRANATE, traje: true, barriga: 40, largo: 40, pantalon: GRANATE_OSC, zapato: "#3a2a22", guantes: PINO } };
});
const liaF = hacerNav("lia", (o) => {
  const e = o.edad || "vieja", piel = PIEL_L, sombra = SOMBRA_L;
  if (e === "nina") return { prop: "ninoN", nino: true, piel, sombra, pelo: "#2c1d1a", peinado: "trenzas", cuerpo: { ropa: MOSTAZA, pantalon: "#3d5570", bufanda: o.bufandaRoja ? GRANATE : null, largo: 26 } };
  if (e === "joven") return { prop: "adulta", piel, sombra, pelo: "#2c1d1a", peinado: "trenzas", gafas: null, cuerpo: { ropa: MOSTAZA, pantalon: "#3d5570", bufanda: o.bufandaRoja ? GRANATE : null, largo: 46 } };
  return { prop: "abuela", arrugas: true, piel, sombra, pelo: "#d9d6d2", colorCeja: "#d9d6d2", peinado: "mono", gafas: "#8a5a2a", cuerpo: { ropa: MOSTAZA, pantalon: "#6a5a7a", bufanda: o.bufandaRoja ? GRANATE : null, largo: 54, zapato: "#d98aa0" } };
});
const veraF = hacerNav("vera", () => ({ prop: "ninoN", nino: true, piel: "#b97c54", sombra: "#8f5937", pelo: "#3a211b", peinado: "melena", pecas: true, cuerpo: { ropa: CIELOLANA, rayas: "#e8f2f8", pantalon: CIELOLANA, zapato: "#e8f2f8" } }));
const ninoF = hacerNav("nino", (o) => { const i = o.n || 0, p = ["#f1c7a5", "#8a5636", "#d9a06f", "#f3d3b6"][i % 4]; return { prop: "ninoN", nino: true, piel: p, sombra: "#8f5937", pelo: ["#6b4428", "#1f1a1c", "#3a2a22", "#d9a84a"][i % 4], peinado: ["corto", "trenzas", "remolino", "melena"][i % 4], cuerpo: { ropa: ["#d96a4a", "#5a9a6a", "#8a6ab0", "#4a88b0"][i % 4], pantalon: "#44506a" } }; });
const duendeF = hacerNav("duende", (o) => { const i = o.n || 0; return { prop: "duende", duende: true, piel: ["#e9bd94", "#9c6a45", "#cf9668", "#f0cdb0"][i % 4], sombra: "#a5704a", pelo: ["#3a2a22", "#c8743a", "#e8d08a", "#55402f"][i % 4], peinado: "corto", gafas: i % 4 === 0 ? "#333" : null, gorro: [PINO, "#6a4c93", CIELOLANA, "#c9702f"][i % 4], cuerpo: { ropa: [PINO, "#6a4c93", CIELOLANA, "#c9702f"][i % 4], peto: "#c9a878", pantalon: "#5a4634" } }; });

// bebé Nico envuelto en una manta a cuadros
function bebeNico(c, x, y, s = 1, cara = {}, o = {}) {
  const h = { nino: true, frio: true, piel: PIEL_N, sombra: SOMBRA_N, pelo: "#c8743a", peinado: "mechon", barba: null };
  Object.assign(h, o);
  const col = o.manta || PINO, cu = "#e8dcb8";
  // detrás: capucha de la manta alrededor de la cabeza; delante: cuerpo envuelto que tapa la barbilla
  const capucha = S.path("M-104,10 C-134,-70 -118,-150 -78,-178 C-40,-204 40,-204 78,-178 C118,-150 134,-70 104,10 Z", col, TINTA, GROSOR);
  let cuerpo = S.path("M-112,-34 C-70,-14 -34,-26 0,-26 C34,-26 70,-14 112,-34 C142,50 98,190 0,202 C-98,190 -142,50 -112,-34 Z", col, TINTA, GROSOR);
  cuerpo += S.path("M-118,52 C-40,84 40,84 118,52 M-100,118 C-40,148 40,148 100,118 M-36,-18 C-42,60 -34,140 -24,192 M40,-18 C46,60 38,140 26,192", "none", cu, 6);
  cuerpo += S.path("M-112,-34 C-60,-6 10,10 62,74 C84,40 104,6 112,-34 C70,-14 34,-26 0,-26 C-34,-26 -70,-14 -112,-34 Z", col, TINTA, 5) + S.path("M-92,-16 C-40,4 20,20 62,58", "none", cu, 5);
  let cesta = ""; // moisés de mimbre apoyado en el suelo
  if (o.cesta !== false) {
    cesta = S.elip(0, 236, 190, 18, "#000", "none", 0, `opacity="0.22"`) + S.path("M-176,104 C-172,190 -150,236 -116,236 L116,236 C150,236 172,190 176,104 Z", "#c99a5b", TINTA, GROSOR);
    for (let f = 0; f < 3; f++) for (let i = 0; i < 9 - f; i++) cesta += S.path(`M${-140 + f * 14 + i * 34},${146 + f * 30} q12,-12 24,0`, "none", "#9a6e38", 5);
    cesta += S.rect(-188, 88, 376, 34, "#f6f1e4", 17, TINTA, GROSOR);
  }
  return S.g(capucha + S.g(cabezaNav({ t: c.t, cara }, h), "", `class="cabeza"`) + cuerpo + cesta, `translate(${x},${y}) scale(${s})`, `data-pj="nico"`);
}
// ----------------------------------------------------------------------------------- animales
function reno(c, x, y, s = 1, o = {}) { // Ramón: larguirucho, flequillo y ojos de preocupación
  const t = c.t + (o.fase || 0), v = o.vuela ? Math.sin(t * 7) : (o.anda ? Math.sin(t * 9) : 0), col = o.color || "#9a6a45", osc = "#6e4a30";
  let g = "";
  const pata = (px, a) => { const r = punto([px, -150], a, 76), q = punto(r, a * 0.3 - (o.vuela ? 40 : 0), 74); return S.trazo(`M${px},-150 L${U.f(r[0])},${U.f(r[1])} L${U.f(q[0])},${U.f(q[1])}`, col, 18, TINTA, 5) + S.circ(q[0], q[1], 13, "#33231b", TINTA, 4); };
  g += pata(-84, v * 28 - 4) + pata(70, -v * 28 + 4);
  g += S.path("M-128,-214 q-36,-26 -26,-52 q26,10 38,34 z", LANA, TINTA, 5);
  g += S.path("M-130,-190 C-136,-256 -60,-258 0,-250 C40,-248 70,-280 84,-330 L142,-322 C142,-250 128,-150 60,-138 C0,-128 -120,-124 -130,-190 Z", col, TINTA, GROSOR);
  g += pata(-108, -v * 30 + 2) + pata(48, v * 30 - 2);
  if (o.arnes !== false) g += S.path("M58,-262 C84,-240 118,-238 138,-252", "none", TINTA, 24) + S.path("M58,-262 C84,-240 118,-238 138,-252", "none", GRANATE, 14) + S.circ(98, -236, 12, MOSTAZA, TINTA, 4);
  const cab = S.path("M-6,-60 C-60,-90 -40,-140 -70,-170 M-46,-116 L-86,-122 M-58,-146 L-34,-176", "none", TINTA, 20) + S.path("M34,-60 C80,-90 66,-140 96,-170 M76,-116 L114,-122 M84,-146 L62,-176", "none", TINTA, 20) +
    S.path("M-6,-60 C-60,-90 -40,-140 -70,-170 M-46,-116 L-86,-122 M-58,-146 L-34,-176", "none", "#d8b98a", 10) + S.path("M34,-60 C80,-90 66,-140 96,-170 M76,-116 L114,-122 M84,-146 L62,-176", "none", "#d8b98a", 10) +
    S.path("M-32,-34 C-70,-54 -84,-36 -86,-18 C-64,-10 -46,-14 -32,-20 Z", col, TINTA, 5) + S.path("M-36,-20 C-40,-74 70,-76 66,-20 C68,6 100,12 104,38 C104,70 40,74 14,56 C-14,42 -32,20 -36,-20 Z", col, TINTA, GROSOR) +
    S.path("M56,24 C80,14 106,20 106,42 C104,68 56,70 44,54 C38,42 44,30 56,24 Z", "#d9b18a", TINTA, 4) + S.elip(90, 28, 14, 10, "#33231b", TINTA, 4) +
    ojo(-2, -20, 15, 18, { apertura: o.apertura === undefined ? 1 : o.apertura, parpadeo: parpadeo(t, 4), mirada: o.mirada || [0.3, 0.4], piel: col, pupila: 8 }) + ojo(36, -20, 15, 18, { apertura: o.apertura === undefined ? 1 : o.apertura, parpadeo: parpadeo(t, 4), mirada: o.mirada || [0.3, 0.4], piel: col, pupila: 8 }) +
    ceja(-4, -46, 26, o.miedo === false ? 0 : -22, 6) + ceja(38, -46, 26, o.miedo === false ? 0 : 22, 6) + (o.miedo === false ? S.path("M56,52 q18,10 34,-2", "none", TINTA, 5) : S.path("M56,58 q9,-7 17,0 t17,0", "none", TINTA, 5)) +
    S.path("M-10,-66 q10,-26 24,-8 q12,-20 24,6 q-8,20 -22,8 q-14,14 -26,-6 z", osc, TINTA, 4);
  g += S.g(cab, `translate(112,-350) rotate(${U.f(Math.sin(t * 2) * 2)})`, `class="cabeza"`);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) rotate(${o.rot || 0}) scale(${o.flip ? -s : s},${s})`, `data-pj="ramon"`);
}
function perro(c, x, y, s = 1, o = {}) { // Croqueta: salchicha con mancha en el ojo
  const cola = Math.sin(c.t * (o.contento ? 18 : 4)) * (o.contento ? 26 : 8);
  let g = S.g(S.path("M0,0 q-30,-20 -34,-56", "none", TINTA, 18) + S.path("M0,0 q-30,-20 -34,-56", "none", "#d08a4a", 8), `translate(-120,-70) rotate(${U.f(cola)})`);
  for (const px of [-96, -66, 60, 92]) g += S.rect(px - 11, -40, 22, 42, "#d08a4a", 8, TINTA, 5);
  g += S.rect(-128, -106, 250, 74, "#d08a4a", 37, TINTA, GROSOR);
  g += S.path("M84,-100 C70,-180 180,-190 190,-130 C214,-126 226,-112 220,-96 C200,-76 100,-70 84,-100 Z", "#d08a4a", TINTA, GROSOR) + S.circ(142, -136, 20, "#f4e3c8") + ojo(142, -136, 10, 11, { mirada: o.mirada || [0, -0.8], pupila: 6, piel: "#f4e3c8", parpadeo: parpadeo(c.t, 9) });
  g += S.elip(216, -112, 10, 8, "#2a1c18", TINTA, 3) + S.path("M100,-146 C66,-150 62,-96 82,-84 C104,-92 112,-122 100,-146 Z", "#9a5c2c", TINTA, 5);
  if (o.ladra) g += S.path("M184,-98 q14,22 34,6", "#7a2235", TINTA, 5);
  return S.g(g, `translate(${x},${y}) scale(${o.flip ? -s : s},${s})`, `data-pj="perro"`);
}
// ----------------------------------------------------------------------------------- objetos
function caballito(x, y, s = 1, rot = 0, viejo = false) { // el caballo de madera que parece una patata
  let g = "";
  for (const [px, L] of [[-44, 40], [-18, 32], [22, 42], [48, 30]]) g += S.rect(px - 7, 20, 14, L, "#b57a45", 5, TINTA, 5);
  g += S.path("M-74,0 C-84,-44 -20,-56 10,-44 C22,-78 74,-86 86,-52 C92,-30 70,-20 62,-8 C70,34 -62,46 -74,0 Z", viejo ? "#a8713f" : "#cf9257", TINTA, GROSOR);
  g += S.circ(62, -52, 6, TINTA) + S.path("M34,-74 l-8,-20 l18,8 z", "#b57a45", TINTA, 4) + S.path("M8,-46 q-10,10 -16,-2 q-10,12 -18,0", "none", GRANATE, 8) + S.path("M-74,-6 q-24,4 -22,26", "none", GRANATE, 8);
  g += S.path("M-46,4 q20,8 40,2 M-30,20 q24,6 50,-2", "none", "#8a5a2e", 4);
  if (viejo) g += S.path("M-54,-24 l12,14 l-6,10", "none", "#5e3a1c", 4);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) rotate(${rot}) scale(${s})`);
}
function regalo(x, y, w = 110, h = 90, col = GRANATE, cinta = MOSTAZA, rot = 0) {
  return S.g(S.rect(-w / 2, -h, w, h, col, 6, TINTA, 6) + S.rect(-9, -h, 18, h, cinta, 0, TINTA, 3) + S.path(`M0,${-h} C-46,${-h - 44} -56,${-h + 4} 0,${-h} C46,${-h - 44} 56,${-h + 4} 0,${-h} Z`, cinta, TINTA, 5), `translate(${U.f(x)},${U.f(y)}) rotate(${rot})`);
}
const COL_REG = [GRANATE, PINO, CIELOLANA, "#6a4c93", "#c9702f"];
function montonRegalos(x, y, n, sem = 0) { let s = ""; for (let i = 0; i < n; i++) s += regalo(x + (i % 5) * 104 - 200 + U.azar(i + sem) * 24, y - Math.floor(i / 5) * 78, 88 + U.azar(i * 3 + sem) * 30, 62 + U.azar(i * 5 + sem) * 30, COL_REG[i % 5], i % 2 ? LANA : MOSTAZA); return s; }
function saco(x, y, s = 1, lleno = 1) {
  const a = 90 + lleno * 60, h = 120 + lleno * 150;
  return S.g(S.path(`M-40,${-h} C${-a},${-h * 0.8} ${-a - 20},0 -60,0 L60,0 C${a + 20},0 ${a},${-h * 0.8} 40,${-h} Z`, "#8a6a48", TINTA, GROSOR) + S.path(`M-46,${-h} C-60,${-h - 40} 60,${-h - 40} 46,${-h} Z`, "#a5825c", TINTA, 5) + S.rect(-48, -h - 2, 96, 18, MOSTAZA, 8, TINTA, 4) + S.path("M-30,-70 l44,-6 l6,44 l-44,6 z", CIELOLANA, TINTA, 4), `translate(${U.f(x)},${U.f(y)}) scale(${s})`);
}
function trineo(c, x, y, s = 1, o = {}) {
  let g = o.sacoDetras === false ? "" : saco(-120, -70, 0.95, o.lleno === undefined ? 1 : o.lleno);
  g += o.dentro || "";
  g += S.path("M-230,-150 C-220,-70 -190,-50 -120,-46 L130,-46 C190,-56 200,-110 176,-150 C150,-130 120,-108 60,-108 L-140,-108 C-190,-112 -200,-150 -230,-150 Z", PINO, TINTA, GROSOR) + S.path("M-196,-84 C-160,-66 120,-66 168,-92", "none", MOSTAZA, 8);
  g += S.path("M-140,-46 V-8 M90,-46 V-8 M-220,-8 H170 C230,-8 240,-70 200,-80", "none", TINTA, 20) + S.path("M-140,-46 V-8 M90,-46 V-8 M-220,-8 H170 C230,-8 240,-70 200,-80", "none", "#c99a5b", 9);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) rotate(${o.rot || 0}) scale(${s})`);
}
function galleta(x, y, s = 1, mordida = false) {
  let g = S.circ(0, 0, 40, "#d79a55", TINTA, 5); for (const [a, b] of [[-14, -12], [12, -18], [16, 10], [-10, 14], [0, -2]]) g += S.circ(a, b, 6, "#4a2c1c");
  if (mordida) g += S.circ(34, -26, 20, "#e9dcc0", TINTA, 4);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) scale(${s})`);
}
function vasoLeche(x, y, s = 1) { return S.g(S.path("M-30,-90 L30,-90 L24,0 L-24,0 Z", "#dfeef5", TINTA, 5) + S.path("M-27,-66 L27,-66 L22,-4 L-22,-4 Z", "#fff"), `translate(${x},${y}) scale(${s})`); }
function carta(x, y, k, lineas, o = {}) {
  const w = o.w || 820, h = o.h || 560;
  let g = `<g filter="url(#sombraG)">` + S.rect(-w / 2, -h / 2, w, h, "#fffaf0", 10, TINTA, 6) + `</g>`;
  lineas.map(l => Array.isArray(l) ? l : [l]).forEach((l, i) => { g += S.op(S.texto(-w / 2 + 70, -h / 2 + 110 + i * 92, l[0], 60, "#2b3a6a", { fuente: "Mano", peso: 400, ancla: "start" }), l[1] === undefined ? 1 : l[1]); });
  g += estrella(w / 2 - 70, -h / 2 + 66, 26, MOSTAZA, TINTA, 4) + (o.extra || "");
  return G.seguro(G.pop(x, y, k, g, o.rot === undefined ? -2 : o.rot));
}
function sobre(x, y, s = 1, rot = 0, col = "#fffaf0") { return S.g(S.rect(-60, -40, 120, 80, col, 6, TINTA, 5) + S.path("M-58,-36 L0,10 L58,-36", "none", TINTA, 5) + S.circ(0, 8, 11, GRANATE, TINTA, 3), `translate(${U.f(x)},${U.f(y)}) rotate(${U.f(rot)}) scale(${s})`); }
function nevada(t, op = 0.9, n = 80, v = 1) {
  let s = ""; for (let i = 0; i < n; i++) { const r = 3 + U.azar(i * 3) * 6; s += S.circ(U.mod(U.azar(i) * W + Math.sin(t + i) * 40 - t * 60 * (v - 1), W), U.mod(U.azar(i * 7) * H + t * (70 + r * 16) * v, H + 40) - 20, r, "#fff"); }
  return `<g opacity="${op}">${s}</g>`;
}
function arbol(x, y, s = 1, t = 0, luces = 1) {
  let g = S.rect(-22, -60, 44, 60, "#6e4a30", 4, TINTA, 5);
  for (const [w, a, b] of [[210, -50, -270], [170, -190, -390], [124, -320, -510]]) g += S.path(`M${-w},${a} Q0,${a + 34} ${w},${a} Q${w * 0.4},${a - 60} 0,${b} Q${-w * 0.4},${a - 60} ${-w},${a} Z`, "#2f7a50", TINTA, GROSOR);
  for (let i = 0; i < 16; i++) { const yy = -70 - i * 26, ww = Math.max(20, 150 - i * 9), on = Math.sin(t * 4 + i * 1.9) > -0.2 ? 1 : 0.3; g += S.circ(Math.sin(i * 2.4) * ww, yy, 11, ["#ffd23f", "#ff5a5a", "#6fd0ff", "#ff9ad0"][i % 4], TINTA, 3, `opacity="${luces ? on : 0.35}"`); }
  return S.g(g + estrella(0, -522, 38, MOSTAZA, TINTA, 5), `translate(${x},${y}) scale(${s})`);
}
function llamas(x, y, s, t) { let g = S.circ(0, -40, 190, "url(#gFuego)"); for (const [px, h, col] of [[-44, 90, "#ff7a2a"], [40, 100, "#ff7a2a"], [0, 130, "#ff9a2e"], [0, 76, "#ffd95a"]]) { const k = h * (1 + Math.sin(t * 11 + px) * 0.12); g += S.path(`M${px - 34},0 C${px - 44},${-k * 0.5} ${px - 6},${-k * 0.6} ${px},${-k} C${px + 8},${-k * 0.6} ${px + 44},${-k * 0.5} ${px + 34},0 Z`, col); } return S.g(g + S.rect(-80, -8, 160, 24, "#6e4a30", 10, TINTA, 5), `translate(${x},${y}) scale(${s})`); }
function casita(x, y, w, col, o = {}) {
  const h = w * 0.62; let g = S.rect(-w / 2, -h, w, h, col, 4, TINTA, 6);
  g += S.rect(w * 0.16, -h - w * 0.52, w * 0.16, w * 0.4, "url(#pLadrillo)", 2, TINTA, 5) + S.rect(w * 0.13, -h - w * 0.56, w * 0.22, 18, "#fff", 9, TINTA, 4);
  g += S.path(`M${-w * 0.6},${-h + 6} L0,${-h - w * 0.45} L${w * 0.6},${-h + 6} Z`, "#fff", TINTA, 6) + S.path(`M${-w * 0.4},${-h - 8} L0,${-h - w * 0.28} L${w * 0.4},${-h - 8} Z`, "#dce9f4");
  g += S.rect(-w * 0.1, -h * 0.55, w * 0.2, h * 0.55, "#6b3a2a", 6, TINTA, 5);
  for (const k of [-1, 1]) g += S.rect(k * w * 0.3 - w * 0.09, -h * 0.66, w * 0.18, w * 0.18, o.apagada ? "#33405c" : "#ffd97a", 4, TINTA, 5) + S.path(`M${k * w * 0.3},${-h * 0.66} v${w * 0.18} M${k * w * 0.3 - w * 0.09},${-h * 0.66 + w * 0.09} h${w * 0.18}`, "none", TINTA, 4);
  return S.g(g, `translate(${x},${y})`);
}
function estrellas(n = 90, sem = 0) { let s = ""; for (let i = 0; i < n; i++) s += S.circ(-280 + U.azar(i + sem) * 2480, -280 + U.azar(i * 5 + sem) * 900, 1.5 + U.azar(i * 9) * 3, "#fff", "none", 0, `opacity="${U.f(0.3 + U.azar(i * 2) * 0.7)}"`); return s; }
function chimeneaSalon(x, y, t, fuego = true) {
  return S.rect(x - 230, y - 1100, 460, 700, "url(#pLadrillo)", 0, TINTA, 6) + S.rect(x - 270, y - 420, 540, 420, "url(#pLadrillo)", 4, TINTA, 7) + S.path(`M${x - 160},${y} V${y - 210} Q${x},${y - 320} ${x + 160},${y - 210} V${y} Z`, "#1c1418", TINTA, 7) + (fuego ? llamas(x, y - 20, 1.1, t) : "") + S.rect(x - 310, y - 450, 620, 40, "#8a5a3c", 8, TINTA, 6) +
    [-170, 0, 170].map((d, i) => S.path(`M${x + d - 22},${y - 412} h44 v70 q34,12 30,34 q-40,16 -74,-8 z`, COL_REG[i], TINTA, 5) + S.rect(x + d - 27, y - 416, 54, 20, LANA, 8, TINTA, 4)).join("");
}
function sillaCena(x, y, asiento = 75, alto = 290, col = "#b98452") { // silla de frente: patas en y, asiento y respaldo
  let g = ""; for (const k of [-1, 1]) g += S.rect(k * 62 - 8, -asiento, 16, asiento, col, 4, TINTA, 5) + S.rect(k * 66 - 9, -alto, 18, alto - asiento, col, 6, TINTA, 5);
  for (const yy of [alto - 8, alto - 60]) g += S.rect(-75, -yy, 150, 24, col, 8, TINTA, 5);
  return S.g(g + S.rect(-80, -asiento - 8, 160, 20, col, 7, TINTA, 5), `translate(${x},${y})`);
}
function mesaCena(x, y, w, alto) { // tablero en perspectiva (para apoyar cosas encima) y mantel que cuelga
  const t = y - alto, a = w / 2; let s = "";
  for (const k of [-1, 1]) s += S.rect(x + k * (a - 50) - 14, t + 20, 28, alto - 20, "#8a5a3c", 5, TINTA, 6);
  s += S.path(`M${x - a},${t + 22} v62 q${w / 12},22 ${w / 6},0 t${w / 6},0 t${w / 6},0 t${w / 6},0 t${w / 6},0 t${w / 6},0 v-62 Z`, "#e4dcc8", TINTA, 6);
  return s + S.path(`M${x - a + 44},${t - 24} H${x + a - 44} L${x + a},${t + 24} H${x - a} Z`, "#f6f1e4", TINTA, 6);
}
function tazaCacao(x, y, t = 0) { // (x,y) = base apoyada
  return S.elip(x + 4, y, 34, 8, "#000", "none", 0, `opacity="0.18"`) + S.path(`M${x + 20},${y - 38} q26,2 22,18 q-4,12 -24,8`, "none", TINTA, 15) + S.path(`M${x + 20},${y - 38} q26,2 22,18 q-4,12 -24,8`, "none", GRANATE, 6) +
    S.path(`M${x - 25},${y - 50} L${x - 22},${y - 4} Q${x},${y + 6} ${x + 22},${y - 4} L${x + 25},${y - 50} Z`, GRANATE, TINTA, 5) + S.elip(x, y - 50, 25, 8, "#5a3422", TINTA, 5) +
    S.path(`M${x},${y - 66} q${U.f(-10 + Math.sin(t * 3) * 4)},-16 0,-30 q10,-14 0,-28`, "none", "#fff", 5, `opacity="0.65"`);
}
function mueble(x, y, w, h, col) { return S.rect(x, y - h, w, h, col, 8, TINTA, 6) + S.rect(x - 14, y - h - 14, w + 28, 22, "#b98452", 6, TINTA, 5); }
// ----------------------------------------------------------------------------------- decorados
definirFondo("pueblo", (o) => {
  const dia = o.hora === "dia", alba = o.hora === "alba"; let s = S.rect(-300, -300, W + 600, H + 600, o.tormenta ? "#3b4458" : dia ? "url(#gCieloDia)" : alba ? "url(#gCieloAmanecer)" : "url(#gPolar)");
  if (o.tormenta) s += F.nube(150, 120, 2.6, "#59647c") + F.nube(900, 60, 3, "#4d576d") + F.nube(1500, 160, 2.6, "#59647c");
  else if (!dia && !alba) s += estrellas() + S.circ(o.luna ? o.luna[0] : 1530, o.luna ? o.luna[1] : 190, 74, "#fdf3cf", TINTA, 5);
  let m = S.path("M-300,640 L120,300 L420,560 L760,240 L1180,600 L1500,330 L1880,620 L2220,420 L2220,900 L-300,900 Z", dia ? "#a9c6de" : alba ? "#b9a3bd" : "#2a4470", TINTA, 5) + S.path("M760,240 L660,345 L730,330 L770,370 L830,330 L880,345 Z M120,300 L40,366 L120,350 L190,364 Z M1500,330 L1420,400 L1500,384 L1580,398 Z", "#fff");
  s += o.montesBajos ? S.g(m, "translate(0,430) scale(1,0.6)") : m;
  s += S.path("M-300,780 C200,700 700,780 1000,740 C1400,700 1800,770 2220,730 L2220,1380 L-300,1380 Z", "url(#gNieve)", TINTA, 6);
  const cs = [[150, 800, 270, "#c97a5a"], [560, 780, 230, "#6a93a8"], [1330, 782, 240, "#c9a05a"], [1750, 806, 280, "#8a6a9a"]];
  cs.forEach(a => { s += casita(a[0], a[1], a[2], a[3], { apagada: o.apagadas }); });
  for (const [x, y, k] of [[360, 800, 0.4], [980, 770, 0.36], [1540, 800, 0.42]]) s += arbol(x, y, k, 0, 0);
  return s + S.path("M-300,900 C300,860 900,920 1300,880 C1700,850 2000,900 2220,880 L2220,1380 L-300,1380 Z", "#f4f9fd");
});
definirFondo("salonN", (o) => {
  let s = S.rect(-300, -300, W + 600, H + 600, o.pared || "url(#pPapelPared)") + F.suelo(830, "#8a5a3c") + F.zocalo(830, "#e9e2d2");
  s += F.ventana(820, 230, 280, 300, o.alba ? "gCieloAmanecer" : "gCieloNoche");
  s += S.elip(960, 960, 620, 90, "#a8443f", TINTA, 6) + S.elip(960, 960, 530, 70, "none", "#e8c675", 7);
  return s + (o.vacio ? "" : mueble(1180, 836, 180, 190, "#6e4a30"));
});
definirFondo("taller", () => {
  let s = S.rect(-300, -300, W + 600, H + 600, "#7a5238"); for (let i = 0; i < 18; i++) s += S.rect(-300 + i * 140, -300, 6, 1140, "#5e3d28");
  s += F.suelo(830, "#a07850") + F.ventana(840, 160, 260, 240, "gCieloNoche", S.circ(1020, 230, 26, "#fdf3cf"));
  for (const [x, y] of [[60, 260], [60, 480], [1300, 260], [1300, 480]]) { s += S.rect(x, y, 560, 24, "#c99a5b", 5, TINTA, 5); for (let i = 0; i < 5; i++) s += i % 2 ? caballito(x + 60 + i * 108, y - 34, 0.55) : regalo(x + 60 + i * 108, y - 2, 76, 60 + (i * 17) % 30, COL_REG[(i + y) % 5]); }
  for (let i = 0; i < 15; i++) s += S.circ(-60 + i * 150, 70 + Math.sin(i * 1.3) * 22, 13, ["#ffd23f", "#ff5a5a", "#6fd0ff"][i % 3], TINTA, 4);
  return s;
});
definirFondo("tejado", (o) => S.rect(-300, -300, W + 600, H + 600, "url(#gPolar)") + estrellas(90, 4) + S.circ(330, 210, 90, "#fdf3cf", TINTA, 5) + casita(120, 1200, 420, "#4a5a7a") + casita(1860, 1180, 380, "#5a4a6a") +
  S.path("M-300,1000 C200,850 1700,850 2220,1000 L2220,1380 L-300,1380 Z", "#eef5fb", TINTA, 7) + (o.sinChimenea ? "" : S.rect(1120, 610, 260, 340, "url(#pLadrillo)", 2, TINTA, 7) + S.rect(1090, 580, 320, 50, "#fff", 24, TINTA, 6)));
definirFondo("cieloN", (o) => S.rect(-300, -300, W + 600, H + 600, o.tormenta ? "#3b4458" : "url(#gPolar)") + (o.tormenta ? F.nube(200, 200, 2.6, "#59647c") + F.nube(1200, 320, 3, "#4d576d") + F.nube(700, 760, 3.2, "#59647c") : estrellas(130, 7) + S.circ(1480, 280, 170, "#fdf3cf", TINTA, 6) + S.circ(1430, 240, 26, "#efe0ae") + S.circ(1530, 330, 36, "#efe0ae")));
definirFondo("tubo", () => S.rect(-300, -300, W + 600, H + 600, "#1a1216") + S.rect(560, -300, 800, H + 600, "url(#pLadrillo)", 0, TINTA, 8) + S.rect(700, -300, 520, H + 600, "#2a1d20", 0, TINTA, 8) + S.rect(700, -300, 520, 700, "url(#gRayo)"));
