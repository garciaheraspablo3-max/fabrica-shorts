/* ¿Y si nacieras como el traidor del barrio? — historia y personajes originales.
 * Barrio de Los Naranjos, Puerto Ciprés. Tocho (Fermín) es el simpático de la pandilla… y el que la vende.
 * Cada plano: voz (narración), fondo, cámara y dibujo. Las anclas "@palabra" se sincronizan con la voz real. */
"use strict";
const CALLE = 995;   // pies en exteriores (calle)
const SUELO = 975;   // pies en interiores
const CAM = (x, y, z, x2, y2, z2, ease) => ({ de: [x, y, z], a: [x2 === undefined ? x : x2, y2 === undefined ? y : y2, z2 === undefined ? z * 1.05 : z2], ease });
const con = (c, o, extra) => Object.assign({ t: c.t }, extra || {}, o);
const TO = (c, o) => P.tocho(con(c, o));
const TON = (c, o) => P.tocho(con(c, o, { edad: "nino" }));
const LE = (c, o) => P.leo(con(c, o));
const LEN = (c, o) => P.leo(con(c, o, { edad: "nino" }));
const MA = (c, o) => P.marcos(con(c, o));
const MAN = (c, o) => P.marcos(con(c, o, { edad: "nino" }));
const RU = (c, o) => P.rulo(con(c, o));
const RUN = (c, o) => P.rulo(con(c, o, { edad: "nino" }));
const GA = (c, o) => P.garrido(con(c, o));
const ROSA = (c, o) => P.rosa(con(c, o));
const CU = (c, o) => P.cuervo(con(c, o));
const GUA = (c, o) => P.guardia(con(c, o));
const MAMA = (c, o) => P.rosa(con(c, o, { id: "mama", colores: { camisa: "#5a8ac0", camisaSombra: "#4a74a4", piel: "#c48a5e", sombra: "#a5704a", labio: "#8a5238" } }));
const AVISO = "Historia y personajes originales.";

// poses propias
POSES.abrazo = { brazoI: [72, 34], brazoD: [64, 40], piernaI: [-4, 0], piernaD: [4, 0], delante: [0, 1], cabezaRot: 6 };
POSES.come = { brazoI: [-9, 6], brazoD: [150, 122], piernaI: [-4, 0], piernaD: [4, 0] };
POSES.comeSentado = { brazoI: [-10, 30], brazoD: [150, 122], piernaI: [80, -85], piernaD: [86, -88], agacha: 70 };
POSES.asiente = { brazoI: [-9, 6], brazoD: [9, -6], piernaI: [-4, 0], piernaD: [4, 0], cabezaRot: 8 };
POSES.ríe = { brazoI: [-30, 60], brazoD: [30, -60], piernaI: [-6, 0], piernaD: [6, 0], cabezaRot: -10, inclina: -4 };
POSES.dedos = { brazoI: [-9, 6], brazoD: [-20, 20], piernaI: [-4, 0], piernaD: [4, 0] }; // mano derecha a la espalda
POSES.telefonoOreja = { brazoI: [-9, 6], brazoD: [160, 150], piernaI: [-4, 0], piernaD: [4, 0] };
POSES.mapa = { brazoI: [120, 60], brazoD: [110, 70], piernaI: [70, -80], piernaD: [80, -90], agacha: 60, delante: [0, 1] };
function poseBici(t, vel = 1) {
  const f = t * 8 * vel;
  return { brazoI: [62, 12], brazoD: [70, 4], piernaI: [62 + Math.sin(f) * 22, -70 - Math.cos(f) * 22], piernaD: [62 - Math.sin(f) * 22, -70 + Math.cos(f) * 22], agacha: 40, inclina: 10 };
}
function poseMoto() { return { brazoI: [64, 10], brazoD: [72, 4], piernaI: [70, -80], piernaD: [76, -84], agacha: 62, inclina: 8 }; }

// ---------------------------------------------------------------------------- piezas propias del episodio
function gentio(c, x, y, n, sem = 0) { // siluetas de luto con paraguas
  let s = "";
  for (let i = 0; i < n; i++) {
    const px = x + i * 170 + U.azar(i + sem) * 40, py = y + U.azar(i * 3 + sem) * 20;
    s += S.g(S.path("M-50,0 L-40,-200 C-40,-260 40,-260 40,-200 L50,0 Z", "#1d1b24", TINTA, 4) + S.circ(0, -270, 42, "#2a2630", TINTA, 4), `translate(${U.f(px)},${U.f(py)})`);
    if (i % 2 === 0) s += paraguas(px + 20, py - 320, 0.9, "#141218", Math.sin(c.t + i) * 3);
  }
  return s;
}
function contador(x, y, titulo, valor, k = 1, o = {}) {
  const s = S.rect(-260, -110, 520, 220, o.fondo || "#17161d", 24, "#fff", 6) + S.texto(0, -42, titulo, 40, o.colorTitulo || "#ffd23f", { fuente: "Lilita" }) +
    S.texto(0, 70, valor, 110, "#fff", { fuente: "Lilita", borde: TINTA, bordeAncho: 8 });
  return G.seguro(G.pop(x, y, k, s, o.rot || 0));
}
function tic(x, y, k, ok = true) { // ✓ / ✗ en círculo
  return G.pop(x, y, k, S.circ(0, 0, 40, ok ? "#2f9e4f" : "#c8323c", "#fff", 6) + S.path(ok ? "M-18,0 l12,14 l24,-28" : "M-16,-16 l32,32 M16,-16 l-32,32", "none", "#fff", 10));
}
function tachar(x, y, w, k, color = "#c8323c") { return k > 0 ? S.path(`M${x - w / 2},${y + 10} l${U.f(w * k)},${U.f(-20 * k)}`, "none", color, 14) : ""; }
function balanza(c, x, y, incl, k = 1) {
  const r = U.rad(incl);
  const ax = Math.cos(r) * 360, ay = Math.sin(r) * 360;
  let s = S.rect(-18, -420, 36, 420, "#c9a35b", 6, TINTA, 6) + S.path("M-160,0 L160,0 L110,-40 L-110,-40 Z", "#c9a35b", TINTA, 6) + S.circ(0, -430, 26, "#e8c675", TINTA, 5);
  s += S.path(`M${U.f(-ax)},${U.f(-430 - ay)} L${U.f(ax)},${U.f(-430 + ay)}`, "none", TINTA, 22) + S.path(`M${U.f(-ax)},${U.f(-430 - ay)} L${U.f(ax)},${U.f(-430 + ay)}`, "none", "#e8c675", 12);
  const plato = (px, py, cont, txt) => S.path(`M${U.f(px)},${U.f(py)} L${U.f(px - 120)},${U.f(py + 170)} M${U.f(px)},${U.f(py)} L${U.f(px + 120)},${U.f(py + 170)}`, "none", TINTA, 4) +
    S.path(`M${U.f(px - 150)},${U.f(py + 170)} Q${U.f(px)},${U.f(py + 250)} ${U.f(px + 150)},${U.f(py + 170)} Z`, "#e8c675", TINTA, 6) + S.g(cont, `translate(${U.f(px)},${U.f(py + 150)})`) +
    S.texto(px, py + 310, txt, 52, "#fff", { fuente: "Lilita", borde: TINTA, bordeAncho: 7 });
  s += plato(-ax, -430 - ay, S.path("M0,10 l-40,-40 a24,24 0 0 1 40,-24 a24,24 0 0 1 40,24 z", NARANJA, TINTA, 5), "LEALTAD");
  s += plato(ax, -430 + ay, sacoDinero(0, -10, 0.9), "DINERO");
  return G.pop(x, y, k, s);
}
function dedosCruzados(x, y, s = 1, piel = "#7a4b32") {
  const g = S.circ(0, 0, 20, piel, TINTA, 5) + S.path("M-6,-14 L4,-58", "none", TINTA, 15) + S.path("M-6,-14 L4,-58", "none", piel, 7) + S.path("M8,-14 L-6,-56", "none", TINTA, 15) + S.path("M8,-14 L-6,-56", "none", piel, 7);
  return S.g(g, `translate(${x},${y}) scale(${s})`);
}
function calendario(x, y, k, kCirc) {
  let s = `<g filter="url(#sombraG)">` + S.rect(-260, -230, 520, 460, "#fbfaf6", 14, TINTA, 6) + `</g>` + S.rect(-260, -230, 520, 90, "#c8323c", 14, TINTA, 6) + S.texto(0, -168, "AGOSTO", 48, "#fff", { fuente: "Lilita" });
  for (let i = 0; i < 28; i++) s += S.texto(-200 + (i % 7) * 66, -90 + Math.floor(i / 7) * 74, String(i + 1), 34, "#444", { fuente: "Lilita" });
  if (kCirc > 0) { const L = 400; s += `<ellipse cx="${-200 + 3 * 66}" cy="${-90 + 2 * 74 - 12}" rx="44" ry="36" fill="none" stroke="#c8323c" stroke-width="9" stroke-dasharray="${L}" stroke-dashoffset="${U.f(L * (1 - kCirc))}"/>`; }
  return G.pop(x, y, k, s, -3);
}
function sello(x, y, txt, k, rot = -12, color = "#c8323c") {
  if (k <= 0) return "";
  const ks = 1 + (1 - E.out(U.clamp(k))) * 1.6;
  return G.seguro(`<g transform="translate(${x},${y}) rotate(${rot}) scale(${U.f(ks)})" opacity="${U.f(U.clamp(k * 4))}">` + S.rect(-330, -90, 660, 180, "none", 20, color, 16) + S.texto(0, 38, txt, 110, color, { fuente: "Lilita", espaciado: 6 }) + `</g>`);
}
function tarta(x, y, mitad = false, velas = 5) {
  let s = S.rect(x - 140, y - 120, 280, 120, "#fff2d6", 14, TINTA, 6) + S.rect(x - 140, y - 120, 280, 30, NARANJA, 12, TINTA, 5);
  if (mitad) s += S.path(`M${x},${y - 124} L${x + 146},${y - 124} L${x + 146},${y + 4} L${x},${y + 4} Z`, "#c49a6a") + S.path(`M${x},${y - 120} L${x},${y}`, "none", TINTA, 6) + S.circ(x + 40, y - 6, 8, "#fff2d6") + S.circ(x + 90, y - 2, 6, "#fff2d6");
  for (let i = 0; i < velas; i++) { const cx = x - 110 + i * 50; if (mitad && cx > x) continue; s += S.rect(cx - 6, y - 180, 12, 60, i % 2 ? "#7ed6ff" : "#ffd23f", 3, TINTA, 3) + S.path(`M${cx},${y - 204} q-10,14 0,20 q10,-6 0,-20z`, "#ffb02e", "#e07a00", 2); }
  return s;
}
function plato(x, y, s = 1, lleno = true) {
  let g = S.elip(0, 0, 90, 26, "#f4f4f0", TINTA, 5) + S.elip(0, -4, 60, 16, "#e6e6e0");
  if (lleno) g += S.elip(-20, -14, 30, 14, "#c97a3a", TINTA, 4) + S.elip(24, -12, 26, 12, "#f2c94c", TINTA, 4) + S.circ(4, -22, 10, "#6cbf4a", TINTA, 3);
  return S.g(g, `translate(${x},${y}) scale(${s})`);
}
function barrotes(x, y, w, h) {
  let s = "";
  for (let k = 0; k <= w / 70; k++) s += S.rect(x + k * 70 - 8, y, 16, h, "#7a7d88", 6, TINTA, 4);
  return s + S.rect(x - 20, y, w + 40, 26, "#5a5d68", 4, TINTA, 5) + S.rect(x - 20, y + h - 26, w + 40, 26, "#5a5d68", 4, TINTA, 5);
}
function puertaSala(x, y, k, contra = 0) { // puerta doble que se abre, con contraluz
  let s = S.rect(x - 200, y - 520, 400, 520, contra ? "#fff6dc" : "#1a1622", 4, TINTA, 6);
  if (contra) s += S.rect(x - 400, y - 600, 800, 700, "url(#gFoco)", 0, "none", 0, `opacity="${U.f(contra)}"`);
  const a = 1 - E.inOut(U.clamp(k));
  s += S.rect(x - 200, y - 520, 200 * a, 520, "#6b3a2a", 4, TINTA, 6) + S.rect(x + 200 - 200 * a, y - 520, 200 * a, 520, "#6b3a2a", 4, TINTA, 6);
  s += S.rect(x - 220, y - 540, 440, 30, "#b89a5a", 4, TINTA, 5);
  return s;
}
function siluetaLeo(x, y, s = 1, op = 1) { // sudadera roja a contraluz
  const g = S.path("M-60,0 L-52,-170 L-76,-340 L-56,-372 L56,-372 L76,-340 L52,-170 L60,0 Z", "#0d0b10") +
    S.path("M-50,-360 L50,-360 L44,-190 L-44,-190 Z", "#c8323c", "none", 0, `opacity="0.75"`) + S.path("M-56,-372 C-60,-470 60,-470 56,-372 Z", "#3a0f14") + S.circ(0, -420, 36, "#0d0b10");
  return S.g(g, `translate(${x},${y}) scale(${s})`, `opacity="${U.f(op)}"`);
}
function mapaMano(c) { // el mapa desplegado que Tocho sujeta en la moto
  const k = Math.sin(c.t * 9) * 3;
  const m = S.rect(-90, -64, 180, 128, "#efe3c2", 6, TINTA, 5) + S.path("M-30,-64 v128 M30,-64 v128", "none", "#c9b98a", 4) + S.path("M-70,40 C-30,-10 10,40 60,-30", "none", "#c8323c", 5, `stroke-dasharray="10 8"`) + S.texto(40, -34, "?", 44, "#c8323c", { fuente: "Lilita" });
  return S.g(m, `translate(840,${U.f(700 + k)}) rotate(${U.f(-8 + k)})`);
}
function cartelNegro(c, lineas, k = 1) {
  return S.op(S.rect(-300, -300, W + 600, H + 600, "#0d0b12") + lineas.map((l, i) => S.texto(960, 540 + i * 100 - (lineas.length - 1) * 50, l, 70, "#f3e6c8", { fuente: "Lora", peso: 700 })).join(""), k);
}
function camaraVigil(x, y, s, cont, etiq) {
  return S.g(S.rect(-200, -130, 400, 260, "#0e1410", 10, TINTA, 6) + `<g opacity="0.8">${cont}</g>` + S.texto(-180, -96, etiq, 26, "#7cff9a", { fuente: "Lilita", ancla: "start" }) + S.circ(170, -104, 9, "#ff3344"), `translate(${x},${y}) scale(${s})`);
}

// ============================================================================ PLANOS
const PLANOS = [];
const add = p => PLANOS.push(p);

