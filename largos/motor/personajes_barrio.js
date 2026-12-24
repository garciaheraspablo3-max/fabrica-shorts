/* Personajes del barrio de Los Naranjos (historia original), con el esqueleto articulado de personajes.js (figura).
 * Cada uno con su cabeza, ropa y proporciones propias. */
"use strict";

PROP.gordo = { cadera: 142, muslo: 72, pierna: 70, torso: 176, hombroAncho: 70, caderaAncho: 46, brazo: 76, antebrazo: 70, grosorBrazo: 36, grosorPierna: 46, cabeza: 1.04, mano: 19, sombra: 1.5, zapato: 1.15 };
PROP.ninoGordo = { cadera: 92, muslo: 46, pierna: 46, torso: 98, hombroAncho: 44, caderaAncho: 28, brazo: 44, antebrazo: 42, grosorBrazo: 24, grosorPierna: 30, cabeza: 1.04, mano: 13, zapato: 0.8, sombra: 0.95 };
PROP.ninoB = Object.assign({}, PROP.nino, { cabeza: 1.0 });
PROP.bajo = { cadera: 150, muslo: 76, pierna: 74, torso: 140, hombroAncho: 50, caderaAncho: 26, brazo: 68, antebrazo: 64, grosorBrazo: 25, grosorPierna: 30, cabeza: 0.98, mano: 15 };

const NEGRO_PELO = "#16121a";
const NARANJA = "#e8772e", NARANJA_OSC = "#c45f1f", TURQUESA = "#1f9e9a", TURQUESA_OSC = "#167a77";

// paleta de cada personaje
const PALETA = {
  tocho:   { piel: "#c48a5e", sombra: "#a5704a", labio: "#8a5238", camisa: NARANJA, camisaSombra: NARANJA_OSC, interior: "#2c2c34", pantalon: "#2c2c34", zapato: "#f1f1f1", suela: "#cfcfcf" },
  leo:     { piel: "#6e4a34", sombra: "#573826", labio: "#553324", camisa: "#c8323c", camisaSombra: "#a2262f", pantalon: "#5a5d68", zapato: "#f1f1f1", suela: "#d0d0d0" },
  marcos:  { piel: "#6e4a34", sombra: "#573826", labio: "#553324", camisa: "#d9a520", camisaSombra: "#b5861a", interior: "#f4f2ec", pantalon: "#2a2b33", zapato: "#3a2a20", suela: "#1f1610" },
  rulo:    { piel: "#d8a47c", sombra: "#b98660", labio: "#a86a50", camisa: "#2b4a8a", camisaSombra: "#203a6e", pantalon: "#b49a6c", zapato: "#2b2b2b", suela: "#ddd" },
  rosa:    { piel: "#7d5038", sombra: "#633d29", labio: "#7a3a36", camisa: "#c0607a", camisaSombra: "#a24e66", pantalon: "#5a3a2a", zapato: "#5a3a2a", suela: "#3a2a1a" },
  garrido: { piel: "#e2b48e", sombra: "#c4946e", labio: "#b0705a", camisa: "#6a6d78", camisaSombra: "#555864", interior: "#f4f4f0", pantalon: "#4a4d58", zapato: "#111", suela: "#333" },
  cuervo:  { piel: "#8a5a3c", sombra: "#6e452c", labio: "#6a3e2a", camisa: "#1f2128", camisaSombra: "#14151a", pantalon: "#2a2b33", zapato: "#e8e8e8", suela: "#bbb" },
};

// ----------------------------------------------------------------------------------- cabeza común
/* h: {piel, sombra, labio, ancho(1=normal), pelo:'rapado'|'calvo'|'afro'|'trenzas'|'mono'|null, vello:'perilla'|'bigote'|'bigoteFino'|null,
 *     gafas:'sol'|'redondas'|null, gorro:'gorra'|'sombrero'|'bandana'|'gorraPoli'|null, colorGorro, papada, mofletes, nino} */
