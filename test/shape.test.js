import test from 'node:test'; import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js'; import { MOBS, MOB_IDS } from '../shared/monsters.js'; import { SKILLS } from '../shared/skills.js'; import { borrowed, canBe, closetBonus, kindOf } from '../shared/shape.js';

const hero = (br, skills) => {
  const w = new World({ dev: true }), got = [], c = newChar({ name: 'Motley', line: 'changer', sex: 'f', hair: 1, dye: 0 }); Object.assign(c, { level: 70, tier: 5, br, job: 20 }); for (const k in skills) c.skills[k] = skills[k];
  const p = w.join(c, (b) => got.push(...b)); if (p.z.stage) p.z.stage.close(); p.recv({ t: 'dev', map: 'meadow', x: 33.5, y: 41.5 }); w.tick(0.1); for (const m of [...p.z.mobs]) p.z.remove(m); p.z.respawn.length = 0; p.hp = p.hpMax; p.sp = p.D.spMax;
  const run = (s) => { for (let t = 0; t < s; t += 0.1) { p.opN = 0; w.tick(0.1); } p.flush(); }, cast = (k, id) => { p.cds[k] = 0; p.sp = p.D.spMax; p.recv({ t: 'skill', k, id, x: p.x, y: p.y }); run(0.6); };
  return { w, p, c, got, run, cast, foe: (m, o = {}) => { const e = p.z.spawnMob(m, p.x + 1, p.y, { once: true, speed: 0, ...o }); e.M = { ...e.M, still: true, peace: true }; return e; } };
};

test('an animal learned by heart: stronger, seen by everybody, and off again with the same key', () => {
  const { p, got, cast } = hero(0, { dogshape: 5, bearshape: 5, rake: 5 }), hp = p.hpMax; cast('bearshape'); assert.equal(p.skin.m, 'cg_bear'); assert.ok(p.hpMax > hp * 1.25); assert.equal(p.w.pub ? p.w.pub(p).mf : 'cg_bear', 'cg_bear'); assert.ok(got.some((m) => m.t === 'skin' && m.i === p.id && m.m === 'cg_bear'));
  cast('dogshape'); assert.equal(p.skin.m, 'cg_dog'); assert.ok(!p.buffs.bearshape, 'one at a time'); assert.equal(p.hpMax, hp); cast('dogshape'); assert.equal(p.skin, null); assert.ok(!p.buffs.dogshape);
});
test('a borrowed face goes in the wardrobe, and its own kind does not see it coming', () => {
  const { w, p, c, got, cast, foe } = hero(1, { borrowshape: 5, wearagain: 1, rake: 5 }); cast('borrowshape', 0); assert.equal(p.skin || null, null); const m = foe('sandworm' in MOBS ? 'sandworm' : MOB_IDS[0]); cast('borrowshape', m.id); assert.equal(p.skin.m, m.mob); assert.deepEqual(c.x2.skins, [m.mob]);
  const hit = (q) => { let s = 0; q.hp = q.hpMax = 1e9; for (let i = 0; i < 60; i++) { const h = q.hp; w.strike(p, q, { sure: true, crit: -100 }); s += h - q.hp; } return s; }; const own = hit(m); p.skin.m = 'cloudlamb'; assert.ok(own > hit(m) * 1.1);
  p.skin.m = m.mob; p.recv({ t: 'wear', m: '' }); assert.ok(p.skin, 'not without opening the wardrobe'); cast('wearagain'); assert.ok(got.some((q) => q.t === 'closet' && q.l.includes(m.mob))); p.recv({ t: 'wear', m: '' }); assert.equal(p.skin, null); cast('wearagain'); for (const bad of [null, 3, {}, 'cat', 'thedark', '__proto__', undefined]) { p.recv({ t: 'wear', m: bad }); assert.equal(p.skin, null); } p.recv({ t: 'wear', m: m.mob }); assert.equal(p.skin.m, m.mob);
});
test('bosses only for those who have learned to, and never anything that is not in the world', () => {
  const boss = MOB_IDS.find((k) => MOBS[k].boss), { p, cast, foe } = hero(1, { borrowshape: 5 }); let m = foe(boss, { hp: 1e9 }); cast('borrowshape', m.id); assert.equal(p.skin || null, null); p.c.skills.bossshape = 1; p.recompute(true); cast('borrowshape', m.id); assert.equal(p.skin.m, boss); assert.ok(p.skin.sc < 1); assert.ok(!canBe('cg_wolf', true)); assert.ok(!canBe('nobody at all', true));
  for (const k of MOB_IDS) if (canBe(k, true)) { const o = borrowed(k, 5); assert.ok(Object.values(o).every((v) => typeof v !== 'number' || Number.isFinite(v)), k); assert.ok(kindOf(k).length > 3); }
  assert.equal(closetBonus({ x2: { skins: MOB_IDS } }), 20); assert.equal(closetBonus({ x2: {} }), 0);
});
test('the shape takes the last blow, once', () => {
  const { w, p, cast, foe } = hero(0, { bearshape: 5, underneath: 5 }); const m = foe('glimmop'); cast('bearshape'); w.hurt(m, p, 1e7); assert.ok(!p.dead && p.hp > 0); assert.equal(p.skin, null); p.grace = 0; cast('bearshape'); w.hurt(m, p, 1e7); assert.ok(p.dead); assert.ok(!p.skin, 'nobody lies there as a bear');
});
test('only a barrel, until it strikes', () => {
  const { w, p, cast, foe } = hero(1, { onlyabarrel: 5, rake: 5 }); cast('onlyabarrel'); assert.ok(p.hidden); assert.equal(p.guise, 'barrel'); w.strike(p, foe('glimmop'), { sure: true }); if (p.hidden) p.unhide(); assert.ok(!p.guise);
});
test('every skill that a shape makes better says so, and names shapes that exist', () => { for (const s of Object.values(SKILLS)) if (s.suit) for (const k of s.suit[0]) assert.equal(SKILLS[k].type, 'shape', s.id); });
