/* ¿Y si nacieras como Edgar? | Brawl Stars — episodio 1 (vídeo de fans no oficial).
 * Cada plano: voz (narración), fondo, cámara y dibujo. Las anclas "@palabra" se sincronizan con la voz real. */
"use strict";
const SUELO = 960;           // pies de los personajes en interiores
const T = c => c.t;          // tiempo local
const ED = (c, o) => P.edgar(Object.assign({ t: c.t, bufanda: false }, o));
const EDB = (c, o) => P.edgar(Object.assign({ t: c.t, bufanda: true }, o));
const COL = (c, o) => P.colette(Object.assign({ t: c.t }, o));
const GRI = (c, o) => P.griff(Object.assign({ t: c.t }, o));
const MAD = (c, o) => P.madre(Object.assign({ t: c.t }, o));
const LADRON = (c, o) => P.persona(Object.assign({ t: c.t, id: "ladron", peinado: "pasamontanas", camisa: "#1f1f24", rayas: "#e8e8ee", pantalon: "#2b3550" }, o));
const NINO = (c, o) => P.persona(Object.assign({ t: c.t, id: "nino", prop: "nino" }, o));
const CAM = (x, y, z, x2, y2, z2, ease) => ({ de: [x, y, z], a: [x2 === undefined ? x : x2, y2 === undefined ? y : y2, z2 === undefined ? z * 1.05 : z2], ease });
const nubes = c => S.g(F.nube(200, 160, 1.1) + F.nube(1500, 120, 1.3), "", `opacity="0.0"`);
void nubes;

// pequeños decorados reutilizables
function mesaCumple(x, y, k = 1) {
  let s = S.rect(x - 300, y - 230, 600, 40, "#fbe4ee", 10, TINTA, 6);
  s += S.path(`M${x - 300},${y - 200} L${x - 290},${y} M${x + 300},${y - 200} L${x + 290},${y}`, "none", TINTA, 10);
  s += S.path(`M${x - 310},${y - 214} h620 v120 q-40,30 -80,0 q-40,30 -80,0 q-40,30 -80,0 q-40,30 -80,0 q-40,30 -80,0 q-40,30 -80,0 q-40,30 -80,0 q-40,30 -60,0 z`, "#ff9fc0", TINTA, 6);
  // tarta
  s += S.rect(x - 90, y - 330, 180, 100, "#fff2d6", 12, TINTA, 6) + S.rect(x - 90, y - 330, 180, 26, "#ff6f91", 10, TINTA, 5);
  for (let i = 0; i < 8; i++) {
    const cx = x - 60 + i * 17;
    s += S.rect(cx - 4, y - 380, 8, 50, i % 2 ? "#7ed6ff" : "#ffd23f", 2, TINTA, 3);
    s += S.path(`M${cx},${y - 400} q-9,12 0,18 q9,-6 0,-18z`, "#ffb02e", "#e07a00", 2, `opacity="${k}"`);
  }
  return s;
}
function mostrador(x, y, w = 760) {
  let s = S.rect(x - w / 2, y - 260, w, 260, "#a8744f", 8, TINTA, 7);
  s += S.rect(x - w / 2 - 20, y - 280, w + 40, 34, "#c58f62", 8, TINTA, 7);
  for (let i = 0; i < 4; i++) s += S.rect(x - w / 2 + 30 + i * (w - 60) / 4, y - 220, (w - 60) / 4 - 24, 180, "#94633f", 6, TINTA, 4);
  return s;
}
function registradora(x, y, abierta = false) {
  let s = S.path(`M${x - 90},${y} L${x - 70},${y - 110} L${x + 70},${y - 110} L${x + 90},${y} Z`, "#c9c4d6", TINTA, 6);
  s += S.rect(x - 60, y - 160, 120, 56, "#2c2a36", 6, TINTA, 5) + S.texto(x, y - 120, "$0.00", 26, "#7cff9a", { fuente: "Lilita" });
  for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) s += S.rect(x - 52 + j * 27, y - 92 + i * 24, 20, 16, "#f4f0fa", 3, TINTA, 2);
  if (abierta) s += S.rect(x - 100, y - 10, 200, 46, "#b7b1c6", 4, TINTA, 6) + S.rect(x - 80, y, 160, 26, "#2f6e4a", 3);
  return s;
}
function puerta(x, y, letrero = true, brillo = 0) {
  let s = S.rect(x - 110, y - 420, 220, 420, "#6b4a33", 6, TINTA, 7) + S.rect(x - 90, y - 400, 180, 380, "#a9d8ee", 4, TINTA, 5);
  s += S.path(`M${x - 70},${y - 360} l50,-20`, "none", "#fff", 8, `opacity="0.6"`) + S.circ(x + 70, y - 200, 10, "#e8c675", TINTA, 3);
  if (letrero) s += S.rect(x - 90, y - 500, 180, 60, "#1f9e57", 8, TINTA, 5) + S.texto(x, y - 457, "SALIDA", 36, "#eafff1", { fuente: "Lilita" });
  if (brillo) s += S.rect(x - 120, y - 520, 240, 520, "url(#gFoco)", 0, "none", 0, `opacity="${U.f(brillo)}"`);
  return s;
}
function estanteria(x, y, caida = 0, semilla = 0) {
  let s = S.rect(-120, -440, 240, 440, "#a8744f", 6, TINTA, 7) + S.rect(-104, -424, 208, 408, "#5e3d28", 3);
  for (let f = 0; f < 4; f++) {
    s += S.rect(-110, -330 + f * 104, 220, 14, "#c58f62", 3, TINTA, 4);
    for (let i = 0; i < 3; i++) s += peluche(-60 + i * 60, -350 + f * 104, 0.32, ["#ffb3c7", "#ffd23f", "#8fd3ff", "#b3f28c"][(i + f + semilla) % 4]);
  }
  return S.g(s, `translate(${x},${y}) rotate(${U.f(caida)})`);
}
function cunas(c, x, y, n = 3) {
  let s = "";
  for (let i = 0; i < n; i++) {
    const cx = x + i * 260, llora = Math.sin(c.t * 14 + i) * 3;
    s += S.rect(cx - 90, y - 110, 180, 110, "#f4f1fa", 10, TINTA, 6);
    for (let j = 0; j < 6; j++) s += S.linea(cx - 75 + j * 30, y - 110, cx - 75 + j * 30, y - 10, TINTA, 4);
    s += S.circ(cx, y - 140 + llora, 52, ["#f3c9a8", "#e0ac86", "#f6d8c6"][i % 3], TINTA, 6);
    s += S.path(`M${cx - 26},${y - 150 + llora} l14,6 M${cx + 26},${y - 150 + llora} l-14,6`, "none", TINTA, 5);
    s += S.elip(cx, y - 116 + llora, 16, 14, "#7a2235", TINTA, 4);
    s += S.path(`M${cx - 30},${y - 140} q-8,20 0,30 M${cx + 30},${y - 140} q8,20 0,30`, "none", "#8fd3ff", 6);
    s += S.texto(cx + 60, y - 210 + llora, "¡BUAAA!", 30, "#e04a5a", { fuente: "Lilita", rot: 10, borde: "#fff", bordeAncho: 6 });
  }
  return s;
}
function notasMusica(c, x, y) {
  let s = "";
  for (let i = 0; i < 5; i++) {
    const k = ((c.t * 0.5 + i / 5) % 1);
    const nx = x + Math.sin(k * 6 + i) * 40 + i * 30, ny = y - k * 260;
    s += S.op(S.texto(nx, ny, i % 2 ? "♪" : "♫", 54, "#9d8cff", { borde: TINTA, bordeAncho: 5 }), Math.sin(k * Math.PI));
  }
  return s;
}
function telefono(x, y, s = 1) {
  return S.g(S.rect(-22, -44, 44, 88, "#2a2a36", 10, TINTA, 5) + S.rect(-16, -34, 32, 60, "#7fd1ff", 4), `translate(${x},${y}) scale(${s})`);
}
function chispas(c, x, y, r = 140, color = "#ffe27a") {
  let s = "";
  for (let i = 0; i < 6; i++) {
    const a = i / 6 * Math.PI * 2 + c.t * 0.8, k = (Math.sin(c.t * 4 + i * 1.7) + 1) / 2;
    s += estrella(x + Math.cos(a) * r, y + Math.sin(a) * r * 0.7, 10 + k * 12, color, TINTA, 3, c.t * 60);
  }
  return s;
}
function corazones(c, x, y) {
  let s = "";
  for (let i = 0; i < 4; i++) {
    const k = (c.t * 0.6 + i / 4) % 1;
    const hx = x + Math.sin(k * 5 + i * 2) * 50 + (i - 1.5) * 40, hy = y - k * 220;
    s += S.op(S.path(`M${hx},${hy + 18} l-18,-18 a10,10 0 0 1 18,-12 a10,10 0 0 1 18,12 z`, "#ff6f91", TINTA, 4), Math.sin(k * Math.PI));
  }
  return s;
}
function estrellitasMareo(c, x, y) {
  let s = "";
  for (let i = 0; i < 4; i++) {
    const a = c.t * 4 + i * Math.PI / 2;
    s += estrella(x + Math.cos(a) * 80, y + Math.sin(a) * 22, 16, "#ffd23f", TINTA, 3, c.t * 200);
  }
  return s;
}
// recorta lo que quede por debajo del suelo (personaje escondido tras el mostrador)
function tras(svg, y = SUELO - 6) {
  return `<defs><clipPath id="clipSuelo"><rect x="-2000" y="-2000" width="6000" height="${2000 + y}"/></clipPath></defs><g clip-path="url(#clipSuelo)">${svg}</g>`;
}
// mesa pequeña de cocina (la taza se apoya encima: tablero a y - 200)
function mesita(x, y) {
  let s = S.rect(x - 150, y - 196, 22, 196, "#8a5a3a", 4, TINTA, 5) + S.rect(x + 128, y - 196, 22, 196, "#8a5a3a", 4, TINTA, 5);
  s += S.rect(x - 160, y - 170, 320, 26, "#94633f", 4, TINTA, 4);
  s += S.rect(x - 190, y - 220, 380, 34, "#b07a50", 8, TINTA, 6);
  return s;
}
// farola con un cartel atado con cinta
function farolaCartel(x, y, lineas) {
  let s = S.rect(x - 9, y - 700, 18, 700, "#2b2b33", 4, TINTA, 4) + S.path(`M${x - 40},${y - 700} L${x + 40},${y - 700} L${x + 26},${y - 740} L${x - 26},${y - 740} Z`, "#3a3a44", TINTA, 4);
  s += S.circ(x, y - 690, 14, "#ffe08a", TINTA, 3);
  s += G.cartel(x, y - 440, lineas, { w: 360, h: 240, s: 0.8, rot: 3 });
  s += S.rect(x - 34, y - 548, 68, 20, "#e8e2c0", 2, "#b5ad8a", 2, `transform="rotate(3 ${x} ${y - 538})"`) + S.rect(x - 34, y - 346, 68, 20, "#e8e2c0", 2, "#b5ad8a", 2, `transform="rotate(3 ${x} ${y - 336})"`);
  return s;
}
function tachar(x, y, w, k, color = "#c8323c") {
  return k > 0 ? S.path(`M${x - w / 2},${y + 8} l${U.f(w * k)},${U.f(-16 * k)}`, "none", color, 12) : "";
}
function cartelNegro(c, lineas, k = 1) {
  return S.op(S.rect(-300, -300, W + 600, H + 600, "#0d0b12") + lineas.map((l, i) => S.texto(960, 520 + i * 90 - (lineas.length - 1) * 45, l, 64, "#f3e6c8", { fuente: "Lora", peso: 700 })).join(""), k);
}

// ============================================================================ PLANOS
const PLANOS = [];
const add = p => PLANOS.push(p);

