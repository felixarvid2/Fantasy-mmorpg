// A mistake in one scene is that scene's problem.
import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { TALES } from '../shared/tales/index.js';
test('a scene that trips goes back to its last quiet moment, then lets go, and nobody else notices', () => {
  const T = TALES.ajar, was = T.run, err = console.error; let said = 0; console.error = () => { said++; };
  try {
    T.run = function* (S) { S.loop((dt, now) => { if (now > (S.boomAt || (S.boomAt = now + 1))) { S.boomAt = 0; throw new Error('oops'); } }); yield S.sec(60); };
    const w = new World(), c = newChar({ name: 'Unlucky', line: 'vanguard', sex: 'f', hair: 0, dye: 0 }); c.level = 10; const p = w.join(c, () => {}), q = w.join(newChar({ name: 'Bystander', line: 'vanguard', sex: 'f', hair: 0, dye: 0 }), () => {}); for (const o of [p, q]) if (o.z.stage) o.recv({ t: 'scene', a: 'quit' }); q.enter('haven', 30, 36); p.enter('meadow', 20, 52); p.c.quests.t_ajar = [0]; p.recv({ t: 'scene', a: 'start', id: 'ajar' }); const S = p.z.stage; assert.ok(S); q.recv({ t: 'move', x: 34, y: 40 }); const x0 = q.x;
    for (let i = 0; i < 40; i++) w.tick(0.1); assert.ok(S.trips >= 1); assert.ok(Math.abs(q.x - x0) > 1, 'the rest of the world went on'); for (let i = 0; i < 400 && p.z.stage; i++) w.tick(0.1); assert.ok(!p.z.stage && !p.lock, 'and it let go in the end'); assert.equal(S.trips, 4); assert.ok(said >= 4); assert.ok(p.c.quests.t_ajar, 'and the quest is still there');
  } finally { T.run = was; console.error = err; }
});
test('whatever fights in a tale can also talk', () => { const w = new World({ dev: true }), p = w.join(newChar({ name: 'Listener', line: 'vanguard', sex: 'f', hair: 0, dye: 0 }), () => {}); p.recv({ t: 'dev', lv: 10 }); if (p.z.stage) p.recv({ t: 'scene', a: 'quit' }); p.c.quests.t_ajar = [0]; p.recv({ t: 'scene', a: 'start', id: 'ajar' }); const S = p.z.stage, m = S.foe('thornling', p.x + 1, p.y); assert.equal(m.say('Hello.'), m); });