function cabezaBarrio(h, cara, t, semilla) {
  const bl = parpadeo(t, semilla);
  const a = h.ancho || 1;
  const X = v => U.f(v * a);
  let s = "";
  if (h.pelo === "afro") s += S.path(`M${X(-96)},-112 C${X(-112)},-220 ${X(112)},-220 ${X(96)},-112 Z`, NEGRO_PELO, TINTA, GROSOR);
  if (h.pelo === "mono") s += S.circ(0, -214, 30, NEGRO_PELO, TINTA, GROSOR) + S.circ(0, -214, 30, "none", "#3a3040", 3);
  if (h.gorro === "bandana" && h.colorGorro) s += S.path(`M${X(70)},-150 C${X(110)},-150 ${X(118)},-110 ${X(104)},-92 L${X(86)},-112 Z`, h.colorGorro, TINTA, 5);
  // orejas
  s += S.elip(X(-80), -102, 12, 18, h.piel, TINTA, 5) + S.elip(X(80), -102, 12, 18, h.piel, TINTA, 5);
  s += S.elip(X(-80), -102, 5, 9, h.sombra) + S.elip(X(80), -102, 5, 9, h.sombra);
  // cara
  const barb = h.papada ? -14 : -24;
  s += S.path(`M${X(-78)},-120 C${X(-80)},-178 ${X(-42)},-198 0,-198 C${X(42)},-198 ${X(80)},-178 ${X(78)},-120 C${X(82)},-60 ${X(50)},${barb} 0,${barb} C${X(-50)},${barb} ${X(-82)},-60 ${X(-78)},-120 Z`, h.piel, TINTA, GROSOR);
  // sombra lateral y brillo de frente
  const idc = `cf${Math.round(a * 100)}_${-barb}`;
  s += `<clipPath id="${idc}"><path d="M${X(-78)},-120 C${X(-80)},-178 ${X(-42)},-198 0,-198 C${X(42)},-198 ${X(80)},-178 ${X(78)},-120 C${X(82)},-60 ${X(50)},${barb} 0,${barb} C${X(-50)},${barb} ${X(-82)},-60 ${X(-78)},-120 Z"/></clipPath>`;
  s += `<g clip-path="url(#${idc})">` + S.path(`M${X(40)},-200 C${X(84)},-170 ${X(96)},-100 ${X(80)},-60 C${X(70)},-30 ${X(40)},${barb} ${X(10)},${barb - 4} C${X(54)},-60 ${X(62)},-140 ${X(40)},-200 Z`, h.sombra, "none", 0, `opacity="0.55"`) + `</g>`;
  if (h.pelo === "calvo" || h.pelo === "rapado") s += S.path(`M${X(-40)},-184 C${X(-20)},-194 ${X(8)},-194 ${X(24)},-188`, "none", "#fff", 6, `opacity="0.22"`);
  if (h.papada) s += S.path(`M${X(-48)},-34 C${X(-20)},-14 ${X(20)},-14 ${X(48)},-34`, "none", h.sombra, 5) ;
  if (h.mofletes) s += S.elip(X(-52), -70, 16, 10, "#c96a5a", "none", 0, `opacity="0.3"`) + S.elip(X(52), -70, 16, 10, "#c96a5a", "none", 0, `opacity="0.3"`);
  // pelo
  if (h.pelo === "rapado") {
    s += S.path(`M${X(-79)},-124 C${X(-82)},-184 ${X(-42)},-202 0,-202 C${X(42)},-202 ${X(82)},-184 ${X(79)},-124 C${X(74)},-150 ${X(66)},-160 ${X(56)},-162 C${X(30)},-172 ${X(-30)},-172 ${X(-56)},-162 C${X(-66)},-160 ${X(-74)},-150 ${X(-79)},-124 Z`, NEGRO_PELO, TINTA, 5);
    for (let i = 0; i < 9; i++) s += S.circ(X(-50 + i * 12.5), -184 + Math.abs(i - 4) * 2.4, 1.8, "#4a4050");
  }
  if (h.pelo === "mono") s += S.path(`M${X(-79)},-124 C${X(-82)},-190 ${X(82)},-190 ${X(79)},-124 C${X(60)},-170 ${X(-60)},-170 ${X(-79)},-124 Z`, NEGRO_PELO, TINTA, 5);
  if (h.pelo === "rizos") { // pelo rizado: bolitas por encima de la frente
    s += S.path(`M${X(-80)},-126 C${X(-84)},-186 ${X(-44)},-206 0,-206 C${X(44)},-206 ${X(84)},-186 ${X(80)},-126 C${X(70)},-158 ${X(40)},-170 0,-170 C${X(-40)},-170 ${X(-70)},-158 ${X(-80)},-126 Z`, NEGRO_PELO, TINTA, 5);
    for (let i = 0; i < 9; i++) { const ang = Math.PI * (1 - i / 8); s += S.circ(X(Math.cos(ang) * 74), -150 - Math.sin(ang) * 50, 20, NEGRO_PELO, TINTA, 4); }
  }
  if (h.pelo === "trenzas") for (let i = 0; i < 6; i++) s += S.path(`M${X(-60 + i * 24)},-190 q${X(4)},30 ${X(2)},56`, "none", NEGRO_PELO, 12);
  // ojos
  const ap = cara.apertura !== undefined ? cara.apertura : 1;
  const mir = cara.mirada || [0, 0];
  const ojoO = { apertura: ap, parpadeo: bl, mirada: mir, piel: h.piel, pupila: h.nino ? 10 : 8.5, parpado: cara.parpado !== undefined ? cara.parpado : (h.parpado || 0.03), brillo2: h.nino };
  const ex = 30, ey = -108, er = h.nino ? 17 : 15;
  if (h.gafas !== "sol" || cara.sinGafas) {
    s += ojo(X(-ex), ey, er, er + 1, ojoO) + ojo(X(ex), ey, er, er + 1, ojoO);
  }
  const ca = cara.ceja !== undefined ? cara.ceja : (h.ceja || 0);
  s += ceja(X(-ex), ey - 30, 34, ca, h.nino ? 6 : 8, NEGRO_PELO) + ceja(X(ex), ey - 30, 34, -ca, h.nino ? 6 : 8, NEGRO_PELO);
  // nariz ancha
  s += S.path(`M-5,-90 C-7,-80 -19,-78 -17,-68 C-12,-62 12,-62 17,-68 C19,-78 7,-80 5,-90`, h.sombra, TINTA, 4);
  s += S.circ(-8, -68, 2.6, TINTA, "none", 0, `opacity="0.6"`) + S.circ(8, -68, 2.6, TINTA, "none", 0, `opacity="0.6"`);
  // vello facial (detrás de la boca)
  if (h.vello === "perilla" || h.vello === "bigote") s += S.path(`M-26,-52 C-16,-60 16,-60 26,-52 C20,-56 8,-56 0,-52 C-8,-56 -20,-56 -26,-52 Z`, NEGRO_PELO, TINTA, 4);
  if (h.vello === "bigoteFino") s += S.path(`M-24,-54 C-10,-60 10,-60 24,-54`, "none", NEGRO_PELO, 5);
  if (h.vello === "perilla" || h.vello === "perillaFina") s += S.path(`M-14,-34 C-12,${barb + 2} 12,${barb + 2} 14,-34 C8,-30 -8,-30 -14,-34 Z`, NEGRO_PELO, TINTA, 3.5);
  if (h.vello === "perillaFina") s += S.path(`M-22,-54 C-10,-59 10,-59 22,-54`, "none", NEGRO_PELO, 4);
  // boca
  const tb = cara.boca || "sonrisaLeve";
  s += boca(tb, 0, -44, h.nino ? 24 : 30);
  if (tb === "sonrisaLeve" || tb === "plana" || tb === "mueca") s += S.path(`M-12,-37 q12,5 24,0`, "none", h.labio, 4, `opacity="0.8"`);
  // comida en la boca (mejillas llenas)
  if (cara.llena) s += S.circ(X(-44), -62, 20, h.piel, TINTA, 4) + S.circ(X(44), -62, 20, h.piel, TINTA, 4) + S.path(`M-10,-44 h20`, "none", TINTA, 5) + S.circ(X(30), -30, 5, "#f2c94c", TINTA, 2);
  // gafas
  if (h.gafas === "sol" && !cara.sinGafas) {
    const lente = (x) => S.path(`M${X(x - 30)},-118 L${X(x + 30)},-118 C${X(x + 32)},-96 ${X(x + 22)},-86 ${X(x)},-86 C${X(x - 22)},-86 ${X(x - 32)},-96 ${X(x - 30)},-118 Z`, "#141218", TINTA, 5);
    s += lente(-ex) + lente(ex) + S.path(`M${X(-2)},-114 L${X(2)},-114`, "none", TINTA, 6) + S.path(`M${X(-ex - 30)},-116 L${X(-80)},-110 M${X(ex + 30)},-116 L${X(80)},-110`, "none", TINTA, 5);
    s += S.path(`M${X(-ex - 18)},-110 l${X(14)},-4`, "none", "#fff", 4, `opacity="0.55"`) + S.path(`M${X(ex - 18)},-110 l${X(14)},-4`, "none", "#fff", 4, `opacity="0.55"`);
  }
  if (h.gafas === "redondas") s += S.circ(X(-ex), ey, 22, "none", TINTA, 4) + S.circ(X(ex), ey, 22, "none", TINTA, 4) + S.linea(X(-8), ey, X(8), ey, TINTA, 4);
  // gorros
  if (h.gorro === "gorra") {
    const col = h.colorGorro || NARANJA;
    s += S.path(`M${X(-82)},-136 C${X(-84)},-214 ${X(84)},-214 ${X(82)},-136 Z`, col, TINTA, GROSOR);
    s += S.path(`M${X(-34)},-196 C${X(-20)},-208 ${X(20)},-208 ${X(34)},-196 L${X(30)},-150 L${X(-30)},-150 Z`, "#f4f2ec", TINTA, 4);
    s += estrella(0, -172, 16, col, TINTA, 3);
    s += S.path(`M${X(-86)},-140 C${X(-40)},-150 ${X(60)},-150 ${X(124)},-128 L${X(118)},-114 C${X(60)},-132 ${X(-40)},-134 ${X(-86)},-126 Z`, col, TINTA, 5);
  }
  if (h.gorro === "sombrero") {
    const col = h.colorGorro || "#1d1b22";
    s += S.elip(0, -158, X(128), 22, col, TINTA, GROSOR);
    s += S.path(`M${X(-70)},-160 C${X(-74)},-226 ${X(-30)},-238 0,-226 C${X(30)},-238 ${X(74)},-226 ${X(70)},-160 Z`, col, TINTA, GROSOR);
    s += S.path(`M${X(-70)},-174 C${X(-30)},-164 ${X(30)},-164 ${X(70)},-174 L${X(70)},-160 C${X(30)},-152 ${X(-30)},-152 ${X(-70)},-160 Z`, h.cinta || NARANJA, TINTA, 4);
    s += S.path(`M${X(-10)},-226 q10,14 20,0`, "none", TINTA, 4);
  }
  if (h.gorro === "bandana") {
    const col = h.colorGorro || TURQUESA;
    s += S.path(`M${X(-80)},-128 C${X(-84)},-206 ${X(84)},-206 ${X(80)},-128 C${X(60)},-150 ${X(-60)},-150 ${X(-80)},-128 Z`, col, TINTA, GROSOR);
    for (let i = 0; i < 4; i++) s += S.circ(X(-44 + i * 30), -170 + (i % 2) * 8, 5, "#fff", "none", 0, `opacity="0.7"`);
  }
  if (h.gorro === "gorraPoli") {
    s += S.path(`M${X(-78)},-150 C${X(-80)},-200 ${X(80)},-200 ${X(78)},-150 Z`, "#1d2236", TINTA, GROSOR);
    s += S.rect(X(-84), -160, X(168), 22, "#1d2236", 6, TINTA, 5) + S.path(`M${X(-80)},-140 C${X(-30)},-124 ${X(30)},-124 ${X(80)},-140 L${X(76)},-130 C${X(30)},-116 ${X(-30)},-116 ${X(-76)},-130 Z`, "#0d0f18", TINTA, 4);
    s += estrella(0, -172, 14, "#e8c14a", TINTA, 3);
  }
  if (cara.sudor) s += S.path(`M${X(62)},-160 q-10,16 0,22 q10,-6 0,-22z`, "#8fd3ff", TINTA, 3) + S.path(`M${X(-66)},-150 q-8,13 0,18 q8,-5 0,-18z`, "#8fd3ff", TINTA, 3);
  if (cara.lagrima) s += S.path(`M${X(-30)},-88 q-8,20 0,26 q8,-6 0,-26z`, "#8fd3ff", TINTA, 3);
  return s;
}

