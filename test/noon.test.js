import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { AT } from '../shared/craft/sets.js';
import { LEGS, PACE, cloudAt } from '../shared/tales/noon.js';
const [X, Y] = AT.tr_noon;
// somebody who stands still in the shade until the next one is near enough, and then walks into it. `far` is what they call near
const go = (far, seed = 0) => { const w = new World({ dev: true }), p = w.join(newChar({ name: 'Sval', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = 75; p.c.quests.t_noon = [0]; const S = beginTale(p, 'noon', 0); let most = 0; const top = () => { const V = S.noon; let best = null; const now = V.shade.findIndex(([x, y, r]) => Math.hypot(V.f.x - x, V.f.y - y) < r + 0.1); V.shade.forEach(([x, y, r], i) => { if (i === now) return; const d = Math.hypot(x - V.f.x, y - V.f.y); if (x > V.f.x + 1 && d < far + r && (!best || x > best[0])) best = [x, y, r]; }); return best; };
  let aim = null; for (let i = 0; i < 6000 && !S.over && !S.closed && !S.fails; i++) { const q = S.wait; if (q && (q.kind === 'line' || q.kind === 'ask') && q.auto) q.auto(seed); const V = S.noon; if (V && V.on && !p.lock && V.shade.length) { most = Math.max(most, V.burn); if (far === 0) aim = [X + LEGS[V.k].to[0], Y]; else { const his = V.shade.find(([x, y, r]) => Math.hypot(V.f.x - x, V.f.y - y) < r + 0.1); if (his && V.burn < 30) { const t = top(); aim = t || his; } } if (aim) { const d = Math.hypot(aim[0] - p.x, aim[1] - p.y), s = Math.min(d, 0.5); if (d > 0.1) w.warpTo(p, p.x + ((aim[0] - p.x) / d) * s, p.y + ((aim[1] - p.y) / d) * s); } } w.tick(0.1); } return { S, most }; };
test('there is a way across, from shade to shade', () => { let ok = 0; const L = []; for (let i = 0; i < 6; i++) { const { S, most } = go(3.6, i % 2); if (!S.fails) ok++; L.push(`${S.noon.k}:${Math.round(most)}`); } assert.ok(ok >= 5, L.join(' ')); });
test('somebody who runs straight there has got a heap of ashes to answer for', () => { assert.equal(go(0).S.fails, 1); });
test('no cloud goes faster than he does', () => { for (const L of LEGS) for (const c of L.cloud) for (let t = 0; t < 20; t += 0.1) { const a = cloudAt(c, t), b = cloudAt(c, t + 0.1); assert.ok(Math.hypot(a[0] - b[0], a[1] - b[1]) / 0.1 < PACE * 0.75); } });
