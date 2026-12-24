// The island that is not on the map: who may live where, what it costs, and that nobody can be had for nothing.
import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { World, newChar } from '../shared/world.js';
import { MAPS, buildMap, walkable, findPath } from '../shared/maps.js';
import { ITEMS } from '../shared/items.js';
import { TALES, ISLE_IDS, TALE_IDS } from '../shared/tales/index.js';
import { FOLK, FOLK_IDS, PLOTS, NAMES, RINGS, GIFTS, hearts, settled, islandMap, crowd, cleanVillage, priceOf, waiting, built } from '../shared/village.js';
import { SQUARE, yard } from '../shared/tales/island.js';

const has = (p) => existsSync(new URL(`../client/assets/${p}`, import.meta.url)), props = JSON.parse(readFileSync(new URL('../client/assets/world/props.json', import.meta.url), 'utf8'));
function hero(w, lv = 20, name = 'Islander') { const c = newChar({ name, line: 'vanguard', sex: 'f', hair: 0, dye: 0 }), p = w.join(c, () => {}); p.recv({ t: 'dev', lv, tier: 1, job: 10 }); p.c.cr = 1e6; return p; }
const own = (p, n = 0) => { p.c.x2.vil = { ...crowd(n), d: 0 }; }, vil = (p, m) => p.recv({ t: 'vil', ...m }), spin = (w, n = 12) => { for (let i = 0; i < n; i++) w.tick(0.1); };
const play = (w, p) => { for (let t = 0, seen = 0; t < 9000 && p.z.stage && !seen; t++) { w.tick(0.1); p.hp = p.hpMax; const S = p.z.stage; if (S && S.wait && S.wait.auto && t % 5 === 0 && !S.over) S.wait.auto(Math.random()); if (S && S.over) { p.recv({ t: 'scene', a: 'done' }); seen = 1; } } spin(w, 3); };

