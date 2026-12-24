import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
test('a new hero can take the night ferry once, or jump off it', () => {
  const w = new World({ dev: true }), p = w.join(newChar({ name: 'Ferry', line: 'shade', sex: 'm', hair: 0, dye: 0 }), () => {}); w.tick(0.1); p.recv({ t: 'quest', a: 'take', id: 'p0' }); assert.ok(!p.c.quests.p0); p.recv({ t: 'scene', a: 'prologue' }); assert.equal(p.z.stage.id, 'p0'); w.tick(0.1); p.recv({ t: 'scene', a: 'quit' }); assert.ok(!p.z.stage && p.z.map === 'haven' && !p.lock); assert.deepEqual([p.c.quests.p0, p.c.done], [undefined, ['p0']]); p.recv({ t: 'scene', a: 'prologue' }); assert.ok(!p.z.stage);
});