// ---------------------------------------------------------------- GANCHO
add({
  voz: "Estás delante de lo que queda del bar de Doña Rosa.", fondo: "barQuemado", fv: c => ({ t: c.t }), musica: "triste", sfx: [["lluvia", 0, 0.5]],
  cam: CAM(960, 560, 1.0, 1040, 480, 1.25),
  dibujar(c) { return gentio(c, -80, 1000, 3) + gentio(c, 1480, 1010, 3, 5) + LE(c, { x: 1170, y: CALLE, flip: true, pose: "quieto", cara: { boca: "triste", parpado: 0.4 } }) + TO(c, { x: 900, y: CALLE, pose: "quieto", cara: { boca: "plana" } }) + c.pantalla(lluvia(c.t, 0.45)); },
});
add({
  voz: "Abrazas a tu mejor amigo.", fondo: "barQuemado", fv: c => ({ t: c.t }), sfx: [["lluvia", 0, 0.35]],
  cam: CAM(1030, 560, 1.4, 1030, 540, 1.5),
  dibujar(c) {
    const k = c.in("@abrazas", 0.6);
    return LE(c, { x: 1150 - k * 60, y: SUELO, flip: true, pose: "quieto", cara: { boca: "triste", parpado: 0.5, lagrima: true } }) +
      TO(c, { x: 900 + k * 40, y: CALLE, pose: mezclaPose("quieto", "abrazo", k), cara: { boca: "plana" } }) +
      G.etiqueta(1100, 300, "LEO", c.pop("@amigo"), { tam: 40, de: "leo" }) + c.pantalla(lluvia(c.t, 0.4));
  },
});
add({
  voz: "Le prometes que encontrarás al culpable.", fondo: "barQuemado", fv: c => ({ t: c.t }), sfx: [["lluvia", 0, 0.35]],
  cam: CAM(1000, 540, 1.5, 990, 520, 1.6),
  dibujar(c) {
    return LE(c, { x: 1090, y: CALLE, flip: true, pose: "quieto", cara: { boca: "triste", parpado: 0.5 } }) + TO(c, { x: 940, y: CALLE, pose: "abrazo", cara: { boca: "abierta" } }) +
      G.bocadillo(640, 270, ["Lo encontraremos,", "hermano."], c.pop("@prometes"), { cola: [150, 100], de: "tocho" }) + c.pantalla(lluvia(c.t, 0.4));
  },
});
add({
  voz: "Y no vas a tener que buscar mucho.", fondo: "barQuemado", fv: c => ({ t: c.t }), sfx: [["lluvia", 0, 0.3]],
  cam: CAM(1000, 575, 2.2, 1000, 570, 2.5),
  dibujar(c) { return LE(c, { x: 1090, y: CALLE, flip: true, pose: "quieto", cara: { boca: "triste", parpado: 0.5 } }) + TO(c, { x: 940, y: CALLE, pose: "abrazo", cara: { boca: "plana" } }) + c.pantalla(lluvia(c.t, 0.35)); },
});
add({
  voz: "Porque sabes perfectamente quién ha sido.", fondo: "barQuemado", fv: c => ({ t: c.t }), musica: "tension", sfx: [["latido", "@sabes", 0.8], ["telefono", "@perfectamente", 0.4]],
  cam: CAM(1060, 560, 1.7, 1080, 540, 2.0),
  dibujar(c) {
    // recuerdo: el mensaje que mandaste aquella noche
    const k = c.in("@perfectamente", 0.5, "back");
    const reflejo = G.pop(1330, 760, k, S.g(telefonoMovil(0, 0, 2.2), "") + S.rect(-150, -330, 300, 150, "#fbfaf6", 14, TINTA, 5) + S.texto(0, -280, "Esta noche.", 34, "#222", { fuente: "Mano" }) + S.texto(0, -230, "Casa Rosa.", 34, "#c8323c", { fuente: "Mano" }), 6);
    return LE(c, { x: 1090, y: CALLE, flip: true, pose: "quieto", cara: { boca: "triste" } }) + TO(c, { x: 940, y: CALLE, pose: "abrazo", cara: { boca: "plana", sudor: c.ya("@quien") } }) + reflejo + c.pantalla(lluvia(c.t, 0.3));
  },
});
add({
  voz: "Tú.", fondo: "oscuro", fv: { foco: 0.2 }, trans: "flash", tras: 0.9, sfx: [["golpe", 0.05, 1]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.06),
  dibujar(c) { c.temblor(0.05, 0.4, 14); return TO(c, { x: 960, y: 1040, s: 1.1, pose: "quieto", cara: { boca: "plana", ceja: 10 } }) + G.titular(960, 200, "TÚ", c.pop(0.05), { tam: 170, color: "#ff5a5a" }); },
});
add({
  fondo: "oscuro", dur: 3.4, trans: "fundido", musica: "barrio", sfx: [["golpeSuave", 0.2, 0.8]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) {
    return S.op(S.texto(960, 300, "¿Y si nacieras como", 76, "#f3e6c8", { fuente: "Lora", peso: 700 }), c.in(0.2, 0.6)) +
      G.titular(960, 440, "EL TRAIDOR DEL BARRIO?", c.pop(0.7), { tam: 112, color: NARANJA }) +
      TO(c, { x: 960, y: 1060, s: 0.7, pose: "cruzados", cara: { boca: "sonrisaLeve" } });
  },
});
add({
  fondo: "mesa", dur: 3.6, trans: "zoom", musica: "cuento", sfx: [["pagina", 0.9, 1]],
  cam: CAM(960, 560, 1.0, 960, 540, 1.08),
  dibujar(c) {
    const bebe = P.bebeB({ x: 1220, y: 640, t: c.t, s: 0.9 });
    return G.libro(960, 540, c.entre(0.7, 2.0), { nombre: "Fermín", izq: ["El niño", "del", "bocadillo"], capitulo: "Capítulo 1", derTitulo: "La vida de Fermín", pagina: bebe, edad: "tú, 0 años" });
  },
});

// ---------------------------------------------------------------- CAPÍTULO 1
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO 1", "El niño del bocadillo"); } });
add({
  voz: "Naces en Puerto Ciprés, y te llaman Fermín.", fondo: "salon", trans: "fundido",
  cam: CAM(960, 600, 1.1, 900, 640, 1.25),
  dibujar(c) {
    G.rotulo(c, "PUERTO CIPRÉS");
    let s = S.rect(620, 760, 460, 30, "#c99a5b", 8, TINTA, 5) + P.bebeB({ x: 850, y: 900, t: c.t, s: 1.0 }) + S.rect(620, 880, 460, 100, "#f4f1fa", 12, TINTA, 6);
    for (let j = 0; j < 8; j++) s += S.rect(640 + j * 56, 790, 12, 90, "#c99a5b", 4, TINTA, 3);
    return s + G.etiqueta(850, 520, "FERMÍN, 0 AÑOS", c.pop("@fermin"), { tam: 42, de: "bebe" });
  },
});
add({
  voz: "Tu primera palabra no es «mamá».", fondo: "salon",
  cam: CAM(1000, 560, 1.2, 1000, 540, 1.28),
  dibujar(c) {
    let s = MAMA(c, { x: 1220, y: SUELO, flip: true, pose: "senala", cara: { boca: "sonrisa" } }) + S.rect(620, 760, 460, 30, "#c99a5b", 8, TINTA, 5) + P.bebeB({ x: 850, y: 900, t: c.t, s: 1.0, cara: { boca: "plana" } }) + S.rect(620, 880, 460, 100, "#f4f1fa", 12, TINTA, 6);
    for (let j = 0; j < 8; j++) s += S.rect(640 + j * 56, 790, 12, 90, "#c99a5b", 4, TINTA, 3);
    return s + G.bocadillo(1380, 250, ["Di «mamá»,", "Fermín…"], c.pop(0.3), { cola: [-130, 100], de: "mama" });
  },
});
add({
  voz: "Es «más».", fondo: "salon", tras: 0.5, sfx: [["pop", "@mas", 0.9]],
  cam: CAM(860, 640, 1.9, 860, 640, 2.1),
  dibujar(c) {
    let s = S.rect(620, 760, 460, 30, "#c99a5b", 8, TINTA, 5) + P.bebeB({ x: 850, y: 900, t: c.t, s: 1.0, cara: { boca: "abierta" } }) + S.rect(620, 880, 460, 100, "#f4f1fa", 12, TINTA, 6);
    for (let j = 0; j < 8; j++) s += S.rect(640 + j * 56, 790, 12, 90, "#c99a5b", 4, TINTA, 3);
    return s + G.bocadillo(1040, 520, "¡MÁS!", c.pop("@mas"), { cola: [-120, 90], tam: 60, de: "bebe" }) + plato(1080, 770, 0.8, false);
  },
});
add({
  voz: "Y a partir de ahí, ya no paras.", fondo: "salon", fv: { nevera: true }, sfx: [["calculadora", "@paras", 0.5]],
  cam: CAM(900, 560, 1.05, 900, 540, 1.1),
  dibujar(c) {
    const k = c.entre("@partir", "fin", "in");
    const n = Math.round(1 + k * 9998);
    return TON(c, { x: 640, y: SUELO, pose: "come", lleva: "bocadillo", cara: { boca: "sonrisa", llena: Math.sin(c.t * 6) > 0 } }) + contador(1300, 420, "MERIENDAS", n.toLocaleString("es-ES"), c.pop(0.2));
  },
});
add({
  voz: "A los tres años, ya nadie te llama Fermín. Te llaman Tocho.", fondo: "salon", fv: { nevera: true }, sfx: [["pop", "@tocho", 0.8]],
  cam: CAM(860, 600, 1.15, 860, 590, 1.22),
  dibujar(c) { return TON(c, { x: 640, y: SUELO, pose: "victoria", lleva: "bocadillo", cara: { boca: "sonrisa" } }) + S.op(S.texto(1160, 400, "FERMÍN", 60, "#555", { fuente: "Lilita" }), 1 - 0.5 * c.in("@nadie", 0.3)) + tachar(1160, 380, 300, c.in("@nadie", 0.3)) + G.titular(1160, 560, "TOCHO", c.pop("@tocho"), { tam: 120, color: NARANJA }); },
});
add({
  voz: "Creces en el barrio de Los Naranjos.", fondo: "barrio", fv: c => ({ desp: Math.round(c.t * 120), grafiti: true, t: c.t }), musica: "barrio", trans: "barrido",
  cam: CAM(960, 560, 1.0, 960, 560, 1.03),
  dibujar(c) { G.rotulo(c, "LOS NARANJOS"); return TON(c, { x: 820, y: CALLE, andar: { vel: 0.9 }, lleva: "bocadillo", cara: { boca: "sonrisaLeve" } }); },
});
add({
  voz: "Allí conoces a Marcos, que manda,", fondo: "barrio", fv: { aro: true },
  cam: CAM(960, 600, 1.15, 1000, 600, 1.2),
  dibujar(c) { return MAN(c, { x: 1250, y: CALLE, pose: "senala", flip: true, cara: { boca: "mueca", ceja: 10 } }) + TON(c, { x: 560, y: CALLE, pose: "quieto", lleva: "bocadillo" }) + G.etiqueta(1250, 470, "MARCOS · EL QUE MANDA", c.pop("@marcos"), { tam: 38, de: "marcos" }); },
});
add({
  voz: "a su hermano Leo, que le sigue,", fondo: "barrio", fv: { aro: true },
  cam: CAM(1000, 600, 1.15, 1040, 600, 1.2),
  dibujar(c) {
    const k = c.in("@sigue", 0.6);
    return MAN(c, { x: 1250, y: CALLE, pose: "senala", flip: true }) + LEN(c, { x: 1460 - k * 40, y: CALLE, flip: true, andar: k < 1 && k > 0 ? { vel: 1 } : null, cara: { boca: "sonrisa", mirada: [-1, 0] } }) +
      TON(c, { x: 560, y: CALLE, pose: "quieto", lleva: "bocadillo" }) + G.etiqueta(1430, 500, "LEO · EL QUE SIGUE", c.pop("@leo"), { tam: 38, de: "leo" });
  },
});
add({
  voz: "y a Rulo, que se enfada por todo.", fondo: "barrio", fv: { aro: true }, sfx: [["rugido", "@enfada", 0.4]],
  cam: CAM(960, 600, 1.0, 900, 600, 1.08),
  dibujar(c) {
    let s = MAN(c, { x: 1250, y: CALLE, pose: "senala", flip: true }) + LEN(c, { x: 1420, y: CALLE, flip: true }) + RUN(c, { x: 360, y: CALLE, pose: "enfadado", cara: { boca: "grito", ceja: 26 } }) + TON(c, { x: 640, y: CALLE, pose: "quieto", lleva: "bocadillo" });
    if (c.ya("@enfada")) for (let i = 0; i < 3; i++) { const k = (c.t * 1.4 + i / 3) % 1; s += S.op(S.circ(320 + i * 40, 470 - k * 120, 16 + k * 20, "#fff", TINTA, 3), 1 - k); }
    return s + G.etiqueta(360, 420, "RULO · SIEMPRE ENFADADO", c.pop("@rulo"), { tam: 38, de: "rulo" });
  },
});
add({
  voz: "Tú eres el simpático.", fondo: "barrio", fv: { aro: true }, sfx: [["brillo", "@simpatico", 0.6]],
  cam: CAM(700, 620, 1.5, 680, 600, 1.6),
  dibujar(c) { return RUN(c, { x: 360, y: CALLE, pose: "cruzados", cara: { boca: "mueca" } }) + TON(c, { x: 680, y: CALLE, pose: "saluda", lleva: null, cara: { boca: "sonrisa" } }) + G.etiqueta(680, 470, "EL SIMPÁTICO", c.pop("@simpatico"), { tam: 44, fondo: "#ffd23f", de: "tocho" }); },
});
add({
  voz: "El que habla bonito y cae bien.", fondo: "barrio", fv: { aro: true },
  cam: CAM(960, 600, 1.1, 960, 590, 1.15),
  dibujar(c) {
    let s = MAN(c, { x: 1200, y: CALLE, flip: true, cara: { boca: "sonrisa" } }) + LEN(c, { x: 1420, y: CALLE, flip: true, cara: { boca: "sonrisa" } }) + RUN(c, { x: 360, y: CALLE, pose: "relajado", cara: { boca: "sonrisaLeve" } }) +
      TON(c, { x: 760, y: CALLE, pose: "senala", cara: { boca: "sonrisa" } });
    for (let i = 0; i < 4; i++) { const k = (c.t * 0.6 + i / 4) % 1; const hx = 1000 + Math.sin(k * 5 + i * 2) * 60 + (i - 1.5) * 90, hy = 560 - k * 240; s += S.op(S.path(`M${hx},${hy + 18} l-18,-18 a10,10 0 0 1 18,-12 a10,10 0 0 1 18,12 z`, "#ff6f91", TINTA, 4), Math.sin(k * Math.PI)); }
    return s;
  },
});
add({
  voz: "Nadie vigila al simpático.", fondo: "barrio", fv: { aro: true }, musica: "misterio",
  cam: CAM(760, 700, 1.6, 760, 720, 2.3, "in"),
  dibujar(c) {
    c.saturacion = 1 - c.in("@vigila", 1.2) * 0.5;
    return MAN(c, { x: 1200, y: CALLE, flip: true }) + LEN(c, { x: 1420, y: CALLE, flip: true }) + TON(c, { x: 760, y: CALLE, pose: "quieto", cara: { boca: "sonrisaLeve", mirada: [1, 0], parpado: c.ya("@vigila") ? 0.35 : 0 } });
  },
});
add({
  voz: "Acuérdate de eso.", fondo: "oscuro", fv: { foco: 0.2 }, tras: 0.6, trans: "fundido",
  cam: CAM(960, 540, 1.0, 960, 540, 1.04),
  dibujar(c) { return G.titular(960, 540, "ACUÉRDATE DE ESO", c.pop("@acuerdate"), { tam: 100, color: "#ffd23f" }) + S.op(S.texto(960, 680, "(luego te lo pregunto)", 46, "#c9c4d6", { fuente: "Mano" }), c.in("@eso", 0.5)); },
});
add({
  voz: "En las carreras de bicis llegas el último.", fondo: "barrio", fv: c => ({ desp: Math.round(c.t * 520), t: c.t }), musica: "comica", trans: "barrido", sfx: [["whoosh", 0.3, 0.5]],
  cam: CAM(960, 600, 1.0, 960, 600, 1.0),
  dibujar(c) {
    const r = (x, quien, fn, o) => bici(x, CALLE, 0.95, c.t * 12, o.color) + fn(c, Object.assign({ x: x - 6, y: CALLE - 86, pose: poseBici(c.t, 1.4), cara: { boca: "sonrisa" } }, o.o || {}));
    return r(1500, "marcos", MAN, { color: NARANJA }) + r(1200, "leo", LEN, { color: "#d9433b" }) + r(900, "rulo", RUN, { color: "#3b6fd1", o: { cara: { boca: "grito" } } }) +
      r(260 + Math.sin(c.t * 2) * 20, "tocho", TON, { color: "#ffd23f", o: { cara: { boca: "abierta", sudor: true } } }) + G.etiqueta(260, 430, "TÚ, ÚLTIMO", c.pop("@ultimo"), { tam: 40, de: "tocho", fondo: "#ffd23f" }) + G.velocidad(c, 0.6);
  },
});
add({
  voz: "No porque seas lento, que también.", fondo: "barrio", fv: c => ({ desp: Math.round(c.t * 160), t: c.t }),
  cam: CAM(560, 640, 1.5, 560, 640, 1.6),
  dibujar(c) {
    return bici(560, CALLE, 0.95, c.t * 4, "#ffd23f") + TON(c, { x: 554, y: CALLE - 86, pose: poseBici(c.t, 0.5), cara: { boca: "abierta", sudor: true } }) +
      G.etiqueta(860, 380, "LENTO", c.pop("@lento"), { tam: 44 }) + tic(1000, 380, c.pop("@tambien"), true) + G.etiqueta(860, 470, "…TAMBIÉN", c.pop("@tambien"), { tam: 40, fondo: "#ffd23f" });
  },
});
add({
  voz: "Es que has parado a merendar.", fondo: "barrio", fv: {}, sfx: [["pop", "@merendar", 0.8]],
  cam: CAM(700, 620, 1.4, 700, 610, 1.5),
  dibujar(c) { return bici(980, CALLE, 0.95, 0, "#ffd23f") + TON(c, { x: 700, y: CALLE, pose: "come", lleva: "bocadillo", cara: { boca: "sonrisa", llena: c.ya("@merendar") } }) + G.etiqueta(700, 400, "PAUSA BOCADILLO", c.pop("@merendar"), { tam: 40, fondo: "#b3f28c", de: "tocho" }); },
});
add({
  voz: "En el cumpleaños de Marcos, desaparece media tarta.", fondo: "patio", fv: c => ({ guirnalda: true, t: c.t }), sfx: [["cumple", 0.1, 0.4]],
  cam: CAM(960, 600, 1.05, 960, 600, 1.12),
  dibujar(c) {
    const mitad = c.ya("@desaparece");
    return MAN(c, { x: 1360, y: SUELO, flip: true, pose: "saluda", cara: { boca: mitad ? "o" : "sonrisa" } }) + LEN(c, { x: 1580, y: SUELO, flip: true, cara: { boca: mitad ? "o" : "sonrisa" } }) +
      mesaGrande(960, SUELO, 640, "#a8744f", "#fbe4ee") + tarta(960, SUELO - 250, mitad) + G.etiqueta(1360, 470, "MARCOS, 5 AÑOS", c.pop(0.4), { tam: 38, de: "marcos" }) +
      G.etiqueta(960, 400, "MEDIA TARTA", c.pop("@media"), { tam: 44, fondo: "#ffd23f" });
  },
});
add({
  voz: "Tú dices que ha sido el perro.", fondo: "patio", fv: c => ({ guirnalda: true, t: c.t }),
  cam: CAM(760, 600, 1.3, 760, 590, 1.36),
  dibujar(c) {
    return mesaGrande(960, SUELO, 640, "#a8744f", "#fbe4ee") + tarta(960, SUELO - 250, true) + TON(c, { x: 520, y: SUELO, pose: "senala", cara: { boca: "abierta", ceja: -8 } }) +
      S.circ(500, 640, 10, "#fff2d6") + S.circ(530, 650, 7, "#fff2d6") + G.bocadillo(360, 300, ["¡Ha sido", "el perro!"], c.pop("@perro-0.3"), { cola: [110, 110], de: "tocho" });
  },
});
add({
  voz: "No tienen perro.", fondo: "patio", fv: c => ({ guirnalda: true, t: c.t }), sfx: [["error", "@perro", 0.6]],
  cam: CAM(960, 600, 1.05, 960, 600, 1.08),
  dibujar(c) {
    const perro = S.g(S.elip(0, 0, 70, 40, "#c49a6a", TINTA, 5) + S.circ(70, -40, 34, "#c49a6a", TINTA, 5) + S.elip(90, -70, 12, 22, "#8a6a4a", TINTA, 4) + S.rect(-60, 20, 14, 40, "#c49a6a", 4, TINTA, 4) + S.rect(40, 20, 14, 40, "#c49a6a", 4, TINTA, 4), "translate(960,420)");
    return TON(c, { x: 520, y: SUELO, pose: "quieto", cara: { boca: "plana" } }) + MAN(c, { x: 1360, y: SUELO, flip: true, cara: { boca: "mueca" } }) + LEN(c, { x: 1580, y: SUELO, flip: true, cara: { boca: "mueca" } }) +
      S.op(perro, 0.9) + tachar(960, 400, 300, c.in("@perro", 0.3)) + G.etiqueta(960, 600, "PERROS: 0", c.pop("@perro"), { tam: 44 });
  },
});
add({
  voz: "Y aun así te creen, porque lo dices muy serio.", fondo: "patio", fv: c => ({ guirnalda: true, t: c.t }),
  cam: CAM(960, 600, 1.1, 960, 600, 1.16),
  dibujar(c) {
    const asi = Math.sin(c.t * 5) > 0 ? "asiente" : "quieto";
    return TON(c, { x: 560, y: SUELO, pose: "cruzados", cara: { boca: "plana", ceja: 14, parpado: 0.3 } }) + MAN(c, { x: 1300, y: SUELO, flip: true, pose: c.ya("@creen") ? asi : "quieto", cara: { boca: "sonrisaLeve" } }) +
      LEN(c, { x: 1520, y: SUELO, flip: true, pose: c.ya("@creen") ? asi : "quieto", cara: { boca: "sonrisaLeve" } }) + G.etiqueta(560, 440, "MUY SERIO", c.pop("@serio"), { tam: 40, de: "tocho" });
  },
});
add({
  voz: "Ese día descubres tu verdadero talento.", fondo: "oscuro", fv: { foco: 0.35 }, trans: "fundido", sfx: [["magia", "@talento", 0.7]],
  cam: CAM(960, 560, 1.0, 960, 540, 1.08),
  dibujar(c) { return TON(c, { x: 960, y: 1000, s: 1.15, pose: "victoria", cara: { boca: "sonrisa" } }) + G.titular(960, 220, "TU TALENTO:", c.pop("@talento"), { tam: 90, color: "#ffd23f" }); },
});
add({
  voz: "No es comer. Es mentir con la boca llena.", fondo: "oscuro", fv: { foco: 0.35 },
  cam: CAM(960, 520, 1.2, 960, 500, 1.4),
  dibujar(c) {
    const lleno = c.ya("@mentir");
    return TON(c, { x: 960, y: 1000, s: 1.15, pose: lleno ? "come" : "quieto", lleva: "bocadillo", cara: { boca: lleno ? "sonrisaLeve" : "plana", llena: lleno } }) +
      G.titular(960, 200, "COMER", c.pop("@comer"), { tam: 90, color: "#8fd3ff" }) + tachar(960, 190, 380, c.in("@mentir-0.3", 0.3)) +
      G.titular(960, 320, "MENTIR CON LA BOCA LLENA", c.pop("@mentir"), { tam: 80, color: "#ffd23f" });
  },
});

