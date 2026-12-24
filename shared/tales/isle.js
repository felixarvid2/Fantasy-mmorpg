// Tidewreck Light for the Long Watch: two roads out of the water, and a lamp where they meet.
import { plan } from '../plans.js';
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const W = 42, H = 40, P = 10.5;
export const ROADS = [[[41, 7], [32, 7], [32, 16], [23, 16], [23, 8], [14, 8], [8.9, 8.1]], [[7, 39], [7, 30], [17, 30], [17, 21], [9, 21], [9, 13], [8.1, 8.9]]];
export const LAMP = [7, 7], SPOTS = [[12, 11], [18, 10], [20, 14], [26, 12], [27, 19], [29, 10], [35, 11], [12, 18], [13, 24], [20, 24], [20, 28], [12, 27], [11, 32], [17, 17]], BELL = [11, 5];
const segD = (x, y, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], t = clamp(((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1), 0, 1); return Math.hypot(x - a[0] - dx * t, y - a[1] - dy * t); };
const roadD = (x, y) => Math.min(...ROADS.flatMap((r) => r.slice(1).map((b, i) => segD(x, y, r[i], b))));
const rows = Array.from({ length: H }, (_, y) => Array.from({ length: W }, (_, x) => { const d = roadD(x, y), n = Math.sin(x * 1.7 + y * 0.9) * 0.5 + Math.sin(x * 0.6 - y * 1.3) * 0.6, L = Math.hypot(x - LAMP[0], y - LAMP[1]); if (d < 0.8) return ','; if (L < 5.4 + n * 0.4) return L < 3 ? 'm' : '.'; return d < 3.5 + n ? (Math.sin(x * 2.3 + y * 3.1) > 0.75 ? 'w' : '.') : ' '; }));
const FREE = (x, y) => roadD(x, y) > 1.7 && SPOTS.every((s) => Math.hypot(s[0] - x, s[1] - y) > 1.6) && Math.hypot(x - LAMP[0], y - LAMP[1]) > 3.4 && Math.hypot(x - BELL[0], y - BELL[1]) > 1.6;
for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) if ((rows[y][x] === '.' || rows[y][x] === 'w') && FREE(x, y)) { const q = (Math.sin(x * 12.9898 + y * 78.233) * 43758.5453) % 1, k = Math.abs(q); if (k < 0.05) rows[y][x] = 'P'; else if (k < 0.09) rows[y][x] = 'r'; else if (k < 0.13) rows[y][x] = 'd'; else if (k < 0.2) rows[y][x] = 'g'; else if (k < 0.24) rows[y][x] = 's'; else if (k < 0.27) rows[y][x] = 'c'; }
// lanterns where the roads bend, so that one can see who is coming
for (const [x, y] of [[38, 5], [33, 13], [30, 18], [24, 18], [21, 6], [15, 6], [5, 33], [9, 28], [15, 32], [19, 27], [15, 19], [7, 19], [11, 15]]) if (rows[y][x] !== ' ' && roadD(x, y) > 1) rows[y][x] = 'l';
rows[LAMP[1]][LAMP[0]] = 'L'; for (const [x, y] of [[6, 6], [7, 6], [8, 6], [6, 7], [8, 7], [6, 8], [7, 8], [8, 8]]) rows[y][x] = 'x';
export const wx = (v) => v + P; // plan square to the middle of a world tile
plan('set_watch', { mobs: Object.fromEntries('pebblecrab shellmop dewtoad voltaiceel driftjelly skimray saltgolem holosiren balloonsquid mothergulp tidemaw'.split(' ').map((k) => [k, 0])), name: 'Tidewreck Light', base: 'sand', patch: 'cobble', sea: 'sea', spawn: [19, 21], ambient: [0.94, 0.9, 1.08], music: 'boss', air: 'fireflies', plan: rows.map((r) => r.join('')), key: {
  L: ['lighthouse', 'mosaic'], l: ['lamp_a', 'sand'], x: [null, 'mosaic', 0], m: [null, 'mosaic', 1], w: [null, 'wetsand', 1], P: ['palm', 'sand'], r: ['rock_a', 'sand'], d: ['driftwood', 'sand'], g: ['dry', 'sand', 1], s: ['shells', 'sand', 1], c: ['crate', 'sand'],
} });
