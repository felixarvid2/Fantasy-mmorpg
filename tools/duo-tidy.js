// Second pass for the rooms that duo-rooms.js has found: takes down every wall that nobody needs, so that a room is mostly floor. JSON lines in, JSON lines out.
import { readFileSync } from 'node:fs';
import { read, solve, start, sees } from '../shared/vault/duo.js';
const rows = readFileSync(0, 'utf8').trim().split('\n').filter(Boolean).map((l) => JSON.parse(l)); let s0 = 77; const rnd = () => { s0 = (s0 * 1664525 + 1013904223) >>> 0; return s0 / 4294967296; };
const turns = (G, cap) => { const R = read(G.map((r) => r.join(''))); if (sees(R, start(R)) >= 0) return -1; const r = solve(R, start(R), -1, cap); return r && !r.over ? r.turns : -1; };
const trim = (m) => { const solid = (r) => /^#+$/.test(r), turn = (q) => [...q[0]].map((_, x) => q.map((r) => r[x]).join('')), cut = (q) => { while (q.length > 4 && solid(q[0]) && solid(q[1])) q = q.slice(1); while (q.length > 4 && solid(q.at(-1)) && solid(q.at(-2))) q = q.slice(0, -1); return q; }; return turn(cut(turn(cut(m)))); };
for (const q of rows) {
  let G = q.m.map((r) => [...r]); const t = turns(G, 60000); if (t < 0) continue; const h = G.length, w = G[0].length, L = []; for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) L.push([x, y, rnd()]); L.sort((a, b) => a[2] - b[2]);
  for (const [x, y] of L) { const c = G[y][x]; if ('Llx.'.includes(c)) continue; G[y][x] = '.'; if (turns(G, 60000) < t) G[y][x] = c; }
  const R = read(G.map((r) => r.join(''))), r = solve(R, start(R), -1, 200000); if (!r || r.over) continue; const flat = G.flat(), n = flat.filter((c) => c === '#').length - 2 * (w + h) + 4, area = (w - 2) * (h - 2), how = r.way.filter((e) => e.how === 'throw').length, push = r.way.filter((e) => e.how === 'push').length;
  console.log(JSON.stringify({ t: r.turns, l: r.way.length, thr: how, push, walls: +(n / area).toFixed(2), m: trim(G.map((e) => e.join(''))) }));
}