// ---------------------------------------------------------------- GANCHO
add({
  voz: "Son las tres de la mañana.", fondo: "tienda", fv: { noche: true, destrozada: true, alarma: true }, musica: "tension",
  cam: CAM(960, 560, 1.18, 960, 540, 1.04), sfx: [["alarma", 0.1, 0.8]],
  dibujar(c) { G.alarma(c); return G.reloj(1600, 230, 3, 0, { s: 0.7 }) + EDB(c, { x: 820, y: SUELO, pose: "enfadado", cola: { modo: "alerta" }, cara: { boca: "mueca" } }); },
});
add({
  voz: "La tienda de regalos está destrozada.", fondo: "tienda", fv: { noche: true, destrozada: true, alarma: true },
  cam: CAM(700, 620, 1.3, 1100, 560, 1.15),
  dibujar(c) {
    G.alarma(c, 0.7);
    return estanteria(300, 1000, -38, 1) + estanteria(1550, 1000, 24, 2) + peluche(600, 990, 0.6, "#ffd23f", 40) + peluche(1250, 1000, 0.7, "#8fd3ff", -60) +
      G.caja(1000, 1010, 0.7, { rot: 12 }) + EDB(c, { x: 900, y: SUELO - 20, pose: "relajado", cola: { modo: "cuelga" }, cara: { boca: "plana", parpado: 0.4 } }) + G.etiqueta(900, 360, "DESTROZADA", c.pop("@destrozada"), { fondo: "#ffd23f", rot: -4 });
  },
});
add({
  voz: "Tu jefe te grita que esto sale de tu sueldo, y tu sueldo ya era una broma.", fondo: "tienda", fv: { noche: true, destrozada: true },
  cam: CAM(1080, 560, 1.45, 1000, 600, 1.3), sfx: [["golpe", "@grita", 0.6]],
  dibujar(c) {
    c.temblor("@grita", 0.4, 10);
    return GRI(c, { x: 1250, y: SUELO, pose: "senala", flip: true, cara: { boca: "grito", ceja: 24 } }) + EDB(c, { x: 820, y: SUELO, pose: "bolsillos", cara: { boca: "plana", parpado: 0.5 }, cola: { modo: "cuelga" } }) +
      G.bocadillo(1300, 300, ["¡ESTO SALE DE", "TU SUELDO!"], c.pop("@grita"), { cola: [-60, 110], tam: 40, de: "griff" }) +
      G.etiqueta(760, 330, "SUELDO: 3 MONEDAS", c.pop("@broma"), { tam: 28, rot: -5 });
  },
});
add({
  voz: "Y lo único que te ha defendido esta noche…", fondo: "tienda", fv: { noche: true, destrozada: true }, tras: 0.5,
  cam: CAM(860, 520, 1.7, 860, 480, 2.0),
  dibujar(c) { return EDB(c, { x: 860, y: SUELO, pose: "quieto", cara: { boca: "plana", parpado: 0.3, mirada: [-0.4, 0] }, cola: { modo: "cuelga" } }); },
});
add({
  voz: "es una bufanda.", fondo: "tienda", fv: { noche: true, destrozada: true },
  cam: CAM(960, 470, 1.6, 960, 470, 1.7), sfx: [["pop", "@bufanda", 0.8]],
  dibujar(c) {
    const k = c.in("@bufanda", 0.5);
    return EDB(c, { x: 860, y: SUELO, pose: "quieto", cara: { boca: "plana", parpado: 0.3, mirada: [0.6, -0.3] }, cola: { modo: "saluda", k } }) + G.etiqueta(1110, 260, "LA BUFANDA", c.pop("@bufanda"), { fondo: "#ffd23f", flecha: 30 });
  },
});
add({
  voz: "Tú no querías ser un héroe.", fondo: "oscuro", fv: { foco: 0.25 }, trans: "fundido", musica: "triste",
  cam: CAM(960, 560, 1.05, 960, 540, 1.12),
  dibujar(c) {
    return EDB(c, { x: 960, y: 1000, pose: "bolsillos", cara: { boca: "plana", parpado: 0.45 }, cola: { modo: "cuelga" } }) +
      G.titular(960, 220, "HÉROE", c.pop("@heroe"), { tam: 120, color: "#ffd23f" }) + tachar(960, 200, 420, c.in("@heroe+0.5", 0.3));
  },
});
add({
  voz: "No querías ni ser simpático.", fondo: "oscuro", fv: { foco: 0.25 },
  cam: CAM(960, 540, 1.12, 960, 520, 1.18),
  dibujar(c) {
    return EDB(c, { x: 960, y: 1000, pose: "cruzados", cara: { boca: "mueca", parpado: 0.45 }, cola: { modo: "cuelga" } }) +
      G.titular(960, 220, "SIMPÁTICO", c.pop("@simpatico"), { tam: 110, color: "#8fd3ff" }) + tachar(960, 200, 600, c.in("@simpatico+0.5", 0.3));
  },
});
add({
  voz: "Solo querías que te dejaran en paz.", fondo: "calle", fv: c => ({ noche: true, desp: Math.round(c.t * 150) }),
  cam: CAM(960, 560, 1.0, 960, 560, 1.04),
  dibujar(c) {
    const x = 900;
    return EDB(c, { x, y: 990, andar: { vel: 0.8 }, cascos: true, cara: { boca: "plana", parpado: 0.55 }, cola: { modo: "cuelga" } }) + G.etiqueta(x, 410, "EN PAZ", c.pop("@paz"), { tam: 42, de: "edgar" });
  },
});
add({
  voz: "Para entender cómo has acabado así, hay que volver al principio.", fondo: "calle", tras: 0.4,
  fv: c => ({ noche: true, desp: Math.round((TIEMPOS.planos[c.i - 1].dur + Math.min(c.t, c.at("@volver"))) * 150 - 900 * c.in("@volver", 1.2, "in")) }),
  cam: { de: [960, 560, 1.04], a: [960, 540, 1.6], desde: "@principio-0.6", hasta: "fin", ease: "in" },
  dibujar(c) {
    const reb = c.in("@volver", 1.2, "in");
    const x = 900;
    c.saturacion = 1 - reb * 0.7;
    return EDB(c, { x, y: 990, pose: "quieto", andar: c.ya("@volver") ? null : { vel: 0.8 }, flip: reb > 0, cascos: true, cara: { boca: "plana" }, cola: { modo: "cuelga" } }) +
      c.post(S.op(S.texto(960, 160, "◀◀ REBOBINANDO", 54, "#fff", { fuente: "Lilita", borde: "#000", bordeAncho: 8 }), reb));
  },
  sfx: [["rebobinar", "@volver", 0.9]],
});

// ---------------------------------------------------------------- PRÓLOGO
add({
  fondo: "mesa", dur: 3.6, trans: "zoom", musica: "cuento", sfx: [["pagina", 0.9, 1]],
  cam: CAM(960, 560, 1.0, 960, 540, 1.08),
  dibujar(c) {
    const bebe = P.bebeEdgar({ x: 1220, y: 625, t: c.t, s: 0.95 });
    return G.libro(960, 540, c.entre(0.7, 2.0), { izq: ["El chico", "de la", "bufanda"], capitulo: "Prólogo", pagina: bebe });
  },
});
add({
  voz: "Naces un día nublado.", fondo: "hospital", fv: {}, trans: "fundido",
  cam: CAM(1010, 560, 1.16, 990, 540, 1.06),
  dibujar(c) { return P.bebeEdgar({ x: 760, y: 900, t: c.t, s: 1.2 }) + S.rect(560, 900, 400, 80, "#f4f1fa", 12, TINTA, 6) + G.etiqueta(760, 560, "TÚ, 0 AÑOS", c.pop(0.4), { tam: 40, de: "bebe" }); },
});
add({
  voz: "Para ti, perfecto.", fondo: "hospital", fv: { lluvia: true },
  cam: CAM(760, 700, 2.0, 760, 690, 2.2),
  dibujar(c) { return P.bebeEdgar({ x: 760, y: 900, t: c.t, s: 1.2, cara: { boca: "sonrisaLeve" } }) + S.rect(560, 900, 400, 80, "#f4f1fa", 12, TINTA, 6) + G.etiqueta(980, 520, "PERFECTO", c.pop("@perfecto"), { tam: 30, fondo: "#b3f28c" }); },
});
add({
  voz: "Todos los bebés lloran.", fondo: "hospital", sfx: [["llanto", 0.2, 0.5]],
  cam: CAM(960, 760, 1.25, 960, 740, 1.3),
  dibujar(c) { return cunas(c, 440, 1000, 5); },
});
add({
  voz: "Tú no. Tú miras al médico, miras la lámpara y suspiras.", fondo: "hospital",
  cam: CAM(860, 560, 1.15, 860, 520, 1.22), sfx: [["suspiro", "@suspiras", 0.8]],
  dibujar(c) {
    const mira = c.ya("@lampara") ? [-0.2, -1] : c.ya("@medico") ? [1, -0.3] : [0, 0];
    let s = P.persona({ x: 1280, y: SUELO, t: c.t, id: "medico", bata: true, peinado: "medico", gafas: true, flip: true, pose: "pensando", mascarilla: true }) +
      S.rect(560, 900, 400, 80, "#f4f1fa", 12, TINTA, 6) + P.bebeEdgar({ x: 760, y: 900, t: c.t, s: 1.2, cara: { mirada: mira, parpado: 0.4 } });
    s += G.etiqueta(1280, 360, "MÉDICO", c.pop("@medico"), { tam: 40, flecha: 26, de: "medico" });
    const ks = c.in("@suspiras", 0.9);
    if (ks > 0) s += S.op(S.texto(860 + ks * 60, 640 - ks * 80, "suspiro…", 44, "#7a7a9a", { fuente: "Mano" }), Math.sin(ks * Math.PI));
    return s;
  },
});
add({
  voz: "Tu madre dice: «Qué niño tan tranquilo».", fondo: "hospital",
  cam: CAM(960, 560, 1.1, 980, 540, 1.16),
  dibujar(c) {
    return MAD(c, { x: 960, y: SUELO, pose: "carga", cara: { boca: "sonrisa" } }) + P.bebeEdgar({ x: 1010, y: 800, t: c.t, s: 0.8, cara: { parpado: 0.5 } }) +
      G.bocadillo(1280, 300, ["¡Qué niño", "tan tranquilo!"], c.pop("@que"), { cola: [-170, 90], de: "madre" }) + G.etiqueta(700, 330, "MAMÁ", Math.min(c.pop(0.3), c.out("@que-0.3", 0.25)), { flecha: 28, tam: 40, de: "madre" });
  },
});
add({
  voz: "No estás tranquilo. Estás decepcionado.", fondo: "hospital",
  cam: CAM(1080, 690, 2.0, 1090, 690, 2.25), sfx: [["pop", "@decepcionado", 0.8]],
  dibujar(c) {
    return MAD(c, { x: 960, y: SUELO, pose: "carga", cara: { boca: "sonrisa" } }) + P.bebeEdgar({ x: 1010, y: 800, t: c.t, s: 0.8, cara: { parpado: 0.55, boca: "mueca" } }) +
      G.etiqueta(1210, 600, "TRANQUILO", c.pop("@tranquilo"), { tam: 26 }) + tachar(1210, 596, 200, c.in("@estas#2", 0.25)) +
      G.etiqueta(1210, 670, "DECEPCIONADO", c.pop("@decepcionado"), { tam: 26, fondo: "#ffd23f", rot: -4 });
  },
});

