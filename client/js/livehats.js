// Cosimo Felt's hats, which do something (shared/hatter.js). Everything here is drawn around the head that wears it, a frame at a time: no hat keeps anything but the time of the last thing that happened to it.
import { drawHat, hatSheet } from './assets.js';
import { sky } from '../shared/sky.js';
import { HATS } from '../shared/hatter.js';

const TAU = Math.PI * 2, frac = (v) => v - Math.floor(v), rnd = (n) => frac(Math.sin(n * 127.1 + 11.7) * 43758.5);
const dayOf = (r) => (r.sky || sky(r.clock || 0)).t;
const box = (g, x, y, w, h, c) => { g.fillStyle = c; g.fillRect(Math.round(x), Math.round(y), w, h); };
const SEASON = (t) => (t < 0.2 || t > 0.86 ? 3 : t < 0.42 ? 0 : t < 0.66 ? 1 : 2), LEAF = [['#ffc4dc', '#ffe6f0'], ['#7fd06a', '#a8e58c'], ['#f08a3a', '#f4c04a'], ['#ffffff', '#dfeeff']];
const wet = (r) => r.wx && r.wx.k === 'rain' && r.wx.p > 0.2, still = (r, e) => r.t - (e.hMove ?? -9), since = (r, e) => r.t - (e.hatGo ?? -99);
const secret = (r, e) => { // something in the grass that nobody has looked at yet
  if (r.t < (e.hNext || 0)) return e.hSee; e.hNext = r.t + 0.5; const st = r.state; e.hSee = false; if (!st || !st.ents || e.i !== st.me) return false;
  for (const q of st.ents.values()) if ((q.od || q.sy) && Math.hypot(q.x - e.x, q.y - e.y) < 11 && !(q.od ? st.odd && st.odd.includes(q.od) : st.vaults && st.vaults.h.includes(`w:${q.sy}`))) { e.hSee = true; break; } return e.hSee;
};
// which picture of the hat is showing
export function hatLook(r, e) {
  const k = e.co; if (!Object.hasOwn(HATS, k)) return k; if (e.path) e.hMove = r.t; if (e.shakeT > 0 || e.flash > 0) e.hHurt = r.t;
  if (k === 'jack') return r.t - (e.hHurt ?? -9) < 1.5 ? 'jackx' : k; if (k === 'mill') { e.hTurn = (e.hTurn || 0) + Math.min(0.1, Math.max(0, r.t - (e.hAt ?? r.t))) * (e.path ? 13 : wet(r) ? 8 : 3); e.hAt = r.t; return ['mill', 'millb', 'millc'][Math.floor(e.hTurn) % 3]; }
  if (k === 'tree') return ['tree', 'treeb', 'treec', 'treed'][SEASON(dayOf(r))]; if (k === 'kettle') return e.sit ? 'kettlex' : k; if (k === 'boo') return still(r, e) < 0.8 ? 'boox' : k; if (k === 'brol') return wet(r) ? 'brolx' : k;
  if (k === 'nest') return secret(r, e) && Math.floor(r.t * 6) % 2 ? 'nestx' : k; return k;
}
// how far a hat has managed to lift the one who is wearing it
export const hatLift = (r, e) => (e.co === 'ufo' && !e.sit && !e.dead && !e.mo ? Math.round(Math.min(7, Math.max(0, still(r, e) - 3) * 3) * (1 + Math.sin(r.t * 2.2) * 0.25)) : 0);
const BACK = { // drawn before the hat
  orr(r, g, x, y) { orbits(r, g, x, y, true); },
  ufo(r, g, x, y, e, foot) { const q = Math.min(1, Math.max(0, still(r, e) - 2.4)); if (q <= 0 || e.sit) return; g.globalAlpha = q * (0.2 + 0.05 * Math.sin(r.t * 9)); g.fillStyle = '#8dffc8'; g.beginPath(); g.moveTo(x - 7, y - 9); g.lineTo(x + 7, y - 9); g.lineTo(x + 19, foot); g.ellipse(x, foot, 19, 8, 0, 0, Math.PI); g.closePath(); g.fill(); g.globalAlpha = 1; r.lights.push([x, foot - 12, 74 * q, '#6affc0']); },
};
function orbits(r, g, x, y, back) { [['#ff9a5a', 9, 0.9, 2], ['#5fc8ff', 13, 0.6, 3], ['#ffd76a', 17, 0.42, 4], ['#c99bff', 21, 0.3, 3]].forEach(([c, R, v, s], i) => { const a = r.t * v * 2 + i * 1.9, d = Math.sin(a); if (d < 0 !== back) return; const px = x + Math.cos(a) * R, py = y - 13 + d * R * 0.34; box(g, px - s / 2, py - s / 2, s, s, c); box(g, px - s / 2, py - s / 2, 1, 1, '#fff'); if (i === 2) box(g, px - 4, py, 8, 1, '#e8b04a'); if (i === 1 && frac(r.t * 0.7) < 0.5) box(g, px, py, 1, 1, '#ffef9a'); }); } // one of them is inhabited: somebody has got a lamp on
const FRONT = {
  cloud(r, g, x, y, e, foot) {
    const lo = y - 9, h = foot - lo; for (let i = 0; i < 13; i++) { const q = frac(r.t * 1.5 + rnd(i)), px = x - 11 + rnd(i + 20) * 23; if (q > 0.93) { box(g, px - 1, foot - 1, 3, 1, '#cfeaff'); continue; } box(g, px, lo + q * h, 1, 4, i % 3 ? '#4f94f0' : '#e6f5ff'); }
    const f = frac(r.t / 11 + (e.i % 7) * 0.13) * 11; if (f < 0.16 || (f > 0.24 && f < 0.32)) { if (!r.calm) { g.strokeStyle = '#fff6b0'; g.lineWidth = 1; g.beginPath(); g.moveTo(x + 3, lo); g.lineTo(x - 1, lo + 5); g.lineTo(x + 2, lo + 6); g.lineTo(x - 2, lo + 12); g.stroke(); } r.lights.push([x, lo, r.calm ? 40 : 90, '#cfe0ff']); }
  },
  tub(r, g, x, y) { for (let i = 0; i < 7; i++) { const n = Math.floor(r.t * 0.45 + rnd(i)), q = frac(r.t * 0.45 + rnd(i)), px = x - 10 + rnd(i * 7 + n) * 20 + Math.sin(r.t * 2 + i) * 3, py = y - 12 - q * 30, s = 2 + (i % 3); if (q > 0.94) { box(g, px - 2, py, 1, 1, '#fff'); box(g, px + 3, py + 1, 1, 1, '#fff'); continue; } g.globalAlpha = 0.85; g.strokeStyle = i % 2 ? '#d8f4ff' : '#ffd8f4'; g.lineWidth = 1; g.beginPath(); g.arc(px, py, s, 0, TAU); g.stroke(); box(g, px - 1, py - s + 1, 1, 1, '#fff'); g.globalAlpha = 1; } },
  camp(r, g, x, y) { const b = y - 9; for (let i = 0; i < 9; i++) { const q = frac(r.t * 1.7 + rnd(i)), w = q < 0.35 ? 3 : q < 0.7 ? 2 : 1; box(g, x - 1 + (rnd(i + 3) - 0.5) * 7 * (1 - q) + Math.sin(r.t * 7 + i), b - q * 15, w, w + 1, q < 0.3 ? '#fff2b0' : q < 0.6 ? '#ffb347' : '#f2542d'); } if (frac(r.t * 0.6) < 0.5) box(g, x + Math.sin(r.t * 5) * 5, b - 16 - frac(r.t * 0.6) * 18, 1, 1, '#ffcf6a'); r.lights.push([x, b - 6, 78 + Math.sin(r.t * 11) * 6, '#ff9a4a']); },
  bowl(r, g, x, y) { const a = r.t * 1.1, dx = Math.cos(a), px = x + dx * 6, py = y - 9 + Math.sin(a * 2.3) * 1.5, back = Math.sin(a) < 0, way = back ? 1 : -1; g.globalAlpha = back ? 0.6 : 1; box(g, px - 2, py - 1, 4, 3, '#ff8a3a'); box(g, px - way * 3 - (way > 0 ? 1 : 0), py - 1 + (Math.floor(r.t * 6) % 2), 2, 2, '#ffb36a'); if (!back) box(g, px + way, py - 1, 1, 1, '#241a3a'); g.globalAlpha = 1; const q = frac(r.t * 0.8); if (q < 0.6) box(g, px + way * 3, py - 3 - q * 8, 1, 1, '#eafcff'); },
  hive(r, g, x, y) { const night = r.sky ? r.sky.night > 0.6 : false; if (night) { r.lights.push([x, y - 8, 34, '#ffc870']); return; } for (let i = 0; i < 6; i++) { const a = r.t * (1.4 + rnd(i)) * (i % 2 ? 1 : -1) + i * 1.3, R = 11 + rnd(i + 5) * 9, px = x + Math.cos(a) * R, py = y - 11 + Math.sin(a * 1.7) * 9 + Math.sin(r.t * 9 + i) * 1.5; box(g, px, py, 2, 2, '#ffcf3a'); box(g, px + 1, py, 1, 2, '#3a2a1a'); if (Math.floor(r.t * 20 + i) % 2) box(g, px, py - 1, 2, 1, 'rgba(255,255,255,.8)'); } },
  gramo(r, g, x, y, e) { const q0 = e.path ? 0.25 : 1; for (let i = 0; i < 4; i++) { const q = frac(r.t * 0.5 + i / 4); g.globalAlpha = q0 * (1 - q); const px = x + 7 + q * 14 + Math.sin(q * 9 + i) * 3, py = y - 17 - q * 20, c = ['#ffd36b', '#8fe8ff', '#ff9ac8', '#b8ff9a'][i]; box(g, px, py, 3, 2, c); box(g, px + 2, py - 5, 1, 5, c); if (i % 2) box(g, px + 3, py - 5, 2, 1, c); } g.globalAlpha = 1; },
  jack(r, g, x, y, e) { const q = r.t - (e.hHurt ?? -9); if (q > 0.5 || q < 0) return; for (let i = 0; i < 8; i++) { const a = i * 0.785 + 0.3; box(g, x + Math.cos(a) * q * 36, y - 14 + Math.sin(a) * q * 26 + q * q * 30, 2, 2, ['#ff5a72', '#ffd36b', '#5fe8ff', '#b8ff9a'][i % 4]); } },
  globe(r, g, x, y) { for (let i = 0; i < 9; i++) { const q = frac(r.t * 0.28 + rnd(i)), px = x - 6 + rnd(i + 9) * 12 + Math.sin(r.t + i) * 1.5, py = y - 18 + q * 12, d = Math.hypot(px - x, (py - y + 12)); if (d < 7.5) box(g, px, py, 1, 1, '#fff'); } r.lights.push([x, y - 8, 30, '#ffcf8a']); },
  volc(r, g, x, y, e) {
    const go = since(r, e), T = y - 19, on = go < 1.2; for (let i = 0; i < 5; i++) { const q = frac(r.t * 0.4 + rnd(i)), s = 2 + Math.floor(q * 4); g.globalAlpha = (1 - q) * 0.5; box(g, x - s / 2 + Math.sin(q * 5 + i) * 4, T - q * 22, s, s, on ? '#4a3a44' : '#9a94a4'); } g.globalAlpha = 1; box(g, x - 1, T, 3, 1, '#ffb347');
    if (on) { for (let i = 0; i < 18; i++) { const q = go - rnd(i) * 0.4; if (q < 0 || q > 0.8) continue; const vx = (rnd(i + 30) - 0.5) * 76, vy = 62 + rnd(i + 50) * 42; box(g, x + vx * q, T - vy * q + 150 * q * q, i % 3 ? 2 : 3, 2, q < 0.25 ? '#fff2b0' : i % 2 ? '#ff7a2d' : '#ffb347'); } r.lights.push([x, T, 130 * (1 - go / 1.2) + 40, '#ff7a3a']); } else r.lights.push([x, T, 30, '#ff8a4a']);
  },
  orr(r, g, x, y) { orbits(r, g, x, y, false); r.lights.push([x, y - 14, 40, '#ffdf9a']); },
  nest(r, g, x, y, e) { if (!e.hSee) return; const q = frac(r.t / 2.6); if (q < 0.42) { g.font = '700 9px system-ui, sans-serif'; g.textAlign = 'center'; g.lineWidth = 3; g.strokeStyle = '#16122e'; g.strokeText('CAW!', x + 16, y - 24); g.fillStyle = '#ffe9a8'; g.fillText('CAW!', x + 16, y - 24); } },
  pop(r, g, x, y, e) { const go = since(r, e), n = go < 0.9 ? 16 : 3; for (let i = 0; i < n; i++) { const big = n > 3, L = big ? 0.8 : 1.6, c = big ? go - rnd(i) * 0.3 : (r.t * 0.9 + i * 0.53) % L, k = big ? i : i + Math.floor((r.t * 0.9 + i * 0.53) / L) * 3; if (c < 0 || c > 0.8) continue; const px = x + (rnd(k + 1) - 0.5) * (big ? 62 : 26) * c * 1.6, py = y - 16 - (50 + rnd(k + 8) * 24) * c + 95 * c * c; box(g, px, py, 3, 2, '#fff8e0'); box(g, px + 1, py - 1, 2, 1, '#fff'); box(g, px + 1, py + 1, 1, 1, '#ffd76a'); } },
  tree(r, g, x, y, e, foot) { const C = LEAF[SEASON(dayOf(r))]; for (let i = 0; i < 5; i++) { const q = frac(r.t * 0.22 + rnd(i)), px = x - 9 + rnd(i + 4) * 18 + Math.sin(q * 11 + i) * 5, py = y - 22 + q * (foot - y + 22); g.globalAlpha = q > 0.9 ? (1 - q) * 10 : 1; box(g, px, py, 2, 1 + (Math.floor(q * 12) % 2), C[i % 2]); } g.globalAlpha = 1; },
  kettle(r, g, x, y, e) { for (let i = 0; i < 4; i++) { const q = frac(r.t * 0.6 + i / 4); g.globalAlpha = (1 - q) * 0.6; const s = 1 + Math.floor(q * 3); box(g, x + (e.sit ? 6 : 9) + Math.sin(q * 6 + i) * 3, y - 18 - q * 18, s, s, '#fff'); } g.globalAlpha = 1; if (e.sit) for (let i = 0; i < 5; i++) { const q = frac(r.t * 1.8 + i / 5); box(g, x + 9 + q * 4, y - 9 + q * 16, 1, 3, '#c98a4a'); } },
  boo(r, g, x, y, e) { const s = still(r, e); if (s > 0.8) { r.lights.push([x, y - 8, 36, '#cfe8ff']); if (s < 1.6) for (let i = 0; i < 5; i++) box(g, x - 10 + i * 5, y - 14 - (s - 0.8) * 12 - rnd(i) * 6, 1, 1, '#fff'); } },
  brol(r, g, x, y) { if (!wet(r)) return; for (let i = 0; i < 7; i++) { const q = frac(r.t * 2.2 + rnd(i)); if (q < 0.4) { const s = i % 2 ? 1 : -1; box(g, x + (rnd(i + 6) - 0.5) * 26 + s * q * 10, y - 24 - Math.sin(q * 7) * 5, 1, 1, '#d8f0ff'); } } },
  ufo(r, g, x, y) { for (let i = 0; i < 5; i++) if (Math.floor(r.t * 5) % 5 === i) box(g, x - 11 + i * 5, y - 11 + (i === 0 || i === 4 ? -1 : 0), 2, 2, ['#ff5a72', '#ffd36b', '#8dffc8', '#5fe8ff', '#d59bff'][i]); },
};
export function drawLiveHat(r, e, s, key, X, Y) {
  const g = r.g, k = e.co; if (!Object.hasOwn(HATS, k) || key.startsWith('dead')) return drawHat(g, s, key, k, X, Y); const H = s.meta.head && s.meta.head[key]; if (!H) return; const x = X + H[0], y = Y + H[1] - 4, foot = Y + (e.hLift || 0), look = hatLook(r, e);
  if (BACK[k]) BACK[k](r, g, x, y, e, foot); drawHat(g, s, key, look, X, Y); if (FRONT[k]) FRONT[k](r, g, x, y, e, foot); g.globalAlpha = 1;
}
// a hat that is out on its own: on a stand, or running away on two small legs. A prop called hat_cloud, hat_boo...
export const hatProp = (s) => { if (!s.startsWith('hat_')) return null; const S = hatSheet(), k = s.slice(4), f = S && S.meta.frames[`${k}1`]; return f && { img: S.img, k, f, box: [0, 0, f[2], f[3], f[4], -f[3]] }; };
export function drawHatProp(r, e, X, Y) {
  const g = r.g, k0 = e.s.slice(4), up = e.perch || 0; e.co = k0; if (e.lx !== undefined && Math.hypot(e.x - e.lx, e.y - e.ly) > 0.004) e.hMove = r.t; const go = r.t - (e.hMove ?? -9) < 0.25; e.lx = e.x; e.ly = e.y;
  const look = hatLook({ t: r.t, wx: r.wx, clock: r.clock, sky: r.sky }, e), S = hatSheet(), f = S && S.meta.frames[`${e.hv || look}1`]; if (!f) return false; const H = e.lf || 0, y = Y - H - (e.legs ? 5 : 0); g.fillStyle = '#0e0a28'; g.globalAlpha = 0.3; g.beginPath(); g.ellipse(X, Y + up, 11, 5, 0, 0, 7); g.fill(); g.globalAlpha = e.fade ?? 1;
  if (e.legs) for (const s of [-1, 1]) { const w = go ? Math.sin(r.t * 22 + (s > 0 ? Math.PI : 0)) * 2.4 : 0; box(g, X + s * 4 - 1 + w, y - 1, 2, 5, '#3a2a3a'); box(g, X + s * 4 - 1 + w, y + 4, 4, 2, '#1c1428'); }
  const L = { g, t: r.t, lights: r.lights, calm: r.calm, wx: r.wx, sky: r.sky, clock: r.clock }, bob = go ? Math.round(Math.abs(Math.sin(r.t * 22)) * 2) : 0, by = y - f[3] - bob, hy = by - f[5] - 4; if (BACK[k0]) BACK[k0](L, g, X, hy, e, Y); g.globalAlpha = e.fade ?? 1; g.drawImage(S.img, f[0], f[1], f[2], f[3], X + f[4], by, f[2], f[3]); if (FRONT[k0]) FRONT[k0](L, g, X, hy, e, Y); g.globalAlpha = 1; e.top = f[3] + H + 6;
  if (e.gw) r.lights.push([X, y - 12, 70, '#ffe2a0']); if (e.u) r.hits.push([e, X + f[4] - 5, by - 5, f[2] + 10, f[3] + 14]); return true;
}
// in the order book every hat shows what it can do, again and again
export function hatDemo(e, t) { const q = t % 4.2; if (q < 0.15) e.hatGo = e.hHurt = t; e.hMove = e.co === 'boo' || e.co === 'ufo' ? (q < 1.6 ? t : e.hMove) : -99; if (e.co === 'ufo' && q >= 1.6) e.hMove = t - 3.4; e.sit = e.co === 'kettle' && q > 1.4 ? 1 : 0; e.path = e.co === 'mill' && q > 2.4 ? 1 : 0; e.wx = e.co === 'brol' && q > 1.2 ? { k: 'rain', p: 1 } : null; }
// somebody fell over, or was hit very hard: for the hats that like that kind of thing
export function hatEvent(g, k, at) { for (const e of g.ents.values()) if (e.k === 'p' && e.co === k && Math.hypot(e.x - at.x, e.y - at.y) < 9 && g.r.t - (e.hatGo ?? -9) > 0.9) e.hatGo = g.r.t; }
