// Weapons that show what they are. art/arms.py knows where the weapon is in every frame of every hero; here it is given light, sparks, and a stroke through the air.
import { armsAt } from './assets.js';
import { formId } from '../shared/classes.js';
const TAU = Math.PI * 2, KIND = { steel: ['#cfe6ff', '#ffffff'], fire: ['#ff7a2e', '#ffd27a'], frost: ['#6fd4ff', '#eafcff'], volt: ['#ffe14d', '#fffce0'], light: ['#ffe9a0', '#ffffff'], void: ['#a04dff', '#e9c4ff'], terra: ['#8fdc4a', '#e2ffb0'], blood: ['#ff3a5c', '#ffb3c0'], gold: ['#ffc23d', '#fff3c0'], wind: ['#5fe8c0', '#eafff8'] };
const hash = (n) => { const v = Math.sin(n * 127.1) * 43758.5453; return v - Math.floor(v); };
// how a weapon is swung. The others shoot, play or read
const SWUNG = new Set(['vanguard', 'shade', 'tinker', 'novice', 'acolyte']);

let T = null, base = null; const raw = new Map();
function pose(form, a, i, d, k, out) { // from the hand to the tip, and whether it is in front of the body
  const F = T.a[form]; if (!F || !(a in base)) return null; let b = raw.get(form); if (!b) raw.set(form, b = Uint8Array.from(atob(F[1]), (c) => c.charCodeAt(0))); const n = F[0] ? 2 : 1; if (k >= n) return null;
  const o = (((base[a] + i) * 8 + d) * n + k) * 5; out[0] = b[o] - 128; out[1] = b[o + 1] - 128; out[2] = b[o + 2] - 128; out[3] = b[o + 3] - 160; out[4] = b[o + 4]; return out;
}
function ready() { if (T) return true; const m = armsAt(); if (!m) return false; T = m; base = {}; let n = 0; for (const a in m.anims) { base[a] = n; n += m.anims[a]; } return true; }
const A0 = [], A1 = [], B0 = [];

// behind the figure: a glow that the body stands in front of
export function armGlow(R, e, key, X, Y) {
  const w = e.wg; if (!w || !e.l || !ready()) return; const m = /^([a-z]+)(\d)(\d+)$/.exec(key); if (!m || m[1] === 'dead') return; const n = +w.at(-1), C = KIND[w.slice(0, -1)] || KIND.steel, g = R.g, f = formId(e.l, e.tr), k0 = 0.8 + 0.2 * Math.sin(R.t * 3.1 + e.i);
  for (let k = 0; k < 2; k++) { const p = pose(f, m[1], +m[3], +m[2], k, A0); if (!p) break; g.save(); g.globalCompositeOperation = 'lighter'; g.lineCap = 'round'; g.strokeStyle = C[0]; const x1 = p[0] * 0.75 + p[2] * 0.25, y1 = p[1] * 0.75 + p[3] * 0.25;
    for (const [width, a] of n > 2 ? [[13, 0.13], [8, 0.2], [5, 0.34]] : n > 1 ? [[9, 0.16], [5, 0.3]] : [[6, 0.24]]) { g.globalAlpha = a * k0 * (R.calm ? 0.6 : 1); g.lineWidth = width; g.beginPath(); g.moveTo(X + x1, Y + y1); g.lineTo(X + p[2], Y + p[3]); g.stroke(); }
    g.restore(); if (n > 1) R.lights.push([X + p[2], Y + p[3], 22 + n * 12, C[0]]); }
}

