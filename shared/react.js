// Reactions. An element leaves its trace on a monster for a few seconds; a different element on top of it sets something off.
// Fifteen pairs of elements, and two for those who would rather use an axe. Fellows, creatures and other players all count.
import { mood } from './fellows.js';

let count = () => {}; export const useReactCount = (f) => { count = f; }; // from systems.js, which would otherwise come along into the browser
const R = (a, b, name, mult, say, o = {}) => ({ a, b, name, mult, say, ...o });
export const REACT = {
  steam: R('fire', 'frost', 'Steam', 1.1, 'A cloud bursts out of it. Everything near is scalded, and cannot see.', { r: 2.2, st: ['blind', 3] }),
  overload: R('fire', 'volt', 'Overload', 1.7, 'It goes bang.', { r: 2.4 }),
  glass: R('fire', 'terra', 'Glass', 1.3, 'The ground turns to glass around its feet, and they stay there.', { st: ['root', 2.5] }),
  sunspot: R('fire', 'light', 'Sunspot', 0.9, 'A small sun. Everything near is on fire.', { r: 2.6, st: ['burn', 4] }),
  blackflame: R('fire', 'void', 'Black Flame', 2.7, 'A fire that burns what is not there, and then what is.'),
  barewire: R('frost', 'volt', 'Bare Wire', 1.2, 'The cold lets the current through. For a while, everything hurts it more.', { st: ['mark', 4] }),
  permafrost: R('frost', 'terra', 'Permafrost', 0.9, 'Freezes it, from the feet up.', { st: ['freeze', 2] }),
  prism: R('frost', 'light', 'Prism', 1.2, 'The light breaks, and the pieces look for somebody else.', { chain: 4 }),
  deepcold: R('frost', 'void', 'Deep Cold', 1, 'Everything near slows down.', { r: 3, st: ['slow', 4] }),
  grounded: R('volt', 'terra', 'Grounded', 1.2, 'All of it goes down through the boots. Stuns.', { st: ['stun', 1.2] }),
  daybreak: R('volt', 'light', 'Daybreak', 1.1, 'Lightning that has seen the morning. It jumps to five others.', { chain: 5 }),
  blackout: R('volt', 'void', 'Blackout', 1.2, 'The lights go out, and the power goes to you: a little SP.', { sp: 5 }),
  bloom: R('terra', 'light', 'Bloom', 0.8, 'Something grows. It heals you and whoever is with you.', { heal: 3.5 }),
  rot: R('terra', 'void', 'Rot', 0.9, 'It spreads. Everything near is poisoned.', { r: 2.5, st: ['poison', 5] }),
  eclipse: R('light', 'void', 'Eclipse', 3, 'One great blow, from both sides at once.'),
  shatter: R('ice', 'steel', 'Shatter', 2, 'Hit something frozen with a skill that has no element, and it goes everywhere.', { r: 1.8 }),
  fester: R('bleeding', 'poison', 'Fester', 2.5, 'Something that bleeds and is poisoned as well does not have a good time.'),
};
export const REACT_IDS = Object.keys(REACT), PAIR = Object.create(null);
for (const k of REACT_IDS) { const q = REACT[k]; (PAIR[q.a] = PAIR[q.a] || Object.create(null))[q.b] = k; (PAIR[q.b] = PAIR[q.b] || Object.create(null))[q.a] = k; }
export const reacts = (a, b) => (a && b && PAIR[a] && PAIR[a][b]) || '';
export const TRACE = 5, REST = 2.5, GAP = 0.35, LEAVES = { burn: 'fire', freeze: 'frost', poison: 'terra' };
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), who = (a) => (a && a.k === 's' ? a.owner : a && a.k === 'p' ? a : null), on = (b, now) => (b.tr && b.tr.until > now ? b.tr.el : '');

function leave(w, b, el, p) { const now = w.now, was = on(b, now), t = b.tr; b.tr = { el, until: now + TRACE, by: p }; if (was !== el || t.told < now - 1.5) { b.tr.told = now; b.z.near(b, { t: 'tr', i: b.id, el, ms: TRACE * 1000 }); } else b.tr.told = t.told; }
// after a blow that landed. x: { el, mag, k, frozen }
export function touch(w, a, b, x) {
  const p = who(a); if (!p || p.k !== 'p' || b.k !== 'm' || b.stone || b.side) return; const now = w.now, el = x.el, was = on(b, now);
  if (el === 'neutral') { if (x.frozen && x.k && !x.mag && ready(p, b, now)) go(w, a, p, b, 'shatter'); return; }
  const id = was && was !== el && reacts(was, el); if (id && ready(p, b, now)) { const by = b.tr.by; b.tr = null; go(w, a, p, b, id, by !== p && by); } else if (b.hp > 0) leave(w, b, el, p);
}
// after a new affliction
export function ail(w, a, b, k) {
  const p = who(a); if (!p || b.k !== 'm' || b.hp <= 0 || b.stone || b.side || w.reacting) return; if ((k === 'bleed' && b.st.poison) || (k === 'poison' && b.st.bleed)) { if (ready(p, b, w.now)) { w.cure(b, 'bleed'); w.cure(b, 'poison'); go(w, a, p, b, 'fester'); } return; }
  const el = LEAVES[k]; if (el && !on(b, w.now)) leave(w, b, el, p);
}
const ready = (p, b, now) => !((b.reAt || 0) > now) && !((p.reAt || 0) > now);
function go(w, a, p, b, id, mate = null) {
  if (w.reacting) return; const Q = REACT[id], z = b.z, now = w.now, mag = p.D.matk > p.D.atk; b.reAt = now + REST; p.reAt = now + GAP; w.reacting = true;
  try {
    const all = Q.r ? w.targets(p, b.x, b.y, Q.r) : Q.chain ? w.targets(p, b.x, b.y, 5).filter((e) => e !== b).sort((u, v) => dist(u, b) - dist(v, b)).slice(0, Q.chain) : [], L = b.hp > 0 && !b.dead ? [b, ...all.filter((e) => e !== b)] : all;
    z.near(b, { t: 're', i: b.id, k: id, x: +b.x.toFixed(2), y: +b.y.toFixed(2), ...(Q.r ? { r: Q.r } : {}), ...(Q.chain ? { to: all.map((e) => [+e.x.toFixed(2), +e.y.toFixed(2)]) } : {}), o: p.id, ...(mate ? { m: mate.id } : {}) });
    const K = Q.mult * (0.8 + p.c.level / 55) * (mate ? 1.25 : 1); for (const e of L.slice(0, 8)) { if (e.hp <= 0 || e.dead) continue; w.strike(p, e, { mult: e === b ? K : K * 0.7, mag, sure: true, el: 'neutral', relic: true, k: 're' }); if (Q.st && e.hp > 0 && !e.dead) w.afflict(e, Q.st[0], Q.st[1], p); }
    if (Q.sp) { p.sp = Math.min(p.D.spMax, p.sp + p.D.spMax * Q.sp / 100); p.meHp(); }; if (Q.heal) for (const q of w.allies(p)) q.heal(q.hpMax * Q.heal / 100);
  } finally { w.reacting = false; }
  for (const q of mate && mate.c && !mate.gone ? [p, mate] : [p]) { const X = q.c.x2, rx = (X.rx = X.rx || {}); rx[id] = (rx[id] || 0) + 1; count(q, 'react'); mood(q, 'react', rx[id] === 1 ? 0.7 : 0.03); if (rx[id] === 1) { count(q, 'reactKinds', Object.keys(rx).length, true); q.send({ t: 'rx', k: id, n: Object.keys(rx).length }); q.dirty = true; } }
}