// torso según el tipo de ropa
function torsoBarrio(o, geo, c, prop) {
  const cy = geo.cuello[1], hy = geo.cadY;
  let [h0] = geo.hombros;
  const sw = prop.hombroAncho + 8, hw = prop.caderaAncho + 12;
  const gordo = o.gordo;
  h0 = [h0[0], h0[1] - (gordo ? 20 : 10)];
  const panza = gordo ? Math.max(28, prop.hombroAncho * 0.5) : 0;
  // contorno básico (con barriga si es gordo)
  const silueta = gordo
    ? `M${-sw},${U.f(h0[1] + 6)} Q${-sw},${U.f(cy + 4)} ${-sw + 26},${U.f(cy + 2)} L${sw - 26},${U.f(cy + 2)} Q${sw},${U.f(cy + 4)} ${sw},${U.f(h0[1] + 6)} C${U.f(sw + panza)},${U.f(hy - 90)} ${U.f(sw + panza)},${U.f(hy - 4)} ${hw},${U.f(hy + 12)} L${-hw},${U.f(hy + 12)} C${U.f(-sw - panza)},${U.f(hy - 4)} ${U.f(-sw - panza)},${U.f(hy - 90)} ${-sw},${U.f(h0[1] + 6)} Z`
    : `M${-sw},${U.f(h0[1] + 6)} Q${-sw},${U.f(cy + 4)} ${-sw + 22},${U.f(cy + 2)} L${sw - 22},${U.f(cy + 2)} Q${sw},${U.f(cy + 4)} ${sw},${U.f(h0[1] + 6)} L${hw + 4},${U.f(hy + 8)} L${-hw - 4},${U.f(hy + 8)} Z`;
  const sombraLado = gordo
    ? S.path(`M${sw - 10},${U.f(h0[1] + 20)} C${U.f(sw + panza - 14)},${U.f(hy - 80)} ${U.f(sw + panza - 14)},${U.f(hy - 14)} ${hw - 6},${U.f(hy + 8)} L${hw - 30},${U.f(hy + 8)} C${U.f(sw + panza - 40)},${U.f(hy - 30)} ${U.f(sw + 4)},${U.f(hy - 90)} ${sw - 24},${U.f(h0[1] + 20)} Z`, c.camisaSombra, "none", 0, `opacity="0.85"`)
    : S.path(`M${sw - 18},${U.f(h0[1] + 10)} L${hw},${U.f(hy + 4)} L${hw - 22},${U.f(hy + 4)} Z`, c.camisaSombra, "none");
  let s = "";
  const ropa = o.ropa;
  // hombros redondeados (tapan el arranque de los brazos que van detrás)
  const rh = prop.grosorBrazo * 0.5 + 8, colH = ropa === "tirantes" ? c.piel : c.camisa;
  for (const sg of [-1, 1]) s += S.circ(sg * (prop.hombroAncho - 2), geo.hombros[0][1] + 4, rh, colH, TINTA, GROSOR);
  if (ropa === "tirantes") { // camiseta de tirantes blanca 
    s += S.path(silueta, c.piel, TINTA, GROSOR);
    const d = gordo ? silueta : `M${-sw + 18},${U.f(cy + 4)} L${-sw + 30},${U.f(cy + 2)} C${-sw + 34},${U.f(cy + 40)} ${sw - 34},${U.f(cy + 40)} ${sw - 30},${U.f(cy + 2)} L${sw - 18},${U.f(cy + 4)} C${sw - 10},${U.f(cy + 60)} ${sw - 4},${U.f(h0[1] + 50)} ${sw - 6},${U.f(h0[1] + 66)} L${hw + 4},${U.f(hy + 8)} L${-hw - 4},${U.f(hy + 8)} L${-sw + 6},${U.f(h0[1] + 66)} C${-sw + 4},${U.f(h0[1] + 50)} ${-sw + 10},${U.f(cy + 60)} ${-sw + 18},${U.f(cy + 4)} Z`;
    s += S.path(d, c.camisa, TINTA, GROSOR) + S.path(`M${sw - 22},${U.f(h0[1] + 70)} L${hw},${U.f(hy + 4)} L${hw - 18},${U.f(hy + 4)} Z`, c.camisaSombra, "none");
    for (let k = 0; k < 4; k++) s += S.path(`M${-hw + 4 + k * 4},${U.f(hy - 30 + k * 6)} h${(hw - 4) * 2 - k * 8}`, "none", "#e2e2dc", 2, `opacity="0.6"`);
  } else {
    s += S.path(silueta, c.camisa, TINTA, GROSOR) + sombraLado;
  }
  if (ropa === "abierta") { // camisa abierta sobre camiseta blanca 
    const ab = gordo ? 34 : 22;
    s += S.path(`M${-ab},${U.f(cy + 2)} L${ab},${U.f(cy + 2)} L${ab + 8},${U.f(hy + 10)} L${-ab - 8},${U.f(hy + 10)} Z`, c.interior, TINTA, 4);
    s += S.path(`M${-ab},${U.f(cy + 2)} L${-ab - 22},${U.f(cy + 46)} L${-ab + 2},${U.f(cy + 40)} Z M${ab},${U.f(cy + 2)} L${ab + 22},${U.f(cy + 46)} L${ab - 2},${U.f(cy + 40)} Z`, c.camisaSombra, TINTA, 4);
    for (let k = 0; k < 4; k++) s += S.circ(-ab - 8, cy + 66 + k * (hy - cy - 70) / 4, 4, "#eaeaea", TINTA, 2);
  }
  if (ropa === "jersey") { // camiseta de la pandilla con número
    s += S.path(`M-22,${U.f(cy + 2)} q22,26 44,0`, "none", "#f4f2ec", 7);
    s += S.texto(0, U.f(cy + (hy - cy) * 0.62), o.numero || "", gordo ? 64 : 48, "#f4f2ec", { fuente: "Lilita", borde: TINTA, bordeAncho: 4 });
  }
  if (ropa === "franela") { // camisa de cuadros 
    for (let y = cy + 26; y < hy; y += 26) s += S.rect(-sw + 6, y, sw * 2 - 12, 7, c.camisaSombra, 2, "none", 0, `opacity="0.8"`);
    for (let x = -sw + 18; x < sw; x += 26) s += S.rect(x, cy + 8, 7, hy - cy, c.camisaSombra, 2, "none", 0, `opacity="0.55"`);
    s += S.path(silueta, "none", TINTA, GROSOR);
    s += S.path(`M0,${U.f(cy + 4)} L0,${U.f(hy + 6)}`, "none", TINTA, 3);
  }
  if (ropa === "uniforme") { // uniforme de policía 
    s += S.path(`M-16,${U.f(cy + 2)} L0,${U.f(cy + 26)} L16,${U.f(cy + 2)}`, "#1a2034", TINTA, 4);
    s += S.path(`M0,${U.f(cy + 26)} l-8,14 l8,${U.f((hy - cy) * 0.5)} l8,${U.f(-(hy - cy) * 0.5)} z`, "#121520", TINTA, 3);
    s += estrella(-30, cy + 56, 15, "#e8c14a", TINTA, 3) + S.rect(18, cy + 46, 30, 10, "#c9ccd6", 2, TINTA, 2);
    s += S.rect(-sw + 10, h0[1] + 10, 26, 10, "#e8c14a", 2, TINTA, 2) + S.rect(sw - 36, h0[1] + 10, 26, 10, "#e8c14a", 2, TINTA, 2);
    s += S.rect(-hw - 6, hy - 6, (hw + 6) * 2, 18, "#111", 3, TINTA, 3) + S.rect(-10, hy - 6, 20, 18, "#c9ccd6", 2, TINTA, 2);
  }
  if (ropa === "vestido") { // vestido y delantal (madre)
    s += S.path(`M${-hw},${U.f(hy - 10)} L${hw},${U.f(hy - 10)} L${hw + 40},${U.f(hy + 70)} L${-hw - 40},${U.f(hy + 70)} Z`, c.camisa, TINTA, GROSOR);
    s += S.path(`M-34,${U.f(cy + 50)} L34,${U.f(cy + 50)} L44,${U.f(hy + 60)} L-44,${U.f(hy + 60)} Z`, "#f6efe2", TINTA, 4);
    s += S.path(`M-34,${U.f(cy + 50)} L${-sw + 8},${U.f(cy + 8)} M34,${U.f(cy + 50)} L${sw - 8},${U.f(cy + 8)}`, "none", "#f6efe2", 6);
  }
  if (o.chaleco) { // chaleco antibalas negro (la torre)
    const vw = sw + (gordo ? 10 : 2);
    s += S.path(`M${-vw + 6},${U.f(cy + 10)} L-22,${U.f(cy + 4)} L-22,${U.f(cy + 40)} L22,${U.f(cy + 40)} L22,${U.f(cy + 4)} L${vw - 6},${U.f(cy + 10)} C${U.f(vw + panza * 0.8)},${U.f(hy - 80)} ${U.f(vw + panza * 0.7)},${U.f(hy - 10)} ${hw},${U.f(hy - 2)} L${-hw},${U.f(hy - 2)} C${U.f(-vw - panza * 0.7)},${U.f(hy - 10)} ${U.f(-vw - panza * 0.8)},${U.f(hy - 80)} ${-vw + 6},${U.f(cy + 10)} Z`, "#24252b", TINTA, GROSOR);
    for (let k = 0; k < 3; k++) s += S.rect(-vw + 20, cy + 70 + k * 34, vw * 2 - 40, 8, "#3a3c44", 3);
    s += S.rect(-34, cy + 56, 68, 26, "#3a3c44", 4, TINTA, 3) + S.texto(0, cy + 76, "VIP", 20, "#e8c14a", { fuente: "Lilita" });
  }
  if (o.cadena) s += S.path(`M-26,${U.f(cy + 4)} C-24,${U.f(cy + 60)} 24,${U.f(cy + 60)} 26,${U.f(cy + 4)}`, "none", "#e8c14a", 6) + S.circ(0, cy + 52, 9, "#f2d36b", TINTA, 3);
  // cinturón
  if (ropa !== "vestido" && ropa !== "uniforme") s += S.rect(-hw - 2, hy - 2, (hw + 2) * 2, 12, "#1a1a1f", 3, TINTA, 3) + S.rect(-8, hy - 2, 16, 12, "#cfcfd6", 2, TINTA, 2);
  return s;
}

