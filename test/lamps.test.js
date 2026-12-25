import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { walkable } from '../shared/maps.js';
import { MAPS, buildMap } from '../shared/maps.js';
import { MOBS } from '../shared/monsters.js';
import { BOARDS, alongRoad, lengthOf, offRoad } from '../shared/tales/lampset.js';
import * as L from '../shared/lamps.js';

const start = (n = 0, x = {}) => {
  const w = new World({ dev: true }), c = newChar({ name: 'Lykta', line: 'strider', sex: 'm', hair: 0, dye: 0 }); Object.assign(c, { level: 30, tier: 2 }); const sent = [], p = w.join(c, (s) => { for (const m of [].concat(typeof s === 'string' ? JSON.parse(s) : s)) sent.push(m); }); c.x2.lm = { s: Array(n).fill(3), ...x }; L.lampsOf(c); if (p.z.stage) p.z.stage.close(); const S = beginTale(p, 'lamps', n);
  const run = (sec, f = () => {}) => { for (let i = 0; i < sec * 10 && !S.closed; i++) { w.tick(0.1); p.flush(); if (S.over) S.over = w.now; if ((S.z.hold || p.lock) && S.wait && S.wait.auto && !(S.lm && S.lm.on && !S.z.hold)) S.wait.auto(0.5); if (f(i) === true) return true; } return false; };
  run(200, () => S.lm && S.lm.on && S.lm.idle); return { w, c, p, S, run, sent, G: S.lm };
};

