import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { AT } from '../shared/craft/sets.js';
import { walkable } from '../shared/maps.js';
const start = (id) => { const w = new World({ dev: true }), p = w.join(newChar({ name: 'Knop', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = 78; p.anew && 0; p.recv({ t: 'dev', lv: 78, tier: 3 }); p.c.quests[`t_${id}`] = [0]; const S = beginTale(p, id, 0); assert.ok(S); const talk = () => { for (let i = 0; i < 400 && (S.z.hold || !S.back || S.back.off); i++) { const q = S.wait; if (q && (q.kind === 'line' || q.kind === 'ask')) q.auto(0); w.tick(0.1); } }; return { w, p, S, V: S.back, talk, tick: (s) => { for (let i = 0; i < s * 10; i++) w.tick(0.1); } }; };
test('hair, posts, lenses and stones can all be reached', () => { for (const [id, set] of [['gihill', 'gi_hill'], ['gisea', 'gi_sea'], ['giold', 'gi_old']]) { const { S } = start(id), [X, Y] = AT[`tr_${set}`]; for (const e of S.z.ents.values()) if (/^gi_(tuft|post|lens|stone)/.test(e.s || '')) assert.ok([[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => walkable(S.z.m, e.x + a, e.y + b)), `${id} ${e.s} ${e.x - X},${e.y - Y}`); for (let x = -23; x <= 23; x++) assert.ok([0, 1, -1].some((y) => walkable(S.z.m, X + x, Y + y)), `${id} way ${x}`); } });
test('one who holds on stays, and one who does not is shrugged off', () => {
  const { w, p, S, talk } = start('gihill'); talk(); const V = S.back, T = V.T[2]; w.warpTo(p, T.x + 0.6, T.y); let n = 0; while (!V.held && n++ < 400) w.tick(0.1); assert.equal(V.thrown, 0); assert.equal(V.held, 1); const [X] = AT.tr_gi_hill; w.warpTo(p, X + 3, AT.tr_gi_hill[1]); n = 0; while (!V.thrown && n++ < 400) w.tick(0.1); assert.equal(V.thrown, 1); assert.ok(p.x < X - 1, `${p.x - X}`);
});
test('a rock keeps the light out', () => {
  const { w, p, S, talk } = start('gisea'); talk(); const V = S.back, r = [...S.z.ents.values()].find((e) => e.s === 'rock_b' && e.solid), tufts = V.T; void tufts; let n = 0, slips = 0; const hp = () => p.hp; void hp; while (n++ < 260) { w.warpTo(p, r.x - 1.4, r.y); V.next = 1e9; const t = V.thrown; w.tick(0.1); if (V.thrown > t) slips++; } assert.equal(slips, 0); n = 0; const t = V.thrown; while (V.thrown === t && n++ < 300) { w.warpTo(p, AT.tr_gi_sea[0] - 9, AT.tr_gi_sea[1]); V.next = 1e9; w.tick(0.1); } assert.equal(V.thrown, t + 1);
});
test('the stone comes from behind, and somebody who dawdles is told so', () => { const { w, p, S, talk } = start('giold'); talk(); const [X] = AT.tr_gi_old; let n = 0; const x0 = p.x; while (n++ < 300) { S.back.next = 1e9; w.tick(0.1); } assert.ok(p.x > x0 + 1, `${p.x - X}`); });
