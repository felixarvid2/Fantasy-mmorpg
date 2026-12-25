// The weapons that talk: everybody has one, everything that they wish for can be had, and nothing that is sent can break them
import test from 'node:test'; import assert from 'node:assert/strict'; import { readFileSync } from 'node:fs';
import { World, newChar } from '../shared/world.js'; import { TALKERS, TALK_AT, WANTS, cleanTalk, holds, learned, need, talk, talkBoons } from '../shared/talker.js'; import { ITEMS } from '../shared/items.js'; import { gearMods } from '../shared/relics.js'; import { ALL_LINES } from '../shared/classes.js'; import { MAPS } from '../shared/maps.js'; import { TALES } from '../shared/tales/index.js'; import { tell } from '../shared/procs.js'; import { UNIQUES } from '../shared/uniques.js'; import { sky, weatherAt } from '../shared/sky.js';
const json = (f) => JSON.parse(readFileSync(new URL(`../client/assets/${f}`, import.meta.url), 'utf8')), L = Object.keys(TALKERS);
const join = (w, line = 'vanguard', name = 'Felix') => { const out = [], p = w.join(newChar({ name, line, sex: 'f', hair: 0, dye: 0 }), (m) => { for (const q of [].concat(m)) out.push(q); }); if (p.z.stage) p.recv({ t: 'scene', a: 'quit' }); p.recv({ t: 'dev', lv: 60, tier: 2 }); p.out = out; return p; };
const run = (w, s) => { for (let i = 0; i < s * 10; i++) { for (const p of w.players.values()) p.hp = p.hpMax; w.tick(0.1); } }, to = (p, map, x = MAPS[map].size / 2, y = x) => { p.enter(map, x, y); p.x = x; p.y = y; p.path = null; }, desk = (p) => to(p, 'haven', 45.5, 32.5);
const arm = (w, p) => { p.c.x2.tale.tk_open = { mine: 1 }; run(w, 1.2); const it = p.c.inv.find((i) => i.id === `tk_${p.c.line}`); assert.ok(it, 'it came'); p.recv({ t: 'equip', u: it.u }); assert.ok(holds(p.c)); return p.c.x2.tk; }, fill = (p) => { const T = p.c.x2.tk, B = TALKERS[T.l].steps[T.pick.length]; T.p = [0, 1].map((i) => { const b = B[i]; if (b[2] === 'count') { p.c.x2.cnt[b[3]] = (p.c.x2.cnt[b[3]] || 0) + need(b); return 0; } if (['maps', 'delve', 'face'].includes(b[2])) return Array.from({ length: need(b) }, (_, k) => `x${k}`); if (b[2] === 'have') p.c.x2.pets = Array.from({ length: need(b) }, () => ({ k: 'pip' })); return need(b); }); };

