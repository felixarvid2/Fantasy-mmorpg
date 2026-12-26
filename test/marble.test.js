// The Long Way Round: the rules of the marble, every table in the house, and what the server lets through.
import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { TALES } from '../shared/tales/index.js';
import { AT } from '../shared/craft/sets.js';
import { findPath } from '../shared/maps.js';
import { EACH, HOUSE, LAST, N, PIECES, ROOMS, W, boardOf, cleanLong, dailyOf, fits, parOf, read, roomOpen, run, solve, start, starsOf, step, today, used, write } from '../shared/marble.js';
import { BOARDS, DAILY } from '../shared/marbles.js';
const i = (x, y) => y * W + x, T = (f, box = {}, at = i(0, 3), dir = 0) => ({ f: Object.fromEntries(Object.entries(f).map(([k, v]) => [k, typeof v === 'string' ? [v, 0] : v])), box, at, dir });
const hero = (lv = 20) => { const seen = [], w = new World({ dev: true }), p = w.join(newChar({ name: 'Kula', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), (m) => seen.push(m)); p.c.level = lv; p.recompute(true); p.hp = p.hpMax; return { w, p, seen }; };

test('there are thirty tables in five rooms, and every one has an answer that rings, and that passes the mouse', () => {
  assert.equal(LAST, 30); assert.equal(HOUSE.length, ROOMS); assert.equal(new Set(BOARDS.map((b) => b.n)).size, 30); assert.equal(new Set(BOARDS.map((b) => b.b)).size, 30);
  for (const [n, b] of BOARDS.entries()) { const B = boardOf(n), S = run(B, b.h); assert.ok(fits(B, b.h), b.n); assert.equal(S.over, 1, b.n); assert.equal(starsOf(S, b.h, parOf(n)), 3, b.n); assert.equal(run(B, {}).over, -1, `${b.n} does itself`); assert.equal(write(read(b.b)), b.b); }
});
test('no table in the first three rooms can be done with fewer things than it says', () => { for (let n = 0; n < 18; n++) assert.equal(solve(boardOf(n), parOf(n) - 1, { cap: 60000 }) || null, null, BOARDS[n].n); });
test('every table of the day can be done', () => { assert.ok(DAILY.length >= 60); assert.equal(new Set(DAILY.map((d) => d[0])).size, DAILY.length); for (let d = 0; d < DAILY.length; d++) { const D = dailyOf(d), S = run(D.B, D.h); assert.equal(starsOf(S, D.h, D.p), 3); } assert.ok(dailyOf(-3).B && dailyOf(today()).B); });
test('a plank turns a marble, and a turnstile turns itself as well', () => {
  assert.equal(run(T({ [i(4, 0)]: 'c' }), { [i(4, 3)]: ['a', 0] }).over, 1); assert.equal(run(T({ [i(4, 6)]: 'c' }), { [i(4, 3)]: ['a', 1] }).over, 1);
  const S = start(T({ [i(4, 3)]: ['t', 1], [i(4, 6)]: 'k', [i(8, 3)]: 'c' })); while (!S.over) step(S); assert.equal(S.over, 1); assert.equal(S.P[i(4, 3)][1], 1);
});
test('a mousetrap throws it over whatever is there, a knife makes two of it, and a clock holds on to it', () => {
  assert.equal(run(T({ [i(4, 3)]: '#', [i(7, 3)]: 'c' })).over, -1); assert.equal(run(T({ [i(4, 3)]: '#', [i(7, 3)]: 'c' }), { [i(3, 3)]: ['s', 0] }).over, 1); assert.equal(run(T({ [i(4, 0)]: 'c', [i(4, 6)]: 'c' }), { [i(4, 3)]: ['y', 0] }).over, 1); assert.equal(run(T({ [i(7, 3)]: 'c' }), { [i(4, 3)]: ['w', 0] }).t - run(T({ [i(7, 3)]: 'c' })).t, 3);
});
test('a fan blows it along, a drain moves it, and a button opens the gate', () => {
  assert.equal(run(T({ [i(4, 7)]: ['f', 3], [i(4, 0)]: 'c' })).over, 1); assert.equal(run(T({ [i(3, 3)]: ['d', 1], [i(3, 6)]: ['d', 1], [i(6, 6)]: 'c' })).over, 1); const g = { [i(5, 3)]: ['g', 0], [i(7, 3)]: 'c' }; assert.equal(run(T(g)).over, -1); assert.equal(run(T({ ...g, [i(3, 3)]: ['p', 0] })).over, 1);
});
test('two marbles that meet turn round', () => { const S = start(T({ [i(9, 0)]: '#' })); S.balls.push({ id: 1, i: i(5, 3), d: 2, w: 0 }); S.n = 2; let clack = 0; for (let k = 0; k < 12 && !S.over; k++) { step(S); clack += S.ev.filter((e) => e[0] === 'clack').length; assert.equal(new Set(S.balls.map((b) => b.i)).size, S.balls.length); } assert.equal(clack, 1); });
test('nothing can go round for ever, whatever is put down', () => { let s = 7; const R = (n) => (s = (s * 48271) % 2147483647) % n, K = Object.keys(PIECES); for (let k = 0; k < 400; k++) { const B = boardOf(R(30)), put = {}; for (let j = 0; j < 9; j++) { const q = R(N), t = K[R(K.length)]; if (!B.f[q] && q !== B.at) put[q] = [t, R(PIECES[t].r)]; } const S = run(B, put); assert.ok(S.over && S.t <= 140); } });
test('the server believes an answer only when it has seen it work', () => {
  const { w, p } = hero(), op = (m) => p.recv({ t: 'lw', ...m }), s = () => (p.c.x2.lw || { s: [] }).s[0] || 0; op({ a: 'done', n: 0, put: {} }); assert.equal(s(), 0); op({ a: 'done', n: 0, put: { 3: ['q', 0] } }); op({ a: 'done', n: 0, put: { 9: 'aa' } }); op({ a: 'done', n: 0, put: null }); op({ a: 'done', n: -1, put: {} }); op({ a: 'done', n: '__proto__', put: {} }); op({ a: 'done', n: 0, put: { __proto__: ['a', 0], x: ['a', 0] } }); assert.equal(s(), 0);
  const more = Object.fromEntries([...Array(3)].map((_, k) => [k + 3, ['a', 0]])); op({ a: 'done', n: 0, put: more }); assert.equal(s(), 0); op({ a: 'done', n: 6, put: BOARDS[6].h }); assert.equal(p.c.x2.lw.s[6], 0, 'the parlour is shut'); const x0 = p.c.xp + p.c.level * 1e9; op({ a: 'done', n: 0, put: BOARDS[0].h }); assert.equal(s(), 3); const x1 = p.c.xp + p.c.level * 1e9; assert.ok(x1 > x0); op({ a: 'done', n: 0, put: BOARDS[0].h }); assert.equal(p.c.xp + p.c.level * 1e9, x1, 'paid twice');
});
test('the rooms open one after the other, the table of the day pays once, and the last room calls for breakfast', () => {
  const { w, p } = hero(), op = (m) => p.recv({ t: 'lw', ...m }); for (let n = 0; n < LAST; n++) if (n % EACH !== 5) op({ a: 'done', n, put: BOARDS[n].h }); assert.equal(p.c.x2.lw.s.filter((v) => v === 3).length, 25); assert.ok(roomOpen(p.c, 4)); assert.ok(p.c.x2.cnt.lwWall >= 5); const D = dailyOf(today()); op({ a: 'done', n: 'day', put: D.h }); const cr = p.c.cr; op({ a: 'done', n: 'day', put: D.h }); assert.equal(p.c.cr, cr); assert.equal(p.c.x2.lw.k, 1);
});
test('a broken save is mended', () => { for (const lw of [5, [], 'x', { s: 'abc' }, { s: [9, -4, null, NaN], seen: 1e9, d: 'q' }]) { const c = { x2: { lw } }; cleanLong(c); const v = c.x2.lw; if (v) { assert.equal(v.s.length, LAST); assert.ok(v.s.every((q) => q >= 0 && q <= 3)); } } });
const tale = () => { const G = hero(20), { w, p } = G; p.c.quests.t_longway = [0]; p.c.x2.cnt = { ...(p.c.x2.cnt || {}), lwWall: 6 }; const S = beginTale(p, 'longway', 0); assert.ok(S); return { ...G, S }; };
test('somebody on foot gets through the whole house in front of the marble', () => {
  const { w, p, S } = tale(), go = (x, y) => w.walk(p, findPath(S.z.m, p.x, p.y, x, y, 2400)); let last = null; void AT; for (let k = 0; k < 6000 && !S.closed && !(S.over > w.now + 100); k++) { w.tick(0.1); const q = S.wait; if (q && q !== last && (q.kind === 'line' || q.kind === 'ask')) { last = q; q.auto(0); } else if (!S.z.hold && !S.over && k % 5 === 0) { const g = S.goalMsg; if (q && q.kind === 'use') { const e = q.list[0]; if (Math.hypot(e.x - p.x, e.y - p.y) < 2) S.used = e; else go(e.x, e.y); } else if (g && g.x) { if (Math.hypot(g.x - p.x, g.y - p.y) > 0.5) go(g.x, g.y); } } } assert.ok(S.over || S.closed, JSON.stringify([S.goalMsg, S.cp, S.fails, S.wait && S.wait.kind, S.z.hold, p.x, p.y, p.dead])); assert.ok(S.fails < 2, `${S.fails} falls`);
});
test('both ends of the breakfast can be reached', () => { const E = new Set(); for (const r of [0, 0.99]) { const { w, p, S } = tale(); let last = null; for (let k = 0; k < 4000 && !S.closed && !(S.over > w.now + 100); k++) { w.tick(0.1); const q = S.wait; if (q && q !== last && q.auto && !(S.z.hold && q.kind === 'use')) { last = q; q.auto(r); } } for (const e of Object.keys(p.c.x2.tale.longway || {})) E.add(e); } assert.deepEqual([...E].sort(), TALES.longway.ends.map((e) => e[0]).sort()); assert.ok(used({ 1: 1 })); });
