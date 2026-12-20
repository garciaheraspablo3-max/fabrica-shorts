/* Personajes vectoriales con esqueleto articulado.
 * Coordenadas locales: pies en (0,0), hacia arriba y negativa. Cada personaje: P.<nombre>({x, y, s, flip, pose, cara, t, ...}).
 * Las poses son ángulos (grados, 0 = colgando hacia abajo, + = hacia la derecha de la pantalla):
 *   brazoI/brazoD: [hombro, codo]   piernaI/piernaD: [cadera, rodilla]
 * Se pueden mezclar dos poses con mezclaPose(a, b, k). */
"use strict";
const TINTA = "#1b1622";      // color del contorno
const GROSOR = 6;             // grosor del contorno

const POSES = {
  quieto:     { brazoI: [-9, 6], brazoD: [9, -6], piernaI: [-4, 0], piernaD: [4, 0] },
  relajado:   { brazoI: [-6, 14], brazoD: [6, -14], piernaI: [-5, 2], piernaD: [6, -2], inclina: -2 },
  bolsillos:  { brazoI: [-16, 30], brazoD: [16, -30], piernaI: [-5, 0], piernaD: [5, 0], manos: false, cabezaRot: -4 },
  cruzados:   { brazoI: [-8, 102], brazoD: [10, -96], piernaI: [-6, 0], piernaD: [6, 0], cruzados: true },
  hombros:    { brazoI: [-52, -100], brazoD: [52, 100], piernaI: [-4, 0], piernaD: [4, 0], hombros: 10 },
  saluda:     { brazoI: [-9, 6], brazoD: [140, 25], piernaI: [-4, 0], piernaD: [4, 0] },
  senala:     { brazoI: [-9, 6], brazoD: [82, 6], piernaI: [-4, 0], piernaD: [4, 0] },
  manosArriba:{ brazoI: [-160, -10], brazoD: [160, 10], piernaI: [-8, 0], piernaD: [8, 0] },
  asustado:   { brazoI: [-45, -138], brazoD: [45, 138], piernaI: [-12, 6], piernaD: [12, -6], agacha: 14 },
  vuela:      { brazoI: [-150, 20], brazoD: [100, -20], piernaI: [-30, 70], piernaD: [20, 40], inclina: 18 },
  vuelaSuper: { brazoI: [-170, 0], brazoD: [170, 0], piernaI: [-8, 20], piernaD: [8, 30], inclina: 0 },
  cae:        { brazoI: [-130, -40], brazoD: [120, 50], piernaI: [-40, 30], piernaD: [50, -40], inclina: -20 },
  sentado:    { brazoI: [-10, 30], brazoD: [10, -30], piernaI: [80, -85], piernaD: [86, -88], agacha: 70 },
  agachado:   { brazoI: [-20, 80], brazoD: [20, -80], piernaI: [-50, 120], piernaD: [50, -120], agacha: 95, inclina: 8 },
  abrazaAlbum:{ brazoI: [-12, 104], brazoD: [12, -104], piernaI: [-4, 0], piernaD: [4, 0], album: true },
  pensando:   { brazoI: [-8, 100], brazoD: [24, 150], piernaI: [-4, 0], piernaD: [4, 0] },
  carga:      { brazoI: [-16, 96], brazoD: [16, -96], piernaI: [-8, 0], piernaD: [8, 0], inclina: 4 },
  enfadado:   { brazoI: [-24, 20], brazoD: [24, -20], piernaI: [-9, 0], piernaD: [9, 0], puños: true },
  victoria:   { brazoI: [-12, 8], brazoD: [150, 30], piernaI: [-6, 0], piernaD: [6, 0], puños: true },
  aterriza:   { brazoI: [-80, -20], brazoD: [80, 20], piernaI: [-30, 60], piernaD: [30, -60], agacha: 60, inclina: 10 },
};

function mezclaPose(a, b, k) {
  a = typeof a === "string" ? POSES[a] : a;
  b = typeof b === "string" ? POSES[b] : b;
  const r = {};
  for (const clave of new Set([...Object.keys(a), ...Object.keys(b)])) {
    const va = a[clave], vb = b[clave];
    if (Array.isArray(va) || Array.isArray(vb)) {
      const xa = va || [0, 0], xb = vb || [0, 0];
      r[clave] = [U.lerp(xa[0], xb[0], k), U.lerp(xa[1], xb[1], k)];
    } else if (typeof va === "number" || typeof vb === "number") {
      r[clave] = U.lerp(va || 0, vb || 0, k);
    } else {
      r[clave] = k < 0.5 ? va : vb;
    }
  }
  return r;
}

// Ciclo de andar / correr (fase en segundos * velocidad)
function poseAndar(t, vel = 1, correr = false) {
  const f = t * (correr ? 9 : 6) * vel;
  const a = correr ? 38 : 24;
  const s = Math.sin(f);
  return {
    brazoI: [-6 - s * a * 0.8, correr ? -70 : -10], brazoD: [6 + s * a * 0.8, correr ? 70 : 10],
    piernaI: [s * a, Math.max(0, -Math.cos(f)) * (correr ? 70 : 30) * -1 + 0],
    piernaD: [-s * a, Math.max(0, Math.cos(f)) * (correr ? 70 : 30) * -1],
    bote: Math.abs(Math.cos(f)) * (correr ? 14 : 6), inclina: correr ? 12 : 2,
  };
}

function parpadeo(t, semilla = 0) {
  const periodo = 3.1 + U.azar(semilla) * 1.6;
  const k = (t + semilla * 0.77) % periodo;
  return k < 0.13 ? 1 - Math.abs(k - 0.065) / 0.065 : 0;
}

// ----------------------------------------------------------------------------------- piezas comunes
function punto(o, ang, largo) { const r = U.rad(ang); return [o[0] + Math.sin(r) * largo, o[1] + Math.cos(r) * largo]; }

function extremidad(pts, color, ancho, rayas = null) {
  const d = `M${U.f(pts[0][0])},${U.f(pts[0][1])} Q${U.f(pts[1][0])},${U.f(pts[1][1])} ${U.f(pts[2][0])},${U.f(pts[2][1])}`;
  // la curva Q pasa cerca del codo: se usa una polilínea redondeada para que el codo quede en su sitio
  const d2 = `M${U.f(pts[0][0])},${U.f(pts[0][1])} L${U.f(pts[1][0])},${U.f(pts[1][1])} L${U.f(pts[2][0])},${U.f(pts[2][1])}`;
  let s = S.trazo(d2, color, ancho, TINTA, GROSOR);
  if (rayas) s += `<path d="${d2}" fill="none" stroke="${rayas.color}" stroke-width="${ancho}" stroke-dasharray="${rayas.patron || "11 11"}" stroke-dashoffset="${rayas.desfase || 0}" stroke-linejoin="round"/>`;
  void d;
  return s;
}

function mano(p, color, r = 15, puño = false) {
  let s = S.circ(p[0], p[1], r, color, TINTA, GROSOR);
  if (!puño) s += S.elip(p[0] + r * 0.55, p[1] - r * 0.55, r * 0.42, r * 0.36, color, TINTA, GROSOR * 0.7);
  else s += S.path(`M${U.f(p[0] - r * 0.5)},${U.f(p[1] - r * 0.1)} q${r * 0.5},${-r * 0.25} ${r},0`, "none", TINTA, 3);
  return s;
}

function zapato(p, color, suela, dir = 1, escala = 1) {
  const x = p[0], y = p[1];
  const L = 30 * escala, A = 19 * escala;
  const d = `M${U.f(x - L * 0.55 * dir)},${U.f(y + A * 0.55)} C${U.f(x - L * 0.6 * dir)},${U.f(y - A * 0.6)} ${U.f(x + L * 0.2 * dir)},${U.f(y - A * 0.7)} ${U.f(x + L * 0.55 * dir)},${U.f(y - A * 0.05)}` +
    ` C${U.f(x + L * 1.05 * dir)},${U.f(y + A * 0.05)} ${U.f(x + L * 1.05 * dir)},${U.f(y + A * 0.6)} ${U.f(x + L * 0.7 * dir)},${U.f(y + A * 0.62)} Z`;
  let s = S.path(d, color, TINTA, GROSOR);
  s += S.path(`M${U.f(x - L * 0.55 * dir)},${U.f(y + A * 0.4)} L${U.f(x + L * 0.85 * dir)},${U.f(y + A * 0.4)}`, "none", suela, 6 * escala);
  return s;
}

// ----------------------------------------------------------------------------------- esqueleto
/* o: {x,y,s,flip,t,pose,prop,traje,cabeza(o, ctx)->svg, delante(o, geo)->svg, detras(o, geo)->svg}
 * prop: proporciones; traje: colores. */