// ---------------------------------------------------------------- CAPÍTULO I
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", musica: "triste", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO I", "Nadie me entiende"); } });
add({
  voz: "A los cinco años te piden que dibujes a tu familia.", fondo: "clase", trans: "fundido",
  cam: CAM(960, 560, 1.05, 900, 560, 1.12),
  dibujar(c) {
    return P.persona({ x: 1300, y: SUELO, t: c.t, prop: "adulta", peinado: "coleta", pelo: "#a0522d", camisa: "#6aa86a", vestido: true, gafas: true, pose: "senala", flip: true, cara: { boca: "sonrisa" } }) +
      NINO(c, { x: 360, y: SUELO, camisa: "#f2b134", pelo: "#a86b3c" }) + ED(c, { x: 620, y: SUELO, edad: "nino", cara: { boca: "plana", parpado: 0.4 } }) + NINO(c, { x: 880, y: SUELO, camisa: "#8fd3ff", peinado: "coleta", pelo: "#3b2a20" }) +
      G.etiqueta(620, 560, "5 AÑOS", c.pop(0.4), { flecha: 24, tam: 40, de: "edgar" });
  },
});
add({
  voz: "Dibujas una nube negra.", fondo: "mesa", sfx: [["cera", 0.2, 0.7]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.1),
  dibujar(c) {
    const k = c.in(0.1, 1.4, "lin");
    let s = `<g filter="url(#sombraG)">` + S.rect(460, 140, 1000, 760, "#fffdf6", 6, TINTA, 5) + `</g>`;
    s += S.texto(960, 230, "MI FAMILIA", 64, "#3a6fd1", { fuente: "Rotulador" });
    s += S.op(G.nubeNegra(960, 560, 1.6 * Math.max(0.2, k), c.t), U.clamp(k * 2));
    s += S.rect(1230, 760, 160, 30, "#222", 12, TINTA, 4, `transform="rotate(-30 1310 775)"`);
    return s;
  },
});
add({
  voz: "La profesora llama a casa.", fondo: "clase", sfx: [["telefono", 0.3, 0.6]],
  cam: CAM(1250, 500, 1.6, 1250, 480, 1.7),
  dibujar(c) {
    return P.persona({ x: 1300, y: SUELO, t: c.t, id: "profe", prop: "adulta", peinado: "coleta", pelo: "#a0522d", camisa: "#6aa86a", vestido: true, gafas: true, pose: "pensando", cara: { boca: "o", sudor: true } }) +
      telefono(1350, 560, 1) + G.bocadillo(1560, 330, ["¿Señora?", "Tenemos que hablar."], c.pop(0.6), { tam: 40, cola: [-140, 90], de: "profe" });
  },
});
add({
  voz: "A los ocho, en tu cumpleaños, todos cantan.", fondo: "cumple", sfx: [["cumple", 0.2, 0.45]],
  cam: CAM(960, 560, 1.0, 960, 540, 1.06),
  dibujar(c) {
    let s = "";
    const cols = ["#f2b134", "#8fd3ff", "#ff8fb8", "#b3f28c"];
    for (let i = 0; i < 4; i++) s += NINO(c, { x: 300 + i * 440 - (i > 1 ? 0 : 0), y: SUELO, camisa: cols[i], peinado: i % 2 ? "coleta" : "corto", lleva: "globo", colorGlobo: cols[(i + 2) % 4], pose: "saluda", cara: { boca: "abierta" } });
    s += mesaCumple(960, SUELO - 10) + G.etiqueta(960, 470, "8 AÑOS", c.pop(0.3), { fondo: "#ffd23f", tam: 40 });
    for (let i = 0; i < 3; i++) s += S.op(S.texto(400 + i * 520, 380 + Math.sin(c.t * 3 + i) * 20, "♪", 70, "#ff6f91", { borde: TINTA, bordeAncho: 5 }), 0.9);
    return s;
  },
});
add({
  voz: "Tú esperas debajo de la mesa a que se acabe.", fondo: "cumple",
  cam: CAM(960, 780, 1.72, 960, 785, 1.84),
  dibujar(c) {
    const ojos = S.g(S.elip(-24, 0, 14, 10, "#fff", TINTA, 4) + S.elip(24, 0, 14, 10, "#fff", TINTA, 4) + S.circ(-20 + Math.sin(c.t) * 4, 2, 5, TINTA) + S.circ(28 + Math.sin(c.t) * 4, 2, 5, TINTA) +
      S.path("M-40,-14 l30,6 M40,-14 l-30,6", "none", TINTA, 5), `translate(960,880)`, `class="cabeza"`);
    return S.rect(700, 770, 520, 200, "#2a1830", 0, "none", 0, `opacity="0.85"`) + S.g(ojos, "", `data-pj="ojos"`) + mesaCumple(960, SUELO - 10) + G.etiqueta(960, 760, "TÚ", c.pop(0.8), { tam: 40, flecha: 30, de: "ojos" });
  },
});
add({
  voz: "A los doce descubres la música triste,", fondo: "cuarto", fv: { lluvia: true }, sfx: [["vinilo", 0.2, 0.5]],
  cam: CAM(900, 580, 1.15, 900, 560, 1.22),
  dibujar(c) {
    return ED(c, { x: 840, y: SUELO, edad: "doce", cascos: true, pose: "bolsillos", cara: { boca: "plana", parpado: 0.6 }, cabezaRot: Math.sin(c.t * 2) * 4 }) + notasMusica(c, 960, 520) + G.etiqueta(840, 380, "12 AÑOS", c.pop(0.3), { flecha: 24, tam: 40, de: "edgar" });
  },
});
add({
  voz: "y por fin alguien te entiende.", fondo: "cuarto", fv: { lluvia: true },
  cam: CAM(840, 520, 1.6, 840, 500, 1.75),
  dibujar(c) { return ED(c, { x: 840, y: SUELO, edad: "doce", cascos: true, pose: "bolsillos", cara: { boca: "sonrisaLeve", parpado: 0.7, rubor: true } }) + notasMusica(c, 960, 520) + corazones(c, 980, 520); },
});
add({
  voz: "Ese alguien es un cantante que no sabe que existes.", fondo: "cuarto", fv: { lluvia: true },
  cam: CAM(580, 230, 2.4, 580, 230, 2.7),
  dibujar(c) { return G.etiqueta(720, 150, "NO SABE QUE EXISTES", c.pop("@existes"), { tam: 22, fondo: "#ffd23f", rot: 6 }); },
});
add({
  fondo: "cuarto", fv: { lluvia: true }, dur: 6.2, sfx: [["pop", 0.5, 0.5], ["pop", 1.4, 0.5], ["pop", 2.3, 0.5], ["pop", 3.2, 0.5], ["pop", 4.1, 0.5]],
  cam: CAM(960, 540, 1.1, 960, 560, 1.2),
  dibujar(c) {
    return S.rect(-300, -300, W + 600, H + 600, "#000", 0, "none", 0, `opacity="0.35"`) +
      G.lista(960, 560, "Cosas que odias", [{ t: "los lunes", at: 0.5 }, { t: "el sol", at: 1.4 }, { t: "los cumpleaños", at: 2.3 }, { t: "que te digan que sonrías", at: 3.2 }, { t: "los otros lunes", at: 4.1 }], c, 0.5, 0.9, { w: 760 });
  },
});
add({
  voz: "Tu madre lo tiene claro: «Es una etapa».", fondo: "cocina",
  cam: CAM(960, 560, 1.05, 960, 540, 1.12),
  dibujar(c) {
    return MAD(c, { x: 1200, y: SUELO, pose: "senala", flip: true, cara: { boca: "sonrisa" } }) + ED(c, { x: 700, y: SUELO, edad: "doce", cascos: true, pose: "bolsillos", cara: { boca: "plana", parpado: 0.6 } }) +
      G.bocadillo(1300, 300, ["Es una etapa."], c.pop("@etapa-0.4"), { cola: [-60, 100], de: "madre" });
  },
});
add({
  voz: "Te lo dice a los doce.", fondo: "cocina", cam: CAM(1150, 560, 1.6, 1150, 560, 1.7),
  dibujar(c) { return MAD(c, { x: 1200, y: SUELO, pose: "senala", flip: true, cara: { boca: "sonrisa" } }) + G.bocadillo(1450, 260, ["Es una etapa."], 1, { cola: [-60, 100] }) + G.etiqueta(900, 300, "12", c.pop("@doce"), { tam: 60 }); },
});
add({
  voz: "Te lo dice a los trece.", fondo: "cocina", fv: { atardecer: true }, cam: CAM(1150, 560, 1.6, 1150, 560, 1.7),
  dibujar(c) { return MAD(c, { x: 1200, y: SUELO, pose: "hombros", flip: true, cara: { boca: "sonrisaLeve" } }) + G.bocadillo(1450, 260, ["Es una etapa."], 1, { cola: [-60, 100] }) + G.etiqueta(900, 300, "13", c.pop("@trece"), { tam: 60 }); },
});
add({
  voz: "A los catorce ya lo tiene impreso en una taza.", fondo: "cocina", sfx: [["ding", "@taza", 0.8]],
  cam: { de: [1150, 560, 1.4], a: [1090, 500, 2.4], desde: "@impreso-0.3", hasta: "@taza+0.4", ease: "inOut" },
  dibujar(c) { return MAD(c, { x: 1200, y: SUELO, pose: "saluda", lleva: "taza", flip: true, cara: { boca: "sonrisa" } }) + G.etiqueta(900, 300, "14", c.pop("@catorce"), { tam: 60 }); },
});

