// Plays every scripted tale from first line to last, over and over with different choices, until each ending has been seen.
import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { World, newChar } from '../shared/world.js';
import { TALES, TALE_IDS, STORY_IDS, PANE_IDS, ISLE_IDS } from '../shared/tales/index.js';
import { QUESTS } from '../shared/quests.js';
import { MAPS, TERRAIN, LIQUIDS, LIQ0, buildMap, walkable } from '../shared/maps.js';
import { ITEMS } from '../shared/items.js';
import { FOLK_IDS } from '../shared/tales/island.js';

const rng = (a) => () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }, asset = (p) => new URL(`../client/assets/${p}`, import.meta.url);
function player(w, lv, line = 'vanguard', name = 'Tester') { const c = newChar({ name: `${name}${lv}`, line, sex: 'f', hair: 0, dye: 0 }), out = []; const p = w.join(c, (m) => { for (const q of Array.isArray(m) ? m : [m]) out.push(q); }); p.recv({ t: 'dev', lv, tier: lv > 40 ? 3 : lv > 20 ? 2 : 1, job: 30 }); p.out = out; return p; }
export function playOnce(id, seed, crew = 1, job) {
  const w = new World({ dev: true }), R = rng(seed), T = TALES[id], p = player(w, Math.max(3, T.lv), T.line); if (T.vl) { p.anyVillage = true; const at = Array.from({ length: 12 }, (_, i) => [R(), i]).sort((a, b) => a[0] - b[0]); if (id !== 'vl_deed') p.c.x2.vil = { n: 1, h: Object.fromEntries(FOLK_IDS.map((k, i) => [k, at[i][1]])), in: Object.fromEntries(FOLK_IDS.filter((k) => k !== T.vl.folk).map((k) => [k, 1])), d: 0 }; } else if (T.pane) p.anyPane = true; else p.c.quests[T.q] = QUESTS[T.q].goals.map(() => 0); p.c.cr = 1e6; const mates = Array.from({ length: crew - 1 }, (_, i) => { const m = player(w, T.lv, ['strider', 'acolyte', 'arcanist'][i], ['Anna', 'Bibi', 'Marek'][i]); m.enter(p.z.map, p.x + 1, p.y); p.recv({ t: 'party', a: 'invite', n: m.c.name }); m.recv({ t: 'party', a: 'accept' }); return m; }); w.jobPick = job; p.recv({ t: 'scene', a: 'start', id }); const S = p.z.stage; assert.equal(S.z.players.size, T.alone ? 1 : crew, 'who came along'); assert.ok(S, `${id} did not open`); let t = 0, still = 0, dull = 0, was = null, end = null, fails = 0;
  while (t < 2400) {
    w.tick(0.1); t += 0.1; for (const m of [p, ...mates]) if (!m.dead && m.hp < m.hpMax * 0.5) m.hp = m.hpMax; if (S.closed) throw new Error(`${id} closed itself`); const e = p.out.find((m) => m.t === 'sc' && m.a === 'end'); if (e) { end = e; break; } fails = S.fails; if (fails > 12) throw new Error(`${id} keeps failing: ${JSON.stringify(p.out.filter((m) => m.a === 'fade').slice(-1))}`); p.out.length > 4000 && p.out.splice(0, 2000);
    const q = S.wait; if (q !== was) { was = q; still = 0; } else still += 0.1; if (q && q.kind === 'use' && q.list && q.list[0] !== '*' && still > 0.35) dull = q.list.some((e) => S.z.ents.has(e.id) && e.use) ? 0 : dull + 0.1; else dull = 0; if (dull > 25) throw new Error(`${id}: nothing here can be clicked on: ${JSON.stringify(S.goalMsg)}`); /* the test answers by itself, a player cannot */ if (q && !S.over && still > 0.35 && q.auto && Math.floor(still * 10) % 5 === 0) q.auto(R()); if (still > 200) throw new Error(`${id} is stuck: ${JSON.stringify(S.goalMsg)} cp ${S.cp} ${String(q && q.done).slice(0, 200)}`);
  }
  assert.ok(end, `${id} never ended (cp ${S.cp}, goal ${JSON.stringify(S.goalMsg)})`); assert.ok(T.vl ? p.c.x2.vil && (!T.vl.folk || p.c.x2.vil.in[T.vl.folk]) : T.pane ? p.c.x2.cnt.panes >= 1 || id === 'pane13' : p.c.done.includes(T.q) || p.c.quests[T.q][0] === 1, 'quest was not paid'); assert.ok(p.c.x2.tale[id][end.e]); p.recv({ t: 'scene', a: 'done' }); w.tick(0.1); w.tick(0.1); assert.ok(!p.z.stage && !p.lock, 'did not come home'); return { end: end.e, t, fails };
}
test('tales are well formed', () => {
  assert.ok(TALE_IDS.length >= 1); for (const id of [...TALE_IDS, ...STORY_IDS, ...Object.keys(TALES).filter((k) => TALES[k].job)]) { const T = TALES[id], q = QUESTS[T.q]; assert.ok((T.strict || (q && q.text)) && T.ends.length >= (T.story || T.job ? 1 : 2), id); for (const a of [T.after || []].flat()) assert.ok(QUESTS[a], `${id} after`); assert.ok(MAPS[T.map], id); const m = buildMap(T.map); if (T.spot) assert.ok(walkable(buildMap(T.spot[0]), T.spot[1], T.spot[2]), `${id} spot`); assert.ok(walkable(m, ...T.at) || (T.clear || []).length, `${id} start`); for (const E of T.ends) for (const [i] of E[3] || []) assert.ok(ITEMS[i], `${id} ${i}`); for (const [i] of T.items || []) assert.ok(ITEMS[i], `${id} ${i}`); }
  const src = [...TALE_IDS, ...STORY_IDS, ...PANE_IDS, ...ISLE_IDS, 'pane13'].map((id) => (TALES[id].src || TALES[id].run).toString()).join('\n'); for (const m of src.matchAll(/(?:S\.npc|\bwho)\('(\w+)'/g)) assert.ok(existsSync(asset(`npcs/${m[1]}.png`)), m[1]);
  const hats = JSON.parse(readFileSync(asset('heroes/hats.json'), 'utf8')).frames, props = JSON.parse(readFileSync(asset('world/props.json'), 'utf8')), ramps = Object.keys(new Function(`return ${readFileSync(new URL('../client/js/vfx.js', import.meta.url), 'utf8').match(/const RAMP = (\{.*?\})/)[1]}`)()); // props and colours that exist
  for (const m of src.matchAll(/glow: '(\w+)'/g)) assert.ok(['cyan', 'gold', 'green', 'red', 'violet'].includes(m[1]), `glow ${m[1]}`);
  const snd = readFileSync(new URL('../client/js/audio.js', import.meta.url), 'utf8'); for (const m of src.matchAll(/S\.sfx\('(\w+)'/g)) assert.ok(new RegExp(`\\b${m[1]}: `).test(snd), `sound ${m[1]}`);
  for (const m of src.matchAll(/wx: '(\w+)'/g)) assert.ok(['rain', 'sand', 'blizzard', 'ash', 'starfall', 'fog'].includes(m[1]), `weather ${m[1]}`);
  for (const m of src.matchAll(/[SC]\.prop\('(\w+)'/g)) assert.ok(props[m[1]] || (m[1].startsWith('hat_') && hats[`${m[1].slice(4)}1`]) || (/^boat_(1[0-5]|\d)$/.test(m[1])), `prop ${m[1]}`); for (const m of src.matchAll(/[SC]\.fx\([^;]*?c: '(\w+)'/g)) assert.ok(ramps.includes(m[1]), `colour ${m[1]}`);
});
test('what is left behind when a tale is over', async () => {
  const { GUESTS, GOSSIP } = await import('../shared/tales/after.js'), npcs = Object.values(MAPS).flatMap((m) => m.npcs).map((n) => n.id), ends = (t) => TALES[t].ends.map((e) => e[0]);
  for (const [t, es, map, x, y, s, , , o] of GUESTS) { if (o && o.b) assert.ok(existsSync(asset(`monsters/${o.b}.png`)), o.b); for (const e of es) assert.ok(ends(t).includes(e), `${t} ${e}`); const m = buildMap(map); assert.ok(walkable(m, x, y), `${t} at ${map} ${x},${y}`); assert.ok(!m.npcs.some((n) => Math.hypot(n.x + 0.5 - x, n.y + 0.5 - y) < 1), `${t} stands on somebody`); if (s) assert.ok(existsSync(asset(`npcs/${s}.png`)), s); }
  for (const id in GOSSIP) { assert.ok(npcs.includes(id), id); for (const [t, e] of GOSSIP[id]) assert.ok(ends(t).includes(e), `${id}: ${t} ${e}`); }
});
for (const n of [2, 3, 4]) test(`a tale for ${n}`, () => { const r = playOnce('hands', 40 + n, n); assert.ok(r.end); });
const { PLAY_IDS, JOBS } = await import('../shared/tales/jobs.js'), jobs = Object.keys(JOBS);
PLAY_IDS.forEach((k, i) => { if (process.env.TALE && !process.env.TALE.split(',').includes(k)) return; test(`odd job: ${k}`, () => { for (let j = 0; j < 3; j++) { const r = playOnce(jobs[(i * 2 + j * 7) % jobs.length], 31 + j * 977, 1, k); if (process.env.SAY) console.log(k, Math.round(r.t), 's, fails', r.fails); } }); });
const only = process.env.TALE, part = +(process.env.PART || 0), parts = +(process.env.PARTS || 1);
[...TALE_IDS, ...STORY_IDS, ...PANE_IDS, ...ISLE_IDS, 'pane13'].forEach((id, i) => { if (only ? !only.split(',').includes(id) : i % parts !== part) return; test(`tale: ${TALES[id].name}`, () => { const seen = {}, want = TALES[id].ends.length; let n = 0, tot = 0; for (; n < 200 && Object.keys(seen).length < want; n++) { const r = playOnce(id, 7 + n * 977); seen[r.end] = (seen[r.end] || 0) + 1; tot += r.t; } if (TALES[id].story) for (let i = 1; i < 4; i++) playOnce(id, 7 + i * 977); if (process.env.SAY) console.log(id, JSON.stringify(seen), 'runs', n, 'mean s', Math.round(tot / n)); assert.equal(Object.keys(seen).length, want, `endings reached: ${Object.keys(seen)}`); }); });
test('the ground of every place has been painted', () => {
  const bad = []; for (const k in MAPS) for (const t of new Set(buildMap(k).g)) if (!(t < LIQ0 ? TERRAIN[t] : LIQUIDS[t - LIQ0])) bad.push(`${k} ${t}`); assert.deepEqual(bad, []);
});
test('the tide keeps to what was agreed', async () => {
  const src = readFileSync(new URL('../client/js/tide.js', import.meta.url), 'utf8'), body = src.split('\n').filter((l) => /^export const (tideAt|agreed)|const iso/.test(l)).join('\n').replaceAll('export ', ''), { tideAt, agreed } = new Function(`${body}; return { tideAt, agreed };`)();
  assert.equal(tideAt(0.5), 1); assert.equal(tideAt(0), 1); assert.equal(tideAt(0.25), 0); assert.equal(tideAt(0.75), 0); let turns = 0; for (let i = 0; i < 1440; i++) if (tideAt(i / 1440) > 0 !== tideAt((i + 1) / 1440) > 0) turns++; assert.equal(turns, 4, 'in twice, out twice');
  assert.ok(agreed('ebb', { esea: { tide: 1 } }) && !agreed('ebb', { esea: { card: 1 } }) && !agreed('coast', { esea: { tide: 1 } }) && !agreed('ebb'));
});
