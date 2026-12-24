// The Kitefall Isles: a dozen pieces of land over open cloud. Planks join the large ones; the small ones can only be reached on the wind.
const LAND = [ // x, y, radius, ground
  [22, 46, 11.5, 0], [40, 24, 9.5, 0], [62, 15, 8, 1], [48, 47, 11, 0], [34, 72, 9.5, 0], [58, 74, 8.5, 1], [74, 42, 10, 0], [78, 70, 9, 1],
];
export const PERCH = [[15, 17, 4.6], [84, 17, 5], [13, 78, 5]];
const PLANK = [[0, 1], [0, 3], [0, 4], [1, 2], [3, 6], [2, 6], [4, 5], [5, 7], [3, 5]];
// wind pads come in pairs: step on one, and the wind sets you down beside the other
export const PADS = [[24, 37, 16, 18], [18, 16, 57, 12], [66, 18, 82, 19], [85, 19, 78, 35], [15, 54, 12, 75], [16, 79, 28, 76], [54, 54, 73, 65]];
const HAMLET = [
  ['is_house', 17, 40, 1], ['is_house2', 25, 41, 1], ['is_house', 15, 47, 1], ['is_mill', 29, 50, 0], ['is_balloon', 21, 53, 1], ['is_balloon2', 17, 53, 0], ['is_sock', 22, 38, 0], ['is_flags', 21, 43, 0], ['is_kite', 27, 45, 0], ['is_kite2', 19, 50, 0], ['is_kite3', 12, 44, 0], ['is_post', 30, 44, 0], ['is_post', 24, 55, 0],
  ['stall_b', 26, 49, 0], ['bench', 20, 45, 0], ['lamp_a', 24, 44, 0], ['lamp_a', 20, 48, 0], ['lamp_a', 28, 47, 0], ['crate', 22, 55, 0], ['crate', 27, 50, 0], ['barrel', 14, 50, 0], ['well', 23, 47, 0],
];
const MARKS = [ // things worth walking to
  ['is_pin', 38, 21, 1], ['is_crag2', 44, 28, 0], ['is_mill', 46, 19, 0], ['is_mill', 34, 27, 0], ['is_hulk', 62, 12, 1], ['is_flags', 57, 17, 0], ['is_mill', 52, 40, 0], ['is_mill', 43, 53, 0], ['is_pin', 54, 45, 1], ['is_house2', 42, 41, 1], ['is_cairn', 47, 55, 0], ['is_hulk', 31, 74, 1], ['is_mill', 39, 67, 0], ['is_sock', 27, 73, 0],
  ['is_balloon2', 60, 77, 1], ['is_crag2', 54, 70, 0], ['is_flags', 62, 71, 0], ['is_mill', 79, 47, 0], ['is_mill', 69, 37, 0], ['is_pin', 78, 40, 1], ['is_house', 71, 47, 1], ['is_hulk', 84, 74, 1], ['is_cairn', 72, 73, 0], ['is_cairn', 84, 65, 0], ['is_kite', 40, 31, 0], ['is_kite2', 66, 44, 0], ['is_kite3', 36, 66, 0], ['is_kite', 80, 63, 0],
  ['is_flags', 14, 15, 0], ['is_cairn', 13, 18, 0], ['bench', 16, 15, 0], ['chest', 12, 16, 0], ['is_balloon', 86, 15, 1], ['bench', 83, 15, 0], ['is_cairn', 82, 20, 0], ['is_tree', 11, 77, 0], ['bench', 13, 80, 0], ['is_kite2', 15, 81, 0], ['is_pin', 12, 81, 0],
];
export function layIsles({ M, n, S, g, block, keep, props, at, inside, put, disc, decal, tid, pick, h2, fbm, LIQ0 }) {
  g.fill(tid('clouds')); block.fill(1);
  const land = ([x, y, r, k]) => disc(x, y, r + 1.6, (q, X, Y) => { if (Math.hypot(X - x, Y - y) > r + (fbm(X / 3.4, Y / 3.4, S) - 0.5) * 4) return; g[q] = tid(k ? M.patch[0] : M.base); block[q] = 0; }); LAND.forEach(land); PERCH.forEach(land);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const q = at(x, y); if (!block[q] && fbm(x / 7, y / 7 + 30, S + 9) > 0.63) g[q] = tid(M.patch[1]); }
  const walk = (a, b, w, t) => { const L = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) * 2), nx = -(b[1] - a[1]) / (L / 2), ny = (b[0] - a[0]) / (L / 2); for (let i = 0; i <= L; i++) { const f = i / L, s = Math.sin(f * Math.PI) * 1.6 * ((a[0] + b[1]) % 2 ? 1 : -1); disc(a[0] + (b[0] - a[0]) * f + nx * s, a[1] + (b[1] - a[1]) * f + ny * s, w, (q) => { const air = g[q] === tid('clouds') || g[q] === tid('boards'); g[q] = tid(air ? 'boards' : t); block[q] = 0; keep[q] = 1; }); } };
  for (const [a, b] of PLANK) walk(LAND[a], LAND[b], 1.05, M.path);
  const [hx, hy] = LAND[0]; disc(hx, hy, 6.4, (q, X, Y) => { if (Math.hypot(X - hx, Y - hy) < 4 || h2(X, Y, S + 71) > 0.35) g[q] = tid(M.path); keep[q] = 1; }); decal('f_medal', hx, hy, 1);
  const boss = { x: M.boss[0], y: M.boss[1], mob: M.boss[2] }; disc(boss.x, boss.y, 5.6, (q) => { keep[q] = 1; if (h2(q, 4, S) > 0.4) g[q] = tid(M.patch[0]); }); decal('f_medal2', boss.x, boss.y, 0.7);
  for (const p of M.portals) disc(p.x, p.y, 2.4, (q) => { g[q] = tid(M.path); block[q] = 0; keep[q] = 1; });
  for (const q of M.npcs) disc(q.x, q.y, 1.4, (k) => { block[k] = 0; keep[k] = 1; });
  const pads = []; for (const [a, b, c, d] of PADS) { const i = pads.length; pads.push({ x: a, y: b, to: i + 1 }, { x: c, y: d, to: i }); for (const [x, y] of [[a, b], [c, d]]) { disc(x, y, 1.6, (q) => { if (g[q] >= LIQ0) g[q] = tid('boards'); block[q] = 0; keep[q] = 1; }); props.push({ k: 'f_gust', x: x + 0.5, y: y + 0.5, al: 1 }); } }
  for (const [k, x, y, r = 0] of [...HAMLET, ...MARKS]) { let ok = true; for (let j = y - r; j <= y + r; j++) for (let i = x - r; i <= x + r; i++) if (g[at(i, j)] >= LIQ0 || pads.some((p) => Math.hypot(p.x - i, p.y - j) < 2) || M.npcs.some((q) => q.x === i && q.y === j) || M.portals.some((p) => Math.hypot(p.x - i, p.y - j) < 2)) ok = false; if (!ok) continue; props.push({ k, x: x + 0.5, y: y + 0.5, ...(r ? { r } : {}) }); for (let j = y - r; j <= y + r; j++) for (let i = x - r; i <= x + r; i++) { block[at(i, j)] = 1; keep[at(i, j)] = 1; } }
  for (let y = 2; y < n - 2; y++) for (let x = 2; x < n - 2; x++) {
    const q = at(x, y), r = h2(x, y, S + 5); if (g[q] >= LIQ0) { if (h2(x, y, S + 40) > 0.9975 && ![[2, 0], [0, 2], [-2, 0], [0, -2]].some(([a, b]) => inside(x + a, y + b) && g[at(x + a, y + b)] < LIQ0)) props.push({ k: 'asteroid', x: x + 0.5, y: y + 0.5 }); continue; } if (g[q] === tid('boards') || block[q]) continue; const f = fbm(x / 6 + 20, y / 6 + 20, S + 30);
    if (r > 0.42 && r < 0.445) decal(pick(M.decals, h2(x, y, S + 14)), x, y); if (keep[q]) continue; const near = [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => keep[at(x + a, y + b)]);
    if (!near && f > M.wood && r < 0.2) put(pick(M.trees, h2(x, y, S + 6)), x, y); else if (!near && r < 0.022) put(pick(M.solid, h2(x, y, S + 6)), x, y); else if (r > 0.66) put(pick(M.clutter, h2(x, y, S + 7)), x, y, false);
  }
  return { bossAt: boss, pads };
}
