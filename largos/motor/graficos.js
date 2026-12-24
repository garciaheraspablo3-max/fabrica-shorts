"use strict";
/* Gráficos de pantalla (estilo "libro de vida"): libro, etiquetas, bocadillos, listas, mapa, contrato,
 * marcador, factura, comentarios, reloj, cartel, rótulos, polaroid, tarjetas de capítulo...
 * Todos devuelven SVG en coordenadas de mundo (1920x1080). k = progreso de aparición 0..1. */
const PAPEL = "#f6efdd", PAPEL2 = "#e9dfc6", ROJO = "#c8323c", VINO = "#7d2234";

defs(`
  <pattern id="pPapelG" width="240" height="240" patternUnits="userSpaceOnUse">
    <rect width="240" height="240" fill="${PAPEL}"/>
    <circle cx="40" cy="60" r="1.6" fill="#d8ccb0"/><circle cx="170" cy="30" r="1.2" fill="#d8ccb0"/>
    <circle cx="120" cy="190" r="1.8" fill="#d8ccb0"/><circle cx="210" cy="150" r="1.1" fill="#d8ccb0"/>
  </pattern>
  <linearGradient id="gLomo" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="0.5" stop-color="#000" stop-opacity="0.28"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
  <linearGradient id="gAlarma" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ff1e2d" stop-opacity="0.55"/><stop offset="0.45" stop-color="#ff1e2d" stop-opacity="0"/><stop offset="1" stop-color="#ff1e2d" stop-opacity="0.4"/></linearGradient>
  <filter id="sombraG" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#000" flood-opacity="0.35"/></filter>
`);