// ---------------------------------------------------------------- CAPÍTULO 2
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", musica: "barrio", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO 2", "Siempre el segundo"); } });
add({
  voz: "Pasan los años, y la banda crece.", fondo: "barrio", fv: c => ({ aro: true, grafiti: true, t: c.t }), trans: "fundido",
  cam: CAM(960, 560, 1.0, 960, 560, 1.05),
  dibujar(c) {
    const k = c.in("@crece", 0.8);
    let s = "";
    for (let i = 0; i < 4; i++) s += S.op(P.persona({ x: 200 + i * 470, y: CALLE - 30, t: c.t, s: 0.82, id: "extra", piel: ["#6b4230", "#86573a", "#7a4b32", "#5e3a28"][i], peinado: "calvo", camisa: NARANJA, pantalon: "#2a2b33", zapato: "#eee", pose: i % 2 ? "cruzados" : "relajado" }), k);
    return s + RU(c, { x: 560, y: CALLE, pose: "cruzados" }) + MA(c, { x: 960, y: CALLE, pose: "relajado" }) + LE(c, { x: 1220, y: CALLE, pose: "relajado" }) + TO(c, { x: 1500, y: CALLE, pose: "bolsillos", cara: { boca: "sonrisaLeve" } });
  },
});
add({
  voz: "Marcos decide. Los demás obedecen.", fondo: "barrio", fv: c => ({ aro: true, t: c.t }),
  cam: CAM(960, 560, 1.12, 960, 560, 1.16),
  dibujar(c) {
    const asi = c.ya("@obedecen") && Math.sin(c.t * 5) > 0 ? "asiente" : "quieto";
    // Marcos delante y con luz; tú detrás, en sombra
    const sombra = S.op(S.rect(1300, 200, 700, 900, "#000", 0, "none", 0, `opacity="0.35"`), 1);
    return RU(c, { x: 560, y: CALLE - 30, s: 0.95, pose: asi }) + LE(c, { x: 1220, y: CALLE - 30, s: 0.95, pose: asi }) + TO(c, { x: 1520, y: CALLE - 40, s: 0.94, pose: asi, cara: { boca: "plana" } }) + sombra +
      MA(c, { x: 920, y: CALLE + 20, s: 1.05, pose: "senala", cara: { boca: "abierta", ceja: 12 } }) + G.etiqueta(920, 380, "Nº 1", c.pop("@decide"), { tam: 48, fondo: "#ffd23f", de: "marcos" }) +
      G.etiqueta(1520, 430, "Nº 2", c.pop("@obedecen"), { tam: 40, de: "tocho" });
  },
});
add({
  voz: "Tú también.", fondo: "barrio", fv: { aro: true },
  cam: CAM(1480, 540, 1.8, 1480, 530, 1.9),
  dibujar(c) { return TO(c, { x: 1520, y: CALLE - 40, s: 0.94, pose: Math.sin(c.t * 5) > 0 ? "asiente" : "quieto", cara: { boca: "sonrisaLeve" } }) + S.rect(1300, 200, 700, 900, "#000", 0, "none", 0, `opacity="0.35"`); },
});
add({
  voz: "Sonríes, asientes… y piensas:", fondo: "barrio", fv: { aro: true },
  cam: CAM(1500, 560, 2.2, 1500, 560, 2.35),
  dibujar(c) { return TO(c, { x: 1520, y: CALLE - 40, s: 0.94, pose: c.ya("@asientes") && !c.ya("@piensas") ? "asiente" : "quieto", cara: { boca: c.ya("@piensas") ? "plana" : "sonrisa", ceja: c.ya("@piensas") ? 12 : 0 } }) + S.rect(1300, 200, 700, 900, "#000", 0, "none", 0, `opacity="0.3"`); },
});
add({
  voz: "«Yo tengo ideas».", fondo: "barrio", fv: { aro: true }, sfx: [["ding", "@ideas", 0.6]],
  cam: CAM(1400, 440, 1.8, 1400, 430, 1.9),
  dibujar(c) {
    const bombilla = S.circ(0, -20, 40, "#ffe27a", TINTA, 5) + S.rect(-20, 18, 40, 30, "#b9bcc6", 4, TINTA, 4) + S.path("M-60,-60 l-20,-20 M60,-60 l20,-20 M0,-80 v-26", "none", "#ffd23f", 6);
    return TO(c, { x: 1520, y: CALLE - 40, s: 0.94, pose: "pensando", cara: { boca: "sonrisaLeve", mirada: [0, -1] } }) + G.pensamiento(1240, 230, bombilla + S.texto(0, 90, "IDEAS", 40, TINTA, { fuente: "Lilita" }), c.pop("@ideas-0.3"), { r: 110 });
  },
});
add({
  voz: "Hablas como un filósofo, aunque la mitad no tenga sentido.", fondo: "barrio", fv: { aro: true }, musica: "comica",
  cam: CAM(1000, 560, 1.1, 1000, 560, 1.14),
  dibujar(c) {
    const dudan = c.ya("@mitad");
    return RU(c, { x: 560, y: CALLE, pose: "cruzados", cara: { boca: "mueca", ceja: 22 } }) + LE(c, { x: 820, y: CALLE, pose: dudan ? "hombros" : "quieto", cara: { boca: "mueca" } }) +
      TO(c, { x: 1340, y: CALLE, flip: true, pose: "senala", cara: { boca: "abierta", ceja: -6 } }) +
      G.bocadillo(1300, 260, ["La vida es como", "un bocadillo: si no", "la muerdes, se enfría."], c.pop("@filosofo"), { tam: 38, cola: [40, 130], de: "tocho" }) +
      (dudan ? G.interrogacion(700, 330, c.pop("@sentido"), 0.4) : "");
  },
});
add({
  voz: "Y un día ves dinero fácil.", fondo: "oscuro", fv: { foco: 0.25 }, trans: "fundido", musica: "tension", sfx: [["dinero", "@dinero", 0.6]],
  cam: CAM(960, 560, 1.0, 960, 540, 1.06),
  dibujar(c) { return balanza(c, 960, 1000, U.lerp(0, 18, c.in("@dinero", 1.0)), c.pop(0.1)); },
});
add({
  voz: "El contrabando del puerto.", fondo: "oscuro", fv: { foco: 0.12, color: "#0f1a1c" }, tras: 0.5, sfx: [["golpe", "@contrabando", 0.5]],
  cam: CAM(960, 560, 1.1, 960, 540, 1.2),
  dibujar(c) {
    const bolsa = S.rect(-150, -110, 300, 220, "#a8744f", 8, TINTA, 6) + S.path("M-150,-40 h300 M-150,40 h300", "none", "#7a5236", 6) + S.rect(-90, -26, 180, 52, "#fbfaf6", 4, TINTA, 4) + S.texto(0, 14, "SIN ETIQUETA", 28, "#333", { fuente: "Lilita" }) + S.texto(0, -150, "PUERTO", 40, "#5fe0db", { fuente: "Lilita", borde: TINTA, bordeAncho: 6 });
    return CU(c, { x: 560, y: 1000, pose: "cruzados", gafas: true }) + CU(c, { x: 1360, y: 1000, flip: true, pose: "cruzados", vello: "bigote" }) + G.pop(960, 520, c.pop("@contrabando"), bolsa) + S.rect(-300, -300, W + 600, H + 600, TURQUESA, 0, "none", 0, `opacity="0.18"`);
  },
});
add({
  voz: "Marcos lo deja claro: en Los Naranjos, eso no entra.", fondo: "barrio", fv: { aro: true }, trans: "fundido", sfx: [["golpe", "@entra", 0.6]],
  cam: CAM(960, 560, 1.15, 960, 560, 1.2),
  dibujar(c) {
    const prohibido = S.circ(0, 0, 90, "#fff", "#c8323c", 18) + S.path("M-62,-62 L62,62", "none", "#c8323c", 18);
    return MA(c, { x: 800, y: CALLE, pose: "manosArriba", cara: { boca: "grito", ceja: 20 } }) + TO(c, { x: 1250, y: CALLE, flip: true, pose: "quieto", cara: { boca: "plana" } }) +
      G.bocadillo(560, 250, ["¡En Los Naranjos", "eso NO entra!"], c.pop("@claro"), { cola: [130, 110], de: "marcos" }) + G.pop(1500, 300, c.pop("@entra"), prohibido + S.texto(0, 150, "NI DE BROMA", 34, "#fff", { fuente: "Lilita", borde: TINTA, bordeAncho: 6 }));
  },
});
add({
  voz: "Le dices que tiene razón.", fondo: "barrio", fv: { aro: true },
  cam: CAM(1100, 560, 1.4, 1150, 600, 1.55),
  dibujar(c) {
    const k = c.in("@razon", 0.4);
    return MA(c, { x: 800, y: CALLE, pose: "cruzados", cara: { boca: "sonrisaLeve" } }) + TO(c, { x: 1250, y: CALLE, flip: true, pose: "dedos", cara: { boca: "sonrisa" } }) +
      G.bocadillo(1300, 260, "Tienes razón, hermano.", c.pop("@dices"), { cola: [-60, 110], de: "tocho" }) + S.op(dedosCruzados(1300, 790, 1.3) + G.etiqueta(1450, 700, "DEDOS CRUZADOS", k, { tam: 36, fondo: "#ffd23f" }), k);
  },
});
add({
  voz: "Es tu primera mentira grande.", fondo: "oscuro", fv: { foco: 0.2 }, tras: 0.5, sfx: [["sello", "@mentira", 0.8]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) { return TO(c, { x: 960, y: 1020, pose: "bolsillos", cara: { boca: "sonrisaLeve", parpado: 0.3 } }) + sello(960, 300, "MENTIRA Nº 1", c.in("@mentira", 0.4), -6); },
});
add({
  voz: "Te compras un sombrero, para parecer importante.", fondo: "cuarto", fv: { espejo: true }, trans: "barrido", musica: "comica", sfx: [["brillo", "@sombrero", 0.6]],
  cam: CAM(1200, 560, 1.15, 1250, 560, 1.25),
  dibujar(c) {
    const con_ = c.ya("@sombrero");
    // reflejo en el espejo (de cara)
    const refl = `<clipPath id="clipEsp"><rect x="1324" y="204" width="252" height="512" rx="12"/></clipPath><g clip-path="url(#clipEsp)" opacity="0.85">` + TO(c, { x: 1450, y: 980, s: 0.75, flip: true, sombrero: con_, pose: "quieto", cara: { boca: "sonrisa" } }) + `</g>`;
    return refl + TO(c, { x: 1060, y: SUELO, sombrero: con_, pose: con_ ? "victoria" : "quieto", cara: { boca: "sonrisa" } }) + G.etiqueta(1060, 260, "IMPORTANTE (CASI)", c.pop("@importante"), { tam: 38, fondo: "#ffd23f", de: "tocho" });
  },
});
add({
  voz: "Practicas frases profundas delante del espejo.", fondo: "cuarto", fv: { espejo: true },
  cam: CAM(1250, 500, 1.4, 1250, 490, 1.5),
  dibujar(c) {
    const refl = `<clipPath id="clipEsp"><rect x="1324" y="204" width="252" height="512" rx="12"/></clipPath><g clip-path="url(#clipEsp)" opacity="0.85">` + TO(c, { x: 1450, y: 980, s: 0.75, flip: true, sombrero: true, pose: "senala", cara: { boca: "abierta" } }) + `</g>`;
    return refl + TO(c, { x: 1060, y: SUELO, sombrero: true, pose: "senala", cara: { boca: "abierta", ceja: 10 } }) +
      G.bocadillo(800, 280, ["El dinero no da", "la felicidad…", "pero la compra."], c.pop("@profundas"), { tam: 38, cola: [170, 110], de: "tocho" });
  },
});
add({
  voz: "Nadie las entiende.", fondo: "barrio", fv: { aro: true }, trans: "corte",
  cam: CAM(960, 560, 1.1, 960, 560, 1.14),
  dibujar(c) {
    return RU(c, { x: 560, y: CALLE, pose: "hombros", cara: { boca: "mueca" } }) + LE(c, { x: 820, y: CALLE, pose: "hombros", cara: { boca: "mueca" } }) + MA(c, { x: 1080, y: CALLE, pose: "hombros", cara: { boca: "mueca" } }) +
      TO(c, { x: 1460, y: CALLE, flip: true, sombrero: true, pose: "senala", cara: { boca: "sonrisa" } }) + G.interrogacion(560, 420, c.pop("@nadie"), 0.18) + G.interrogacion(820, 400, c.pop("@nadie+0.15"), 0.18) + G.interrogacion(1080, 420, c.pop("@nadie+0.3"), 0.18);
  },
});
add({
  voz: "Tú tampoco, pero suenan caras.", fondo: "barrio", fv: { aro: true }, sfx: [["dinero", "@caras", 0.6]],
  cam: CAM(1400, 520, 1.6, 1400, 510, 1.7),
  dibujar(c) {
    let s = TO(c, { x: 1460, y: CALLE, flip: true, sombrero: true, pose: "hombros", cara: { boca: "sonrisaLeve" } });
    if (c.ya("@caras")) for (let i = 0; i < 5; i++) { const k = (c.t * 0.7 + i / 5) % 1; s += S.op(S.texto(1300 + i * 70 + Math.sin(k * 6) * 20, 420 - k * 200, "$", 64, "#7cff9a", { fuente: "Lilita", borde: TINTA, bordeAncho: 6 }), Math.sin(k * Math.PI)); }
    return s + G.etiqueta(1200, 300, "SUENA CARO", c.pop("@caras"), { tam: 40, fondo: "#b3f28c" });
  },
});
add({
  voz: "Un día propones un plan.", fondo: "barrio", fv: { aro: true }, musica: "barrio",
  cam: CAM(960, 560, 1.1, 960, 560, 1.16),
  dibujar(c) {
    const papel = S.rect(-150, -110, 300, 220, "#fbfaf6", 8, TINTA, 5) + S.texto(0, -60, "PLAN DE", 34, "#2c2218", { fuente: "Lilita" }) + S.texto(0, -16, "TOCHO", 44, NARANJA, { fuente: "Lilita" }) +
      S.path("M-110,30 h220 M-110,62 h180", "none", "#999", 5) + S.path("M60,70 l20,-20 l16,24", "none", "#c8323c", 5);
    return RU(c, { x: 400, y: CALLE, pose: "cruzados" }) + LE(c, { x: 640, y: CALLE }) + MA(c, { x: 900, y: CALLE, pose: "cruzados" }) + TO(c, { x: 1360, y: CALLE, flip: true, pose: "senala", cara: { boca: "sonrisa" } }) + G.pop(1300, 400, c.pop("@plan"), papel, 4);
  },
});
add({
  voz: "Marcos se ríe, y dice que mejor el suyo.", fondo: "barrio", fv: { aro: true }, sfx: [["risas", "@rie", 0.4]],
  cam: CAM(960, 560, 1.1, 960, 560, 1.14),
  dibujar(c) {
    return RU(c, { x: 400, y: CALLE, pose: "cruzados" }) + LE(c, { x: 640, y: CALLE }) + MA(c, { x: 900, y: CALLE, pose: c.ya("@rie") ? "ríe" : "cruzados", cara: { boca: c.ya("@rie") ? "sonrisa" : "plana" } }) + TO(c, { x: 1360, y: CALLE, flip: true, pose: "quieto", cara: { boca: "plana" } }) +
      G.bocadillo(700, 260, ["Ja, ja… Mejor", "el mío, Tocho."], c.pop("@dice"), { cola: [140, 110], de: "marcos" });
  },
});
add({
  voz: "Todos se ríen con él.", fondo: "barrio", fv: { aro: true }, sfx: [["risas", 0.1, 0.7]],
  cam: CAM(960, 560, 1.05, 960, 560, 1.08),
  dibujar(c) {
    const r = { boca: "sonrisa" };
    let s = RU(c, { x: 400, y: CALLE, pose: "ríe", cara: r }) + LE(c, { x: 640, y: CALLE, pose: "ríe", cara: r }) + MA(c, { x: 900, y: CALLE, pose: "ríe", cara: r }) + TO(c, { x: 1360, y: CALLE, flip: true, pose: "quieto", cara: { boca: "plana" } });
    for (let i = 0; i < 3; i++) s += G.pop(420 + i * 250, 330 + Math.sin(c.t * 8 + i) * 10, c.pop(0.2 + i * 0.15), S.texto(0, 0, "¡JA, JA!", 44, "#fff", { fuente: "Lilita", borde: TINTA, bordeAncho: 7 }), -6 + i * 6);
    return s;
  },
});
add({
  voz: "Tú también… por fuera.", fondo: "barrio", fv: { aro: true },
  cam: CAM(1360, 600, 2.0, 1360, 600, 2.2),
  dibujar(c) { const fuera = c.ya("@fuera"); return TO(c, { x: 1360, y: CALLE, flip: true, pose: "ríe", cara: { boca: "sonrisa", parpado: fuera ? 0.4 : 0 } }) + G.etiqueta(1360, 420, "POR FUERA", c.pop("@fuera"), { tam: 40 }); },
});
add({
  voz: "Por dentro, apuntas la fecha.", fondo: "oscuro", fv: { foco: 0.2 }, musica: "tension", trans: "fundido", sfx: [["latigo", "@fecha", 0.6]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.08),
  dibujar(c) { return calendario(960, 540, c.pop(0.1), c.in("@fecha", 0.6)) + S.op(S.texto(960, 960, "Tocho no olvida.", 50, "#c9c4d6", { fuente: "Mano" }), c.in("@fecha+0.4", 0.5)); },
});