test('every road can be walked, and every stone can be reached and is not on the road', () => {
  const m = buildMap('tr_lamps'); for (const B of BOARDS) { for (const r of B.roads) for (let s = 0; s < lengthOf(r); s += 0.5) { const q = alongRoad(r, s); assert.ok(walkable(m, q.x, q.y), `${B.n} ${s}`); } assert.equal(B.plots.length, 15); for (const q of B.plots) { assert.ok(offRoad(B.roads, q) >= 1.4, B.n); assert.ok(walkable(m, q[0], q[1]), `${B.n} ${q}`); } } assert.ok(MAPS.tr_lamps);
});
test('lamps, darks and nights add up', () => {
  for (const k of L.DARK_IDS) assert.ok(MOBS[k], k); for (const k of L.LAMP_IDS) { const M = L.LAMPS[k]; assert.equal(M.L.length, 2); assert.equal(M.F.length, 2); assert.ok(L.paidFor(k, 'a') * L.BACK < L.paidFor(k, 'a')); }
  for (let n = 0; n <= L.ENDLESS; n++) for (let i = 0; i < Math.min(40, L.nightOf(n).w); i++) { const W = L.waveOf(n, i); assert.deepEqual(W, L.waveOf(n, i)); assert.ok(W.length); for (const [k, c] of W) { assert.ok(L.DARKS[k], k); assert.ok(c >= 1 && c <= 26); } }
  for (const n of [5, 9, 13, 14]) assert.ok(L.waveOf(n, L.nightOf(n).w - 1).some(([k]) => L.DARKS[k].boss)); assert.ok(L.CUP_IDS.reduce((a, k) => a + L.CUPS[k][2].reduce((p, q) => p + q, 0), 0) <= L.NIGHTS.length * 3);
});
test('nobody can build without wicks, where there is already a lamp, or what is still in the attic', () => {
  const { G, p, S } = start(0); G.c = 60; G.do(p, { a: 'b', i: 0, k: 'house' }); assert.equal(G.P[0].k, null); G.do(p, { a: 'b', i: 0, k: 'candle' }); assert.equal(G.P[0].k, 'candle'); assert.equal(G.c, 10); G.do(p, { a: 'b', i: 1, k: 'candle' }); assert.equal(G.P[1].k, null); G.c = 1000; G.do(p, { a: 'b', i: 0, k: 'kettle' }); assert.equal(G.P[0].k, 'candle'); G.do(p, { a: 'u', i: 0, v: 'a' }); assert.equal(G.P[0].lv, 1); G.do(p, { a: 'u', i: 0, v: 2 }); G.do(p, { a: 'u', i: 0, v: 'b' }); assert.equal(G.P[0].lv, 'b'); const c = G.c; G.do(p, { a: 's', i: 0 }); assert.equal(G.P[0].k, null); assert.equal(G.c, c + Math.round(190 * 0.7));
  for (const m of [{}, { a: 'b' }, { a: 'b', i: 99, k: 'candle' }, { a: 'b', i: 2, k: '__proto__' }, { a: 'u', i: 2, v: 2 }, { a: 's', i: 3 }, { a: 'b', i: 'x', k: 5 }]) G.do(p, m); assert.ok(!S.closed);
});
test('left alone they walk all the way and blow the lamp out, and then it can be tried again', () => {
  const { G, p, S, run, c } = start(1); p.enterless = 1; G.life = 3; G.do(p, { a: 'go' }); const far = []; assert.ok(run(180, () => { for (const m of G.M) far.push(m.s); p.hp = p.hpMax; return !G.on; })); assert.ok(Math.max(...far) > 60); assert.equal(c.x2.lm.s[1], undefined); run(30, () => S.lm !== G || S.closed); assert.ok(S.closed || S.lm !== G || S.wait);
});
test('a night with enough lamps is won, stars are written down, and they never leave the road', () => {
  const { G, p, run, c } = start(0); G.c = 5000; G.P.forEach((q, i) => { G.do(p, { a: 'b', i, k: i % 2 ? 'candle' : 'kettle' }); G.do(p, { a: 'u', i, v: 2 }); G.do(p, { a: 'u', i, v: i % 4 < 2 ? 'a' : 'b' }); }); const B = BOARDS[0]; assert.ok(run(400, () => { if (G.idle) G.do(p, { a: 'go' }); for (const m of G.M) if (!m.dead && !m.K.fly) assert.ok(offRoad(B.roads, [m.x, m.y]) < 0.95, `${m.mob} ${m.x} ${m.y}`); return !G.on; })); run(8, () => c.x2.lm.s[0]); assert.equal(c.x2.lm.s[0], 3); assert.ok(c.x2.lm.k > 10);
});
test('whoever puts lamps out does, and a hand puts them on again', () => {
  const { G, p, S, w, run } = start(6); G.c = 9000; G.P.forEach((q, i) => G.do(p, { a: 'b', i, k: 'read' })); G.do(p, { a: 'go' }); w.warpTo(p, ...BOARDS[2].last); const m0 = run(200, () => { p.hp = p.hpMax; for (const m of G.M) if (m.mob !== 'snuffer') m.hp = 1; return G.P.some((q) => q.out); }); assert.ok(m0); const q = G.P.find((o) => o.out); assert.equal(q.e.s, 'lm_out'); w.warpTo(p, q.x + 1, q.y + 1); assert.ok(run(5, () => !q.out)); assert.equal(q.e.s, 'lm_read1'); assert.ok(!S.closed);
});
test('hands are worth the same to everybody, and a push goes back along the road', () => {
  const { G, p, w, run } = start(2); G.c = 9000; G.do(p, { a: 'go' }); run(4, () => G.M.length); const m = G.M[0]; m.hp = m.hpMax = m.hpMax * 40; w.hurt(p, m, 1e9); assert.ok(m.hp > m.hpMax * 0.7 && m.hp < m.hpMax, 'one blow does not do it for a big one'); m.hp = 1; let back = 0; G.P.forEach((q, i) => G.do(p, { a: 'b', i, k: 'jack' })); const was = new Map(); run(40, () => { for (const o of G.M) { if (was.has(o) && o.s < was.get(o) - 1) back++; was.set(o, o.s); } return back > 2; }); assert.ok(back > 2);
});
test('all fifteen nights and the longest one can be played through to the end', () => {
  for (const n of [5, 9, 14, L.ENDLESS]) { const { G, p, S, run, c } = start(n); if (n === L.ENDLESS) c.x2.lm.s = Array(15).fill(3); let waves = 0; const V = L.nightOf(n); const ok = run(3000, (i) => { if (!G.on) return true; if (n === L.ENDLESS && G.wave > 13) G.life = 0; if (G.wave > waves) waves = G.wave; p.hp = p.hpMax; if (G.idle) G.do(p, { a: 'go' }); else if (i % 200 === 199) for (const m of G.M) { m.tame = null; m.hp = 1; m.low = 0; p.w.hurt(p, m, 9); } if (G.life < 5 && n !== L.ENDLESS) G.life = 20; if (n === L.ENDLESS && i % 200 === 5 && G.wave > 13) for (const m of G.M) m.s = m.L; return false; }); assert.ok(ok, `night ${n + 1} at wave ${waves}`); if (n !== L.ENDLESS) { assert.equal(waves, V.w); run(120, () => S.closed || (n < 14 && c.x2.lm.s[n])); assert.ok(c.x2.lm.s[n]); if (n === 14) assert.equal(c.x2.lm.end, 1); } }
});
test('what is remembered survives nonsense', () => {
  for (const lm of [null, 5, [], { s: 'x', up: 7, seen: 3 }, { s: [3, 0, 3], up: { oil: 99, __proto__x: 1 }, b: -5, seen: ['smudge', 'smudge', 'cow'], end: 1 }]) { const c = { x2: { lm } }; L.cleanLamps(c); const x = L.lampsOf(c); assert.ok(L.spentOf(x) <= L.starsOf(x)); assert.ok(!x.end); assert.ok(L.openTo(x) <= 1); }
  const x = { s: [3, 3], up: {} }; assert.ok(L.buyCup(x, 'purse')); assert.ok(!L.buyCup(x, 'self') || L.spentOf(x) <= 6); assert.ok(!L.buyCup(x, 'constructor')); while (L.CUP_IDS.some((k) => L.buyCup(x, k))); assert.ok(L.spentOf(x) <= 6);
});
test('two in the street: both can build, both are paid, and whoever falls gets up again', () => {
  const w = new World({ dev: true }), got = [], [a, b] = ['Ett', 'Tva'].map((name, i) => w.join(newChar({ name, line: i ? 'acolyte' : 'vanguard', sex: 'f', hair: 1, dye: 0 }), (m) => { for (const q of [].concat(typeof m === 'string' ? JSON.parse(m) : m)) if (i && q.t === 'lm') got.push(q); })); for (const p of [a, b]) { if (p.z.stage) p.z.stage.close(); p.recv({ t: 'dev', lv: 20 }); p.enter('haven', 30, 30); } a.recv({ t: 'party', a: 'invite', id: b.id, name: 'Tva' }); b.recv({ t: 'party', a: 'accept' }); w.tick(0.1);
  if (!a.party) { const P = { lead: a, m: [a, b], id: 1 }; a.party = b.party = P; } const S = beginTale(a, 'lamps', 0); assert.equal(S.z.players.size, 2); const run = (sec, f) => { for (let i = 0; i < sec * 10 && !S.closed; i++) { w.tick(0.1); a.flush(); b.flush(); if (S.z.hold && S.wait && S.wait.auto) S.wait.auto(0.5); if (f()) return true; } return false; }; assert.ok(run(100, () => S.lm && S.lm.on && S.lm.idle));
  const G = S.lm, e = G.P[3].e; b.recv({ t: 'scene', a: 'use', id: e.id }); w.tick(0.1); b.flush(); assert.ok(got.some((m) => m.a === 'plot' && m.i === 3)); b.recv({ t: 'lm', a: 'b', i: 3, k: 'candle' }); assert.equal(G.P[3].k, 'candle'); b.recv({ t: 'lm', a: 'go' }); assert.ok(run(5, () => G.wave === 1)); w.hurt(null, b, 1e9); assert.ok(b.dead); assert.ok(run(12, () => !b.dead)); w.hurt(null, a, 1e9); assert.ok(run(12, () => !a.dead)); assert.ok(!S.closed && G.on);
});