// objeto en la mano derecha
function objetoBarrio(o, geo) {
  const m = geo.brazos[1][2];
  const ml = geo.brazos[0][2];
  switch (o.lleva) {
    case "bocadillo": return bocadilloComida(m[0] + 6, m[1] - 8, 0.8, -20);
    case "hamburguesa": return hamburguesa(m[0] + 6, m[1] - 10, 0.75);
    case "donut": return S.g(S.circ(0, 0, 24, "#c98a4b", TINTA, 4) + S.circ(0, 0, 18, "#ff8fb8") + S.circ(0, 0, 8, "#b8794a", TINTA, 3), `translate(${U.f(m[0] + 6)},${U.f(m[1] - 10)})`);
    case "telefono": return telefonoMovil(m[0] + 4, m[1] - 20, 0.9);
    case "billetes": return billetes(m[0], m[1] - 10, 1.1, o.t);
    case "pistola": return pistola(m[0], m[1], o.flip ? 1 : 1, o.anguloPistola || -60);
    case "refresco": return S.g(S.rect(-14, -40, 28, 50, "#e04a3a", 6, TINTA, 4) + S.rect(-14, -30, 28, 14, "#fff", 0) + S.linea(4, -40, 10, -64, "#fff", 5), `translate(${U.f(m[0] + 4)},${U.f(m[1] - 4)})`);
    case "maletin": return S.g(S.rect(-40, 0, 80, 56, "#4a3424", 6, TINTA, 5) + S.path("M-14,0 v-12 h28 v12", "none", TINTA, 5), `translate(${U.f(m[0])},${U.f(m[1])})`);
    case "linterna": return S.rect(m[0] - 8, m[1] - 10, 50, 18, "#333", 4, TINTA, 3);
    case "bebe": return "";
  }
  void ml;
  return "";
}

