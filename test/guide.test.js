import test from 'node:test'; import assert from 'node:assert/strict'; import { MAPS } from '../shared/maps.js'; import { QUESTS } from '../shared/quests.js'; import { route, whereTo } from '../shared/way.js';
test('the arrow finds every gate, and never invents one', () => {
  assert.deepEqual(route('haven', 'haven'), []); const r = route('haven', 'dream'); assert.ok(r.length > 5); let at = 'haven'; for (const g of r) { assert.ok(MAPS[at].portals.includes(g)); at = g.to; } assert.equal(at, 'dream');
  for (const k in MAPS) if (MAPS[k].lv && MAPS[k].portals && MAPS[k].portals.length && !MAPS[k].inst) assert.ok(route('haven', k), k); assert.equal(route('haven', 'nowhere'), null);
});
test('every quest knows where to send you', () => { const lost = []; for (const id in QUESTS) for (const st of ['avail', 'active', 'ready']) { const w = whereTo(id, st, [], 'haven'); if (!w || !MAPS[w.to] || !w.n || (w.x != null && !(w.x >= 0 && w.y >= 0))) lost.push(`${id} ${st}`); } assert.deepEqual(lost, []); });
