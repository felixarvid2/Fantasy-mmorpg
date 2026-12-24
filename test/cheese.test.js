// The Cheese War: a whole one from the first bell to the last, and everything one might do in the middle of it.
import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { startWar, sideOf, WAR, MID, at } from '../shared/cheese.js';
import { buildMap, walkable, findPath } from '../shared/maps.js';
import { ITEMS, TOKEN_SHOP } from '../shared/items.js';
const player = (w, name, lv = 30, line = 'vanguard') => { const out = [], p = w.join(newChar({ name, line, sex: 'f', hair: 0, dye: 0 }), (m) => out.push(...[].concat(m))); p.recv({ t: 'dev', lv, tier: lv > 22 ? 2 : 1, job: 15, map: 'haven', x: 31, y: 43 }); w.tick(0.1); p.lastHit = -99; p.got = out; return p; };
const run = (w, s, f) => { for (let i = 0; i < s * 10; i++) { w.tick(0.1); if (f && f()) return true; } return false; }, end = (p) => { p.flush(); return p.got.find((m) => m.t === 'cw' && m.s === 'end'); };
const war = (w, L) => { for (const p of L) p.recv({ t: 'cw', a: 'join' }); run(w, 40, () => L[0].z.war); return L[0].z.war; };

test('the field is the same for both villages, and one can walk all of it', () => {
  const m = buildMap('cheese'), [x0, y0] = at(-27, 0), [x1, y1] = at(27, 0); assert.ok(findPath(m, x0, y0, x1, y1, 6000).length); for (let a = -WAR.goal; a <= WAR.goal; a += 0.5) for (const b of [-1, 0, 1]) assert.ok(walkable(m, MID[0] + a, MID[1] + b), `${a} ${b}`);
  for (const q of [[-11.5, -7.5], [11.5, 7.5], [0, 7.5], [0, -7.5], [-11.5, 7.5], [11.5, -7.5]]) assert.ok(findPath(m, x0, y0, ...at(...q), 6000).length, String(q));
});
test('one signs up, ten people play, somebody wins, and everybody goes home', () => {
  const w = new World({ dev: true }), p = player(w, 'Pusher'), cr = p.c.cr, W = war(w, [p]); assert.ok(W); assert.deepEqual(W.team.map((t) => t.length), [WAR.team, WAR.team]); assert.equal(p.z.players.size, 10); p.flush(); assert.ok(!p.got.some((m) => m.t === 'sys' && /earned the title/.test(m.m) && !m.m.startsWith('Pusher')), 'nobody hears of the titles of villagers'); p.z.crew.push({ p, next: 0 }); // the villagers' mind plays this one as well
  assert.ok(run(w, 380, () => W.s === 'end'), 'it ended'); const e = end(p); assert.ok(e && e.b[0].length === 5 && Math.abs(e.x) <= WAR.goal); assert.equal(p.c.x2.cw[0] + p.c.x2.cw[1], 1); assert.equal(p.c.x2.cnt.cheeseN, 1); if (e.ok) { assert.ok(p.count('rind') >= 3); assert.ok(p.c.cr > cr); }
  p.recv({ t: 'cw', a: 'leave' }); w.tick(0.1); assert.equal(p.z.map, 'haven'); assert.equal(w.players.size, 1, 'the villagers have gone'); assert.equal(w.wars.size, 0); assert.ok(!Object.keys(w.zones).some((k) => k.startsWith('cheese')));
});
test('nobody dies of it, and nothing is lost', () => {
  const w = new World({ dev: true }), p = player(w, 'Faller'), W = war(w, [p]); run(w, 10, () => W.s === 'on'); const xp = p.c.xp, d = p.c.x2.cnt.deaths || 0, foe = W.team[1 - sideOf(W, p)][0]; w.killPlayer(p, foe); assert.ok(p.dead); assert.equal(p.c.xp, xp); assert.equal(p.c.x2.cnt.deaths || 0, d); assert.equal(W.st.get(foe).k, 1);
  assert.ok(run(w, 14, () => !p.dead), 'up again'); assert.ok(Math.abs(p.x - at(sideOf(W, p) ? 27 : -27, 0)[0]) < 5); assert.equal(p.z.war, W);
});
test('two players on opposite sides are enemies here, and nowhere else; friends are not', () => {
  const w = new World({ dev: true }), a = player(w, 'Aase', 60), b = player(w, 'Bodil', 12), W = war(w, [a, b]); assert.equal(b.z.war, W); assert.notEqual(sideOf(W, a), sideOf(W, b)); assert.ok(!w.hostile(a, b), 'not before the bell'); run(w, 12, () => W.s === 'on'); run(w, 0.3); b.grace = 0; assert.ok(w.hostile(a, b)); const mate = W.team[sideOf(W, a)].find((q) => q !== a); assert.ok(!w.hostile(a, mate));
  W.tea = w.now + 5; assert.ok(!w.hostile(a, b), 'not during tea'); W.tea = 0; b.hp = b.hpMax; let n = 0; while (!b.dead && n < 400) { b.lastHit = 0; w.strike(a, b, { mult: 1 }); n++; } assert.ok(n > 5, `level 60 against level 12 took ${n} blows`);
});
test('leaving early: the place is taken by a villager, and the last one turns off the light', () => {
  const w = new World({ dev: true }), a = player(w, 'Aase'), b = player(w, 'Bodil'), W = war(w, [a, b]), i = sideOf(W, a); run(w, 12); a.recv({ t: 'cw', a: 'leave' }); w.tick(0.1); assert.equal(a.z.map, 'haven'); assert.equal(W.team[i].length, 5); assert.equal(W.s, 'on'); assert.ok(!a.dead && !a.lock);
  const s = b.snapshot && b.snapshot(); assert.equal(b.c.map, 'haven', 'one is saved where one came from'); void s; w.leave(b); w.tick(0.1); assert.equal(w.wars.size, 0); assert.equal(w.players.size, 1);
});
test('no bottles, no beginners, and no paying those who only watched', () => {
  const w = new World({ dev: true }), kid = player(w, 'Kid', 5); kid.recv({ t: 'cw', a: 'join' }); assert.ok(!w.warQ); const p = player(w, 'Idle'), W = war(w, [p]); assert.ok(W); p.give({ id: 'potion_m', n: 3 }); const n = p.count('potion_m'); p.recv({ t: 'use', i: 'potion_m' }); assert.equal(p.count('potion_m'), n);
  run(w, 10, () => W.s === 'on'); W.x = 21.9 * (sideOf(W, p) ? -1 : 1); run(w, 60, () => W.s === 'end'); W.t = 0; if (W.s !== 'end') return; const e = end(p); if (!e.ok) assert.equal(p.count('rind'), 3, 'three for having been there once, and no more');
});
test('the rinds buy what they should', () => { const w = new World({ dev: true }), p = player(w, 'Buyer'); p.recv({ t: 'dev', map: 'haven', x: 31, y: 42.4 }); p.give({ id: 'rind', n: 90 }); for (const k in TOKEN_SHOP.rind) assert.ok(ITEMS[k], k); p.recv({ t: 'tbuy', s: 'rind', i: 'cos_curd' }); assert.equal(p.count('rind'), 10); assert.ok(p.c.inv.some((i) => i.id === 'cos_curd')); });
test('some wars, many levels', () => { for (const lv of [8, 45, 85]) { const w = new World({ dev: true }), p = player(w, 'Lv' + lv, lv, 'gunner'), W = startWar(w, [p]); p.z.crew.push({ p, next: 0 }); assert.ok(run(w, 380, () => W.s === 'end'), `level ${lv}`); let k = 0; for (const s of W.st.values()) k += s.k; assert.ok(k > 5 && k < 260, `level ${lv}: ${k} fell`); } });
