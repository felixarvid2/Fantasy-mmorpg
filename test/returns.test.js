import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { AT } from '../shared/craft/sets.js';
import { walkable } from '../shared/maps.js';
const start = (id) => { const w = new World({ dev: true }), p = w.join(newChar({ name: 'Knop', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = 60; p.c.quests[`t_${id}`] = [0]; const S = beginTale(p, id, 0); assert.ok(S); return { w, p, S, tick: (s) => { for (let i = 0; i < s * 10; i++) w.tick(0.1); } }; };
const lines = (G, stop, max = 400) => { for (let i = 0; i < max && !stop(); i++) { const q = G.S.wait; if (q && (q.kind === 'line' || q.kind === 'ask') && q.auto) q.auto(0); G.tick(0.3); } };
test('the three knots can be walked, by somebody who thinks first', () => {
  const G = start('rrope'), { S, p, w } = G, [X, Y] = AT.tr_rproof, V = () => S.knot, way = (i, L) => { const n = S.cp; for (let k = 0; k + 1 < L.length; k++) { const [a, b] = [L[k], L[k + 1]], d = Math.hypot(b[0] - a[0], b[1] - a[1]), m = Math.ceil(d / 0.4); for (let q = k ? 1 : 0; q <= m; q++) { const x = X + a[0] + ((b[0] - a[0]) * q) / m, y = Y + a[1] + ((b[1] - a[1]) * q) / m; if (S.cp !== n) return; assert.ok(walkable(S.z.m, x, y), `${x - X},${y - Y}`); w.warpTo(p, x, y); w.tick(0.05); w.tick(0.05); } } return i; };
  const ANS = [[[[-6, -3], [6, -3]], [[-6, 3], [6, 3]]], [[[-7, -3], [0, -3], [2, 3]], [[-7, 3], [-2, -1]], [[7, -3], [7, 3]]], [[[-7, 0], [-3, 0], [-1, -1.6], [2, -1.6], [4, 0], [7, 0]], [[-3, -3], [3, -3]], [[-3, 3], [0, 0]], [[3, 3], [7, 3.6]]]];
  for (let k = 0; k < 3; k++) { lines(G, () => V().k === k && !S.z.hold); assert.equal(V().k, k); w.warpTo(p, X, Y + 5); G.tick(0.5); ANS[k].forEach((L, i) => { w.warpTo(p, X + L[0][0], Y + L[0][1] + 1.6); w.tick(0.1); w.tick(0.1); way(i, L); if (S.cp <= k) assert.ok(V().laid[i], `knot ${k} rope ${i}`); }); G.tick(1); assert.equal(S.cp, k + 1); } lines(G, () => S.closed || S.over); assert.ok(S.over || S.closed);
});
test('a rope that crosses another one comes loose', () => {
  const G = start('rrope'), { S, p, w } = G, [X, Y] = AT.tr_rproof; lines(G, () => S.knot.k === 0 && !S.z.hold); const go = (L) => { for (const [x, y] of L) { w.warpTo(p, X + x, Y + y); w.tick(0.1); } }; go(Array.from({ length: 31 }, (_, i) => [-6 + i * 0.4, -3])); assert.ok(S.knot.laid[0]); go([[-6, 3], [-5, 2], [-4, 0], [-3, -2], [-2, -4]]); assert.equal(S.knot.on, null); assert.ok(!S.knot.laid[1]);
});
test('nobody on the quay is helped by the wrong thing', () => {
  const G = start('rclock'), { S } = G; let told = [], rounds = 0; const say = S.tell; S.tell = function (m) { told.push(m); return say.call(this, m); }; const seen = new Set(); for (let i = 0; i < 3000 && !S.over && !S.closed; i++) { const q = S.wait; if (q && q.auto) { if (q.kind === 'use' && !seen.has(q)) { seen.add(q); q.auto(Math.random()); } else if (q.kind !== 'use') q.auto(0); } if (told.some((m) => m.startsWith('The clock clears'))) rounds = 1; G.tick(0.2); }
  assert.ok(S.over || S.closed); for (const w of ['He takes one more step', 'Slap, slap, slap, on the lid', 'She sits down', 'The cake does not']) assert.ok(told.some((m) => m.includes(w)), w); void rounds;
});
