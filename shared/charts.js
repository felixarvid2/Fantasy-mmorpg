// Treasure charts: a torn scrap of somebody else's map. Find the place, dig, and deal with whatever is down there.
import { MAPS } from './maps.js';
import { ITEMS, gearDropPool } from './items.js';
import { MOBS } from './monsters.js';
import { count } from './systems.js';
import { makeElite } from './systems.js';

const pick = (a) => a[Math.floor(Math.random() * a.length)], int = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
export const MARK = 2.1; // how close to the cross a hole has to be
// who drew it, and what they scribbled on the back. `t` is how much they had to hide.
export const HANDS = [
  ['Nobody signed this', ['Do NOT tell Marlow.', 'If I am dead, it is still mine.', 'Twelve steps from the thing that looks like a duck.', 'I will know it when I see it. I hope.', 'Past Me: thank you. Future Me: bring a spoon.']],
  ['Drawn by One-Boot Hester', ['I buried the other boot here as well.', 'Paid the crew. Did not pay the crew ENOUGH.', 'They will never look here. It is a stupid place.', 'If the ground hums, dig faster.']],
  ['The Quartermaster\'s own copy', ['Item 1: gold. Item 2: a second lot of gold. Item 3: bees (?)', 'Signed for in triplicate. The other two are lies.', 'Whoever digs here owes me one shovel.', 'I counted it twice. I cried once.']],
];
export const GHOSTS = [
  ['ghostlord', 'Somebody Who Is Late for Something', 'Ah. You found it. I have been standing here for two hundred years, trying to remember why.', 'I was going to buy a boat with that. I cannot swim. It was going to be a very careful boat.'],
  ['ghostlady', 'Hester, Both Boots', 'That is MINE. Oh, go on. What would I do with it? I go straight through shops.', 'I should have liked to spend it on something stupid. I was always so sensible. Look where it got me.'],
  ['oldhand', 'A Sailor, Mostly', 'You will want to know how I died. Everyone asks. It was a sandwich. Take your treasure.', 'There was a girl in Haven who played the violin. I buried this so that I could come back rich. I should just have come back.'],
];
const open = (d, k) => d.lv && !d.inst && !d.pvp && k !== 'keep';
function place(w, p, not = '') { // somewhere the digger has been, about as dangerous as they can take
  const L = p.c.level, all = p.c.visited.filter((k) => MAPS[k] && open(MAPS[k], k) && MAPS[k].lv[0] <= L + 3), ks = (all.length > 1 ? all.filter((k) => k !== not) : all).sort((a, b) => Math.abs(MAPS[a].lv[0] - L) - Math.abs(MAPS[b].lv[0] - L)).slice(0, 5), map = ks.length ? pick(ks) : 'meadow', z = w.zones[map];
  let s = null; for (let i = 0; i < 30; i++) { s = z.randomSpot(8); const B = z.m.bossAt; if ((!B || Math.hypot(B.x - s[0], B.y - s[1]) > 10) && Math.hypot(s[0] - p.x, s[1] - p.y) > (p.z === z ? 14 : 0)) break; } return { map, x: +s[0].toFixed(1), y: +s[1].toFixed(1) };
}
export function readChart(w, p) { // unrolls one from the bag
  const x = p.c.x2; if (x.chart) return p.note('You are already following a chart. One at a time.', 'info'); p.take('chart', 1); const L = p.c.level, t = Math.random() < 0.12 + L * 0.002 ? 2 : Math.random() < 0.45 ? 1 : 0;
  x.chart = { ...place(w, p), t, s: 0, of: [0, 1, 2][t], j: Math.floor(Math.random() * 1000), q: int(0, HANDS[t][1].length - 1), n: 0 }; p.bag(); tellChart(p, 1);
}
export function tellChart(p, show = 0, o = {}) { const C = p.c.x2.chart; p.send({ t: 'chart', c: C ? { ...C } : null, show, ...o }); }
export function chartDrop(p, m) { if (m.rift || m.spire || m.raid || p.c.level < 5 || !m.z || m.z.inst) return; if (Math.random() < (m.boss ? 0.35 : m.elite ? 0.07 : 0.004) && p.give({ id: 'chart', n: 1 })) { p.send({ t: 'got', it: 'chart', n: 1 }); p.bag(); if (!p.c.x2.cnt.dug) p.note('A torn piece of a map. Use it from your bag to see what it shows.', 'good'); } }