function hacerPJ(o, c, prop, cab) {
  const cara = o.cara || {};
  return figura(Object.assign({}, o, {
    prop,
    traje: {
      piel: c.piel, pielSombra: c.sombra,
      manga: o.mangaLarga ? c.camisa : c.piel,
      manguita: o.ropa === "tirantes" ? null : (o.mangaLarga ? null : c.camisa), largoManguita: o.gordo ? 0.5 : 0.42,
      pantalon: c.pantalon, zapato: c.zapato, suela: c.suela,
    },
    torso: (o2, geo) => torsoBarrio(o, geo, c, prop),
    objeto: (o2, geo) => objetoBarrio(o, geo),
    cabeza: () => cab.bajar ? S.g(cabezaBarrio(cab, cara, o.t || 0, o.semilla || 0), `translate(0,${cab.bajar})`) : cabezaBarrio(cab, cara, o.t || 0, o.semilla || 0),
  }));
}

// ----------------------------------------------------------------------------------- personajes
// Reparto original de «El traidor del barrio» (barrio de Los Naranjos, Puerto Ciprés).
Object.assign(P, {
  // Tocho (Fermín): grandote, chándal naranja abierto sobre camiseta oscura, pelo rizado y bigotito.
  // edad: 'nino' | 'adulto'. estilo: 'barrio' | 'torre' (chaleco + cadena). sombrero: sombrero blanco «de importante».
  tocho(o) {
    o = Object.assign({ t: 0, semilla: 11, id: "tocho", edad: "adulto" }, o);
    const c = Object.assign({}, PALETA.tocho, o.colores || {});
    const nino = o.edad === "nino";
    const torre = o.estilo === "torre";
    const prop = nino ? PROP.ninoGordo : PROP.gordo;
    const cab = { piel: c.piel, sombra: c.sombra, labio: c.labio, ancho: nino ? 1.12 : 1.2, pelo: "rizos", vello: nino ? null : "bigoteFino", papada: true, mofletes: nino, nino,
      gafas: o.gafas || null, gorro: o.sombrero ? "sombrero" : null, colorGorro: "#f4efe4", cinta: NARANJA, ceja: nino ? -4 : 2, bajar: nino ? 14 : 26 };
    const ropa = nino ? "jersey" : (o.ropa || "abierta");
    return hacerPJ(Object.assign({}, o, { gordo: true, ropa, numero: nino ? "2" : "", mangaLarga: !nino && !torre, chaleco: torre || o.chaleco, cadena: torre || o.cadena }), c, prop, cab);
  },
  // Leo: el mejor amigo. Sudadera roja, pantalón gris, trencitas.
  leo(o) {
    o = Object.assign({ t: 0, semilla: 12, id: "leo", edad: "adulto" }, o);
    const c = Object.assign({}, PALETA.leo, o.colores || {});
    const nino = o.edad === "nino";
    const cab = { piel: c.piel, sombra: c.sombra, labio: c.labio, ancho: nino ? 1.02 : 1.0, pelo: "trenzas", vello: null, nino, ceja: nino ? -6 : 4 };
    return hacerPJ(Object.assign({}, o, { ropa: "liso", mangaLarga: !nino }), c, nino ? PROP.ninoB : PROP.hombre, cab);
  },
  // Marcos: hermano mayor de Leo, el que manda. Cazadora mostaza abierta, calvo y perilla.
  marcos(o) {
    o = Object.assign({ t: 0, semilla: 13, id: "marcos", edad: "adulto" }, o);
    const c = Object.assign({}, PALETA.marcos, o.colores || {});
    const nino = o.edad === "nino";
    const cab = { piel: c.piel, sombra: c.sombra, labio: c.labio, ancho: 1.0, pelo: nino ? "rapado" : "calvo", vello: nino ? null : "perilla", nino, ceja: nino ? 4 : 10, parpado: nino ? 0.05 : 0.2 };
    const p = nino ? Object.assign({}, PROP.ninoB, { cadera: 100, torso: 98 }) : PROP.hombre;
    const cc = o.preso ? Object.assign({}, c, { camisa: "#8f949f", camisaSombra: "#767b86", pantalon: "#8f949f" }) : c;
    return hacerPJ(Object.assign({}, o, { ropa: nino ? "jersey" : (o.preso ? "liso" : "abierta"), numero: "1", mangaLarga: !nino && !o.preso }), cc, p, cab);
  },
  // Rulo: bajito, gorra azul con estrella y camiseta azul con el 3. Siempre enfadado.
  rulo(o) {
    o = Object.assign({ t: 0, semilla: 14, id: "rulo", edad: "adulto" }, o);
    const c = Object.assign({}, PALETA.rulo, o.colores || {});
    const nino = o.edad === "nino";
    const cab = { piel: c.piel, sombra: c.sombra, labio: c.labio, ancho: 0.96, pelo: "rapado", vello: nino ? null : "perillaFina", nino, gorro: "gorra", colorGorro: "#2b4a8a", ceja: 18 };
    return hacerPJ(Object.assign({}, o, { ropa: "jersey", numero: "3" }), c, nino ? Object.assign({}, PROP.ninoB, { cadera: 86 }) : PROP.bajo, cab);
  },
  // Doña Rosa: madre de Leo y Marcos, dueña del bar Casa Rosa.
  rosa(o) {
    o = Object.assign({ t: 0, semilla: 16, id: "rosa" }, o);
    const c = Object.assign({}, PALETA.rosa, o.colores || {});
    const cab = { piel: c.piel, sombra: c.sombra, labio: c.labio, ancho: 1.0, pelo: "mono", vello: null, ceja: -8, gafas: o.gafas ? "redondas" : null };
    return hacerPJ(Object.assign({}, o, { ropa: "vestido" }), c, PROP.adulta, cab);
  },
  // Comisario Garrido: traje gris, calvo, bigote; gafas de sol opcionales.
  garrido(o) {
    o = Object.assign({ t: 0, semilla: 15, id: "garrido" }, o);
    const c = Object.assign({}, PALETA.garrido, o.colores || {});
    const cab = { piel: c.piel, sombra: c.sombra, labio: c.labio, ancho: 1.06, pelo: "calvo", vello: "bigote", gafas: o.gafas ? "sol" : null, ceja: 16, parpado: 0.3 };
    return hacerPJ(Object.assign({}, o, { ropa: "abierta", mangaLarga: true }), c, Object.assign({}, PROP.hombre, { hombroAncho: 62, caderaAncho: 34, grosorBrazo: 30 }), cab);
  },
  // Los Cuervos: la banda rival (negro y pañuelo turquesa).
  cuervo(o) {
    o = Object.assign({ t: 0, semilla: 17, id: "cuervo" }, o);
    const c = Object.assign({}, PALETA.cuervo, o.colores || {});
    const cab = { piel: c.piel, sombra: c.sombra, labio: c.labio, ancho: 1.0, pelo: "rapado", vello: o.vello === undefined ? "perillaFina" : o.vello, gafas: o.gafas ? "sol" : null, gorro: "bandana", colorGorro: TURQUESA, ceja: 14 };
    return hacerPJ(Object.assign({}, o, { ropa: "liso" }), c, PROP.hombre, cab);
  },
  // guardaespaldas de traje negro
  guardia(o) {
    o = Object.assign({ t: 0, semilla: 18, id: "guardia" }, o);
    const c = Object.assign({}, PALETA.cuervo, { piel: "#5e3c2a", sombra: "#4a2e20", camisa: "#1d1d24", camisaSombra: "#121218", interior: "#f4f2ec", pantalon: "#1d1d24", zapato: "#111", suela: "#333" }, o.colores || {});
    const cab = { piel: c.piel, sombra: c.sombra, labio: c.labio, ancho: 1.04, pelo: "calvo", vello: null, gafas: "sol", ceja: 10 };
    return hacerPJ(Object.assign({}, o, { ropa: "abierta", mangaLarga: true }), c, Object.assign({}, PROP.hombre, { hombroAncho: 62, grosorBrazo: 30 }), cab);
  },
  // bebé (Fermín, cero años) envuelto en una manta naranja
  bebeB(o) {
    const t = o.t || 0;
    const c = PALETA.tocho;
    let s = "";
    s += S.path("M-80,0 C-96,-60 -90,-118 -56,-140 L56,-140 C90,-118 96,-60 80,0 Z", NARANJA, TINTA, GROSOR);
    s += S.path("M-56,-140 C-20,-110 20,-110 56,-140 C40,-124 20,-112 0,-110 C-20,-112 -40,-124 -56,-140 Z", NARANJA_OSC, TINTA, 4);
    s += S.path("M-66,-44 q66,24 132,0", "none", NARANJA_OSC, 6);
    const cab = cabezaBarrio({ piel: c.piel, sombra: c.sombra, labio: c.labio, ancho: 1.16, pelo: null, papada: true, mofletes: true, nino: true, ceja: -6 }, Object.assign({ boca: "o" }, o.cara || {}), t, 3);
    s += S.g(cab, `translate(0,${-120 + Math.sin(t * 2) * 1.5}) scale(0.78)`, `class="cabeza"`);
    s += S.path("M-6,-262 q-14,-18 6,-26 q-4,12 10,14", "none", NEGRO_PELO, 6); // ricito
    const sx = (o.flip ? -1 : 1) * (o.s || 1);
    return S.g(s, `translate(${U.f(o.x || 0)},${U.f(o.y || 0)}) rotate(${U.f(o.rot || 0)}) scale(${U.f(sx)},${U.f(o.s || 1)})`, `data-pj="${o.id || "bebe"}"`);
  },
});

