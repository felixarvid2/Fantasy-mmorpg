import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { PAGES, PER_CARD, albumMods } from '../shared/album.js';
import { MOBS } from '../shared/monsters.js';

test('every ordinary monster has one place in the album', () => { const all = PAGES.flatMap((p) => p.mobs); assert.equal(new Set(all).size, all.length); for (const [k, m] of Object.entries(MOBS)) if (!m.hid) assert.ok(all.includes(k), k); });
test('pressing cards uses them up, counts once, and a full page pays for ever', () => {
  const w = new World(), sent = [], p = w.join(Object.assign(newChar({ name: 'Album', line: 'shade', sex: 'f', hair: 0, dye: 0 }), { level: 30 }), () => {}), P = PAGES[0], hp = p.hpMax; p.send = (m) => sent.push(m); const say = (o) => { w.now += 50; p.recv({ t: 'album', ...o }); };
  say({ i: P.mobs[0] }); assert.deepEqual(p.c.x2.alb, {}); say({ i: '__proto__' }); say({ i: 'constructor' }); assert.deepEqual(Object.keys(p.c.x2.alb), []);
  for (const k of P.mobs) p.give({ id: `card_${k}`, n: 2 }); say({ i: P.mobs[0] }); assert.equal(p.count(`card_${P.mobs[0]}`), 1); assert.equal(p.hpMax > hp, true); say({ i: P.mobs[0] }); assert.equal(p.count(`card_${P.mobs[0]}`), 1);
  say({ all: 1 }); assert.equal(Object.keys(p.c.x2.alb).length, P.mobs.length); assert.ok(sent.some((m) => m.t === 'page' && m.m === P.map)); assert.deepEqual(albumMods(p.c.x2.alb), [{ hp: PER_CARD.hp * P.mobs.length, sp: PER_CARD.sp * P.mobs.length }, P.mods]);
});
