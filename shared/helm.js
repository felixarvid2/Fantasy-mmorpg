// The tiller: how a ship moves through the open sky. The server and the picture both use this, so that they agree about where the ship is.
import { PORTS, SHIPS, FIT_MAX, SKY } from './skychart.js';
import { ODD_SKY } from './skyodd.js';
const TAU = Math.PI * 2, h2 = (a, b) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
export const turnTo = (a, b) => { let d = (b - a) % TAU; if (d > Math.PI) d -= TAU; if (d < -Math.PI) d += TAU; return d; };
// everything that one can run into: [x, y, radius]
export const LANDS = [...Object.values(PORTS), ...Object.values(ODD_SKY)].map((q) => q.at);
export const ROCKS = (() => { const L = []; for (let i = 0; L.length < 46 && i < 900; i++) { const x = 14 + h2(i, 1) * (SKY - 28), y = 14 + h2(i, 2) * (SKY - 28); if (LANDS.every((q) => Math.hypot(q[0] - x, q[1] - y) > q[2] + 7) && L.every((q) => Math.hypot(q[0] - x, q[1] - y) > 9) && Math.hypot(x - 34, y - 168) > 18) L.push([+x.toFixed(1), +y.toFixed(1), 0.8]); } return L; })();
// the windways: rivers of moving air between the ports. They are quick if you go the same way
export const WINDS = [[[104, 98], [112, 92], [124, 80], [130, 76]], [[130, 66], [122, 52], [110, 46]], [[96, 40], [78, 34], [62, 38]], [[50, 46], [48, 66], [56, 78]], [[70, 88], [84, 96], [92, 100]], [[66, 124], [52, 124], [44, 120]], [[80, 126], [90, 118], [96, 110]], [[108, 110], [118, 122], [122, 127]], [[134, 138], [148, 150], [153, 156]], [[162, 154], [170, 134], [166, 118]], [[158, 104], [146, 90], [140, 78]], [[36, 108], [40, 96], [56, 88]], [[120, 138], [102, 146], [82, 136]]];
const SEG = []; for (const W of WINDS) for (let i = 1; i < W.length; i++) { const [a, b] = [W[i - 1], W[i]], L = Math.hypot(b[0] - a[0], b[1] - a[1]); SEG.push([a[0], a[1], (b[0] - a[0]) / L, (b[1] - a[1]) / L, L]); }
export const WAY = 2.6, GUST = 3.2;
export function windAt(x, y) { let wx = 0, wy = 0, k = 0; for (const [a, b, u, v, L] of SEG) { const t = (x - a) * u + (y - b) * v; if (t < -1 || t > L + 1) continue; const d = Math.abs((x - a) * v - (y - b) * u); if (d < WAY) { const f = Math.min(1, (WAY - d) / 1.2); if (f > k) { k = f; wx = u * f * GUST; wy = v * f * GUST; } } } return k ? [wx, wy] : null; }
export const ringOf = (x, y) => { const d = Math.hypot(x - PORTS.haven.at[0], y - PORTS.haven.at[1]); return d < 46 ? 1 : d < 74 ? 2 : 3; }; // how far from home, and how bad it is there

