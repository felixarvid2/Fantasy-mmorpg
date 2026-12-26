// A map that goes round, and a bookmaker who knows: both can be won on foot, and neither by being stubborn.
import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { findPath } from '../shared/maps.js';
import { FOLD, guess } from '../shared/tales/twomore.js';
test('Penny sees through whoever does the same thing, and whoever takes turns', () => {
  const play = (f, seed) => { let s = seed; const rnd = () => ((s = (s * 16807) % 2147483647) / 2147483647), past = []; let hit = 0; for (let i = 0; i < 12; i++) { const g = guess(past, rnd), k = f(i, past, rnd); if (g === k) hit++; past.push(k); } return hit; };
  const avg = (f) => { let t = 0; for (let i = 1; i <= 200; i++) t += play(f, i * 7919); return t / 200; };
  const same = avg(() => 1), turn = avg((i) => i % 3), swing = avg((i) => (i % 2) * 2), any = avg((i, p, r) => Math.floor(r() * 3)); assert.ok(same > 7 && turn > 5.5 && swing > 7, `${same} ${turn} ${swing}`); assert.ok(any < 4.8, `${any}`);
});
function run(id, r, act) {
  const w = new World({ dev: true }), p = w.join(newChar({ name: 'Vikare', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = 40; p.recompute(true); p.hp = p.hpMax; p.c.quests[`t_${id}`] = [0]; const S = beginTale(p, id, 0), go = (x, y) => w.walk(p, findPath(S.z.m, p.x, p.y, x, y, 2400)); let last = null, i = 0;
  for (; i < 9000 && !S.closed && !(S.over > w.now + 100); i++) { w.tick(0.1); const q = S.wait; if (!q || S.over) continue; if (q.kind === 'line' || q.kind === 'ask') { if (q !== last) { last = q; q.auto(r); } continue; } if (!S.z.hold) act(S, p, go, i); }
  assert.ok(S.over || S.closed, `${id} stuck at ${S.cp} ${JSON.stringify(S.goalMsg)} ${p.x - S.T.at[0]} ${p.y - S.T.at[1]}`); if (process.env.TELL) console.log(id, r, i / 10, 's, fails', S.fails); return Object.keys(p.c.x2.tale[id]);
}
test('the map: chase it to one edge, and come in over the opposite one', () => { for (const r of [0, 0.99]) { let dir = 0, fr = -99; const e = run('folded', r, (S, p, go, i) => { if (!S.fold || i % 4) return; const [X, Y] = S.T.at, ax = S.fold.a.x - X, x = p.x - X; if (!dir && Math.abs(ax) > FOLD.w - 1.4 && Math.sign(ax) !== Math.sign(x)) dir = -Math.sign(ax); if (dir && x * dir < -FOLD.w + 2) { dir = 0; fr = i; } if (i - fr < 26) return go(S.fold.a.x, S.fold.a.y); if (dir) go(X + dir * (FOLD.w + 1.4), S.fold.a.y); else go(X - Math.sign(ax || 1) * 3, S.fold.a.y); }); assert.ok(e.includes(r ? 'round' : 'flat')); } });
test('the gates: somebody who throws a dice gets there', () => { for (const r of [0, 0.99]) { let k = 0; const e = run('odds', r, (S, p, go, i) => { if (!S.odds || i % 5) return; if (p.x < S.T.at[0] - 2 && !p.path) k = Math.floor(Math.random() * 3); go(S.odds.x, S.odds.y(k)); }); assert.ok(e.includes(r ? 'coin' : 'party')); } });