// ---------------------------------------------------------------- CAPÍTULO 3
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO 3", "El trato"); } });
add({
  voz: "Una noche aparece un policía: el comisario Garrido.", fondo: "parking", fv: c => ({ t: c.t }), trans: "fundido", sfx: [["sirena", 0.2, 0.4], ["motor", 0.1, 0.4]],
  cam: CAM(960, 560, 1.0, 1000, 560, 1.12),
  dibujar(c) {
    const k = c.in(0.2, 1.4);
    return coche(1500 - (1 - k) * 600, CALLE, "#1d2236", { tipo: "poli", t: c.t, vel: (1 - k) * 10 }) + TO(c, { x: 500, y: CALLE, pose: "quieto", cara: { boca: "o", sudor: true } }) +
      GA(c, { x: 1080, y: CALLE, flip: true, pose: "cruzados", gafas: true, cara: { boca: "sonrisaLeve" } }) + G.etiqueta(1080, 400, "COMISARIO GARRIDO", c.pop("@garrido"), { tam: 44, fondo: "#8fd3ff", de: "garrido" });
  },
});
add({
  voz: "No viene a detenerte.", fondo: "parking", fv: c => ({ t: c.t }),
  cam: CAM(800, 560, 1.3, 800, 560, 1.36),
  dibujar(c) {
    const esposas = S.circ(-40, 0, 34, "none", "#b9bcc6", 12) + S.circ(40, 0, 34, "none", "#b9bcc6", 12) + S.linea(-8, 0, 8, 0, "#b9bcc6", 8);
    return TO(c, { x: 500, y: CALLE, pose: "manosArriba", cara: { boca: "o", sudor: true } }) + GA(c, { x: 1080, y: CALLE, flip: true, pose: "relajado", gafas: true, cara: { boca: "sonrisa" } }) + G.pop(780, 380, c.pop("@detenerte"), esposas) + tachar(780, 370, 200, c.in("@detenerte+0.3", 0.3));
  },
});
add({
  voz: "Viene a ofrecerte protección.", fondo: "parking", fv: c => ({ t: c.t }),
  cam: CAM(880, 520, 1.3, 900, 500, 1.4),
  dibujar(c) {
    return TO(c, { x: 560, y: CALLE, pose: "quieto", cara: { boca: "plana" } }) + GA(c, { x: 1080, y: CALLE, flip: true, pose: "senala", gafas: true, cara: { boca: "sonrisa" } }) +
      G.bocadillo(1220, 230, ["Trabaja para mí", "y nadie te tocará."], c.pop("@ofrecerte"), { cola: [-110, 110], de: "garrido" });
  },
});
add({
  voz: "Solo tienes que colaborar con los enemigos de tu barrio:", fondo: "parking", fv: c => ({ t: c.t }),
  cam: CAM(960, 560, 1.1, 960, 560, 1.15),
  dibujar(c) { return TO(c, { x: 560, y: CALLE, pose: "pensando", cara: { boca: "mueca" } }) + GA(c, { x: 1080, y: CALLE, flip: true, pose: "cruzados", gafas: true }) + G.etiqueta(820, 300, "ENEMIGOS", c.pop("@enemigos"), { tam: 44, fondo: TURQUESA, color: "#fff" }); },
});
add({
  voz: "los Cuervos.", fondo: "parking", fv: c => ({ t: c.t }), tras: 0.5, sfx: [["golpe", "@cuervos", 0.6]],
  cam: CAM(960, 560, 1.0, 960, 560, 1.04),
  dibujar(c) {
    const k = c.in("@cuervos-0.2", 0.6);
    return S.op(CU(c, { x: 1360, y: CALLE, flip: true, pose: "cruzados", gafas: true }) + CU(c, { x: 1600, y: CALLE, flip: true, pose: "enfadado", vello: "bigote", semilla: 20 }), k) +
      TO(c, { x: 560, y: CALLE, pose: "quieto", cara: { boca: "o" } }) + GA(c, { x: 1060, y: CALLE, flip: true, pose: "senala", gafas: true }) + G.titular(1480, 300, "LOS CUERVOS", c.pop("@cuervos"), { tam: 90, color: "#5fe0db" }) +
      S.rect(-300, -300, W + 600, H + 600, TURQUESA, 0, "none", 0, `opacity="${U.f(0.15 * k)}"`);
  },
});
add({
  voz: "Rulo se apunta.", fondo: "parking", fv: c => ({ t: c.t, sirena: false }), sfx: [["golpeSuave", "@apunta", 0.6]],
  cam: CAM(960, 560, 1.2, 960, 560, 1.26),
  dibujar(c) {
    const k = c.in("@apunta", 0.5);
    return S.rect(-300, -300, W + 600, H + 600, TURQUESA, 0, "none", 0, `opacity="0.2"`) + CU(c, { x: 1350, y: CALLE, flip: true, pose: mezclaPose("cruzados", "senala", k), gafas: true }) +
      RU(c, { x: 1000, y: CALLE, pose: mezclaPose("quieto", "senala", k), cara: { boca: "sonrisaLeve", ceja: 20 } }) + TO(c, { x: 640, y: CALLE, pose: "senala", cara: { boca: "sonrisaLeve" } }) +
      G.etiqueta(1000, 380, "RULO TAMBIÉN", c.pop("@rulo"), { tam: 40, de: "rulo" });
  },
});
add({
  voz: "Te dices que es solo un negocio,", fondo: "oscuro", fv: { foco: 0.2 }, trans: "fundido",
  cam: CAM(960, 540, 1.0, 960, 540, 1.04),
  dibujar(c) { return TO(c, { x: 960, y: 1020, pose: "bolsillos", cara: { boca: "plana" } }) + G.titular(960, 240, "SOLO NEGOCIOS", c.pop("@negocio"), { tam: 100, color: "#7cff9a" }); },
});
add({
  voz: "que nadie que te importe saldrá herido.", fondo: "oscuro", fv: { foco: 0.2 },
  cam: CAM(960, 540, 1.04, 960, 540, 1.08),
  dibujar(c) {
    const foto = MA({ t: 0 }, { x: -60, y: 160, t: 0, s: 0.42 }) + LE({ t: 0 }, { x: 70, y: 160, t: 0, s: 0.42, cara: { boca: "sonrisa" } });
    return TO(c, { x: 1300, y: 1020, pose: "bolsillos", cara: { boca: "plana", parpado: 0.3 } }) + G.polaroid(640, 480, -5, foto, "familia", 0.9) + G.etiqueta(640, 900, "A SALVO", c.pop("@importe"), { tam: 44, fondo: "#b3f28c" });
  },
});
add({
  voz: "Hasta que una noche, un coche negro para delante del bar de Doña Rosa.", fondo: "barQuemado", fv: c => ({ entero: true, t: c.t }), musica: "tension", trans: "fundido", sfx: [["motor", "@coche", 0.6]],
  cam: CAM(960, 600, 1.0, 960, 600, 1.08),
  dibujar(c) {
    const x = U.lerp(-500, 960, c.entre("@coche-0.6", "@para+0.3", "out"));
    return coche(x, 1050, "#1a1a20", { ventanillaBajada: true, t: c.t, vel: x < 950 ? 8 : 0, cristal: "#20243a" }) + G.etiqueta(960, 230, "EL BAR DE DOÑA ROSA", c.pop("@rosa"), { tam: 40 });
  },
});
add({
  voz: "Buscaban a Marcos.", fondo: "barQuemado", fv: c => ({ entero: true, fuego: c.in("@marcos", 1.2), t: c.t }), sfx: [["cristal", "@marcos", 0.7], ["rugido", "@marcos+0.3", 0.4]],
  cam: CAM(960, 560, 1.0, 960, 540, 1.1),
  dibujar(c) {
    const x = U.lerp(960, 2400, c.entre("@marcos+0.4", "fin", "in"));
    return coche(x, 1050, "#1a1a20", { ventanillaBajada: true, t: c.t, vel: 10, cristal: "#20243a" });
  },
});
add({
  voz: "No lo encuentran. Pero queman el bar.", fondo: "barQuemado", fv: c => ({ entero: true, fuego: 1, t: c.t }), tras: 1.0, musica: "ninguna",
  cam: CAM(960, 540, 1.1, 960, 520, 1.3),
  dibujar(c) { return S.rect(-300, -300, W + 600, H + 600, "#000", 0, "none", 0, `opacity="${U.f(c.in("@bar+0.2", 0.8))}"`); },
});
add({
  voz: "Doña Rosa sale a tiempo. Su bar, no. El bar donde te ponía un plato gratis cada tarde.", fondo: "salon", trans: "fundido", musica: "triste",
  cam: CAM(960, 560, 1.08, 960, 560, 1.14),
  dibujar(c) {
    c.saturacion = 0.45;
    return mesaGrande(860, SUELO, 760, "#a8744f", "#f6efe2") + plato(760, SUELO - 260, 0.9, c.ya("@plato")) + TON(c, { x: 560, y: SUELO, pose: "quieto", cara: { boca: "sonrisa" } }) +
      ROSA(c, { x: 1120, y: SUELO, flip: true, pose: "senala", cara: { boca: "sonrisa" } }) + G.etiqueta(1120, 400, "DOÑA ROSA", c.pop(0.4), { tam: 38, de: "rosa" }) + S.rect(-300, -300, W + 600, H + 600, "#f2d9a8", 0, "none", 0, `opacity="0.18"`);
  },
});
add({
  voz: "Esa noche no cenas.", fondo: "cuarto", fv: { hora: "noche", cama: true }, trans: "fundido",
  cam: CAM(960, 600, 1.05, 960, 600, 1.12),
  dibujar(c) { return relojDigital(1500, 560, "4:00") + S.rect(1100, 760, 260, 20, "#7a5a3a", 4, TINTA, 4) + plato(1230, 756, 0.9, true) + silla(760, SUELO) + TO(c, { x: 760, y: SUELO, pose: "sentado", gafas: false, cara: { boca: "triste", parpado: 0.3, mirada: [0, 0.6] } }) + G.etiqueta(1230, 640, "SIN TOCAR", c.pop("@cenas"), { tam: 36 }); },
});
add({
  voz: "Y eso, en ti, es gravísimo.", fondo: "cuarto", fv: { hora: "noche", cama: true }, sfx: [["alarma", "@gravisimo", 0.3]],
  cam: CAM(1230, 680, 1.8, 1230, 680, 1.9),
  dibujar(c) { if (c.ya("@gravisimo")) G.alarma(c, 0.5); return S.rect(1100, 760, 260, 20, "#7a5a3a", 4, TINTA, 4) + plato(1230, 756, 0.9, true) + G.etiqueta(1230, 560, "GRAVÍSIMO", c.pop("@gravisimo"), { tam: 48, fondo: "#ff5a5a", color: "#fff" }); },
});
add({
  voz: "Piensas en ir a la policía,", fondo: "cuarto", fv: { hora: "noche", cama: true },
  cam: CAM(860, 520, 1.3, 860, 510, 1.36),
  dibujar(c) { return relojDigital(1500, 560, "4:00") + silla(760, SUELO) + TO(c, { x: 760, y: SUELO, pose: "sentado", gafas: false, cara: { boca: "plana", parpado: 0.3, mirada: [0.5, -0.8] } }) + G.pensamiento(1080, 270, estrella(0, -10, 60, "#e8c14a", TINTA, 5) + S.texto(0, 80, "POLICÍA", 36, TINTA, { fuente: "Lilita" }), c.pop("@policia-0.2")); },
});
add({
  voz: "pero la policía está metida en el ajo.", fondo: "cuarto", fv: { hora: "noche", cama: true }, sfx: [["error", "@ajo", 0.5]],
  cam: CAM(900, 480, 1.3, 900, 470, 1.36),
  dibujar(c) {
    const ajo = S.path("M0,-60 C-50,-40 -60,30 0,50 C60,30 50,-40 0,-60 Z", "#f4efe0", TINTA, 5) + S.path("M0,-60 q-6,-24 6,-40", "none", "#9ab06a", 6) + S.path("M-20,-30 q-10,40 4,70 M20,-30 q10,40 -4,70", "none", "#d9d2bc", 4);
    const cara = S.g(GA({ t: c.t }, { x: 0, y: 160, s: 0.4, gafas: true, cara: { boca: "sonrisa" } }), "translate(-40,0)");
    return silla(760, SUELO) + TO(c, { x: 760, y: SUELO, pose: "sentado", gafas: false, cara: { boca: "mueca", parpado: 0.3 } }) + G.pensamiento(1080, 270, S.g(cara, "translate(-30,-30)") + G.pop(70, 20, c.pop("@ajo"), ajo, 10), 1);
  },
});
add({
  voz: "Piensas en contárselo a Marcos,", fondo: "cuarto", fv: { hora: "noche", cama: true },
  cam: CAM(860, 520, 1.3, 860, 510, 1.36),
  dibujar(c) { return silla(760, SUELO) + TO(c, { x: 760, y: SUELO, pose: "sentado", gafas: false, cara: { boca: "plana", parpado: 0.3, mirada: [0.5, -0.8] } }) + G.pensamiento(1080, 270, S.g(MA({ t: c.t }, { x: 0, y: 120, s: 0.42, cara: { boca: "plana" } }), "translate(0,-20)"), c.pop("@marcos-0.3")); },
});
add({
  voz: "pero Marcos no perdona.", fondo: "cuarto", fv: { hora: "noche", cama: true }, sfx: [["golpe", "@perdona", 0.5]],
  cam: CAM(900, 480, 1.3, 900, 470, 1.36),
  dibujar(c) { return silla(760, SUELO) + TO(c, { x: 760, y: SUELO, pose: "sentado", gafas: false, cara: { boca: "triste", parpado: 0.3 } }) + G.pensamiento(1080, 270, S.g(MA({ t: c.t }, { x: 0, y: 120, s: 0.42, pose: "enfadado", cara: { boca: "grito", ceja: 26 } }), "translate(0,-20)"), 1) + S.rect(-300, -300, W + 600, H + 600, "#c8323c", 0, "none", 0, `opacity="${U.f(0.18 * c.in("@perdona", 0.2) * c.out("@perdona+0.3", 0.5))}"`); },
});
add({
  voz: "A la mañana siguiente, llega tu parte del negocio.", fondo: "cuarto", fv: { cama: true }, trans: "fundido", musica: "misterio", sfx: [["golpeSuave", "@parte", 0.6], ["pajaros", 0.1, 0.4]],
  cam: CAM(1100, 640, 1.3, 1150, 660, 1.45),
  dibujar(c) {
    const k = c.in("@parte", 0.5, "back");
    return S.rect(1000, 780, 360, 20, "#7a5a3a", 4, TINTA, 4) + S.rect(1020, 800, 18, 180, "#7a5a3a", 3, TINTA, 4) + S.rect(1320, 800, 18, 180, "#7a5a3a", 3, TINTA, 4) +
      (k > 0 ? fajo(1180, 776 - (1 - k) * 300, 1.1) + fajo(1240, 750 - (1 - k) * 300, 1.0, 8) : "") + TO(c, { x: 760, y: SUELO, pose: "quieto", gafas: false, cara: { boca: "o" } }) + G.etiqueta(1200, 560, "TU PARTE", c.pop("@parte"), { tam: 40, fondo: "#b3f28c" });
  },
});
add({
  voz: "Miras el dinero un rato largo.", fondo: "cuarto", fv: { cama: true }, sfx: [["tictac", 0.2, 0.5]],
  cam: CAM(1000, 560, 1.4, 980, 520, 1.9, "in"),
  dibujar(c) {
    const h = Math.floor(8 + c.p * 3), m = Math.floor((c.p * 180) % 60);
    return relojDigital(1250, 430, `${h}:${String(m).padStart(2, "0")}`) + S.rect(1000, 780, 360, 20, "#7a5a3a", 4, TINTA, 4) + fajo(1180, 776, 1.1) + fajo(1240, 750, 1.0, 8) +
      TO(c, { x: 760, y: SUELO, pose: "pensando", gafas: false, cara: { boca: "plana", mirada: [1, 0.4] } });
  },
});
add({
  voz: "Y te lo guardas.", fondo: "cuarto", fv: { cama: true }, sfx: [["tela", "@guardas", 0.7]],
  cam: CAM(900, 560, 1.3, 900, 560, 1.34),
  dibujar(c) {
    const k = c.in("@guardas", 0.4);
    return S.rect(1000, 780, 360, 20, "#7a5a3a", 4, TINTA, 4) + (k < 1 ? fajo(U.lerp(1180, 820, k), U.lerp(776, 760, k), 1.1 - k * 0.6) : "") + TO(c, { x: 760, y: SUELO, pose: k > 0 ? "bolsillos" : "senala", gafas: false, cara: { boca: "plana" } });
  },
});
add({
  voz: "Ahí es donde, de verdad, eliges.", fondo: "oscuro", fv: { foco: 0.2 }, trans: "fundido", tras: 0.7, sfx: [["latido", 0.1, 0.8]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.1),
  dibujar(c) { return TO(c, { x: 960, y: 1030, pose: "bolsillos", gafas: false, cara: { boca: "plana", parpado: 0.25 } }) + G.titular(960, 260, "AQUÍ ELIGES", c.pop("@eliges"), { tam: 120, color: "#ff5a5a" }); },
});

