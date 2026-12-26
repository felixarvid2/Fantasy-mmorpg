// Duels: two heroes, one flag and a ring of grass. Nobody dies, nobody loses anything, and everything is put back afterwards.
import { damage, hitChance } from './formulas.js';
import { count, sendExt } from './systems.js';
const MIND = 0.4, EDGE = { vanguard: [0.78, 0.7], arcanist: [1.7, 1.7], strider: [1.52, 0.95], shade: [1.28, 0.64], acolyte: [2.1, 1], tinker: [1.02, 0.61], minstrel: [1.18, 1], caller: [1.12, 1.16], gunner: [1, 1], summoner: [1, 1], changer: [1, 1], novice: [1, 1] }; // by road; set from a few hundred fights between computer-run heroes
export const RING = 9, LONG = 150, COUNT = 4, EVEN = 3; // reach of the ring, seconds, the count, levels apart before it is evened out
const far = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), one = (l) => l[Math.floor(Math.random() * l.length)];
const YES = ['Right. Mind the flowers.', 'I have been waiting ALL DAY.', 'Oh! Yes! Let me put my sandwich down.', 'Fine. But if I cry, you did not see it.', 'You are on. No biting.'], WON = ['Ha! ...I mean, good fight.', 'I WON? I won!', 'Again? No? Good.', 'That was the wrong end of my weapon, even.'], LOST = ['Ow. Fair.', 'I slipped. We all saw it.', 'You are good at this.', 'I would like my sandwich back now.', 'One more! ...No. Actually, no.'], CROWD = ['Ooooh!', 'My money was on the other one.', 'I saw that!', 'Is it over?', 'Lovely footwork.'];
export const duelists = (a, b) => !!(a.duel && a.duel === b.duel && a.duel.on && a !== b);
const FIRST = { vanguard: 1.2, arcanist: 1.6, strider: 1, shade: 0.92, acolyte: 0.82, tinker: 0.55, minstrel: 1.75, caller: 1.08, gunner: 1, summoner: 1, changer: 1, novice: 1 }; // before the roads divide, and whenever the levels are evened out
const edge = (p) => (p.c.tier > 1 && !p.duel.even ? EDGE[p.c.line][p.c.br || 0] : FIRST[p.c.line]);
export const duelScale = (a, b) => { const p = a.k === 's' ? a.owner : a; return duelists(p, b) ? p.duel.f.get(p) * (a.k === 's' ? 0.45 : 1) : 0.45; }; // blows between players are softer than those that monsters get
const free = (p) => !(p.gone || p.dead || p.duel || p.trade || p.shop || p.cup || p.lock || p.glide || p.gig || (p.nines && !p.nines.over) || p.z.inst || p.z.stage || p.z.keep || p.z.def.pvp || p.z.map === 'derby') && p.w.now - p.lastHit > 4;
const seen = (D, m) => { for (const p of D.z.players) if (Math.hypot(p.x - D.x, p.y - D.y) < 24 || p === D.a || p === D.b) p.send(m); };
const talk = (p, l) => p.z.near(p, { t: 'say', i: p.id, m: one(l) });
// how much softer a blow from p to q has to be, for a fight between the two to take about that many seconds
export function pace(p, q, sec) { const T = { ...q.D, el: 'neutral', race: 'humanoid', hp: q.hpMax }, hand = damage(p.D, T, { rnd: () => 0.5 }) * p.D.aps * hitChance(p.D.hit, q.D.flee), mind = damage(p.D, T, { mag: true, mult: 1.8, rnd: () => 0.5 }) * MIND; return FIRST[p.c.line] * q.hpMax / (sec * Math.max(1, hand, mind)); }
export function startDuel(w, a, b, done, long = LONG) { // done: for whoever keeps the score

  const D = { a, b, z: a.z, x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, t: w.now + COUNT, on: false, done, long, share: new Map(), f: new Map(), was: new Map(), out: new Map(), even: Math.abs(a.c.level - b.c.level) > EVEN };
  for (const [p, q] of [[a, b], [b, a]]) {
    p.duel = D; w.halt(p); p.tgt = null; p.intent = null; p.endTrade(); if (p.mount) p.recv({ t: 'mount' }); if (p.sit) p.setSit(false); D.was.set(p, [p.hp, p.sp]); for (const k in p.st) w.cure(p, k);
    const T = { ...q.D, el: 'neutral', race: 'humanoid', hp: q.hpMax }, hand = damage(p.D, T, { rnd: () => 0.5 }) * p.D.aps * hitChance(p.D.hit, q.D.flee), mind = damage(p.D, T, { mag: true, mult: 1.8, rnd: () => 0.5 }) * MIND; D.f.set(p, edge(p) * q.hpMax / (17 * Math.max(1, hand, mind))); // blows or spells, whichever this hero lives by
    p.hp = p.hpMax; p.sp = p.D.spMax; p.meHp(); p.me();
  }
  if (!D.even) { const k = Math.min(D.f.get(a) / edge(a), D.f.get(b) / edge(b)); for (const p of [a, b]) D.f.set(p, k * edge(p)); } // close in level: whoever is stronger stays stronger, and only the pace is set
  D.flag = D.z.add({ id: w.nextId(), k: 'g', st1: 1, s: 'banner', x: D.x, y: D.y }); (w.duels = w.duels || new Set()).add(D); seen(D, { t: 'duel', s: 'count', a: a.id, b: b.id, an: a.c.name, bn: b.c.name, x: D.x, y: D.y, r: RING, n: COUNT, even: D.even ? 1 : 0 }); return D;
}
export function endDuel(w, D, won, why) {
  if (D.over) return; D.over = true; w.duels.delete(D); D.z.remove(D.flag); const lost = won && (won === D.a ? D.b : D.a);
  for (const p of [D.a, D.b]) { D.share.set(p, p.hp / p.hpMax); p.duel = null; if (p.gone || p.dead) continue; for (const k in p.st) w.cure(p, k); p.tgt = null; p.intent = null; w.halt(p); const [hp, sp] = D.was.get(p); p.hp = Math.max(1, Math.min(p.hpMax, hp)); p.sp = Math.min(p.D.spMax, sp); p.lastHit = w.now - 60; p.meHp(); p.me(); for (const s of [...p.z.sums]) if (s.owner === p) s.tgt = null; }
  if (won) { const X = won.c.x2, Y = lost.c.x2; X.du = X.du || [0, 0]; Y.du = Y.du || [0, 0]; if (D.on) { X.du[0]++; Y.du[1]++; if (!won.gone) { count(won, 'duels'); sendExt(won); } } }
  const names = won ? [won.c.name, lost.c.name] : ['', '']; for (const p of [D.a, D.b]) if (!p.gone) p.send({ t: 'duel', s: 'end', w: names[0], l: names[1], why, me: won ? (won === p ? 1 : -1) : 0, rec: p.c.x2.du || [0, 0] }); for (const p of D.z.players) if (p !== D.a && p !== D.b && Math.hypot(p.x - D.x, p.y - D.y) < 24) p.send({ t: 'duel', s: 'end', w: names[0], l: names[1], why });
  D.done?.(won, D); if (!won || !D.on) return; if (won.bot) { talk(won, WON); won.z.near(won, { t: 'em', i: won.id, e: 5 }); } if (lost.bot && !lost.gone && !lost.dead) { talk(lost, LOST); if (!lost.cup) { lost.duelRest = w.now + 25; lost.setSit(true); } }
  for (const q of D.z.players) if (q.bot && q !== D.a && q !== D.b && !q.shop && Math.hypot(q.x - D.x, q.y - D.y) < 13 && Math.random() < 0.6) talk(q, CROWD);
}
export const duelOff = (p, why) => { if (p.duel) endDuel(p.w, p.duel, p.duel.a === p ? p.duel.b : p.duel.a, why); }; // walked off, warped away, went home
export function duelBlow(w, b, src) { // the blow that would have been the last one
  if (!src || !duelists(src, b)) return false; b.hp = 1; b.meHp(); endDuel(w, b.duel, src, 'blow'); return true;
}
export function tickDuels(w, now) { // once a second
  for (const p of w.players.values()) if (p.bot && p.dinv && now > p.dinv.at) { const v = p.dinv; p.dinv = null; if (free(p) && free(v.from) && v.from.z === p.z && far(p, v.from) < 16) { talk(p, YES); startDuel(w, v.from, p); } }
  if (!w.duels) return; for (const D of [...w.duels]) {
    if (!D.on) { if (now >= D.t) { D.on = true; D.t = now + D.long; seen(D, { t: 'duel', s: 'go', a: D.a.id, b: D.b.id, n: D.long }); } continue; }
    if (now > D.t) { endDuel(w, D, null, 'time'); continue; }
    for (const p of [D.a, D.b]) { if (Math.hypot(p.x - D.x, p.y - D.y) <= RING + 0.5) { D.out.delete(p); continue; } const n = (D.out.get(p) || 0) + 1; D.out.set(p, n); if (n > 4) { duelOff(p, 'left'); break; } p.note(`Back into the ring! ${5 - n}`, 'warn'); }
  }
}
export const DUEL_OPS = {
  duel(p, m) {
    const w = p.w; if (m.a === 'yield') return void (p.duel && duelOff(p, 'yield')); if (p.duel) return;
    if (m.a === 'ask') {
      const q = w.players.get(String(m.n || '').toLowerCase()); if (!q || q === p || q.z !== p.z || far(p, q) > 14) return p.note('They are too far away for that.', 'warn'); if (!free(p)) return p.note('Not here, or not just now.', 'warn'); if (!free(q) || (q.duelRest || 0) > w.now) return p.note(`${q.c.name} cannot fight right now.`, 'warn');
      if (w.now - (p.duelAsk || -9) < 3) return; p.duelAsk = w.now; q.dinv = { from: p, t: w.now + 30, at: w.now + 1 }; if (!q.bot) q.send({ t: 'dinv', n: p.c.name, lv: p.c.level }); return p.note(`${q.c.name}? A duel?`);
    }
    if (m.a === 'accept') { const v = p.dinv; p.dinv = null; if (!v || v.t < w.now || v.from.z !== p.z || far(p, v.from) > 16 || !free(p) || !free(v.from)) return p.note('The moment has passed.', 'info'); startDuel(w, v.from, p); }
  },
};
export function duelThink(w, p) { // what a computer-run hero does about it; true while it is busy
  const D = p.duel; if (!D) return false; const q = D.a === p ? D.b : D.a; if (!D.on) { w.halt(p); return true; } if (p.tgt !== q) p.recv({ t: 'atk', id: q.id }); return q;
}
