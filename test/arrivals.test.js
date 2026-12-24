import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync } from 'node:fs';
import { ARRIVALS } from '../shared/arrivals.js';
import { MAPS, WARP_COST } from '../shared/maps.js';
import { World, newChar } from '../shared/world.js';
test('every area introduces itself', () => {
  for (const id in WARP_COST) if (!['haven', 'crucible', 'keep'].includes(id)) assert.ok(ARRIVALS[id], id);
  for (const id in ARRIVALS) for (const [x, y, s, n, m] of ARRIVALS[id]) { assert.ok(MAPS[id] && x > 3 && y > 3 && x < MAPS[id].size - 3 && y < MAPS[id].size - 3 && n && m, id); assert.ok(existsSync(new URL(`../client/assets/npcs/${s}.png`, import.meta.url)), s); }
});
test('only the first time, and nobody bites meanwhile', () => {
  const w = new World({ dev: true }), out = [], p = w.join(newChar({ name: 'Walker', line: 'strider', sex: 'f', hair: 0, dye: 0 }), (m) => out.push(...(Array.isArray(m) ? m : [m]))); const go = () => { for (let i = 0; i < 5; i++) w.tick(0.1); p.flush(); }; p.enter('meadow', 20, 41); go(); assert.equal(out.filter((m) => m && m.t === 'map').at(-1).nw, 1); assert.ok(p.grace > w.now + 15); p.enter('haven', 30, 36); go(); p.enter('meadow', 20, 41); go(); assert.ok(!out.filter((m) => m && m.t === 'map').at(-1).nw);
});