// ---------------------------------------------------------------- CAPÍTULO II
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", musica: "alegre", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO II", "El peor empleo del mundo"); } });
add({
  voz: "Un día necesitas dinero. No mucho: lo justo para no pedírselo a nadie.", trans: "fundido", sfx: [["pop", "@nadie", 0.6]],
  cam: CAM(960, 540, 1.0, 1080, 560, 1.2),
  dibujar(c) { return G.mapa(c, c.in("@justo", 0.8, "lin")); },
});
add({
  voz: "Y ves un cartel: «Se busca personal. Ambiente alegre».", fondo: "fachada", trans: "barrido",
  cam: CAM(960, 540, 1.0, 1060, 505, 1.08),
  dibujar(c) {
    return G.cartel(1260, 560, ["SE BUSCA", "PERSONAL", ["Ambiente alegre", 44, "#c8323c", "Mano"]], { w: 360, h: 300, s: 0.75, rot: 3 }) +
      EDB(c, { bufanda: false, x: 760, y: 1000, pose: "bolsillos", cara: { boca: "plana", mirada: [1, 0], parpado: 0.5 } });
  },
});
add({
  voz: "Lo de alegre casi te hace dar media vuelta.", fondo: "fachada", sfx: [["whoosh", "@media", 0.5]],
  cam: CAM(900, 600, 1.2, 860, 600, 1.25),
  dibujar(c) {
    const gira = c.ya("@media");
    const x = gira ? 760 - Math.min(1, c.t - c.at("@media")) * 120 : 760;
    return G.cartel(1260, 560, ["SE BUSCA", "PERSONAL", ["Ambiente alegre", 44, "#c8323c", "Mano"]], { w: 360, h: 300, s: 0.75, rot: 3 }) +
      ED(c, { x, y: 1000, flip: gira, andar: gira ? { vel: 0.7 } : null, pose: "bolsillos", cara: { boca: "mueca", parpado: 0.5 } }) + G.etiqueta(1260, 340, "¿ALEGRE?", c.pop("@alegre"), { fondo: "#ff8fb8", tam: 30 });
  },
});
add({
  voz: "Dentro está Griff, el encargado.", fondo: "tienda", trans: "barrido",
  cam: CAM(1100, 560, 1.15, 1100, 540, 1.2),
  dibujar(c) {
    return GRI(c, { x: 1100, y: 800, pose: "cruzados", cara: { boca: "mueca", ceja: 14 } }) + mostrador(1100, SUELO) + registradora(1300, SUELO - 280) +
      G.etiqueta(1100, 220, "GRIFF", c.pop("@griff"), { flecha: 28, tam: 40, de: "griff" }) + G.etiqueta(800, 560, "EL ENCARGADO", c.pop("@encargado"), { tam: 34, fondo: "#ffd23f", rot: -3 });
  },
});
add({
  voz: "Te mira de arriba abajo y te hace una sola pregunta:",
  fondo: "tienda", cam: { de: [700, 380, 2.0], a: [700, 860, 2.0], desde: "@arriba", hasta: "@abajo+0.4", ease: "inOut", fn: (c, x, y, z) => c.ya("@abajo+0.4") ? [U.lerp(x, 700, 1), U.lerp(860, 520, c.entre("@abajo+0.4", "@pregunta")), U.lerp(2.0, 1.4, c.entre("@abajo+0.4", "@pregunta"))] : [x, y, z] },
  dibujar(c) { return ED(c, { x: 700, y: SUELO, pose: "bolsillos", cara: { boca: "plana", parpado: 0.5 } }) + GRI(c, { x: 1250, y: SUELO, flip: true, pose: "pensando", cara: { ceja: 12 } }); },
});
add({
  voz: "«¿Cobrarías poco?»", fondo: "tienda", sfx: [["ding", 0.1, 0.6]],
  cam: CAM(1150, 520, 1.9, 1150, 500, 2.1),
  dibujar(c) { return GRI(c, { x: 1150, y: SUELO, flip: true, pose: "senala", cara: { boca: "dientes", ceja: 10, dorado: true } }) + G.bocadillo(1420, 390, ["¿Cobrarías", "poco?"], c.pop(0.05), { cola: [-130, 80], tam: 40, de: "griff" }); },
});
add({
  voz: "Dices que te da igual todo.", fondo: "tienda",
  cam: CAM(700, 520, 1.8, 700, 500, 1.9),
  dibujar(c) { return ED(c, { x: 700, y: SUELO, pose: "hombros", cara: { boca: "plana", parpado: 0.6 } }) + G.bocadillo(920, 300, ["Me da igual todo."], c.pop("@igual-0.2"), { cola: [-110, 90], de: "edgar" }); },
});
add({
  voz: "Es la mejor respuesta que ha oído en su vida.", fondo: "tienda", sfx: [["brillo", "@mejor", 0.7]],
  cam: CAM(1150, 500, 1.6, 1150, 480, 1.9),
  dibujar(c) { return GRI(c, { x: 1150, y: SUELO, flip: true, pose: "victoria", cara: { boca: "sonrisa", dorado: true } }) + chispas(c, 1150, 450, 200) + G.titular(1150, 330, "¡LA MEJOR!", c.pop("@mejor"), { tam: 80, color: "#ffd23f" }); },
});
add({
  voz: "Contratado.", fondo: "mesa", dur: 3.4, sfx: [["sello", 1.2, 1]],
  cam: CAM(960, 540, 1.0, 960, 556, 1.06),
  dibujar(c) { c.temblor(1.2, 0.35, 14); return G.contrato(c, c.in(1.2, 0.25, "lin")); },
});
add({
  voz: "Allí también trabaja Colette.", fondo: "tienda", trans: "barrido", musica: "alegre",
  cam: CAM(960, 560, 1.1, 1000, 540, 1.16),
  dibujar(c) {
    const ent = c.in(0, 0.9);
    return ED(c, { x: 620, y: SUELO, pose: "bolsillos", cara: { boca: "plana", parpado: 0.5, mirada: [1, 0] } }) +
      COL(c, { x: 1500 - 300 * ent, y: SUELO, flip: true, andar: ent < 1 ? { vel: 1.2 } : null, pose: "saluda", cara: { boca: "sonrisa" } }) + G.etiqueta(1200, 300, "COLETTE", c.pop("@colette"), { flecha: 28, fondo: "#ff8fb8", tam: 40, de: "colette" });
  },
});
add({
  voz: "Colette está contenta. Todo el rato. Sin motivo.", fondo: "tienda",
  cam: CAM(1200, 500, 1.6, 1200, 480, 1.75),
  dibujar(c) { const b = Math.abs(Math.sin(c.t * 5)) * 30; return COL(c, { x: 1200, y: SUELO - b, flip: true, pose: "victoria", cara: { boca: "sonrisa" } }) + chispas(c, 1200, 450, 220, "#ffd6e5") + G.etiqueta(1450, 250, "SIN MOTIVO", c.pop("@motivo"), { tam: 26, rot: 8 }); },
});
add({
  voz: "Colecciona recuerdos, apunta cosas en su álbum y quiere ser tu amiga.", fondo: "tienda",
  cam: CAM(960, 560, 1.15, 960, 540, 1.2),
  dibujar(c) {
    return ED(c, { x: 680, y: SUELO, pose: "cruzados", cara: { boca: "plana", parpado: 0.5, mirada: [1, 0], sudor: c.ya("@amiga") } }) + COL(c, { x: 1150, y: SUELO, flip: true, pose: "abrazaAlbum", album: true, cara: { boca: "sonrisa" } }) +
      G.etiqueta(1150, 600, "ÁLBUM", c.pop("@album"), { tam: 24, fondo: "#ff8fb8", rot: -6 }) + G.bocadillo(1350, 280, ["¿Amigos?"], c.pop("@amiga"), { cola: [-110, 90], de: "colette" }) + (c.ya("@amiga") ? corazones(c, 1150, 400) : "");
  },
});
add({
  voz: "Intentas tres técnicas para que no te hable:", fondo: "papel", trans: "pagina", sfx: [["pop", "@tres", 0.6]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) { return G.titular(960, 420, "TÉCNICAS ANTI-COLETTE", c.pop("@tecnicas"), { tam: 130, color: "#c8323c", borde: "#fff" }) + G.titular(960, 600, "(3)", c.pop("@tres"), { tam: 80, color: "#2c2218", borde: "#f1e6cf" }); },
});
add({
  voz: "auriculares,", fondo: "tienda", cam: CAM(900, 520, 1.5, 900, 520, 1.55), sfx: [["pop", 0.1, 0.6]],
  dibujar(c) { return ED(c, { x: 700, y: SUELO, cascos: true, pose: "bolsillos", cara: { boca: "plana", parpado: 0.7 } }) + COL(c, { x: 1060, y: SUELO, flip: true, pose: "saluda", cara: { boca: "abierta" } }) + G.bocadillo(1150, 260, ["¿Qué escuchas?"], c.pop(0.3), { cola: [-60, 90], tam: 38, de: "colette" }) + G.etiqueta(700, 260, "1", c.pop(0.05), { tam: 56, fondo: "#ffd23f" }); },
});
add({
  voz: "mirada fija,", fondo: "tienda", cam: CAM(880, 460, 2.0, 880, 460, 2.1), sfx: [["pop", 0.1, 0.6]],
  dibujar(c) { return ED(c, { x: 700, y: SUELO, pose: "cruzados", cara: { boca: "plana", parpado: 0, ceja: 20, mirada: [1, 0] } }) + COL(c, { x: 1060, y: SUELO, flip: true, pose: "abrazaAlbum", album: true, cara: { boca: "sonrisa", mirada: [-1, 0] } }) + G.etiqueta(700, 330, "2", c.pop(0.05), { tam: 56, fondo: "#ffd23f" }); },
});
add({
  voz: "y esconderte en el almacén.", fondo: "almacen", cam: CAM(960, 600, 1.3, 960, 600, 1.35), sfx: [["pop", 0.1, 0.6]],
  dibujar(c) { return ED(c, { x: 900, y: 990, pose: "agachado", cara: { boca: "plana", mirada: [-1, 0] } }) + G.caja(1000, 1000, 0.9) + G.caja(760, 1000, 0.8, { rot: -4 }) + G.etiqueta(900, 420, "3", c.pop(0.05), { tam: 56, fondo: "#ffd23f" }); },
});
add({
  voz: "Ninguna funciona.", fondo: "almacen", cam: CAM(960, 600, 1.35, 960, 600, 1.4), sfx: [["error", 0.15, 0.8]],
  dibujar(c) { return ED(c, { x: 900, y: 990, pose: "agachado", cara: { boca: "plana", mirada: [-1, 0] } }) + G.caja(1000, 1000, 0.9) + G.caja(760, 1000, 0.8, { rot: -4 }) + G.pop(960, 480, c.pop(0.1), S.texto(0, 120, "✗", 400, "#c8323c", { borde: "#fff", bordeAncho: 16 })); },
});
add({
  voz: "En el almacén ya estaba ella.", fondo: "almacen", sfx: [["sorpresa", "@ella", 0.8]],
  cam: CAM(960, 560, 1.4, 1060, 560, 1.6),
  dibujar(c) {
    const sube = c.in("@ella-0.3", 0.5, "back");
    return COL(c, { x: 1220, y: 990 + (1 - sube) * 400, pose: "saluda", flip: true, cara: { boca: "sonrisa" } }) + G.caja(1220, 1010, 0.9, { abierta: true }) + G.caja(1000, 1000, 0.9) +
      ED(c, { x: 820, y: 990, pose: c.ya("@ella") ? "asustado" : "agachado", cara: { boca: c.ya("@ella") ? "grito" : "plana", apertura: 1.3 } }) + G.bocadillo(1300, 300, ["¡Hola!"], c.pop("@ella"), { cola: [-80, 100], de: "colette" });
  },
});

