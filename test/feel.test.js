import { test } from 'node:test'; import assert from 'node:assert/strict'; import { World, newChar } from '../shared/world.js'; import { SKILLS } from '../shared/skills.js'; import { QUESTS } from '../shared/quests.js'; import { needBase, needJob } from '../shared/formulas.js'; import { EVOLVE_BASE, BASE_CAP } from '../shared/classes.js';
const run = (w, t, f) => { for (let s = 0; s < t; s += 0.05) { w.tick(0.05); if (f && f()) return true; } return !f; };
function mage() { const w = new World({ dev: true }), out = [], c = newChar({ name: 'Caster', line: 'arcanist', sex: 'f', hair: 0, dye: 0 }), p = w.join(c, (q) => { for (const e of Array.isArray(q) ? q : [q]) out.push(e); }); if (p.z.stage) p.recv({ t: 'scene', a: 'quit' }); p.recv({ t: 'dev', lv: 30, tier: 2, br: 0, job: 10, map: 'meadow', x: 30, y: 62 }); w.tick(0.05); for (const q of [...p.z.mobs]) p.z.remove(q); const m = p.z.spawnMob('glimmop', p.x + 3, p.y, { lvl: 40, once: true }); m.hp = m.hpMax = 1e7; m.speed = 0; c.skills.firebolt = 5; p.recompute(); p.sp = p.D.spMax; return { w, p, c, m, out }; }
test('a spell that is on its way is not started over by pressing the key again', () => {
  const { w, p, m, out } = mage(); p.recv({ t: 'skill', k: 'firebolt', id: m.id }); w.tick(0.05); assert.ok(p.castNow); const at = p.castNow.t; let n = 0;
  assert.ok(run(w, 6, () => { if (p.castNow && p.castNow.t === at && n++ < 40) p.recv({ t: 'skill', k: 'firebolt', id: m.id }); assert.ok(!p.castNow || p.castNow.t === at || m.hp < m.hpMax); return m.hp < m.hpMax; }), 'the first bolt lands'); assert.ok(w.now <= at + 1.5); p.flush && p.flush(); assert.ok(out.filter((q) => q.t === 'cast' && q.i === p.id).length <= 2);
});
test('a key pressed a little early is remembered, one pressed far too early is not', () => {
  const { w, p, m } = mage(); const now = w.now; p.cds.firebolt = now + 0.4; p.recv({ t: 'skill', k: 'firebolt', id: m.id }); assert.ok(p.next && !p.castNow); assert.ok(run(w, 0.7, () => p.castNow), 'it goes off by itself'); run(w, 4); p.castNow = null; p.next = null;
  p.cds.firebolt = w.now + 5; p.recv({ t: 'skill', k: 'firebolt', id: m.id }); assert.ok(!p.next); p.cds.firebolt = w.now + 0.4; p.recv({ t: 'skill', k: 'firebolt', id: m.id }); assert.ok(p.next); p.recv({ t: 'move', x: p.x + 1, y: p.y }); assert.ok(!p.next, 'walking away is a change of mind');
});
test('no quest carries a hero past the places in between', () => {
  for (const [id, q] of Object.entries(QUESTS)) if (q.lv >= 6 && q.lv < BASE_CAP) assert.ok(q.xp <= needBase(q.lv) * 1.41, `${id} is worth ${(q.xp / needBase(q.lv)).toFixed(1)} levels`);
  for (let t = 2; t < 5; t++) { let j = 0, b = 0; for (let i = 1; i < 20; i++) j += needJob(t, i); for (let l = EVOLVE_BASE[t - 1]; l < EVOLVE_BASE[t]; l++) b += needBase(l) * 0.85; assert.ok(j < b * 1.08, `form ${t}: the job is learnt when the level is there`); }
});
test('every road has something to hit with by itself', () => { for (const k of ['sunspear', 'smite', 'drawbridge']) assert.ok(SKILLS[k].mult[0] > 1.5); });
import { compare, outfit, outgrown, spend, leans, suits, measure } from '../shared/fit.js'; import { ITEMS, SHOPS } from '../shared/items.js'; import { ALL_LINES, LINES } from '../shared/classes.js'; import { STATS, statCost, statPointsAt } from '../shared/formulas.js';
const made = (line, br = 0, level = 60) => { const c = newChar({ name: 'Fitter', line, sex: 'f', hair: 0, dye: 0 }); Object.assign(c, { level, tier: level > 54 ? 4 : level > 39 ? 3 : level > 19 ? 2 : 1, br, pts: 0 }); for (let l = 2; l <= level; l++) c.pts += statPointsAt(l); return c; };
test('the points go where the class is said to want them, and it is the stat that hits hardest', () => {
  for (const line of ALL_LINES) for (const br of line === 'novice' ? [0] : [0, 1]) {
    const c = made(line, br), had = c.pts, plan = spend(c); let cost = 0; for (const k in plan) for (let v = c.stats[k]; v < c.stats[k] + plan[k]; v++) cost += statCost(v); assert.ok(cost <= had && had - cost < 12, `${line} ${had - cost} left`);
    const [a] = leans(c), up = (k) => measure({ ...c, stats: { ...c.stats, [k]: c.stats[k] + 30 } }).hit, best = STATS.slice().sort((x, y) => up(y) - up(x))[0]; assert.equal(a, best, `${line} ${br}: ${suits(line, br)}`);
  }
});
test('better gear is found in the bag, worse gear is not, and one word puts it on', () => {
  const w = new World({ dev: true }), c = made('vanguard'), p = w.join(c, () => {}); if (p.z.stage) p.recv({ t: 'scene', a: 'quit' }); p.recv({ t: 'dev', map: 'haven' }); c.equip = { weapon: { id: 'w_sword_3', u: 'a', r: 0, c: [] } }; c.inv = [{ id: 'w_sword_5', u: 'b', r: 0, c: [] }, { id: 'w_sword_2', u: 'c', r: 0, c: [] }, { id: 'a_plate_4', u: 'd', r: 0, c: [] }, { id: 'w_staff_5', u: 'e', r: 0, c: [] }, { id: 'w_sword_1', u: 'f', r: 4, c: [] }]; p.recompute();
  assert.ok(compare(c, c.inv[0]).hit > 0); assert.ok(compare(c, c.inv[1]).hit < 0); const o = outfit(c, c.inv); assert.deepEqual(new Set(o.map((q) => q[0])), new Set(['b', 'd'])); for (const [u, slot] of o) p.recv({ t: 'equip', u, slot }); assert.equal(c.equip.weapon.u, 'b'); assert.equal(outfit(c, c.inv).length, 0);
  const old = outgrown(c, c.inv).map((i) => i.u).sort(); assert.deepEqual(old, ['a', 'c', 'e'], 'the refined one stays'); const n = w.zones.haven.m.npcs.find((q) => q.shop && SHOPS[q.shop]); [p.x, p.y] = [n.x + 0.5, n.y + 1]; const cr = c.cr; p.recv({ t: 'sell', old: 1 }); assert.ok(c.cr > cr); assert.deepEqual(c.inv.filter((i) => i.u).map((i) => i.u), ['f']);
});
test('one word spends every point, and never more than there are', () => { const w = new World({ dev: true }), c = made('gunner', 0, 30), p = w.join(c, () => {}), s = { ...c.stats }; let n = c.pts; p.recv({ t: 'stat', auto: 1 }); for (const k of STATS) for (let v = s[k]; v < c.stats[k]; v++) n -= statCost(v); assert.equal(c.pts, n); assert.ok(n >= 0 && n < 9); assert.ok(ITEMS.w_gun_1 && LINES.gunner); });
test('a portal takes those who walk to it, and nobody who is after a monster', () => {
  const w = new World({ dev: true }), p = w.join(newChar({ name: 'Traveller', line: 'vanguard', sex: 'f' }), () => {}); p.recv({ t: 'dev', lv: 40, tier: 2, job: 20, map: 'meadow' }); w.arrivals = false; const g = p.z.m.portals.find((q) => q.to === 'orchard'), run = (s) => { for (let i = 0; i < s * 10; i++) { w.tick(0.1); p.hp = p.hpMax; p.flush(); } }; for (const m of [...p.z.mobs]) p.z.remove(m);
  w.warpTo(p, ...p.z.freeSpot(g.x + 0.5, g.y + 4, 0.6)); run(4); const m = p.z.spawnMob('rustwolf', g.x + 0.5, g.y + 0.5, {}); m.hp = m.hpMax = 1e7; m.M = { ...m.M, atk: 0, speed: 0.001 }; m.speed = 0.001; p.recv({ t: 'atk', id: m.id }); run(5); assert.equal(p.z.map, 'meadow', 'stays, and fights'); assert.ok(Math.hypot(p.x - m.x, p.y - m.y) < 2.5); assert.ok(m.hp < 1e7);
  p.z.remove(m); run(1); p.recv({ t: 'move', x: g.x + 0.5, y: g.y + 4 }); run(3); p.recv({ t: 'move', x: g.x + 0.5, y: g.y + 0.5 }); run(4); assert.equal(p.z.map, 'orchard', 'and now the portal');
});