function figura(o) {
  const P = o.prop;
  let pose = typeof o.pose === "string" ? (POSES[o.pose] || POSES.quieto) : (o.pose || POSES.quieto);
  if (o.andar) pose = Object.assign({}, pose, poseAndar(o.t, o.andar.vel || 1, o.andar.correr));
  const t = o.t || 0;
  const resp = Math.sin(t * 2.2 + (o.semilla || 0)) * 2.2 * (o.respira === false ? 0 : 1);
  const agacha = pose.agacha || 0;
  const bote = pose.bote || 0;
  const cadY = -P.cadera + agacha - bote;
  const caderas = [[-P.caderaAncho, cadY], [P.caderaAncho, cadY]];
  // piernas
  const piernas = [pose.piernaI || [0, 0], pose.piernaD || [0, 0]].map((ang, k) => {
    const c0 = caderas[k];
    const rod = punto(c0, ang[0], P.muslo);
    const tob = punto(rod, ang[0] + ang[1], P.pierna);
    return [c0, rod, tob];
  });
  // tronco (gira con 'inclina' alrededor de la cadera)
  const incl = (pose.inclina || 0) + (o.inclina || 0);
  const cuelloY = cadY - P.torso + resp * 0.5;
  const hombroY = cuelloY + 16 - (pose.hombros || 0);
  const hombros = [[-P.hombroAncho, hombroY], [P.hombroAncho, hombroY]];
  const brazos = [pose.brazoI || [0, 0], pose.brazoD || [0, 0]].map((ang, k) => {
    const h0 = hombros[k];
    const codo = punto(h0, ang[0], P.brazo);
    const mano_ = punto(codo, ang[0] + ang[1], P.antebrazo);
    return [h0, codo, mano_];
  });
  const geo = { caderas, piernas, hombros, brazos, cuello: [0, cuelloY], cadY, pose, incl, P };
  const tr = o.traje;
  let piernasSvg = "";
  piernas.forEach(pts => {
    piernasSvg += o.dibPierna ? o.dibPierna(pts, o, geo) : extremidad(pts, tr.pantalon, P.grosorPierna);
    piernasSvg += zapato(pts[2], tr.zapato, tr.suela || "#f0eef4", 1, P.zapato || 1);
  });
  const dibBrazo = (k) => {
    const pts = brazos[k];
    let s = o.dibBrazo ? o.dibBrazo(pts, o, geo, k) : extremidad(pts, tr.manga, P.grosorBrazo, tr.rayasManga);
    if (tr.manguita) { // manga corta: tramo ancho del color de la camiseta en el brazo
      const a = pts[0], b = pts[1], L = tr.largoManguita || 0.5;
      const f = [a[0] + (b[0] - a[0]) * L, a[1] + (b[1] - a[1]) * L];
      const ang = Math.atan2(b[1] - a[1], b[0] - a[0]), n = [-Math.sin(ang), Math.cos(ang)];
      const r0 = P.grosorBrazo * 0.5 + 9, r1 = P.grosorBrazo * 0.5 + 7;
      const ini = [a[0] - (b[0] - a[0]) * 0.12, a[1] - (b[1] - a[1]) * 0.12];
      const d = `M${U.f(ini[0] + n[0] * r0)},${U.f(ini[1] + n[1] * r0)} L${U.f(f[0] + n[0] * r1)},${U.f(f[1] + n[1] * r1)} Q${U.f(f[0] + Math.cos(ang) * 6)},${U.f(f[1] + Math.sin(ang) * 6)} ${U.f(f[0] - n[0] * r1)},${U.f(f[1] - n[1] * r1)} L${U.f(ini[0] - n[0] * r0)},${U.f(ini[1] - n[1] * r0)} A${r0},${r0} 0 0 1 ${U.f(ini[0] + n[0] * r0)},${U.f(ini[1] + n[1] * r0)} Z`;
      s += S.path(d, tr.manguita, TINTA, GROSOR);
    }
    if (pose.manos !== false) s += mano(pts[2], tr.piel, P.mano || 15, pose.puños);
    return s;
  };
  let arriba = "";
  arriba += o.detras ? o.detras(o, geo) : "";
  // un brazo va delante del torso si la mano cae sobre el pecho/tripa; si no, detrás (el hombro queda tapado)
  const delante = k => {
    if (pose.cruzados || pose.album) return true;
    if (pose.delante && pose.delante.includes(k)) return true;
    const m = brazos[k][2], codo = brazos[k][1];
    const dentro = p => Math.abs(p[0]) < P.hombroAncho * 0.95 && p[1] > geo.cuello[1] - 10 && p[1] < cadY + 30;
    return dentro(m) || dentro(codo);
  };
  const dD0 = delante(0), dD1 = delante(1);
  if (!dD0) arriba += dibBrazo(0);
  if (!dD1) arriba += dibBrazo(1);
  arriba += o.torso(o, geo);
  if (pose.cruzados) {
    // brazos cruzados: antebrazos horizontales sobre el pecho
    arriba += dibBrazo(0) + dibBrazo(1);
  } else if (pose.album) {
    arriba += dibBrazo(0);
  } else if (dD0) arriba += dibBrazo(0);
  if (!o.sinCuello) arriba += S.rect(-16 * P.cabeza, geo.cuello[1] - 30 * P.cabeza, 32 * P.cabeza, 36 * P.cabeza, tr.piel, 8, TINTA, GROSOR) +
    S.rect(-10 * P.cabeza, geo.cuello[1] - 6, 20 * P.cabeza, 8, tr.pielSombra || "#d9b5a5", 3);
  const cab = o.cabeza(o, geo);
  const rotCab = (pose.cabezaRot || 0) + (o.cabezaRot || 0) + Math.sin(t * 1.3 + (o.semilla || 0)) * 1.2;
  arriba += S.g(cab, `translate(${U.f(geo.cuello[0])},${U.f(geo.cuello[1])}) rotate(${U.f(rotCab)}) scale(${P.cabeza})`, `class="cabeza"`);
  arriba += o.cuello ? o.cuello(o, geo) : "";
  if (pose.album && o.objeto) arriba += o.objeto(o, geo);
  if (!pose.cruzados && dD1) arriba += dibBrazo(1);
  if (pose.album) arriba += "";
  else if (o.objeto) arriba += o.objeto(o, geo);
  arriba += o.delante ? o.delante(o, geo) : "";
  const cuerpo = piernasSvg + S.g(arriba, incl ? `rotate(${U.f(incl)} 0 ${U.f(cadY)})` : "");
  const sombra = o.sombra === false ? "" : S.elip(0, 4, 70 * (P.sombra || 1), 13, "#000", "none", 0, `opacity="0.22"`);
  const sx = (o.flip ? -1 : 1) * (o.s || 1);
  const rot = o.rot || 0;
  return S.g(sombra + cuerpo, `translate(${U.f(o.x || 0)},${U.f(o.y || 0)}) rotate(${U.f(rot)}) scale(${U.f(sx)},${U.f(o.s || 1)})`, `data-pj="${o.id || ""}"`);
}

// ----------------------------------------------------------------------------------- caras
const BOCAS = {
  plana: (x, y, w = 22) => S.path(`M${x - w / 2},${y} q${w / 2},2 ${w},-1`, "none", TINTA, 5),
  mueca: (x, y, w = 24) => S.path(`M${x - w / 2},${y + 3} q${w / 2},-6 ${w},2`, "none", TINTA, 5),
  triste: (x, y, w = 24) => S.path(`M${x - w / 2},${y + 5} q${w / 2},-12 ${w},0`, "none", TINTA, 5),
  sonrisaLeve: (x, y, w = 24) => S.path(`M${x - w / 2},${y - 2} q${w / 2},9 ${w},-1`, "none", TINTA, 5),
  sonrisa: (x, y, w = 34) => S.path(`M${x - w / 2},${y - 5} q${w / 2},26 ${w},0 z`, "#7a2235", TINTA, 5) +
    S.path(`M${x - w * 0.3},${y + 6} q${w * 0.3},6 ${w * 0.6},0`, "none", "#e06b7d", 5),
  abierta: (x, y, w = 26) => S.elip(x, y + 4, w / 2, w * 0.45, "#7a2235", TINTA, 5),
  grito: (x, y, w = 34) => S.path(`M${x - w / 2},${y - 4} q${w / 2},-8 ${w},0 q-2,${w} ${-w / 2},${w * 0.9} q${-w / 2 + 2},0 ${-w / 2},${-w * 0.9}z`, "#6b1d2d", TINTA, 5) +
    S.elip(x, y + w * 0.6, w * 0.25, w * 0.14, "#e06b7d"),
  o: (x, y, w = 16) => S.elip(x, y + 3, w / 2, w * 0.62, "#6b1d2d", TINTA, 4.5),
  dientes: (x, y, w = 34) => S.rect(x - w / 2, y - 6, w, 16, "#fff", 6, TINTA, 4.5) + S.linea(x - w / 2 + 3, y + 2, x + w / 2 - 3, y + 2, TINTA, 2.5),
  ondulada: (x, y, w = 28) => S.path(`M${x - w / 2},${y} q${w / 8},-5 ${w / 4},0 t${w / 4},0 t${w / 4},0 t${w / 4},0`, "none", TINTA, 4.5),
};
function boca(tipo, x, y, w) { return (BOCAS[tipo] || BOCAS.plana)(x, y, w); }

/* ojo genérico: centro (x,y), radios, apertura (0 cerrado..1), mirada [dx,dy] (-1..1), párpado superior (0..1) */
function ojo(x, y, rx, ry, o = {}) {
  const ab = U.clamp((o.apertura === undefined ? 1 : o.apertura) * (1 - (o.parpadeo || 0)));
  const piel = o.piel || "#f3dcd2";
  const mir = o.mirada || [0, 0];
  if (ab < 0.08) return S.path(`M${x - rx},${y} q${rx},${ry * 0.5} ${rx * 2},0`, "none", TINTA, 5);
  const pr = o.pupila || rx * 0.55;
  let s = S.elip(x, y, rx, ry, "#fff", TINTA, 5);
  const px = x + mir[0] * rx * 0.35, py = y + mir[1] * ry * 0.3 + ry * 0.05;
  s += S.circ(px, py, pr, o.iris || "#2b2433");
  if (o.irisColor) s += S.circ(px, py, pr * 0.62, o.irisColor), s += S.circ(px, py, pr * 0.38, "#120e16");
  s += S.circ(px - pr * 0.35, py - pr * 0.4, pr * 0.32, "#fff");
  if (o.brillo2) s += S.circ(px + pr * 0.35, py + pr * 0.35, pr * 0.15, "#fff");
  // párpado superior (cubre la parte de arriba)
  const lid = (1 - ab) + (o.parpado || 0) * ab;
  if (lid > 0.02) {
    const ly = y - ry + lid * ry * 2;
    s += S.path(`M${x - rx - 5},${y - ry - 8} L${x + rx + 5},${y - ry - 8} L${x + rx + 5},${ly + (o.inclinaParpado || 0)} Q${x},${ly + 6} ${x - rx - 5},${ly - (o.inclinaParpado || 0)} Z`, piel, "none");
    s += S.path(`M${x - rx - 2},${ly - (o.inclinaParpado || 0) * 0.9} Q${x},${ly + 6} ${x + rx + 2},${ly + (o.inclinaParpado || 0) * 0.9}`, "none", TINTA, 5.5);
  }
  return s;
}
function ceja(x, y, w, ang, grosor = 8, color = TINTA) {
  // ang: + = enfadado (baja hacia el centro de la cara si x<0)
  const dy = Math.sin(U.rad(ang)) * w / 2;
  return S.path(`M${U.f(x - w / 2)},${U.f(y - dy)} Q${x},${U.f(y - 4)} ${U.f(x + w / 2)},${U.f(y + dy)}`, "none", color, grosor);
}