// ---------------------------------------------------------------- CAPÍTULO III
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", musica: "misterio", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO III", "La bufanda"); } });
add({
  voz: "Un viernes te mandan ordenar las cajas que nadie ha abierto en años.", fondo: "almacen", trans: "fundido",
  cam: CAM(960, 560, 1.0, 1100, 600, 1.15),
  dibujar(c) {
    return G.caja(420, 1000, 0.8) + G.caja(560, 860, 0.7, { rot: 6 }) + G.caja(1500, 1000, 0.9, { texto: "NO VENDER" }) + ED(c, { x: 900, y: 990, pose: "carga", cara: { boca: "plana", parpado: 0.6 } }) +
      G.caja(900, 790, 0.5) + G.etiqueta(1500, 760, "AÑOS SIN ABRIR", c.pop("@anos"), { tam: 22, rot: -4 });
  },
});
add({
  voz: "En la última hay una bufanda.", fondo: "almacen", sfx: [["magia", "@bufanda", 0.8]],
  cam: CAM(1400, 760, 1.8, 1400, 740, 2.1),
  dibujar(c) {
    const k = c.in("@bufanda-0.4", 0.8);
    return S.op(S.circ(1400, 840, 260, "url(#gFoco)"), k * 0.8) + G.caja(1400, 1000, 0.9, { texto: "NO VENDER", abierta: k > 0.1 }) +
      S.g(S.path(S.suave([[-90, 0], [-40, -30 - k * 30], [20, -10], [70, -40 - k * 20], [110, -10]]), "none", TINTA, 44) +
        S.path(S.suave([[-90, 0], [-40, -30 - k * 30], [20, -10], [70, -40 - k * 20], [110, -10]]), "none", C_EDGAR.bufanda, 30) +
        `<path d="${S.suave([[-90, 0], [-40, -30 - k * 30], [20, -10], [70, -40 - k * 20], [110, -10]])}" fill="none" stroke="${C_EDGAR.bufandaRaya}" stroke-width="30" stroke-dasharray="14 18"/>`, `translate(1400,${U.f(890 - k * 70)})`) + chispas(c, 1400, 800, 160 * k);
  },
});
add({
  voz: "La coges «prestada».", fondo: "almacen", cam: CAM(1100, 560, 1.5, 1100, 540, 1.6),
  dibujar(c) { return ED(c, { x: 1100, y: 990, pose: "saluda", cara: { boca: "plana", parpado: 0.3, mirada: [0.8, -0.8] } }) + G.etiqueta(1300, 280, "«PRESTADA»", c.pop("@prestada"), { fondo: "#ffd23f", rot: -6 }); },
});
add({
  voz: "Sin intención de devolverla, que es la mejor forma de coger algo prestado.", fondo: "almacen",
  cam: CAM(1100, 540, 1.6, 1000, 520, 1.7),
  dibujar(c) { return ED(c, { x: 1100, y: 990, pose: "cruzados", cara: { boca: "sonrisaLeve", parpado: 0.5 } }) + G.etiqueta(800, 300, "DEVOLVER: NO", c.pop("@devolverla"), { tam: 28, fondo: "#ff8fb8", rot: 5 }); },
});
add({
  voz: "Te la pones.", fondo: "almacen", sfx: [["tela", 0.1, 0.8]],
  cam: CAM(1000, 620, 1.9, 1000, 610, 2.0),
  dibujar(c) { return EDB(c, { x: 1000, y: 990, pose: "quieto", cara: { boca: "plana", parpado: 0.4 }, cola: { modo: "cuelga" } }) + c.post(S.rect(0, 0, W, H, "#fff", 0, "none", 0, `opacity="${U.f(1 - c.in(0, 0.35))}"`)); },
});
add({
  voz: "Por primera vez en tu vida algo te abraza y no te molesta.", fondo: "almacen", musica: "emotivo",
  cam: CAM(1000, 620, 2.0, 1000, 600, 2.3),
  dibujar(c) { return EDB(c, { x: 1000, y: 990, pose: "quieto", cara: { boca: "sonrisaLeve", parpado: 0.6, rubor: c.ya("@abraza") }, cola: { modo: "abrazo", obj: [900, 620], k: c.in("@abraza", 0.8) } }) + (c.ya("@molesta") ? corazones(c, 1000, 380) : ""); },
});
add({
  voz: "Entonces la bufanda se mueve sola.", fondo: "almacen", musica: "misterio", sfx: [["magia", "@mueve", 0.7]],
  cam: CAM(1000, 640, 1.7, 1060, 600, 1.9),
  dibujar(c) { const k = c.in("@mueve", 1.2); return EDB(c, { x: 1000, y: 990, pose: "quieto", cara: { boca: "plana", parpado: 0.2 * (1 - k), apertura: 1 + k * 0.4, mirada: [0.8 * k, -0.8 * k] }, cola: { modo: "alerta", k } }); },
});
add({
  fondo: "liso", fv: { color: "#141118" }, dur: 2.4, musica: "ninguna", trans: "fundido", sfx: [["pop", 0.3, 1]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.08),
  dibujar(c) { return G.interrogacion(960, 340, c.pop(0.3, 0.5)); },
});
add({
  voz: "Piensas que es el cansancio.", fondo: "almacen", musica: "misterio",
  cam: CAM(1000, 620, 1.8, 1000, 610, 1.9),
  dibujar(c) {
    let s = EDB(c, { x: 1000, y: 990, pose: "pensando", cara: { boca: "plana", parpado: 0.7 }, cola: { modo: "cuelga" } });
    for (let i = 0; i < 3; i++) { const k = (c.t * 0.5 + i / 3) % 1; s += S.op(S.texto(1150 + k * 80, 420 - k * 160, "z", 40 + i * 12, "#9a98ff", { fuente: "Lilita", borde: TINTA, bordeAncho: 5 }), Math.sin(k * Math.PI)); }
    return s;
  },
});
add({
  voz: "Hasta que un cliente intenta irse sin pagar,", fondo: "tienda", trans: "barrido", musica: "accion",
  cam: CAM(960, 560, 1.05, 1100, 560, 1.1),
  dibujar(c) {
    const x = 900 + c.t * 260;
    return EDB(c, { x: 500, y: SUELO, pose: "quieto", cara: { boca: "plana", mirada: [1, 0] }, cola: { modo: "alerta" } }) +
      P.persona({ x, y: SUELO, t: c.t, andar: { correr: true }, peinado: "gorra", colorGorra: "#3a6fd1", camisa: "#f2b134", lleva: "peluche", cara: { boca: "sonrisa" } }) + G.etiqueta(x, 300, "SIN PAGAR", c.pop("@pagar"), { tam: 36, fondo: "#ff8fb8", de: "persona" });
  },
});
add({
  voz: "la bufanda lo agarra del tobillo", fondo: "tienda", sfx: [["latigo", "@agarra", 1]],
  cam: CAM(1150, 700, 1.4, 1200, 720, 1.5),
  dibujar(c) {
    const k = c.in("@agarra-0.2", 0.35);
    c.temblor("@agarra", 0.3, 10);
    return EDB(c, { x: 700, y: SUELO, pose: "senala", cara: { boca: "o", apertura: 1.3 }, cola: { modo: "latigo", obj: [U.lerp(900, 1560, k), U.lerp(700, 935, k)], largo: 600 } }) +
      P.persona({ x: 1600, y: SUELO, t: c.t, pose: "cae", peinado: "gorra", colorGorra: "#3a6fd1", camisa: "#f2b134", cara: { boca: "grito" } }) + G.pum(1560, 760, "¡ZAS!", c.in("@agarra", 0.3), { tam: 60 });
  },
});
add({
  voz: "y te lanza a ti por los aires detrás de él.", fondo: "tienda", sfx: [["whoosh", "@lanza", 1], ["grito", "@aires", 0.5]],
  cam: CAM(960, 520, 1.0, 1100, 500, 1.05),
  dibujar(c) {
    const k = c.in("@lanza", 1.4, "inOut");
    const x = U.lerp(500, 1500, k), y = SUELO - Math.sin(k * Math.PI) * 520;
    G.velocidad(c, Math.sin(k * Math.PI));
    return EDB(c, { x, y, pose: "vuela", rot: -20 + k * 60, cara: { boca: "grito", apertura: 1.4 }, cola: { modo: "recto", obj: [x + 360, y - 80], largo: 400 } });
  },
});
add({
  voz: "Acabas de descubrir dos cosas:", fondo: "tienda", sfx: [["golpe", 0.05, 1]],
  cam: CAM(1300, 760, 1.6, 1300, 760, 1.7),
  dibujar(c) { c.temblor(0.05, 0.4, 16); return EDB(c, { x: 1300, y: SUELO, pose: "aterriza", rot: 80, cara: { boca: "ondulada", parpado: 0.6 }, cola: { modo: "cuelga" } }) + estrellitasMareo(c, 1180, 820); },
});
add({
  voz: "que puedes volar un poco", fondo: "papel", trans: "pagina",
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) { return G.titular(960, 420, "1. PUEDES VOLAR", c.pop("@volar"), { tam: 150, color: "#7cc56b" }) + G.titular(960, 600, "(un poco)", c.pop("@poco"), { tam: 80, color: "#fff" }); },
});
add({
  voz: "y que aterrizar no está incluido.", fondo: "papel", sfx: [["error", "@incluido", 0.7]],
  cam: CAM(960, 540, 1.05, 960, 540, 1.1),
  dibujar(c) { return G.titular(960, 380, "1. PUEDES VOLAR", 1, { tam: 130, color: "#7cc56b" }) + G.titular(960, 640, "2. ATERRIZAR: NO INCLUIDO", c.pop("@aterrizar"), { tam: 110, color: "#c8323c" }); },
});

