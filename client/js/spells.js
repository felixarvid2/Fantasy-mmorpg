// Pictures for the skills of the later forms. A skill carries a recipe such as "flask:fire boom:fire ring3:gold jolt": words with an
// optional number, "!" for "around the caster" and a colour. Whatever comes after something that flies waits until it has landed.
const TAU = Math.PI * 2, rnd = (a, b) => a + Math.random() * (b - a), any = (l) => l[Math.floor(Math.random() * l.length)];
const cooked = new Map();
export const words = (v) => { if (!cooked.has(v)) cooked.set(v, v.split(' ').map((w) => { const q = /^([a-z]+?)(\d+)?(!)?(?::([a-z]+))?$/.exec(w); return { w: q[1], n: +(q[2] || 1), own: !!q[3], c: q[4] }; })); return cooked.get(v); };

// ---- small things that fly. (g, x, y, angle on the screen, colours, seconds, 1 or -1 for the way it faces)
const turned = (g, x, y, a, f) => { g.save(); g.translate(Math.round(x), Math.round(y)); g.rotate(a); f(); g.restore(); };
export const PIC = {
  card(g, x, y, a, c, t) { turned(g, x, y, t * 16, () => { g.fillStyle = c[3] || c[2]; g.fillRect(-6, -8, 12, 16); g.fillStyle = '#ffffff'; g.fillRect(-5, -7, 10, 14); g.fillStyle = c[2]; g.fillRect(-1, -4, 2, 8); g.fillRect(-3, -1, 6, 2); g.fillRect(-4, -6, 2, 2); g.fillRect(2, 4, 2, 2); }); },
  flask(g, x, y, a, c, t) { turned(g, x, y, t * 9, () => { g.fillStyle = '#1b1626'; g.fillRect(-3, -11, 6, 7); g.beginPath(); g.arc(0, 1, 8, 0, TAU); g.fill(); g.fillStyle = c[1]; g.beginPath(); g.arc(0, 1, 6.4, 0, TAU); g.fill(); g.fillStyle = c[0]; g.fillRect(-4, -3, 3, 3); g.fillStyle = '#cfe0ee'; g.fillRect(-2, -9, 4, 4); g.fillStyle = '#8a5a34'; g.fillRect(-2, -12, 4, 3); }); },
  stone(g, x, y, a, c, t) { turned(g, x, y, t * 10, () => { g.fillStyle = '#4a4656'; g.fillRect(-6, -4, 12, 8); g.fillRect(-4, -6, 8, 12); g.fillStyle = '#a7a3b4'; g.fillRect(-5, -4, 8, 5); g.fillStyle = '#dcd9e6'; g.fillRect(-4, -4, 3, 2); }); },
  bird(g, x, y, a, c, t, w) { const f = Math.sin(t * 26) * 9; g.fillStyle = '#2a1c18'; g.beginPath(); g.ellipse(x, y, 11, 5, 0, 0, TAU); g.fill(); g.fillStyle = '#9a6b42'; g.beginPath(); g.ellipse(x, y - 1, 9, 3.6, 0, 0, TAU); g.fill(); g.fillStyle = '#e9d7b6'; g.fillRect(x + 7 * w - 3, y - 6, 6, 5); g.fillStyle = c[1]; g.fillRect(x + 11 * w - 2, y - 4, 4, 2); for (const [k, col] of [[0, '#2a1c18'], [2, '#c79a63']]) { g.fillStyle = col; g.beginPath(); g.moveTo(x + 4 * w, y - 2); g.lineTo(x - 5 * w, y - 2); g.lineTo(x - (13 - k) * w, y - 12 - f + k); g.closePath(); g.fill(); } },
  boat(g, x, y, a, c, t, w) { const up = Math.round(Math.sin(t * 6) * 2); y += up; g.globalAlpha *= 0.92; g.fillStyle = c[3] || c[2]; g.beginPath(); g.moveTo(x - 34, y - 6); g.quadraticCurveTo(x, y + 22, x + 34, y - 6); g.lineTo(x + 26, y + 6); g.lineTo(x - 26, y + 6); g.closePath(); g.fill(); g.fillStyle = c[2]; g.fillRect(x - 26, y, 52, 4); g.fillStyle = c[1]; g.fillRect(x - 28, y - 3, 56, 2); g.fillStyle = '#1c1230'; g.fillRect(x - 5, y - 30, 10, 28); g.fillRect(x - 7, y - 36, 14, 12); g.fillStyle = c[0]; g.fillRect(x + (w > 0 ? 1 : -5), y - 31, 4, 2); g.fillStyle = '#6a4a34'; g.fillRect(x - 13 * w, y - 34, 2, 44); g.fillStyle = '#ffe6a0'; g.fillRect(x + 28 * w - 3, y - 20, 6, 8); g.fillStyle = '#ffffff'; g.fillRect(x + 28 * w - 1, y - 18, 2, 3); },
  fist(g, x, y, a, c, t) { g.fillStyle = c[3] || c[2]; g.fillRect(x - 8, y - 7, 16, 14); g.fillStyle = c[1]; g.fillRect(x - 7, y - 6, 14, 12); g.fillStyle = c[0]; for (let i = 0; i < 4; i++) g.fillRect(x - 6 + i * 3.4, y - 6, 2, 7); },
  star(g, x, y, a, c, t) { turned(g, x, y, t * 7, () => { for (const [r, col] of [[10, c[2]], [7, c[1]], [3, c[0]]]) { g.fillStyle = col; g.beginPath(); for (let i = 0; i < 10; i++) { const q = i * TAU / 10, d = i % 2 ? r * 0.45 : r; g.lineTo(Math.cos(q) * d, Math.sin(q) * d); } g.closePath(); g.fill(); } }); },
};
// things that drift down by themselves: petals, coins, snow, guests
export function drawBit(g, e, X, Y, f) {
  const c = e.c, z = e.up ? 8 + f * e.h : e.h * (1 - f), x = Math.round(X + Math.sin(e.t * e.w + e.s) * 9), y = Math.round(Y - z); g.globalAlpha = Math.min(1, f * 6, (1 - f) * 3) * (e.what === 'guest' ? 0.75 : 1);
  if (e.what === 'petal') { const k = Math.abs(Math.sin(e.t * 5 + e.s)); g.fillStyle = c[2]; g.fillRect(x - 3, y - 1, 6, 3); g.fillStyle = c[1]; g.fillRect(x - 3, y - Math.round(k * 2), 5, 2 + Math.round(k)); g.fillStyle = c[0]; g.fillRect(x - 1, y - 1, 2, 1); }
  else if (e.what === 'coin') { const k = Math.max(1, Math.round(Math.abs(Math.cos(e.t * 9 + e.s)) * 4)); g.fillStyle = '#a86a2a'; g.fillRect(x - k - 1, y - 4, k * 2 + 2, 9); g.fillStyle = '#f2b63d'; g.fillRect(x - k, y - 3, k * 2, 7); g.fillStyle = '#ffeaa0'; g.fillRect(x - k, y - 3, Math.max(1, k), 3); }
  else if (e.what === 'snow') { g.fillStyle = c[1]; g.fillRect(x - 2, y, 5, 1); g.fillRect(x, y - 2, 1, 5); g.fillStyle = c[0]; g.fillRect(x - 1, y - 1, 3, 3); }
  else if (e.what === 'guest') { for (const [k, col] of [[2, c[3] || c[2]], [0, c[1]]]) { g.fillStyle = col; g.beginPath(); g.arc(x, y - 12, 8 + k, Math.PI, 0); g.fill(); g.fillRect(x - 8 - k, y - 12, 16 + k * 2, 13); for (let i = 0; i < 4; i++) g.fillRect(x - 8 - k + i * 4.6, y + 1, 3 + k * 0.7, 3 + ((i + Math.floor(e.t * 8)) % 2) * 3 + k); } g.fillStyle = '#1a1030'; g.fillRect(x - 5, y - 13, 3, 5); g.fillRect(x + 2, y - 13, 3, 5); g.fillRect(x - 1, y - 6, 3, 3); }
  g.globalAlpha = 1;
}
const bits = (X, what, x, y, r, c, n, o = {}) => { for (let i = 0; i < n; i++) { const a = Math.random() * TAU, d = Math.sqrt(Math.random()) * r; X.add('bit', { what, x: x + Math.cos(a) * d, y: y + Math.sin(a) * d, c: X.ramp(c), life: rnd(0.8, 1.3), h: rnd(40, 80), w: rnd(3, 6), s: Math.random() * 9, delay: Math.random() * 0.25, ...o }); } };
const flock = (X, x, y, c, end, o = {}) => { const s = Math.random() < 0.5 ? -1 : 1; X.shot({ x: x - 3.4 * s - 1.6, y: y + 3.4 * s - 1.6 }, { x, y }, c, { pic: 'bird', z: 24, speed: 13, arc: 46, ...o, end }); };

