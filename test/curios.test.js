import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import * as C from '../shared/curios.js';
import { auto } from '../shared/tales/curios.js';
import { World } from '../shared/world.js';
import { newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
const fresh = () => ({ n: 0, c: C.START, inv: [], up: {}, b: [], best: 0, sock: 0 });
test('every curiosity has a picture, and everybody who comes in has a face', () => {
  const P = JSON.parse(readFileSync(new URL('../client/assets/world/props.json', import.meta.url))), F = P.frames || P; for (const k of C.WARE_IDS) { assert.ok(F[C.WARES[k].prop], k); assert.ok(C.WARES[k].tags.length === 2 && C.WARES[k].tags.every((t) => C.TAGS[t]), k); } for (const k of C.FOLK_IDS) { const f = C.FOLK[k]; assert.ok(existsSync(new URL(`../client/assets/npcs/${f.s}.png`, import.meta.url)), f.s); assert.ok([...f.like, ...f.hate].every((t) => C.TAGS[t]), k); } for (const s of C.SELLERS) assert.ok(existsSync(new URL(`../client/assets/npcs/${s[0]}.png`, import.meta.url)), s[0]);
});
test('twelve hundred days: the till never goes wrong, and nobody is told what they should not know', () => {
  let kinds = new Set(); for (let r = 0; r < 100; r++) { const x = fresh(); for (let d = 0; d < 12; d++) { const s = C.openDay(d, x, r * 100 + d), go = (a) => { const c = s.c; C.act(s, a); assert.ok(Number.isInteger(s.c) && s.c >= 0, `${c} ${JSON.stringify(a)}`); const v = JSON.stringify(C.view(s)); assert.ok(!/"(min|max|r)":/.test(v)); assert.ok(s.inv.length <= C.room(s.up)); }; auto(s, go); assert.equal(s.at, 'open'); let c; while ((c = C.nextUp(s))) { kinds.add(c.k); let i = 0; while (!c.done && i++ < 30) auto(s, go); assert.ok(c.done, c.k); } const m = C.shut(x, s); assert.ok(Number.isFinite(m.made) && x.c >= 20); for (const k of C.UP_IDS) C.buyUp(x, k); } } assert.equal(kinds.size, C.FOLK_IDS.length + 1);
});
test('nonsense does nothing', () => {
  const s = C.openDay(3, fresh(), 5); for (const a of [{ k: 'buy', i: -1 }, { k: 'buy', i: 1.5 }, { k: 'buy', i: '0' }, { k: 'look', i: 99 }, { k: 'price', p: 5 }, { k: 'take' }, { k: 'constructor' }, {}]) assert.equal(C.act(s, a), null); C.act(s, { k: 'open' }); C.nextUp(s); for (const p of [NaN, Infinity, -5, '7', null, 1e9]) assert.equal(C.act(s, { k: 'price', p }), null); assert.ok(!C.buyUp(fresh(), '__proto__'));
  for (const cs of [null, 7, [], { n: -4, c: 'x', inv: [{ w: 'nope' }, { w: 'duck', q: 9, k: 7, p: -1 }], up: { shelf: 99, x: 1 }, b: ['duck', 'duck', 3], end: 'moon' }]) { const c = { x2: { cs } }; C.cleanShop(c); const x = C.shopOf(c); assert.ok(x.c >= 0 && x.n === 0 && x.inv.every((v) => C.WARES[v.w] && v.q <= 2) && (x.up.shelf || 0) <= 3 && !x.end); C.openDay(x.n, x, 1); }
});
test('they are as odd as they say', () => {
  const mk = (k, w, q = 1) => { const s = C.openDay(4, { ...fresh(), inv: [{ w, q, k: 1, p: 5 }] }, 3); C.act(s, { k: 'open' }); s.q = [{ k }]; s.i = -1; C.nextUp(s); C.act(s, { k: 'show', i: 0 }); return s; };
  let s = mk('kid', 'button'); const c0 = s.c; C.act(s, { k: 'price', p: 3 }); assert.equal(s.cur.done, 'sold'); assert.equal(s.c, c0); assert.equal(s.kind, 1); s = mk('twins', 'egg'); C.act(s, { k: 'price', p: 5 }); assert.equal(s.cur.tell, 'odd'); C.act(s, { k: 'price', p: 6 }); assert.equal(s.cur.done, 'sold');
  s = mk('robot', 'duck'); assert.equal(s.cur.max, C.WARES.duck.base); s = mk('duke', 'crown'); C.act(s, { k: 'price', p: 20 }); assert.equal(s.cur.tell, 'cheap'); s = mk('magpie', 'duck'); C.act(s, { k: 'bye' }); assert.equal(s.cur.took, 'duck'); assert.equal(s.inv[0].w, 'feather'); s = mk('rush', 'button'); C.act(s, { k: 'price', p: 500 }); assert.equal(s.cur.done, 'left');
});
test('all twelve days as a play, the jar, and the day after', () => {
  const w = new World({ dev: true }), p = w.join(newChar({ name: 'Disk', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = 20; for (let d = 0; d < 13; d++) { const S = beginTale(p, 'curios', 0); assert.ok(S); for (let i = 0; i < 9000 && !S.closed; i++) { w.tick(0.1); const q = S.wait || S.q || (S.cur && S.cur.auto ? S.cur : null); if (q && q.auto) q.auto(0.5); if (S.over && S.after) S.over = Math.min(S.over, w.now); } assert.equal(p.c.x2.cs.n, d + 1, `day ${d + 1}`); } assert.ok(p.c.x2.cs.end); assert.ok(p.c.x2.tale.curios[p.c.x2.cs.end]); assert.ok(p.c.x2.tale.curios.shut);
});
test('what is behind the counter: one of each, for till money, and nowhere else', async () => {
  const { HOME, near, uniquesOf } = await import('../shared/over.js'), { UNIQUES } = await import('../shared/uniques.js'), ids = C.BACK.map((q) => q[0]); assert.deepEqual([...uniquesOf('counter')].sort(), [...ids].sort()); for (const id of ids) assert.ok(UNIQUES[id] && HOME[id] === 'counter', id); for (let l = 1; l <= 80; l++) assert.ok(!near(l).some((id) => ids.includes(id)));
  const w = new World({ dev: true }), p = w.join(newChar({ name: 'Hylla', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}), [id, cost, day] = C.BACK[0], n = () => p.c.inv.filter((q) => q.id === id).length; p.c.x2.cs = { ...fresh(), n: day - 1, c: 900 };
  const ask = (u) => p.recv({ t: 'cs', k: 'back', u }); ask(id); assert.equal(n(), 0); p.c.x2.cs.n = day; ask('w_blade_ember'); ask('__proto__'); ask(id); assert.equal(n(), 1); assert.equal(p.c.x2.cs.c, 900 - cost); ask(id); assert.equal(n(), 1); assert.equal(p.c.x2.cs.c, 900 - cost); C.cleanShop(p.c); assert.deepEqual(p.c.x2.cs.bk, [id]); p.c.x2.cs.bk = ['x', id, id, 7]; C.cleanShop(p.c); assert.deepEqual(p.c.x2.cs.bk, [id]);
});
