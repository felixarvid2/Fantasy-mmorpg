import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { AT } from '../shared/craft/sets.js';
import { walkable } from '../shared/maps.js';
import { WAY, YARDS, bedAt, cornerAt } from '../shared/tales/minute.js';
const [X, Y] = AT.tr_rmin, start = (cp = 0) => { const w = new World({ dev: true }), p = w.join(newChar({ name: 'Knop', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = 75; p.c.quests.t_rmin = [0]; const S = beginTale(p, 'rmin', 0); assert.ok(S); if (cp) { S.cp = cp; S.start(); } return { w, p, S }; };
const read = ({ S }) => { const q = S.wait; if (q && (q.kind === 'line' || q.kind === 'ask') && q.auto) q.auto(0); };
test('every corner of the bed can be walked beside, at a pace that anybody has got', () => {
  const { S } = start(2), top = WAY[WAY.length - 1][0]; for (let i = 0; i < 4; i++) for (let t = 0; t < top; t += 0.1) { const [a, b] = cornerAt(i, t), [c, d] = cornerAt(i, t + 0.1); assert.ok(walkable(S.z.m, X + a, Y + b), `corner ${i} at ${t.toFixed(1)}: ${a.toFixed(1)},${b.toFixed(1)}`); assert.ok(Math.hypot(a - c, b - d) / 0.1 < 4, `corner ${i} runs at ${t.toFixed(1)}`); } assert.equal(bedAt(top)[1], 0);
});
test('a gate is shut unless somebody stands on its stone, and an earlier you will do', () => {
  const G = start(), { w, p, S } = G; for (let i = 0; i < 600 && !(S.min.gates.length && !S.z.hold && S.wait && S.wait.kind !== 'line'); i++) { read(G); w.tick(0.1); } const g = S.min.gates[0], shut = () => !walkable(S.z.m, X + g.x, Y); assert.ok(shut()); w.warpTo(p, ...g.st); w.tick(0.1); w.tick(0.1); assert.ok(!shut());
  for (let i = 0; i < 40 && !S.min.olds.length; i++) w.tick(0.1); assert.equal(S.min.olds.length, 1); for (let i = 0; i < 60 && !(p.x < X - 15 && !S.z.hold); i++) { read(G); w.tick(0.1); } w.warpTo(p, X - 12, Y); w.tick(0.1); for (let i = 0; i < 30; i++) w.tick(0.1); assert.ok(!shut(), 'held by the first one'); w.warpTo(p, X + YARDS[0].to[0], Y); for (let i = 0; i < 20 && S.cp < 1; i++) w.tick(0.1); assert.equal(S.cp, 1);
});
test('it cannot be walked round, and somebody who lets go hears about it', () => {
  const G = start(), { w, S, p } = G; for (let i = 0; i < 600 && !S.min.gates.length; i++) { read(G); w.tick(0.1); } for (let y = -6; y <= 6; y++) assert.ok(!walkable(S.z.m, X - 9, Y + y));
  const H = start(2); let told = 0; const say = H.S.tell; H.S.tell = function (m) { if (m.startsWith('(')) told++; return say.call(this, m); }; for (let i = 0; i < 900 && !told; i++) { read(H); H.w.tick(0.1); } assert.ok(told); void p;
});
