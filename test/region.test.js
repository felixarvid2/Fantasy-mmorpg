// Eight errands in eight places, on foot, both ways.
import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { findPath } from '../shared/maps.js';
import { COMMAS, REGION, SKIES, aim, jars, plates, toss } from '../shared/tales/region.js';

test('the mushrooms can always be seen through', () => { for (let i = 0; i < 300; i++) { const n = 3 + (i % 2), k = 1 + (i % 2), q = jars(n, k); assert.ok(q); assert.ok(q.s < n); } });
test('there is always a way over the magnets, and it changes colour on the way', () => { for (let i = 0; i < 120; i++) { const B = plates(9, 5); assert.ok(B); let me = 'r'; B.P.forEach((q, j) => { const c = B.G[q]; assert.notEqual(c, me); if (c === 'v') me = me === 'r' ? 'b' : 'r'; if (j) assert.equal(Math.abs((q % 9) - (B.P[j - 1] % 9)) + Math.abs(Math.floor(q / 9) - Math.floor(B.P[j - 1] / 9)), 1); }); assert.equal(B.P.at(-1) % 9, 8); } });
test('the moon can get home from everywhere, but not by chance', () => { for (const Q of SKIES) { const b = aim(Q); assert.ok(b); let n = 0; for (let a = 0; a < 60; a++) for (let d = 1; d < 5; d++) if (toss(...Q.m, -Math.cos(a / 9.55) * d * 1.9, -Math.sin(a / 9.55) * d * 1.9, Q.W, Q.hole).in) n++; assert.ok(n < 24, `${n}`); } });
test('every comma has got a place', () => { for (const q of COMMAS) assert.ok(q.at < q.w.length - 1 && q.good && q.bad.def); });
const run = (id, r) => {
  const w = new World({ dev: true }), p = w.join(newChar({ name: 'Knop', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = REGION[id].lv; p.recompute(true); p.hp = p.hpMax; p.c.quests[`t_${id}`] = [0]; const S = beginTale(p, id, 0), [X, Y] = S.T.at; let last = null, step = 0, i = 0; const D = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), go = (x, y) => { const L = findPath(S.z.m, p.x, p.y, x, y, 2400); w.walk(p, L); };
  for (; i < 9000 && !S.closed && !(S.over > w.now + 100); i++) {
    w.tick(0.1); const q = S.wait; if (!q || S.over) continue; if (q.kind === 'line' || q.kind === 'ask') { if (q !== last) { last = q; q.auto(r); } continue; } if (S.z.hold) continue;
    if (id === 'foretold' && S.trace) { if (i % 2 === 0) w.walk(p, [[S.trace[1], S.trace[2]]]); } else if (id === 'magnet' && S.board) { const { B, pos } = S.board; if (B !== last?.B) { step = 0; last = { B }; } if (step >= B.P.length) { w.walk(p, [[S.goalMsg.x, S.goalMsg.y]]); continue; } if (!step && Math.abs(p.y - pos(B.P[0])[1]) > 0.3) { w.walk(p, [[p.x, pos(B.P[0])[1]]]); continue; } const [x, y] = pos(B.P[step]); if (Math.hypot(p.x - x, p.y - y) < 0.3) step++; if (step < B.P.length) w.walk(p, [pos(B.P[step])]); else w.walk(p, [[S.goalMsg.x, S.goalMsg.y]]); }
    else if (id === 'shyclouds' && S.beds) { if (i % 2) continue; const { cl, BED } = S.clouds, b = BED.findIndex((_, j) => S.beds()[j] < 7); if (b < 0) continue; const bx = X + BED[b][0], by = Y + BED[b][1], c = [...cl].sort((a, e) => Math.hypot(a.x - bx, a.y - by) - Math.hypot(e.x - bx, e.y - by))[0], d = Math.hypot(c.x - bx, c.y - by); if (d < 1.5) { if (D(p, c) < 3) go(p.x + (p.x - c.x), p.y + (p.y - c.y)); continue; } const bh = { x: c.x + ((c.x - bx) / d) * 1.8, y: c.y + ((c.y - by) / d) * 1.8 }, side = (p.x - c.x) * (c.x - bx) + (p.y - c.y) * (c.y - by); if (side < 0 && D(p, c) < 4.2) { const nx = -(c.y - by) / d, ny = (c.x - bx) / d, s = (p.x - c.x) * nx + (p.y - c.y) * ny > 0 ? 1 : -1; go(c.x + nx * 3.6 * s + ((c.x - bx) / d) * 1.6, c.y + ny * 3.6 * s + ((c.y - by) / d) * 1.6); } else go(bh.x, bh.y); }
    else if (id === 'onenail' && S.nail) { const T = S.tilt(), goat = [...S.z.ents.values()].find((e) => e.name === 'The Goat'); if (Math.hypot(...T) > 1.2 && i % 30 === 0) S.used = goat; else if (S.nail.have()) { if (i % 3 === 0) go(X, Y); } else { const e = S.nail.par.includes(last) ? last : [...S.nail.par].sort((a, b) => ((a.x - X) * T[0] + (a.y - Y) * T[1]) - ((b.x - X) * T[0] + (b.y - Y) * T[1]))[0]; last = e; if (e && D(e, p) < 1.7) S.used = e; else if (e && i % 3 === 0) go(e.x, e.y); } }
    else if (q !== last) { last = q; if (q.auto) q.auto(r); }
  }
  assert.ok(S.over || S.closed, `${id} stuck at ${S.cp}: ${JSON.stringify(S.goalMsg)}`); assert.ok(p.c.x2.tale[id][REGION[id].ends[r ? 1 : 0][0]], `${id}: the other end`); return [S.fails, i / 10];
};
for (const id of Object.keys(REGION)) test(`${id}, both ways`, () => { for (const r of [0, 0.99]) { const [f, s] = run(id, r); assert.ok(f < 4, `${f} falls`); if (process.env.TELL) console.log(id, r, 'falls', f, 'seconds', s); } });
