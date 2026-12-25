// Four streets that end at the same lamp, all of them on one map. A board is a road with corners, round stones beside it to build on, and houses with nobody at the windows.
import { plan, H, PAD } from '../plans.js';
const W = 34, HH = 26, hyp = Math.hypot;
// roads as corners counted from the middle of the board. The last corner is the Last Lamp
const B = [
  { n: 'Lamplighter\'s Lane', roads: [[[-14, -7], [8, -7], [8, 0], [-8, 0], [-8, 7], [11, 7]]], base: 'c', road: 'o', houses: ['ll_house', 'house_a', 'gl_house2', 'house_b'], low: ['bush_a', 'bench', 'fence'] },
  { n: 'The Old Market', roads: [[[-14, -8], [-5, -8], [-5, 0], [5, 0], [5, -7], [11, -7]], [[-14, 8], [-5, 8], [-5, 0], [5, 0], [5, -7], [11, -7]]], base: 'f', road: 'o', houses: ['gl_house', 'yl_house2', 'house_e', 'll_house2'], low: ['crate', 'barrel', 'well'] },
  { n: 'The Quay', roads: [[[-14, 1], [3, 1], [3, -7], [-6, -7], [-6, 8], [10, 8], [10, -2]]], base: 'd', road: 'k', houses: ['ll_house3', 'is_house', 'house_b', 'll_house'], low: ['barrel', 'crate', 'barrel'], sea: 1 },
  { n: 'The Stairs', roads: [[[-14, -9], [11, -9], [11, 8], [-9, 8], [-9, -3], [5, -3], [5, 3], [-3, 3]]], base: 'g', road: 'o', houses: ['house_e', 'gl_house3', 'yl_house', 'gl_house'], low: ['bush_b', 'fence', 'bush_a'] },
];
const KEY = { c: [null, 'oldcobble'], o: [null, 'flag'], f: [null, 'keepstone'], d: [null, 'boards'], k: [null, 'path'], g: [null, 'gloamgrass'], s: [null, 'sea', 0], 0: [null, 'moss'] };
const seg = (p, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy || 1))); return hyp(p[0] - a[0] - dx * t, p[1] - a[1] - dy * t); };
export const offRoad = (roads, p) => Math.min(...roads.flatMap((r) => r.slice(1).map((q, i) => seg(p, r[i], q))));
export const lengthOf = (r) => r.slice(1).reduce((a, q, i) => a + hyp(q[0] - r[i][0], q[1] - r[i][1]), 0);
// a point so many steps along a road, and the corners that are left from there
export const alongRoad = (r, s) => { let left = Math.max(0, s); for (let i = 1; i < r.length; i++) { const d = hyp(r[i][0] - r[i - 1][0], r[i][1] - r[i - 1][1]); if (left <= d || i === r.length - 1) { const t = Math.min(1, left / d); return { x: r[i - 1][0] + (r[i][0] - r[i - 1][0]) * t, y: r[i - 1][1] + (r[i][1] - r[i - 1][1]) * t, rest: r.slice(i) }; } left -= d; } return { x: r[0][0], y: r[0][1], rest: r.slice(1) }; };
// where the round stones go: beside the road, where most of it can be seen from, and not too near one another
function stones(roads, n = 15) {
  const C = [], end = roads[0].at(-1), pts = roads.flatMap((r) => { const L = lengthOf(r), o = []; for (let s = 1; s < L; s += 0.7) { const q = alongRoad(r, s); o.push([q.x, q.y]); } return o; });
  for (let y = -10.5; y <= 10.5; y++) for (let x = -12.5; x <= 12.5; x++) { const d = offRoad(roads, [x, y]); if (d < 1.4 || d > 2.6 || hyp(x - end[0], y - end[1]) < 2.4) continue; C.push([x, y, pts.filter((p) => hyp(p[0] - x, p[1] - y) < 4).length]); }
  const out = []; for (const gap of [4.2, 3.4, 2.7]) for (const c of C.slice().sort((a, b) => b[2] - a[2] || a[0] - b[0] || a[1] - b[1])) if (out.length < n && out.every((o) => hyp(o[0] - c[0], o[1] - c[1]) >= gap)) out.push([c[0], c[1]]); return out;
}
const G = Array.from({ length: HH * 2 }, () => Array(W * 2).fill(' ')), more = [];
export const BOARDS = B.map((b, q) => {
  const x0 = (q % 2) * W, y0 = Math.floor(q / 2) * HH, cx = PAD + x0 + W / 2, cy = PAD + y0 + HH / 2, rx = 15, ry = 11, P = stones(b.roads), at = ([x, y]) => [cx + x, cy + y];
  for (let j = 0; j < HH; j++) for (let i = 0; i < W; i++) {
    const x = i + 0.5 - W / 2, y = j + 0.5 - HH / 2, d = offRoad(b.roads, [x, y]); if (Math.abs(x) > rx || Math.abs(y) > ry) continue;
    G[y0 + j][x0 + i] = d < 1.05 ? b.road : b.sea && y > 9.6 ? 's' : b.sea ? b.base : d < 1.9 && b.base === 'g' ? 'c' : b.base !== 'g' && (i * 7 + j * 13) % 23 === 0 && d > 2.6 ? '0' : b.base;
  }
  // houses along the two far sides, small things wherever nobody will want to walk
  const free = (x, y, r) => offRoad(b.roads, [x, y]) > r && P.every((p) => hyp(p[0] - x, p[1] - y) > 1.7), R = (k) => ((k * 7919 + q * 131) % 97) / 97; let k = 0;
  const clear = (x, y) => P.every((p) => hyp(p[0] - x, p[1] - y) > 2.9); for (let x = -11; x <= 13; x += 2.2) if (offRoad(b.roads, [x, -10.4]) > 2 && clear(x, -10.4) && !more.some((m) => hyp(m.x - cx - x, m.y - cy + 10.4) < 4.2)) more.push({ k: b.houses[k++ % 4], x: cx + x, y: cy - 10.2 - (offRoad(b.roads, [x, -10.4]) < 2.6 ? 0.8 : 0) }); for (let y = -8; y <= 9; y += 2.2) if (offRoad(b.roads, [-14, y]) > 2.3 && clear(-14, y) && !more.some((m) => hyp(m.x - cx + 14, m.y - cy - y) < 4.2)) more.push({ k: b.houses[k++ % 4], x: cx - 14, y: cy + y });
  for (let i = 0, n = 0; i < 60 && n < 11; i++) { const x = -12.5 + 26 * R(i * 3 + 1), y = -8.5 + (b.sea ? 17 : 19) * R(i * 5 + 2); if (free(x, y, 1.9) && !more.some((m) => hyp(m.x - cx - x, m.y - cy - y) < 2.6)) { more.push({ k: b.low[n++ % 3], x: cx + Math.floor(x) + 0.5, y: cy + Math.floor(y) + 0.5 }); } }
  const roads = b.roads.map((r) => r.map(at)); return { n: b.n, x: cx, y: cy, roads, last: roads[0].at(-1), plots: P.map(at) };
});
plan('tr_lamps', { mobs: Object.fromEntries('smudge skitter hushling brolly snuffer drapes yawner duskmoth powercut sundayeve thedark'.split(' ').map((k) => [k, 0])), name: 'Lamplighter\'s Lane', base: 'cobble', patch: 'oldcobble', walls: H('a'), key: KEY, plan: G.map((r) => r.join('')), more, rooms: BOARDS.map((b) => b.roads[0][1].map(Math.floor)), spawn: BOARDS[0].roads[0][4].map(Math.floor), sea: 'void', dim: true, ambient: [0.42, 0.42, 0.66], air: 'motes' });