export function cook(X, v, m, a, b, P, el, ang) {
  const L = words(v), x = m.x, y = m.y, r = m.r || 1.5, dx = x - P.x, dy = y - P.y, far = Math.hypot(dx, dy) || 1;
  const go = (i) => {
    for (; i < L.length; i++) {
      const { w, n, own, c: col } = L[i], c = col || el, q = own ? P : b && !m.r ? b : { x, y }, R = own ? (m.r || 1.4) : r, next = i + 1;
      const fly = (o, k = 1) => { for (let j = 0; j < k; j++) X.shot(P, b || { x, y }, c, { trail: c, speed: 20, delay: j * 0.06, ...o, end: j === k - 1 ? () => go(next) : (e) => X.burst(e.x, e.y, 18, c, 6) }); };
      switch (w) {
        // these arrive first, and the rest of the recipe waits for them
        case 'orb': fly({ s: 9, light: 70 }); return; case 'orbs': fly({ s: 6, arc: 18 }, n); return; case 'arrows': fly({ arrow: true, s: 3, speed: 24 }, Math.min(8, n)); return;
        case 'cards': fly({ pic: 'card', trail: null, speed: 17 }, Math.min(8, n)); return; case 'note': fly({ note: true, s: 11, speed: 14 }); return; case 'stone': fly({ pic: 'stone', trail: 'dust', arc: 26, speed: 15 }); return;
        case 'flask': if (own) { bits(X, 'petal', q.x, q.y, 0.7, c, 6); break; } fly({ pic: 'flask', arc: 44, speed: 13 }); return;
        case 'bird': if (own) { flock(X, q.x, q.y, c, () => X.puff(q.x, q.y, 3, 0.4)); break; } for (let j = 0; j < n; j++) flock(X, q.x, q.y, c, j === n - 1 ? () => go(next) : () => X.slash(q.x, q.y, rnd(0, 6), 'blood'), { delay: j * 0.13 }); return;
        case 'fall': X.add('fall', { x: q.x, y: q.y, c: X.ramp(c), life: 0.5, big: true, light: 90, b: { x: q.x, y: q.y }, end: () => go(next) }); return;
        case 'boat': { const k = 11; X.shot(P, { x: P.x + (dx / far) * k, y: P.y + (dy / far) * k }, c, { pic: 'boat', z: 8, speed: 13, trail: c, light: 90 }); break; }
        case 'chain': { let p = { x: P.x, y: P.y }; (m.to || [[x, y]]).forEach(([u, t], j) => { X.shot(p, { x: u, y: t }, c, { s: 6, trail: c, speed: 26, delay: j * 0.09, end: (e) => { X.anim('impact', e.x, e.y, c, 0.3, { z: 18, s: 1 }); X.ring(e.x, e.y, 0.9, c); X.burst(e.x, e.y, 18, c, 10); if (c === 'volt') X.bolt(e.x, e.y); } }); X.add('rail', { a: p, b: { x: u, y: t }, c: X.ramp(c), life: 0.45, delay: 0.05 + j * 0.09 }); p = { x: u, y: t }; }); break; }
        case 'rail': X.add('rail', { a: { x: P.x, y: P.y }, b: { x: P.x + (dx / far) * Math.max(far, 6), y: P.y + (dy / far) * Math.max(far, 6) }, c: X.ramp(c), life: 0.4, light: 60 }); break;
        case 'line': for (let j = 1; j < 11; j++) { const u = P.x + (dx / far) * j, t = P.y + (dy / far) * j; X.spike(u + rnd(-0.25, 0.25), t + rnd(-0.25, 0.25), c, { delay: j * 0.035, life: 0.6 }); X.anim('puff', u, t, c === 'void' ? 'void' : 'dust', 0.5, { delay: j * 0.035 }); X.part(u, t, 6, { vz: 60, g: 90, c: X.ramp(c), life: 0.6, delay: j * 0.035 }); } break;
        case 'slash': for (let j = 0; j < Math.min(10, n); j++) X.slash(q.x + (j ? rnd(-0.25, 0.25) : 0), q.y + (j ? rnd(-0.25, 0.25) : 0), ang + j * 1.9, c, { delay: j * 0.055, r: 34 + (n === 1 ? 8 : 0), life: 0.28, flip: j % 2 }); break;
        case 'fan': for (let j = 0; j < n; j++) for (let k = -1; k < 2; k++) X.slash(q.x, q.y, ang + k * 0.7 + j * 2.1, k ? c : 'light', { delay: j * 0.1 + (k + 1) * 0.03, r: 36, life: 0.26, flip: j % 2 }); bits(X, 'petal', q.x, q.y, 0.8, c, 4); break;
        case 'punch': for (let j = 0; j < Math.min(12, n); j++) { const u = q.x + rnd(-0.35, 0.35), t = q.y + rnd(-0.35, 0.35), z = rnd(12, 40); X.anim('impact', u, t, c, 0.26, { z, s: rnd(0.7, 1.15), delay: j * 0.05 }); X.shot({ x: P.x + (u - P.x) * 0.45, y: P.y + (t - P.y) * 0.45 }, { x: u, y: t }, c, { pic: 'fist', z, speed: 12, delay: j * 0.05 }); } X.ring(q.x, q.y, 1, c); break;
        case 'spin': X.add('spin', { x: q.x, y: q.y, r: Math.min(R, 4), c: X.ramp(c), life: 0.5, n: 3 }); X.ring(q.x, q.y, R, c, 0.4); break;
        case 'boom': X.boom(q.x, q.y, Math.min(3.4, Math.max(1.2, R * 0.85)), c); break; case 'ring': for (let j = 0; j < n; j++) X.ring(q.x, q.y, R * (0.8 + j * 0.35), c, 0.55, { delay: j * 0.09 }); break;
        case 'rune': X.rune(q.x, q.y, own && !m.r ? 2.2 : R, c, 1.1); break; case 'beam': X.beam(q.x, q.y, c, { w: 24, life: 0.8 }); break; case 'bolt': for (let j = 0; j < n; j++) X.bolt(q.x + (n > 1 ? rnd(-0.8, 0.8) : 0), q.y + (n > 1 ? rnd(-0.8, 0.8) : 0), c, { delay: j * 0.08 }); break;
        case 'spikes': for (let j = 0; j < n; j++) { const t = (j / n) * TAU, d = m.r ? rnd(0.4, 1) * R : 1.3; X.spike(q.x + Math.cos(t) * d, q.y + Math.sin(t) * d, c, { delay: d * 0.05, life: 0.9 }); } break;
        case 'burst': X.burst(q.x, q.y, 18, c, 26, 3); break; case 'rise': X.rise(q.x, q.y, Math.min(2, own ? 1 : R * 0.7), c, 28); break; case 'suck': X.suck(q.x, q.y, Math.max(1.6, R), c, 26); break; case 'vortex': X.anim('vortex', q.x, q.y, c, 0.9, { floor: true, r: Math.max(1.6, R), loop: 0.5 }); break;
        case 'dust': X.puff(q.x, q.y, 5, 0.5); break; case 'smoke': X.puff(q.x, q.y, 9, 0.9, c); X.puff(q.x, q.y, 6, 0.3, c); break; case 'waves': X.waves(q.x, q.y, own ? 4 : R + 1, c, 4); break; case 'notes': X.notes(q.x, q.y, 1.6, c, 14); break;
        case 'feathers': for (let j = 0; j < 8; j++) X.add('feather', { x: q.x, y: q.y, i: j, c: X.ramp('light'), life: 1.2 }); break; case 'petals': bits(X, 'petal', q.x, q.y, Math.max(0.9, R * 0.7), c, 18); break; case 'coins': bits(X, 'coin', q.x, q.y, 0.7, 'gold', 9, { up: false, h: 46 }); break;
        case 'ghosts': bits(X, 'guest', q.x, q.y, Math.max(0.7, R * 0.6), c, Math.min(6, 2 + Math.round(R)), { up: true, h: 34 }); break; case 'puddle': X.rune(q.x, q.y, Math.max(1.2, R * 0.8), c, 1.2); X.rise(q.x, q.y, R * 0.7, c, 16); break;
        case 'hounds': for (let j = 0; j < 5; j++) { const o = rnd(-0.8, 0.8); X.shot({ x: P.x - (dy / far) * o, y: P.y + (dx / far) * o }, { x: P.x + (dx / far) * 9 - (dy / far) * o, y: P.y + (dy / far) * 9 + (dx / far) * o }, c, { hound: true, s: 9, trail: 'dust', speed: 14, z: 8, delay: j * 0.08 }); } break;
        case 'target': X.add('lock', { x: q.x, y: q.y, r: Math.max(1.1, m.r || 1.1), c: X.ramp(c), life: 0.9 }); break; case 'drainb': if (b) for (let j = 0; j < 5; j++) X.shot(b, { x: P.x, y: P.y }, c, { s: 4, trail: c, arc: rnd(-10, 34), speed: 9, delay: j * 0.06 }); break;
        case 'steam': case 'mist': X.puff(q.x, q.y, 6, R * 0.6, c); break; case 'jolt': X.jolt(6); break;
        default: X.ring(q.x, q.y, R, c);
      }
    }
  };
  go(0);
}
// once per frame for every field on the ground
export function simmer(X, v, f, dt, at, go) {
  const L = words(v); for (const { w, n, c } of L) switch (w) {
    case 'arrows': if (go(16)) { const [x, y] = at(); X.add('fall', { x, y, c: X.ramp(c), life: 0.28, arrow: true, end: undefined }); } if (go(3)) X.ring(...at(), 0.5, c); break; case 'stars': if (go(7)) { const [x, y] = at(); X.shot({ x: x - 2.6, y: y - 2.6 }, { x, y }, c, { pic: 'star', z: 6, arc: 0, speed: 9, trail: 'light', end: (q) => { X.anim('impact', q.x, q.y, c, 0.3, { z: 8, s: 1 }); X.burst(q.x, q.y, 8, 'light', 10); } }); } break;
    case 'shells': case 'flasks': if (go(w === 'shells' ? 5 : 6)) { const o = X.at ? X.at(f.o) : null, [x, y] = at(), k = w === 'flasks' ? any(['terra', 'fire', 'void', 'cyan', 'gold']) : c; X.shot(o || { x: x - 4, y: y - 4 }, { x, y }, k, { ...(w === 'flasks' ? { pic: 'flask' } : { s: 7, bomb: true }), arc: 70, speed: 13, trail: k, end: (q) => X.boom(q.x, q.y, 1.1, k) }); } break;
    case 'birds': if (go(8)) { const [x, y] = at(); flock(X, x, y, c, (q) => X.slash(q.x, q.y, rnd(0, 6), 'blood')); } break; case 'hounds': if (go(8)) { const o = rnd(-f.r, f.r) * 0.8, k = f.r * 1.3; X.shot({ x: f.x - k, y: f.y + o }, { x: f.x + k, y: f.y + o + rnd(-0.6, 0.6) }, any([c, 'light', 'cyan']), { hound: true, s: 9, trail: c, speed: 13, z: 8, light: 40 }); } if (go(6)) X.puff(...at(), 1, 0.3); break;
    case 'mist': if (go(12)) X.puff(...at(), 1, 0.4, c); if (go(14)) X.rise(...at(), 0.1, c, 1); break; case 'steam': if (go(8)) { const [x, y] = [f.x, f.y]; X.part(x + rnd(-0.3, 0.3), y + rnd(-0.3, 0.3), 14, { vz: rnd(20, 40), c: X.ramp('dust'), life: 1.1, s: 3 }); } if (go(14)) X.rise(...at(), 0.1, c, 1); break;
    case 'snow': if (go(34)) bits(X, 'snow', ...at(), 0.1, c, 1, { delay: 0, h: rnd(60, 120) }); if (go(5)) X.spike(...at(), c); break; case 'flames': if (go(30)) { const [x, y] = at(); X.part(x, y, 2, { vz: rnd(30, 70), c: X.ramp(c), life: rnd(0.4, 0.8), s: 3 }); } if (go(4)) { const [x, y] = at(); X.anim('boom', x, y, c, 0.5, { s: 0.5, z: 4, light: 60 }); } break;
    case 'ghosts': if (go(4)) bits(X, 'guest', ...at(), 0.1, c, 1, { up: true, delay: 0, h: 40 }); break; case 'petals': if (go(22)) bits(X, 'petal', ...at(), 0.1, c, 1, { delay: 0 }); break; case 'punch': if (go(12)) { const [x, y] = at(); X.anim('impact', x, y, c, 0.25, { z: rnd(10, 34), s: rnd(0.6, 1) }); } break;
    case 'slash': if (go(8)) X.slash(...at(), Math.random() * 6, c, { r: 30 }); break; case 'spin': if (go(4)) X.add('spin', { x: f.x, y: f.y, r: f.r, c: X.ramp(c), life: 0.5, n: 3 }); break; case 'bolt': if (go(5 * n)) X.bolt(...at(), c); break; case 'beam': if (go(5)) X.beam(...at(), c, { w: 14, life: 0.35 }); break;
    case 'burst': if (go(5)) X.burst(...at(), 14, c, 8); break; case 'rise': if (go(18)) X.rise(...at(), 0.1, c, 1); break; case 'waves': if (go(3)) X.waves(f.x, f.y, f.r, c, 2); break; case 'notes': if (go(7)) X.notes(...at(), 0.1, c, 1); break; case 'ring': if (go(2)) X.ring(f.x, f.y, f.r, c, 0.7); break;
    case 'suck': if (go(40)) X.suck(f.x, f.y, f.r, c, 2); break; case 'dust': if (go(8)) X.puff(...at(), 1, 0.3); break;
  }
}