// ---------------------------------------------------------------- CAPÍTULO IV
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", musica: "comica", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO IV", "Problemas de convivencia"); } });
add({
  voz: "La bufanda tiene carácter.", fondo: "almacen", trans: "fundido", sfx: [["pop", 0.4, 0.6]],
  cam: CAM(960, 560, 1.0, 960, 560, 1.06),
  dibujar(c) { return G.marcador(960, 560, "TÚ CONTRA LA BUFANDA", 0, 7, ["Tú", "Bufanda"], c, { kB: c.pop(0.4) }); },
});
add({
  voz: "Si haces algo bien, te ayuda.", fondo: "tienda",
  cam: CAM(960, 520, 1.3, 960, 500, 1.36),
  dibujar(c) { const b = Math.sin(c.t * 3) * 20; return EDB(c, { x: 800, y: SUELO, pose: "carga", cara: { boca: "sonrisaLeve", parpado: 0.4 }, cola: { modo: "objetivo", obj: [1150, 500 + b] } }) + G.caja(800, 770, 0.5) + G.caja(1160, 560 + b, 0.45, { rot: 8 }) + G.etiqueta(1160, 300, "AYUDA", c.pop("@ayuda"), { fondo: "#b3f28c", tam: 28 }); },
});
add({
  voz: "Si pierdes, te da golpes en la cabeza como si fuera un tambor.", fondo: "tienda",
  sfx: [["tambor", "@golpes", 0.9], ["tambor", "@golpes+0.45", 0.9], ["tambor", "@cabeza", 0.9], ["tambor", "@tambor", 0.9], ["tambor", "@tambor+0.45", 0.9]],
  cam: CAM(900, 480, 1.7, 900, 470, 1.8),
  dibujar(c) {
    const tam = Math.max(0, Math.sin(c.t * 2.2 * Math.PI * 2)) * 0.06;
    return EDB(c, { x: 900, y: SUELO, pose: "enfadado", s: 1 - tam * 0.3, cara: { boca: "mueca", parpado: 0.5, ceja: 18 }, cola: { modo: c.ya("@golpes-0.3") ? "golpe" : "cuelga" } }) +
      G.pum(1200, 260, "¡TUM!", c.ya("@golpes") ? 1 : 0, { tam: 56, fondo: "#fff", rot: 8 }) + G.pum(620, 300, "¡TUM!", c.ya("@tambor") ? 1 : 0, { tam: 56, fondo: "#fff", rot: -8 });
  },
});
add({
  voz: "Saluda a los niños cuando tú no quieres.", fondo: "parque", trans: "barrido",
  cam: CAM(960, 600, 1.05, 960, 600, 1.1),
  dibujar(c) {
    return EDB(c, { x: 760, y: 1000, pose: "bolsillos", cara: { boca: "mueca", parpado: 0.5 }, cola: { modo: "saluda" } }) +
      NINO(c, { x: 1200, y: 1000, camisa: "#8fd3ff", lleva: "globo", pose: "saluda", cara: { boca: "sonrisa" } }) + NINO(c, { x: 1400, y: 1000, camisa: "#ffb3c7", peinado: "coleta", pose: "saluda", cara: { boca: "sonrisa" } }) +
      G.etiqueta(760, 390, "NO QUIERES", c.pop("@quieres"), { tam: 36, de: "edgar" });
  },
});
add({
  voz: "Le pone el brazo por encima a Colette cuando tú no quieres.", fondo: "tienda",
  cam: CAM(960, 520, 1.35, 960, 500, 1.4),
  dibujar(c) {
    const k = c.in("@brazo", 0.8);
    return COL(c, { x: 1180, y: SUELO, flip: true, pose: "abrazaAlbum", album: true, cara: { boca: "sonrisa", rubor: true } }) +
      EDB(c, { x: 760, y: SUELO, pose: "cruzados", cara: { boca: "o", sudor: true, apertura: 1.2 }, cola: { modo: "abrazo", obj: [1210, 520], k, delante: true, largo: 480 } }) + (k > 0.8 ? corazones(c, 1180, 420) : "");
  },
});
add({
  voz: "Intentas meterla en la lavadora.", fondo: "cocina", trans: "barrido", sfx: [["lavadora", 0.3, 0.8]],
  cam: CAM(1000, 620, 1.3, 1050, 640, 1.38),
  dibujar(c) { return ED(c, { x: 700, y: SUELO, pose: "senala", cara: { boca: "sonrisaLeve", ceja: 16 } }) + G.lavadora(1200, SUELO, 1, c.t, c.in(0.6, 0.5)); },
});
add({
  voz: "No se habla del incidente de la lavadora.", fondo: "oscuro", fv: { foco: 0.2 }, trans: "fundido", sfx: [["sello", "@incidente", 0.9]],
  cam: CAM(960, 560, 1.1, 960, 540, 1.16),
  dibujar(c) {
    let s = G.lavadora(960, 860, 1.2, c.t * 0.2, 0.3);
    for (let i = 0; i < 4; i++) { const k = (c.t * 0.4 + i / 4) % 1; s += S.op(S.circ(900 + i * 40 + Math.sin(k * 6) * 30, 400 - k * 300, 40 + k * 60, "#555"), (1 - k) * 0.6); }
    s += G.pop(960, 640, E.out(c.in("@incidente", 0.3)), S.rect(-430, -80, 860, 160, "none", 16, "#c8323c", 12) + S.texto(0, 32, "CLASIFICADO", 110, "#c8323c", { fuente: "Lilita" }), -10);
    return s;
  },
});
add({
  voz: "Pero pasa algo raro.", fondo: "tienda", musica: "suave", trans: "fundido",
  cam: CAM(960, 560, 1.0, 960, 540, 1.08),
  dibujar(c) { return EDB(c, { x: 700, y: SUELO, pose: "quieto", cara: { boca: "plana", parpado: 0.3 }, cola: { modo: "cuelga" } }) + COL(c, { x: 1200, y: SUELO, flip: true, pose: "abrazaAlbum", album: true, cara: { boca: "sonrisa" } }); },
});
add({
  voz: "Las cajas pesan menos.", fondo: "almacen",
  cam: CAM(960, 560, 1.2, 960, 540, 1.25),
  dibujar(c) { const b = Math.sin(c.t * 4) * 10; return EDB(c, { x: 800, y: 990, pose: "carga", cara: { boca: "sonrisaLeve", parpado: 0.5 }, cola: { modo: "objetivo", obj: [1150, 640 + b] } }) + G.caja(800, 800, 0.45) + G.caja(1160, 900 + b, 0.5) + G.caja(1160, 790 + b, 0.42, { rot: 6 }) + G.caja(1160, 700 + b, 0.36, { rot: -4 }) + G.etiqueta(1160, 420, "LIGERAS", c.pop("@menos"), { tam: 26, fondo: "#b3f28c" }); },
});
add({
  voz: "Las horas van más rápido.", fondo: "liso", fv: { color: "#2b2440" },
  cam: CAM(960, 540, 1.0, 960, 540, 1.08), sfx: [["tictac", 0.1, 0.6]],
  dibujar(c) { const tt = c.t * 180; return G.reloj(960, 540, ((9 + Math.floor(tt / 60)) % 12) || 12, Math.floor(tt) % 60, { s: 1.4, color: "#7cff9a" }); },
});
add({
  voz: "Colette te cuenta sus cosas y, sin darte cuenta, contestas con más de una palabra.", fondo: "tienda",
  cam: CAM(960, 520, 1.3, 960, 500, 1.35),
  dibujar(c) {
    return EDB(c, { x: 720, y: SUELO, pose: "relajado", cara: { boca: "plana", parpado: 0.3, mirada: [1, 0] }, cola: { modo: "cuelga" } }) + COL(c, { x: 1180, y: SUELO, flip: true, pose: "saluda", cara: { boca: "abierta" } }) +
      G.bocadillo(1360, 250, ["…y entonces el gato", "se subió a la noria…"], c.pop(0.2), { cola: [-120, 90], tam: 36, de: "colette" }) + G.bocadillo(560, 300, ["Mm."], c.pop("@contestas"), { cola: [100, 100], de: "edgar" });
  },
});
add({
  voz: "Con dos.", fondo: "tienda", cam: CAM(720, 480, 1.8, 720, 470, 1.85),
  dibujar(c) { return EDB(c, { x: 720, y: SUELO, pose: "relajado", cara: { boca: "plana", parpado: 0.2 }, cola: { modo: "cuelga" } }) + G.bocadillo(940, 280, ["Ya, claro."], c.pop(0.1), { cola: [-100, 100], de: "edgar" }); },
});
add({
  voz: "A veces tres.", fondo: "tienda", cam: CAM(960, 500, 1.4, 960, 490, 1.45), sfx: [["brillo", "@tres", 0.6]],
  dibujar(c) {
    return EDB(c, { x: 720, y: SUELO, pose: "relajado", cara: { boca: "sonrisaLeve", parpado: 0.2 }, cola: { modo: "saluda" } }) + COL(c, { x: 1180, y: SUELO - Math.abs(Math.sin(c.t * 6)) * 30, flip: true, pose: "victoria", cara: { boca: "sonrisa" } }) +
      G.bocadillo(720, 250, ["No está mal."], c.pop(0.1), { cola: [-20, 110], de: "edgar" }) + chispas(c, 1180, 450, 200, "#ffd6e5");
  },
});
add({
  voz: "¿Qué personaje debería nacer ahora? Escríbelo abajo.", fondo: "calle", fv: { atardecer: true }, min: 6.2, tras: 0.2, trans: "zoom", musica: "pausa",
  cam: CAM(960, 540, 1.0, 960, 540, 1.04), sfx: [["ding", 0.2, 0.7]],
  dibujar(c) {
    const cuenta = Math.max(0, Math.ceil(5 - Math.max(0, c.t - 0.8)));
    return S.rect(-300, -300, W + 600, H + 600, "#000", 0, "none", 0, `opacity="0.45"`) + S.g(G.comentarios(c, c.in(0.3, 3.5, "lin"), { cuenta }), `translate(960,540) scale(${U.f(0.94 + c.pop(0.1) * 0.06)})`);
  },
});

