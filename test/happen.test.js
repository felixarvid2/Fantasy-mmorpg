// Runs every open-world happening with a handful of players, some helpful, some not, and checks that each can be won.
import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { HAPPENINGS, HAP_IDS, openHappening, place } from '../shared/happen.js';
import { ASKED } from '../shared/riddles.js';

const mk = (w, n, map) => { const c = newChar({ name: `Folk${'abcdef'[n]}`, line: 'vanguard', sex: 'f', hair: 0, dye: 0 }), p = w.join(c, () => {}); p.recv({ t: 'dev', lv: 45, tier: 3, job: 30 }); p.enter(map, w.zones[map].m.n / 2, w.zones[map].m.n / 2); return p; };
export function runHap(id, folk = 1, max = 400) {
  const map = HAPPENINGS[id].maps ? HAPPENINGS[id].maps[0] : 'dunes', w = new World({ dev: true }), P = Array.from({ length: folk }, (_, i) => mk(w, i, map)), z = w.zones[map], at = place(z); assert.ok(at, `no room for ${id} in ${map}`); w.nextHap = 1e9; w.nextRift = 1e9; for (const m of [...z.mobs]) z.remove(m); z.respawn.length = 0; for (const p of P) w.warpTo(p, at[0], at[1] + 2); const cr = P[0].c.cr, H = openHappening(w, z, id, ...at); let t = 0, was = null, still = 0;
  while (!H.done && t < max) { w.tick(0.1); t += 0.1; for (const p of P) { p.out.length = 0; if (p.dead) p.rise(1); if (p.hp < p.hpMax * 0.5) p.hp = p.hpMax; } const q = H.wait; if (q !== was) { was = q; still = 0; } else still += 0.1; if (q && q.auto && Math.floor(still * 10) % 5 === 4) q.auto(Math.random()); }
  assert.ok(H.done, `${id} never ended`); assert.equal(z.happen, null); assert.equal([...z.ents.values()].filter((e) => e.st1 || e.actor).length, 0, `${id} left its props behind`); for (const p of P) assert.ok(!p.carry, 'hands not empty'); return { won: (P[0].c.x2.hap || {})[id] ? 1 : 0, t: Math.round(t), cr: P[0].c.cr - cr };
}
test('the owl has proper questions', () => { assert.ok(ASKED.length > 20); for (const q of ASKED) assert.equal(new Set(q).size, 4, q[0]); });
for (const id of HAP_IDS) test(`happening: ${HAPPENINGS[id].name}`, () => { let won = 0, r = []; for (let i = 0; i < 8 && won < 2; i++) { const o = runHap(id, 1 + (i % 3)); won += o.won; r.push(o); } if (process.env.SAY) console.log(id, JSON.stringify(r)); assert.ok(won, `${id} was never won: ${JSON.stringify(r)}`); });
test('nobody comes: it packs up', () => { const w = new World({ dev: true }), p = mk(w, 0, 'dunes'), z = w.zones.dunes; const H = openHappening(w, z, 'riddle', 50.5, 50.5); w.warpTo(p, 5.5, 5.5); for (let i = 0; i < 1300 && !H.done; i++) w.tick(0.1); assert.ok(H.done); });
test('they come by themselves', () => { const w = new World({ dev: true }), p = mk(w, 0, 'meadow'); let seen = 0; for (let i = 0; i < 9000 && !seen; i++) { w.tick(0.1); p.out.length = 0; if (p.dead) p.rise(1); if (w.zones.meadow.happen) seen = 1; } assert.ok(seen); });