// ----------------------------------------------------------------------------------- EDGAR
const C_EDGAR = {
  piel: "#f2dcd4", pielSombra: "#dcbcb3", pelo: "#1d1a27", peloBrillo: "#4a4462",
  camiseta: "#3a3846", camisetaSombra: "#2c2a36", rayaA: "#16141c", rayaB: "#6f6a80",
  pantalon: "#262433", zapato: "#1c1a22", suela: "#ece8f2",
  bufanda: "#25222c", bufandaRaya: "#8d2b3f", ojeras: "#a6869f",
};
const PROP = {
  adolescente: { cadera: 165, muslo: 84, pierna: 82, torso: 150, hombroAncho: 50, caderaAncho: 24, brazo: 74, antebrazo: 70, grosorBrazo: 24, grosorPierna: 30, cabeza: 1.0, mano: 15 },
  doce:        { cadera: 135, muslo: 68, pierna: 68, torso: 122, hombroAncho: 42, caderaAncho: 21, brazo: 60, antebrazo: 57, grosorBrazo: 21, grosorPierna: 26, cabeza: 0.95, mano: 13, zapato: 0.9 },
  nino:        { cadera: 92, muslo: 46, pierna: 46, torso: 92, hombroAncho: 34, caderaAncho: 17, brazo: 44, antebrazo: 42, grosorBrazo: 18, grosorPierna: 22, cabeza: 0.88, mano: 11, zapato: 0.75, sombra: 0.7 },
  adulta:      { cadera: 170, muslo: 86, pierna: 84, torso: 152, hombroAncho: 46, caderaAncho: 26, brazo: 74, antebrazo: 70, grosorBrazo: 22, grosorPierna: 28, cabeza: 0.98, mano: 14 },
  robusto:     { cadera: 140, muslo: 70, pierna: 68, torso: 165, hombroAncho: 64, caderaAncho: 40, brazo: 72, antebrazo: 68, grosorBrazo: 30, grosorPierna: 38, cabeza: 1.0, mano: 17, sombra: 1.3 },
  hombre:      { cadera: 172, muslo: 88, pierna: 86, torso: 158, hombroAncho: 56, caderaAncho: 28, brazo: 78, antebrazo: 72, grosorBrazo: 27, grosorPierna: 32, cabeza: 0.98, mano: 16, sombra: 1.1 },
};

// Cabeza de Edgar bebé: cara grande y redonda, ojo grande y abierto, pelo corto y redondeado
// con un mechón, flequillo negro (mismo pelo y contorno que el Edgar mayor) tapando el ojo derecho.
function cabezaBebe(o) {
  const c = C_EDGAR;
  const cara = o.cara || {};
  const t = o.t || 0;
  const bl = parpadeo(t, o.semilla || 1);
  let s = "";
  // pelo de atrás: casquete redondo con dos mechones suaves a los lados
  s += S.path("M-98,-104 C-108,-176 -62,-222 0,-222 C64,-222 108,-178 100,-104 C96,-84 86,-76 74,-74 L-74,-74 C-88,-76 -96,-86 -98,-104 Z", c.pelo, TINTA, GROSOR);
  s += S.path("M-96,-150 C-114,-150 -118,-130 -104,-118 C-110,-132 -104,-142 -94,-140 Z", c.pelo, TINTA, 4);
  // oreja
  s += S.elip(-92, -92, 15, 20, c.piel, TINTA, GROSOR) + S.path("M-95,-100 q-6,8 0,16", "none", c.pielSombra, 4);
  // cara grande y redonda
  s += S.path("M-90,-104 C-90,-166 -50,-190 0,-190 C52,-190 92,-166 92,-104 C92,-46 52,-14 0,-14 C-52,-14 -90,-46 -90,-104 Z", c.piel, TINTA, GROSOR);
  // ojo grande y abierto (sin ojeras), ceja fina y suave
  const ex = -34, ey = -98;
  s += ojo(ex, ey, 25, 27, { apertura: cara.apertura !== undefined ? cara.apertura : 1, parpadeo: bl, mirada: cara.mirada || [0.2, 0.1],
    parpado: cara.parpado !== undefined ? Math.min(0.4, cara.parpado * 0.55) : 0, piel: c.piel, pupila: 15, iris: "#3b3046", brillo2: true, inclinaParpado: 2 });
  s += ceja(ex + 2, ey - 40, 34, (cara.ceja || 0) * 0.3 + 3, 5);
  // naricita, mofletes y boca pequeña
  s += S.path("M-4,-74 q6,5 0,9", "none", c.pielSombra, 4);
  s += S.elip(-54, -58, 15, 8, "#f3a3ae", "none", 0, `opacity="0.55"`);
  s += boca(cara.boca || "plana", -8, -46, 16);
  if (cara.lagrima) s += S.path(`M${ex + 4},${ey + 26} q-8,18 0,26 q8,-8 0,-26z`, "#8fd3ff", TINTA, 3);
  // flequillo negro tapando el ojo derecho (mismo color y contorno que el pelo)
  s += S.path("M-58,-170 C-30,-202 40,-206 80,-170 C100,-146 102,-110 94,-76 L80,-90 L72,-62 L58,-96 L44,-78 C40,-108 28,-132 4,-146 C-18,-158 -40,-162 -58,-170 Z", c.pelo, TINTA, GROSOR);
  s += S.path("M-30,-182 C0,-196 34,-192 60,-174", "none", c.peloBrillo, 6);
  s += S.path("M50,-140 C62,-124 68,-106 68,-90", "none", c.peloBrillo, 4);
  // mechón pequeño arriba
  s += S.path("M-10,-214 C-20,-238 6,-256 30,-242 C16,-240 8,-232 10,-214 Z", c.pelo, TINTA, 4);
  return s;
}

function cabezaEdgar(o) {
  const c = C_EDGAR;
  const cara = o.cara || {};
  const t = o.t || 0;
  const edad = o.edad || "adolescente";
  const nino = edad === "nino" || edad === "bebe";
  const bl = parpadeo(t, o.semilla || 1);
  let s = "";
  // pelo de atrás (puntas)
  s += S.path("M-84,-112 C-98,-150 -92,-186 -70,-204 L-78,-232 L-44,-216 L-30,-246 L-4,-222 L18,-248 L32,-218 L64,-232 L62,-206 C84,-194 96,-170 94,-150 C104,-128 98,-104 90,-92 L80,-60 L-80,-60 Z", c.pelo, TINTA, GROSOR);
  s += S.path("M-86,-150 L-108,-160 L-92,-130 L-112,-118 L-84,-104 Z", c.pelo, TINTA, GROSOR);
  // orejas (izquierda visible)
  s += S.elip(-80, -96, 13, 19, c.piel, TINTA, GROSOR) + S.path("M-83,-104 q-6,8 0,16", "none", c.pielSombra, 4);
  // cara
  const caraD = nino
    ? "M-78,-118 C-80,-176 -40,-196 0,-196 C44,-196 80,-176 80,-118 C82,-64 52,-26 0,-26 C-52,-26 -80,-64 -78,-118 Z"
    : "M-76,-122 C-78,-178 -40,-198 0,-198 C44,-198 78,-178 78,-122 L74,-74 C68,-40 38,-20 0,-20 C-38,-20 -70,-40 -74,-74 Z";
  s += S.path(caraD, c.piel, TINTA, GROSOR);
  // sombra bajo el flequillo y en el lado derecho
  s += S.path("M10,-150 C40,-140 66,-120 74,-84 C70,-50 50,-30 20,-24 C44,-60 46,-110 10,-150 Z", c.pielSombra, "none", 0, `opacity="0.85"`);
  // ojo visible (izquierda de la pantalla)
  const ap = cara.apertura !== undefined ? cara.apertura : 1;
  const parp = cara.parpado !== undefined ? cara.parpado : (nino ? 0.28 : 0.42);
  const ex = -30, ey = -104;
  // ojeras
  if (!cara.sinOjeras) {
    s += S.path(`M${ex - 20},${ey + 18} q20,${nino ? 9 : 12} 40,0`, "none", c.ojeras, 4, `opacity="0.9"`);
    if (!nino) s += S.path(`M${ex - 14},${ey + 27} q14,7 28,0`, "none", c.ojeras, 3, `opacity="0.6"`);
  }
  s += ojo(ex, ey, nino ? 20 : 19, nino ? 21 : 18, { apertura: ap, parpadeo: bl, mirada: cara.mirada || [0.2, 0.1], parpado: parp, piel: c.piel, pupila: nino ? 12 : 10.5, iris: "#3b3046", inclinaParpado: cara.cejaAng ? cara.cejaAng * 0.15 : 3 });
  // ceja
  s += ceja(ex + 2, ey - 32, 46, cara.ceja !== undefined ? cara.ceja : 14, 9);
  // nariz
  s += S.path("M-2,-86 q6,6 0,10", "none", c.pielSombra, 4);
  // boca
  s += boca(cara.boca || "plana", -6, -52, nino ? 20 : 24);
  if (cara.rubor) s += S.elip(-44, -70, 14, 7, "#f08a9a", "none", 0, `opacity="0.55"`);
  if (cara.sudor) s += S.path("M58,-150 q-10,16 0,22 q10,-6 0,-22z", "#8fd3ff", TINTA, 3);
  if (cara.lagrima) s += S.path(`M${ex + 4},${ey + 20} q-8,18 0,26 q8,-8 0,-26z`, "#8fd3ff", TINTA, 3);
  // flequillo
  if (edad === "bebe") {
    s += S.path("M-40,-190 C-20,-214 30,-214 46,-186 C30,-196 10,-194 4,-176 C-6,-190 -26,-192 -40,-190 Z", c.pelo, TINTA, GROSOR);
  } else if (nino) {
    s += S.path("M-74,-140 C-66,-200 30,-212 80,-160 C88,-136 84,-110 76,-92 L64,-104 L52,-82 L42,-112 L26,-96 C22,-122 8,-138 -14,-146 C-36,-152 -56,-148 -74,-140 Z", c.pelo, TINTA, GROSOR);
    s += S.path("M-30,-176 C0,-190 30,-186 54,-166", "none", c.peloBrillo, 6);
  } else {
    s += S.path("M-78,-146 C-74,-206 22,-226 82,-176 C100,-150 98,-104 88,-64 L74,-82 L66,-46 L50,-86 L32,-62 C26,-100 10,-128 -16,-142 C-38,-152 -60,-152 -78,-146 Z", c.pelo, TINTA, GROSOR);
    s += S.path("M-58,-168 C-26,-196 26,-198 64,-170", "none", c.peloBrillo, 7);
    s += S.path("M40,-150 C56,-128 62,-104 62,-84", "none", c.peloBrillo, 5);
    // mechón suelto a la izquierda
    s += S.path("M-78,-146 C-90,-130 -92,-118 -88,-106 C-80,-120 -74,-132 -70,-140 Z", c.pelo, TINTA, 4);
  }
  if (o.cascos) {
    s += S.path("M-92,-110 C-96,-210 96,-210 92,-110", "none", "#222", 12) + S.path("M-92,-110 C-96,-210 96,-210 92,-110", "none", "#444", 6);
    s += S.rect(-108, -132, 26, 48, "#c23b52", 10, TINTA, 5) + S.rect(82, -132, 26, 48, "#c23b52", 10, TINTA, 5);
  }
  return s;
}