// ---------------------------------------------------------------- CAPÍTULO V
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", musica: "tension", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO V", "La noche de la alarma"); } });
add({
  voz: "Griff os obliga a hacer inventario de noche.", fondo: "tienda", fv: { noche: true }, trans: "fundido",
  cam: CAM(960, 560, 1.05, 1000, 540, 1.1),
  dibujar(c) {
    return G.cartel(1000, 340, ["INVENTARIO", "NOCTURNO"], { w: 420, h: 230, s: 0.8, rot: -3 }) + G.reloj(1560, 240, 2, 55, { s: 0.6 }) +
      EDB(c, { x: 640, y: SUELO, pose: "carga", cara: { boca: "plana", parpado: 0.7 }, cola: { modo: "cuelga" } }) + G.caja(640, 760, 0.5) + COL(c, { x: 1350, y: SUELO, flip: true, pose: "abrazaAlbum", album: true, cara: { boca: "sonrisaLeve", parpado: 0.4 } });
  },
});
add({
  voz: "Sin cobrar, claro. Lo llama «experiencia».", fondo: "tienda", fv: { noche: true },
  cam: CAM(1100, 500, 1.6, 1100, 480, 1.7),
  dibujar(c) { return GRI(c, { x: 1100, y: SUELO, pose: "victoria", flip: true, cara: { boca: "sonrisa", dorado: true } }) + G.bocadillo(1340, 250, ["¡Es experiencia!"], c.pop("@experiencia-0.3"), { cola: [-100, 100], de: "griff" }) + G.etiqueta(840, 320, "SUELDO: 0", c.pop("@cobrar"), { fondo: "#ff8fb8", rot: -6, tam: 28 }); },
});
add({
  voz: "A las tres suena la alarma.", fondo: "tienda", fv: { noche: true, alarma: true }, sfx: [["alarma", "@alarma-0.1", 1]],
  cam: CAM(960, 400, 1.4, 960, 420, 1.2),
  dibujar(c) { const m = c.ya("@tres") ? 0 : 59, h = c.ya("@tres") ? 3 : 2; if (c.ya("@alarma-0.1")) G.alarma(c); return G.reloj(960, 400, h, m, { s: 1.3 }); },
});
add({
  voz: "Han entrado a robar la caja.", fondo: "tienda", fv: { noche: true, alarma: true },
  cam: CAM(1150, 560, 1.25, 1200, 540, 1.3),
  dibujar(c) {
    G.alarma(c, 0.8);
    return mostrador(1200, SUELO) + registradora(1300, SUELO - 280, true) + LADRON(c, { x: 1000, y: SUELO, pose: "senala", lleva: "saco" }) + LADRON(c, { x: 1500, y: SUELO, flip: true, pose: "carga", cara: { mirada: [-0.8, 0] } }) +
      G.etiqueta(1250, 260, "LADRONES", c.pop("@robar"), { fondo: "#ff8fb8" });
  },
});
add({
  voz: "Griff se esconde debajo del mostrador para proteger lo más importante:", fondo: "tienda", fv: { noche: true, alarma: true },
  cam: CAM(1100, 760, 1.7, 1100, 780, 1.8),
  dibujar(c) {
    G.alarma(c, 0.6);
    const baja = c.in("@esconde", 0.5);
    return tras(GRI(c, { x: 1100, y: SUELO + baja * 45, pose: "asustado", cara: { boca: "grito", sudor: true } })) + mostrador(1100, SUELO);
  },
});
add({
  voz: "a Griff.", fondo: "tienda", fv: { noche: true, alarma: true }, sfx: [["pop", 0.1, 0.8]],
  cam: CAM(1100, 760, 1.8, 1100, 760, 1.9),
  dibujar(c) { G.alarma(c, 0.6); return tras(GRI(c, { x: 1100, y: SUELO + 45, pose: "asustado", cara: { boca: "grito", sudor: true } })) + mostrador(1100, SUELO) + G.etiqueta(1100, 560, "LO MÁS IMPORTANTE", c.pop(0.1), { fondo: "#ffd23f", tam: 36, flecha: 30, de: "griff" }); },
});
add({
  voz: "Podrías irte. La puerta está ahí.", fondo: "tienda", fv: { noche: true, alarma: true },
  cam: CAM(900, 560, 1.2, 1100, 540, 1.25),
  dibujar(c) { G.alarma(c, 0.5); return puerta(1400, SUELO - 120, true, c.in("@puerta", 0.6) * 0.7) + EDB(c, { x: 800, y: SUELO, pose: "quieto", cara: { boca: "plana", mirada: [1, 0] }, cola: { modo: "cuelga" } }); },
});
add({
  voz: "Este trabajo lo odias, a tu jefe también, y nadie te paga por valiente.", fondo: "tienda", fv: { noche: true, alarma: true },
  cam: CAM(1100, 540, 1.25, 1250, 540, 1.35),
  dibujar(c) {
    G.alarma(c, 0.5);
    const x = 800 + c.entre(0, "fin", "inOut") * 380;
    return puerta(1400, SUELO - 120, true, 0.5) + EDB(c, { x, y: SUELO, andar: { vel: 0.6 }, cara: { boca: "plana", parpado: 0.4 }, cola: { modo: "cuelga" } }) +
      G.etiqueta(600, 260, "✓ ODIAS EL TRABAJO", c.pop("@odias"), { tam: 24 }) + G.etiqueta(600, 340, "✓ ODIAS A TU JEFE", c.pop("@jefe"), { tam: 24 }) + G.etiqueta(600, 420, "✓ SUELDO DE VALIENTE: 0", c.pop("@valiente"), { tam: 24 });
  },
});
add({
  voz: "Entonces oyes a Colette.", fondo: "tienda", fv: { noche: true, alarma: true }, sfx: [["grito", "@colette", 0.4]],
  cam: CAM(1180, 480, 1.9, 1180, 460, 2.1),
  dibujar(c) { G.alarma(c, 0.4); return puerta(1400, SUELO - 120, true, 0.5) + EDB(c, { x: 1180, y: SUELO, flip: c.ya("@oyes+0.3"), pose: "quieto", cara: { boca: "o", apertura: 1.3 }, cola: { modo: "alerta" } }); },
});
add({
  voz: "Está sola al fondo, abrazada a su álbum.", fondo: "tienda", fv: { noche: true, alarma: true }, musica: "triste",
  cam: CAM(500, 580, 1.4, 520, 600, 1.55),
  dibujar(c) {
    G.alarma(c, 0.4);
    return COL(c, { x: 420, y: SUELO, pose: "abrazaAlbum", album: true, cara: { boca: "triste", lagrima: true, mirada: [1, 0] } }) + LADRON(c, { x: 820 - c.t * 30, y: SUELO, flip: true, pose: "senala", cara: { mirada: [-1, 0] } });
  },
});
add({
  fondo: "tienda", fv: { noche: true, alarma: true }, dur: 3.4, musica: "ninguna", sfx: [["congelar", 0.05, 1]],
  cam: CAM(900, 560, 1.15, 900, 560, 1.2),
  dibujar(c) {
    return COL(c, { x: 420, y: SUELO, pose: "abrazaAlbum", album: true, cara: { boca: "triste", lagrima: true, mirada: [1, 0] } }) + LADRON(c, { x: 760, y: SUELO, flip: true, pose: "senala" }) +
      EDB(c, { x: 1350, y: SUELO, flip: true, t: 0, pose: "enfadado", cara: { boca: "plana", ceja: 22 }, cola: { modo: "alerta" } }) + G.congelado(c, "Y aquí se te acaba la etapa.", c.in(0.2, 0.5));
  },
});
add({
  voz: "No lo piensas. La bufanda tampoco.", fondo: "tienda", fv: { noche: true, alarma: true }, musica: "accion",
  cam: CAM(1320, 600, 2.1, 1320, 590, 2.35), sfx: [["golpe", "@tampoco", 0.7]],
  dibujar(c) { G.alarma(c, 0.5); return EDB(c, { x: 1350, y: SUELO, flip: true, pose: "enfadado", cara: { boca: "dientes", ceja: 26 }, cola: { modo: c.ya("@bufanda") ? "puño" : "alerta" } }); },
});
add({
  voz: "Saltas por encima de tres estanterías,", fondo: "tienda", fv: { noche: true, alarma: true }, sfx: [["whoosh", 0.1, 1], ["golpe", "@tres", 0.5]],
  cam: CAM(1100, 500, 1.0, 800, 500, 1.0),
  dibujar(c) {
    G.alarma(c, 0.4);
    const k = c.entre(0.1, "vozfin", "inOut");
    const x = U.lerp(1600, 500, k), y = SUELO - 120 - Math.abs(Math.sin(k * Math.PI * 1.5)) * 260;
    G.velocidad(c, 1);
    let s = estanteria(1300, SUELO) + estanteria(1000, SUELO, 0, 1) + estanteria(700, SUELO, 0, 2);
    s += EDB(c, { x, y, flip: true, pose: "vuelaSuper", rot: 0, cara: { boca: "grito", ceja: 20 }, cola: { modo: "recto", obj: [x + 420, y - 120], largo: 420 } });
    ["1", "2", "3"].forEach((n, i) => { s += G.etiqueta(1300 - i * 300, 420, n, c.pop(0.4 + i * 0.5), { tam: 50, fondo: "#ffd23f" }); });
    return s;
  },
});
add({
  voz: "tiras la torre de peluches,", fondo: "tienda", fv: { noche: true, alarma: true }, sfx: [["caida", 0.2, 0.9]],
  cam: CAM(960, 600, 1.2, 960, 620, 1.25),
  dibujar(c) {
    G.alarma(c, 0.4);
    let s = "";
    for (let i = 0; i < 14; i++) {
      const k = c.in(0.2 + (i % 5) * 0.05, 1.1, "in");
      const x0 = 900 + (i % 3) * 70, y0 = 960 - Math.floor(i / 3) * 80;
      s += peluche(x0 + (U.azar(i) - 0.5) * 700 * k, y0 + k * (1000 - y0) * 0.9 - Math.sin(k * Math.PI) * 200, 0.6, ["#ffb3c7", "#ffd23f", "#8fd3ff", "#b3f28c"][i % 4], k * 360 * (U.azar(i + 3) - 0.5));
    }
    return s + G.pum(1400, 360, "¡CATAPLOF!", c.in(0.25, 0.3), { tam: 54 });
  },
});
add({
  voz: "rompes el escaparate", fondo: "tienda", fv: { noche: true, alarma: true, escaparateRoto: true }, sfx: [["cristal", 0.15, 1]],
  cam: CAM(1630, 360, 1.6, 1600, 400, 1.5),
  dibujar(c) { c.temblor(0.15, 0.35, 16); return G.cristales(1630, 310, c.in(0.15, 1.2, "out")) + G.pum(1500, 220, "¡CRASH!", c.in(0.15, 0.3), { tam: 60 }); },
});
add({
  voz: "y caes justo delante de ella. Con muy mala postura, pero delante.", fondo: "tienda", fv: { noche: true, alarma: true, escaparateRoto: true }, sfx: [["golpe", 0.5, 1]],
  cam: CAM(600, 560, 1.3, 600, 580, 1.4),
  dibujar(c) {
    G.alarma(c, 0.4);
    const k = c.in(0.1, 0.45, "in");
    c.temblor(0.55, 0.35, 14);
    return COL(c, { x: 360, y: SUELO, pose: "abrazaAlbum", album: true, cara: { boca: "o", apertura: 1.3, mirada: [1, 0] } }) +
      EDB(c, { x: 600, y: SUELO - (1 - k) * 600, flip: true, pose: k < 1 ? "cae" : "aterriza", rot: k < 1 ? 0 : 12, cara: { boca: "ondulada", ceja: 16 }, cola: { modo: "alerta" } }) +
      LADRON(c, { x: 980, y: SUELO, flip: true, pose: "asustado", cara: { mirada: [-1, 0] } }) + G.etiqueta(600, 300, "MALA POSTURA", c.pop("@postura"), { tam: 26, fondo: "#ff8fb8", rot: 5 });
  },
});
add({
  voz: "Los ladrones ven a un adolescente furioso con una prenda de invierno viva.", fondo: "tienda", fv: { noche: true, alarma: true, escaparateRoto: true }, sfx: [["rugido", "@furioso", 0.7]],
  cam: CAM(900, 520, 1.15, 860, 500, 1.3),
  dibujar(c) {
    G.alarma(c, 0.5);
    return EDB(c, { x: 700, y: SUELO, pose: "enfadado", s: 1.08, cara: { boca: "dientes", ceja: 28 }, cola: { modo: "puño", largo: 300 } }) +
      LADRON(c, { x: 1150, y: SUELO, flip: true, pose: "asustado", cara: { mirada: [-1, 0] } }) + LADRON(c, { x: 1420, y: SUELO, flip: true, pose: "manosArriba", lleva: "saco", cara: { mirada: [-1, 0] } }) +
      G.etiqueta(980, 300, "PRENDA DE INVIERNO VIVA", c.pop("@prenda"), { tam: 28, fondo: "#ffd23f", rot: -4 });
  },
});
add({
  voz: "Deciden cambiar de profesión.", fondo: "calle", fv: { noche: true }, trans: "barrido", musica: "comica",
  cam: CAM(960, 560, 1.0, 1100, 560, 1.05),
  dibujar(c) {
    const x = 700 + c.t * 420;
    return LADRON(c, { x, y: 990, andar: { correr: true }, cara: { mirada: [1, 0] } }) + LADRON(c, { x: x - 260, y: 990, andar: { correr: true }, lleva: "peluche" }) +
      farolaCartel(1560, 990, ["SE BUSCA", "FLORISTA"]) + G.etiqueta(1100, 230, "NUEVA VIDA", c.pop("@profesion"), { fondo: "#b3f28c", tam: 40 });
  },
});

// ---------------------------------------------------------------- CAPÍTULO VI
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", musica: "suave", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "CAPÍTULO VI", "La factura"); } });
add({
  voz: "Amanece. Has salvado la tienda, a tu compañera y a tu jefe.", fondo: "tienda", fv: { destrozada: true, escaparateRoto: true }, trans: "fundido", sfx: [["pajaros", 0.1, 0.5]],
  cam: CAM(960, 560, 1.0, 960, 540, 1.08),
  dibujar(c) {
    return estanteria(260, 1010, -40, 1) + peluche(1500, 1000, 0.7, "#8fd3ff", -60) + EDB(c, { x: 820, y: SUELO, pose: "relajado", cara: { boca: "plana", parpado: 0.6 }, cola: { modo: "cuelga" } }) +
      COL(c, { x: 1120, y: SUELO, flip: true, pose: "abrazaAlbum", album: true, cara: { boca: "sonrisa" } }) + G.etiqueta(820, 300, "✓ TIENDA", c.pop("@tienda"), { tam: 24 }) + G.etiqueta(1120, 300, "✓ COMPAÑERA", c.pop("@companera"), { tam: 24 }) + G.etiqueta(1450, 300, "✓ JEFE", c.pop("@jefe"), { tam: 24 });
  },
});
add({
  voz: "Griff sale de debajo del mostrador, mira alrededor y saca la calculadora.", fondo: "tienda", fv: { destrozada: true, escaparateRoto: true }, sfx: [["calculadora", "@calculadora", 0.7]],
  cam: CAM(1100, 600, 1.4, 1100, 560, 1.5),
  dibujar(c) {
    const sube = c.in("@sale", 0.8);
    const mira = c.ya("@alrededor") ? Math.sin((c.t - c.at("@alrededor")) * 4) : 0;
    return tras(GRI(c, { x: 1100, y: SUELO + (1 - sube) * 240, pose: c.ya("@calculadora") ? "quieto" : "relajado", lleva: c.ya("@calculadora") ? "calculadora" : null, calcTexto: "8800", cara: { boca: "mueca", mirada: [mira, 0], ceja: 10 } })) + mostrador(1100, SUELO) +
      G.etiqueta(1380, 380, "8.800", c.pop("@calculadora+0.3"), { tam: 64, fondo: "#ff8fb8", rot: 6 });
  },
});
add({
  voz: "Escaparate, estanterías, cuarenta y dos peluches.", fondo: "oscuro", min: 6.0, trans: "fundido", sfx: [["impresora", 0.1, 0.7]],
  cam: CAM(960, 540, 1.0, 960, 540, 1.02),
  dibujar(c) {
    const items = [["Escaparate", "1.200"], ["Estantería 1", "300"], ["Estantería 2", "300"], ["Estantería 3", "300"], ["Torre de peluches", "50"]];
    for (let i = 1; i <= 42; i++) items.push([`Peluche nº ${i}`, "100"]);
    items.push(["Lavadora (incidente)", "450"], ["Daños morales a Griff", "2.000"]);
    // la factura larga es textura; solo 3 líneas se leen en grande
    const dest = (a, txt, y, col) => G.etiqueta(1510, y, txt, c.pop(a), { tam: 48, fondo: col, rot: -3 });
    return G.factura(c, c.in(0.2, c.d - 0.4, "lin") * 2.2, items, "8.800") +
      dest("@escaparate", "ESCAPARATE: 1.200", 300, "#fff") + dest("@peluches", "42 PELUCHES: 4.200", 470, "#ffd23f") + dest("fin-1.2", "TOTAL: 8.800", 660, "#ff8fb8");
  },
});
add({
  voz: "Vas a trabajar gratis hasta los noventa y tres años.", fondo: "tienda", sfx: [["golpeSuave", "@noventa", 0.8]],
  cam: CAM(900, 500, 1.5, 900, 480, 1.6),
  dibujar(c) {
    return EDB(c, { x: 760, y: SUELO, pose: "relajado", cara: { boca: "plana", parpado: 0.75 }, cola: { modo: "cuelga" } }) + c.pantalla(G.titular(1400, 560, "HASTA LOS 93", c.pop("@noventa"), { tam: 100, color: "#ffd23f", rot: -4 })) +
      c.post(S.op(S.rect(0, 0, W, H, "#5a5a6a", 0, "none", 0, `style="mix-blend-mode:saturation"`), 0.6 * c.in("@noventa", 0.6)));
  },
});
add({
  voz: "Colette te da una página de su álbum.", fondo: "tienda", musica: "emotivo",
  cam: CAM(960, 520, 1.4, 960, 500, 1.5),
  dibujar(c) {
    const k = c.in("@pagina-0.3", 0.8);
    return EDB(c, { x: 760, y: SUELO, pose: "quieto", cara: { boca: "plana", mirada: [1, 0.3] }, cola: { modo: "cuelga" } }) + COL(c, { x: 1160, y: SUELO, flip: true, pose: "senala", cara: { boca: "sonrisa", rubor: true } }) +
      S.g(S.rect(-50, -64, 100, 128, "#fdfcf7", 4, TINTA, 4) + S.rect(-38, -52, 76, 76, "#bfe3f2", 2), `translate(${U.f(U.lerp(1030, 920, k))},580) rotate(${U.f(-8 + k * 12)})`);
  },
});
add({
  voz: "Sales tú, volando fatal, y debajo pone: «Mi mejor amigo».", fondo: "mesa", trans: "fundido",
  cam: CAM(960, 540, 1.0, 960, 560, 1.12),
  dibujar(c) {
    const foto = EDB({ t: 0.4 }, { x: 0, y: 160, s: 0.55, t: 0.4, pose: "vuela", rot: 25, cara: { boca: "grito" }, cola: { modo: "recto", obj: [200, 80] } }) + estrella(-120, -150, 26, "#ffd23f") + estrella(140, -120, 18, "#ff8fb8");
    return G.polaroid(960, 520, -4, foto, c.ya("@mejor-0.2") ? "Mi mejor amigo" : "", 1.3) + (c.ya("@mejor") ? corazones(c, 1300, 400) : "");
  },
});
add({
  voz: "Dices que es una tontería.", fondo: "tienda",
  cam: CAM(860, 500, 1.6, 860, 490, 1.7),
  dibujar(c) { return EDB(c, { x: 760, y: SUELO, pose: "cruzados", cara: { boca: "mueca", parpado: 0.3, mirada: [-1, 0], rubor: true }, cola: { modo: "cuelga" } }) + G.bocadillo(980, 270, ["Qué tontería."], c.pop("@tonteria-0.3"), { cola: [-110, 100], de: "edgar" }); },
});
add({
  voz: "Dices que no lo quieres.", fondo: "tienda",
  cam: CAM(860, 500, 1.7, 860, 490, 1.8),
  dibujar(c) { return EDB(c, { x: 760, y: SUELO, pose: "cruzados", cara: { boca: "mueca", parpado: 0.3, mirada: [-1, 0], rubor: true }, cola: { modo: "cuelga" } }) + G.bocadillo(980, 270, ["No lo quiero."], c.pop("@quieres-0.3"), { cola: [-110, 100], de: "edgar" }); },
});
add({
  voz: "Lo guardas en el bolsillo de dentro.", fondo: "tienda",
  cam: CAM(780, 620, 2.2, 780, 600, 2.4),
  dibujar(c) {
    const k = c.in("@guardas", 0.8);
    return EDB(c, { x: 760, y: SUELO, pose: k < 0.9 ? "pensando" : "quieto", cara: { boca: "sonrisaLeve", parpado: 0.5, rubor: true }, cola: { modo: "saluda", k: k } }) +
      S.op(S.g(S.rect(-30, -38, 60, 76, "#fdfcf7", 4, TINTA, 4), `translate(${U.f(800 - k * 40)},${U.f(640 + k * 30)}) scale(${U.f(1 - k * 0.6)})`), 1 - k);
  },
});

