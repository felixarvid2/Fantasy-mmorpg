import test from 'node:test';
import { TALES } from '../shared/tales/index.js';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { RELICS, RELIC_QUESTS, growth } from '../shared/relics.js';
import { ITEMS } from '../shared/items.js';
import { QUESTS } from '../shared/quests.js';
import { LINES, LINE_IDS } from '../shared/classes.js';
import { MOBS } from '../shared/monsters.js';

const hero = (w, line, o = {}) => { const p = w.join(Object.assign(newChar({ name: 'Relic' + line, line, sex: 'f', hair: 0, dye: 0 }), { level: 60, tier: 3, x: 31, y: 31 }, o), () => {}); return p; };
const run = (w, s) => { for (let i = 0; i < s * 10; i++) w.tick(0.1); };

test('every class line has a two-part trial that ends with its own weapon', () => {
  for (const l of LINE_IDS) {
    const [id, R] = Object.entries(RELICS).find(([, r]) => r.line === l), I = ITEMS[id]; assert.equal(I.wtype, LINES[l].weapon); assert.deepEqual(I.lines, [l]); assert.equal(RELIC_QUESTS[`rt_${l}2`].items[0][0], id); assert.ok(R.says && QUESTS[`rt_${l}1`]);
    for (const q of [1, 2]) for (const g of RELIC_QUESTS[`rt_${l}${q}`].goals) assert.ok(g.scene ? TALES[g.scene] : g.kill ? MOBS[g.kill] : ITEMS[g.item], JSON.stringify(g));
    const a = growth(I, 46), b = growth(I, 70); for (const k in a) assert.ok(b[k] >= a[k] && Number.isFinite(b[k]), k); assert.ok(b.atk > a.atk);
  }
});
test('relics answer in battle, stay with their owner, and only their own line may take the trial', () => {
  for (const l of LINE_IDS) {
    const w = new World(), id = Object.keys(RELICS).find((k) => RELICS[k].line === l), p = hero(w, l, { map: 'meadow' }), seen = new Set(); p.send = (m) => { if (m.t === 'fx' && m.k.startsWith('rw_')) seen.add(m.k); }; for (const m of [...p.z.mobs]) p.z.remove(m);
    p.give({ id, u: 'relic1', r: 0, c: [] }); p.recv({ t: 'equip', u: 'relic1' }); assert.equal(p.c.equip.weapon.id, id); const m = p.z.spawnMob('glimmop', p.x + 1, p.y, { once: true }); m.hpMax = m.hp = 1e9; p.hpMax = 1e9; p.hp = 1e8; run(w, 0.3);
    for (let i = 0; i < 400 && !seen.size; i++) { if (ITEMS[id].proc.on === 'hurt') w.strike(m, p, { sure: true }); else w.strike(p, m, { sure: true }); w.tick(0.1); } assert.equal(seen.size, 1, l); assert.ok(m.hp < 1e9 && Number.isFinite(m.hp) && Number.isFinite(p.hp));
    p.enter('haven', 38, 26); p.recv({ t: 'unequip', slot: 'weapon' }); p.recv({ t: 'sell', u: 'relic1' }); assert.ok(p.gear('relic1'), 'not for sale');
    const other = Object.keys(LINES).find((k) => k !== l); p.nearNpc = () => true; p.recv({ t: 'quest', a: 'take', id: `rt_${other}1` }); assert.ok(!p.c.quests[`rt_${other}1`]); p.recv({ t: 'quest', a: 'take', id: `rt_${l}1` }); assert.ok(p.c.quests[`rt_${l}1`]);
  }
});

test('a weapon shows how well it is refined, and what it does', async () => {
  const { gleam, nature } = await import('../shared/gleam.js'), { readFileSync } = await import('node:fs'), { ITEMS } = await import('../shared/items.js'), g = (id, r) => gleam({ weapon: { id, r } });
  assert.equal(gleam({}), ''); assert.equal(g('w_sword_3', 3), ''); assert.equal(g('w_sword_3', 4), 'steel1'); assert.equal(g('w_sword_3', 10), 'steel3'); assert.equal(g('w_sword_toaster', 0), 'fire1'); assert.equal(g('w_sword_icicle', 10), 'frost4');
  const src = readFileSync(new URL('../client/js/arms.js', import.meta.url), 'utf8'), kinds = new Set(); for (const [id, I] of Object.entries(ITEMS)) if (I.slot === 'weapon') { const k = nature(id); kinds.add(k); assert.ok(src.includes(` ${k}: [`), k); } assert.ok(kinds.size >= 8, [...kinds].join());
  const { a, anims } = JSON.parse(readFileSync(new URL('../client/assets/heroes/arms.json', import.meta.url))), { LINE_IDS, formsOf } = await import('../shared/classes.js'), n = Object.values(anims).reduce((s, k) => s + k, 0) * 8 * 5; assert.ok(LINE_IDS.length && formsOf); assert.equal(Object.keys(a).length, 95); for (const k in a) assert.equal(atob(a[k][1]).length, n * (a[k][0] ? 2 : 1), k);
});
