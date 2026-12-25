// Rockets. A show is a list of [step, lane, flower, ...]: 32 steps, three lanes, and every flower that has ever stood in bloom in your garden goes up as a firework.
// In the save: x2.rk = { s: up to three shows of one's own }
import { FLOWERS, isFlower, flower } from './garden.js';
import { timeOfDay } from './sky.js';

export const STEPS = 32, LANES = 3, STEP = 0.4, SHOWS = 3, ROCKET = 5;
export const known = (g) => { const L = []; for (let id = 0; id < FLOWERS; id++) if ((id < 48 && (id & 7) < 4) || (g && g.k.includes(id))) L.push(id); return L; }; // everybody may use the six simple kinds in white, red, yellow and blue
export const canFire = (id, g) => isFlower(id) && ((id < 48 && (id & 7) < 4) || !!(g && g.k.includes(id)));
export function cleanShow(p, g) { // any list at all in, a show out
  if (!Array.isArray(p)) return []; const seen = new Set(), L = []; for (let i = 0; i + 2 < p.length && i < STEPS * LANES * 3; i += 3) { const [t, l, id] = p.slice(i, i + 3), k = t * LANES + l; if (!Number.isInteger(t) || t < 0 || t >= STEPS || !Number.isInteger(l) || l < 0 || l >= LANES || seen.has(k) || !canFire(id, g)) continue; seen.add(k); L.push([k, t, l, id]); }
  return L.sort((a, b) => a[0] - b[0]).flatMap((q) => q.slice(1));
}
export function cleanRockets(x) { const r = x.rk; if (!r) return; if (typeof r !== 'object' || Array.isArray(r)) { delete x.rk; return; } x.rk = { s: Array.from({ length: SHOWS }, (_, i) => cleanShow(Array.isArray(r.s) ? r.s[i] : [], x.gar)) }; }

