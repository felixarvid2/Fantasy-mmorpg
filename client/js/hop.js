// Jumping aside: which way, how it looks, and how long until you can do it again. The rules are in shared/hop.js.
import { sfx } from './audio.js';
let keep = null; export const useHopStore = (s) => { keep = s; };
export const hopGame = {
  // the way you are walking; else straight out of the red; else away from whoever is after you
  hopWay() {
    const K = this.keys, me = this.my, on = (a, b) => (K.has(a) || K.has(b) ? 1 : 0); let sx = on('KeyD', 'ArrowRight') - on('KeyA', 'ArrowLeft'), sy = on('KeyS', 'ArrowDown') - on('KeyW', 'ArrowUp'); if (this.padOn && this.padWay) [sx, sy] = this.padWay;
    if (sx || sy) return Math.atan2(sy - sx, sx + sy); /* as the keys walk */ const now = performance.now();
    const red = (this.reds || []).filter((g) => g.end > now && (g.w ? Math.abs((me.y - g.y) * Math.cos(g.a) - (me.x - g.x) * Math.sin(g.a)) < g.w + 0.2 && Math.hypot(me.x - g.x, me.y - g.y) < g.r + 0.3 : Math.hypot(me.x - g.x, me.y - g.y) < g.r + 0.3)).sort((a, b) => a.end - b.end)[0];
    if (red) { if (!red.w) return red.i && Math.hypot(me.x - red.x, me.y - red.y) < (red.i + red.r) / 2 ? Math.atan2(red.y - me.y, red.x - me.x) : Math.atan2(me.y - red.y, me.x - red.x + 1e-4); return red.a + ((me.y - red.y) * Math.cos(red.a) - (me.x - red.x) * Math.sin(red.a) >= 0 ? 1 : -1) * Math.PI / 2; }
    if (me.path && me.path.length) return Math.atan2(me.path[0][1] - me.y, me.path[0][0] - me.x); const f = this.foes()[0]; return f ? Math.atan2(me.y - f.y, me.x - f.x) : ((me.d || 0) * Math.PI) / 4 - Math.PI / 4;
  },
  hop() {
    if (!this.my || this.dead || (this.stage && this.stage.cut) || this.fight || this.kit || this.hb || this.ring || this.duo || this.gf || this.tw || this.cs || (this.bs && this.bs.on) || (this.sn && this.sn.on) || this.boatOn()) return; if (performance.now() < (this.hopAt || 0)) { sfx('tick'); return; } this.send({ t: 'hop', a: +this.hopWay().toFixed(3) });
  },
  redNote(m) { // where the ground is red, and until when; and the first time, what to do about it
    const now = performance.now(); this.reds = (this.reds || []).filter((g) => g.end > now); if (this.reds.length < 60) this.reds.push({ x: m.x, y: m.y, r: m.r, a: m.a, w: m.w || 0, i: m.i || 0, end: now + m.ms });
    if (this.hopTold == null) this.hopTold = !!(keep && keep.get('hs.hop')); if (!this.hopTold && this.my && !this.dead && !this.arriving && !(this.stage && this.stage.cut) && Math.hypot(m.x - this.my.x, m.y - this.my.y) < m.r + 1) { this.hopTold = true; keep.set('hs.hop', 1); this.ui.toast(matchMedia('(pointer: coarse)').matches ? 'The ground turns red before something lands there. Tap the arrow to jump aside. In the air nothing can hit you.' : `The ground turns red before something lands there. Press ${this.padOn ? (this.padSony ? '○' : 'B') : 'Shift'} to jump aside. In the air nothing can hit you.`, 'good'); }
  },
  on_dg(m) {
    const e = this.ents.get(m.i), F = this.r.fx; if (!e) return; const own = m.i === this.id; if (e.B) { e.B.x = e.x = m.x; e.B.y = e.y = m.y; } F.puff(e.x, e.y, own ? 5 : 3, 0.35); e.path = null; e.ox = e.oy = 0; e.sit = 0; e.hop = { x0: e.x, y0: e.y, x: m.x, y: m.y, t0: this.r.t, s: 0.24, h: 15, b: 0 };
    if (own) { this.hopAt = performance.now() + m.cd; this.my.hopMs = m.cd; this.my.hopT = this.r.t; const b = this.ui.hopB; if (b) { b.classList.remove('cool'); void b.offsetWidth; b.style.setProperty('--cd', `${m.cd}ms`); b.classList.add('cool'); } }
    if (own || this.near(e)) sfx('dash', own ? 0.7 : 0.25); if (m.n) { F.ring(m.x, m.y, 1.5, 'gold', 0.5); F.burst(m.x, m.y, 14, 'gold', 26, 3); this.r.num({ x: m.x, y: m.y, top: e.top }, 'Just in time!', '#ffe27a', 0, 0); if (own) { sfx('good', 0.6); F.jolt(3); } }
  },
};