// ---------------------------------------------------------------- FINAL
add({ fondo: "oscuro", dur: 2.6, trans: "fundido", musica: "emotivo", sfx: [["golpeSuave", 0.3, 0.8]], dibujar(c) { return G.capitulo(c, "FINAL", "Es una etapa"); } });
add({
  voz: "Vuelves a casa.", fondo: "calle", fv: { atardecer: true }, trans: "fundido",
  cam: CAM(960, 560, 1.0, 1060, 560, 1.06),
  dibujar(c) { return EDB(c, { x: 600 + c.t * 160, y: 990, andar: { vel: 0.8 }, cara: { boca: "sonrisaLeve", parpado: 0.4 }, cola: { modo: "saluda" } }); },
});
add({
  voz: "Tu madre te pregunta qué tal el trabajo.", fondo: "cocina", fv: { atardecer: true },
  cam: CAM(960, 560, 1.1, 960, 540, 1.16),
  dibujar(c) {
    return mesita(960, SUELO) + taza(960, 740, 0.7, true) + MAD(c, { x: 1300, y: SUELO, flip: true, pose: "quieto", cara: { boca: "sonrisa" } }) +
      EDB(c, { x: 620, y: SUELO, pose: "bolsillos", cara: { boca: "plana", parpado: 0.5 }, cola: { modo: "cuelga" } }) + G.bocadillo(1400, 290, ["¿Qué tal el trabajo?"], c.pop("@pregunta"), { cola: [-80, 100], tam: 40, de: "madre" });
  },
});
add({
  voz: "«Horrible», contestas.", fondo: "cocina", fv: { atardecer: true },
  cam: CAM(680, 480, 1.8, 680, 470, 1.9),
  dibujar(c) { return EDB(c, { x: 620, y: SUELO, pose: "bolsillos", cara: { boca: "plana", parpado: 0.5 }, cola: { modo: "cuelga" } }) + G.bocadillo(860, 270, ["Horrible."], c.pop(0.05), { cola: [-110, 100], de: "edgar" }); },
});
add({
  voz: "Y estás sonriendo.", fondo: "cocina", fv: { atardecer: true }, sfx: [["brillo", "@sonriendo", 0.5]],
  cam: CAM(620, 470, 2.4, 620, 460, 2.8),
  dibujar(c) { return EDB(c, { x: 620, y: SUELO, pose: "bolsillos", cara: { boca: c.ya("@sonriendo-0.2") ? "sonrisa" : "plana", parpado: 0.3, rubor: c.ya("@sonriendo") }, cola: { modo: "saluda" } }); },
});
add({
  voz: "Ella te mira, mira la taza y la guarda en el armario.", fondo: "cocina", fv: { atardecer: true },
  cam: CAM(960, 520, 1.15, 900, 500, 1.2),
  dibujar(c) {
    const coge = c.in("@guarda-0.3", 0.9);
    const mira = c.ya("@taza") ? [-0.6, 0.6] : c.ya("@mira") ? [-1, 0] : [0, 0];
    const tx = U.lerp(960, 430, coge), ty = U.lerp(740, 360, coge);
    let s = mesita(960, SUELO);
    s += MAD(c, { x: U.lerp(1300, 620, c.entre("@taza", "@guarda")), y: SUELO, flip: true, pose: "quieto", cara: { boca: "sonrisaLeve", mirada: mira, lagrima: c.ya("@guarda") } });
    s += S.op(taza(tx, ty, 0.7, true), 1 - c.in("@armario", 0.4));
    s += EDB(c, { x: 1500, y: SUELO, flip: true, pose: "bolsillos", cara: { boca: "sonrisaLeve", parpado: 0.4 }, cola: { modo: "cuelga" } });
    return s;
  },
});
add({
  voz: "La bufanda, por si acaso, se la vuelve a sacar.", fondo: "cocina", fv: { atardecer: true }, sfx: [["pop", "@sacar", 0.8]],
  cam: CAM(700, 420, 1.4, 600, 400, 1.5),
  dibujar(c) {
    const k = c.in("@vuelve-0.4", 1.0);
    const tx = U.lerp(150, 760, c.in("@sacar", 0.8)), ty = U.lerp(250, 300, c.in("@sacar", 0.8));
    return EDB(c, { x: 1100, y: SUELO, flip: true, pose: "bolsillos", cara: { boca: "sonrisaLeve", parpado: 0.4 }, cola: { modo: "objetivo", obj: [c.ya("@sacar") ? tx : 150, c.ya("@sacar") ? ty : 250], k, largo: 900, delante: true } }) +
      (c.ya("@sacar") ? taza(tx + 10, ty + 60, 0.6, true) : "") + G.etiqueta(760, 150, "POR SI ACASO", c.pop("@acaso"), { tam: 38, fondo: "#ffd23f" });
  },
});
add({
  fondo: "mesa", dur: 3.4, trans: "fundido", sfx: [["libro", 1.4, 1]],
  cam: CAM(960, 540, 1.1, 960, 540, 1.0),
  dibujar(c) { return G.libro(960, 540, 1 - c.entre(0.4, 1.6), { izq: ["El chico", "de la", "bufanda"], capitulo: "Fin", edad: "tú, 16 años", pagina: G.polaroid(1220, 330, -4, EDB({ t: 0 }, { x: 0, y: 150, s: 0.5, t: 0, pose: "vuela" }), "", 0.35) }); },
});
add({
  voz: "¿Tú te habrías quedado o habrías salido por la puerta?", fondo: "oscuro", fv: { foco: 0.15 }, trans: "fundido",
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) {
    return G.pop(560, 540, c.pop("@quedado"), S.rect(-300, -180, 600, 360, "#2f6e4a", 30, "#fff", 8) + S.texto(0, -20, "TE QUEDAS", 64, "#fff", { fuente: "Lilita" }) + S.texto(0, 74, "y salvas a Colette", 46, "#d9ffe6", { fuente: "Mano" }), -3) +
      G.pop(1360, 540, c.pop("@puerta"), S.rect(-300, -180, 600, 360, "#7d2234", 30, "#fff", 8) + S.texto(0, -20, "TE VAS", 64, "#fff", { fuente: "Lilita" }) + S.texto(0, 74, "por la puerta", 46, "#ffd9df", { fuente: "Mano" }), 3) +
      G.titular(960, 220, "¿Y TÚ?", c.pop(0.1), { tam: 90, color: "#ffd23f" });
  },
});
add({
  voz: "Dímelo en los comentarios, y elige quién nace en el siguiente capítulo.", fondo: "oscuro", fv: { foco: 0.15 }, tras: 1.2,
  cam: CAM(960, 540, 1.0, 960, 540, 1.04),
  dibujar(c) {
    G.aviso(c, "Vídeo de fans no oficial, sin relación con Supercell.");
    return S.g(G.comentarios(c, c.in(0.2, 2.5, "lin"), { coms: [["Colette", "¡Que nazca Colette!", "#d9433b"], ["Griff", "Griff de joven, ya ahorrando", "#2f6e4a"], ["Spike", "Spike.", "#7cc56b"], ["Mortis", "Mortis o nada", "#7a4ba0"]] }), `translate(960,492) scale(0.92)`);
  },
});
add({
  fondo: "oscuro", dur: 4.5, musica: "emotivo",
  cam: CAM(960, 540, 1.0, 960, 540, 1.05),
  dibujar(c) {
    G.aviso(c, "Vídeo de fans no oficial, sin relación con Supercell.");
    return S.op(S.texto(960, 470, "¿Y si nacieras como…?", 86, "#f3e6c8", { fuente: "Lora", peso: 700 }), c.in(0.2, 0.8)) +
      S.op(S.texto(960, 580, "Próximo capítulo: lo eliges tú", 44, "#c9a35b", { fuente: "Lora", peso: 500, cursiva: true }), c.in(1.0, 0.8)) +
      EDB(c, { x: 960, y: 880, s: 0.34, pose: "bolsillos", cara: { boca: "sonrisaLeve" }, cola: { modo: "saluda" } });
  },
});

definirEpisodio({ titulo: "¿Y si nacieras como Edgar? | Brawl Stars", planos: PLANOS });
