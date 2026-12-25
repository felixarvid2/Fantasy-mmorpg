import test from 'node:test'; import assert from 'node:assert/strict'; import { readFileSync } from 'node:fs';
import { World, newChar } from '../shared/world.js'; import { beginTale } from '../shared/stage.js'; import { HOP, covers } from '../shared/hop.js'; import { walkable } from '../shared/maps.js';

const hero = (map = 'meadow', lv = 20) => { const w = new World({ dev: true }), got = [], p = w.join(newChar({ name: 'Hopp', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), (m) => got.push(...[].concat(typeof m === 'string' ? JSON.parse(m) : m))); if (p.z.stage) p.z.stage.close(); p.recv({ t: 'dev', lv }); p.enter(map, 30, 30); const [x, y] = p.z.freeSpot(30, 30, 6); w.warpTo(p, x, y); w.tick(0.1); return { w, p, got, run: (s) => { for (let i = 0; i < s * 20; i++) w.tick(0.05); p.flush(); } }; };
const open = (p) => [...Array(16)].map((_, i) => i * Math.PI / 8).sort((a, b) => far(p, b) - far(p, a))[0], far = (p, a) => { let d = 0; while (d < 4 && walkable(p.z.m, p.x + Math.cos(a) * d, p.y + Math.sin(a) * d)) d += 0.1; return d; };

test('a jump is a jump: so far, no farther, never through a wall, and not again at once', () => {
  const { w, p, run } = hero(); const a = open(p), x = p.x, y = p.y; p.recv({ t: 'hop', a }); const d = Math.hypot(p.x - x, p.y - y); assert.ok(d > 2.3 && d <= HOP.far + 0.01, `${d}`); const at = [p.x, p.y]; p.recv({ t: 'hop', a }); assert.deepEqual([p.x, p.y], at); run(HOP.every + 0.1); p.recv({ t: 'hop', a: a + Math.PI }); assert.ok(Math.hypot(p.x - at[0], p.y - at[1]) > 0.4);
  for (let i = 0; i < 300; i++) { p.hopAt = 0; w.warpTo(p, ...p.z.freeSpot(30 + Math.random() * 20, 30 + Math.random() * 20, 8)); p.recv({ t: 'hop', a: Math.random() * 7 }); assert.ok(walkable(p.z.m, p.x, p.y)); } const q = [p.x, p.y]; p.hopAt = 0; for (const v of [NaN, 'x', null, undefined, {}, Infinity]) p.recv({ t: 'hop', a: v }); assert.deepEqual([p.x, p.y], q);
});
test('in the air nothing hits, and on the ground it does', () => {
  const { w, p, run } = hero(); const m = p.z.spawnMob('glimmop', p.x + 1, p.y, { lvl: 60, once: true }); p.hp = p.hpMax; p.recv({ t: 'hop', a: open(p) }); for (let i = 0; i < 20; i++) w.strike(m, p, { sure: true, mult: 3 }); assert.equal(p.hp, p.hpMax); run(0.6); m.tgt = null; w.strike(m, p, { sure: true }); assert.ok(p.hp < p.hpMax);
});
test('at the last moment it is worth more, and too early it is not; and nobody walks back into the red', () => {
  const { w, p, got, run } = hero(); p.hp = p.hpMax; p.z.at(p.x, p.y, { t: 'tg', x: p.x, y: p.y, r: 2, ms: 1400 }); p.recv({ t: 'hop', a: open(p) }); assert.ok(!p.buffs.nick); assert.ok(p.hopWait > w.now + 1.3); run(3.4);
  p.z.at(p.x, p.y, { t: 'tg', x: p.x, y: p.y, r: 2, ms: 1000 }); run(0.65); const atk = p.D.atk; p.recv({ t: 'hop', a: open(p) }); assert.ok(p.buffs.nick); assert.ok(p.D.atk > atk * 1.1); assert.ok(p.hopAt - w.now <= HOP.again + 0.01); p.flush(); assert.ok(got.some((q) => q.t === 'dg' && q.n)); run(HOP.gain + 0.2); assert.ok(!p.buffs.nick); assert.equal(p.c.x2.cnt.nicks, 1); assert.equal(p.c.x2.cnt.hops, 2);
});
test('the shapes on the ground are the shapes that hit', () => {
  assert.ok(covers({ x: 0, y: 0, r: 2, i: 0 }, 1.4, 1.4) && !covers({ x: 0, y: 0, r: 2, i: 0 }, 1.5, 1.5)); assert.ok(!covers({ x: 0, y: 0, r: 5, i: 2.6 }, 1, 1) && covers({ x: 0, y: 0, r: 5, i: 2.6 }, 3, 1)); const L = { x: 0, y: 0, r: 9, a: 0, w: 1 }; assert.ok(covers(L, 8, 0.9) && !covers(L, 8, 1.1) && !covers(L, -1, 0) && !covers(L, 9.5, 0));
});
test('a step taken in the air is taken on landing, and frozen feet do not jump', () => {
  const { w, p, run } = hero(); p.recv({ t: 'hop', a: open(p) }); const [x, y] = p.z.freeSpot(p.x + 3, p.y, 1); p.recv({ t: 'move', x, y }); assert.ok(!p.path); run(0.35); assert.ok(p.path); run(4); w.afflict(p, 'freeze', 5, null); if (p.st.freeze) { const q = [p.x, p.y]; p.hopAt = 0; p.recv({ t: 'hop', a: open(p) }); assert.deepEqual([p.x, p.y], q); }
});
test('in a tale a blast on the ground goes past, and nobody jumps out of a conversation', () => {
  const { w, p } = hero('haven'); const S = beginTale(p, 'lamps', 0); assert.ok(S); p.lock = true; const q = [p.x, p.y]; p.recv({ t: 'hop', a: 0 }); assert.deepEqual([p.x, p.y], q); p.lock = false; S.z.hold = 0; p.hopAt = 0; p.hp = p.hpMax; p.hopT = w.now + 0.4; S.burn(p, 0.5, 'a test'); assert.equal(p.hp, p.hpMax); p.hopT = 0; S.burn(p, 0.5, 'a test'); assert.ok(p.hp < p.hpMax);
});
test('the browser knows how', () => { const g = readFileSync(new URL('../client/js/game.js', import.meta.url), 'utf8'), h = readFileSync(new URL('../client/js/hop.js', import.meta.url), 'utf8'); assert.match(g, /ShiftLeft/); assert.match(g, /hopGame/); assert.match(h, /on_dg/); });
