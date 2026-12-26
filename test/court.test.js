// The Court of Small Grievances: the cards do what they say, everybody can be talked round, and nothing that comes in from outside can break it.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { findPath } from '../shared/maps.js';
import { BENCH, CARDS, CARD_IDS, EXHIBITS, FOES, FOE_IDS, STEPS, WAYS, act, begin, cleanCourt, costOf, end, fresh, play, sit, textOf, threat } from '../shared/court.js';
const PROPS = JSON.parse(fs.readFileSync(new URL('../client/assets/world/props.json', import.meta.url))), has = (k) => !!(PROPS.frames || PROPS.p || PROPS)[k];
const at = (f, hand, o = {}) => { const s = sit(5); s.day = FOES[f].d; s.files = [f]; begin(s, 0, []); s.f.hand = hand.map((q) => (Array.isArray(q) ? q : [q, 0])); s.f.br = 9; Object.assign(s.f, o); return s; };
// somebody who does not think very far: says whatever costs least that can be said, and drinks tea
const run = (s, lazy) => { let n = 0; while (!['lost', 'over'].includes(s.at)) { assert.ok(n++ < 6000, `goes on for ever: ${s.at}`); if (s.at === 'files') act(s, { k: 'file', i: 0 }); else if (s.at === 'case') { const i = lazy ? -1 : s.f.hand.findIndex((q) => costOf(s, q) <= s.f.br); if (!act(s, i < 0 ? { k: 'end' } : { k: 'play', i })) assert.fail('refused'); } else if (s.at === 'won') act(s, { k: 'card', i: s.cards.length ? 0 : -1 }); else if (s.did) act(s, { k: 'on' }); else act(s, { k: 'tea' }); assert.ok(s.hp <= s.max && (s.hp > 0 || s.at === 'lost')); } return s; };

