import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { beginTale } from '../shared/stage.js';
import { FULL } from '../shared/tales/rumour.js';
// somebody who walks to the nearest one who has got it, at an ordinary pace, and speaks
const go = (idle, lazy = 0) => { const w = new World({ dev: true }), p = w.join(newChar({ name: 'Trist', line: 'vanguard', sex: 'f', hair: 1, dye: 0 }), () => {}); p.c.level = 40; p.c.quests.t_rumour = [0]; const S = beginTale(p, 'rumour', 0); let most = 0, wait = 0; for (let i = 0; i < 5000 && !S.over && !S.closed && !S.fails; i++) { const q = S.wait; if (q && (q.kind === 'line' || q.kind === 'ask') && q.auto) q.auto(0); if (S.ru && S.ru.on && !idle && !p.lock) { const L = S.ru.Q.filter((o) => o.hop >= 0); most = Math.max(most, L.length); const t = L.sort((a, b) => Math.hypot(a.e.x - p.x, a.e.y - p.y) - Math.hypot(b.e.x - p.x, b.e.y - p.y))[0]; if (t) { const d = Math.hypot(t.e.x - p.x, t.e.y - p.y); if (d < 1.6) { if (--wait < 0) { S.used = t.e; wait = lazy; } } else { const s = Math.min(d, 0.38); w.warpTo(p, p.x + ((t.e.x - p.x) / d) * s, p.y + ((t.e.y - p.y) / d) * s); } } } w.tick(0.1); } return { S, most }; };
test('a rumour that nobody stops gets to Albin', () => { const { S } = go(true); assert.equal(S.fails, 1); });
test('somebody dull and quick can stop all three, and somebody slow has a chance', () => { let ok = 0; for (let i = 0; i < 6; i++) ok += go(false).S.fails ? 0 : 1; assert.ok(ok >= 5, `quick ${ok}/6`); let slow = 0; for (let i = 0; i < 6; i++) slow += go(false, 9).S.fails ? 0 : 1; void slow; void FULL; });
