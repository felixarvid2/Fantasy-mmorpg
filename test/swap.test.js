// The Long Swap: nothing is a dead end, every one of the five can be reached, and nobody skips a step.
import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { LEE } from '../shared/tales/swap.js';
import { findPath, MAPS } from '../shared/maps.js';
import { FOLKS, FOLK_IDS, GRAND, KINDS, START, THINGS, cleanSwap, deal, worth } from '../shared/swap.js';
const at = {}; for (const [k, m] of Object.entries(MAPS)) for (const n of m.npcs || []) at[n.id] ??= [k, n];
const ups = (k) => FOLK_IDS.filter((f) => deal(k, f) === 'yes' && worth(FOLKS[f][1]) === worth(k) + 1);
test('everybody exists, and everything leads somewhere', () => {
  assert.ok(at[START]); for (const f of FOLK_IDS) { assert.ok(at[f], f); const [w, g, ask, thanks] = FOLKS[f]; assert.ok(KINDS[w] && THINGS[g] && ask && thanks); assert.ok(Object.keys(THINGS).some((k) => deal(k, f) === 'yes' && worth(k) < worth(g)), `${f} is of use to nobody`); }
  for (const k in THINGS) { assert.ok(THINGS[k][2].every((q) => KINDS[q])); if (worth(k) < 7) assert.ok(ups(k).length, `${k} is a dead end`); if (k !== 'button') assert.ok(FOLK_IDS.some((f) => FOLKS[f][1] === k), `nobody has got ${k}`); }
  const seen = new Set(['button']), Q = ['button']; while (Q.length) for (const f of ups(Q.shift())) { const k = FOLKS[f][1]; if (!seen.has(k)) { seen.add(k); Q.push(k); } } assert.equal(seen.size, Object.keys(THINGS).length);
});
test('from the button to each of the five, on the server', () => {
  const w = new World({ dev: true }), p = w.join(newChar({ name: 'Knop', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = 80; p.recompute(true); const go = (id) => { const [m, n] = at[id]; p.enter(m, n.x + 0.5, n.y + 1.5); w.tick(1); p.dead = false; p.hp = p.hpMax; }, say = (id, a, i) => { go(id); p.recv({ t: 'sw', a, n: id, i }); }, x = () => p.c.x2.sw;
  say('orla', 'swap', 'button'); assert.equal(x().i, null); say(START, 'go'); assert.equal(x().i, 'button'); for (const [id, i] of [['corwin', 'button'], ['zuri', 'storm'], ['orla', 'storm'], ['purl', 'button'], ['constructor', 'button']]) { if (Object.hasOwn(at, id)) go(id); p.recv({ t: 'sw', a: 'swap', n: id, i }); assert.equal(x().i, 'button', id); } go('scholar'); p.recv({ t: 'sw', a: 'swap', n: 'orla', i: 'button' }); assert.equal(x().i, 'button', 'not from over there');
  for (const g of GRAND) { const back = [FOLK_IDS.find((f) => FOLKS[f][1] === g)]; for (;;) { const f = back[0], k = Object.keys(THINGS).find((q) => worth(q) === worth(FOLKS[f][1]) - 1 && deal(q, f) === 'yes'); if (k === 'button') break; back.unshift(FOLK_IDS.find((q) => FOLKS[q][1] === k)); } say(START, 'go'); for (const f of back) { say(f, 'ask'); say(f, 'swap', x().i); } assert.equal(x().g[g], 7, g); assert.equal(x().i, null); }
  assert.equal(p.c.x2.cnt.swGrand, 5); assert.equal(x().o, GRAND.at(-1)); for (const [i, want] of [['moon', 'moon'], ['button', 'moon'], ['constructor', 'moon'], [5, 'moon'], ['', '']]) { p.recv({ t: 'sw', a: 'out', n: START, i }); w.tick(0.2); assert.equal(x().o, want); } const c = { x2: { sw: { i: 'moon', n: -1, k: ['orla', 'orla', 'zork', 5], g: { moon: 3, zork: 1, sky: 'a' }, all: 'x' } } }; cleanSwap(c); assert.deepEqual(c.x2.sw, { i: null, n: 0, k: ['orla'], g: { moon: 3 }, o: 'moon', all: [] });
});
test('whose button it was: both ways, on foot, against the wind', () => { for (const r of [0, 0.99]) {
  const w = new World({ dev: true }), p = w.join(newChar({ name: 'Knop', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = 40; p.recompute(true); p.hp = p.hpMax; p.c.quests.t_whosebutton = [0]; const S = beginTale(p, 'whosebutton', 0), [X, Y] = S.T.at, go = (x, y) => w.walk(p, findPath(S.z.m, p.x, p.y, x, y, 2400)); let last = null, i = 0, gone = 0;
  for (; i < 6000 && !S.closed && !(S.over > w.now + 100); i++) { w.tick(0.1); const q = S.wait; if (!q || S.over) continue; if (q.kind === 'line' || q.kind === 'ask') { if (q !== last) { last = q; q.auto(r); } continue; } if (S.z.hold) continue;
    if (S.gale) { const G = S.gale, x0 = p.x; if (G.on()) { if (!G.lee()) gone++; continue; } const spots = [...LEE.map(([x, y]) => [X + x - 1.9, Y + y]), [X + 15.6, Y]], nxt = spots.find(([x]) => x > x0 + 1.2), at = spots.find(([x, y]) => Math.hypot(p.x - x, p.y - y) < 1.2); if (i % 4 === 0) { if (nxt && (!at || Math.hypot(nxt[0] - p.x, nxt[1] - p.y) / 3 < G.soon())) go(...nxt); else if (!at) go(...spots.filter(([x]) => x < x0 + 1).pop() || spots[0]); } }
    else if (S.sew) { if (i % 2 === 0) { const [x, y] = S.sew.pos(S.sew.want(), w.now + 0.2), H = [0, 1, 2, 3].filter((k) => k !== S.sew.want()).map((k) => S.sew.pos(k, w.now)), d = Math.hypot(x - p.x, y - p.y) || 1, ux = (x - p.x) / d, uy = (y - p.y) / d, b = H.find(([a, c]) => { const t = (a - p.x) * ux + (c - p.y) * uy; return t > 0.2 && t < d && Math.abs((a - p.x) * uy - (c - p.y) * ux) < 1; }); w.walk(p, [b ? [b[0] - uy * 1.5, b[1] + ux * 1.5] : [x, y]]); } } }
  assert.ok(S.over || S.closed, `stuck at ${S.cp} ${JSON.stringify(S.goalMsg)} x ${(p.x - X).toFixed(1)}`); assert.ok(p.c.x2.tale.whosebutton[r ? 'open' : 'shut']); if (process.env.TELL) console.log('whosebutton', r, i / 10, 's, blown', gone); } });