// ----------------------------------------------------------------------------------- objetos
function bocadilloComida(x, y, s = 1, rot = 0) {
  let g = S.path("M-60,-8 C-60,-34 60,-34 60,-8 Z", "#e2a95e", TINTA, 5);
  g += S.path("M-62,-8 q10,10 20,0 t20,0 t20,0 t20,0 t20,0 t20,0", "none", "#6cbf4a", 9);
  g += S.rect(-58, -6, 116, 10, "#d9534f", 3, TINTA, 3) + S.rect(-58, 4, 116, 8, "#f2c94c", 2);
  g += S.path("M-60,12 C-60,30 60,30 60,12 Z", "#e2a95e", TINTA, 5);
  g += S.circ(-20, -22, 2.5, "#fff3d0") + S.circ(10, -26, 2.5, "#fff3d0") + S.circ(34, -20, 2.5, "#fff3d0");
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) rotate(${rot}) scale(${s})`);
}
function hamburguesa(x, y, s = 1) {
  let g = S.path("M-50,-10 C-50,-60 50,-60 50,-10 Z", "#e2a95e", TINTA, 5);
  g += S.path("M-54,-10 q9,10 18,0 t18,0 t18,0 t18,0 t18,0 t18,0", "none", "#6cbf4a", 9);
  g += S.rect(-52, -6, 104, 16, "#7a4a2a", 6, TINTA, 4) + S.path("M-50,12 l100,0 l-14,10 l-14,-6 l-14,8 l-14,-8 l-14,8 l-14,-8 z", "#f2c94c", "none");
  g += S.rect(-50, 14, 100, 20, "#e2a95e", 8, TINTA, 5);
  for (const [a, b] of [[-24, -36], [0, -42], [22, -34]]) g += S.elip(a, b, 4, 2.5, "#fff3d0");
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) scale(${s})`);
}
function telefonoMovil(x, y, s = 1) {
  return S.g(S.rect(-20, -46, 40, 92, "#2a2a30", 8, TINTA, 5) + S.rect(-14, -36, 28, 30, "#8fe0a8", 3) + S.rect(-14, 2, 28, 34, "#444", 3) + S.linea(12, -46, 12, -70, TINTA, 5), `translate(${U.f(x)},${U.f(y)}) scale(${s})`);
}
function pistola(x, y, s = 1, rot = -60) {
  const g = S.path("M0,-8 L56,-8 L56,6 L18,6 L14,26 L0,26 Z", "#2a2a30", TINTA, 4) + S.rect(46, -12, 8, 6, "#2a2a30", 1, TINTA, 2);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) rotate(${rot}) scale(${s})`);
}
function fajo(x, y, s = 1, rot = 0) {
  let g = "";
  for (let k = 0; k < 4; k++) g += S.rect(-70, -26 - k * 10, 140, 52, "#8fcf7a", 5, TINTA, 4);
  g += S.rect(-14, -60, 28, 60, "#e8e2c0", 2, TINTA, 3) + S.texto(0, -22, "$", 30, "#3d7a2a", { fuente: "Lilita" });
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) rotate(${rot}) scale(${s})`);
}
