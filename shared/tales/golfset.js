// The course, as one big piece of ground: every hole is an island in the pond, and what is on it is read from golf.js.
import { plan } from '../plans.js'; import { CH, COLS, CW, HOLES, PAD, cell, hole } from '../golf.js'; import { AT } from '../craft/sets.js';
const hash = (i, j) => { let v = Math.imul(i + 11, 374761393) ^ Math.imul(j + 7, 668265263) ^ 1274126177; v = Math.imul(v ^ (v >>> 13), 1274126177); return ((v ^ (v >>> 16)) >>> 0) / 4294967296; };
const W = COLS * CW, H = Math.ceil(HOLES.length / COLS) * CH, G = Array.from({ length: H }, () => Array(W).fill(' ')), more = [];
const FLOOR = { s: 's', i: 'i', '#': 'q', '^': 'u', v: 'u', '<': 'u', '>': 'u' }, LAND = { snow: 'n', basaltc: 'b' }, DECO = { m: ['bush_a', 'tree_a', 'flower_c', 'flower_r', 'planter', 'tree_a'], n: ['yl_pine', 'pine_a', 'yl_snowman2', 'yl_pine2'], b: ['rock_v', 'dead', 'rock_a'] };
HOLES.forEach((T, i) => {
  const h = hole(i), [X, Y] = cell(i), space = T.land === 'nightglass', land = LAND[T.land] || 'm', on = (x, y) => h.at(x, y) !== ' ';
  for (let y = -3; y < h.h + 3; y++) for (let x = -3; x < h.w + 3; x++) {
    const gx = X - PAD + x, gy = Y - PAD + y; if (gx < 0 || gy < 0 || gx >= W || gy >= H) continue; const c = h.at(x, y); if (c !== ' ') { G[gy][gx] = c === 'w' || c === '=' ? ' ' : FLOOR[c] || (space ? 'g' : T.land === 'basaltc' ? 'f' : '.'); continue; }
    let d = 9; for (let b = -3; b <= 3; b++) for (let a = -3; a <= 3; a++) if (on(x + a, y + b)) d = Math.min(d, Math.hypot(a, b)); if (space || d > 2.3 + hash(gx, gy) * 0.9) continue; G[gy][gx] = land; // decoration only behind the hole, never in front of it
    const back = x < 0 || y < 0; if (d >= 2 && hash(gy, gx) < (back ? 0.4 : 0.14)) { const L = DECO[land], k = back ? L[Math.floor(hash(gx + 5, gy) * L.length)] : L.find((q) => /flower|snowman|rock/.test(q)); more.push({ k, x: PAD + gx + 0.5, y: PAD + gy + 0.5 }); }
  }
  const put = (k, x, y, o) => more.push({ k, x: X + x, y: Y + y, open: 1, ...o }); h.rounds.slice(0, h.rounds.length - (T.well ? T.well.length : 0)).forEach(([x, y, , k], j) => put(k > 1 ? `gf_rub${j % 2}` : 'gf_cheese', x, y)); (T.well || []).forEach(([x, y], j) => put(`gf_planet${j}`, x, y));
  h.H.rows.forEach((r, y) => [...r].forEach((c, x) => { if ('ABCabc'.includes(c)) put('h_burrow', x + 0.5, y + 0.5); if (c === 'n') put('h_gnest', x + 0.5, y + 0.5); })); for (const b of T.bar || []) put('gf_clock', b[0], b[1]); put('gf_sign', -0.7, h.tee[1] - 1.3);
});
AT.tr_golf = [cell(0)[0] + 1.5, cell(0)[1] + 1.5];
plan('tr_golf', { apart: 1, name: 'The Royal and Ancient Muddle', base: 'felt', sea: 'water', spawn: [Math.floor(AT.tr_golf[0]), Math.floor(AT.tr_golf[1])], ambient: [1.03, 1.01, 0.98], air: 'pollen', plan: G.map((r) => r.join('')), key: { s: ['', 'sand'], i: ['', 'ice'], q: ['', 'boards', 0], u: ['', 'felt'], g: ['', 'nightglass'], f: ['', 'biscuit'], m: ['', 'meadow'], n: ['', 'snow'], b: ['', 'basaltc'] }, more });