test('everything has a picture and a text, and no two have the same name', () => {
  const N = new Set(); for (const [k, c] of Object.entries(CARDS)) { assert.ok(has(c.pic), `${k}: ${c.pic}`); assert.ok(!N.has(c.n), c.n); N.add(c.n); for (const up of [0, 1]) { const t = textOf(k, up); assert.ok(t.length > 4 && !/undefined|NaN|\.\./.test(t), `${k}: ${t}`); } if (c.r < 9) assert.notEqual(textOf(k, 0), textOf(k, 1), `${k} is no better for being rehearsed`); }
  for (const [k, e] of Object.entries(EXHIBITS)) assert.ok(has(e[1]), `${k}: ${e[1]}`); for (const [k, f] of Object.entries(FOES)) { if (f.way) assert.ok(WAYS[f.way], k); const s = f.s.startsWith('b:') ? `client/assets/monsters/${f.s.slice(2)}` : `client/assets/npcs/${f.s}`; assert.ok(fs.readdirSync(new URL(`../${s.slice(0, s.lastIndexOf('/'))}`, import.meta.url)).some((n) => n.startsWith(`${s.slice(s.lastIndexOf('/') + 1)}.`)), `${k}: ${s}`); }
  assert.equal(FOE_IDS.length, 23); for (const b of BENCH) assert.equal(b.a.length, 2);
});
test('three in a row', () => {
  const s = at('hedge', ['ha', 'ha', 'ha', 'but'], { hp: 90 }), ev = []; for (let i = 0; i < 3; i++) play(s, 0, ev); assert.ok(ev.some((e) => e[0] === 'three' && e[1] === 'L')); assert.equal(s.f.hp, 90 - 12 - 9);
  const q = at('hedge', ['isee', 'strict', 'ha', 'but']), e2 = [], b = q.f.br; for (let i = 0; i < 3; i++) play(q, 0, e2); assert.ok(e2.some((e) => e[0] === 'three' && e[1] === 'X')); assert.equal(q.f.br, b - 2 + 1); assert.deepEqual(q.f.line, []);
});
test('points, composure, doubt and the rest add up', () => {
  const s = at('hedge', ['strict', 'but'], { hp: 60 }); play(s, 0, []); assert.equal(s.f.hp, 56); assert.equal(s.f.flus, 1); play(s, 0, []); assert.equal(s.f.hp, 47);
  const d = at('hedge', ['doubt'], { hp: 60 }); play(d, 0, []); end(d, []); assert.equal(d.f.hp, 56); assert.equal(d.f.nag, 3);
  const c = at('hedge', ['both']), h = c.hp, T = threat(c).all; play(c, 0, []); assert.ok(T > 0 && T <= 14); end(c, []); assert.equal(c.hp, h);
});
test('every card can be said against everybody', () => { for (const f of FOE_IDS) for (const k of CARD_IDS) for (const up of [0, 1]) { const s = at(f, [[k, up], ['but', 0], ['isee', 0]]); s.f.nag = 3; s.f.flus = 1; assert.ok(play(s, 0, []), `${k} v. ${f}`); if (s.at === 'case') end(s, []); assert.ok(Number.isFinite(s.hp) && ['case', 'won', 'over', 'lost'].includes(s.at)); } });
test('a sitting comes to an end, whether one argues or not', () => { let won = 0; for (let i = 0; i < 40; i++) { const s = run(sit(i * 77 + 1, i % 9, 99)); if (s.at === 'over') { won++; assert.equal(s.done.length, 3 * (STEPS - 2)); } assert.equal(run(sit(i, 0), true).at, 'lost'); } assert.ok(won < 38); });
test('the same dice give the same sitting', () => { assert.deepEqual(run(sit(42)), run(sit(42))); });
test('nonsense from outside is refused, and a broken sitting is put away', () => {
  for (const a of [{}, { k: 'play', i: 0 }, { k: 'file', i: 7 }, { k: 'file', i: -1 }, { k: 'file' }, { k: 'card', i: 0 }, { k: 'tea' }, { k: 'on' }]) assert.equal(act(sit(3), a), null); const s = at('hedge', ['table', 'print'], { br: 1 }); assert.equal(act(s, { k: 'play', i: 0 }), null); assert.equal(act(s, { k: 'play', i: 1 }), null); assert.equal(act(s, { k: 'play', i: 1.5 }), null);
  const c = { x2: { ct: { n: 'x', w: -4, up: 99, seen: ['hedge', 'nobody', 'hedge'], run: { at: 'files', deck: [['nope', 0]] } } } }; cleanCourt(c); assert.deepEqual(c.x2.ct, { ...fresh(), up: 8, seen: ['hedge'] }); const ok = { x2: { ct: { ...fresh(), run: JSON.parse(JSON.stringify(sit(9))) } } }; cleanCourt(ok); assert.ok(ok.x2.ct.run);
});
test('through the door: a case is won, the sitting is kept, and the order of the cards is nobody\'s business', () => {
  const w = new World({ dev: true }), out = [], p = w.join(newChar({ name: 'Knop', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), (m) => { for (const q of [].concat(typeof m === 'string' ? JSON.parse(m) : m)) out.push(q); }); p.c.level = 20; p.recompute(true); const say = (o) => { w.tick(0.2); p.recv({ t: 'ct', ...o }); p.flush(); return out.filter((m) => m.t === 'ct').at(-1); };
  let m = say({ a: 'new', n: 5 }); assert.ok(m && m.v, 'the court is open'); assert.equal(m.v.ap, 0); assert.equal(m.v.r, undefined); m = say({ a: 'do', k: 'file', i: 0 }); assert.equal(m.v.at, 'case'); const draw = m.v.f.draw.map((q) => q[0]); assert.deepEqual(draw, [...draw].sort()); p.ct.f.hp = 1; p.ct.f.hand = [['but', 0]]; const xp = p.c.xp + p.c.level * 1e9; m = say({ a: 'do', k: 'play', i: 0 }); assert.equal(m.v.at, 'won'); assert.ok(p.c.xp + p.c.level * 1e9 > xp); assert.equal(p.c.x2.ct.n, 1); say({ a: 'shut' }); assert.equal(p.ct, null); m = say({ a: 'open' }); assert.equal(m.v.at, 'won'); say({ a: 'quit' }); assert.equal(p.c.x2.ct.run, null); m = say({ a: 'day' }); assert.ok(m.v.of); say({ a: 'quit' }); const n = out.length; say({ a: 'day' }); assert.ok(!out.slice(n).some((q) => q.t === 'ct'), 'one try a day');
});
test('the first file is found by listening', () => {
  for (const r of [0, 0.99]) { const w = new World({ dev: true }), p = w.join(newChar({ name: 'Knop', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = 14; p.recompute(true); p.c.quests.t_lastfile = [0]; const S = beginTale(p, 'lastfile', 0); let last = null; for (let i = 0; i < 6000 && !S.closed && !(S.over > w.now + 100); i++) { w.tick(0.1); const q = S.wait; if (q && q !== last && (q.kind === 'line' || q.kind === 'ask')) { last = q; q.auto(r); } else if (!S.z.hold && !S.over && q && q.kind === 'use' && S.shelf && i % 3 === 0) { const e = S.shelf().find((v) => v.q); if (Math.hypot(e.x - p.x, e.y - p.y) < 1.5) S.used = e; else if (!p.path) w.walk(p, findPath(S.z.m, p.x, p.y, e.x, e.y, 2400)); } } assert.ok(S.over || S.closed, `stuck ${S.cp}`); assert.ok(p.c.x2.tale.lastfile[r ? 'bench' : 'tea']); }
});