// ---------------------------------------------------------------- CAPÍTULO 4
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", musica: "triste", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO 4", "El mejor actor"); } });
add({
  voz: "Leo llevaba cinco años trabajando fuera. Vuelve en cuanto se entera.", fondo: "barQuemado", fv: c => ({ t: c.t }), trans: "fundido", sfx: [["lluvia", 0, 0.4]],
  cam: CAM(960, 560, 1.0, 1000, 540, 1.1),
  dibujar(c) {
    const x = U.lerp(1700, 1170, c.entre("@vuelve-0.3", "@entera+0.2"));
    return gentio(c, -80, 1000, 3) + TO(c, { x: 900, y: CALLE, pose: "quieto", cara: { boca: "plana" } }) + LE(c, { x, y: CALLE, flip: true, andar: x > 1180 ? { vel: 0.8 } : null, cara: { boca: "triste" } }) +
      G.etiqueta(x, 330, "LEO · 5 AÑOS FUERA", c.pop("@cinco"), { tam: 38, de: "leo" }) + c.pantalla(lluvia(c.t, 0.4));
  },
});
add({
  voz: "Y lo primero que haces es abrazarlo.", fondo: "barQuemado", fv: c => ({ t: c.t }), sfx: [["lluvia", 0, 0.35]],
  cam: CAM(1030, 520, 1.6, 1030, 470, 2.0),
  dibujar(c) {
    // ahora sabemos lo que hay detrás de las gafas
    return LE(c, { x: 1090, y: CALLE, flip: true, pose: "quieto", cara: { boca: "triste", parpado: 0.5, lagrima: true } }) + TO(c, { x: 940, y: CALLE, pose: "abrazo", cara: { boca: "mueca", sudor: c.ya("@abrazarlo") } }) +
      G.etiqueta(780, 300, "EL MEJOR ACTOR", c.pop("@abrazarlo"), { tam: 40, fondo: "#ffd23f", de: "tocho" }) + c.pantalla(lluvia(c.t, 0.35));
  },
});
add({
  voz: "Le ayudas, le acompañas, le invitas a comer…", fondo: "barrio", fv: c => ({ desp: Math.round(c.t * 130), t: c.t }), musica: "barrio", trans: "barrido",
  cam: CAM(960, 560, 1.0, 960, 560, 1.03),
  dibujar(c) {
    return TO(c, { x: 760, y: CALLE, andar: { vel: 0.8 }, cara: { boca: "sonrisa" } }) + LE(c, { x: 1120, y: CALLE, andar: { vel: 0.8 }, cara: { boca: "sonrisaLeve" } }) +
      tic(560, 260, c.pop("@ayudas")) + tic(760, 260, c.pop("@acompanas")) + tic(960, 260, c.pop("@invitas")) + G.etiqueta(1300, 260, "¿A COMER?", c.pop("@comer"), { tam: 40, fondo: "#ffd23f" });
  },
});
add({
  voz: "Bueno, invita él.", fondo: "autoservicio", trans: "corte", sfx: [["error", "@invita", 0.4]],
  cam: CAM(1150, 760, 1.2, 1150, 760, 1.25),
  dibujar(c) {
    return LE(c, { x: 1088, y: 1064, s: 0.6, pose: "quieto", cara: { boca: "mueca" } }) + TO(c, { x: 930, y: 1064, s: 0.6, cara: { boca: "sonrisa" } }) + coche(1000, 1000, NARANJA, { s: 1.1, cristal: "rgba(159,208,232,0.3)" }) + fajo(1260, 800, 0.9) +
      G.etiqueta(1300, 640, "PAGA LEO", c.pop("@invita"), { tam: 44, fondo: "#b3f28c", de: "leo" });
  },
});
add({
  voz: "Pides como si no hubiera un mañana.", fondo: "autoservicio", sfx: [["impresora", 0.3, 0.6]],
  cam: CAM(1150, 640, 1.0, 1250, 700, 1.15),
  dibujar(c) {
    const k = c.in(0.3, 3.0, "lin");
    const largo = 80 + k * 900;
    const ticket = S.rect(1300, 660, 200, largo, "#fbfaf6", 0, "#cfcac0", 3) + ["Bocata calamares", "Otro igual", "Bravas dobles", "Croquetas x12", "Tortilla entera", "2 batidos", "postre", "otro postre", "…"].map((l, i) => i * 90 + 60 < largo ? S.texto(1320, 720 + i * 90, l, 40, "#333", { fuente: "Mano", ancla: "start" }) : "").join("");
    return ticket + LE(c, { x: 1088, y: 1064, s: 0.6, pose: "quieto", cara: { boca: "o" } }) + TO(c, { x: 930, y: 1064, s: 0.6, cara: { boca: "abierta" } }) + coche(1000, 1000, NARANJA, { s: 1.1, cristal: "rgba(159,208,232,0.3)" }) + G.etiqueta(1400, 430, "SIN MAÑANA", c.pop("@manana"), { tam: 40, fondo: "#ffd23f" });
  },
});
add({
  voz: "Y durante unos días, casi te lo crees.", fondo: "patio", fv: c => ({ t: c.t, hora: "atardecer" }), trans: "fundido", sfx: [["risas", 0.5, 0.4]],
  cam: CAM(960, 560, 1.0, 960, 560, 1.06),
  dibujar(c) {
    const parrilla = S.rect(-90, -60, 180, 60, "#2a2a30", 10, TINTA, 5) + S.path("M-70,0 L-90,120 M70,0 L90,120", "none", TINTA, 10) + S.path("M-60,-70 q20,-60 0,-120 M0,-70 q20,-60 0,-120 M60,-70 q20,-60 0,-120", "none", "#ccc", 6, `opacity="0.6"`);
    return S.g(parrilla, "translate(1500,860)") + MA(c, { x: 1250, y: SUELO, flip: true, pose: "ríe", cara: { boca: "sonrisa" } }) + RU(c, { x: 400, y: SUELO, pose: "relajado", lleva: "refresco", cara: { boca: "sonrisaLeve" } }) +
      LE(c, { x: 980, y: SUELO, flip: true, pose: "ríe", cara: { boca: "sonrisa" } }) + TO(c, { x: 700, y: SUELO, pose: "come", lleva: "hamburguesa", cara: { boca: "sonrisa" } }) + G.etiqueta(700, 330, "CASI", c.pop("@casi"), { tam: 44, de: "tocho" });
  },
});
add({
  voz: "Vuelves a tener amigos.", fondo: "patio", fv: c => ({ t: c.t, hora: "atardecer" }),
  cam: CAM(860, 560, 1.15, 860, 560, 1.2),
  dibujar(c) { return MA(c, { x: 1250, y: SUELO, flip: true, pose: "relajado", cara: { boca: "sonrisa" } }) + LE(c, { x: 980, y: SUELO, flip: true, pose: "saluda", cara: { boca: "sonrisa" } }) + TO(c, { x: 700, y: SUELO, pose: "saluda", cara: { boca: "sonrisa" } }) + G.etiqueta(860, 300, "AMIGOS", c.pop("@amigos"), { tam: 48, fondo: "#b3f28c" }); },
});
add({
  voz: "Vuelves a ser el simpático.", fondo: "patio", fv: c => ({ t: c.t, hora: "atardecer" }), sfx: [["brillo", "@simpatico", 0.6]],
  cam: CAM(700, 560, 1.5, 700, 540, 1.6),
  dibujar(c) { return LE(c, { x: 980, y: SUELO, flip: true, pose: "ríe", cara: { boca: "sonrisa" } }) + TO(c, { x: 700, y: SUELO, pose: "senala", cara: { boca: "sonrisa" } }) + G.etiqueta(700, 330, "EL SIMPÁTICO", c.pop("@simpatico"), { tam: 44, fondo: "#ffd23f", de: "tocho" }); },
});
add({
  voz: "Entonces recuerdas el coche negro.", fondo: "patio", fv: c => ({ t: c.t, hora: "atardecer" }), musica: "tension", sfx: [["rascado", "@entonces", 0.8], ["latido", "@negro", 0.7]],
  cam: CAM(760, 480, 1.5, 760, 450, 2.2, "in"),
  dibujar(c) {
    const k = c.in("@recuerdas", 0.8);
    c.saturacion = 1 - k * 0.7;
    return LE(c, { x: 980, y: SUELO, flip: true, pose: "ríe", cara: { boca: "sonrisa" } }) + TO(c, { x: 700, y: SUELO, pose: "quieto", cara: { boca: "plana", mirada: [1, 0] } }) +
      G.pensamiento(420, 230, S.g(coche(0, 0, "#1a1a20", { s: 0.34, ventanillaBajada: true, cristal: "#20243a" }), "translate(0,40)"), c.pop("@coche"), { r: 120 });
  },
});
add({
  voz: "Os metéis en líos juntos, como antes:", fondo: "vias", fv: c => ({ desp: Math.round(c.t * 900), t: c.t }), musica: "accion", trans: "barrido", sfx: [["motor", 0.1, 0.7]],
  cam: CAM(960, 600, 1.0, 960, 600, 1.0),
  dibujar(c) {
    const bote = Math.sin(c.t * 30) * 3;
    return S.g(moto(900, 1010, 1.15, c.t * 30) + TO(c, { x: 790, y: 952, pose: POSES.mapa, s: 0.95, cara: { boca: "grito" } }) + mapaMano(c) + LE(c, { x: 905, y: 975, pose: poseMoto(), s: 0.95, cara: { boca: "mueca", ceja: 12 } }), `translate(0,${U.f(bote)})`) + G.velocidad(c, 0.9);
  },
});
add({
  voz: "persecuciones, carreras, encargos.", fondo: "vias", fv: c => ({ desp: Math.round(c.t * 900 + 2000), t: c.t }), sfx: [["whoosh", "@persecuciones", 0.5]],
  cam: CAM(960, 600, 1.0, 960, 600, 1.0),
  dibujar(c) {
    const bote = Math.sin(c.t * 30) * 3;
    return S.g(moto(900, 1010, 1.15, c.t * 30) + TO(c, { x: 790, y: 952, pose: POSES.mapa, s: 0.95, cara: { boca: "grito" } }) + mapaMano(c) + LE(c, { x: 905, y: 975, pose: poseMoto(), s: 0.95, cara: { boca: "mueca" } }), `translate(0,${U.f(bote)})`) +
      G.etiqueta(500, 230, "PERSECUCIONES", c.pop("@persecuciones"), { tam: 40, rot: -4 }) + G.etiqueta(960, 200, "CARRERAS", c.pop("@carreras"), { tam: 40, rot: 3 }) + G.etiqueta(1400, 230, "ENCARGOS", c.pop("@encargos"), { tam: 40, rot: -3 }) + G.velocidad(c, 0.9);
  },
});
add({
  voz: "Tú llevas el mapa. Os perdéis siempre. Y la culpa, según tú, es del que conduce.", fondo: "vias", fv: c => ({ desp: Math.round(c.t * 900 + 4000), t: c.t }), sfx: [["error", "@perdeis", 0.4]],
  cam: CAM(900, 560, 1.2, 900, 560, 1.24),
  dibujar(c) {
    const bote = Math.sin(c.t * 30) * 3;
    return S.g(moto(900, 1010, 1.15, c.t * 30) + TO(c, { x: 790, y: 952, pose: POSES.mapa, s: 0.95, cara: { boca: "grito" } }) + mapaMano(c) + LE(c, { x: 905, y: 975, pose: poseMoto(), s: 0.95, cara: { boca: "mueca", ceja: 20 } }), `translate(0,${U.f(bote)})`) +
      contador(1400, 300, "VECES PERDIDOS", "37", c.pop("@perdeis"), { rot: 3 }) + G.bocadillo(560, 230, ["¡Era a la izquierda,", "hermano!"], c.pop("@culpa"), { cola: [110, 110], de: "tocho" }) + G.velocidad(c, 0.9);
  },
});
add({
  voz: "Y entre una cosa y otra, llamas a Garrido.", fondo: "restaurante", musica: "misterio", trans: "fundido", sfx: [["telefono", "@llamas", 0.5]],
  cam: CAM(1000, 640, 1.15, 1020, 700, 1.4),
  dibujar(c) {
    const ventana = S.rect(1300, 220, 420, 300, "#1a1820", 16, "#fff", 6) + S.g(GA({ t: c.t }, { x: 0, y: 280, s: 0.5, gafas: true, cara: { boca: "sonrisa" } }), "translate(1510,250)");
    return TO(c, { x: 760, y: SUELO, pose: "sentado", cara: { boca: "plana", mirada: [0.6, 0.8] } }) + mesaGrande(1000, SUELO, 600, "#a8744f", "#f4f0e6") + telefonoMovil(1000, 850, 1.1) +
      `<clipPath id="clipVent"><rect x="1300" y="220" width="420" height="300" rx="16"/></clipPath><g clip-path="url(#clipVent)">${S.op(ventana, c.in("@llamas", 0.4))}</g>` + G.etiqueta(1000, 960, "DEBAJO DE LA MESA", c.pop("@llamas"), { tam: 34 });
  },
});
add({
  voz: "Le cuentas dónde se esconde Marcos,", fondo: "papel", trans: "corte", sfx: [["cera", 0.2, 0.5]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.04),
  dibujar(c) { return G.lista(960, 540, "INFORME PARA GARRIDO", [{ t: "Dónde se esconde Marcos", at: "@donde" }, { t: "Qué hacen", at: "fin+5" }, { t: "Con quién van", at: "fin+5" }, { t: "Cuándo duermen", at: "fin+5" }], c, 0, 0, { w: 960, colorTitulo: "#1d2236" }); },
});
add({
  voz: "qué hacen, con quién van, cuándo duermen.", fondo: "papel", sfx: [["cera", 0.2, 0.7]],
  cam: CAM(960, 540, 1.04, 960, 540, 1.08),
  dibujar(c) { return G.lista(960, 540, "INFORME PARA GARRIDO", [{ t: "Dónde se esconde Marcos", at: -99 }, { t: "Qué hacen", at: "@hacen" }, { t: "Con quién van", at: "@quien" }, { t: "Cuándo duermen", at: "@duermen" }], c, 0, 0, { w: 960, colorTitulo: "#1d2236" }); },
});
add({
  voz: "Nadie vigila al simpático. Te lo dije.", fondo: "restaurante", sfx: [["latido", "@dije", 0.6]],
  cam: CAM(780, 560, 1.4, 780, 520, 2.0, "in"),
  dibujar(c) {
    c.saturacion = 1 - c.in("@dije", 0.6) * 0.5;
    return TO(c, { x: 760, y: SUELO, pose: "sentado", cara: { boca: "sonrisaLeve", mirada: [1, 0] } }) + mesaGrande(1000, SUELO, 600, "#a8744f", "#f4f0e6") + G.etiqueta(760, 330, "EL SIMPÁTICO", c.pop("@simpatico"), { tam: 40, fondo: "#ffd23f", de: "tocho" });
  },
});
add({
  voz: "Luego vuelves a la mesa y pides postre.", fondo: "restaurante", musica: "barrio", sfx: [["ding", "@postre", 0.5]],
  cam: CAM(960, 600, 1.15, 960, 600, 1.2),
  dibujar(c) {
    const helado = S.path("M-40,0 L0,90 L40,0 Z", "#e2a95e", TINTA, 5) + S.circ(-18, -16, 30, "#ff8fb8", TINTA, 5) + S.circ(18, -20, 30, "#fff3d0", TINTA, 5) + S.circ(0, -50, 28, "#8a5a3a", TINTA, 5) + S.circ(4, -82, 10, "#e04a3a", TINTA, 3);
    return TO(c, { x: 640, y: SUELO, pose: "sentado", cara: { boca: "sonrisa" } }) + LE(c, { x: 1300, y: SUELO, flip: true, pose: "sentado", cara: { boca: "sonrisaLeve" } }) + mesaGrande(960, SUELO, 760, "#a8744f", "#f4f0e6") +
      G.pop(860, 640, c.pop("@postre"), helado) + G.etiqueta(860, 430, "¡POSTRE!", c.pop("@postre"), { tam: 40, fondo: "#ff8fb8" });
  },
});
add({
  voz: "Leo te mira, sonríe, y te dice que te ha echado de menos.", fondo: "restaurante",
  cam: CAM(1050, 650, 1.3, 1080, 650, 1.38),
  dibujar(c) {
    return TO(c, { x: 640, y: SUELO, pose: "sentado", cara: { boca: "sonrisaLeve" } }) + LE(c, { x: 1300, y: SUELO, flip: true, pose: "sentado", cara: { boca: c.ya("@sonrie") ? "sonrisa" : "plana" } }) + mesaGrande(960, SUELO, 760, "#a8744f", "#f4f0e6") +
      G.bocadillo(1250, 260, ["Te he echado de", "menos, Tocho."], c.pop("@dice"), { cola: [70, 120], de: "leo" });
  },
});
add({
  voz: "Es la primera vez en años que se te quita el hambre.", fondo: "restaurante", musica: "triste", sfx: [["golpeSuave", "@hambre", 0.6]],
  cam: CAM(720, 660, 1.45, 720, 650, 1.6),
  dibujar(c) {
    const k = c.in("@quita", 0.6);
    const helado = S.path("M-40,0 L0,90 L40,0 Z", "#e2a95e", TINTA, 5) + S.circ(-18, -16, 30, "#ff8fb8", TINTA, 5) + S.circ(18, -20, 30, "#fff3d0", TINTA, 5) + S.circ(0, -50, 28, "#8a5a3a", TINTA, 5);
    return TO(c, { x: 640, y: SUELO, pose: "sentado", cara: { boca: "triste", parpado: 0.3 } }) + mesaGrande(960, SUELO, 760, "#a8744f", "#f4f0e6") + S.g(helado, `translate(${U.f(860 + k * 160)},640)`) + contador(540, 420, "HAMBRE", Math.round(100 * (1 - k)) + " %", c.pop("@primera"), { rot: -3 });
  },
});

