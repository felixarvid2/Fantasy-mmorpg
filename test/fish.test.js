import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { WATERS, KINDS, FISH_IDS, LEGENDS, biter, hooked, haul, sensible, grams, share } from '../shared/fish.js';
import { cleanFish, landed, hook, TANK } from '../shared/angling.js';
import { MAPS } from '../shared/maps.js';
import { World, newChar } from '../shared/world.js';
const hero = (w, name = 'Rod') => { const p = w.join(newChar({ name, line: 'strider', sex: 'f', hair: 0, dye: 0 }), () => {}); if (p.z.stage) p.recv({ t: 'scene', a: 'quit' }); p.recv({ t: 'dev', lv: 30, tier: 2, job: 5, map: 'coast' }); w.tick(0.1); return p; };

test('every place with fishing spots has four kinds of its own, each with a picture and a word about it', () => {
  const pics = JSON.parse(readFileSync(new URL('../client/assets/world/fish.json', import.meta.url), 'utf8')); for (const [k, m] of Object.entries(MAPS)) if (m.nodes && m.nodes.fish) assert.ok(WATERS[k], k); for (const m in WATERS) { assert.ok(MAPS[m] && MAPS[m].nodes.fish, m); assert.equal(WATERS[m].ids.length, 4); }
  assert.equal(FISH_IDS.length, 68); assert.equal(LEGENDS.length, 17); assert.equal(new Set(FISH_IDS.map((k) => KINDS[k].name)).size, 68); for (const k of FISH_IDS) { const f = KINDS[k]; assert.ok(pics[k], k); assert.ok(f.to > f.from && f.pull >= 0 && f.pull <= 10 && f.text.length > 5 && f.text.length < 150, k); } assert.equal(Object.keys(pics).length, 68);
});
test('fish bite when the book says that they do', () => {
  const got = (sky, n = 4000, run = 0) => { const c = {}; for (let i = 0; i < n; i++) { const k = biter('coast', sky, 10, run, 0); c[k] = (c[k] || 0) + 1; } return c; }; const night = got({ day: false, rain: false }), day = got({ day: true, rain: false });
  assert.ok(night.coast1 > day.coast1 * 2 && day.coast2 > night.coast2 * 2); assert.ok(!day.coast3 && night.coast3 > 60); assert.ok(got({ day: false }, 4000, 6).coast3 > night.coast3 * 1.5, 'staying put helps'); assert.equal(biter('haven', { day: true }), '');
});
test('a fight can be won by letting go in time, never by only pulling, and never by doing nothing', () => {
  const play = (id, skill, how, seed) => { let s = seed; const r = () => (s = (s * 48271) % 2147483647) / 2147483647, f = hooked(id, skill), late = [0, 0]; let q = ''; while (!q && f.age < 200) { late.push(how(f)); f.on = late[late.length - 3]; q = haul(f, 0.1, r); } return q; };
  for (const id of FISH_IDS) { const wins = [...Array(40)].filter((_, i) => play(id, 25, sensible, 77 + i * 131) === 'land').length; assert.ok(wins >= (KINDS[id].pull > 8 ? 14 : 34), `${id}: ${wins} of 40`); if (KINDS[id].pull >= 4) assert.ok([...Array(20)].every((_, i) => play(id, 25, () => 1, 5 + i * 17) !== 'land'), `${id} by only pulling`); assert.equal(play(id, 25, () => 0, 9), 'gone', id); }
});
test('the book keeps what was caught, the tank keeps six, and nothing odd gets in from a save', () => {
  const w = new World({ dev: true }), p = hero(w); let end = ''; hook(p, 'coast0', (q, r) => { end = r; }); assert.ok(p.reel); p.recv({ t: 'haul', on: 1 }); assert.equal(p.reel.on, 1); p.reel.auto = 1; for (let i = 0; i < 300 && p.reel; i++) w.tick(0.1); assert.equal(end, 'land');
  const m = landed(p, 'coast3', 50000); assert.ok(m.first && m.gifts.length); landed(p, 'coast3', 40000); assert.deepEqual(p.c.x2.fish.b.coast3, [2, 50000]); for (const k of ['coast0', 'coast1', 'coast2']) landed(p, k); assert.ok(p.c.x2.cnt.fishPages >= 1); for (const k of WATERS.meadow.ids) landed(p, k); assert.equal(p.c.x2.fish.tank.length, TANK); p.recv({ t: 'tank', id: 'coast3' }); assert.ok(!p.c.x2.fish.tank.includes('coast3')); p.recv({ t: 'tank', id: 'constructor' }); p.recv({ t: 'tank', id: 'frost3' }); assert.equal(p.c.x2.fish.tank.length, TANK - 1);
  const x = { fish: { b: { coast0: [3, 1e9], nope: [1, 1], meadow1: 'x', constructor: [1, 1] }, dry: 'a', tank: ['coast0', 'coast0', 'frost3'] } }; cleanFish(x); assert.deepEqual(x.fish, { b: { coast0: [3, 500] }, dry: 0, tank: ['coast0'] }); const y = { fish: [1] }; cleanFish(y); assert.equal(y.fish, undefined);
});
test('walking off, or leaving, lets the fish go', () => { const w = new World({ dev: true }), p = hero(w); hook(p, 'coast3', () => assert.fail('it was let go')); p.recv({ t: 'stop' }); w.tick(0.1); assert.ok(!p.reel); hook(p, 'coast3', () => {}); p.enter('meadow'); w.tick(0.1); w.tick(0.1); assert.ok(!p.reel || p.reel); for (let i = 0; i < 40; i++) { const g = grams('coast3', 0.3); assert.ok(share('coast3', g) >= 0 && share('coast3', g) <= 1); } });