// Bufanda alrededor del cuello (dos vueltas con rayas)
function vueltaBufanda(y0, ancho, alto, comba, color, raya) {
  const top = x => y0 + comba * (x / ancho) * (x / ancho) * 0.6;
  const bot = x => y0 + alto + comba * (1 - (x / ancho) * (x / ancho) * 0.4);
  const pts = [];
  for (let x = -ancho; x <= ancho; x += ancho / 8) pts.push([x, top(x)]);
  const ptsB = [];
  for (let x = ancho; x >= -ancho; x -= ancho / 8) ptsB.push([x, bot(x)]);
  const d = "M" + pts.map(p => `${U.f(p[0])},${U.f(p[1])}`).join(" L") + " L" + ptsB.map(p => `${U.f(p[0])},${U.f(p[1])}`).join(" L") + " Z";
  let s = S.path(d, color, TINTA, GROSOR);
  // rayas verticales
  const n = 6;
  for (let k = 0; k < n; k++) {
    const x0 = -ancho + (2 * ancho) * (k + 0.3) / n, x1 = x0 + (2 * ancho) / n * 0.42;
    s += S.path(`M${U.f(x0)},${U.f(top(x0) + 3)} L${U.f(x1)},${U.f(top(x1) + 3)} L${U.f(x1)},${U.f(bot(x1) - 3)} L${U.f(x0)},${U.f(bot(x0) - 3)} Z`, raya, "none");
  }
  s += S.path(d, "none", TINTA, GROSOR);
  return s;
}

/* Cola viva de la bufanda. Devuelve SVG en coordenadas locales del personaje.
 * modo: cuelga | ola | alerta | saluda | golpe | objetivo | abrazo | latigo | puño
 * obj: punto objetivo en coords locales (para objetivo / abrazo) */
function colaBufanda(ancla, modo, t, obj, largo = 240, k = 1) {
  const A = ancla;
  let T, d1, d2, amp = 10, frec = 1.2, vel = 2.2;
  const sw = Math.sin(t * 1.4);
  switch (modo) {
    case "ola": T = [A[0] + largo * 0.72, A[1] - largo * 0.22 + Math.sin(t * 2) * 30]; d1 = [0.8, 0.5]; d2 = [1, -0.2]; amp = 22; vel = 4; break;
    case "alerta": T = [A[0] + 70 + Math.sin(t * 2.5) * 10, A[1] - largo * 0.75]; d1 = [1, 0.4]; d2 = [-0.2, -1]; amp = 9; vel = 3; break;
    case "saluda": T = [A[0] + 60 + Math.sin(t * 9) * 55, A[1] - largo * 0.7]; d1 = [1, 0.2]; d2 = [0, -1]; amp = 14; vel = 6; break;
    case "golpe": {
      const ph = (t * 2.2) % 1;
      const baja = ph < 0.25 ? E.in(ph / 0.25) : 1 - E.out((ph - 0.25) / 0.75);
      T = [U.lerp(-10, -20, baja), U.lerp(A[1] - 330, A[1] - 205, baja)]; d1 = [1, -0.6]; d2 = [-0.3, 1]; amp = 6; vel = 3; break;
    }
    case "objetivo": case "abrazo": case "latigo": T = obj || [A[0] + largo, A[1]]; d1 = [1, -0.2]; d2 = [0.3, modo === "abrazo" ? 1 : 0.4]; amp = modo === "latigo" ? 4 : 10; vel = 3; break;
    case "puño": T = [A[0] + 80, A[1] - largo * 0.55]; d1 = [1, 0]; d2 = [0, -1]; amp = 4; break;
    case "recto": T = obj || [A[0] + largo, A[1]]; d1 = [1, 0]; d2 = [1, 0]; amp = 2; break;
    default: T = [A[0] + 28 + sw * 8, A[1] + largo * 0.92]; d1 = [0.4, 1]; d2 = [0.1, 1]; amp = 7; vel = 1.6; frec = 0.8;
  }
  // mezcla con 'cuelga' según k (para transiciones)
  if (k < 1) {
    const Tc = [A[0] + 28 + sw * 8, A[1] + largo * 0.92];
    T = U.mix(Tc, T, k);
  }
  const dist = Math.hypot(T[0] - A[0], T[1] - A[1]);
  const C1 = [A[0] + d1[0] * dist * 0.45, A[1] + d1[1] * dist * 0.45];
  const C2 = [T[0] - d2[0] * dist * 0.35, T[1] - d2[1] * dist * 0.35];
  const N = 16, pts = [];
  for (let i = 0; i <= N; i++) {
    const u = i / N, v = 1 - u;
    const x = v * v * v * A[0] + 3 * v * v * u * C1[0] + 3 * v * u * u * C2[0] + u * u * u * T[0];
    const y = v * v * v * A[1] + 3 * v * v * u * C1[1] + 3 * v * u * u * C2[1] + u * u * u * T[1];
    // derivada para la normal
    const dx = 3 * v * v * (C1[0] - A[0]) + 6 * v * u * (C2[0] - C1[0]) + 3 * u * u * (T[0] - C2[0]);
    const dy = 3 * v * v * (C1[1] - A[1]) + 6 * v * u * (C2[1] - C1[1]) + 3 * u * u * (T[1] - C2[1]);
    const L = Math.hypot(dx, dy) || 1;
    const ola = Math.sin((u * frec - t * vel * 0.5) * Math.PI * 2) * amp * u;
    pts.push([x - dy / L * ola, y + dx / L * ola]);
  }
  const d = S.suave(pts);
  let s = S.trazo(d, C_EDGAR.bufanda, 34, TINTA, GROSOR);
  s += `<path d="${d}" fill="none" stroke="${C_EDGAR.bufandaRaya}" stroke-width="34" stroke-dasharray="15 21" stroke-dashoffset="-6"/>`;
  // flecos al final
  const fin = pts[N], pre = pts[N - 1];
  const ang = Math.atan2(fin[1] - pre[1], fin[0] - pre[0]);
  for (let j = -1; j <= 1; j++) {
    const a2 = ang + j * 0.35;
    s += S.linea(fin[0] + Math.cos(ang + Math.PI / 2) * j * 10, fin[1] + Math.sin(ang + Math.PI / 2) * j * 10,
      fin[0] + Math.cos(a2) * 26 + Math.cos(ang + Math.PI / 2) * j * 12, fin[1] + Math.sin(a2) * 26 + Math.sin(ang + Math.PI / 2) * j * 12, TINTA, 9) +
      S.linea(fin[0] + Math.cos(ang + Math.PI / 2) * j * 10, fin[1] + Math.sin(ang + Math.PI / 2) * j * 10,
        fin[0] + Math.cos(a2) * 24 + Math.cos(ang + Math.PI / 2) * j * 12, fin[1] + Math.sin(a2) * 24 + Math.sin(ang + Math.PI / 2) * j * 12, C_EDGAR.bufanda, 4);
  }
  if (modo === "puño") s += S.circ(T[0], T[1], 24, C_EDGAR.bufanda, TINTA, GROSOR) + S.path(`M${T[0] - 12},${T[1] - 4} h24 M${T[0] - 12},${T[1] + 6} h24`, "none", C_EDGAR.bufandaRaya, 5);
  return s;
}

/* EDGAR — o: {x,y,s,flip,t,pose,cara,edad:'bebe'|'nino'|'doce'|'adolescente', bufanda:true|false,
 *   cola:{modo, obj:[x,y] (mundo), largo, k, delante}, placa:true, cascos, andar} */
