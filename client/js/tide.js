// The Long Ebb, for those who asked the sea to come back twice a day: it does. Water creeps in over the harbour from the open side, and lies there for a while, and goes out again.
import { timeOfDay } from '../shared/sky.js';
import { A } from './assets.js';
import { sfx } from './audio.js';
const iso = (x, y) => [(x - y) * 32, (x + y) * 16], clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export const tideAt = (day) => clamp((Math.cos((day - 0.5) * Math.PI * 4) + 0.35) / 1.1, 0, 1); // 0 is out, 1 is in. High water at noon and at midnight
export const agreed = (map, tale) => map === 'ebb' && !!(tale && tale.esea && tale.esea.tide);
export const edgeAt = (n, lv, y, t) => n - 8 - (n - 12) * lv + Math.sin(y * 0.42 + t * 0.35) * 1.1 + Math.sin(y * 0.15 - t * 0.2) * 1.8 + Math.sin(t * 0.8) * 0.45;
export function drawTide(R, list) { tide.call(R, list); }
const tide = function (list) {
    const lv = this.tideLv || 0; if (lv <= 0.01) return; const g = this.g, n = this.m.n, t = this.t, E = [], cx = this.cx, cy = this.cy;
    for (let y = 6; y <= n - 6; y += 1) { const x = edgeAt(n, lv, y, t), [a, b] = iso(x, y); E.push([a - cx, b - cy, x]); } const c1 = iso(n - 6, n - 6), c2 = iso(n - 6, 6), line = (off) => { g.beginPath(); E.forEach(([a, b], i) => (i ? g.lineTo(a + off * 2, b + off) : g.moveTo(a + off * 2, b + off))); };
    g.save(); line(0); g.lineTo(c1[0] - cx, c1[1] - cy); g.lineTo(c2[0] - cx, c2[1] - cy); g.closePath(); g.clip(); const fr = Math.floor(t * 7) % (A.ter.frames || 4), ox = ((cx % 256) + 256) % 256, oy = ((cy % 128) + 128) % 128; g.globalAlpha = 0.5; for (let y = -oy; y < this.H; y += 128) for (let x = -ox; x < this.W; x += 256) g.drawImage(A.liq, fr * 256, 5 * 128, 256, 128, x, y, 256, 128);
    if (this.hq && this.caustics) { g.globalAlpha = 1; this.caustics(); } g.restore(); g.globalAlpha = 1;
    g.lineJoin = 'round'; for (const [off, w, al] of [[0, 5, 0.75], [5 + Math.sin(t * 1.1) * 3, 2, 0.5], [14 + Math.sin(t * 0.9 + 1) * 4, 1.5, 0.3]]) { line(off); g.globalAlpha = al; g.strokeStyle = '#eefcff'; g.lineWidth = w; g.stroke(); }
    g.lineWidth = 1.5; for (const p of list) { if (!p.i || p.k === 'd' || p.gone || p.x < edgeAt(n, lv, p.y, t)) continue; const [a, b] = iso(p.x, p.y), X = a - cx, Y = b - cy; if (X < -40 || X > this.W + 40 || Y < -20 || Y > this.H + 40) continue; const r = 9 + ((t * 9 + p.i * 3) % 9); g.globalAlpha = 0.8 * (1 - (r - 9) / 9); g.beginPath(); g.ellipse(X, Y, r * 1.5, r * 0.75, 0, 0, 6.3); g.stroke(); } g.globalAlpha = 1;
};
export const tideGame = {
  tideTick() { // once a frame: how high it stands, and a word when it turns
    const r = this.r; if (!agreed(this.mapId, this.ext && this.ext.tale) || this.stage) { r.tideLv = 0; this.tideWas = null; return; } const lv = r.tideLv = tideAt(timeOfDay(r.clock || 0)), in_ = lv > 0.01; if (this.tideWas != null && in_ !== this.tideWas) { this.ui.toast(in_ ? 'The tide is coming in.' : 'The tide has gone out. It says that it will be back.', 'info'); sfx('whale', 0.3); } this.tideWas = in_;
  },
};
