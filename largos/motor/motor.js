/* Motor de animación para vídeos largos (1920x1080), todo en SVG.
 *
 * Un episodio (episodios/<id>.js) llama a definirEpisodio({...}) con una lista de PLANOS.
 * Cada plano: { voz, fondo, fv (opciones del fondo), cam, trans, musica, sfx, dur, tras, dibujar(c) }
 *   - voz:     texto que dice el narrador en ese plano (se sintetiza fuera, con edge-tts)
 *   - dibujar: función (c) -> cadena SVG en coordenadas de mundo (1920x1080) para el instante c.t
 * Los tiempos reales (duración de la voz y segundo de cada palabra) llegan con cargarTiempos(json).
 * render(t) pinta el fotograma del segundo t.  */
"use strict";
const W = 1920, H = 1080;

// ----------------------------------------------------------------------------------- utilidades
const U = {
  mod(a, n) { return ((a % n) + n) % n; },
  lerp: (a, b, t) => a + (b - a) * t,
  clamp: (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)),
  mix(a, b, t) { return a.map((v, i) => v + (b[i] - v) * t); },
  rad: d => d * Math.PI / 180,
  // ruido suave (para temblores y vaivenes) — determinista
  ruido(t, semilla = 0) {
    return (Math.sin(t * 1.7 + semilla * 3.1) * 0.5 + Math.sin(t * 3.3 + semilla * 1.3) * 0.3 + Math.sin(t * 7.1 + semilla * 5.7) * 0.2);
  },
  azar(semilla) { // pseudoaleatorio determinista 0..1
    const x = Math.sin(semilla * 127.1 + 311.7) * 43758.5453;
    return x - Math.floor(x);
  },
  norm(p) { return p.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9ñ]/g, ""); },
  esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); },
  f(n) { return Math.round(n * 100) / 100; },
};
const E = { // curvas de animación
  lin: t => t,
  in: t => t * t * t,
  out: t => 1 - Math.pow(1 - t, 3),
  inOut: t => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
  suave: t => t * t * (3 - 2 * t),
  back: t => { const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
  elastic: t => t <= 0 ? 0 : t >= 1 ? 1 : Math.pow(2, -10 * t) * Math.sin((t * 10 - 0.75) * (2 * Math.PI) / 3) + 1,
  rebote: t => {
    const n1 = 7.5625, d1 = 2.75;
    if (t < 1 / d1) return n1 * t * t;
    if (t < 2 / d1) return n1 * (t -= 1.5 / d1) * t + 0.75;
    if (t < 2.5 / d1) return n1 * (t -= 2.25 / d1) * t + 0.9375;
    return n1 * (t -= 2.625 / d1) * t + 0.984375;
  },
};

// ----------------------------------------------------------------------------------- SVG
const S = {
  g(cont, tr = "", extra = "") { return `<g${tr ? ` transform="${tr}"` : ""}${extra ? " " + extra : ""}>${cont}</g>`; },
  tr(x = 0, y = 0, s = 1, rot = 0, sx = null) {
    let r = `translate(${U.f(x)},${U.f(y)})`;
    if (rot) r += ` rotate(${U.f(rot)})`;
    if (sx !== null) r += ` scale(${U.f(sx)},${U.f(s)})`;
    else if (s !== 1) r += ` scale(${U.f(s)})`;
    return r;
  },
  path(d, fill, stroke = "none", sw = 0, extra = "") {
    return `<path d="${d}" fill="${fill}"${stroke !== "none" ? ` stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"` : ""} ${extra}/>`;
  },
  rect(x, y, w, h, fill, rx = 0, stroke = "none", sw = 0, extra = "") {
    return `<rect x="${U.f(x)}" y="${U.f(y)}" width="${U.f(w)}" height="${U.f(h)}" rx="${rx}" fill="${fill}"${stroke !== "none" ? ` stroke="${stroke}" stroke-width="${sw}"` : ""} ${extra}/>`;
  },
  circ(x, y, r, fill, stroke = "none", sw = 0, extra = "") {
    return `<circle cx="${U.f(x)}" cy="${U.f(y)}" r="${U.f(r)}" fill="${fill}"${stroke !== "none" ? ` stroke="${stroke}" stroke-width="${sw}"` : ""} ${extra}/>`;
  },
  elip(x, y, rx, ry, fill, stroke = "none", sw = 0, extra = "") {
    return `<ellipse cx="${U.f(x)}" cy="${U.f(y)}" rx="${U.f(rx)}" ry="${U.f(ry)}" fill="${fill}"${stroke !== "none" ? ` stroke="${stroke}" stroke-width="${sw}"` : ""} ${extra}/>`;
  },
  linea(x1, y1, x2, y2, stroke, sw, extra = "") {
    return `<line x1="${U.f(x1)}" y1="${U.f(y1)}" x2="${U.f(x2)}" y2="${U.f(y2)}" stroke="${stroke}" stroke-width="${sw}" stroke-linecap="round" ${extra}/>`;
  },
  // polilínea suave (Catmull-Rom -> Bézier) a partir de puntos [[x,y],...]
  suave(pts) {
    if (pts.length < 2) return "";
    let d = `M${U.f(pts[0][0])},${U.f(pts[0][1])}`;
    for (let i = 0; i < pts.length - 1; i++) {
      const p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
      const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
      const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
      d += ` C${U.f(c1[0])},${U.f(c1[1])} ${U.f(c2[0])},${U.f(c2[1])} ${U.f(p2[0])},${U.f(p2[1])}`;
    }
    return d;
  },
  // trazo grueso con contorno (estilo dibujo animado): contorno oscuro + color
  trazo(d, color, ancho, contorno = "#1b1622", grosor = 7, extra = "") {
    return `<path d="${d}" fill="none" stroke="${contorno}" stroke-width="${ancho + grosor * 2}" stroke-linecap="round" stroke-linejoin="round"/>` +
      `<path d="${d}" fill="none" stroke="${color}" stroke-width="${ancho}" stroke-linecap="round" stroke-linejoin="round" ${extra}/>`;
  },
  texto(x, y, txt, tam, color, opts = {}) {
    const fam = opts.fuente || "Fredoka";
    const peso = opts.peso || 700;
    const anc = opts.ancla || "middle";
    const borde = opts.borde ? ` stroke="${opts.borde}" stroke-width="${opts.bordeAncho || tam * 0.16}" paint-order="stroke" stroke-linejoin="round"` : "";
    const ls = opts.espaciado ? ` letter-spacing="${opts.espaciado}"` : "";
    const rot = opts.rot ? ` transform="rotate(${opts.rot} ${U.f(x)} ${U.f(y)})"` : "";
    const op = opts.opacidad !== undefined ? ` opacity="${opts.opacidad}"` : "";
    const est = opts.cursiva ? ` font-style="italic"` : "";
    return `<text x="${U.f(x)}" y="${U.f(y)}" font-family="${fam}" font-weight="${peso}" font-size="${tam}" fill="${color}" text-anchor="${anc}"${borde}${ls}${rot}${op}${est}>${U.esc(txt)}</text>`;
  },
  op(cont, o) { return o >= 0.999 ? cont : o <= 0.001 ? "" : `<g opacity="${U.f(o)}">${cont}</g>`; },
};

// ----------------------------------------------------------------------------------- defs comunes
const DEFS_EXTRA = [];
function defs(cadena) { DEFS_EXTRA.push(cadena); }

// ----------------------------------------------------------------------------------- episodio y tiempos
let EP = null;               // episodio definido
let TIEMPOS = null;          // {planos:[{inicio,dur,palabras:[{w,t}]}], total}
const FONDOS = {};           // registro de fondos: nombre -> fn(opts) -> svg
function definirFondo(nombre, fn) { FONDOS[nombre] = fn; }
function definirEpisodio(ep) { EP = ep; }

// Duración estimada de una frase (para trabajar sin voz real): ~14.5 caracteres/s + pausas por puntuación.
function estimarVoz(texto) {
  if (!texto) return { dur: 0, palabras: [] };
  const palabras = [];
  let t = 0.15;
  for (const trozo of texto.split(/\s+/).filter(Boolean)) {
    palabras.push({ w: U.norm(trozo), t: U.f(t) });
    t += trozo.length / 14.5 + 0.06;
    if (/[.!?…]$/.test(trozo)) t += 0.45;
    else if (/[,:;]$/.test(trozo)) t += 0.22;
  }
  return { dur: t, palabras };
}

// Construye los tiempos de cada plano. vozReal: [{dur, palabras:[{w,t}]}] por plano (o null para estimar).
function construirTiempos(vozReal) {
  const planos = [];
  let t = 0;
  EP.planos.forEach((p, i) => {
    const v = (vozReal && vozReal[i]) || estimarVoz(p.voz);
    let dur;
    if (p.dur !== undefined && !p.voz) dur = p.dur;
    else dur = v.dur + (p.tras !== undefined ? p.tras : 0.12);
    if (p.dur !== undefined && p.voz) dur = Math.max(dur, p.dur);
    if (p.min !== undefined) dur = Math.max(dur, p.min);
    planos.push({ inicio: U.f(t), dur: U.f(dur), voz_dur: U.f(v.dur), palabras: v.palabras });
    t += dur;
  });
  TIEMPOS = { planos, total: U.f(t) };
  return TIEMPOS;
}
function cargarTiempos(json) { TIEMPOS = typeof json === "string" ? JSON.parse(json) : json; return TIEMPOS.total; }
function duracionTotal() { if (!TIEMPOS) construirTiempos(null); return TIEMPOS.total; }
function textos() { return EP.planos.map(p => p.voz || ""); }

// ----------------------------------------------------------------------------------- contexto de plano
class Ctx {
  constructor(i, t) {
    this.i = i;
    this.plano = EP.planos[i];
    this.tm = TIEMPOS.planos[i];
    this.t = t;
    this.d = this.tm.dur;
    this.p = U.clamp(t / this.d);
    this._pantalla = [];
    this._post = [];
    this.temblorX = 0; this.temblorY = 0; this.temblorR = 0;
    this.saturacion = 1;
  }
  // segundo (local) en que se dice una palabra; n = enésima aparición
  w(palabra, n = 1) {
    const obj = U.norm(palabra);
    let vistos = 0;
    for (const pw of this.tm.palabras) {
      if (pw.w === obj || (obj.length >= 4 && pw.w.startsWith(obj))) {
        vistos++;
        if (vistos === n) return pw.t;
      }
    }
    console.warn(`plano ${this.i}: palabra no encontrada "${palabra}"`);
    return 0;
  }
  // ancla: número (s; negativo = desde el final) o "@palabra", "@palabra+0.3", "@palabra#2-0.1", "fin-0.5"
  at(a) { return resolverAncla(a, this.tm, this.i); }
  // progreso 0..1 desde el ancla
  in(a, dur = 0.35, ease = "out") { return E[ease](U.clamp((this.t - this.at(a)) / dur)); }
  // 1 -> 0 desde el ancla
  out(a, dur = 0.3, ease = "inOut") { return 1 - E[ease](U.clamp((this.t - this.at(a)) / dur)); }
  // entre dos anclas (0..1)
  entre(a, b, ease = "inOut") { const t0 = this.at(a), t1 = this.at(b); return E[ease](U.clamp((this.t - t0) / Math.max(0.01, t1 - t0))); }
  ya(a) { return this.t >= this.at(a); }
  pop(a, dur = 0.45) { return E.back(U.clamp((this.t - this.at(a)) / dur)); }
  pantalla(svg) { this._pantalla.push(svg); return ""; }
  post(svg) { this._post.push(svg); return ""; }
  temblor(a, dur = 0.5, amp = 18) {
    const t0 = this.at(a);
    const k = this.t - t0;
    if (k < 0 || k > dur) return "";
    const f = amp * (1 - k / dur);
    this.temblorX += U.ruido(k * 40, 1) * f;
    this.temblorY += U.ruido(k * 40, 2) * f;
    this.temblorR += U.ruido(k * 30, 3) * f * 0.05;
    return "";
  }
}

function resolverAncla(a, tm, i) {
  if (typeof a === "number") return a < 0 ? tm.dur + a : a;
  if (typeof a !== "string") return 0;
  let m = a.match(/^fin([+-][0-9.]+)?$/);
  if (m) return tm.dur + (m[1] ? parseFloat(m[1]) : 0);
  m = a.match(/^vozfin([+-][0-9.]+)?$/);
  if (m) return tm.voz_dur + (m[1] ? parseFloat(m[1]) : 0);
  m = a.match(/^@([^#+-]+)(?:#(\d+))?([+-][0-9.]+)?$/);
  if (m) {
    const obj = U.norm(m[1]);
    const n = m[2] ? parseInt(m[2]) : 1;
    let vistos = 0;
    for (const pw of tm.palabras) {
      if (pw.w === obj || (obj.length >= 4 && pw.w.startsWith(obj))) {
        vistos++;
        if (vistos === n) return pw.t + (m[3] ? parseFloat(m[3]) : 0);
      }
    }
    console.warn(`plano ${i}: ancla no encontrada ${a}`);
    return 0;
  }
  return parseFloat(a) || 0;
}

// ----------------------------------------------------------------------------------- cámara
// cam: {de:[x,y,zoom], a:[x,y,zoom], ease, desde, hasta}  (x,y = punto del mundo en el centro de la pantalla)
function camara(c) {
  const cam = c.plano.cam || {};
  const de = cam.de || [W / 2, H / 2, 1.0];
  const a = cam.a || (cam.de ? [de[0], de[1], de[2] * 1.04] : [W / 2, H / 2, 1.045]);
  const t0 = cam.desde !== undefined ? c.at(cam.desde) : 0;
  const t1 = cam.hasta !== undefined ? c.at(cam.hasta) : c.d;
  const k = E[cam.ease || "suave"](U.clamp((c.t - t0) / Math.max(0.01, t1 - t0)));
  let [x, y, z] = U.mix(de, a, k);
  if (cam.fn) [x, y, z] = cam.fn(c, x, y, z);
  return `translate(${U.f(W / 2 + c.temblorX)},${U.f(H / 2 + c.temblorY)}) rotate(${U.f(c.temblorR)}) scale(${U.f(z)}) translate(${U.f(-x)},${U.f(-y)})`;
}

// ----------------------------------------------------------------------------------- render
const cacheFondo = { capaA: "", capaB: "" };
function pintarPlano(capaId, i, t, extra = {}) {
  const capa = document.getElementById(capaId);
  const c = new Ctx(i, t);
  const p = c.plano;
  // fondo (estático por plano: solo se repinta si cambia)
  const fv = typeof p.fv === "function" ? p.fv(c) : (p.fv || {});
  const clave = (p.fondo || "") + "|" + JSON.stringify(fv);
  if (cacheFondo[capaId] !== clave) {
    const fn = FONDOS[p.fondo];
    capa.querySelector(".fondo").innerHTML = fn ? fn(fv) : (p.fondo ? `<rect width="${W}" height="${H}" fill="${p.fondo}"/>` : "");
    cacheFondo[capaId] = clave;
  }
  let din = "";
  try { din = p.dibujar ? (p.dibujar(c) || "") : ""; }
  catch (e) { console.error(`plano ${i}`, e); din = S.texto(W / 2, H / 2, "ERROR plano " + i + ": " + e.message, 40, "red"); }
  capa.querySelector(".din").innerHTML = din;
  capa.querySelector(".cam").setAttribute("transform", camara(c));
  // filtros de plano: saturación (congelado) y tinte
  const sat = c.saturacion;
  capa.querySelector(".cam").setAttribute("filter", sat < 0.999 ? `url(#sat${Math.round(sat * 10)})` : "");
  capa.querySelector(".post").innerHTML = c._post.join("");
  capa.querySelector(".pantalla").innerHTML = c._pantalla.join("");
  capa.setAttribute("transform", "");
  capa.style.display = "";
  rotulosFondo(capa, capaId, i);
  maquetar(capa);
  const tr = extra.transform || "";
  capa.setAttribute("transform", tr);
  capa.setAttribute("opacity", extra.opacidad !== undefined ? extra.opacidad : 1);
  capa.style.display = "";
}

// ----------------------------------------------------------------------------------- maquetador
// Zona segura: 5 % de margen en todos los textos, burbujas y efectos.
const MARGEN = [Math.round(W * 0.05), Math.round(H * 0.05)];
function rectPantalla(el) { const r = el.getBoundingClientRect(); return { x0: r.left, y0: r.top, x1: r.right, y1: r.bottom, w: r.width, h: r.height }; }
// desplaza un elemento dx,dy píxeles de pantalla (convierte al sistema del padre)
function desplazar(el, dx, dy) {
  if (Math.abs(dx) < 0.01 && Math.abs(dy) < 0.01) return;
  const m = el.parentNode.getScreenCTM().inverse();
  const lx = m.a * dx + m.c * dy, ly = m.b * dx + m.d * dy;
  const prev = el.getAttribute("transform") || "";
  el.setAttribute("transform", `translate(${U.f(lx)},${U.f(ly)}) ${prev}`);
}
function buscarPersonaje(capa, de) {
  const [id, n] = de.split("#");
  const pjs = capa.querySelectorAll(`[data-pj="${id}"]`);
  const pj = pjs[(parseInt(n) || 1) - 1];
  if (!pj) return null;
  return pj.querySelector(".cabeza") || pj;
}
function maquetar(capa) {
  const [mx, my] = MARGEN;
  for (const el of capa.querySelectorAll(".seguro")) {
    if (!el.firstElementChild) continue;
    // 1) anclaje al personaje: la punta de la flecha/cola va a su cabeza y lo sigue
    const de = el.getAttribute("data-de");
    if (de) {
      const cab = buscarPersonaje(capa, de);
      const punta = el.querySelector(".punta");
      if (!cab || !punta) { el.setAttribute("display", "none"); continue; }
      const r = rectPantalla(cab), p = rectPantalla(punta);
      // si el personaje no está a cuadro, la etiqueta no se muestra
      const cx = (r.x0 + r.x1) / 2, cy = (r.y0 + r.y1) / 2;
      if (r.w < 1 || cx < 20 || cx > W - 20 || cy < 20 || cy > H - 20 || r.x1 < 0 || r.x0 > W) { el.setAttribute("display", "none"); continue; }
      const tipo = el.getAttribute("data-tipo");
      let tx = cx, ty = r.y0 - 4;
      // las burbujas apuntan al lado de la cabeza (a la altura de la frente), no encima
      if (tipo === "bocadilloD") { tx = r.x1 - r.w * 0.12; ty = r.y0 + r.h * 0.32; }
      if (tipo === "bocadilloI") { tx = r.x0 + r.w * 0.12; ty = r.y0 + r.h * 0.32; }
      desplazar(el, tx - (p.x0 + p.x1) / 2, ty - (p.y0 + p.y1) / 2);
    }
    // 2) zona segura
    const b = rectPantalla(el);
    if (b.w < 1) continue;
    let dx = 0, dy = 0;
    if (b.w > W - 2 * mx) dx = W / 2 - (b.x0 + b.x1) / 2;
    else if (b.x0 < mx) dx = mx - b.x0; else if (b.x1 > W - mx) dx = W - mx - b.x1;
    if (b.h > H - 2 * my) dy = H / 2 - (b.y0 + b.y1) / 2;
    else if (b.y0 < my) dy = my - b.y0; else if (b.y1 > H - my) dy = H - my - b.y1;
    desplazar(el, dx, dy);
  }
}
// Rótulos del decorado (class="rotulo"): si en algún momento del plano la cámara los corta
// o los deja fuera de la zona segura, ese plano se pinta sin ellos (no aparecen cortados).
const estadoRotulos = { capaA: null, capaB: null };
function rotulosFondo(capa, capaId, i) {
  const rs = capa.querySelectorAll(".fondo .rotulo");
  if (!rs.length) return;
  const clave = i + "|" + capa.querySelector(".fondo").childElementCount;
  if (estadoRotulos[capaId] && estadoRotulos[capaId].clave === clave) {
    rs.forEach((r, j) => r.setAttribute("display", estadoRotulos[capaId].ocultos[j] ? "none" : "inline"));
    return;
  }
  const camG = capa.querySelector(".cam");
  const actual = camG.getAttribute("transform");
  const d = TIEMPOS.planos[i].dur;
  const ocultos = [...rs].map(() => false);
  rs.forEach(r => r.setAttribute("display", "inline"));
  for (const f of [0, 0.2, 0.4, 0.6, 0.8, 1]) {
    const c2 = new Ctx(i, Math.min(d - 0.01, d * f));
    camG.setAttribute("transform", camara(c2));
    rs.forEach((r, j) => {
      const b = rectPantalla(r);
      const dentro = b.x0 >= MARGEN[0] && b.x1 <= W - MARGEN[0] && b.y0 >= MARGEN[1] && b.y1 <= H - MARGEN[1];
      const fuera = b.x1 <= 0 || b.x0 >= W || b.y1 <= 0 || b.y0 >= H;
      if (!dentro && !fuera) ocultos[j] = true;
    });
  }
  camG.setAttribute("transform", actual);
  rs.forEach((r, j) => r.setAttribute("display", ocultos[j] ? "none" : "inline"));
  estadoRotulos[capaId] = { clave, ocultos };
}

function buscarPlano(t) {
  const ps = TIEMPOS.planos;
  let lo = 0, hi = ps.length - 1;
  while (lo < hi) {
    const mid = (lo + hi + 1) >> 1;
    if (ps[mid].inicio <= t) lo = mid; else hi = mid - 1;
  }
  return lo;
}

const TRANS = { // duración de cada transición (s), al principio del plano que entra
  corte: 0, negro: 0.7, fundido: 0.4, barrido: 0.38, barridoIzq: 0.38, zoom: 0.4, pagina: 0.7, flash: 0.25,
};

function render(t) {
  if (!TIEMPOS) construirTiempos(null);
  t = U.clamp(t, 0, TIEMPOS.total - 1e-3);
  const i = buscarPlano(t);
  const tm = TIEMPOS.planos[i];
  const tl = t - tm.inicio;
  const p = EP.planos[i];
  const tipo = p.trans || "corte";
  const td = TRANS[tipo] || 0;
  const capaB = document.getElementById("capaB");
  const glob = document.getElementById("global");
  let globExtra = "";
  if (i > 0 && tl < td) {
    const k = tl / td;
    const prev = i - 1;
    const tp = TIEMPOS.planos[prev].dur + tl;
    if (tipo === "negro") {
      // primera mitad: el anterior se funde a negro; segunda: el nuevo sale del negro
      if (k < 0.5) { pintarPlano("capaA", prev, tp); capaB.style.display = "none"; globExtra = `<rect width="${W}" height="${H}" fill="#000" opacity="${U.f(E.inOut(k * 2))}"/>`; }
      else { pintarPlano("capaA", i, tl); capaB.style.display = "none"; globExtra = `<rect width="${W}" height="${H}" fill="#000" opacity="${U.f(1 - E.inOut((k - 0.5) * 2))}"/>`; }
    } else if (tipo === "fundido") {
      pintarPlano("capaA", prev, tp);
      pintarPlano("capaB", i, tl, { opacidad: U.f(E.inOut(k)) });
    } else if (tipo === "barrido" || tipo === "barridoIzq") {
      const dir = tipo === "barrido" ? -1 : 1;
      const e = E.inOut(k);
      pintarPlano("capaA", prev, tp, { transform: `translate(${U.f(dir * W * e)},0)` });
      pintarPlano("capaB", i, tl, { transform: `translate(${U.f(-dir * W * (1 - e))},0)` });
      globExtra = `<rect width="${W}" height="${H}" fill="#fff" opacity="${U.f(Math.sin(k * Math.PI) * 0.12)}"/>`;
    } else if (tipo === "zoom") {
      const e = E.in(k);
      if (k < 0.5) { pintarPlano("capaA", prev, tp, { transform: `translate(960,540) scale(${U.f(1 + e * 2)}) translate(-960,-540)` }); capaB.style.display = "none"; }
      else { pintarPlano("capaA", i, tl, { transform: `translate(960,540) scale(${U.f(1 + (1 - E.out((k - 0.5) * 2)) * 0.4)}) translate(-960,-540)` }); capaB.style.display = "none"; }
      globExtra = `<rect width="${W}" height="${H}" fill="#fff" opacity="${U.f(Math.sin(k * Math.PI) * 0.5)}"/>`;
    } else if (tipo === "flash") {
      pintarPlano("capaA", i, tl); capaB.style.display = "none";
      globExtra = `<rect width="${W}" height="${H}" fill="#fff" opacity="${U.f(1 - k)}"/>`;
    } else if (tipo === "pagina") {
      // pasa la página: el anterior se va como una hoja que gira
      const e = E.inOut(k);
      pintarPlano("capaA", i, tl);
      pintarPlano("capaB", prev, tp, { transform: `translate(0,0) scale(${U.f(1 - e)},1)` });
      globExtra = `<rect x="${U.f(W * (1 - e) - 30)}" width="60" height="${H}" fill="#000" opacity="${U.f(0.25 * Math.sin(k * Math.PI))}"/>`;
    } else {
      pintarPlano("capaA", i, tl); capaB.style.display = "none";
    }
  } else {
    pintarPlano("capaA", i, tl);
    capaB.style.display = "none";
  }
  glob.innerHTML = VINETA + globExtra + (EP.global ? EP.global(t) : "");
  return i;
}

const VINETA = `<rect width="${W}" height="${H}" fill="url(#vineta)" pointer-events="none"/>`;

function iniciarDefs() {
  let sat = "";
  for (let k = 0; k <= 10; k++) sat += `<filter id="sat${k}"><feColorMatrix type="saturate" values="${k / 10}"/></filter>`;
  document.getElementById("defs").innerHTML = `
    <radialGradient id="vineta" cx="50%" cy="50%" r="75%">
      <stop offset="55%" stop-color="#000" stop-opacity="0"/>
      <stop offset="100%" stop-color="#000" stop-opacity="0.42"/>
    </radialGradient>
    <filter id="desenfoque"><feGaussianBlur stdDeviation="6"/></filter>
    <filter id="desenfoque2"><feGaussianBlur stdDeviation="14"/></filter>
    <filter id="brillo" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
    ${sat}
    ${DEFS_EXTRA.join("\n")}`;
}

// Eventos de sonido con su segundo absoluto (para mezclar el audio fuera).
// sfx del plano: [nombre, ancla, volumen?]
function eventosSonido() {
  if (!TIEMPOS) construirTiempos(null);
  const ev = [];
  EP.planos.forEach((p, i) => {
    const tm = TIEMPOS.planos[i];
    for (const s of (p.sfx || [])) {
      const [nombre, ancla, vol] = s;
      ev.push({ t: U.f(tm.inicio + resolverAncla(ancla === undefined ? 0 : ancla, tm, i)), sfx: nombre, vol: vol === undefined ? 1 : vol });
    }
    const tipo = p.trans || "corte";
    if (i > 0 && (tipo === "barrido" || tipo === "barridoIzq" || tipo === "zoom")) ev.push({ t: U.f(Math.max(0, tm.inicio - 0.05)), sfx: "whoosh", vol: 0.8 });
    if (i > 0 && tipo === "pagina") ev.push({ t: U.f(tm.inicio), sfx: "pagina", vol: 0.9 });
  });
  return ev.sort((a, b) => a.t - b.t);
}
// Música: tramos {desde, hasta, tema}
function tramosMusica() {
  if (!TIEMPOS) construirTiempos(null);
  const tramos = [];
  EP.planos.forEach((p, i) => {
    const tm = TIEMPOS.planos[i];
    const tema = p.musica;
    if (tema === undefined) return;
    if (tramos.length) tramos[tramos.length - 1].hasta = tm.inicio;
    tramos.push({ desde: tm.inicio, hasta: TIEMPOS.total, tema });
  });
  return tramos;
}
function resumenPlanos() {
  if (!TIEMPOS) construirTiempos(null);
  return EP.planos.map((p, i) => ({ i, inicio: TIEMPOS.planos[i].inicio, dur: TIEMPOS.planos[i].dur, voz: p.voz || "", fondo: p.fondo || "" }));
}

window.addEventListener("load", () => { iniciarDefs(); });
