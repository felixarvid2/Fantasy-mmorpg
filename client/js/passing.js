// Whoever has been of help to the ones that walk will see them about: the hill goes through the meadows on its toes, the cape stands off the coast at night with its light on, and the eldest has become the view.
import { passer } from '../shared/passer.js';
import { A } from './assets.js';
import { sfx } from './audio.js';
const iso = (x, y) => [(x - y) * 32, (x + y) * 16], HI = { hill: ['GOOD MORNING, SMALL ONE.', 'I AM ON MY TOES. LOOK.', 'THERE WAS A DUCK. I WENT ROUND IT.', 'MIND THE POND. THAT WAS ME.'], cape: ['it is not too bright, is it?', 'are you lost? no? that is nice too.', 'he has put the soup on.'], old: ['...mmmm... tock...', '(The mountain is humming. It is going to rain.)', '...is that you, small one?...'] };
export function drawGiant(R, p) {
  const f = A.props[p.k], g = R.g; if (!f) return; const [a, b] = iso(p.x, p.y), X = Math.round(a - R.cx), Y = Math.round(b - R.cy), w = f[2] * p.s, hh = f[3] * p.s, x = X + f[4] * p.s, y = Y + f[5] * p.s - p.z; if (x > R.W + 200 || y > R.H + 200 || x + w < -200 || y + hh < -200) return;
  let hide = false; if (p.me && p.x + p.y > p.me.x + p.me.y) { const [q0, q1] = iso(p.me.x, p.me.y), qx = q0 - R.cx, qy = q1 - R.cy - 20; hide = qx > x && qx < x + w && qy > y && qy < y + hh; } R.giA = (R.giA ?? 1) + ((hide ? 0.4 : 1) - (R.giA ?? 1)) * 0.12;
  g.globalAlpha = 0.28 * R.giA; g.fillStyle = '#0a1020'; g.beginPath(); g.ellipse(X, Y, w * 0.4 * (1 - p.z / 60), w * 0.16, 0, 0, 6.3); g.fill(); g.globalAlpha = R.giA; g.drawImage(A.propImg, f[0], f[1], f[2], f[3], Math.round(x), Math.round(y), Math.round(w), Math.round(hh));
  if (p.steps) { const q = A.props.gi_step; if (q) for (let i = 0; i < 6; i++) g.drawImage(A.propImg, q[0], q[1], q[2], q[3], Math.round(X + 34 + i * 17), Math.round(y - 8 - i * 26), Math.round(q[2] * 0.6), Math.round(q[3] * 0.6)); }
  g.globalAlpha = 1; if (p.light != null) { R.lights.push([X, y - 6, 190, '#c9b070']); for (let i = 1; i < 6; i++) R.lights.push([X + Math.cos(p.light) * i * 95, y + 20 + Math.sin(p.light) * i * 48, 70 + i * 14, '#8a7a4c']); }
}
export const passGame = {
  passTick() { // once a frame
    const r = this.r, me = this.my; if (!me || this.stage) { r.giant = null; return; } const p = passer(this.mapId, this.ext && this.ext.tale, Date.now() / 1000, r.sky ? r.sky.night : 0); r.giant = p ? { ...p, giant: 1, me } : null; if (!p) { this.giFoot = null; this.giSaid = false; return; } const d = Math.hypot(p.x - me.x, p.y - me.y);
    if (p.foot !== this.giFoot) { if (this.giFoot != null && d < 22) { sfx('thud', 0.35 * (1 - d / 26)); if (r.fx && r.fx.shake < 3 && d < 14 && !this.calmShake) r.fx.shake = 3 * (1 - d / 16); } this.giFoot = p.foot; }
    if (d < 7 && !this.giSaid) { this.giSaid = true; const L = HI[p.who]; this.ui.toast(L[Math.floor(Math.random() * L.length)], 'info'); } if (d > 16) this.giSaid = false;
  },
};