// ---------------------------------------------------------------- PREGUNTA
add({
  voz: "En este punto, todavía puedes confesar.", fondo: "oscuro", fv: { foco: 0.15 }, trans: "fundido", musica: "pausa",
  cam: CAM(960, 540, 1.0, 960, 540, 1.04),
  dibujar(c) { return S.g(G.comentarios(c, 0, { titulo: "¿Tú confesarías?", coms: [] }), "translate(960,540) scale(0.94)") + G.titular(960, 560, "TODAVÍA PUEDES CONFESAR", c.pop("@confesar"), { tam: 70, color: "#ffd23f" }); },
});
add({
  voz: "¿Tú confesarías? Tienes cinco segundos.", fondo: "oscuro", fv: { foco: 0.15 }, min: 7.4, sfx: [["tictac", "@segundos", 0.6], ["tictac", "@segundos+2.4", 0.6]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.0),
  dibujar(c) {
    const t0 = c.at("@segundos+0.3");
    const cuenta = c.t < t0 ? 5 : Math.max(0, 5 - Math.floor(c.t - t0));
    return S.g(G.comentarios(c, c.in(0.3, 4.5, "lin"), { titulo: "¿Tú confesarías?", cuenta, coms: [["Leo", "Confiesa, Tocho. Aún hay tiempo.", "#c8323c"], ["Marcos", "En Los Naranjos no se traiciona.", "#d9a520"], ["Rulo", "Ni de broma. Calla y cobra.", "#2b4a8a"], ["Garrido", "Yo no he visto nada.", "#6a6d78"]] }), "translate(960,540) scale(0.96)");
  },
});

// ---------------------------------------------------------------- CAPÍTULO 5
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", musica: "tension", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO 5", "Sin vuelta atrás"); } });
add({
  voz: "No confiesas.", fondo: "mesa", trans: "fundido", sfx: [["tijeras", 0.4, 0.9]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.06),
  dibujar(c) {
    const k = c.in(0.5, 1.0);
    const grupo = (sinTocho) => MA({ t: 0 }, { x: -110, y: 160, t: 0, s: 0.36, cara: { boca: "sonrisa" } }) + LE({ t: 0 }, { x: 0, y: 160, t: 0, s: 0.36, cara: { boca: "sonrisa" } }) + RU({ t: 0 }, { x: -60, y: 170, s: 0.0001 }) + (sinTocho ? "" : TO({ t: 0 }, { x: 110, y: 160, t: 0, s: 0.36, cara: { boca: "sonrisa" } }));
    const foto = G.polaroid(860, 540, -3, grupo(true) + S.rect(50, -220, 140, 380, "#bfe3f2") + S.path("M50,-220 L60,-100 L44,0 L58,160", "none", "#fff", 6), "Los Naranjos", 1.2);
    const recorte = S.g(`<g filter="url(#sombraG)">` + S.rect(-80, -200, 170, 400, "#fdfcf7", 4, TINTA, 4) + `</g>` + S.rect(-70, -190, 150, 380, "#bfe3f2") + TO({ t: 0 }, { x: 4, y: 170, t: 0, s: 0.36, cara: { boca: "sonrisa" } }), `translate(${U.f(1040 + k * 420)},${U.f(500 + k * 60)}) rotate(${U.f(k * 14)}) scale(1.2)`);
    return foto + recorte;
  },
});
add({
  voz: "Le tiendes una trampa a Marcos.", fondo: "barrio", fv: c => ({ hora: "noche", t: c.t }), trans: "fundido",
  cam: CAM(960, 560, 1.0, 960, 560, 1.06),
  dibujar(c) {
    const mapa = S.rect(-300, -200, 600, 400, "#efe3c2", 8, TINTA, 6) + S.path("M-240,120 C-100,40 40,120 200,-60", "none", "#c8323c", 8, `stroke-dasharray="20 14"`) + S.path("M180,-90 l40,40 M220,-90 l-40,40", "none", "#c8323c", 10) + S.texto(-150, -130, "MARCOS", 40, TINTA, { fuente: "Lilita" });
    return TO(c, { x: 560, y: CALLE, pose: "senala", cara: { boca: "plana", ceja: 12 } }) + RU(c, { x: 340, y: CALLE, pose: "cruzados", cara: { boca: "sonrisaLeve", ceja: 22 } }) + G.pop(1250, 460, c.pop("@trampa"), mapa, 3);
  },
});
add({
  voz: "Leo llega, y descubre el coche negro…", fondo: "barrio", fv: c => ({ hora: "noche", t: c.t }), sfx: [["latido", "@negro", 0.6]],
  cam: CAM(960, 560, 1.0, 1100, 560, 1.12),
  dibujar(c) { return coche(1300, 1050, "#1a1a20", { ventanillaBajada: true, cristal: "#20243a" }) + LE(c, { x: U.lerp(200, 520, c.entre(0, "@llega+0.4")), y: CALLE, andar: c.ya("@llega+0.4") ? null : { vel: 1.2, correr: true }, pose: "quieto", cara: { boca: c.ya("@descubre") ? "o" : "mueca" } }); },
});
add({
  voz: "…y descubre quién está a su lado.", fondo: "barrio", fv: c => ({ hora: "noche", t: c.t }), sfx: [["golpe", "@lado", 0.8]],
  cam: CAM(1150, 560, 1.05, 1200, 540, 1.15),
  dibujar(c) {
    const luz = c.in("@lado", 0.3);
    return coche(1300, 1050, "#1a1a20", { ventanillaBajada: true, cristal: "#20243a" }) + S.op(TO(c, { x: 1640, y: CALLE, flip: true, pose: "cruzados", cara: { boca: "plana" } }) + RU(c, { x: 1850, y: CALLE, flip: true, pose: "cruzados" }) + CU(c, { x: 1450, y: CALLE - 10, flip: true, pose: "cruzados", gafas: true }), 0.3 + luz * 0.7) +
      LE(c, { x: 520, y: CALLE, pose: "asustado", cara: { boca: "grito" } }) + S.rect(1300, 0, 700, 1200, "url(#gFoco)", 0, "none", 0, `opacity="${U.f(luz * 0.5)}"`) + G.etiqueta(1640, 400, "TÚ", c.pop("@lado"), { tam: 48, fondo: "#ff5a5a", color: "#fff", de: "tocho" });
  },
});
add({
  voz: "Ya no hace falta actuar.", fondo: "oscuro", fv: { foco: 0.2 }, trans: "fundido", sfx: [["tela", "@actuar", 0.6]],
  cam: CAM(960, 630, 1.8, 960, 630, 2.0),
  dibujar(c) {
    const k = c.in("@actuar", 0.6);
    const careta = S.circ(0, 0, 92, "#ffd23f", TINTA, 6) + S.circ(-32, -22, 12, TINTA) + S.circ(32, -22, 12, TINTA) + S.path("M-50,18 Q0,70 50,18", "none", TINTA, 9) + S.path("M-92,0 h-40 M92,0 h40", "none", "#888", 4);
    return TO(c, { x: 960, y: 1030, pose: "quieto", cara: { boca: "plana", ceja: 14, parpado: 0.25 } }) + (k < 1 ? S.g(careta, `translate(${U.f(960 + k * 120)},${U.f(600 + k * 420)}) rotate(${U.f(k * 60)})`, `opacity="${U.f(1 - k * 0.4)}"`) : "");
  },
});
add({
  voz: "Marcos acaba en la cárcel.", fondo: "oscuro", fv: { foco: 0.3, color: "#2a2a34" }, trans: "corte", sfx: [["golpe", "@carcel", 0.9]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) { return MA(c, { x: 960, y: 1020, preso: true, pose: "quieto", cara: { boca: "triste", ceja: 20 } }) + barrotes(560, 160, 800, 900) + G.etiqueta(960, 120, "MARCOS · CÁRCEL", c.pop("@carcel"), { tam: 42 }); },
});
add({
  voz: "Leo se vuelve a ir, lejos de la ciudad.", fondo: "vias", fv: c => ({ hora: "atardecer", t: c.t }), trans: "fundido", sfx: [["whoosh", 0.2, 0.4]],
  cam: CAM(960, 600, 1.0, 960, 600, 1.06),
  dibujar(c) { return LE(c, { x: U.lerp(1100, 1500, c.p), y: 900, s: 0.55, andar: { vel: 0.6 }, cara: { boca: "triste" } }) + G.etiqueta(1300, 380, "LEJOS", c.pop("@lejos"), { tam: 44 }); },
});
add({
  voz: "Y tú… acabas arriba.", fondo: "torre", fv: { pisos: 16 }, trans: "fundido", musica: "barrio", sfx: [["ding", "@arriba", 0.7]],
  cam: { de: [960, 900, 1.3], a: [960, 300, 1.15], hasta: "@arriba+0.6" },
  dibujar(c) { return G.etiqueta(960, 120, "ARRIBA DEL TODO", c.pop("@arriba"), { tam: 44, fondo: "#e8c14a" }) + S.g(TO(c, { x: 960, y: 1000 - 16 * 50 - 160, s: 0.3, estilo: "torre", pose: "victoria" }), ""); },
});

