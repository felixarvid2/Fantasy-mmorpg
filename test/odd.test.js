// Odd Things: three in every area, in places that one can walk to, and each of them counts once.
import test from 'node:test'; import assert from 'node:assert/strict'; import { readFileSync } from 'node:fs';
import { World, newChar } from '../shared/world.js'; import { ODD, ODD_MAPS, ODD_IDS, oddOf, oddSpots } from '../shared/odd.js'; import { MAPS, buildMap, walkable, findPath } from '../shared/maps.js';

test('every odd thing has a picture, a hint, words of its own and a place to be', () => {
  const props = JSON.parse(readFileSync(new URL('../client/assets/world/props.json', import.meta.url), 'utf8')); assert.equal(ODD_IDS.length, 105); assert.equal(new Set(ODD_IDS.map((k) => oddOf(k).name)).size, 105);
  for (const id of ODD_MAPS) { assert.ok(MAPS[id], id); const m = buildMap(id), L = oddSpots(id, m, MAPS[id]); assert.equal(L.length, 3, id); assert.deepEqual(L, oddSpots(id, m, MAPS[id]), 'the same place tomorrow'); for (const [x, y] of L) { assert.ok(walkable(m, x, y)); for (const [a, b] of L) assert.ok((a === x && b === y) || Math.hypot(a - x, b - y) > 4, id); } for (const q of ODD[id]) { assert.ok(props[q[0]], q[0]); assert.ok(q[3].length > 4 && q[3].length < 70, q[3]); assert.ok(q[4].length > 60 && q[4].length < 420, q[2]); } }
  assert.equal(oddOf('nowhere1'), null); assert.equal(oddOf('constructor1'), null);
});
test('looking at one pays once, the third fills the page, and the last fills the book', () => {
  const w = new World({ dev: true }), out = [], c = newChar({ name: 'Looker', line: 'strider', sex: 'f', hair: 0, dye: 0 }), p = w.join(c, (m) => { for (const q of [].concat(m)) out.push(q); }); if (p.z.stage) p.recv({ t: 'scene', a: 'quit' }); p.recv({ t: 'dev', lv: 30, tier: 2, job: 5, map: 'meadow' }); w.tick(0.1);
  const L = [...p.z.ents.values()].filter((e) => e.odd); assert.equal(L.length, 3); const [e] = L; w.warpTo(p, e.x + 4, e.y); for (const q of [...p.z.mobs]) p.z.remove(q); p.recv({ t: 'scene', a: 'use', id: e.id }); assert.ok(!c.x2.odd || !c.x2.odd.length, 'too far away: it walks there first');
  const cr = c.cr; for (let i = 0; i < 3; i++) { w.warpTo(p, L[i].x + 1, L[i].y); p.recv({ t: 'scene', a: 'use', id: L[i].id }); p.recv({ t: 'scene', a: 'use', id: L[i].id }); } p.flush(); const M = out.filter((q) => q.t === 'odd'); assert.equal(M.length, 6); assert.equal(M.filter((q) => q.new).length, 3); assert.equal(M.filter((q) => q.page).length, 1); assert.equal(c.x2.odd.length, 3); assert.equal(c.x2.cnt.odd, 3); assert.equal(c.x2.cnt.oddPages, 1); assert.ok(c.cr > cr && c.cr < cr + 5000);
  c.x2.odd = ODD_IDS.filter((k) => k !== 'coast1'); p.recv({ t: 'dev', map: 'coast' }); w.tick(0.1); const q = [...p.z.ents.values()].find((k) => k.odd === 'coast1'); w.warpTo(p, q.x + 1, q.y); out.length = 0; p.recv({ t: 'scene', a: 'use', id: q.id }); p.flush(); assert.ok(out.find((k) => k.t === 'odd').all); assert.equal(c.x2.cnt.odd, 106);
});
void findPath;
test('every tale that the news speaks of can be found', async () => { const { QUESTS } = await import('../shared/quests.js'), src = readFileSync(new URL('../client/js/news.js', import.meta.url), 'utf8'), L = [...src.matchAll(/\[((?:'\w+', )+'\w+')\]\.map/g)].flatMap((m) => m[1].match(/\w+/g)); assert.ok(L.length > 20); for (const k of L) assert.ok(QUESTS[`t_${k}`], k); });