const G = {
  // ------------------------------------------------------------------ texto con pop
  pop(x, y, k, cont, rot = 0) {
    if (k <= 0) return "";
    const s = Math.max(0.001, k);
    return `<g transform="translate(${U.f(x)},${U.f(y)}) rotate(${U.f(rot)}) scale(${U.f(s)})" opacity="${U.f(U.clamp(k * 3))}">${cont}</g>`;
  },
  // envoltorio para el maquetador: zona segura (5 %) y anclaje a un personaje (o.de = "edgar", "madre#2"...)
  seguro(svg, o = {}, tipo = "texto") {
    if (!svg) return "";
    const de = o.de ? ` data-de="${o.de}" data-tipo="${tipo}"` : "";
    return `<g class="seguro"${de}>${svg}</g>`;
  },
  punta(x, y) { return `<circle class="punta" cx="${U.f(x)}" cy="${U.f(y)}" r="1" opacity="0"/>`; },
  // etiqueta tipo "MOM" del vídeo de referencia (cartelito blanco con borde)
  etiqueta(x, y, txt, k = 1, o = {}) {
    const tam = Math.max(34, o.tam || 36);
    const w = txt.length * tam * 0.62 + 40, h = tam * 1.45;
    let s = S.rect(-w / 2, -h / 2, w, h, o.fondo || "#fff", h * 0.3, TINTA, 5);
    s += S.texto(0, tam * 0.36, txt, tam, o.color || TINTA, { fuente: "Lilita", peso: 400 });
    if (o.de && !o.flecha) o.flecha = 24;
    if (o.flecha) s += S.path(`M0,${h / 2} l-12,0 l12,${o.flecha} l12,${-o.flecha} z`, o.fondo || "#fff", TINTA, 5) + S.rect(-14, h / 2 - 6, 28, 8, o.fondo || "#fff") + G.punta(0, h / 2 + o.flecha);
    return G.seguro(G.pop(x, y, k, s, o.rot || 0), o, "etiqueta");
  },
  // titular grande con borde (estilo "THE AGOGE")
  titular(x, y, txt, k = 1, o = {}) {
    const tam = o.tam || 80;
    let s = S.texto(4, tam * 0.36 + 6, txt, tam, "#000", { fuente: "Lilita", peso: 400, opacidad: 0.35 });
    s += S.texto(0, tam * 0.36, txt, tam, o.color || "#fff", { fuente: "Lilita", peso: 400, borde: o.borde || TINTA, bordeAncho: tam * 0.14 });
    if (o.sub) s += S.texto(0, tam * 0.36 + tam * 0.5, o.sub, tam * 0.32, o.colorSub || "#fff", { fuente: "Fredoka", peso: 600, borde: TINTA, bordeAncho: 6 });
    return G.seguro(G.pop(x, y, k, s, o.rot || 0), o);
  },
  // bocadillo de diálogo
  bocadillo(x, y, lineas, k = 1, o = {}) {
    if (typeof lineas === "string") lineas = [lineas];
    const tam = Math.max(34, o.tam || 38);
    const w = Math.max(...lineas.map(l => l.length)) * tam * 0.55 + 60;
    const h = lineas.length * tam * 1.2 + 34;
    const cola = o.cola || [-40, 70];
    let s = `<g filter="url(#sombraG)">`;
    s += S.path(`M${-w * 0.12},${h / 2 - 4} L${cola[0]},${cola[1]} L${w * 0.08},${h / 2 - 4} Z`, "#fff", TINTA, 5);
    s += S.rect(-w / 2, -h / 2, w, h, "#fff", 30, TINTA, 5);
    s += S.path(`M${-w * 0.12 + 4},${h / 2 - 6} L${cola[0]},${cola[1] - 4} L${w * 0.08 - 4},${h / 2 - 6} Z`, "#fff");
    s += `</g>`;
    lineas.forEach((l, i) => { s += S.texto(0, -h / 2 + 17 + tam * 0.95 + i * tam * 1.2, l, tam, o.color || TINTA, { fuente: o.fuente || "Lilita", peso: 400 }); });
    s += G.punta(cola[0], cola[1]);
    return G.seguro(G.pop(x, y, k, s, o.rot || 0), o, cola[0] < 0 ? "bocadilloD" : "bocadilloI");
  },
  pensamiento(x, y, cont, k = 1, o = {}) {
    const r = o.r || 120;
    let s = S.circ(-r * 0.9, r * 1.25, 14, "#fff", TINTA, 5) + S.circ(-r * 0.6, r * 0.95, 22, "#fff", TINTA, 5);
    s += S.elip(0, 0, r * 1.2, r, "#fff", TINTA, 6) + cont;
    return G.seguro(G.pop(x, y, k, s), o);
  },
  // flecha dibujada a mano que se traza
  flecha(x1, y1, x2, y2, k = 1, o = {}) {
    if (k <= 0) return "";
    const mx = (x1 + x2) / 2 + (o.curva || 0), my = (y1 + y2) / 2 - Math.abs(o.curva || 60);
    const d = `M${x1},${y1} Q${U.f(mx)},${U.f(my)} ${x2},${y2}`;
    const L = Math.hypot(x2 - x1, y2 - y1) * 1.3;
    const col = o.color || "#fff";
    let s = `<path d="${d}" fill="none" stroke="${TINTA}" stroke-width="16" stroke-linecap="round" stroke-dasharray="${L}" stroke-dashoffset="${U.f(L * (1 - k))}"/>`;
    s += `<path d="${d}" fill="none" stroke="${col}" stroke-width="8" stroke-linecap="round" stroke-dasharray="${L}" stroke-dashoffset="${U.f(L * (1 - k))}"/>`;
    if (k > 0.9) {
      const a = Math.atan2(y2 - my, x2 - mx);
      const p1 = [x2 - Math.cos(a - 0.5) * 34, y2 - Math.sin(a - 0.5) * 34], p2 = [x2 - Math.cos(a + 0.5) * 34, y2 - Math.sin(a + 0.5) * 34];
      s += S.path(`M${U.f(p1[0])},${U.f(p1[1])} L${x2},${y2} L${U.f(p2[0])},${U.f(p2[1])}`, "none", TINTA, 16) + S.path(`M${U.f(p1[0])},${U.f(p1[1])} L${x2},${y2} L${U.f(p2[0])},${U.f(p2[1])}`, "none", col, 8);
    }
    return s;
  },
  // ------------------------------------------------------------------ libro "La vida de Edgar"
  // abre: 0 cerrado (portada) -> 1 abierto. pagina: svg extra en la página derecha.
  libro(cx, cy, abre, o = {}) {
    const W2 = 520, H2 = 680;
    let s = "";
    s += S.elip(cx, cy + H2 / 2 + 24, W2 * 1.1, 30, "#000", "none", 0, `opacity="0.3" filter="url(#desenfoque)"`);
    // páginas (izquierda y derecha) cuando está abierto
    const a = E.inOut(U.clamp(abre));
    if (a > 0) {
      s += S.rect(cx - W2, cy - H2 / 2, W2, H2, "url(#pPapelG)", 10, TINTA, 6);
      s += S.rect(cx, cy - H2 / 2, W2, H2, "url(#pPapelG)", 10, TINTA, 6);
      s += S.rect(cx - 50, cy - H2 / 2 + 3, 100, H2 - 6, "url(#gLomo)");
      // página izquierda: título
      const izq = o.izq || [];
      s += S.op(S.texto(cx - W2 / 2, cy - H2 / 2 + 70, o.serie || "Si nacieras como…", 28, "#8a7a5c", { fuente: "Lora", peso: 500, cursiva: true }) +
        S.texto(cx - W2 / 2, cy - 120, o.capitulo || "Prólogo", 40, "#8a7a5c", { fuente: "Lora", peso: 500, cursiva: true }) +
        izq.map((l, i) => S.texto(cx - W2 / 2, cy - 30 + i * 74, l, 66, "#2c2218", { fuente: "Lora", peso: 700 })).join("") +
        S.path(`M${cx - W2 / 2 - 120},${cy - 30 + izq.length * 74 - 30} h240`, "none", "#2c2218", 4) +
        [0, 1, 2].map(i => S.path(`M${cx - W2 + 60},${cy + 190 + i * 40} h${W2 - 120}`, "none", "#d7caa8", 3)).join(""), U.clamp((a - 0.6) / 0.4));
      // página derecha
      s += S.op(S.texto(cx + W2 / 2, cy - H2 / 2 + 70, o.derTitulo || "La vida de Edgar", 30, "#8a7a5c", { fuente: "Lora", peso: 500, cursiva: true }) +
        S.rect(cx + 60, cy - H2 / 2 + 110, W2 - 120, 330, "#cfc3a6", 6, "#8a7a5c", 4) + (o.pagina || "") +
        S.texto(cx + W2 / 2, cy + 160, o.edad || "tú, 0 años", 44, "#2c2218", { fuente: "Lora", peso: 700, cursiva: true }) +
        [0, 1].map(i => S.path(`M${cx + 60},${cy + 220 + i * 40} h${W2 - 120}`, "none", "#d7caa8", 3)).join(""), U.clamp((a - 0.6) / 0.4));
    }
    // portada que gira (de la derecha hacia la izquierda)
    if (a < 1) {
      const sx = Math.cos(a * Math.PI); // 1 -> -1
      const tapa = S.rect(0, -H2 / 2, W2, H2, sx > 0 ? "#5a2633" : "#4a1f2a", 14, TINTA, 7) +
        (sx > 0 ? S.rect(26, -H2 / 2 + 26, W2 - 52, H2 - 52, "none", 8, "#d9b25f", 4) +
          S.texto(W2 / 2, -120, "La vida", 76, "#e8c675", { fuente: "Lora", peso: 700 }) +
          S.texto(W2 / 2, -30, "de", 50, "#e8c675", { fuente: "Lora", peso: 500, cursiva: true }) +
          S.texto(W2 / 2, 80, o.nombre || "Edgar", 96, "#e8c675", { fuente: "Lora", peso: 700 }) +
          estrella(W2 / 2, 200, 34, "#e8c675", "#8a6a2a", 3) : "");
      s += `<g transform="translate(${cx},${cy}) scale(${U.f(sx)},1)">${tapa}</g>`;
    }
    return s;
  },
  // ------------------------------------------------------------------ tarjeta de capítulo (fondo oscuro)
  capitulo(c, num, titulo) {
    const k = c.in(0.1, 0.6), k2 = c.in(0.5, 0.6);
    let s = S.rect(-300, -300, W + 600, H + 600, "#120f18");
    s += S.circ(960, 540, 600, "url(#gFoco)", "none", 0, `opacity="0.18"`);
    s += S.op(S.texto(960, 440, num, 46, "#c9a35b", { fuente: "Lora", peso: 500, espaciado: 12 }), k);
    s += S.op(S.path("M760,475 h400", "none", "#c9a35b", 3), k);
    s += S.op(S.g(S.texto(960, 600, titulo, 110, "#f3e6c8", { fuente: "Lora", peso: 700 }), `translate(0,${U.f((1 - k2) * 30)})`), k2);
    s += S.op(estrella(960, 700, 22, "#c9a35b", "none", 0), k2);
    return s;
  },
  // ------------------------------------------------------------------ hoja de papel con lista que crece
  lista(x, y, titulo, items, c, desde = 0.3, cada = 0.6, o = {}) {
    const w = o.w || 640, h = 170 + items.length * 82 + 40;
    let s = `<g filter="url(#sombraG)">` + S.rect(-w / 2, -h / 2, w, h, "url(#pPapelG)", 8, TINTA, 6) + `</g>`;
    for (let i = 0; i < items.length + 1; i++) s += S.path(`M${-w / 2 + 30},${-h / 2 + 182 + i * 82} h${w - 60}`, "none", "#b9d3e8", 3);
    s += S.path(`M${-w / 2 + 80},${-h / 2 + 10} v${h - 20}`, "none", "#e8a0a8", 3);
    s += S.texto(0, -h / 2 + 80, titulo, 52, o.colorTitulo || VINO, { fuente: "Rotulador", peso: 400 });
    s += S.rect(-80, -h / 2 - 22, 160, 44, "#e9e2c8", 4, "none", 0, `opacity="0.85" transform="rotate(-3)"`);
    items.forEach((it, i) => {
      const t0 = typeof desde === "number" ? desde + i * cada : c.at(it.at || desde);
      const at = it.at !== undefined ? c.at(it.at) : t0;
      const kk = E.back(U.clamp((c.t - at) / 0.35));
      if (kk <= 0) return;
      const txt = it.t || it;
      const yy = -h / 2 + 168 + i * 82;
      s += `<g transform="translate(${-w / 2 + 110},${yy}) scale(${U.f(kk)})">` + S.texto(0, 0, "• " + txt, 46, "#2a2a3a", { fuente: "Mano", peso: 400, ancla: "start" }) + `</g>`;
      if (it.tacha && c.t > c.at(it.tacha)) {
        const kt = U.clamp((c.t - c.at(it.tacha)) / 0.3);
        s += S.path(`M${-w / 2 + 100},${yy - 14} l${U.f((w - 180) * kt)},0`, "none", ROJO, 7);
      }
    });
    return S.g(s, `translate(${U.f(x)},${U.f(y)}) rotate(${o.rot || -2})`);
  },
  // ------------------------------------------------------------------ mapa de Starr Park
  mapa(c, kPin = 1, o = {}) {
    let s = S.rect(-300, -300, W + 600, H + 600, "#2b2420");
    s += `<g filter="url(#sombraG)">` + S.rect(140, 90, 1640, 900, "#efe3c2", 12, TINTA, 6) + `</g>`;
    s += S.rect(170, 120, 1580, 840, "none", 6, "#b59f6e", 3, `stroke-dasharray="14 10"`);
    // lago y caminos
    s += S.path("M1250,700 C1350,640 1520,660 1560,760 C1590,850 1430,900 1320,860 C1220,820 1180,750 1250,700 Z", "#9ccfe0", "#6aa6bd", 5);
    s += S.path("M300,520 C600,420 800,640 1100,520 S1500,360 1650,450", "none", "#d9c08a", 34) + S.path("M300,520 C600,420 800,640 1100,520 S1500,360 1650,450", "none", "#fff7e0", 4, `stroke-dasharray="18 16"`);
    s += S.path("M960,220 C940,360 1000,460 980,560 C960,700 900,800 920,930", "none", "#d9c08a", 30);
    // zonas
    const zona = (x, y, nombre, dib) => dib + S.texto(x, y + 100, nombre, 38, "#5a4630", { fuente: "Lilita", peso: 400 });
    // montaña rusa: rizo con vía, soportes y vagón
    const mr = S.path("M380,372 L470,372 C540,372 560,300 520,276 C480,252 446,300 480,330 C510,356 560,372 640,372", "none", "#7a5a3a", 18) +
      S.path("M380,372 L470,372 C540,372 560,300 520,276 C480,252 446,300 480,330 C510,356 560,372 640,372", "none", ROJO, 9) +
      S.path("M400,374 v34 M440,374 v34 M600,374 v34 M630,374 v34 M520,300 v108", "none", "#7a5a3a", 6) +
      S.rect(396, 342, 44, 26, "#ffd23f", 6, TINTA, 4) + S.circ(406, 370, 6, TINTA) + S.circ(430, 370, 6, TINTA);
    s += zona(510, 350, "Montaña rusa", mr);
    s += zona(1440, 300, "Noria", noria(1440, 260, 80, 0));
    s += zona(620, 760, "Zona Retro", S.rect(560, 700, 120, 80, "#c98bd6", 6, TINTA, 4) + S.path("M550,700 l70,-50 l70,50z", "#8b4fa0", TINTA, 4));
    s += zona(1400, 700, "Lago", "");
    s += zona(980, 600, "", "");
    // tienda de regalos
    s += S.rect(1050, 470, 170, 120, "#ffd9e4", 8, TINTA, 5) + S.path("M1040,474 h190 l-14,-40 h-162z", "#ff6f91", TINTA, 5);
    s += S.texto(1135, 645, "Tienda de regalos", 40, "#5a4630", { fuente: "Lilita", peso: 400 });
    s += S.texto(960, 222, "STARR PARK", 72, VINO, { fuente: "Lilita", peso: 400 });
    s += S.texto(1650, 930, "N", 40, "#5a4630", { fuente: "Lora", peso: 700 }) + S.path("M1650,860 l-16,40 l16,-10 l16,10z", "#5a4630");
    // chincheta que cae
    if (kPin > 0) {
      const yy = 470 - (1 - E.rebote(U.clamp(kPin))) * 400;
      s += S.elip(1135, 470, 18, 7, "#000", "none", 0, `opacity="0.3"`);
      s += S.path(`M1135,${U.f(yy)} l-6,-46 h12z`, "#888", TINTA, 3) + S.circ(1135, yy - 60, 24, ROJO, TINTA, 5) + S.circ(1128, yy - 67, 7, "#ff9a9a");
    }
    return s;
  },
  // ------------------------------------------------------------------ contrato con letra diminuta + sello
  contrato(c, kSello, o = {}) {
    // papel grande; solo 3 cláusulas en grande (legibles en móvil), el resto son líneas
    let s = `<g filter="url(#sombraG)">` + S.rect(380, 60, 1160, 960, "url(#pPapelG)", 6, TINTA, 6) + `</g>`;
    s += S.texto(960, 165, "CONTRATO DE TRABAJO", 64, "#2c2218", { fuente: "Lora", peso: 700 });
    s += S.texto(960, 225, "Tienda de regalos de Starr Park", 40, "#6c5c40", { fuente: "Lora", peso: 500, cursiva: true });
    const frases = ["1. Sueldo: el mínimo. O menos.", "2. Horas extra: se pagan en experiencia.", "3. Vacaciones: consultar en 2087."];
    frases.forEach((f, i) => {
      const y = 330 + i * 170;
      s += S.texto(470, y, f, 46, "#2c2218", { fuente: "Lora", peso: 700, ancla: "start" });
      for (let j = 0; j < 3; j++) s += S.rect(470, y + 34 + j * 26, 900 - (U.azar(i * 7 + j) * 260), 7, "#cbbf9f", 3);
    });
    s += S.path("M470,880 C510,850 530,910 570,870 S650,860 670,880", "none", "#1b3a8a", 5);
    s += S.path("M470,895 h330", "none", "#6c5c40", 3) + S.texto(470, 945, "Firma del empleado", 40, "#6c5c40", { fuente: "Lora", peso: 500, ancla: "start" });
    s += S.path("M1060,895 h390", "none", "#6c5c40", 3) + S.texto(1060, 945, "Griff (encargado)", 40, "#6c5c40", { fuente: "Lora", peso: 500, ancla: "start" });
    if (kSello > 0) {
      const ks = 1 + (1 - E.out(U.clamp(kSello))) * 1.6;
      const op = U.clamp(kSello * 4);
      s += `<g transform="translate(1180,790) rotate(-12) scale(${U.f(ks)})" opacity="${U.f(op)}">` +
        S.rect(-260, -70, 520, 140, "none", 16, ROJO, 12) + S.texto(0, 26, o.sello || "SIN DESCANSOS", 74, ROJO, { fuente: "Lilita", peso: 400, espaciado: 3 }) + `</g>`;
    }
    return s;
  },
  // ------------------------------------------------------------------ marcador
  marcador(x, y, titulo, a, b, nombres, c, o = {}) {
    let s = `<g filter="url(#sombraG)">` + S.rect(-520, -260, 1040, 520, "#2c3a2f", 24, "#6b4a2b", 22) + `</g>`;
    s += S.rect(-520, -260, 1040, 520, "none", 24, TINTA, 5);
    s += S.texto(0, -170, titulo, 64, "#f4f0e0", { fuente: "Lilita", peso: 400 });
    s += S.path("M0,-120 v330", "none", "#e8e2c8", 5, `opacity="0.6"`);
    s += S.texto(-260, -70, nombres[0], 50, "#f4f0e0", { fuente: "Mano", peso: 400 }) + S.texto(260, -70, nombres[1], 50, "#f4f0e0", { fuente: "Mano", peso: 400 });
    const num = (v, xx, kk) => S.g(S.texto(0, 70, String(v), 200, "#fff3a8", { fuente: "Lilita", peso: 400 }), `translate(${xx},60) scale(${U.f(kk)})`);
    s += num(a, -260, o.kA === undefined ? 1 : o.kA) + num(b, 260, o.kB === undefined ? 1 : o.kB);
    return S.g(s, `translate(${x},${y}) rotate(${o.rot || 0})`);
  },
  // ------------------------------------------------------------------ factura que se desenrolla
  factura(c, k, items, total) {
    const largo = 240 + E.out(U.clamp(k)) * 1500;
    let s = S.rect(-300, -300, W + 600, H + 600, "#1e1a24");
    // camara sigue al final del papel
    let g = S.rect(-230, 0, 460, largo, "#fbfaf6", 0, "#cfcac0", 3);
    // borde dentado al final
    let dz = `M-230,${U.f(largo)}`;
    for (let x = -230; x < 230; x += 20) dz += ` l10,14 l10,-14`;
    g += S.path(dz + " z", "#fbfaf6", "none");
    g += S.texto(0, 70, "TIENDA DE REGALOS", 34, "#333", { fuente: "Lora", peso: 700 });
    g += S.texto(0, 112, "FACTURA", 34, "#777", { fuente: "Lora", peso: 700 });
    g += S.path("M-200,140 h400", "none", "#999", 3, `stroke-dasharray="8 8"`);
    items.forEach((it, i) => {
      const yy = 190 + i * 64;
      if (yy > largo - 40) return;
      g += S.texto(-200, yy, it[0], 36, "#333", { fuente: "Mano", ancla: "start" }) + S.texto(200, yy, it[1], 36, "#333", { fuente: "Mano", ancla: "end" });
    });
    const yt = 190 + items.length * 64 + 40;
    if (yt < largo - 40) g += S.path(`M-200,${yt - 40} h400`, "none", "#999", 3, `stroke-dasharray="8 8"`) + S.texto(-200, yt + 20, "TOTAL", 44, "#111", { fuente: "Lilita", ancla: "start" }) + S.texto(200, yt + 20, total, 44, ROJO, { fuente: "Lilita", ancla: "end" });
    // el papel sale de una impresora arriba
    s += S.g(g, `translate(960,${U.f(170 - Math.max(0, largo - 820))})`);
    s += S.rect(640, 60, 640, 140, "#3a3644", 20, TINTA, 6) + S.rect(700, 170, 520, 20, "#15131a", 6);
    s += S.circ(1220, 110, 12, "#7cff9a", TINTA, 3);
    return s;
  },
  // ------------------------------------------------------------------ caja de comentarios ("¿Qué personaje...?")
  comentarios(c, k, o = {}) {
    // caja grande: todo el texto >= 32 px para que se lea en el móvil
    let s = `<g filter="url(#sombraG)">` + S.rect(-790, -450, 1580, 900, "#17161d", 30, "#3a3846", 5) + `</g>`;
    s += S.texto(-730, -350, o.titulo || "¿Qué personaje debería nacer ahora?", 60, "#fff", { fuente: "Lilita", peso: 400, ancla: "start" });
    s += S.rect(-730, -310, 1460, 76, "#24232c", 14) + S.texto(-700, -258, "Escribe un comentario…", 36, "#8a8899", { ancla: "start", peso: 400 });
    const coms = o.coms || [["Colette", "¡Colette, por favor!", "#d9433b"], ["Spike", "Spike. Pero que no hable.", "#7cc56b"], ["Crow", "Crow y su madre la tóxica", "#4b4a63"], ["Leon", "Leon de pequeño", "#f2b134"], ["Mortis", "MORTIS. Os lo pido.", "#7a4ba0"]];
    const paso = coms.length > 4 ? 124 : 150;
    coms.forEach((cm, i) => {
      const kk = U.clamp((k * coms.length * 1.2) - i);
      if (kk <= 0) return;
      const yy = -150 + i * paso;
      const likes = Math.round((5 - i) * 2.7 * 1000 * (0.4 + 0.6 * k));
      s += S.op(S.circ(-680, yy, 44, cm[2], "#fff", 4) + S.texto(-680, yy + 16, cm[0][0], 46, "#fff", { fuente: "Lilita" }) +
        S.texto(-610, yy - 14, "@fan_de_" + cm[0].toLowerCase(), 32, "#9a98aa", { ancla: "start", peso: 600 }) +
        S.texto(-610, yy + 36, cm[1], 46, "#f0eef6", { ancla: "start", peso: 600 }) +
        S.texto(730, yy + 14, "♥ " + (likes / 1000).toFixed(1) + " mil", 40, "#ff5a7a", { ancla: "end", peso: 700 }), kk);
    });
    if (o.cuenta !== undefined) {
      s += S.circ(690, -370, 50, "#c8323c", "#fff", 5) + S.texto(690, -350, String(o.cuenta), 56, "#fff", { fuente: "Lilita" });
    }
    return s;
  },
  reloj(x, y, hh, mm, o = {}) {
    let s = S.rect(-210, -90, 420, 180, "#1a1820", 22, TINTA, 6) + S.rect(-186, -66, 372, 132, "#0b0a0e", 12);
    const txt = `${hh}:${String(mm).padStart(2, "0")}`;
    s += S.texto(0, 44, "88:88", 120, "#2a0a0e", { fuente: "Lilita" });
    s += S.texto(0, 44, txt, 120, o.color || "#ff3344", { fuente: "Lilita" });
    s += S.texto(150, 60, "AM", 22, o.color || "#ff3344", { fuente: "Fredoka", peso: 700 });
    return S.g(s, `translate(${x},${y}) scale(${o.s || 1})`);
  },
  cartel(x, y, lineas, o = {}) {
    const w = o.w || 520, h = o.h || 360;
    let s = `<g filter="url(#sombraG)">` + S.rect(-w / 2, -h / 2, w, h, o.fondo || "#fffbe8", 8, TINTA, 6) + `</g>`;
    s += S.circ(0, -h / 2 + (o.pin === undefined ? 22 : o.pin), 10, ROJO, TINTA, 3);
    lineas.forEach((l, i) => {
      const [txt, tam, col, fuente] = Array.isArray(l) ? l : [l, 54, TINTA, "Lilita"];
      s += S.texto(0, -h / 2 + (o.inicio || 100) + i * (o.salto || 80), txt, tam || 54, col || TINTA, { fuente: fuente || "Lilita" });
    });
    return S.g(s, `translate(${x},${y}) rotate(${o.rot || 0}) scale(${o.s || 1})`);
  },
  // ------------------------------------------------------------------ rótulo de lugar arriba a la derecha
  rotulo(c, txt) {
    const k = c.in(0.15, 0.5);
    const w = txt.length * 15 + 50;
    return c.pantalla(S.op(S.g(S.rect(-w, 0, w, 50, "#15131b", 6, "#e8dcc0", 2) + S.texto(-w / 2, 33, txt, 22, "#e8dcc0", { fuente: "Lora", peso: 700, espaciado: 2 }),
      `translate(${U.f(1880 + (1 - k) * 40)},40)`), k));
  },
  // ------------------------------------------------------------------ polaroid
  polaroid(x, y, rot, cont, pie, s = 1) {
    let g = `<g filter="url(#sombraG)">` + S.rect(-220, -250, 440, 520, "#fdfcf7", 6, TINTA, 5) + `</g>`;
    g += `<clipPath id="clipPol"><rect x="-190" y="-220" width="380" height="380"/></clipPath>`;
    g += S.rect(-190, -220, 380, 380, "#bfe3f2") + `<g clip-path="url(#clipPol)">${cont}</g>` + S.rect(-190, -220, 380, 380, "none", 0, TINTA, 4);
    g += S.texto(0, 230, pie, 52, "#3a2a5a", { fuente: "Mano" });
    g += S.rect(-70, -270, 140, 40, "#ffd6e5", 4, "none", 0, `opacity="0.85" transform="rotate(4)"`);
    return S.g(g, `translate(${x},${y}) rotate(${rot}) scale(${s})`);
  },
  // ------------------------------------------------------------------ signo de interrogación enorme
  interrogacion(x, y, k, s = 1) {
    return G.pop(x, y, k, S.texto(8, 150, "?", 420, "#000", { fuente: "Lilita", opacidad: 0.3 }) + S.texto(0, 140, "?", 420, "#ffd23f", { fuente: "Lilita", borde: TINTA, bordeAncho: 22 }), 0);
  },
  // luces de alarma (pantalla)
  alarma(c, intens = 1) {
    const f = (Math.sin(c.t * Math.PI * 3.2) + 1) / 2;
    return c.pantalla(S.rect(0, 0, W, H, "url(#gAlarma)", 0, "none", 0, `opacity="${U.f(f * intens)}"`) + S.rect(0, 0, W, H, "#ff1e2d", 0, "none", 0, `opacity="${U.f(f * 0.12 * intens)}"`));
  },
  // líneas de velocidad (pantalla)
  velocidad(c, k = 1, color = "#fff") {
    if (k <= 0) return "";
    let s = "";
    for (let i = 0; i < 26; i++) {
      const y = U.azar(i * 3.3) * H, L = 200 + U.azar(i) * 500;
      const x = ((U.azar(i * 7.7) * W * 2 - c.t * 3000 * (0.6 + U.azar(i))) % (W + L)) + W;
      s += S.rect(x - L, y, L, 4 + U.azar(i * 2) * 6, color, 3, "none", 0, `opacity="${U.f(0.35 * k)}"`);
    }
    return c.pantalla(s);
  },
  // impactos tipo cómic
  pum(x, y, txt, k, o = {}) {
    if (k <= 0) return "";
    let d = "";
    for (let i = 0; i < 24; i++) {
      const a = i / 24 * Math.PI * 2, r = i % 2 ? 110 : 170;
      d += (i ? "L" : "M") + U.f(Math.cos(a) * r) + "," + U.f(Math.sin(a) * r * 0.7);
    }
    const s = S.path(d + "Z", o.fondo || "#ffd23f", TINTA, 7) + S.texto(0, 24, txt, o.tam || 72, o.color || ROJO, { fuente: "Lilita", borde: "#fff", bordeAncho: 8 });
    return G.seguro(G.pop(x, y, E.back(U.clamp(k)), s, o.rot || -8), o);
  },
  // nube negra (dibujo infantil con ceras)
  nubeNegra(x, y, s = 1, t = 0) {
    let g = "";
    for (const [cx, cy, r] of [[-90, 10, 60], [-20, -30, 80], [70, -10, 70], [120, 30, 50], [10, 40, 70]]) g += S.circ(cx, cy, r, "#2a2733", "#111", 6);
    for (let i = 0; i < 6; i++) g += S.path(`M${-80 + i * 36},${100} l-14,40`, "none", "#5b8bd6", 6);
    for (let i = 0; i < 40; i++) g += S.path(`M${-140 + U.azar(i) * 280},${-60 + U.azar(i + 9) * 140} l${-20 + U.azar(i + 3) * 40},${-8 + U.azar(i + 5) * 16}`, "none", "#111", 4, `opacity="0.5"`);
    return S.g(g, `translate(${x},${y}) scale(${s}) rotate(${U.f(Math.sin(t) * 2)})`);
  },
  // descargo final
  aviso(c, txt) {
    return c.pantalla(G.seguro(S.op(S.texto(960, 1000, txt, 40, "#fff", { peso: 600, opacidad: 0.9, borde: "#000", bordeAncho: 6 }), c.in(0.2, 0.5))));
  },
  // caja de cartón
  caja(x, y, s = 1, o = {}) {
    let g = S.path("M-110,-90 L110,-90 L110,80 L-110,80 Z", "#c99a5b", TINTA, 6);
    g += S.path("M-110,-90 L-140,-140 L80,-140 L110,-90", "#ddb478", TINTA, 6);
    g += S.path("M-30,-90 v170", "none", "#e9d6a8", 14, `opacity="0.8"`);
    if (o.texto) g += S.rect(-80, -20, 160, 60, "#fffbe8", 4, TINTA, 3) + S.texto(0, 20, o.texto, o.tamTexto || 26, ROJO, { fuente: "Rotulador" });
    if (o.abierta) g += S.path("M-110,-90 L-170,-60 L-120,-20 Z", "#ddb478", TINTA, 5) + S.path("M110,-90 L170,-60 L120,-20 Z", "#ddb478", TINTA, 5);
    return S.g(g, `translate(${x},${y}) rotate(${o.rot || 0}) scale(${s})`);
  },
  // lavadora
  lavadora(x, y, s = 1, t = 0, tiembla = 0) {
    const dx = Math.sin(t * 40) * 6 * tiembla, dr = Math.sin(t * 33) * 2 * tiembla;
    let g = S.rect(-150, -320, 300, 320, "#f2f2f6", 18, TINTA, 7) + S.rect(-150, -320, 300, 70, "#dcdce6", 18, TINTA, 7);
    g += S.circ(80, -285, 16, "#9aa", TINTA, 4) + S.rect(-120, -295, 110, 20, "#2a2a3a", 6);
    g += S.circ(0, -130, 100, "#9fb7c9", TINTA, 8) + S.circ(0, -130, 76, "#5f86a8", TINTA, 5);
    // bufanda dando vueltas dentro
    for (let i = 0; i < 5; i++) {
      const a = t * 6 + i * 1.25;
      g += S.circ(Math.cos(a) * 40, -130 + Math.sin(a) * 40, 20, i % 2 ? "#25222c" : "#8d2b3f", TINTA, 3);
    }
    g += S.path("M-50,-170 a76,76 0 0 1 60,-34", "none", "#fff", 8, `opacity="0.5"`);
    return S.g(g, `translate(${U.f(x + dx)},${y}) rotate(${U.f(dr)}) scale(${s})`);
  },
  // escaparate de cristal (roto o no)
  cristales(x, y, k, s = 1) {
    let g = "";
    for (let i = 0; i < 14; i++) {
      const a = U.azar(i) * Math.PI * 2, v = 200 + U.azar(i + 4) * 500;
      const px = Math.cos(a) * v * k, py = Math.sin(a) * v * k + 600 * k * k;
      g += S.path(`M${U.f(px)},${U.f(py)} l${20 + U.azar(i) * 30},${10 + U.azar(i + 1) * 30} l${-30 + U.azar(i + 2) * 20},${20}z`, "#cfeefe", "#7fb5cf", 3, `transform="rotate(${U.f(k * 400 * (U.azar(i + 8) - 0.5))} ${U.f(px)} ${U.f(py)})" opacity="${U.f(1 - k * 0.4)}"`);
    }
    return S.g(g, `translate(${x},${y}) scale(${s})`);
  },
  // foto congelada: borde blanco + texto
  congelado(c, txt, k) {
    // pausa dramática: mismo estilo de texto que el resto del vídeo (sin marco ni desaturado)
    return c.pantalla(G.titular(960, 900, txt, k, { tam: 84, color: "#ffd23f" }));
  },
};
