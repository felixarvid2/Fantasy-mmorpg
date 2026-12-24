// The big skills: your own face across the picture for a moment, in the colours of what is coming.
import { SKILLS } from '../shared/skills.js';
import { heroSheet } from './assets.js';
import { mug } from './faces.js';
import { words } from './spells.js';
import { ell } from './vfx.js';

const INK = { fire: ['#ffb347', '#c2331d', '#4a0f16'], frost: ['#a8ecff', '#2f7fc4', '#10264e'], volt: ['#fff27a', '#b58416', '#3a2560'], terra: ['#d4e08a', '#5f7d34', '#2b2013'], light: ['#fff4bd', '#cf9128', '#4f2c10'], void: ['#e08cff', '#6a2bb8', '#1f0f42'], heal: ['#c6ffb8', '#2c9a62', '#0d3a30'], blood: ['#ff8c9a', '#a81f42', '#380a20'], cyan: ['#a6f4ff', '#2a86b8', '#0e2b4c'], dust: ['#e8e0d8', '#7f7580', '#2c2734'], gold: ['#ffeaa0', '#bd7f22', '#46240e'], rose: ['#ffc4de', '#c23f78', '#471030'], neutral: ['#cfe4ff', '#5a72a8', '#1c2444'] };
export const huge = (s) => !!s && (s.tier >= 5 ? s.cd >= 14 : s.tier >= 3 && s.cd >= 45); // the ones that you wait for
export const inkOf = (s) => INK[s.el] || INK[((s.v ? words(s.v) : []).find((w) => INK[w.c]) || {}).c] || { heal: INK.heal, res: INK.gold }[s.type] || INK.gold;

const NAME = Object.fromEntries(Object.entries(INK).map(([k, v]) => [v[0], k]));
// while a big skill lasts, you can see from the ground up that something is different
export function drawAura(r, e, X, Y) {
  const n = e.bf.length; if (e.bfN !== n || e.bfK !== e.bf[n - 1]) { e.bfN = n; e.bfK = e.bf[n - 1]; const k = e.bf.findLast((q) => huge(SKILLS[q])); e.ink = k ? inkOf(SKILLS[k]) : null; e.inkN = k ? NAME[e.ink[0]] : ''; }
  if (!e.ink || e.hid || e.dead) return; const g = r.g, [a, b] = e.ink, t = r.t, p = 1 + Math.sin(t * 3 + e.i) * 0.05, was = g.globalAlpha; g.save(); g.globalAlpha = was * 0.22; g.fillStyle = b; ell(g, X, Y, 27 * p, 13.5 * p); g.fill(); g.globalAlpha = was * 0.9; g.lineWidth = 2; g.strokeStyle = a; g.setLineDash([9, 6, 2, 6]); g.lineDashOffset = -t * 16; ell(g, X, Y, 27 * p, 13.5 * p); g.stroke(); g.lineWidth = 1; g.strokeStyle = b; g.setLineDash([3, 5]); g.lineDashOffset = t * 12; ell(g, X, Y, 20 * p, 10 * p); g.stroke(); g.restore();
  r.lights.push([X, Y - 14, 82 + Math.sin(t * 4 + e.i) * 7, a]); if (Math.random() < 0.22) r.fx.rise(e.x, e.y, 0.55, e.inkN, 1);
}

export const cutinUi = ({ h }) => ({
  cutIn(k) {
    const s = SKILLS[k], g = this.g, me = g.me, my = g.my, now = performance.now(); if (!huge(s) || this.set.cutin === false || !me || !my || (g.stage && g.stage.cut) || now < (this.cutAt || 0)) return; this.cutAt = now + 9000;
    if (this.cutBox) this.cutBox.remove(); const [a, b, c] = inkOf(s), face = mug({ l: me.line, tr: me.tr, sx: my.sx, h: my.h, dy: my.dy }, () => heroSheet(me.line, me.tr, my.sx, my.h, my.dy)); face.mood('cross');
    const B = this.cutBox = h('div', { class: 'cutin', 'aria-hidden': 'true', style: `--a:${a};--b:${b};--c:${c}` }, h('div', { class: 'cu' }, h('i', { class: 'rays' }), face, h('b', {}, s.name))); this.hud.append(B); setTimeout(() => B.remove(), 1250);
  },
});
