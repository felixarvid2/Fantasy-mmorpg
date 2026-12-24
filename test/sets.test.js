import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { outgrown } from '../shared/fit.js';
import { inSets, dressed, setList } from '../shared/sets.js';
import { ITEMS } from '../shared/items.js';
const hero = () => { const w = new World({ dev: true }), out = [], c = newChar({ name: 'Dresser', line: 'vanguard', sex: 'f', hair: 0, dye: 0 }), p = w.join(c, (m) => out.push(...[m].flat())); p.recv({ t: 'dev', lv: 50, tier: 3 }); if (p.z.stage) p.recv({ t: 'scene', a: 'quit' }); return { w, p, out }; };
const next = (w) => { for (let i = 0; i < 20; i++) w.tick(0.1); };
const give = (p, id) => { const it = p.w.roll(id, 0); p.c.inv.push(it); return it; };
const relics = Object.values(ITEMS).filter((I) => I.slot === 'acc' && I.lvl <= 50 && !I.lines).map((I) => I.id);
test('two sets change places in one go, keys and all', () => {
  const { w, p } = hero(), a = p.c.equip.weapon, b = give(p, a.id); p.recv({ t: 'set', a: 'save', i: 0, n: 'Fire' }); const keys = p.c.hot.slice(); p.recv({ t: 'equip', u: b.u }); p.recv({ t: 'hot', s: ['i:potion_s', ...keys.slice(1)] }); p.recv({ t: 'set', a: 'save', i: 1, n: '  Ice<b>  ' }); const L = setList(p.c.x2); assert.deepEqual(L.map((s) => s.n), ['Fire', 'Iceb']);
  const n = p.c.inv.length; p.recv({ t: 'set', a: 'wear', i: 0 }); assert.equal(p.c.equip.weapon.u, a.u); assert.equal(p.c.hot[0], keys[0]); assert.ok(dressed(L[0], p.c.equip) && !dressed(L[1], p.c.equip)); p.recv({ t: 'set', a: 'wear', i: 1 }); assert.equal(p.c.equip.weapon.u, a.u, 'not twice in a breath'); next(w); p.recv({ t: 'set', a: 'wear', i: 1 }); assert.equal(p.c.equip.weapon.u, b.u); assert.equal(p.c.hot[0], 'i:potion_s'); assert.equal(p.c.inv.length, n, 'nothing lost, nothing made');
});
test('relics find their own finger, whichever way round they were', () => {
  const { w, p } = hero(), a = give(p, relics[0]), b = give(p, relics[1]); p.recv({ t: 'equip', u: a.u, slot: 'acc1' }); p.recv({ t: 'equip', u: b.u, slot: 'acc2' }); p.recv({ t: 'set', a: 'save', i: 0 }); p.recv({ t: 'unequip', slot: 'acc1' }); p.recv({ t: 'unequip', slot: 'acc2' }); p.recv({ t: 'equip', u: b.u, slot: 'acc1' }); const all = () => [...p.c.inv, ...Object.values(p.c.equip)].filter((q) => q.u).map((q) => q.u).sort(), was = all(); p.recv({ t: 'set', a: 'wear', i: 0 }); assert.equal(p.c.equip.acc1.u, a.u); assert.equal(p.c.equip.acc2.u, b.u); assert.deepEqual(all(), was);
  next(w); p.recv({ t: 'unequip', slot: 'acc1' }); p.recv({ t: 'equip', u: a.u, slot: 'acc2' }); p.recv({ t: 'set', a: 'wear', i: 0 }); assert.deepEqual([p.c.equip.acc1.u, p.c.equip.acc2.u], [a.u, b.u]); assert.deepEqual(all(), was);
});
test('a missing piece is said out loud, and the rest still goes on', () => {
  const { w, p, out } = hero(), a = p.c.equip.weapon, r = give(p, relics[0]); p.recv({ t: 'equip', u: r.u, slot: 'acc1' }); p.recv({ t: 'set', a: 'save', i: 2 }); assert.equal(p.c.x2.sets[2].n, 'Set 3'); p.recv({ t: 'unequip', slot: 'acc1' }); p.recv({ t: 'unequip', slot: 'weapon' }); p.recv({ t: 'drop', u: r.u }); p.recv({ t: 'set', a: 'wear', i: 2 }); p.flush(); assert.equal(p.c.equip.weapon.u, a.u); assert.ok(out.some((m) => /no longer have/.test(m.m || ''))); next(w);
});
test('nothing that a set needs goes with the old gear', () => { const { p } = hero(), old = give(p, 'w_sword_1'); assert.ok(outgrown(p.c, p.c.inv).includes(old)); const was = p.c.equip.weapon; p.recv({ t: 'equip', u: old.u }); p.recv({ t: 'set', a: 'save', i: 0 }); p.recv({ t: 'equip', u: was.u }); assert.ok(inSets(p.c.x2)[old.u]); assert.ok(!outgrown(p.c, p.c.inv).includes(old)); p.recv({ t: 'set', a: 'drop', i: 0 }); assert.ok(outgrown(p.c, p.c.inv).includes(old)); });
test('nonsense does nothing', () => { const { p } = hero(); for (const m of [{ a: 'wear', i: 0 }, { a: 'save', i: 9 }, { a: 'save', i: -1 }, { a: 'save', i: 'x' }, { a: 'name', i: 1, n: 'A' }, { a: 'drop', i: 3 }, {}, { a: 'wear', i: null }]) p.recv({ t: 'set', ...m }); assert.ok(setList(p.c.x2).every((s) => s === null)); });
