// A boss and its trick, as you see it: the marks on the ground, and a strip under its name with the rule and the time that is left.
import { sfx } from './audio.js';

const h = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
export const signGame = {
  on_mk(m) { if (m.x == null) { this.rings?.delete(m.id); return; } if (!this.rings) this.rings = new Map(); const at = this.r.t; this.rings.set(m.id, { ...m, at, x0: m.x, y0: m.y, end: at + ((m.d || 0) + m.ms) / 1000 }); },
  // marks that wander, fill up and go away by themselves
  markTick(t) {
    for (const [k, q] of this.rings) { if (!q.end) continue; if (t > q.end) { this.rings.delete(k); continue; } const f = Math.max(0, Math.min(1, (t - q.at - (q.d || 0) / 1000) / (q.ms / 1000))); if (q.to) { q.x = q.x0 + (q.to[0] - q.x0) * f; q.y = q.y0 + (q.to[1] - q.y0) * f; if (Math.random() < 0.25) this.r.fx.rise(q.x, q.y, 0.4, 'gold', 2); } if (q.tick) q.fill = f; }
  },
  on_sig(m) {
    const U = this.ui, B = U.bossBox, e = this.ents.get(m.i), F = this.r.fx; if (!B || !e) return; if (U.sigBox) { U.sigBox.remove(); U.sigBox = null; } clearTimeout(U.sigT); if (m.s === 'off') return;
    const w = U.sigBox = h('div', `sig ${m.s}`), i = h('i'); w.append(h('b', '', m.s === 'on' ? m.n : m.s === 'ok' ? 'Off its balance!' : 'It got away with it.'), h('span', '', m.s === 'on' ? m.m : m.s === 'ok' ? 'Everything hurts it more. Now!' : 'It will try again.')); if (m.ms && m.s !== 'miss') { i.style.animationDuration = `${m.ms}ms`; w.append(i); } B.append(w); U.sigT = setTimeout(() => { w.remove(); if (U.sigBox === w) U.sigBox = null; }, m.ms + 200);
    if (m.s === 'on') { sfx('alarm'); F.jolt(4); F.ring(e.x, e.y, 3, 'void', 0.6); } else if (m.s === 'ok') { sfx('good'); F.jolt(9); F.burst(e.x, e.y, 40, 'gold', 50, 4, { vz: 50 }); F.rise(e.x, e.y, 1.6, 'gold', 40); F.ring(e.x, e.y, 3.4, 'gold', 0.7); } else sfx('miss');
  },
  signFx(m) { const F = this.r.fx, { x, y } = m; if (m.s === 'gather') { F.burst(x, y, 24, 'gold', 26, 3); F.ring(x, y, 1.2, 'gold', 0.4); sfx('pick'); } else if (m.s === 'note') { F.ring(x, y, 1.9, 'gold', 0.6); F.rise(x, y, 1.2, 'gold', 14); sfx(`n${m.r % 4}`); } else { F.boom(x, y, Math.min(m.r, 5), m.el || 'fire'); for (let i = 1; i < 4; i++) F.ring(x, y, (m.r * i) / 3, m.el || 'fire', 0.6, { delay: i * 0.06 }); F.jolt(10); sfx('boom'); } },
};