// what is in the hole. `k` scales it: 0 small, 1 fair, 2 a proper hoard
function hoard(w, p, k, share = 1) {
  const L = p.c.level, got = [], add = (id, n) => { if (n > 0 && p.give({ id, n })) got.push([id, n]); }, cr = Math.round((L * 90 + 300) * (1 + k * 1.1) * share * (0.85 + Math.random() * 0.4)); p.c.cr += cr; got.push(['credits', cr]);
  add('pearl', k + (Math.random() < 0.5 ? 1 : 0)); add(L < 20 ? 'potion_m' : L < 45 ? 'potion_l' : 'potion_x', int(3, 5 + k * 2)); add(pick(['clover', 'tonic', 'elixir']), 1 + (k > 1)); if (share >= 1) { if (Math.random() < 0.35 + k * 0.3) add(L < 25 ? 'staralloy' : pick(['staralloy', 'aetherore', 'dreamsilk']), 1 + k); if (k > 1) add(pick(['starcore', 'runeshard', 'riftshard']), 1); }
  if (share >= 1 && Math.random() < 0.3 + k * 0.35) { const P = gearDropPool({ level: L }), it = P && P.length ? w.roll(pick(P).id || pick(P), 0.5) : null; if (it && ITEMS[it.id] && p.give(it)) got.push([it.id, 1]); }
  if (share >= 1 && Math.random() < 0.04 + k * 0.05) { const c = pick(['cos_pirate', 'cos_goldbug', 'egg_magpie'].filter((q) => ITEMS[q])); if (ITEMS[c].kind === 'gear') { const it = w.roll(c, 0); if (p.give(it)) got.push([c, 1]); } else add(c, 1); }
  for (const [it, n] of got) if (it !== 'credits') p.send({ t: 'got', it, n }); p.gain(L * L * 14 * (1 + k) * w.xpRate * share, L * L * 10 * (1 + k) * w.xpRate * share); p.bag(); return got;
}
function finish(w, p, k, share, say) { const got = hoard(w, p, k, share); p.c.x2.chart = null; count(p, 'dug'); if (k > 1) count(p, 'hoards'); p.z.near(p, { t: 'fx', k: 'level', i: p.id, b: 0, x: p.x, y: p.y }); tellChart(p, 1, { got, m: say }); }
export function digUp(w, p) { // the shovel has stopped
  const C = p.c.x2.chart; if (!C) return; const D = p.z.map === C.map && !p.z.inst ? Math.hypot(p.x - C.x, p.y - C.y) : 99; if (D > MARK) { C.n++; const was = C.last; C.last = D; const m = D > 40 ? 'Worms. Not even interesting ones.' : D > 14 ? `Nothing but roots.${was < 90 ? (D < was - 1 ? ' But it is warmer than last time.' : D > was + 1 ? ' Colder than last time.' : '') : ' Not here.'}` : D > 5 ? 'The soil is loose. Somebody else has dug here, and given up.' : '"Tonk." No, that was a stone. But you are very close.'; p.note(m, D < 14 ? 'good' : 'info'); return tellChart(p); }
  if (C.s < C.of) { const next = place(w, p, C.map); Object.assign(C, next, { s: C.s + 1, j: C.j + 7, q: (C.q + 1) % HANDS[C.t][1].length, n: 0, last: null }); return tellChart(p, 1, { m: pick(['A bottle. In the bottle there is another chart. Of COURSE there is.', 'A very small box. It holds half a biscuit, and another map.', 'A note: "Ha ha." On the back, a second cross.']) }); }
  const r = Math.random(); if (r < 0.2) { const G = int(0, GHOSTS.length - 1); C.g = G; return tellChart(p, 1, { ghost: G }); }
  if (r < 0.62) { // it was not alone down there
    const L = p.c.level, mim = r < 0.38, kind = mim ? 'cratemimic' : pick(Object.keys(p.z.def.mobs).filter((k) => !MOBS[k].boss)) || 'cratemimic', [x, y] = p.z.freeSpot(p.x, p.y, 1.8), m = p.z.spawnMob(kind, x, y, { lvl: Math.max(5, Math.min(L + 1, 75)), once: true, tgt: p }); makeElite(m); if (!mim) m.hp = m.hpMax = Math.floor(m.hpMax * 0.7); m.hoard = p.c.name; m.M = { ...m.M, name: mim ? 'The Chest' : `Somebody's Guard ${MOBS[kind].name}` }; C.w = 1; p.z.near(p, { t: 'fx', k: 'slam', i: 0, b: 0, x, y, r: 1.6, el: 'terra' });
    return p.note(mim ? 'It is a chest! It has got a lock, and a lid, and TEETH.' : 'Whoever buried it left somebody to look after it.', 'bad');
  }
  finish(w, p, C.t, 1, pick(['The lid comes up with a groan. It has been waiting to do that.', 'It is heavier than you are. That is a good sign.', 'It is all there. Even the bees. (They were a drawing of bees.)']));
}
export function hoardKill(w, m) { const p = w.players.get(m.hoard.toLowerCase()); if (!p || !p.c.x2.chart || p.dead || p.z !== m.z) return; finish(w, p, p.c.x2.chart.t, 1, m.M.name === 'The Chest' ? 'It coughs up everything that it ever swallowed. You take the parts that shine.' : 'It was only doing its job. You do yours.'); }

