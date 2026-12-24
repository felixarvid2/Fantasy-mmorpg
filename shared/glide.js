// Wind pads. Step on one and a gust takes you to its partner across the clouds; nothing can reach you on the way.
import { count } from './systems.js';

const SPEED = 9.5;
export function tickGlide(w, p, now) {
  const G = p.glide;
  if (G) {
    const f = Math.min(1, (now - G.t0) / G.d); p.x = G.x0 + (G.x1 - G.x0) * f; p.y = G.y0 + (G.y1 - G.y0) * f; if (f < 1) return true;
    p.glide = null; p.lock = false; p.grace = now + 2; p.padOff = G.to; w.warpTo(p, p.x, p.y); return false;
  }
  const P = p.z.m.pads; if (!P || p.z.stage) return false; const i = P.findIndex((q) => Math.hypot(q.x + 0.5 - p.x, q.y + 0.5 - p.y) < 0.8);
  if (p.padOff != null) { const q = P[p.padOff]; if (!q || Math.hypot(q.x + 0.5 - p.x, q.y + 0.5 - p.y) > 1.5) p.padOff = null; return false; }
  if (i < 0 || p.dead || p.lock || p.castNow || p.trade || p.shop || w.stuck(p)) return false; const b = P[P[i].to], x1 = b.x + 0.5, y1 = b.y + 0.5, d = Math.max(1.8, Math.hypot(x1 - p.x, y1 - p.y) / SPEED);
  Object.assign(p, { path: null, tgt: null, intent: null, lock: true, grace: now + d + 2, sit: false, glide: { x0: p.x, y0: p.y, x1, y1, t0: now, d, to: P[i].to } }); for (const m of p.z.mobs) if (m.tgt === p) { m.tgt = null; m.back = true; }
  count(p, 'glides'); p.z.near(p, { t: 'glide', i: p.id, x: +p.x.toFixed(2), y: +p.y.toFixed(2), x1, y1, d: +d.toFixed(2) }); return true;
}
