// The Forty: somebody who has understood the rule wins every one of these hunts. Somebody who only stands there hitting does not get nearly as far.
import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { TALES, HUNT_IDS } from '../shared/tales/index.js';
import { TWISTS, dayHunt, huntDay } from '../shared/tales/huntkit.js';
import { QUESTS } from '../shared/quests.js';

const rng = (a) => () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
export function fight(id, seed, wise = true, most = 420, mood = 0, pal = false) {
  const old = Math.random; Math.random = rng(seed);
  try {
    const w = new World({ dev: true }), T = TALES[id], c = newChar({ name: 'Hunter', line: 'vanguard', sex: 'f', hair: 0, dye: 0 }), out = [], p = w.join(c, (m) => out.push(...[m].flat())); p.recv({ t: 'dev', lv: Math.max(3, T.lv), tier: T.lv > 40 ? 3 : T.lv > 20 ? 2 : 1, job: 30 }); p.out = out;
    p.c.quests[T.q] = QUESTS[T.q].goals.map(() => 0); if (mood) c.x2.tale = { ...c.x2.tale, [id]: { [T.ends[0][0]]: 1 } }; let f = null; if (pal) { f = w.join(newChar({ name: 'Friend', line: 'acolyte', sex: 'm', hair: 0, dye: 0 }), () => {}); f.recv({ t: 'dev', lv: Math.max(3, T.lv) }); f.x = p.x + 1; f.y = p.y; p.party = f.party = { lead: p, m: [p, f] }; } p.recv({ t: 'scene', a: 'start', id, n: mood }); const S = p.z.stage; let t = 0, began = 0, hits = 0, hurt = 0, hp = p.hp, go = 0, end = null, left = 1, still = 0, was = null, open = 0, stop = 0;
    while (t < most + 200) {
      w.tick(0.1); t += 0.1; if (p.hp < hp) hurt += (hp - p.hp) / p.hpMax; if (!p.dead && p.hp < p.hpMax * 0.5) p.hp = p.hpMax; hp = p.hp; end = out.find((m) => m.t === 'sc' && m.a === 'end'); if (end || S.closed) break; if (out.length > 3000) out.splice(0, 2000);
      const E = S.hunt, q = S.wait; if (!E || !E.rule) { if (q !== was) { was = q; still = 0; } else still += 0.1; if (q && !S.over && still > 0.35 && q.auto && Math.floor(still * 10) % 5 === 0) q.auto(Math.random()); continue; }
      if (!began) began = t; stop = t; if (f && !f.dead) { f.hp = f.hpMax; if (f.tgt !== E.B && Math.floor(t * 10) % 10 === 0) f.recv({ t: 'atk', id: E.B.id }); } left = E.left; if (E.rule.lit ? E.rule.lit() : E.open) open += 0.1; if (t - began > most) break; if (p.dead || S.z.hold) continue; const a = wise ? E.rule.bot() : { at: [E.x, E.y], hit: 1 }, foe = a.foe || E.B, gap = a.gap || 1;
      if (a.use && a.use.use && Math.hypot(a.use.x - p.x, a.use.y - p.y) < 2.4) { a.use.on(a.use); continue; }
      if (a.hit && t - hits > 0.5 && Math.hypot(foe.x - p.x, foe.y - p.y) < 2.4) { hits = t; w.hurt(p, foe, foe.hpMax * 0.045); }
      const to = a.way || a.at; if (to && t > go) { go = t + 0.2; const x = E.C.X + to[0], y = E.C.Y + to[1], d = Math.hypot(x - p.x, y - p.y); if (d > (a.hit || a.gap ? gap : 0.25)) p.recv({ t: 'move', x, y }); else w.halt(p); } else if (a.still) w.halt(p);
    }
    return { pal: f && !!(f.c.x2.tale || {})[id], day: c.x2.hud, days: (c.x2.cnt || {}).dayhunts || 0, book: c.x2.hu, crossed: c.x2.cnt.crossed || 0, mood: S.z.m && S.opt, won: !!end, left, time: stop - began, hurt, open: open / Math.max(1, stop - began), fails: S.fails, paid: c.done.includes(T.q) || (c.quests[T.q] || [])[0] === 1 };
  } finally { Math.random = old; }
}
if (process.env.TABLE) for (const id of process.env.TABLE === '1' ? HUNT_IDS : process.env.TABLE.split(',')) { const r = [1, 2, 3].map((s) => fight(id, s * 71)), d = fight(id, 5, false, 90), f = (v) => v.toFixed(1); console.log(id.padEnd(11), r.map((q) => `${q.won ? 'won ' : `LOST ${q.left.toFixed(2)}`} ${q.time.toFixed(0)}s hurt ${f(q.hurt)} f${q.fails}`).join(' | '), '|| dumb', d.won ? 'WON' : d.left.toFixed(2), `${d.time.toFixed(0)}s hurt ${f(d.hurt)}`); }
else { test('there are forty of them', () => { assert.equal(HUNT_IDS.length, 40); assert.equal(new Set(HUNT_IDS.map((k) => TALES[k].hunt)).size, 40, 'no monster is hunted twice'); });
  for (const id of [...HUNT_IDS, 'hu_bill']) test(`hunt: ${TALES[id].name}`, () => { for (const s of [71, 142]) { const r = fight(id, s); assert.ok(r.won && r.paid, `${id} was not won: ${JSON.stringify(r)}`); assert.ok(r.time > 20, `${id} is over at once: ${r.time}`); } });   test('the hunting book: the best time, the bad mood, and strange saves', () => {
    for (const id of ['hu_goose', 'hu_breath', 'hu_road']) { const r = fight(id, 71, true, 420, 1); assert.ok(r.won, `${id} can be beaten in a bad mood`); assert.equal(r.book[id][1], 1); assert.ok(r.book[id][0] > 15); assert.equal(r.crossed, 1); }
    const r = fight('hu_goose', 71); assert.equal(r.book.hu_goose[1], 0); assert.equal(r.crossed, 0);
    const w = new World({ dev: true }), c = newChar({ name: 'Odd', line: 'vanguard', sex: 'f', hair: 0, dye: 0 }); c.x2 = { ...c.x2, hu: { hu_goose: ['x', 1], hu_road: [12.4, 7], constructor: [1, 1], nonsense: [3, 1], hu_last: [-2, 0] } }; const p = w.join(c, () => {}); assert.deepEqual(p.c.x2.hu, { hu_road: [12, 1] });
  });
  for (const [i, tw] of Object.keys(TWISTS).entries()) test(`the hunt of the day: ${TWISTS[tw][0]}`, () => {
    const now = Date.now; let d = huntDay(); for (const id of ['hu_goose', 'hu_mole', 'hu_foot', 'hu_eel', 'hu_crow'].slice(i % 2, i % 2 + 3)) { const only = { [id]: {} }; while (dayHunt(only, d).twist !== tw) d++; Date.now = () => d * 864e5 + 5000; try { const r = fight(id, 71, true, 420, 2); assert.ok(r.won, `${id} ${tw}`); assert.equal(r.day, d); assert.equal(r.days, 1); assert.ok(!r.book || !r.book[id], 'an odd day does not count as a best time'); } finally { Date.now = now; } }
  });
  test('a friend who only hits does not spoil it, and has met it too', () => { for (const id of ['hu_crow', 'hu_magnet', 'hu_bill']) { const r = fight(id, 71, true, 200, 0, true); assert.ok(r.won && r.pal, `${id}: ${JSON.stringify(r)}`); } });
  test('the dinner comes when all forty have been beaten, and is not one of them', () => { const q = QUESTS.t_hu_bill; assert.equal(q.after, 't_hu_last'); assert.deepEqual(q.need, ['hunts', 40]); assert.ok(!HUNT_IDS.includes('hu_bill')); });
  test('the hunt of the day is one that has been beaten, and not always the same', () => { assert.equal(dayHunt({}), null); assert.equal(dayHunt(null), null); const all = Object.fromEntries(HUNT_IDS.map((k) => [k, {}])), seen = new Set(), tw = new Set(); for (let d = 20000; d < 20200; d++) { const D = dayHunt(all, d); seen.add(D.id); tw.add(D.twist); } assert.ok(seen.size > 34, `${seen.size}`); assert.equal(tw.size, 5); });
}
