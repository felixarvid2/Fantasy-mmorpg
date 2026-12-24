// Looks for good rooms for the Sunday House: draws chambers with things in the openings, plays them through, changes one thing at a time, and keeps what
// makes one think longer. Whatever turns out not to matter is taken away again. `node tools/duo-rooms.js <seed> <seconds> <least turns>` prints rooms as JSON lines.
import { read, solve, start, sees } from '../shared/vault/duo.js';
const [seed = 1, secs = 20, least = 5] = process.argv.slice(2).map(Number); let s0 = seed * 7919 + 13; const rnd = () => { s0 = (s0 * 1664525 + 1013904223) >>> 0; return s0 / 4294967296; }, int = (n) => Math.floor(rnd() * n), pick = (a) => a[int(a.length)];
const ONLY = process.env.ONLY || 'abcABC123456m~=:O<>^v', MUST = process.env.MUST || '', WANT = +process.env.WANT || 0, ok = (c) => ONLY.includes(c); // ONLY: what may be in it, MUST: what has to be, WANT: how many turns
const T = 'abcABC'.split('').filter(ok), GATE = '123456'.split('').filter(ok), HOLES = [...GATE, ...GATE, ...'m~=:'.split('').filter(ok), '.'], CATS = '><^v'.split('').filter(ok);
const show = (G) => G.map((r) => r.join('')), copy = (G) => G.map((r) => [...r]);