const rand = (n) => { let s = (n * 2654435761) >>> 0 || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; };
export function makeShow(seed, big, only) { // one that Fuse Wetherby has put together. It has got a beginning, a middle, and a great deal of end
  const r = rand(seed), L = [], pick = (a) => a[Math.floor(r() * a.length)], kinds = only || [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], a = pick(kinds), b = pick(kinds), c1 = 1 + Math.floor(r() * 6), c2 = 1 + Math.floor(r() * 6), id = (k, c) => { const q = flower(k, c); return only && !only.includes(q >> 3) ? flower(0, 2) : q; }, put = (t, l, k, c) => L.push(t, l, id(k, c));
  put(0, 1, a, c1); for (let t = 3; t < 12; t += 3) { put(t, 0, a, c1); put(t + 1, 2, b, c2); } put(12, 1, kinds.includes(1) ? 1 : a, 2); for (let t = 15; t < 24; t += 2) put(t, (t >> 1) % 3, t % 4 === 1 ? a : b, t % 4 === 1 ? c2 : 7);
  for (let t = 26; t < STEPS; t += big ? 1 : 2) for (let l = 0; l < LANES; l++) if (big || r() < 0.75) put(t, l, pick(kinds), 1 + Math.floor(r() * 7)); return L;
}
export const isNewYear = (d) => (d.getMonth() === 11 && d.getDate() === 31) || (d.getMonth() === 0 && d.getDate() === 1);
export const MORTARS = [36.5, 29.5]; // where they go up in Haven
// what happens over the square at this very second: nothing, a number to shout, a show, or THE show
export function dueAt(d) {
  const m = d.getMinutes(), s = d.getSeconds(), h = d.getHours(); if (!isNewYear(d)) return null; if (d.getMonth() === 11 && h === 23 && m === 59 && s >= 50) return { cd: 60 - s }; if (h === 0 && m === 0 && s < 3 && d.getMonth() === 0) return { grand: String(d.getFullYear()), key: `g${d.getFullYear()}` }; if (d.getMonth() === 11 && h === 23 && m >= 50) return null;
  return m % 10 === 0 && s < 5 && !(h === 0 && m === 0) ? { show: 1, key: `${d.getDate()}:${h}:${m}` } : null;
}
export const nextShow = (d) => { if (!isNewYear(d)) return -1; const m = d.getMinutes(); return d.getMonth() === 11 && d.getHours() === 23 && m >= 40 ? 60 - m : 10 - (m % 10); };
const send = (z, o) => { for (const p of z.players) p.send({ t: 'rk', x: MORTARS[0], y: MORTARS[1], ...o }); };
export function tickRockets(w, d = new Date()) { // once a second
  const z = w.zones.haven; if (!z || !z.players.size) return; const q = dueAt(d); if (q) {
    if (q.cd) { if (w.rkCd !== q.cd) { w.rkCd = q.cd; send(z, { cd: q.cd }); } return; } if (w.rkKey === q.key) return; w.rkKey = q.key; const seed = d.getDate() * 1440 + d.getHours() * 60 + d.getMinutes();
    if (q.grand) { send(z, { p: makeShow(seed, true), tx: q.grand, grand: 1 }); setAfter(w, 15, () => send(z, { p: makeShow(seed + 1, true), grand: 2 })); for (const p of z.players) count(p, 'rkMidnight', 1, true); } else send(z, { p: makeShow(seed), by: 'Fuse Wetherby' }); return;
  }
  if (w.season !== 'winter' || isNewYear(d)) return; const t = timeOfDay(w.now), n = Math.floor(w.now / 1440 + 0.36); if (t > 0.9 && t < 0.92 && w.rkNight !== n) { w.rkNight = n; send(z, { p: makeShow(n + 7, false, [0, 1, 2, 3, 4, 5]), by: 'Fuse Wetherby' }); }
}
const setAfter = (w, s, f) => { (w.rkLater ||= []).push([w.now + s, f]); };
export function laterRockets(w) { if (w.rkLater) w.rkLater = w.rkLater.filter(([t, f]) => t > w.now || (f(), false)); }
let count = () => {}; export const useRocketCount = (f) => { count = f; };
export const openSky = (z) => !z.stage && (!!z.vil || (!z.inst && ['town', 'field'].includes(z.def.kind)));
export const tellRockets = (p, o) => p.send({ t: 'rks', s: (p.c.x2.rk && p.c.x2.rk.s) || [], ...o });
export const ROCKET_OPS = {
  rk(p, m) {
    const x = p.c.x2, w = p.w; if (m.a === 'state') return tellRockets(p); const L = cleanShow(m.p, x.gar);
    if (m.a === 'save') { const i = m.n; if (!Number.isInteger(i) || i < 0 || i >= SHOWS) return; if (!x.rk) x.rk = { s: Array.from({ length: SHOWS }, () => []) }; x.rk.s[i] = L; return tellRockets(p, { saved: 1 }); }
    if (m.a !== 'fire' || p.dead || p.lock || !p.z) return; if (!L.length) return p.note('There is nothing in it yet.', 'warn'); if (!openSky(p.z)) return p.note('Not under a roof. Fuse Wetherby was very clear about roofs.', 'warn'); if (w.now - p.lastHit < 4) return p.note('Not in the middle of a fight.', 'warn');
    const long = 6 + (L[L.length - 3] + 1) * STEP; if (w.now < (p.rkAt || 0)) return p.note(`The tubes are still hot. ${Math.ceil(p.rkAt - w.now)} seconds.`, 'info'); if (w.now < (p.z.rkAt || 0)) return p.note('Somebody else is in the middle of a show. Look up!', 'info'); const cost = (L.length / 3) * ROCKET; if (p.c.cr < cost) return p.note('Not enough credits.', 'warn');
    p.c.cr -= cost; p.rkAt = w.now + long + 8; p.z.rkAt = w.now + long - 3; p.me(); for (const q of p.z.players) q.send({ t: 'rk', x: p.x - 2, y: p.y - 2, p: L, by: p.c.name, ...(m.sign ? { tx: p.c.name } : {}) }); count(p, 'rkShows'); if (L.length >= 90) count(p, 'rkBig', 1, true);
  },
};