// in front: what comes off it, and the trail of a blow
export function armSparks(R, e, key, X, Y) {
  if (!e.l || (e.hid && e.i !== R.me) || !ready()) return; const m = /^([a-z]+)(\d)(\d+)$/.exec(key); if (!m || m[1] === 'dead') return; const w = e.wg || '', n = w ? +w.at(-1) : 0, kind = w.slice(0, -1), C = KIND[kind] || KIND.steel, g = R.g, f = formId(e.l, e.tr), a = m[1], i = +m[3], d = +m[2], t = R.t + e.i * 0.37;
  if (a === 'attack' && i > 0 && SWUNG.has(e.l)) stroke(R, e, f, i, d, X, Y, C, n);
  if (!n) return; g.save();
  for (let k = 0; k < 2; k++) {
    const p = pose(f, a, i, d, k, A0); if (!p) break; const [x0, y0, x1, y1, front] = p, L = Math.hypot(x1 - x0, y1 - y0) || 1, at = (u) => [X + x0 + (x1 - x0) * u, Y + y0 + (y1 - y0) * u];
    if (front && kind !== 'steel') { g.globalCompositeOperation = 'lighter'; g.globalAlpha = 0.1 + n * 0.07; g.strokeStyle = C[0]; g.lineWidth = 3; g.beginPath(); g.moveTo(...at(0.25)); g.lineTo(...at(1)); g.stroke(); g.globalCompositeOperation = 'source-over'; }
    if (front && kind === 'steel') { const u = (t * 0.55 + k * 0.4) % 2.2; if (u < 1) { const [x, y] = at(0.2 + u * 0.8); g.globalAlpha = Math.sin(u * Math.PI); g.fillStyle = '#fff'; g.fillRect(Math.round(x) - 1, Math.round(y) - 1, 2, 2); if (n > 1) { g.globalAlpha *= 0.7; g.fillRect(Math.round(x) - 3, Math.round(y), 6, 1); g.fillRect(Math.round(x), Math.round(y) - 3, 1, 6); } } }
    if (kind === 'volt' || (n === 4 && kind === 'steel')) { const c = Math.floor(t * 14); if (hash(c + k * 7) < 0.16 + n * 0.09) { g.globalCompositeOperation = 'lighter'; g.globalAlpha = 0.9; g.strokeStyle = C[1]; g.lineWidth = 1; g.beginPath(); for (let j = 0; j <= 5; j++) { const [x, y] = at(j / 5), q = j % 5 ? (hash(c * 3 + j) - 0.5) * 9 : 0; g[j ? 'lineTo' : 'moveTo'](x - (q * (y1 - y0)) / L, y + (q * (x1 - x0)) / L); } g.stroke(); g.globalCompositeOperation = 'source-over'; } }
    const N = R.calm ? n : kind === 'steel' ? (n > 2 ? n : 0) : 2 + n * 2, V = SPEED[kind] || 0.8;
    for (let j = 0; j < N; j++) {
      const v = t * V + hash(j * 3 + k * 11), c = Math.floor(v), h = v - c, u = 0.25 + 0.75 * hash(c * 5 + j * 1.7), z = hash(c * 2.3 + j); let [x, y] = at(u), s = z < 0.35 && n > 1 ? 2 : 1; g.globalAlpha = Math.min(1, (1 - h) * 1.7) * Math.min(1, h * 6); g.fillStyle = z < 0.4 ? C[1] : C[0];
      if (kind === 'fire') { y -= h * (10 + n * 3); x += Math.sin(h * 7 + j) * 2; if (h > 0.6) g.fillStyle = '#c23a1e'; else s = Math.max(s, h < 0.3 ? 2 : 1); } else if (kind === 'frost') { y += h * 13; x += Math.sin(h * 5 + j * 2) * 3; if (z < 0.3) { g.fillRect(Math.round(x) - 1, Math.round(y), 3, 1); g.fillRect(Math.round(x), Math.round(y) - 1, 1, 3); continue; } }
      else if (kind === 'blood') { y += h * h * 20; s = 1; if (h < 0.7) { g.fillRect(Math.round(x), Math.round(y) - 1, 1, 3); continue; } } else if (kind === 'terra') { x += Math.sin(h * 5 + j) * 6; y += h * 9; s = 2; } else if (kind === 'wind') { x += (h - 0.5) * 16; y -= Math.sin(h * Math.PI) * 5; g.fillRect(Math.round(x), Math.round(y), 4, 1); continue; }
      else if (kind === 'void') { const q = (1 - h) * (8 + n * 2), b = j * 2.4 + h * 4; [x, y] = at(0.55 + 0.45 * hash(j)); x += Math.cos(b) * q; y += Math.sin(b) * q * 0.8; g.globalAlpha = Math.min(1, h * 1.6); } else if (kind === 'gold' || kind === 'light' || kind === 'steel') { y -= h * (kind === 'light' ? 9 : 4); if (z < 0.5) { const q = Math.round(Math.sin(h * Math.PI) * (n > 2 ? 3 : 2)); g.fillRect(Math.round(x) - q, Math.round(y), q * 2 + 1, 1); g.fillRect(Math.round(x), Math.round(y) - q, 1, q * 2 + 1); continue; } }
      g.fillRect(Math.round(x), Math.round(y), s, s);
    }
  } g.restore();
}
const SPEED = { fire: 1.5, frost: 0.7, volt: 1.2, light: 0.6, void: 0.8, terra: 0.55, blood: 0.9, gold: 0.9, wind: 1.4, steel: 0.5 };

// the way that the weapon has just come: from pose to pose, round the hand
function stroke(R, e, f, i, d, X, Y, C, n) {
  const q = Math.min(0.999, ((R.t - (e.at || 0)) / (e.dur || 0.5)) * 6 - i), from = Math.max(0, i - 1.3 + q * 1.1), g = R.g, S = 9; if (from >= i) return; g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = C[0];
  for (let k = 0; k < 2; k++) {
    let last = null; for (let s = 0; s <= S; s++) {
      const u = from + ((i - from) * s) / S, j = Math.min(i - 1, Math.floor(u)), v = u - j, a = pose(f, 'attack', j, d, k, A1), b = a && pose(f, 'attack', j + 1, d, k, B0); if (!b) { last = null; break; }
      const la = Math.hypot(a[2] - a[0], a[3] - a[1]), lb = Math.hypot(b[2] - b[0], b[3] - b[1]), wa = Math.atan2(a[3] - a[1], a[2] - a[0]); let dw = Math.atan2(b[3] - b[1], b[2] - b[0]) - wa; dw -= TAU * Math.round(dw / TAU); const l = la + (lb - la) * v, w = wa + dw * v, hx = X + a[0] + (b[0] - a[0]) * v, hy = Y + a[1] + (b[1] - a[1]) * v, c = Math.cos(w) * l, z = Math.sin(w) * l, P = [hx + c * 0.45, hy + z * 0.45, hx + c * 1.05, hy + z * 1.05];
      if (last) { g.globalAlpha = (s / S) ** 2 * (n ? 0.5 + n * 0.08 : 0.3) * (R.calm ? 0.6 : 1); g.beginPath(); g.moveTo(last[0], last[1]); g.lineTo(last[2], last[3]); g.lineTo(P[2], P[3]); g.lineTo(P[0], P[1]); g.fill(); } last = P;
    }
  } g.restore();
}