test('twelve of them, and twelve pieces of ground', () => {
  assert.equal(FOLK_IDS.length, 12); assert.equal(PLOTS.length, 12); assert.equal(new Set(NAMES).size, NAMES.length); let lv = 0; for (const id of FOLK_IDS) { const F = FOLK[id]; assert.ok(F.lv >= lv, id); lv = F.lv; assert.ok(props[F.house] || props.props?.[F.house], F.house); assert.ok(F.s ? has(`npcs/${F.s}.png`) : has(`monsters/${F.b}.png`), id); assert.ok(PLOTS.some((q) => q[2].includes(F.place)), id); assert.ok(!F.near.includes(F.not), id); assert.ok(TALES[`vl_${id}`], id); for (const l of [10, 25, 45, 80]) for (const h of [1, 2, 3]) { const [i, n] = GIFTS[id](l, h); assert.ok(ITEMS[i] && n > 0 && n < 9, `${id} ${i}`); } }
  RINGS.forEach((L, i) => L.forEach((j) => assert.ok(RINGS[j].includes(i), `${i} ${j}`))); assert.ok(ISLE_IDS.every((k) => !TALE_IDS.includes(k))); assert.ok(ISLE_IDS.length >= 20);
});
test('one can walk to every door, however the houses stand', () => {
  for (let r = 0; r < 6; r++) { const at = Array.from({ length: 12 }, (_, i) => [Math.random(), i]).sort((a, b) => a[0] - b[0]), v = { n: r, h: Object.fromEntries(FOLK_IDS.map((k, i) => [k, at[i][1]])), in: Object.fromEntries(FOLK_IDS.map((k) => [k, 1])) }, m = islandMap(buildMap('village'), v); assert.equal(m.def.name, NAMES[r]); assert.equal(new Set(m.npcs.map((n) => n.id)).size, m.npcs.length); for (let i = 0; i < 12; i++) { const [x, y] = yard(i); assert.ok(walkable(m, x, y), `yard ${i}`); const P = findPath(m, SQUARE[0] + 18, SQUARE[1] + 0.5, x, y, 9000); assert.ok(P && P.length && Math.hypot(P[P.length - 1][0] - x, P[P.length - 1][1] - y) < 1.5, `way to ${i}`); } }
});
test('what makes somebody like it', () => {
  const sq = PLOTS.findIndex((q) => q[2].includes('square')), no = PLOTS.findIndex((q) => !q[2].includes('square')); assert.equal(hearts({ h: { baker: sq }, in: {} }, 'baker').n, 2); assert.equal(hearts({ h: { baker: no }, in: {} }, 'baker').n, 1); const next = RINGS[sq][0]; assert.equal(hearts({ h: { baker: sq, dollop: next }, in: {} }, 'baker').n, 3); assert.equal(hearts({ h: { baker: sq, thrum: next }, in: {} }, 'baker').n, 1); assert.equal(hearts({ h: {} }, 'baker').n, 0);
});
test('from nothing to a baker', () => {
  const w = new World({ dev: true }), p = hero(w, 8); vil(p, { a: 'go' }); spin(w, 2); assert.ok(!p.z.vil, 'there is no island yet'); const penny = MAPS.haven.npcs.find((n) => n.role === 'registrar'); w.warpTo(p, penny.x + 1.5, penny.y + 1.5); p.recv({ t: 'scene', a: 'start', id: 'vl_deed' }); assert.ok(!p.z.stage, 'too young'); p.recv({ t: 'dev', lv: 12 }); w.warpTo(p, penny.x + 1.5, penny.y + 1.5); p.recv({ t: 'scene', a: 'start', id: 'vl_deed' }); assert.ok(p.z.stage); play(w, p); assert.ok(p.c.x2.vil, 'it has a name'); assert.equal(p.z.vil, p, 'and that is where one is'); assert.equal(p.count('timber'), 3);
  p.lastHit = -99; const cr = p.c.cr; vil(p, { a: 'build', id: 'brisk', p: 3 }); assert.deepEqual(p.c.x2.vil.h, {}, 'she has not written yet'); vil(p, { a: 'build', id: 'baker', p: 99 }); vil(p, { a: 'build', id: '__proto__', p: 1 }); assert.deepEqual(p.c.x2.vil.h, {}); const q = priceOf(p.c.x2.vil, 'baker'); vil(p, { a: 'build', id: 'baker', p: 1 }); assert.equal(p.c.x2.vil.h.baker, 1); assert.equal(p.count('timber'), 3 - q.wood); assert.equal(p.c.cr, cr - q.cr); assert.ok(p.z.stage, 'and he is moving in'); assert.deepEqual(settled(p.c.x2.vil), []); play(w, p); assert.deepEqual(settled(p.c.x2.vil), ['baker']); assert.equal(p.z.vil, p); assert.equal(p.c.x2.cnt.folk, 1);
  const xp = p.c.xp, l = p.c.level; p.recv({ t: 'scene', a: 'start', id: 'vl_baker' }); assert.ok(p.z.stage, 'one may live it again'); play(w, p); assert.equal(p.c.xp, xp, 'but not be paid for it'); assert.equal(p.c.level, l);
});
test('nobody pays twice, and nobody builds on somebody', () => {
  const w = new World({ dev: true }), p = hero(w, 40); own(p); p.give({ id: 'timber', n: 50 }); vil(p, { a: 'go' }); spin(w); assert.equal(p.z.vil, p); p.c.x2.vil = { n: 0, h: { baker: 0 }, in: { baker: 1 }, d: 0 }; const n = p.count('timber'); vil(p, { a: 'build', id: 'baker', p: 2 }); vil(p, { a: 'build', id: 'corm', p: 0 }); assert.equal(p.count('timber'), n); assert.deepEqual(p.c.x2.vil.h, { baker: 0 }); vil(p, { a: 'move', id: 'baker', p: 5 }); assert.equal(p.c.x2.vil.h.baker, 5); assert.equal(p.count('timber'), n - 2); vil(p, { a: 'move', id: 'corm', p: 6 }); assert.equal(p.c.x2.vil.h.corm, undefined); p.c.x2.vil.h.corm = 2; vil(p, { a: 'move', id: 'baker', p: 2 }); assert.deepEqual(p.c.x2.vil.h, { baker: 2, corm: 5 }, 'they change places'); vil(p, { a: 'name', n: 4 }); assert.equal(p.c.x2.vil.n, 4); vil(p, { a: 'name', n: 400 }); assert.equal(p.c.x2.vil.n, 4); vil(p, { a: 'leave' }); spin(w, 2); assert.ok(!p.z.vil);
});
test('the long table is full once a day', () => {
  const w = new World({ dev: true }), p = hero(w, 60); own(p, 12); vil(p, { a: 'go' }); spin(w); const e = [...p.z.ents.values()].find((q) => q.s === 'vi_parcel'); assert.ok(e, 'there is something there'); const n = p.c.inv.length; e.on(p); e.on(p); assert.ok(p.c.inv.length > n); assert.equal(p.c.x2.cnt.morning, 1); assert.ok(![...p.z.ents.values()].some((q) => q.s === 'vi_parcel')); vil(p, { a: 'leave' }); vil(p, { a: 'go' }); spin(w); assert.ok(![...p.z.ents.values()].some((q) => q.s === 'vi_parcel'), 'and not twice');
});
test('the plays wait for those who are in them', () => {
  const c = { level: 80, x2: { vil: { ...crowd(1) }, tale: {} } }; assert.deepEqual(waiting(c), ['vl_baker']); c.x2.tale.vl_baker = { sleep: 1 }; assert.deepEqual(waiting(c), []); c.x2.vil = crowd(12); const L = waiting(c); for (const k of ['vn_six', 'vn_dark', 'vc_map', 'vc_water', 'vl_fair']) assert.ok(L.includes(k), k); assert.equal(built(c.x2.vil).length, 12);
});
test('a save can say anything', () => {
  for (const v of [5, [], 'x', { n: 1e9, h: { baker: 0, corm: 0, twins: 99, nock: -1, thrum: 1.5, x: 3, __proto__: { koll: 4 } }, in: { corm: 1, baker: 1, koll: 1 }, d: 'z' }, { h: null, in: 7 }]) { const x = { vil: v }; cleanVillage(x); if (x.vil) { assert.ok(NAMES[x.vil.n]); assert.ok(Object.entries(x.vil.h).every(([k, i]) => FOLK[k] && PLOTS[i])); assert.equal(new Set(Object.values(x.vil.h)).size, Object.keys(x.vil.h).length); assert.ok(Object.keys(x.vil.in).every((k) => x.vil.h[k] != null)); assert.ok(Number.isInteger(x.vil.d)); } }
});
test('what they say because of what you did', async () => {
  const src = readFileSync(new URL('../client/js/village.js', import.meta.url), 'utf8'), told = new Function(`return ${src.match(/export const TOLD = (\{[\s\S]*?\n\});/)[1]}`)(), says = new Function(`return ${src.match(/export const SAYS = (\{[\s\S]*?\n\});/)[1]}`)(); for (const k of FOLK_IDS) { assert.ok(says[k] && says[k][0].length >= 3, k); assert.ok(told[k].length >= 3, k); for (const [t, e] of told[k]) assert.ok(TALES[t] && TALES[t].ends.some((q) => q[0] === e), `${k}: ${t} ${e}`); }
});