// ---------------------------------------------------------------- CAPÍTULO 6
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO 6", "El rey solo"); } });
add({
  voz: "Tienes dinero, guardaespaldas, y un edificio entero.", fondo: "salaTorre", fv: { alfombra: true }, trans: "fundido", sfx: [["dinero", "@dinero", 0.6]],
  cam: CAM(960, 560, 1.0, 960, 560, 1.06),
  dibujar(c) {
    let s = GUA(c, { x: 400, y: SUELO, pose: "cruzados" }) + GUA(c, { x: 1520, y: SUELO, flip: true, pose: "cruzados", semilla: 30 });
    s += c.ya("@dinero") ? fajo(780, 1000, 1.2) + fajo(1140, 1000, 1.2, 6) + fajo(960, 1040, 1.3, -4) : "";
    return s + TO(c, { x: 960, y: SUELO - 20, estilo: "torre", pose: "cruzados", cara: { boca: "sonrisaLeve" } }) + tic(560, 220, c.pop("@dinero")) + tic(960, 220, c.pop("@guardaespaldas")) + tic(1360, 220, c.pop("@edificio")) +
      G.etiqueta(560, 320, "DINERO", c.pop("@dinero"), { tam: 34 }) + G.etiqueta(960, 320, "GUARDAESPALDAS", c.pop("@guardaespaldas"), { tam: 34 }) + G.etiqueta(1360, 320, "EDIFICIO", c.pop("@edificio"), { tam: 34 });
  },
});
add({
  voz: "Todo lo que querías.", fondo: "salaTorre", fv: { alfombra: true },
  cam: CAM(960, 520, 1.3, 960, 500, 1.4),
  dibujar(c) { return TO(c, { x: 960, y: SUELO - 20, estilo: "torre", pose: "victoria", cara: { boca: "sonrisa" } }) + G.titular(960, 200, "TODO", c.pop("@todo"), { tam: 110, color: "#e8c14a" }); },
});
add({
  voz: "Pero ya nadie se ríe de tus chistes de verdad.", fondo: "salaTorre", fv: { alfombra: true }, musica: "triste", sfx: [["risas", "@rie", 0.3]],
  cam: CAM(960, 540, 1.6, 960, 560, 1.0, "inOut"),
  dibujar(c) {
    return GUA(c, { x: 400, y: SUELO, pose: "quieto", cara: { boca: "sonrisaLeve" } }) + GUA(c, { x: 1520, y: SUELO, flip: true, pose: "quieto", semilla: 30, cara: { boca: "sonrisaLeve" } }) +
      TO(c, { x: 960, y: SUELO - 20, estilo: "torre", pose: "senala", cara: { boca: "sonrisa" } }) + G.bocadillo(1200, 260, ["¿Por qué el pollo", "cruzó la calle?"], c.pop("@chistes-0.4"), { tam: 36, cola: [-120, 120], de: "tocho" });
  },
});
add({
  voz: "Te ríen todos, que es peor.", fondo: "salaTorre", fv: { alfombra: true }, sfx: [["risas", 0.1, 0.5]],
  cam: CAM(960, 560, 1.0, 960, 560, 1.04),
  dibujar(c) {
    return GUA(c, { x: 400, y: SUELO, pose: "ríe", cara: { boca: "dientes" } }) + GUA(c, { x: 1520, y: SUELO, flip: true, pose: "ríe", semilla: 30, cara: { boca: "dientes" } }) + TO(c, { x: 960, y: SUELO - 20, estilo: "torre", pose: "quieto", cara: { boca: "plana" } }) +
      G.pop(400, 280, c.pop(0.2), S.texto(0, 0, "JA. JA.", 46, "#fff", { fuente: "Lilita", borde: TINTA, bordeAncho: 7 })) + G.pop(1520, 280, c.pop(0.4), S.texto(0, 0, "JA. JA.", 46, "#fff", { fuente: "Lilita", borde: TINTA, bordeAncho: 7 })) + G.etiqueta(960, 320, "RISA FALSA", c.pop("@peor"), { tam: 38, fondo: "#ff5a5a", color: "#fff" });
  },
});
add({
  voz: "No hay barbacoas, no hay canchas, no hay amigos.", fondo: "oscuro", fv: { foco: 0.2 }, trans: "fundido",
  cam: CAM(960, 540, 1.0, 960, 540, 1.04),
  dibujar(c) {
    const iconos = [["@barbacoas", "BARBACOAS", S.rect(-70, -40, 140, 40, "#2a2a30", 8, TINTA, 5) + S.path("M-50,0 L-70,80 M50,0 L70,80", "none", TINTA, 8)], ["@canchas", "CANCHAS", S.circ(0, 0, 60, "#e8773a", TINTA, 6) + S.path("M-60,0 h120 M0,-60 v120", "none", TINTA, 4)], ["@amigos", "AMIGOS", S.path("M0,30 l-50,-50 a28,28 0 0 1 50,-30 a28,28 0 0 1 50,30 z", NARANJA, TINTA, 6)]];
    return iconos.map(([a, txt, ic], i) => G.pop(480 + i * 480, 480, c.pop(a), ic + S.texto(0, 170, txt, 50, "#fff", { fuente: "Lilita", borde: TINTA, bordeAncho: 7 })) + tachar(480 + i * 480, 470, 260, c.in(a + "+0.4", 0.3))).join("");
  },
});
add({
  voz: "Te encierras en lo más alto.", fondo: "torre", fv: { pisos: 1 }, trans: "fundido", sfx: [["golpe", "@encierras", 0.5]],
  cam: CAM(960, 300, 1.4, 960, 300, 1.5),
  dibujar(c) { return S.rect(720, 1000 - 16 * 50 - 80, 480, 50, "#ffe9a0", 0, "none", 0, `opacity="${U.f(0.7)}"`) + G.etiqueta(960, 120, "PLANTA 16", c.pop("@alto"), { tam: 40 }); },
});
add({
  voz: "Te pones chaleco hasta para ver la tele.", fondo: "salaTorre", trans: "fundido",
  cam: CAM(960, 600, 1.15, 960, 600, 1.2),
  dibujar(c) {
    const sofa = S.rect(-260, -90, 520, 90, "#7a1a2a", 30, TINTA, 6) + S.rect(-280, -200, 560, 130, "#8a2232", 40, TINTA, 6) + S.rect(-300, -110, 70, 130, "#8a2232", 20, TINTA, 6) + S.rect(230, -110, 70, 130, "#8a2232", 20, TINTA, 6);
    return tele(1460, 640, 0.8, S.rect(-230, -164, 460, 288, "#3a5a7a") + S.texto(0, 10, "TELE", 40, "#fff", { fuente: "Lilita" })) + S.g(sofa, "translate(700,960)") +
      TO(c, { x: 700, y: 970, estilo: "torre", pose: "sentado", cara: { boca: "plana", mirada: [1, 0] } }) + G.etiqueta(700, 330, "CHALECO PARA VER LA TELE", c.pop("@chaleco"), { tam: 38, de: "tocho" });
  },
});
add({
  voz: "Vendiste a tu familia para no volver a ser el segundo.", fondo: "oscuro", fv: { foco: 0.2 },
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) {
    const camiseta = S.path("M-120,-140 L-40,-160 Q0,-130 40,-160 L120,-140 L170,-60 L110,-30 L100,160 L-100,160 L-110,-30 L-170,-60 Z", NARANJA, TINTA, 7) + S.texto(0, 60, "2", 180, "#f4f2ec", { fuente: "Lilita", borde: TINTA, bordeAncho: 8 });
    return G.pop(960, 520, c.pop("@familia"), camiseta) + tachar(960, 520, 420, c.in("@segundo", 0.3)) + G.etiqueta(960, 860, "EL SEGUNDO", c.pop("@segundo"), { tam: 44 });
  },
});
add({
  voz: "Ahora eres el primero…", fondo: "oscuro", fv: { foco: 0.3 }, sfx: [["brillo", "@primero", 0.7]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) { return G.titular(960, 520, "Nº 1", c.pop("@primero"), { tam: 260, color: "#e8c14a" }) + chispitas(c, 960, 480); },
});
add({
  voz: "…de una sala vacía.", fondo: "salaTorre", fv: { alfombra: true }, trans: "corte", tras: 0.8, sfx: [["zumbido", 0.2, 0.5]],
  cam: CAM(960, 760, 2.2, 960, 560, 0.9, "inOut"),
  dibujar(c) { return TO(c, { x: 960, y: SUELO - 20, s: 0.55, estilo: "torre", pose: "bolsillos", cara: { boca: "plana" } }) + G.etiqueta(960, 200, "SALA VACÍA", c.pop("@vacia"), { tam: 44 }); },
});
add({
  voz: "En la tele ves cómo cambia la ciudad.", fondo: "salaTorre", trans: "fundido", musica: "misterio",
  cam: CAM(1460, 600, 1.3, 1460, 620, 1.9),
  dibujar(c) { return tele(1460, 640, 0.8, pantallaCiudad(c, c.in(0.3, 3))) + TO(c, { x: 700, y: 970, estilo: "torre", pose: "sentado", cara: { boca: "plana", mirada: [1, 0] } }); },
});
add({
  voz: "Tus negocios están en todas las esquinas.", fondo: "barrio", fv: c => ({ humo: 0.6, t: c.t }), trans: "fundido",
  cam: CAM(960, 560, 1.05, 960, 560, 1.1),
  dibujar(c) {
    c.saturacion = 0.6;
    let s = "";
    for (let i = 0; i < 4; i++) s += P.persona({ x: 200 + i * 500, y: CALLE, t: c.t, id: "vecino", piel: ["#6b4230", "#86573a", "#7a4b32", "#5e3a28"][i], peinado: i % 2 ? "corto" : "calvo", pelo: "#16121a", camisa: ["#7a7a84", "#6a5a4a", "#5a6a7a", "#8a7a6a"][i], pose: "relajado", cara: { boca: "triste", parpado: 0.5 } });
    return s + S.rect(-300, -300, W + 600, H + 600, TURQUESA, 0, "none", 0, `opacity="0.2"`) + G.etiqueta(960, 260, "EN TODAS LAS ESQUINAS", c.pop("@esquinas"), { tam: 40, fondo: TURQUESA, color: "#fff" });
  },
});
add({
  voz: "También en la de tu antigua casa.", fondo: "barrio", fv: c => ({ humo: 0.7, t: c.t }),
  cam: CAM(600, 520, 1.6, 600, 500, 1.7),
  dibujar(c) { c.saturacion = 0.55; return G.etiqueta(600, 300, "TU ANTIGUA CASA", c.pop("@casa"), { tam: 40, flecha: 40 }) + S.rect(-300, -300, W + 600, H + 600, TURQUESA, 0, "none", 0, `opacity="0.2"`); },
});
add({
  voz: "Gente que te saludaba de niño, ahora ni te reconoce.", fondo: "barrio", fv: c => ({ humo: 0.5, t: c.t }),
  cam: CAM(960, 560, 1.15, 960, 560, 1.2),
  dibujar(c) {
    c.saturacion = 0.6;
    const vecina = P.persona({ x: 1250, y: CALLE, t: c.t, id: "vecina", prop: "adulta", piel: "#7d5038", peinado: "melena", pelo: "#16121a", camisa: "#c0607a", vestido: true, flip: !c.ya("@reconoce"), pose: c.ya("@reconoce") ? "quieto" : "saluda", cara: { boca: c.ya("@reconoce") ? "plana" : "sonrisa" } });
    return vecina + TO(c, { x: 700, y: CALLE, estilo: "torre", pose: "saluda", cara: { boca: "sonrisaLeve" } }) + G.etiqueta(1250, 400, "¿QUIÉN ERES?", c.pop("@reconoce"), { tam: 38, de: "vecina" });
  },
});
add({
  voz: "Un día, Rulo desaparece con la mitad del dinero.", fondo: "salaTorre", trans: "fundido", musica: "triste", sfx: [["telefono", 0.2, 0.6], ["telefono", 1.8, 0.6]],
  cam: CAM(960, 640, 1.3, 960, 660, 1.45),
  dibujar(c) {
    const vibra = Math.sin(c.t * 50) * 4;
    const gorra = S.path("M-80,0 C-80,-80 80,-80 80,0 Z", "#2b4a8a", TINTA, 6) + S.path("M-30,-60 C-20,-70 20,-70 30,-60 L28,-20 L-28,-20 Z", "#2b4a8a", TINTA, 4) + estrella(0, -32, 16, "#f4f2ec", TINTA, 3) + S.path("M60,-4 L150,10 L146,24 L60,14 Z", "#2b4a8a", TINTA, 5);
    return S.rect(760, 840, 400, 20, "#3a2a20", 4, TINTA, 4) + S.g(telefonoMovil(0, 0, 1.4), `translate(${U.f(900 + vibra)},800) rotate(90)`) + S.g(gorra, "translate(1080,836)") + G.etiqueta(1080, 640, "RULO", c.pop("@rulo"), { tam: 40 }) + tachar(1080, 640, 220, c.in("@desaparece", 0.3)) + G.pop(1300, 560, c.pop("@mitad"), S.texto(0, 0, "−50 %", 70, "#ff5a5a", { fuente: "Lilita", borde: TINTA, bordeAncho: 7 }));
  },
});
add({
  voz: "No lloras. Subes la seguridad.", fondo: "salaTorre", fv: { alfombra: true }, sfx: [["pasos", "@seguridad", 0.5]],
  cam: CAM(960, 560, 1.0, 960, 560, 1.04),
  dibujar(c) {
    let s = "";
    const n = c.ya("@seguridad") ? Math.min(6, 2 + Math.floor((c.t - c.at("@seguridad")) * 4)) : 2;
    const xs = [400, 1520, 240, 1680, 560, 1360];
    for (let i = 0; i < n; i++) s += GUA(c, { x: xs[i], y: SUELO - (i > 1 ? 30 : 0), s: i > 1 ? 0.92 : 1, flip: xs[i] > 960, pose: "cruzados", semilla: 30 + i });
    return s + TO(c, { x: 960, y: SUELO - 20, estilo: "torre", pose: "cruzados", cara: { boca: "plana", ceja: 10 } }) + contador(960, 200, "SEGURIDAD", "+" + (n - 2), c.pop("@seguridad"));
  },
});
add({
  voz: "Y luego te enteras de otra cosa:", fondo: "salaTorre", musica: "tension",
  cam: CAM(1460, 620, 1.5, 1460, 620, 1.7),
  dibujar(c) { return tele(1460, 640, 0.8, pantallaNoticia(c, false)); },
});
add({
  voz: "Marcos está libre.", fondo: "salaTorre", sfx: [["golpe", "@libre", 0.8]],
  cam: CAM(1460, 620, 1.7, 1460, 620, 1.75),
  dibujar(c) { return tele(1460, 640, 0.8, pantallaNoticia(c, c.ya("@libre"))); },
});
add({
  voz: "Leo tiene pruebas, gente… y un motivo.", fondo: "oscuro", fv: { foco: 0.2 }, trans: "fundido",
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) {
    const diana = S.circ(0, 0, 70, "#fff", "#c8323c", 14) + S.circ(0, 0, 40, "none", "#c8323c", 14) + S.circ(0, 0, 12, "#c8323c");
    return LE(c, { x: 960, y: 1030, pose: "cruzados", cara: { boca: "plana", ceja: 22 } }) + G.pop(400, 300, c.pop("@pruebas"), S.rect(-110, -80, 220, 160, "#e8c675", 8, TINTA, 6) + S.rect(-110, -100, 90, 30, "#e8c675", 6, TINTA, 5) + S.texto(0, 14, "PRUEBAS", 36, "#5a3a1a", { fuente: "Lilita" })) + G.pop(1520, 300, c.pop("@gente"), S.g(MA({ t: 0 }, { x: -50, y: 120, s: 0.3 }) + S.g(P.persona({ x: 50, y: 120, s: 0.3, t: 0, piel: "#6b4230", peinado: "calvo", camisa: NARANJA }), ""), "translate(0,-60)")) +
      G.pop(960, 190, c.pop("@motivo"), diana) + G.etiqueta(960, 330, "UN MOTIVO", c.pop("@motivo"), { tam: 42, fondo: "#ff5a5a", color: "#fff" });
  },
});
add({
  voz: "Cuentas tus guardaespaldas.", fondo: "salaTorre", fv: { alfombra: true }, sfx: [["pop", "@cuentas+0.3", 0.5], ["pop", "@cuentas+0.6", 0.5], ["pop", "@cuentas+0.9", 0.5]],
  cam: CAM(960, 560, 1.0, 960, 560, 1.04),
  dibujar(c) {
    const xs = [240, 400, 560, 1360, 1520, 1680];
    let s = "";
    xs.forEach((x, i) => { s += GUA(c, { x, y: SUELO - (i % 2) * 20, flip: x > 960, pose: "cruzados", semilla: 30 + i }); s += G.pop(x, 300, c.pop(`@cuentas+${U.f(0.3 + i * 0.25)}`), S.circ(0, 0, 40, "#ffd23f", TINTA, 5) + S.texto(0, 16, String(i + 1), 44, TINTA, { fuente: "Lilita" })); });
    return s + TO(c, { x: 960, y: SUELO - 20, estilo: "torre", pose: "senala", cara: { boca: "o", sudor: true } });
  },
});
add({
  voz: "Los vuelves a contar.", fondo: "salaTorre", fv: { alfombra: true }, sfx: [["pop", "@contar", 0.5]],
  cam: CAM(960, 520, 1.5, 960, 500, 1.6),
  dibujar(c) { return TO(c, { x: 960, y: SUELO - 20, estilo: "torre", pose: "senala", cara: { boca: "o", sudor: true, mirada: [Math.sin(c.t * 4), 0] } }) + contador(960, 200, "GUARDAESPALDAS", c.ya("@contar") ? "6… ¿6?" : "6", 1); },
});
add({
  voz: "Nunca has tenido tanta compañía, ni tanto miedo.", fondo: "salaTorre", fv: { alfombra: true }, sfx: [["latido", "@miedo", 0.8]],
  cam: CAM(960, 570, 1.9, 960, 570, 2.3, "in"),
  dibujar(c) { c.temblor("@miedo", 1.2, 4); return TO(c, { x: 960, y: SUELO - 20, estilo: "torre", pose: "asustado", cara: { boca: "triste", sudor: true, ceja: -14 } }) + G.etiqueta(960, 360, "MIEDO", c.pop("@miedo"), { tam: 44, fondo: "#ff5a5a", color: "#fff" }); },
});

