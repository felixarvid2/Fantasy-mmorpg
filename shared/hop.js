// Jumping aside. Everybody can, from the first day, and nothing hits you while you are in the air. A jump at the very last moment,
// out of something that was about to land on you, is worth more: for a little while you hit harder, and you can jump again sooner.
import { walkable } from './maps.js';
import { count, endWork, unmount } from './systems.js';

export const HOP = { far: 2.7, every: 3.2, air: 0.24, safe: 0.5, again: 1.4, gain: 4, more: 20 };
const r2 = (v) => +v.toFixed(2);

// Everything that is drawn on the ground is written down here, so that a jump knows what it was a jump out of.
export function noteRed(z, w, m) {
  const g = { x: m.x, y: m.y, r: m.r, a: m.w ? m.a : null, w: m.w || 0, i: m.i || 0, t: w.now + (m.ms || 0) / 1000 }, L = z.reds = (z.reds || []).filter((q) => q.t > w.now); if (L.length < 60) L.push(g);
  for (const p of z.players) if (p.bot && z.later && covers(g, p.x, p.y) && Math.random() < 0.4) z.later.push({ t: Math.max(w.now, g.t - 0.2 - Math.random() * 0.4), f: () => { if (!p.gone && p.z === z && !p.dead && covers(g, p.x, p.y)) hopAside(w, p, g.w ? g.a + Math.PI / 2 : Math.atan2(p.y - g.y, p.x - g.x)); } });
}
export function covers(g, x, y) { const dx = x - g.x, dy = y - g.y; if (g.w) { const c = Math.cos(g.a), s = Math.sin(g.a), u = dx * c + dy * s; return u > -0.3 && u <= g.r && Math.abs(dy * c - dx * s) <= g.w; } const d = Math.hypot(dx, dy); return d <= g.r && d >= g.i; }
const reach = (p, a) => { let d = 0; while (d < HOP.far && walkable(p.z.m, p.x + Math.cos(a) * (d + 0.15), p.y + Math.sin(a) * (d + 0.15))) d += 0.15; return Math.min(d, HOP.far); };

export function hopAside(w, p, a) {
  const now = w.now; if (!Number.isFinite(a) || p.dead || p.lock || p.glide || p.boat || p.duo || p.z.hold || now < (p.hopAt || 0) || w.stuck(p)) return false;
  let far = reach(p, a), to = a; if (far < 1.2) for (const q of [0.5, -0.5, 1, -1, 1.5, -1.5]) { const d = reach(p, a + q); if (d > far + 0.4) { far = d; to = a + q; } } if (far < 0.5) return false; // round the corner of whatever is in the way
  if (p.sit) p.setSit(false); endWork(p); unmount(p); p.next = null; if (p.castNow) { p.castNow = null; p.z.near(p, { t: 'castx', i: p.id }); }
  const under = (p.z.reds || []).filter((g) => g.t > now && covers(g, p.x, p.y)), nick = under.some((g) => g.t - now <= HOP.safe);
  p.path = null; p.intent = null; p.npcAt = null; p.x += Math.cos(to) * far; p.y += Math.sin(to) * far; p.movedAt = now; p.hopT = now + HOP.safe; p.hopB = now + HOP.air; p.hopAt = now + (nick ? HOP.again : HOP.every);
  p.hopWait = Math.max(0, ...under.map((g) => g.t + 0.1)); // and do not run straight back in to go on hitting it
  p.z.near(p, { t: 'dg', i: p.id, x: r2(p.x), y: r2(p.y), a: r2(to), cd: Math.round((p.hopAt - now) * 1000), ...(nick ? { n: 1 } : {}) });
  if (!p.bot) count(p, 'hops'); if (nick) { p.buff('nick', HOP.gain, { atkp: HOP.more, matkp: HOP.more }); p.sp = Math.min(p.D.spMax, p.sp + p.D.spMax * 0.05); p.meHp(); if (!p.bot) count(p, 'nicks'); } return true;
}
export const inAir = (w, p) => p.k === 'p' && (p.hopT || 0) > w.now;
export const HOP_OPS = { hop(p, m) { hopAside(p.w, p, typeof m.a === 'number' ? m.a : NaN); } };