test('one for every calling, with a face, a picture, a tale and enough to say', () => {
  assert.deepEqual([...L].sort(), [...ALL_LINES].sort()); const faces = json('faces/index.json'), icons = json('world/icons.json').i, names = new Set();
  for (const l of L) {
    const W = TALKERS[l], I = ITEMS[`tk_${l}`]; assert.ok(faces[`tk_${l}`], l); assert.ok(icons[`talk:${l}`], l); assert.ok(I && I.bound && I.unique && I.lines[0] === l, l); assert.ok(TALES[`tk_${l}`] && TALES[`tk_${l}`].line === l, l); assert.equal(W.steps.length, 4);
    for (const s of W.steps) { assert.equal(s.length, 4); for (const b of s.slice(0, 2)) { assert.ok(need(b) > 0, `${l} ${b[0]}`); assert.ok(['hold', 'count', 'maps', 'delve', 'face', 'give', 'have'].includes(b[2]), b[2]); if (b[2] === 'hold') assert.ok(WANTS[b[3]], b[3]); if (b[2] === 'give') assert.ok(ITEMS[b[3]], b[3]); } for (const o of s.slice(2)) names.add(o[0]); }
    for (const o of [...W.steps.flatMap((s) => s.slice(2)), W.sign]) { const t = tell(o[2]); assert.ok(t.length > 10 && !/undefined|NaN|null|\[object/.test(t), `${o[0]}: ${t}`); for (const [, n] of t.matchAll(/(\d+(?:\.\d+)?)%/g)) assert.ok(+n >= 1, `${o[0]}: ${t}`); }
    for (const [k, v] of Object.entries(W.says)) { assert.ok(v.length, `${l} ${k}`); for (const s of v) assert.ok(s.length > 1 && s.length < 150, `${l} ${k}: ${s}`); } assert.ok(W.says.idle.length >= 6);
  }
  assert.equal(names.size, L.length * 8, 'no two teach the same');
});
test('every counter that a wish looks at is one that the game keeps', () => {
  const src = ['world', 'systems', 'stage', 'over', 'quests'].map((f) => { try { return readFileSync(new URL(`../shared/${f}.js`, import.meta.url), 'utf8'); } catch { return ''; } }).join('') + readFileSync(new URL('../shared/hatter.js', import.meta.url), 'utf8'); const no = [];
  for (const l of L) for (const s of TALKERS[l].steps) for (const b of s.slice(0, 2)) if (b[2] === 'count' && !src.includes(`count(p, '${b[3]}'`) && !src.includes(`count(this, '${b[3]}'`) && !src.includes(`count(o, '${b[3]}'`) && !src.includes(`'${b[3]}'`)) no.push(`${l} ${b[0]}: ${b[3]}`); assert.deepEqual(no, []);
});
test('the three moods that are their own can be had', () => {
  const w = new World({ dev: true }), p = join(w); for (let n = 1; n < 4000; n++) { const c = n * 180 + 60, q = weatherAt('mire', c); if (q && q.k === 'rain' && q.p === 1) { w.now = c; break; } } to(p, 'mire'); assert.ok(WANTS.rain(p, w)); p.hatStill = w.now - 9; assert.ok(WANTS.attention(p, w)); p.setSit(true); assert.ok(!WANTS.attention(p, w), 'standing'); for (let c = w.now; ; c += 10) if (sky(c).t > 0.24 && sky(c).t < 0.3) { w.now = c; break; } to(p, 'salt'); assert.ok(WANTS.pinklight(p, w));
});
test('found, listened to, chosen, exchanged and sent back', () => {
  const w = new World({ dev: true }), p = join(w), T = arm(w, p); assert.equal(T.pick.length, 0); assert.equal(talkBoons(p.c).length, 0); p.recv({ t: 'tk', a: 'pick', i: 0 }); assert.equal(T.pick.length, 0, 'not for nothing');
  for (let n = 0; n < 4; n++) { fill(p); assert.ok(learned(p), `${n}`); p.recv({ t: 'tk', a: 'pick', i: n % 2 }); assert.equal(T.pick.length, n + 1); assert.equal(talkBoons(p.c).length, n + 1); } assert.equal(p.c.x2.cnt.talk, 4); assert.equal(learned(p), false); p.c.x2.tale.tk_vanguard = { shut: 1 }; assert.equal(talkBoons(p.c).length, 5);
  p.c.cr = 1e6; to(p, 'meadow'); p.recv({ t: 'tk', a: 'other', s: 0 }); assert.equal(T.pick[0], 0, 'only at the counter'); desk(p); p.recv({ t: 'tk', a: 'other', s: 0 }); assert.equal(T.pick[0], 1); assert.equal(p.c.cr, 1e6 - 400 - 60 * 60 * 3);
  p.recv({ t: 'tk', a: 'again' }); assert.equal([...p.c.inv, ...Object.values(p.c.equip)].filter((i) => i && i.id === 'tk_vanguard').length, 1, 'never two'); delete p.c.equip.weapon; p.recv({ t: 'tk', a: 'again' }); assert.equal(p.c.inv.filter((i) => i.id === 'tk_vanguard').length, 1);
  p.c.line = 'shade'; run(w, 1.3); assert.equal(T.l, 'shade'); assert.ok(p.c.inv.some((i) => i.id === 'tk_shade') && !p.c.inv.some((i) => i.id === 'tk_vanguard')); assert.equal(T.pick.length, 4, 'what one has learned');
});
test('too young for a lesson, and a full bag', () => {
  const w = new World({ dev: true }), p = join(w, 'arcanist'); p.c.level = 20; const T = arm(w, p); fill(p); p.recv({ t: 'tk', a: 'pick', i: 1 }); assert.equal(T.pick.length, 1); fill(p); assert.ok(!learned(p), `level ${TALK_AT[1]}`); p.recv({ t: 'tk', a: 'pick', i: 1 }); assert.equal(T.pick.length, 1);
  const q = join(w, 'tinker', 'Other'); let n = 0; while (q.give({ id: 'w_staff_1', u: `z${n}`, r: 0, c: [] }) && n < 400) n++; q.c.x2.tale.tk_open = { loan: 1 }; run(w, 3); assert.equal(q.c.x2.tk, undefined); q.c.inv.pop(); run(w, 1.3); assert.ok(q.c.x2.tk, 'it waits');
});
test('it talks when something happens, not too often, and holds its tongue when asked to', () => {
  const w = new World({ dev: true }), p = join(w, 'gunner'); arm(w, p); p.tkAt = -99; p.out.length = 0; assert.ok(talk(p, 'boss')); assert.ok(!talk(p, 'boss'), 'a breath'); assert.equal(p.out.filter((m) => m.t === 'tks').length, 1); w.now += 60; p.recv({ t: 'tk', a: 'hush', q: 1 }); assert.ok(!talk(p, 'idle')); assert.ok(talk(p, 'down')); w.now += 60; p.recv({ t: 'tk', a: 'hush', q: 2 }); assert.ok(!talk(p, 'down')); p.recv({ t: 'tk', a: 'hush', q: 0 });
  p.out.length = 0; to(p, 'meadow'); p.grace = w.now + 9999; run(w, 600); const n = p.out.filter((m) => m.t === 'tks').length; assert.ok(n >= 1 && n <= 12, `${n} times in ten minutes`);
});
test('nonsense does nothing, and a broken save is mended', () => {
  const w = new World({ dev: true }), p = join(w, 'summoner'); arm(w, p); const bad = [undefined, null, -1, 0, 1, 4, 1e9, NaN, 'x', '__proto__', {}, [], [1], true]; for (const a of ['state', 'say', 'hush', 'give', 'pick', 'other', 'again', '__proto__', null]) for (const v of bad) p.recv({ t: 'tk', a, i: v, q: v, s: v }); run(w, 0.5); assert.equal(p.c.x2.tk.pick.length, 0); assert.ok([0, 1, 2].includes(p.c.x2.tk.q));
  for (const t of [5, [], 'x', { l: '__proto__' }, { l: 'nobody' }]) { const c = { x2: { tk: t } }; cleanTalk(c); assert.equal(c.x2.tk, undefined); } for (const t of [{ l: 'shade' }, { l: 'shade', pick: 'x', p: 4, q: 9 }, { l: 'shade', pick: [7, 1, 1, 1, 1, 1], p: [{}, NaN] }]) { const c = { x2: { tk: t, cnt: {} } }; cleanTalk(c); assert.ok(Array.isArray(c.x2.tk.pick) && c.x2.tk.pick.length <= 4 && c.x2.tk.p.length === 2 && c.x2.tk.q === 0); }
});
test('good at every level, and best at none', () => {
  for (const l of L) { const I = ITEMS[`tk_${l}`], key = (m) => Math.max(m.atk || 0, m.matk || 0); let was = 0; for (const lv of [15, 30, 45, 60, 80]) { const v = key(gearMods(I, lv)); assert.ok(v > was, `${l} ${lv}`); was = v; const best = Math.max(...Object.values(UNIQUES).filter((u) => u.slot === 'weapon' && u.lvl <= lv && u.lvl > lv - 14 && (!u.lines || u.lines.includes(l))).map((u) => key(gearMods(u, lv))).filter(Number.isFinite), 0); if (best) assert.ok(v < best * (lv < 20 ? 1.3 : 1.12), `${l} ${lv}: ${v} against ${best}`); } }
});
