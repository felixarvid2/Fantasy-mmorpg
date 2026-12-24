// The Nine Forty, drawn to scale. Six carriages in a row, a roof to run along, and a turntable at the end of the line.
import { plan } from '../plans.js';
export const CAR = 15, IN = 12, ROOF = 28, TT = [109, 13], TR = 7.2; // tiles from one carriage to the next, tiles inside, first row of the roof, the turntable
const W = 126, H = 38, rows = Array.from({ length: H }, () => Array(W).fill(' ')), put = (x, y, c) => { if (x >= 0 && y >= 0 && x < W && y < H) rows[y][x] = c; };
const Y0 = 8; // the far wall
export const FLOOR = 10 + Y0 + 1; // first row inside, in world tiles
for (let c = 0; c < 6; c++) {
  const X = c * CAR; for (let i = 0; i < IN; i++) { put(X + 1 + i, Y0, c === 0 ? (i % 3 === 1 ? 'p' : 'w') : i % 4 === 1 ? 'p' : i % 4 === 3 ? 'r' : 'w'); put(X + 1 + i, Y0 + 6, i === 2 || i === 9 ? 'S' : 's'); for (let j = 0; j < 5; j++) put(X + 1 + i, Y0 + 1 + j, j === 2 ? ',' : '.'); }
  for (let j = 0; j < 5; j++) { put(X, Y0 + 1 + j, j === 2 ? (c ? 'g' : 'd') : 'e'); put(X + IN + 1, Y0 + 1 + j, j === 2 ? 'o' : 'n'); } put(X + IN + 2, Y0 + 3, 'g');
}
for (let i = 0; i < 32; i++) { for (let j = 0; j < 5; j++) put(i, ROOF + j, i % 11 === 10 ? (j === 2 ? 'g' : ' ') : 'R'); if (i % 11 !== 10) put(i, ROOF + 5, i % 11 === 2 || i % 11 === 7 ? 'S' : 's'); }
for (let y = 0; y < H; y++) for (let x = 90; x < W; x++) { const d = Math.hypot(x + 0.5 - TT[0], y + 0.5 - TT[1] + 1.5); if (d < TR + 0.6) put(x, y, d > TR - 0.7 ? 'T' : Math.abs(y - TT[1] + 2) < 0.6 ? 'g' : 't'); }
for (let x = 90; x < 102; x++) if (rows[Y0 + 3][x] === ' ') put(x, Y0 + 3, 'g');
export const HUB = [10 + TT[0], 10 + TT[1] - 1.5]; // the middle of the turntable, in world tiles
plan('set_express', { mobs: Object.fromEntries('trunkmimic teatrolley umbrellabat ticketpunch signaleye nightrider inspector nineforty'.split(' ').map((k) => [k, 0])), name: 'The Nine Forty', base: 'boards', patch: 'carpet', sea: 'void', ride: 1, rails: [[FLOOR + 2.5, 0, HUB[0] - TR - 1], [ROOF + 12.5, 0, 200]], spawn: [13, FLOOR + 2], ambient: [0.92, 0.82, 0.86], music: 'express', plan: rows.map((r) => r.join('')), key: {
  w: ['ex_wall', 'void'], p: ['ex_wallp', 'void'], r: ['ex_wallr', 'void'], s: ['ex_sill', 'void'], S: ['ex_sillw', 'void'], e: ['ex_end', 'void'], d: ['ex_endd', 'void'], n: ['ex_endn', 'void'], o: ['ex_endo', 'grate', 1], g: [null, 'grate', 1], R: [null, 'coachroof', 1], t: [null, 'boards', 1], T: [null, 'chrome', 1],
} });