const P = {
  edgar(o) {
    o = Object.assign({ t: 0, edad: "adolescente", bufanda: true, semilla: 1, id: "edgar" }, o);
    if (o.edad === "bebe") return P.bebeEdgar(o);
    const c = C_EDGAR;
    const edad = o.edad;
    const prop = PROP[edad] || PROP.adolescente;
    const conBufanda = o.bufanda && edad === "adolescente";
    const cola = o.cola || { modo: "cuelga" };
    const aLocal = pt => { // mundo -> local
      if (!pt) return null;
      const sx = (o.flip ? -1 : 1) * (o.s || 1);
      return [(pt[0] - (o.x || 0)) / sx, (pt[1] - (o.y || 0)) / (o.s || 1)];
    };
    const anclaCola = geo => [geo.cuello[0] + 48, geo.cuello[1] + 8];
    return figura(Object.assign({}, o, {
      prop,
      traje: { piel: c.piel, manga: c.rayaA, rayasManga: { color: c.rayaB, patron: "10 10" }, manguita: c.camiseta, largoManguita: 0.45, pantalon: c.pantalon, zapato: c.zapato, suela: c.suela, pielSombra: c.pielSombra },
      detras(o2, geo) {
        return conBufanda && !cola.delante ? colaBufanda(anclaCola(geo), cola.modo, o.t, aLocal(cola.obj), cola.largo || 250, cola.k === undefined ? 1 : cola.k) : "";
      },
      torso(o2, geo) {
        const [h0, h1] = geo.hombros, cy = geo.cuello[1], hy = geo.cadY;
        const sw = prop.hombroAncho + 8, hw = prop.caderaAncho + 12;
        let s = S.path(`M${-sw},${U.f(h0[1] + 6)} Q${-sw},${U.f(cy + 4)} ${-sw + 22},${U.f(cy + 2)} L${sw - 22},${U.f(cy + 2)} Q${sw},${U.f(cy + 4)} ${sw},${U.f(h0[1] + 6)} L${hw + 4},${U.f(hy + 8)} L${-hw - 4},${U.f(hy + 8)} Z`, c.camiseta, TINTA, GROSOR);
        s += S.path(`M${sw - 18},${U.f(h0[1] + 10)} L${hw},${U.f(hy + 4)} L${hw - 22},${U.f(hy + 4)} Z`, c.camisetaSombra, "none");
        // mangas cortas de la camiseta
        // (mangas: se dibujan con el brazo)
        // cinturón con tachuelas
        s += S.rect(-hw - 4, hy - 4, (hw + 4) * 2, 14, "#17151c", 3, TINTA, 3);
        for (let x = -hw + 6; x < hw; x += 16) s += S.circ(x, hy + 3, 2.6, "#b9b4c6");
        // corazón roto pequeño estampado
        if (edad !== "nino") {
          const px = -8, py = (cy + hy) / 2 - 6;
          s += S.path(`M${px},${py + 14} l-14,-14 a8,8 0 0 1 14,-8 a8,8 0 0 1 14,8 z`, "#7d2234", "none", 0, `opacity="0.9"`);
          s += S.path(`M${px},${py - 6} l-4,8 l5,4 l-3,8`, "none", c.camiseta, 3);
        }
        if (o.placa) {
          s += S.rect(14, h0[1] + 20, 34, 16, "#e8e2d0", 3, TINTA, 3) + S.texto(31, h0[1] + 32, "EDGAR", 9, "#222", { peso: 700 });
        }
        return s;
      },
      cuello(o2, geo) {
        if (!conBufanda) return "";
        const [cx, cy] = geo.cuello;
        const e = prop.cabeza;
        return S.g(vueltaBufanda(-38, 66, 30, 10, c.bufanda, c.bufandaRaya) + vueltaBufanda(-12, 60, 26, 8, c.bufanda, c.bufandaRaya) +
          S.path("M40,-8 q16,4 18,24 q-14,4 -24,-6z", c.bufanda, TINTA, GROSOR),
          `translate(${U.f(cx)},${U.f(cy)}) scale(${e})`);
      },
      delante(o2, geo) {
        return conBufanda && cola.delante ? colaBufanda(anclaCola(geo), cola.modo, o.t, aLocal(cola.obj), cola.largo || 250, cola.k === undefined ? 1 : cola.k) : "";
      },
      cabeza: (o2) => cabezaEdgar(o2),
    }));
  },

  // Bebé Edgar envuelto en una manta (de pie = sentado en la cuna o en brazos)
  bebeEdgar(o) {
    const t = o.t || 0;
    let s = "";
    // manta
    s += S.path("M-70,0 C-86,-60 -80,-118 -50,-140 L50,-140 C80,-118 86,-60 70,0 Z", "#5d5873", TINTA, GROSOR);
    s += S.path("M-50,-140 C-20,-110 20,-110 50,-140 C40,-124 20,-112 0,-110 C-20,-112 -40,-124 -50,-140 Z", "#46425a", TINTA, 4);
    s += S.path("M-60,-40 q60,22 120,0", "none", "#46425a", 6);
    const cab = cabezaBebe(o);
    s += S.g(cab, `translate(0,${-114 + Math.sin(t * 2) * 1.5}) scale(0.8)`, `class="cabeza"`);
    const sx = (o.flip ? -1 : 1) * (o.s || 1);
    return S.g(s, `translate(${U.f(o.x || 0)},${U.f(o.y || 0)}) rotate(${U.f(o.rot || 0)}) scale(${U.f(sx)},${U.f(o.s || 1)})`, `data-pj="${o.id === "edgar" || !o.id ? "bebe" : o.id}"`);
  },

  // ------------------------------------------------------------------------------- COLETTE
  colette(o) {
    o = Object.assign({ t: 0, semilla: 2, id: "colette" }, o);
    const c = { piel: "#f6d8c6", pielSombra: "#e4b9a3", pelo: "#5b3426", peloBrillo: "#8a5641", polo: "#d9433b", poloSombra: "#b8332d", falda: "#2f3d6b", calcetin: "#fafafa", zapato: "#d9433b" };
    const prop = Object.assign({}, PROP.adulta, { cabeza: 0.98 });
    const cara = o.cara || {};
    return figura(Object.assign({}, o, {
      prop,
      traje: { piel: c.piel, manga: c.piel, manguita: c.polo, largoManguita: 0.42, pantalon: c.piel, zapato: c.zapato, suela: "#fff", pielSombra: c.pielSombra },
      dibPierna(pts) { return extremidad(pts, c.piel, prop.grosorPierna - 4) + extremidad([U.mix(pts[1], pts[2], 0.45), U.mix(pts[1], pts[2], 0.75), pts[2]], c.calcetin, prop.grosorPierna - 2); },
      dibBrazo(pts) { return extremidad(pts, c.piel, prop.grosorBrazo - 2); },
      torso(o2, geo) {
        const [h0, h1] = geo.hombros, cy = geo.cuello[1], hy = geo.cadY;
        const sw = prop.hombroAncho + 6, hw = prop.caderaAncho + 6;
        let s = "";
        // falda
        s += S.path(`M${-hw - 2},${U.f(hy - 18)} L${hw + 2},${U.f(hy - 18)} L${hw + 30},${U.f(hy + 46)} L${-hw - 30},${U.f(hy + 46)} Z`, c.falda, TINTA, GROSOR);
        s += S.path(`M-8,${U.f(hy - 14)} L-14,${U.f(hy + 42)} M18,${U.f(hy - 14)} L26,${U.f(hy + 42)}`, "none", "#24305a", 4);
        // polo
        s += S.path(`M${-sw},${U.f(h0[1] + 6)} Q${-sw},${U.f(cy + 4)} ${-sw + 20},${U.f(cy + 2)} L${sw - 20},${U.f(cy + 2)} Q${sw},${U.f(cy + 4)} ${sw},${U.f(h0[1] + 6)} L${hw + 6},${U.f(hy - 8)} L${-hw - 6},${U.f(hy - 8)} Z`, c.polo, TINTA, GROSOR);
        s += S.path(`M${sw - 16},${U.f(h0[1] + 10)} L${hw + 2},${U.f(hy - 12)} L${hw - 18},${U.f(hy - 12)} Z`, c.poloSombra, "none");
        // cuello blanco
        s += S.path(`M-22,${U.f(cy + 2)} L0,${U.f(cy + 26)} L22,${U.f(cy + 2)} L10,${U.f(cy + 2)} L0,${U.f(cy + 12)} L-10,${U.f(cy + 2)} Z`, "#fff", TINTA, 4);
        // mangas
        // (mangas: se dibujan con el brazo)
        // estrella de Starr Park y placa
        s += estrella(-20, cy + 50, 13, "#ffd23f", TINTA, 3.5);
        s += S.rect(8, cy + 40, 38, 18, "#fff", 3, TINTA, 3) + S.texto(27, cy + 53, "COLETTE", 8, "#c23", { peso: 700 });
        return s;
      },
      objeto(o2, geo) {
        if (!o.album && !geo.pose.album) return "";
        const [, , m0] = geo.brazos[0];
        const x = (geo.brazos[0][2][0] + geo.brazos[1][2][0]) / 2, y = (geo.brazos[0][2][1] + geo.brazos[1][2][1]) / 2;
        void m0;
        return album(x, y - 4, 0.9, -6) + mano(geo.brazos[0][2], c.piel, 14) + mano(geo.brazos[1][2], c.piel, 14);
      },
      cabeza() {
        const t = o.t;
        const bl = parpadeo(t, o.semilla);
        let s = "";
        // pelo de atrás (media melena)
        s += S.path("M-92,-120 C-100,-190 -50,-222 0,-222 C52,-222 100,-190 94,-120 C96,-80 104,-50 96,-30 C80,-22 66,-30 60,-40 L-60,-40 C-66,-30 -82,-22 -98,-30 C-104,-52 -96,-80 -92,-120 Z", c.pelo, TINTA, GROSOR);
        // cara
        s += S.path("M-74,-120 C-76,-176 -38,-196 0,-196 C40,-196 76,-176 76,-120 C78,-62 46,-26 0,-26 C-46,-26 -78,-62 -74,-120 Z", c.piel, TINTA, GROSOR);
        s += S.path("M30,-150 C60,-130 72,-100 66,-74 C58,-50 44,-36 26,-30 C50,-70 52,-110 30,-150 Z", c.pielSombra, "none", 0, `opacity="0.6"`);
        // ojos grandes y brillantes
        const mir = cara.mirada || [0.15, 0];
        const ap = cara.apertura !== undefined ? cara.apertura : 1;
        s += ojo(-32, -100, 19, 23, { apertura: ap, parpadeo: bl, mirada: mir, piel: c.piel, pupila: 14, iris: "#3a2418", irisColor: "#7a4a2c", brillo2: true, parpado: cara.parpado || 0 });
        s += ojo(30, -100, 19, 23, { apertura: ap, parpadeo: bl, mirada: mir, piel: c.piel, pupila: 14, iris: "#3a2418", irisColor: "#7a4a2c", brillo2: true, parpado: cara.parpado || 0 });
        // pestañas
        s += S.path("M-50,-112 l-10,-6 M-48,-120 l-8,-9", "none", TINTA, 4) + S.path("M48,-112 l10,-6 M46,-120 l8,-9", "none", TINTA, 4);
        const ca = cara.ceja !== undefined ? cara.ceja : -12;
        s += ceja(-32, -134, 34, ca, 6, "#3d2219") + ceja(30, -134, 34, -ca, 6, "#3d2219");
        // pecas y coloretes
        s += S.elip(-50, -72, 13, 7, "#f2869a", "none", 0, `opacity="0.6"`) + S.elip(50, -72, 13, 7, "#f2869a", "none", 0, `opacity="0.6"`);
        for (const [px, py] of [[-58, -80], [-50, -84], [-44, -78], [44, -78], [52, -84], [58, -79]]) s += S.circ(px, py, 2, "#c98a6e");
        s += S.path("M-2,-82 q5,5 0,9", "none", c.pielSombra, 4);
        s += boca(cara.boca || "sonrisa", 0, -58, 38);
        // flequillo recto
        s += S.path("M-80,-130 C-80,-196 80,-200 82,-130 L66,-128 L60,-142 L48,-126 L40,-144 L28,-126 L18,-144 L6,-126 L-6,-144 L-18,-126 L-28,-144 L-40,-126 L-52,-142 L-62,-126 Z", c.pelo, TINTA, GROSOR);
        s += S.path("M-50,-176 C-20,-194 20,-194 50,-176", "none", c.peloBrillo, 6);
        // pinza de cactus con flor
        s += S.g(S.path("M-8,12 L-8,-18 C-8,-30 8,-30 8,-18 L8,12 Z", "#5cb85c", TINTA, 4) + S.path("M-8,-2 L-18,-2 L-18,-12", "none", TINTA, 4) +
          S.path("M-8,-2 L-17,-2 L-17,-11", "none", "#5cb85c", 3) + S.circ(0, -30, 7, "#ff7eb6", TINTA, 3) + S.circ(0, -30, 2.5, "#ffd23f"),
          "translate(-56,-176) rotate(-18)");
        return s;
      },
    }));
  },

  // ------------------------------------------------------------------------------- GRIFF
  griff(o) {
    o = Object.assign({ t: 0, semilla: 3, id: "griff" }, o);
    const c = { piel: "#eec3a3", pielSombra: "#d7a385", pelo: "#c9c8d2", camisa: "#f2f0ea", chaleco: "#2f6e4a", chalecoSombra: "#245839", pantalon: "#5a4535", zapato: "#3d2a1f", visera: "#46a96a" };
    const prop = PROP.robusto;
    const cara = o.cara || {};
    return figura(Object.assign({}, o, {
      prop,
      traje: { piel: c.piel, manga: c.camisa, manguita: c.camisa, largoManguita: 0.3, pantalon: c.pantalon, zapato: c.zapato, suela: "#241812", pielSombra: c.pielSombra },
      torso(o2, geo) {
        const cy = geo.cuello[1], hy = geo.cadY;
        const [h0, h1] = geo.hombros;
        let s = "";
        // barriga (camisa)
        s += S.path(`M-66,${U.f(h0[1] + 4)} Q-66,${U.f(cy)} -40,${U.f(cy)} L40,${U.f(cy)} Q66,${U.f(cy)} 66,${U.f(h0[1] + 4)} C92,${U.f(hy - 80)} 96,${U.f(hy - 10)} 54,${U.f(hy + 10)} L-54,${U.f(hy + 10)} C-96,${U.f(hy - 10)} -92,${U.f(hy - 80)} -66,${U.f(h0[1] + 4)} Z`, c.camisa, TINTA, GROSOR);
        // chaleco (dos paneles)
        s += S.path(`M-64,${U.f(h0[1] + 8)} C-90,${U.f(hy - 70)} -92,${U.f(hy - 14)} -52,${U.f(hy + 8)} L-14,${U.f(hy + 14)} L-14,${U.f(cy + 46)} L-34,${U.f(cy + 4)} Z`, c.chaleco, TINTA, GROSOR);
        s += S.path(`M64,${U.f(h0[1] + 8)} C90,${U.f(hy - 70)} 92,${U.f(hy - 14)} 52,${U.f(hy + 8)} L14,${U.f(hy + 14)} L14,${U.f(cy + 46)} L34,${U.f(cy + 4)} Z`, c.chaleco, TINTA, GROSOR);
        s += S.path(`M70,${U.f(h0[1] + 30)} C88,${U.f(hy - 60)} 86,${U.f(hy - 20)} 52,${U.f(hy + 4)} L40,${U.f(hy + 4)} C70,${U.f(hy - 30)} 72,${U.f(hy - 70)} 62,${U.f(h0[1] + 24)} Z`, c.chalecoSombra, "none");
        for (let k = 0; k < 3; k++) s += S.circ(-22, cy + 70 + k * 30, 5, "#e8c14a", TINTA, 2.5);
        // pajarita
        s += S.path(`M0,${U.f(cy + 10)} L-22,${U.f(cy - 2)} L-22,${U.f(cy + 22)} Z M0,${U.f(cy + 10)} L22,${U.f(cy - 2)} L22,${U.f(cy + 22)} Z`, "#c23b3b", TINTA, 4) + S.circ(0, cy + 10, 6, "#a32d2d", TINTA, 3);
        // cadena de reloj
        s += S.path(`M-48,${U.f(hy - 40)} q20,16 40,4`, "none", "#e8c14a", 3);
        // mangas remangadas
        // (mangas: se dibujan con el brazo)
        return s;
      },
      dibBrazo(pts) {
        return extremidad(pts, c.camisa, prop.grosorBrazo) + extremidad([U.mix(pts[1], pts[2], 0.35), U.mix(pts[1], pts[2], 0.7), pts[2]], c.piel, prop.grosorBrazo - 6);
      },
      objeto(o2, geo) {
        if (!o.lleva) return "";
        const m = geo.brazos[1][2];
        if (o.lleva === "calculadora") return calculadora(m[0] + 10, m[1] - 30, 0.55, o.calcTexto || "0");
        if (o.lleva === "billetes") return billetes(m[0], m[1] - 10, 0.9, o.t);
        return "";
      },
      cabeza() {
        const t = o.t, bl = parpadeo(t, o.semilla);
        let s = "";
        // cabeza ancha, calva
        s += S.path("M-82,-110 C-84,-176 -44,-196 0,-196 C46,-196 84,-176 82,-110 C84,-58 56,-14 0,-14 C-56,-14 -84,-58 -82,-110 Z", c.piel, TINTA, GROSOR);
        s += S.path("M40,-170 C64,-150 76,-120 72,-90 C68,-60 50,-36 30,-24 C56,-70 60,-120 40,-170 Z", c.pielSombra, "none", 0, `opacity="0.7"`);
        s += S.path("M-40,-182 C-20,-192 10,-192 26,-186", "none", "#fff", 7, `opacity="0.45"`);
        // pelo gris a los lados
        s += S.path("M-84,-130 C-104,-124 -106,-84 -86,-70 C-92,-90 -90,-110 -80,-118 Z", c.pelo, TINTA, 5) + S.path("M84,-130 C104,-124 106,-84 86,-70 C92,-90 90,-110 80,-118 Z", c.pelo, TINTA, 5);
        // orejas
        s += S.elip(-86, -100, 12, 18, c.piel, TINTA, 5) + S.elip(86, -100, 12, 18, c.piel, TINTA, 5);
        // visera verde de cajero
        s += S.path("M-84,-148 C-40,-166 40,-166 84,-148 L84,-134 C40,-152 -40,-152 -84,-134 Z", "#2b7d4b", TINTA, 5);
        s += S.path("M-70,-140 C-30,-150 30,-150 70,-140 L104,-118 C40,-136 -40,-136 -104,-118 Z", c.visera, TINTA, 5, `opacity="0.92"`);
        // gafas redondas
        const mir = cara.mirada || [0.1, 0];
        const ap = cara.apertura !== undefined ? cara.apertura : 0.75;
        s += ojo(-30, -96, 12, 12, { apertura: ap, parpadeo: bl, mirada: mir, piel: c.piel, pupila: 7, parpado: cara.parpado !== undefined ? cara.parpado : 0.3 });
        s += ojo(30, -96, 12, 12, { apertura: ap, parpadeo: bl, mirada: mir, piel: c.piel, pupila: 7, parpado: cara.parpado !== undefined ? cara.parpado : 0.3 });
        s += S.circ(-30, -96, 24, "#bfe3ff", TINTA, 5, `fill-opacity="0.18"`) + S.circ(30, -96, 24, "#bfe3ff", TINTA, 5, `fill-opacity="0.18"`) + S.linea(-6, -98, 6, -98, TINTA, 5);
        s += S.path("M-40,-108 l10,-6", "none", "#fff", 4, `opacity="0.7"`) + S.path("M20,-108 l10,-6", "none", "#fff", 4, `opacity="0.7"`);
        const ca = cara.ceja !== undefined ? cara.ceja : 18;
        s += ceja(-30, -128, 40, ca, 9, "#9a99a6") + ceja(30, -128, 40, -ca, 9, "#9a99a6");
        // nariz grande
        s += S.path("M-4,-92 C-26,-70 -16,-50 4,-54 C22,-50 26,-70 8,-92 Z", "#e2a183", TINTA, 5);
        // bigote de morsa
        s += S.path("M0,-50 C-20,-60 -56,-56 -64,-30 C-50,-40 -36,-34 -26,-30 C-16,-36 -6,-38 0,-36 C6,-38 16,-36 26,-30 C36,-34 50,-40 64,-30 C56,-56 20,-60 0,-50 Z", c.pelo, TINTA, 5);
        s += boca(cara.boca || "mueca", 0, -24, 24);
        if (cara.dorado) s += S.rect(4, -28, 8, 8, "#f2c94c", 2, TINTA, 2);
        if (cara.sudor) s += S.path("M64,-150 q-10,16 0,22 q10,-6 0,-22z", "#8fd3ff", TINTA, 3);
        return s;
      },
    }));
  },

  // ------------------------------------------------------------------------------- MADRE
  madre(o) {
    o = Object.assign({ t: 0, semilla: 4, id: "madre" }, o);
    const c = { piel: "#f2dcd4", pielSombra: "#dcbcb3", pelo: "#24212e", rebeca: "#6b4c8a", rebecaSombra: "#573c73", blusa: "#e9e0f2", falda: "#3b3550", zapato: "#8d6f9e" };
    const prop = PROP.adulta;
    const cara = o.cara || {};
    return figura(Object.assign({}, o, {
      prop,
      traje: { piel: c.piel, manga: c.rebeca, manguita: c.rebeca, largoManguita: 0.3, pantalon: c.falda, zapato: c.zapato, suela: "#5e4a6b", pielSombra: c.pielSombra },
      torso(o2, geo) {
        const cy = geo.cuello[1], hy = geo.cadY;
        const [h0, h1] = geo.hombros;
        let s = "";
        s += S.path(`M-38,${U.f(hy - 20)} L38,${U.f(hy - 20)} L54,${U.f(hy + 70)} L-54,${U.f(hy + 70)} Z`, c.falda, TINTA, GROSOR);
        s += S.path(`M-54,${U.f(h0[1] + 6)} Q-54,${U.f(cy + 2)} -32,${U.f(cy + 2)} L32,${U.f(cy + 2)} Q54,${U.f(cy + 2)} 54,${U.f(h0[1] + 6)} L44,${U.f(hy - 8)} L-44,${U.f(hy - 8)} Z`, c.blusa, TINTA, GROSOR);
        s += S.path(`M-54,${U.f(h0[1] + 6)} Q-54,${U.f(cy + 2)} -32,${U.f(cy + 2)} L-12,${U.f(cy + 2)} L-16,${U.f(hy)} L-48,${U.f(hy)} Z`, c.rebeca, TINTA, GROSOR);
        s += S.path(`M54,${U.f(h0[1] + 6)} Q54,${U.f(cy + 2)} 32,${U.f(cy + 2)} L12,${U.f(cy + 2)} L16,${U.f(hy)} L48,${U.f(hy)} Z`, c.rebeca, TINTA, GROSOR);
        for (let k = 0; k < 3; k++) s += S.circ(-20, cy + 40 + k * 32, 4, "#e9e0f2", TINTA, 2);
        // (mangas: se dibujan con el brazo)
        return s;
      },
      objeto(o2, geo) {
        if (o.lleva === "taza") { const m = geo.brazos[1][2]; return taza(m[0] + 8, m[1] - 8, 0.5, true); }
        return "";
      },
      cabeza() {
        const t = o.t, bl = parpadeo(t, o.semilla);
        let s = "";
        s += S.circ(0, -214, 34, c.pelo, TINTA, GROSOR); // moño
        s += S.path("M-84,-110 C-90,-186 -44,-206 0,-206 C46,-206 90,-186 84,-110 C80,-90 70,-80 64,-80 L-64,-80 C-70,-80 -80,-90 -84,-110 Z", c.pelo, TINTA, GROSOR);
        s += S.path("M-72,-120 C-74,-174 -38,-192 0,-192 C40,-192 74,-174 74,-120 C76,-64 44,-26 0,-26 C-44,-26 -76,-64 -72,-120 Z", c.piel, TINTA, GROSOR);
        const ap = cara.apertura !== undefined ? cara.apertura : 1;
        const mir = cara.mirada || [0.1, 0];
        s += ojo(-30, -104, 15, 16, { apertura: ap, parpadeo: bl, mirada: mir, piel: c.piel, pupila: 9, parpado: cara.parpado !== undefined ? cara.parpado : 0.15 });
        s += ojo(30, -104, 15, 16, { apertura: ap, parpadeo: bl, mirada: mir, piel: c.piel, pupila: 9, parpado: cara.parpado !== undefined ? cara.parpado : 0.15 });
        s += S.path("M-46,-108 l-8,-5 M46,-108 l8,-5", "none", TINTA, 3.5);
        const ca = cara.ceja !== undefined ? cara.ceja : -10;
        s += ceja(-30, -130, 32, ca, 5, "#2a2633") + ceja(30, -130, 32, -ca, 5, "#2a2633");
        s += S.path("M-2,-84 q5,5 0,9", "none", c.pielSombra, 4);
        s += boca(cara.boca || "sonrisaLeve", 0, -56, 28);
        s += S.elip(-46, -76, 11, 6, "#f2869a", "none", 0, `opacity="0.45"`) + S.elip(46, -76, 11, 6, "#f2869a", "none", 0, `opacity="0.45"`);
        // flequillo partido
        s += S.path("M-74,-130 C-70,-190 -10,-198 0,-160 C10,-198 70,-190 74,-130 C60,-160 30,-170 0,-150 C-30,-170 -60,-160 -74,-130 Z", c.pelo, TINTA, 5);
        s += S.circ(-74, -66, 6, "#c9a9e8", TINTA, 2.5) + S.circ(74, -66, 6, "#c9a9e8", TINTA, 2.5);
        return s;
      },
    }));
  },

  // ------------------------------------------------------------------------------- PERSONA GENÉRICA
  /* o: {piel, pelo, peinado:'corto'|'coleta'|'calvo'|'gorra'|'pasamontanas'|'rizos', camisa, pantalon, zapato, rayas, prop:'hombre'|'adulta'|'nino', cara, bata, mascarilla} */
  persona(o) {
    o = Object.assign({ t: 0, semilla: 5, id: "persona", piel: "#e8c0a0", pelo: "#3b2a20", peinado: "corto", camisa: "#4a7fc1", pantalon: "#2e3a55", zapato: "#2a2a2a" }, o);
    const prop = typeof o.prop === "string" ? PROP[o.prop] : (o.prop || PROP.hombre);
    const cara = o.cara || {};
    return figura(Object.assign({}, o, {
      prop,
      traje: { piel: o.piel, manga: o.camisa, rayasManga: o.rayas ? { color: o.rayas, patron: "12 12" } : null, manguita: o.bata ? "#fbfbfb" : (o.rayas ? null : o.camisa), largoManguita: 0.3, pantalon: o.pantalon, zapato: o.zapato, suela: "#ddd" },
      torso(o2, geo) {
        const cy = geo.cuello[1], hy = geo.cadY;
        const [h0, h1] = geo.hombros;
        const sw = prop.hombroAncho + 8, hw = prop.caderaAncho + 12;
        const d = `M${-sw},${U.f(h0[1] + 6)} Q${-sw},${U.f(cy + 4)} ${-sw + 22},${U.f(cy + 2)} L${sw - 22},${U.f(cy + 2)} Q${sw},${U.f(cy + 4)} ${sw},${U.f(h0[1] + 6)} L${hw + 4},${U.f(hy + 8)} L${-hw - 4},${U.f(hy + 8)} Z`;
        let s = S.path(d, o.bata ? "#fbfbfb" : o.camisa, TINTA, GROSOR);
        if (o.rayas) for (let y = cy + 18; y < hy; y += 22) s += S.rect(-sw + 4, y, sw * 2 - 8, 10, o.rayas, 2);
        if (o.rayas) s += S.path(d, "none", TINTA, GROSOR);
        if (o.bata) s += S.path(`M0,${U.f(cy + 10)} L0,${U.f(hy + 6)}`, "none", "#c9c9c9", 4) + S.rect(14, cy + 30, 26, 30, "#e8eef5", 3, TINTA, 3);
        if (o.vestido) s += S.path(`M${-hw},${U.f(hy - 10)} L${hw},${U.f(hy - 10)} L${hw + 34},${U.f(hy + 60)} L${-hw - 34},${U.f(hy + 60)} Z`, o.camisa, TINTA, GROSOR);
        // (mangas: se dibujan con el brazo)
        return s;
      },
      objeto(o2, geo) {
        const m = geo.brazos[1][2];
        if (o.lleva === "saco") return S.g(sacoDinero(0, 0, 1), `translate(${U.f(m[0] + 10)},${U.f(m[1] + 40)})`);
        if (o.lleva === "peluche") return peluche(m[0] + 10, m[1] - 10, 0.55, "#ffb3c7");
        if (o.lleva === "globo") return S.linea(m[0], m[1], m[0] + 10, m[1] - 160, "#777", 2) + S.elip(m[0] + 10, m[1] - 200, 34, 42, o.colorGlobo || "#ff5a7a", TINTA, 5);
        if (o.lleva === "linterna") return S.rect(m[0] - 8, m[1] - 10, 50, 18, "#333", 4, TINTA, 3);
        return "";
      },
      cabeza() {
        const t = o.t, bl = parpadeo(t, o.semilla);
        let s = "";
        if (o.peinado === "coleta") s += S.path("M60,-150 C110,-150 120,-90 96,-60 C100,-100 86,-128 56,-130 Z", o.pelo, TINTA, GROSOR);
        if (o.peinado === "rizos") for (const [x, y] of [[-70, -150], [-40, -186], [0, -196], [40, -186], [70, -150], [-82, -110], [82, -110]]) s += S.circ(x, y, 30, o.pelo, TINTA, GROSOR);
        if (o.peinado === "melena") s += S.path("M-86,-120 C-92,-190 -44,-212 0,-212 C46,-212 92,-190 86,-120 L90,-40 L-90,-40 Z", o.pelo, TINTA, GROSOR);
        if (o.peinado === "pasamontanas") {
          s += S.path("M-76,-122 C-78,-180 -40,-200 0,-200 C44,-200 78,-180 78,-122 L74,-60 C68,-30 38,-16 0,-16 C-38,-16 -70,-30 -74,-60 Z", "#1f1d24", TINTA, GROSOR);
          s += S.circ(0, -204, 14, "#1f1d24", TINTA, 5);
          s += S.rect(-62, -124, 124, 40, o.piel, 18, TINTA, 4);
          const mir = cara.mirada || [0.2, 0];
          s += ojo(-26, -104, 14, 12, { apertura: cara.apertura !== undefined ? cara.apertura : 1, parpadeo: bl, mirada: mir, piel: o.piel, pupila: 7, parpado: cara.parpado || 0 });
          s += ojo(26, -104, 14, 12, { apertura: cara.apertura !== undefined ? cara.apertura : 1, parpadeo: bl, mirada: mir, piel: o.piel, pupila: 7, parpado: cara.parpado || 0 });
          const ca = cara.ceja !== undefined ? cara.ceja : 16;
          s += ceja(-26, -120, 28, ca, 6) + ceja(26, -120, 28, -ca, 6);
          s += S.elip(0, -48, 20, 12, "#2a272f", TINTA, 3) + boca(cara.boca || "mueca", 0, -50, 18);
          return s;
        }
        s += S.path("M-76,-120 C-78,-176 -40,-196 0,-196 C42,-196 78,-176 78,-120 C80,-62 46,-24 0,-24 C-46,-24 -80,-62 -76,-120 Z", o.piel, TINTA, GROSOR);
        s += S.elip(-78, -100, 11, 16, o.piel, TINTA, 5) + S.elip(78, -100, 11, 16, o.piel, TINTA, 5);
        const mir = cara.mirada || [0, 0];
        const ap = cara.apertura !== undefined ? cara.apertura : 1;
        s += ojo(-28, -104, 14, 15, { apertura: ap, parpadeo: bl, mirada: mir, piel: o.piel, pupila: 8.5, parpado: cara.parpado || 0 });
        s += ojo(28, -104, 14, 15, { apertura: ap, parpadeo: bl, mirada: mir, piel: o.piel, pupila: 8.5, parpado: cara.parpado || 0 });
        const ca = cara.ceja !== undefined ? cara.ceja : 0;
        s += ceja(-28, -128, 30, ca, 6, o.peinado === "calvo" ? "#555" : o.pelo) + ceja(28, -128, 30, -ca, 6, o.peinado === "calvo" ? "#555" : o.pelo);
        s += S.path("M-2,-86 q6,6 0,10", "none", "rgba(0,0,0,0.25)", 4);
        if (o.mascarilla) s += S.path("M-58,-84 C-30,-90 30,-90 58,-84 L50,-40 C20,-28 -20,-28 -50,-40 Z", "#9fd6d2", TINTA, 4) + S.path("M-46,-70 h92 M-44,-56 h88", "none", "#7fbfba", 3);
        else s += boca(cara.boca || "sonrisaLeve", 0, -54, 26);
        if (o.peinado === "corto") s += S.path("M-80,-120 C-90,-190 -30,-214 10,-208 C60,-206 92,-178 80,-120 C70,-150 40,-168 0,-162 C-40,-166 -66,-150 -80,-120 Z", o.pelo, TINTA, GROSOR);
        if (o.peinado === "coleta" || o.peinado === "melena") s += S.path("M-80,-124 C-84,-196 84,-200 82,-124 C60,-170 20,-170 -10,-150 C-30,-170 -60,-160 -80,-124 Z", o.pelo, TINTA, GROSOR);
        if (o.peinado === "gorra") s += S.path("M-80,-130 C-80,-200 80,-200 80,-130 Z", o.colorGorra || "#c23b3b", TINTA, GROSOR) + S.path("M20,-136 L120,-128 L118,-116 L20,-122 Z", o.colorGorra || "#c23b3b", TINTA, 5);
        if (o.peinado === "medico") s += S.path("M-80,-130 C-80,-210 80,-210 80,-130 Z", "#7fc6c0", TINTA, GROSOR);
        if (o.gafas) s += S.rect(-50, -118, 44, 28, "none", 8, TINTA, 4) + S.rect(6, -118, 44, 28, "none", 8, TINTA, 4) + S.linea(-6, -106, 6, -106, TINTA, 4);
        if (cara.sudor) s += S.path("M58,-150 q-10,16 0,22 q10,-6 0,-22z", "#8fd3ff", TINTA, 3);
        return s;
      },
    }));
  },
};

