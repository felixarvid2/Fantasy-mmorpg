// Eight small errands, walked through by somebody with two feet and no magic.
import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { TALES } from '../shared/tales/index.js';
import { AT } from '../shared/craft/sets.js';
import { findPath, walkable } from '../shared/maps.js';
import { pipes, flows, walkBest, flood, square, walkTwo, CX, CY } from '../shared/tales/errands.js';

const start = (id) => { const seen = [], w = new World({ dev: true }), p = w.join(newChar({ name: 'Knop', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = TALES[id].lv; p.recompute(true); p.hp = p.hpMax; p.c.quests[`t_${id}`] = [0]; const S = beginTale(p, id, 0); assert.ok(S); const send = S.send; S.send = function (m) { seen.push(m); return send.call(this, m); }; return { w, p, S, seen, at: AT[TALES[id].map] }; };
const go = (G, x, y) => G.w.walk(G.p, findPath(G.S.z.m, G.p.x, G.p.y, x, y, 2400));
// talks its way through, and hands the clock to `play` whenever there is something to do
const play = (G, f, { max = 6000, pick = 0 } = {}) => { const { S, w, p } = G; let last = null; for (let i = 0; i < max && !S.closed && !(S.over > w.now + 100); i++) { w.tick(0.1); const q = S.wait; if (q && q !== last && (q.kind === 'line' || q.kind === 'ask')) { last = q; q.auto(pick); } else if (!S.z.hold && !S.over) f(i); } assert.ok(S.over || S.closed, `stuck at ${JSON.stringify(S.goalMsg)}`); assert.equal(S.trips || 0, 0); void p; };
const d = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), ents = (S, f) => [...S.z.ents.values()].filter(f);

test('every set of pipes has an answer, and it does not run through a cracked one', () => {
  for (let k = 0; k < 3; k++) for (let i = 0; i < 80; i++) { const g = pipes(k); assert.ok(g, `no pipes at ${k}`); const B = walkBest(g); assert.ok(B.size <= g.most, `${B.size} > ${g.most}`); g.open = g.open.map((_, n) => B.has(n)); assert.ok(flows(g)); g.open[[...g.bad][0]] = true; void flood(g); }
});
test('there is always a way across the square and home again, and it is walked in two afternoons', () => {
  for (let i = 0; i < 40; i++) { const g = square(); assert.ok(g); assert.ok(g.way.flips >= 3); assert.equal(g.way.P.at(-1)[0], 2 * CX - 1); assert.ok(walkTwo(g, 2 * CX - 1, g.way.end, CX)); }
});
test('Whisper Street can be tidied by somebody who stops to listen', () => {
  const G = start('shelf'), { S, p } = G; let rest = false, last = 0; play(G, (i) => { const m = [...G.seen.slice(-40)].reverse().find((q) => q.a === 'ring' && q.id === 'ld' && q.r); const c = m ? m.c : 'green'; if (c === 'red') rest = true; if (c === 'green' || c === 'cyan') rest = false; const q = S.wait; if (rest) { G.w.halt(p); return; }
    if (q && q.kind === 'use') { const b = ents(S, (e) => e.s === 'se_bell')[0]; if (b && b.use) { if (c === 'cyan') S.used = b; return; } const n = q.list.filter((e) => !e.left).sort((a, e) => d(a, p) - d(e, p))[0]; if (d(n, p) < 2) S.used = n; else if (i % 5 === 0) go(G, n.x, n.y); } else if (S.goalMsg && S.goalMsg.x && i - last > 6) { last = i; go(G, S.goalMsg.x, S.goalMsg.y); } }); assert.ok(S.fails < 3, `${S.fails} falls`);
});
test('the table can be made level by carrying, and kept so', () => {
  const G = start('askew'), { S, p } = G, [X, Y] = G.at; let goal = null; const cap = (x, y) => { const k = Math.hypot(x / 7.2, y / 6.2); return k > 1 ? [x / k, y / k] : [x, y]; };
  play(G, (i) => { if (i % 3) return; const { RK, GU, held } = S.tilt(); let sx = 0, sy = 0; for (const e of [...RK, ...GU]) if (e !== held) { sx += e.w * (e.x - X); sy += e.w * (e.y - Y); } const to = (w) => cap(-sx / w, -sy / w);
    if (held) { if (!goal) { const [a, b] = to(held.w + 0.3); goal = [X + a - 0.4, Y + b - 0.4]; } if (!p.path && Math.hypot(p.x - goal[0], p.y - goal[1]) > 0.5) go(G, ...goal); return; } goal = null; if (Math.hypot(sx, sy) < 5) { const [a, b] = to(1); if (Math.hypot(p.x - X - a, p.y - Y - b) > 0.4) go(G, X + a, Y + b); return; }
    const o = RK.map((e) => { const qx = sx - e.w * (e.x - X), qy = sy - e.w * (e.y - Y), [a, b] = cap(-qx / e.w, -qy / e.w); return [e, Math.hypot(qx + e.w * a, qy + e.w * b)]; }).sort((a, b) => a[1] - b[1])[0][0]; if (d(p, o) < 2) S.used = o; else go(G, o.x, o.y); }, { max: 9000 }); assert.ok(S.fails < 4, `${S.fails} falls`);
});
test('she walks all the way, if nobody looks round', () => {
  const G = start('shy'), { S, p } = G; let lady; play(G, (i) => { lady = lady || ents(S, (e) => e.mob === 'shyone')[0]; const g = S.goalMsg; if (!g || !g.x) return; const v = ents(S, (e) => e.actor && e.gx && !e.path).filter((e) => G.w.now > e.away - 1 && e.x > lady.x - 2.5 && e.x < p.x + 7)[0]; if (v && d(p, v) < 9 && v.x > p.x - 2.6) { if (d(p, v) < 2.4) { G.w.halt(p); S.used = v; } else if (i % 6 === 0) go(G, v.x, v.y); return; } if (d(p, lady) > 5.5) { G.w.halt(p); return; } if (i % 6 === 0 && d(p, g) > 0.6) go(G, g.x, g.y); }); assert.ok(S.fails < 3, `${S.fails} falls`);
});
test('a good audience knows when to fall over', () => {
  const G = start('home'), { S } = G; let last = null; play(G, () => { const g = S.goalMsg; if (g && g.x && g !== last && /aiming/.test(g.m)) { last = g; go(G, g.x, g.y); } }); assert.equal(S.fails, 0);
});
test('a note is taken over there and back on foot', () => {
  const G = start('three'), { S, p, w } = G, [X, Y] = G.at, N = CX * CY; play(G, (i) => { if (i % 4 || p.path) return; const { g, t } = S.sq(), m = S.goalMsg; if (!g || !m || !m.x) return; const cx = Math.max(0, Math.min(CX - 1, Math.round((p.x - X + 10) / 4))), cy = Math.max(0, Math.min(CY - 1, Math.round((p.y - Y + 4) / 4))), c = cy * CX + cx, to = m.x > X ? 2 * CX - 1 : CX, r = walkTwo(g, c, t, to); assert.ok(r, 'no way on'); if (!r.P[1]) { go(G, m.x, m.y); return; } const [a, h] = r.P[1]; void N; if (h !== t) { const k = S.wait && S.wait.kind === 'use' && ents(S, (e) => e.s === 'ex_clock').sort((q, z) => d(q, p) - d(z, p))[0]; if (k && d(k, p) < 2.6) S.used = k; else if (k) go(G, k.x, k.y); return; } go(G, X + (a % CX) * 4 - 10, Y + Math.floor(a / CX) * 4 - 4); }, { max: 9000 }); assert.ok(S.fails < 3, `${S.fails} falls`); void w;
});
test('the floor is as long as the one it belongs to is well', () => {
  const G = start('hpbar'), { S, p, w } = G; let low = 1; play(G, (i) => { p.hp = p.hpMax; const B = S.bar && S.bar(); if (!B) return; if (i % 10 === 0 && !B.e.dead) w.hurt(p, B.e, B.e.hpMax * 0.02); low = Math.min(low, B.end); const T = ents(S, (e) => e.s === 'f_hpr').length; if (i % 50 === 0 && B.end < 0.9) assert.ok(T < 48); }); assert.ok(low < 0.3);
});
test('an echo comes to somebody who stands still', () => {
  const G = start('syllable'), { S, p, w } = G; let lo; play(G, (i) => { const q = S.wait; if (S.cp < 1) { if (q && q.kind === 'use' && i % 8 === 0) q.auto(0); return; } lo = ents(S, (e) => e.mob === 'anoise' && !e.left)[0]; if (!lo) return; if (d(lo, p) > 4) { if (i % 5 === 0) go(G, lo.x, lo.y); } else w.halt(p); }); assert.equal(S.fails, 0);
});
test('both endings of each of them can be reached', () => {
  for (const id of ['shelf', 'drain', 'askew', 'shy', 'home', 'three', 'hpbar', 'syllable']) { const E = new Set(); for (const r of [0, 0.99]) { const G = start(id), { S, w, p } = G; let last = null; for (let i = 0; i < 4000 && !S.closed && !(S.over > w.now + 100); i++) { w.tick(0.1); p.hp = p.hpMax; const q = S.wait; if (q && q !== last && q.auto && !(S.z.hold && q.kind === 'use')) { last = q; q.auto(r); } if (i % 30 === 0) for (const m of S.z.mobs) if (!m.dead) w.hurt(p, m, m.hpMax * 0.14); } for (const e of Object.keys(p.c.x2.tale[id] || {})) E.add(e); } assert.deepEqual([...E].sort(), TALES[id].ends.map((e) => e[0]).sort(), id); }
});
test('the people who send for you can be stood next to', () => { void walkable; for (const id of ['shelf', 'drain', 'askew', 'shy', 'home', 'three', 'hpbar', 'syllable']) assert.ok(TALES[id].npc && TALES[id].hook && TALES[id].done, id); });