function shell() { // chambers: some long walls, and in every wall an opening or two
  const w = 9 + 2 * int(3), h = 7 + 2 * int(3), G = Array.from({ length: h }, (_, y) => Array.from({ length: w }, (_, x) => (!x || !y || x === w - 1 || y === h - 1 ? '#' : '.'))), xs = [], ys = [];
  const nx = 1 + int(2), ny = int(3); for (let i = 0; i < nx; i++) { const x = 2 + 2 * int((w - 3) / 2 | 0) + (int(2)); if (x > 1 && x < w - 2 && !xs.some((q) => Math.abs(q - x) < 2)) xs.push(x); } for (let i = 0; i < ny; i++) { const y = 2 + int(h - 4); if (!ys.some((q) => Math.abs(q - y) < 2)) ys.push(y); }
  for (const x of xs) for (let y = 1; y < h - 1; y++) G[y][x] = '#'; for (const y of ys) for (let x = 1; x < w - 1; x++) G[y][x] = '#';
  const X = [0, ...xs.sort((a, b) => a - b), w - 1], Y = [0, ...ys.sort((a, b) => a - b), h - 1], open = [];
  for (const x of xs) for (let j = 0; j + 1 < Y.length; j++) { const n = Y[j + 1] - Y[j] - 1; if (n > 0) open.push([x, Y[j] + 1 + int(n)]); } for (const y of ys) for (let i = 0; i + 1 < X.length; i++) { const n = X[i + 1] - X[i] - 1; if (n > 0) open.push([X[i] + 1 + int(n), y]); }
  for (const [x, y] of open) if (rnd() < 0.85) G[y][x] = pick(HOLES); return G;
}
const free = (G) => { const L = []; G.forEach((r, y) => r.forEach((c, x) => { if (c === '.') L.push([x, y]); })); return L; };
const drop = (G, c) => { const L = free(G); if (!L.length) return false; const [x, y] = pick(L); G[y][x] = c; return true; };
function fresh() { const G = shell(); drop(G, 'L'); drop(G, 'l'); if (!drop(G, 'x') || !free(G).length) return null; const [x, y] = [G.findIndex((r) => r.includes('x'))].map((v) => [G[v].indexOf('x'), v])[0], n = [[1, 0], [-1, 0], [0, 1], [0, -1]].map(([a, b]) => [x + a, y + b]).filter(([a, b]) => G[b][a] === '.'); if (!n.length) return null; const [a, b] = pick(n); G[b][a] = 'x'; for (let i = 2 + int(3); i--;) drop(G, pick(T)); if (ok('O')) for (let i = int(3); i--;) drop(G, 'O'); if (CATS.length && rnd() < 0.4) drop(G, pick(CATS)); return G; }
function twist(G0) { // one small change
  const G = copy(G0), spots = []; G.forEach((r, y) => r.forEach((c, x) => { if (x && y && x < r.length - 1 && y < G.length - 1 && c !== '.' && c !== '#') spots.push([x, y, c]); })); const k = rnd();
  if (k < 0.45 && spots.length) { const [x, y, c] = pick(spots); if (HOLES.includes(c)) G[y][x] = pick([...HOLES, '#']); else if (T.includes(c)) { if (rnd() < 0.5) G[y][x] = pick(T); else { G[y][x] = '.'; drop(G, c); } } else if (c === 'x') { if (rnd() < 0.8) return null; } else { G[y][x] = '.'; drop(G, c); } }
  else if (k < 0.62) drop(G, pick([...T, ...'O~=:'.split('').filter(ok)])); else if (k < 0.7 && CATS.length) drop(G, pick(CATS)); else if (k < 0.85) { const L = []; G.forEach((r, y) => r.forEach((c, x) => { if (c === '#' && x && y && x < r.length - 1 && y < G.length - 1) L.push([x, y]); })); if (L.length) { const [x, y] = pick(L); G[y][x] = pick([...HOLES, '.']); } } else drop(G, '#'); return G;
}
const count = (G, c) => G.flat().filter((q) => c.includes(q)).length;
function judge(G, cap = 25000) {
  if (count(G, 'O') > 2 || count(G, '<>^v') > 2 || count(G, 'x') !== 2 || count(G, 'abcABC') > 6) return null; const R = read(show(G)); if (R.big < 0 || R.small < 0 || sees(R, start(R)) >= 0) return null; const r = solve(R, start(R), -1, cap); if (!r || r.over) return null;
  const how = new Set(r.way.map((q) => q.how)), kinds = new Set(G.flat().filter((c) => !'.#Llx'.includes(c)).map((c) => ('abc'.includes(c) ? 'p' : 'ABC'.includes(c) ? 'P' : '123'.includes(c) ? 'g' : '456'.includes(c) ? 'G' : '<>^v'.includes(c) ? 'K' : c)));
  return { turns: r.turns, len: r.way.length, n: r.n, v: r.turns * 10 + r.way.length * 0.12 + how.size * 2 + kinds.size * 2 - count(G, 'abcABC') * 1.2 - count(G, 'O') };
}
function prune(G) { let j = judge(G); for (let again = 1; again;) { again = 0; for (let y = 1; y < G.length - 1; y++) for (let x = 1; x < G[0].length - 1; x++) { const c = G[y][x]; if ('.#Llx'.includes(c)) continue; for (const q of HOLES.includes(c) ? ['#', '.'] : ['.']) { const N = copy(G); N[y][x] = q; const v = judge(N); if (v && v.turns >= j.turns) { G = N; j = v; again = 1; break; } } } } return [G, j]; }
const solid = (r) => /^#+$/.test(r), turn = (m) => [...m[0]].map((_, x) => m.map((r) => r[x]).join('')), cut = (m) => { while (m.length > 4 && solid(m[0]) && solid(m[1])) m = m.slice(1); while (m.length > 4 && solid(m.at(-1)) && solid(m.at(-2))) m = m.slice(0, -1); return m; }, trim = (m) => turn(cut(turn(cut(m)))); // no thicker walls round it than it needs
const end = Date.now() + secs * 1000, seen = new Set();
while (Date.now() < end) {
  let G = null, j = null; for (let i = 0; i < 400 && !j; i++) { G = fresh(); j = G && judge(G, 20000); } if (!j) continue; let best = G, bj = j, stale = 0; const want = WANT || 4 + int(11);
  while (stale < 260 && bj.turns < want && Date.now() < end) { const N = twist(best), v = N && judge(N); if (v && v.v >= bj.v) { if (v.v > bj.v) stale = 0; best = N; bj = v; } else stale++; }
  if (bj.turns < least || (WANT && bj.turns > WANT + 1)) continue; [best, bj] = prune(best); const m = trim(show(best)), k = m.join('/'); if (bj.turns >= least && !seen.has(k) && [...MUST].every((c) => k.includes(c))) { seen.add(k); console.log(JSON.stringify({ t: bj.turns, l: bj.len, m })); }
}