// ----------------------------------------------------------------------------------- objetos pequeños
function estrella(x, y, r, fill, stroke = TINTA, sw = 4, rot = 0) {
  let d = "";
  for (let i = 0; i < 10; i++) {
    const a = U.rad(rot - 90 + i * 36), rr = i % 2 ? r * 0.45 : r;
    d += (i ? "L" : "M") + U.f(x + Math.cos(a) * rr) + "," + U.f(y + Math.sin(a) * rr);
  }
  return S.path(d + "Z", fill, stroke, sw);
}
function album(x, y, s = 1, rot = 0) {
  let g = S.rect(-48, -60, 96, 120, "#ff8fb8", 8, TINTA, 5);
  g += S.rect(-48, -60, 14, 120, "#e8679a", 4, TINTA, 4);
  g += estrella(10, -28, 16, "#ffd23f", TINTA, 3) + S.circ(-6, 20, 11, "#7ed6ff", TINTA, 3) + S.rect(14, 10, 22, 22, "#b3f28c", 3, TINTA, 3, `transform="rotate(12 25 21)"`);
  g += S.texto(6, 52, "ÁLBUM", 13, "#7a2246", { peso: 700 });
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) rotate(${rot}) scale(${s})`);
}
function taza(x, y, s = 1, texto = true) {
  let g = S.path("M-40,-50 L40,-50 L36,30 C34,44 -34,44 -36,30 Z", "#f7f3ea", TINTA, 6);
  g += S.path("M40,-30 C70,-30 70,14 38,14", "none", TINTA, 14) + S.path("M40,-30 C70,-30 70,14 38,14", "none", "#f7f3ea", 6);
  g += S.elip(0, -50, 40, 9, "#5a3a2a", TINTA, 5);
  if (texto) g += S.texto(0, -16, "ES UNA", 15, "#6b4c8a", { fuente: "Lilita", peso: 400 }) + S.texto(0, 6, "ETAPA", 20, "#6b4c8a", { fuente: "Lilita", peso: 400 }) + S.path("M-14,18 l6,-6 l6,6 l6,-6 l6,6", "none", "#e06b9a", 3);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) scale(${s})`);
}
function peluche(x, y, s = 1, color = "#ffb3c7", rot = 0) {
  let g = S.circ(-22, -46, 14, color, TINTA, 5) + S.circ(22, -46, 14, color, TINTA, 5);
  g += S.elip(0, 0, 40, 36, color, TINTA, 5) + S.elip(0, -28, 34, 30, color, TINTA, 5);
  g += S.circ(-12, -32, 4, TINTA) + S.circ(12, -32, 4, TINTA) + S.elip(0, -20, 8, 5, "#7a3a4a");
  g += S.elip(0, 8, 18, 14, "#fff", "none", 0, `opacity="0.45"`);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) rotate(${rot}) scale(${s})`);
}
function sacoDinero(x, y, s = 1) {
  let g = S.path("M-40,-20 C-60,10 -56,60 0,62 C56,60 60,10 40,-20 L20,-40 L-20,-40 Z", "#c9a873", TINTA, 6);
  g += S.path("M-24,-40 L24,-40 L30,-56 L-30,-56 Z", "#b89460", TINTA, 5) + S.path("M-26,-34 h52", "none", "#7a5a30", 6);
  g += S.texto(0, 30, "$", 44, "#5c7a3a", { fuente: "Lilita", peso: 400 });
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) scale(${s})`);
}
function calculadora(x, y, s = 1, texto = "0") {
  let g = S.rect(-60, -90, 120, 180, "#3a3d4a", 14, TINTA, 6);
  g += S.rect(-46, -76, 92, 36, "#b9d8a8", 5, TINTA, 4) + S.texto(40, -50, texto, 22, "#223", { ancla: "end", fuente: "Fredoka", peso: 600 });
  for (let r = 0; r < 4; r++) for (let k = 0; k < 3; k++) g += S.rect(-44 + k * 32, -28 + r * 28, 24, 20, r === 3 && k === 2 ? "#e85a4f" : "#d9dbe4", 4, TINTA, 3);
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) scale(${s})`);
}
function billetes(x, y, s = 1, t = 0) {
  let g = "";
  for (let k = 0; k < 3; k++) g += S.rect(-30 + k * 6, -18 - k * 5, 60, 32, "#8fcf7a", 4, TINTA, 4, `transform="rotate(${-8 + k * 9})"`) ;
  g += S.texto(6, -6, "$", 22, "#3d7a2a", { fuente: "Lilita", peso: 400 });
  return S.g(g, `translate(${U.f(x)},${U.f(y)}) scale(${s}) rotate(${Math.sin(t * 3) * 4})`);
}
function moneda(x, y, r = 16, rot = 0) {
  return S.g(S.elip(0, 0, r * Math.abs(Math.cos(rot)) + 2, r, "#f2c94c", TINTA, 4) + S.elip(0, 0, r * 0.55 * Math.abs(Math.cos(rot)), r * 0.55, "none", "#c99a22", 3), `translate(${U.f(x)},${U.f(y)})`);
}