// what the ship can do, from what has been put into it and who is aboard. s: the save, x2.ship
export function shipStats(s) {
  const T = SHIPS[s.t] || SHIPS[1], f = s.f || {}, n = (k) => Math.max(0, Math.min(FIT_MAX, f[k] || 0)), on = (k) => (s.on || []).includes(k);
  return { hp: Math.round(T.hp * (1 + 0.16 * n('hull')) * (on('cook') ? 1.16 : 1)), sp: T.sp * (1 + 0.055 * n('sails')) * (on('stoke') ? 1.1 : 1), turn: T.turn * (1 + 0.06 * n('sails')), guns: T.guns, dmg: 10 * (1 + 0.17 * n('guns')), rel: 2.6 * (on('gun') ? 0.8 : 1), hold: T.hold + 4 * n('hold'), berths: T.crew, len: T.len, reach: on('gull') ? 6 : 1.9, sight: on('nav') ? 60 : 20 };
}
// one step. b: { x, y, h (where the bow points), v, a (where it ought to point, or null), g (how much sail, 0 to 1), go (how fast at the moment) }
export function steer(b, S, dt) {
  const k = b.go || 1, want = b.a == null ? 0 : turnTo(b.h, b.a), rate = S.turn * (0.45 + 0.55 * Math.min(1, b.v / 3)) * Math.min(1.3, k) * dt; b.h = (b.h + Math.max(-rate, Math.min(rate, want)) + TAU) % TAU;
  const top = S.sp * k * (b.g || 0) * (1 - 0.3 * Math.min(1, Math.abs(want) / 2)); b.v += (top - b.v) * Math.min(1, dt * (top > b.v ? 1.1 : 1.6)); let x = b.x + Math.cos(b.h) * b.v * dt, y = b.y + Math.sin(b.h) * b.v * dt, hit = 0; const w = windAt(b.x, b.y); if (w) { x += w[0] * dt; y += w[1] * dt; }
  for (const L of [LANDS, ROCKS]) for (const q of L) { const dx = x - q[0], dy = y - q[1], r = q[2] + (L === ROCKS ? 0.55 : 1.15); if (dx > r || dx < -r || dy > r || dy < -r) continue; const d = Math.hypot(dx, dy); if (d < r) { x = q[0] + (dx / (d || 1)) * r; y = q[1] + (dy / (d || 1)) * r; const f = Math.cos(b.h) * dx + Math.sin(b.h) * dy; if (f < 0) { if (b.v > 2.4) hit = L === ROCKS ? 2 : 1; b.v *= 1 - Math.min(0.9, dt * 5); } } }
  const lo = 7, hi = SKY - 7; if (x < lo) x += (lo - x) * dt * 3; if (y < lo) y += (lo - y) * dt * 3; if (x > hi) x += (hi - x) * dt * 3; if (y > hi) y += (hi - y) * dt * 3; b.x = Math.max(1, Math.min(SKY - 1, x)); b.y = Math.max(1, Math.min(SKY - 1, y)); return hit;
}
// which way to point to get past whatever lies between here and there
export function wayTo(b, x, y) {
  const a = Math.atan2(y - b.y, x - b.x), L = Math.hypot(x - b.x, y - b.y); let best = null, near = 11; for (const S of [LANDS, ROCKS]) for (const q of S) { const dx = q[0] - b.x, dy = q[1] - b.y, f = dx * Math.cos(a) + dy * Math.sin(a), r = q[2] + (S === ROCKS ? 1.5 : 2); if (f < 0 || f > Math.min(near + r, L + 1) || Math.hypot(q[0] - x, q[1] - y) < r) continue; const c = Math.abs(dy * Math.cos(a) - dx * Math.sin(a)); if (c < r) { near = f; best = [q, r]; } }
  if (!best) return a; const [q, r] = best, d = Math.hypot(q[0] - b.x, q[1] - b.y), to = Math.atan2(q[1] - b.y, q[0] - b.x), s = turnTo(to, a) >= 0 ? 1 : -1; return to + s * (d <= r + 0.05 ? 1.62 : Math.asin(Math.min(1, r / d)) + 0.06);
}
// the map itself: small islands in a great deal of nothing
export function laySky({ M, g, block, props, at, disc, tid, h2: rnd, fbm, S }) {
  g.fill(tid('clouds')); block.fill(1);
  for (const q of [...Object.values(PORTS), ...Object.values(ODD_SKY)]) {
    const [x, y, r] = q.at, b = tid(q.b || M.base), t = tid(q.q || q.b || M.base); disc(x, y, r + 1.4, (k, X, Y) => { const d = Math.hypot(X - x, Y - y); if (d > r + (fbm(X / 3.1, Y / 3.1, S) - 0.55) * 3) return; g[k] = q.q && d < r * 0.62 && rnd(X, Y, S) > 0.12 ? t : b; block[k] = 0; });
    if (q.q) for (let i = 0; i < 4; i++) for (const s of [-0.5, 0.5]) { const X = Math.floor(x + s + 0.5), Y = Math.floor(y + r - 0.6 + i); g[at(X, Y)] = tid('boards'); block[at(X, Y)] = 0; } // a jetty
    for (const [k, a, c, f] of q.put) { props.push({ k, x: x + a + 0.5, y: y + c + 0.5, ...(f ? { r: f } : {}) }); block[at(Math.floor(x + a + 0.5), Math.floor(y + c + 0.5))] = 1; }
    for (let i = 0; i < r * 3; i++) { const a = rnd(i, x, S + 2) * TAU, d = (0.35 + rnd(i, y, S + 3) * 0.55) * r, X = x + Math.cos(a) * d + 0.5, Y = y + Math.sin(a) * d + 0.5; if (q.put.every(([, u, v]) => Math.hypot(x + u + 0.5 - X, y + v + 0.5 - Y) > 1) && ['skygrass', 'moss', 'dirt', 'gloamgrass'].includes(q.b)) props.push({ k: ['grass_a', 'u_thrift', 'u_blue', 'grass_b', 'u_pale'][Math.floor(rnd(i, 7, S) * 5)], x: X, y: Y }); }
  }
  for (const [x, y] of ROCKS) props.push({ k: 'asteroid', x, y });
}
