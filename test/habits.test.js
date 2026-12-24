import test from 'node:test'; import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js'; import { HABITS, OWNERS, habitsOf } from '../shared/habits.js'; import { MOBS } from '../shared/monsters.js';
function field(lv = 60) { const w = new World({ dev: true }), c = newChar({ name: 'Habit', line: 'vanguard', sex: 'f', hair: 0, dye: 0 }), p = w.join(c, () => {}); p.recv({ t: 'scene', a: 'quit' }); p.recv({ t: 'dev', lv, tier: 4, map: 'meadow' }); for (const m of [...p.z.mobs]) p.z.remove(m, 0); p.z.respawn.length = 0; return { w, c, p, z: p.z }; }
const run = (w, sec, f) => { for (let i = 0; i < sec * 20; i++) { w.tick(0.05); if (f && f(i) === false) return; } };
const heard = (p) => { const l = p.out.filter((m) => m.t === 'hab').map((m) => m.n || m.k || 'stopped'); p.out.length = 0; return l; };

test('every ordinary monster past the first meadow has habits, and all of them are real', () => {
  for (const k of OWNERS) assert.ok(MOBS[k], k); const lone = Object.values(MOBS).filter((m) => !m.boss && !m.hid && !m.still && m.level >= 4 && !habitsOf(m.id).length).map((m) => m.id); assert.deepEqual(lone, []);
  for (const k of OWNERS) for (const h of habitsOf(k)) assert.ok(HABITS[h] && HABITS[h].says && HABITS[h].name, `${k} ${h}`); for (const M of Object.values(MOBS)) if (M.boss) assert.equal(habitsOf(M.id).length, 0);
});
test('each kind does what it is known for, and nothing is left standing wrong', () => {
  const { w, p, z } = field(), seen = new Set();
  for (const id of OWNERS) { for (const m of [...z.mobs]) z.remove(m, 0); z.respawn.length = 0; const ms = [0, 1, 2].map(() => z.spawnMob(id, ...z.freeSpot(p.x, p.y, 3), { tgt: p })); for (const m of ms) m.nextHab = w.now + 0.3 + Math.random() * 2; run(w, 16, (i) => { p.hp = p.hpMax = 1e6; p.dead = false; if (i % 80 === 79) for (const m of ms) if (!m.dead) w.hurt(p, m, m.hpMax * 0.3); for (const m of ms) assert.ok(Number.isFinite(m.x + m.y + m.hp), id); }); for (const m of ms) if (m.dead) assert.ok(!z.mobs.has(m), id); for (const n of heard(p)) seen.add(n); }
  for (const n of ['Pounce', 'Belly Flop', 'Stomp', 'Charge', 'Taking Aim', 'Volley', 'Lob', 'Grasp', 'Deep Breath', 'Howl', 'Mending', 'fury', 'guard', 'fall']) assert.ok(seen.has(n), `${n} was never seen in ${[...seen]}`);
});
test('stepping out of the mark is always safe, standing in it is not', () => {
  for (const [k, mob] of [['pounce', 'rustwolf'], ['stomp', 'mossgolem'], ['bolt', 'sentinel'], ['lob', 'bogtoad'], ['breath', 'frostdrake']]) for (const step of [false, true]) {
    const { w, p, z } = field(), m = z.spawnMob(mob, p.x + 2, p.y, { tgt: p }); m.habs = [k]; m.nextHab = w.now + 0.05; m.nextAtk = w.now + 99; p.hpMax = p.hp = 1e6; w.tick(0.1); assert.ok(m.wind, k); p.out.length = 0; if (step) { const [x, y] = [[0, 5], [0, -5], [-5, 0], [-4, 4]].map(([a, b]) => [p.x + a, p.y + b]).find(([x, y]) => Math.hypot(x - m.x, y - m.y) > 4) || [p.x, p.y + 6]; p.x = x; p.y = y; } run(w, 1.4); const hit = p.out.some((q) => q.t === 'dmg' && q.b === p.id && q.k === 'slam'); assert.equal(hit, !step, `${k} ${step}`);
  }
});
test('a stun puts an end to it, a shell keeps blows out, and a slime comes apart only once', () => {
  let { w, p, z } = field(); let m = z.spawnMob('mossgolem', p.x + 1.5, p.y, { tgt: p }); m.habs = ['stomp']; m.nextHab = w.now + 0.05; m.nextAtk = w.now + 99; w.tick(0.1); assert.ok(m.wind); w.afflict(m, 'stun', 3, p); p.out.length = 0; run(w, 1.3); assert.ok(heard(p).includes('stopped')); assert.ok(!m.wind);
  z.remove(m, 0); m = z.spawnMob('pebblecrab', p.x + 1.5, p.y, { tgt: p }); m.habs = ['shell']; m.def = 0; m.flee = 0; const avg = () => { let s = 0; for (let i = 0; i < 40; i++) { m.hp = m.hpMax = 1e7; s += w.strike(p, m, { sure: true }); } return s; }; const open = avg(); m.shelled = 0; m.guard = w.now + 3; assert.ok(avg() < open * 0.4);
  z.remove(m, 0); m = z.spawnMob('inkmop', p.x + 1.5, p.y, { tgt: p }); w.hurt(p, m, m.hp + 1); const kids = [...z.mobs]; assert.equal(kids.length, 2); assert.ok(kids.every((k) => k.half && k.hpMax < m.hpMax * 0.3)); for (const k of kids) w.hurt(p, k, k.hp + 1); assert.equal(z.mobs.size, 0);
});
test('scenes keep their own order: nobody in them splits, explodes or gets up again', () => { const { w, p, z } = field(); z.stage = { tick() {}, closed: false }; const m = z.spawnMob('inkmop', p.x + 1, p.y, { tgt: p }); assert.equal(m.habs.length, 0); w.hurt(p, m, m.hp + 1); assert.equal(z.mobs.size, 0); z.stage = null; });