export const CHART_OPS = {
  chart(p, m, now) {
    const C = p.c.x2.chart; if (!C) return tellChart(p); if (m.a === 'see') return tellChart(p); if (m.a === 'drop') { p.c.x2.chart = null; p.note('You let the wind have it.', 'info'); return tellChart(p); }
    if (m.a === 'ghost' && C.g != null) { const c = int(0, 0) + (m.c === 1 ? 1 : m.c === 2 ? 2 : 0); C.g = null; if (c === 0) return finish(p.w, p, C.t, 1, 'They watch you fill your pockets. "Spend it on something stupid," they say. "Promise me."'); if (c === 1) { p.give({ id: 'clover', n: 2 }); p.send({ t: 'got', it: 'clover', n: 2 }); count(p, 'graves'); return finish(p.w, p, C.t, 0.6, 'You put half of it back, and you pat the earth flat. Something lets go of your shoulder that you did not know was there. It felt like luck.'); } count(p, 'graves'); return finish(p.w, p, Math.min(2, C.t + (Math.random() < 0.5 ? 1 : 0)), 1, 'You sit down on the edge of the hole, and they tell you all of it. It takes until dark. "There is a false bottom," they say at the end. "I never told anybody that."'); }
    if (m.a !== 'dig' || C.g != null) return; if (p.lock || p.dead || p.z.stage || p.trade || p.shop || p.glide || p.dig || p.mount || p.w.stuck(p)) return p.mount ? p.note('Not from up there.', 'info') : undefined; if (p.z.def.lv == null) return p.note('Not in the street. People have to walk here.', 'info'); if ([...p.z.mobs].some((q) => q.hoard === p.c.name)) return p.note('First, the one with the teeth.', 'info');
    p.path && p.w.halt(p); p.sit && p.setSit(false); p.dig = now + 2.2; p.tgt = null; p.intent = null; p.z.near(p, { t: 'dig', i: p.id, ms: 2200 });
  },
};
export function tickDig(w, p, now) { if (p.path || p.dead || p.castNow || w.stuck(p)) { p.dig = 0; p.z.near(p, { t: 'dig', i: p.id, ms: 0 }); return; } if (now >= p.dig) { p.dig = 0; digUp(w, p); } }