// ---------------------------------------------------------------- CLÍMAX
add({
  voz: "Una noche, suena la alarma.", fondo: "torre", fv: { pisos: 0 }, trans: "fundido", musica: "accion", sfx: [["alarma", "@alarma", 0.5]],
  cam: CAM(960, 560, 1.0, 960, 540, 1.06),
  dibujar(c) { if (c.ya("@alarma")) G.alarma(c, 0.8); return ""; },
});
add({
  voz: "Alguien está subiendo.", fondo: "torre", fv: c => ({ pisos: Math.floor(c.p * 5) }),
  cam: CAM(960, 760, 1.25, 960, 640, 1.25),
  dibujar(c) { G.alarma(c, 0.6); return ""; },
});
add({
  voz: "Planta por planta.", fondo: "torre", fv: c => ({ pisos: 5 + Math.floor(c.p * 11) }), sfx: [["pasos", 0.3, 0.6]],
  cam: CAM(960, 640, 1.25, 960, 260, 1.25),
  dibujar(c) { G.alarma(c, 0.6); return G.etiqueta(1350, 250, "PLANTA " + (5 + Math.floor(c.p * 11)), 1, { tam: 40 }); },
});
add({
  voz: "No necesitas mirar las cámaras.", fondo: "salaTorre", trans: "corte",
  cam: CAM(960, 540, 1.1, 960, 540, 1.14),
  dibujar(c) {
    G.alarma(c, 0.35);
    let s = "";
    for (let i = 0; i < 3; i++) s += camaraVigil(560 + i * 400, 320, 0.85, S.rect(-200, -130, 400, 260, "#1a2a1e") + siluetaLeo(0, 120, 0.4, 0.6), "CAM " + (i + 1));
    return s + TO(c, { x: 960, y: SUELO - 20, estilo: "torre", flip: true, pose: "quieto", cara: { boca: "plana", mirada: [-1, 0] } });
  },
});
add({
  voz: "Sabes quién es.", fondo: "salaTorre", tras: 0.6,
  cam: CAM(960, 570, 2.1, 960, 570, 2.3),
  dibujar(c) { G.alarma(c, 0.3); return TO(c, { x: 960, y: SUELO - 20, estilo: "torre", pose: "quieto", cara: { boca: "plana", parpado: 0.3 } }); },
});
add({
  voz: "La puerta se abre.", fondo: "oscuro", fv: { color: "#1a1622", foco: 0 }, trans: "corte", musica: "ninguna", sfx: [["puerta", "@puerta", 0.8]],
  cam: CAM(960, 600, 1.0, 960, 580, 1.12),
  dibujar(c) {
    const k = c.in("@abre", 1.2);
    return S.rect(-300, 900, W + 600, 500, "url(#pMarmol)") + puertaSala(960, 900, k, k) + siluetaLeo(960, 900, 1.0, k);
  },
});
add({
  voz: "Leo no pregunta cuánto ganas.", fondo: "salaTorre", musica: "triste",
  cam: CAM(960, 560, 1.15, 960, 560, 1.2),
  dibujar(c) { return LE(c, { x: 1340, y: SUELO, flip: true, pose: "quieto", cara: { boca: "plana", ceja: 20 } }) + TO(c, { x: 640, y: SUELO - 20, estilo: "torre", pose: "quieto", cara: { boca: "plana" } }) + G.etiqueta(1000, 260, "¿CUÁNTO GANAS?", c.pop("@cuanto"), { tam: 40 }) + tachar(1000, 252, 380, c.in("@ganas+0.2", 0.3)); },
});
add({
  voz: "Pregunta por qué.", fondo: "salaTorre",
  cam: CAM(1260, 480, 1.7, 1260, 470, 1.8),
  dibujar(c) { return LE(c, { x: 1340, y: SUELO, flip: true, pose: "quieto", cara: { boca: "abierta", ceja: 16 } }) + G.bocadillo(1100, 230, "¿Por qué, Tocho?", c.pop("@pregunta"), { cola: [140, 110], de: "leo" }); },
});
add({
  voz: "Podrías pedir perdón.", fondo: "salaTorre",
  cam: CAM(700, 540, 1.7, 700, 540, 1.8),
  dibujar(c) { return TO(c, { x: 640, y: SUELO - 20, estilo: "torre", pose: "quieto", cara: { boca: "triste", parpado: 0.2 } }) + G.pensamiento(900, 380, S.texto(0, 16, "Perdón…", 50, TINTA, { fuente: "Mano" }), c.pop("@perdon-0.3"), { r: 110 }); },
});
add({
  voz: "Pero llevas demasiado tiempo creyéndote tu propia excusa.", fondo: "salaTorre",
  cam: CAM(700, 540, 1.8, 700, 540, 1.9),
  dibujar(c) {
    const k = c.in("@pero", 0.4);
    return TO(c, { x: 640, y: SUELO - 20, estilo: "torre", pose: "cruzados", cara: { boca: "plana", ceja: 12 } }) + S.op(G.pensamiento(900, 380, S.texto(0, 16, "Perdón…", 50, TINTA, { fuente: "Mano" }), 1, { r: 110 }), 1 - k) +
      G.etiqueta(900, 380, "TU PROPIA EXCUSA", c.pop("@excusa"), { tam: 40, fondo: "#ffd23f" });
  },
});
add({
  voz: "Le dices que viste la oportunidad, y la cogiste.", fondo: "salaTorre",
  cam: CAM(960, 520, 1.25, 960, 520, 1.3),
  dibujar(c) { return LE(c, { x: 1340, y: SUELO, flip: true, pose: "quieto", cara: { boca: "plana", ceja: 24 } }) + TO(c, { x: 640, y: SUELO - 20, estilo: "torre", pose: "senala", cara: { boca: "abierta" } }) + G.bocadillo(560, 230, ["Vi la oportunidad", "y la cogí."], c.pop("@dices"), { cola: [110, 110], de: "tocho" }); },
});
add({
  voz: "Leo no te pega. Deja una foto encima de la mesa…", fondo: "salaTorre", sfx: [["golpeSuave", "@foto", 0.6]],
  cam: CAM(1000, 620, 1.2, 1060, 700, 1.4),
  dibujar(c) {
    const k = c.in("@deja", 0.8);
    const foto = MA({ t: 0 }, { x: -60, y: 150, t: 0, s: 0.32, cara: { boca: "sonrisa" } }) + LE({ t: 0 }, { x: 40, y: 150, t: 0, s: 0.32, cara: { boca: "sonrisa" } }) + S.rect(80, -200, 110, 360, "#bfe3f2");
    return S.rect(940, 840, 420, 22, "#3a2a20", 4, TINTA, 4) + LE(c, { x: U.lerp(1340, 1260, k), y: SUELO, flip: true, pose: k > 0 && k < 1 ? "senala" : "quieto", cara: { boca: "plana", ceja: 20 } }) +
      TO(c, { x: 640, y: SUELO - 20, estilo: "torre", pose: "quieto", cara: { boca: "triste" } }) + (k > 0.6 ? G.polaroid(1150, 760, -8, foto, "", 0.5) : "");
  },
});
add({
  voz: "…y se va.", fondo: "salaTorre", tras: 0.8, sfx: [["puerta", "@va", 0.7]],
  cam: CAM(960, 560, 1.1, 960, 560, 1.14),
  dibujar(c) {
    const x = U.lerp(1340, 2300, c.entre(0, "fin", "in"));
    return S.rect(940, 840, 420, 22, "#3a2a20", 4, TINTA, 4) + G.polaroid(1150, 760, -8, S.rect(-200, -200, 400, 360, "#bfe3f2"), "", 0.5) + LE(c, { x, y: SUELO, andar: { vel: 0.8 }, cara: { boca: "plana" } }) +
      TO(c, { x: 640, y: SUELO - 20, estilo: "torre", pose: "quieto", cara: { boca: "triste", mirada: [1, 0] } });
  },
});
add({
  voz: "Y entonces suben otros. Garrido ya no te necesita.", fondo: "salaTorre", musica: "tension", sfx: [["sirena", 0.2, 0.6], ["pasos", "@suben", 0.7]],
  cam: CAM(960, 560, 1.05, 1000, 560, 1.15),
  dibujar(c) {
    const k = c.in("@suben", 1.0);
    const luz = (Math.sin(c.t * 10) > 0) ? "#ff2a3a" : "#2a6aff";
    return S.rect(-300, -300, W + 600, H + 600, luz, 0, "none", 0, `opacity="0.14"`) + GA(c, { x: U.lerp(2100, 1320, k), y: SUELO, flip: true, pose: k >= 1 ? "cruzados" : "quieto", andar: k > 0 && k < 1 ? { vel: 0.8 } : null, cara: { boca: "sonrisa" } }) +
      TO(c, { x: 640, y: SUELO - 20, estilo: "torre", pose: "asustado", cara: { boca: "o", sudor: true } }) + G.bocadillo(1320, 250, ["Se acabó el negocio,", "Tocho."], c.pop("@necesita"), { cola: [0, 120], de: "garrido" });
  },
});
add({
  voz: "Las esposas se cierran.", fondo: "oscuro", fv: { foco: 0.2 }, trans: "corte", tras: 0.6, sfx: [["sello", "@cierran", 0.9]],
  cam: CAM(960, 540, 1.2, 960, 540, 1.35),
  dibujar(c) {
    const k = c.in("@cierran-0.2", 0.3);
    const aro = (x, a) => S.g(S.path("M-60,0 A60,60 0 1 1 60,0", "none", "#b9bcc6", 16) + S.path("M-60,0 A60,60 0 1 1 60,0", "none", TINTA, 3) + S.path(`M60,0 A60,60 0 0 1 ${U.f(60 * Math.cos(U.rad(a)))},${U.f(60 * Math.sin(U.rad(a)))}`, "none", "#b9bcc6", 16), `translate(${x},560)`);
    return aro(800, U.lerp(10, 180, k)) + aro(1120, U.lerp(10, 180, k)) + S.path("M860,560 L1060,560", "none", "#b9bcc6", 10) + G.titular(960, 260, "CLIC", c.pop("@cierran"), { tam: 110, color: "#f3e6c8" });
  },
});
add({
  voz: "Y lo último que ves, antes de que se cierre la puerta, es la foto. El niño que te seguía por el barrio.", fondo: "liso", fv: { color: "#f4e6c8" }, trans: "fundido", musica: "emotivo",
  cam: CAM(960, 540, 1.0, 960, 520, 1.25),
  dibujar(c) {
    c.saturacion = 0.8;
    const ninos = LEN({ t: c.t }, { x: 40, y: 170, t: c.t, s: 0.5, pose: "saluda", cara: { boca: "sonrisa" } }) + S.op(TON({ t: 0 }, { x: -110, y: 170, t: 0, s: 0.5, cara: { boca: "sonrisa" } }), 1 - c.in("@nino", 1.2) * 0.8);
    return G.polaroid(960, 520, -3, ninos, "Los Naranjos", 1.6);
  },
});

// ---------------------------------------------------------------- FINAL
add({
  voz: "En otra vida, dijiste que no.", fondo: "patio", fv: c => ({ hora: "atardecer", t: c.t }), trans: "fundido", min: 2.8,
  cam: CAM(960, 560, 1.0, 960, 560, 1.06),
  dibujar(c) { return mesaFinal(c, 1); },
});
add({
  voz: "Te quedaste en Los Naranjos, sin torre y sin dinero,", fondo: "patio", fv: c => ({ hora: "atardecer", t: c.t }),
  cam: CAM(960, 560, 1.06, 960, 560, 1.1),
  dibujar(c) { return mesaFinal(c, 1) + G.etiqueta(560, 200, "SIN TORRE", c.pop("@torre"), { tam: 38 }) + G.etiqueta(1360, 200, "SIN DINERO", c.pop("@dinero"), { tam: 38 }); },
});
add({
  voz: "comiendo con tus amigos.", fondo: "patio", fv: c => ({ hora: "atardecer", t: c.t }), tras: 0.6, sfx: [["risas", 0.3, 0.4]],
  cam: CAM(960, 560, 1.1, 960, 540, 1.16),
  dibujar(c) { return mesaFinal(c, 1) + G.etiqueta(960, 220, "AMIGOS", c.pop("@amigos"), { tam: 48, fondo: "#b3f28c" }); },
});
add({
  voz: "En esta, no.", fondo: "patio", fv: c => ({ hora: "atardecer", t: c.t }), tras: 1.4, musica: "triste",
  cam: CAM(960, 560, 1.16, 960, 600, 1.3),
  dibujar(c) {
    const k = c.in("@esta", 1.2);
    c.saturacion = 1 - k * 0.8;
    return mesaFinal(c, 1 - k) + S.rect(-300, -300, W + 600, H + 600, "#000", 0, "none", 0, `opacity="${U.f(c.in("fin-0.9", 0.8))}"`);
  },
});
add({
  fondo: "mesa", dur: 3.4, trans: "fundido", sfx: [["libro", 1.4, 1]],
  cam: CAM(960, 540, 1.1, 960, 540, 1.0),
  dibujar(c) {
    const foto = G.polaroid(1220, 330, -4, TO({ t: 0 }, { x: 0, y: 160, s: 0.5, t: 0, pose: "bolsillos", cara: { boca: "sonrisaLeve" } }), "", 0.35);
    return G.libro(960, 540, 1 - c.entre(0.4, 1.6), { nombre: "Fermín", izq: ["El niño", "del", "bocadillo"], capitulo: "Fin", derTitulo: "La vida de Fermín", edad: "el Tocho", pagina: foto });
  },
});
add({
  voz: "¿Tocho merecía el perdón?", fondo: "oscuro", fv: { foco: 0.15 }, trans: "fundido", musica: "emotivo",
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) {
    return G.pop(560, 560, c.pop("@merecia"), S.rect(-300, -180, 600, 360, "#2f6e4a", 30, "#fff", 8) + S.texto(0, -20, "SÍ", 80, "#fff", { fuente: "Lilita" }) + S.texto(0, 74, "todos merecen otra", 42, "#d9ffe6", { fuente: "Mano" }), -3) +
      G.pop(1360, 560, c.pop("@perdon"), S.rect(-300, -180, 600, 360, "#7d2234", 30, "#fff", 8) + S.texto(0, -20, "NO", 80, "#fff", { fuente: "Lilita" }) + S.texto(0, 74, "vendió a su familia", 42, "#ffd9df", { fuente: "Mano" }), 3) +
      G.titular(960, 220, "¿Y TÚ?", c.pop(0.1), { tam: 90, color: "#ffd23f" });
  },
});
add({
  voz: "Escríbelo abajo, y dime quién nace en el próximo vídeo.", fondo: "oscuro", fv: { foco: 0.15 }, tras: 1.2,
  cam: CAM(960, 540, 1.0, 960, 540, 1.04),
  dibujar(c) {
    G.aviso(c, AVISO);
    return S.g(G.comentarios(c, c.in(0.2, 2.5, "lin"), { titulo: "¿Quién nace en el próximo vídeo?", coms: [["Leo", "¡Que nazca Leo!", "#c8323c"], ["Rulo", "Rulo de niño, ya enfadado", "#2b4a8a"], ["Garrido", "El comisario Garrido. Os lo pido.", "#6a6d78"], ["Marcos", "Marcos, el hermano mayor", "#d9a520"]] }), `translate(960,492) scale(0.92)`);
  },
});
add({
  fondo: "oscuro", dur: 4.5, musica: "barrio",
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) {
    G.aviso(c, AVISO);
    return S.op(S.texto(960, 430, "¿Y si nacieras como…?", 86, "#f3e6c8", { fuente: "Lora", peso: 700 }), c.in(0.2, 0.8)) +
      S.op(S.texto(960, 540, "Próximo capítulo: lo eliges tú", 44, "#c9a35b", { fuente: "Lora", peso: 500, cursiva: true }), c.in(1.0, 0.8)) +
      TON(c, { x: 960, y: 900, s: 0.5, pose: "saluda", lleva: "bocadillo", cara: { boca: "sonrisa" } });
  },
});

// ---------------------------------------------------------------------------- piezas que usan los planos
function chispitas(c, x, y) {
  let s = "";
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + c.t * 0.8, k = (Math.sin(c.t * 4 + i * 1.7) + 1) / 2; s += estrella(x + Math.cos(a) * 300, y + Math.sin(a) * 180, 12 + k * 14, "#ffe27a", TINTA, 3, c.t * 60); }
  return s;
}
function pantallaCiudad(c, humo) {
  let s = S.rect(-230, -164, 460, 288, "#5a7a9a");
  for (let i = 0; i < 7; i++) { const h = 60 + U.azar(i * 3) * 120; s += S.rect(-230 + i * 68, 124 - h, 60, h, "#2a3040", 0, TINTA, 2); }
  s += S.rect(-230, -164, 460, 288, "url(#gHumo)", 0, "none", 0, `opacity="${U.f(humo)}"`) + S.rect(-230, -164, 460, 288, TURQUESA, 0, "none", 0, `opacity="${U.f(humo * 0.3)}"`);
  return s + S.rect(-230, 70, 460, 54, "#c8323c") + S.texto(0, 108, "PUERTO CIPRÉS, CADA VEZ PEOR", 26, "#fff", { fuente: "Lilita" });
}
function pantallaNoticia(c, libre) {
  let s = S.rect(-230, -164, 460, 288, "#1d2a4a");
  s += S.rect(-200, -140, 180, 180, "#3a4a6a", 6) + S.g(MA({ t: c.t }, { x: 0, y: 230, s: 0.4, preso: !libre, cara: { boca: libre ? "sonrisaLeve" : "plana" } }), "translate(-110,-150)");
  s += S.texto(90, -80, "ÚLTIMA", 40, "#fff", { fuente: "Lilita" }) + S.texto(90, -30, "HORA", 40, "#ffd23f", { fuente: "Lilita" });
  s += S.rect(-230, 60, 460, 64, "#c8323c") + S.texto(0, 104, libre ? "MARCOS, EN LIBERTAD" : "NOTICIAS DE PUERTO CIPRÉS", 26, "#fff", { fuente: "Lilita" });
  return s;
}
// la mesa de Los Naranjos al atardecer: k = 1 todos, k -> 0 se van y quedas solo
function mesaFinal(c, k) {
  let s = "";
  const op = U.clamp(k);
  s += silla(580, SUELO) + silla(1340, SUELO) + silla(1600, SUELO) + silla(320, SUELO);
  s += S.op(MA(c, { x: 1340, y: SUELO, flip: true, pose: "sentado", cara: { boca: "sonrisa" } }) + RU(c, { x: 1600, y: SUELO, flip: true, pose: "sentado", lleva: "refresco", cara: { boca: "sonrisaLeve" } }) + LE(c, { x: 580, y: SUELO, pose: "comeSentado", lleva: "hamburguesa", cara: { boca: "sonrisa" } }), op);
  s += TO(c, { x: 320, y: SUELO, pose: "comeSentado", lleva: "bocadillo", gafas: false, cara: { boca: op > 0.5 ? "sonrisa" : "triste", llena: op > 0.5 && Math.sin(c.t * 5) > 0 } });
  s += mesaGrande(960, SUELO, 1100, "#a8744f", "#f4f0e6") + plato(700, SUELO - 262, 0.9) + plato(1220, SUELO - 262, 0.9) + S.op(plato(960, SUELO - 262, 0.9) + hamburguesa(1000, SUELO - 300, 0.7), op);
  return s;
}

definirEpisodio({ titulo: "¿Y si nacieras como el traidor del barrio?", planos: PLANOS });
