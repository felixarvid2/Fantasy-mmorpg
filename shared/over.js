// The Overmorrow: everything there is to do once there is nothing left to do. Lives in `x2.ov`.
//   the Cabinet   every unique item that you have ever held. Waking them, taking them apart, and what a full shelf is worth
//   the Lamp      a rank that all of it feeds
//   the Almanac   goals for today and for this week
//   the Overdue   a huge old something that turns up, somewhere, every now and then
//   grudges       whoever got the better of you remembers, gets a name, and comes back
// Unspent Days, Second Nights and the Last Minute are plays: see tales/unspent.js.
import { MOBS, MOB_IDS } from './monsters.js';
import { ITEMS, BOSS_RELIC, BOSS_COSTUME } from './items.js';
import { MAPS, walkable } from './maps.js';
import { UNIQUES, UNIQUE_IDS } from './uniques.js';
import { WAKES } from './procs.js';
import { mobXp } from './formulas.js';
import { STARS, STAR_IDS, starsOf, canLight, spent } from './stars.js';
import { trOf } from './classes.js';

const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), has = (o, k) => Object.prototype.hasOwnProperty.call(o, k), pick = (l) => l[Math.floor(Math.random() * l.length)];
const hooks = {}; export const useOver = (h) => Object.assign(hooks, h); // count, makeElite, rank and Stage come from modules that also need this one
export const OVER_LV = 65; // when Lastlight takes you seriously
export const ov = (c) => { const x = c.x2, o = (x.ov = x.ov || {}); o.cab = o.cab || {}; o.lamp = o.lamp || 0; o.nem = o.nem || []; o.goals = o.goals || []; o.dive = o.dive || 0; o.echo = o.echo || {}; o.raid = o.raid || { wk: 0, best: 0, n: 0 }; return o; };

// ---- where every unique item lives: five to a boss, the rest with champions and in Unspent Days
export const BOSS_IDS = MOB_IDS.filter((k) => MOBS[k].boss).sort((a, b) => MOBS[a].level - MOBS[b].level);
export const HOME = {};
for (const id of UNIQUE_IDS) if (UNIQUES[id].set === 'counter') HOME[id] = 'counter'; // these are only sold, by Tallow & Nobody
{ const free = new Set(UNIQUE_IDS.filter((id) => !HOME[id])); for (const b of BOSS_IDS) { const seen = new Set(), L = MOBS[b].level; for (let i = 0; i < 5; i++) { let best = null, v = 1e9; for (const id of free) { const u = UNIQUES[id], d = Math.abs(u.lvl - L) + (seen.has(u.wtype || u.slot) ? 9 : 0) + (u.lvl > L + 3 ? 8 : 0); if (d < v) { v = d; best = id; } } if (!best) break; free.delete(best); seen.add(UNIQUES[best].wtype || UNIQUES[best].slot); HOME[best] = b; } } for (const id of free) HOME[id] = UNIQUES[id].lvl >= 60 ? 'dive' : 'elite'; }
const BY = {}; for (const id of UNIQUE_IDS) (BY[HOME[id]] = BY[HOME[id]] || []).push(id);
export const uniquesOf = (src) => BY[src] || [];
export const homeName = (id) => (HOME[id] === 'counter' ? 'Tallow & Nobody, behind the counter' : HOME[id] === 'dive' ? 'Unspent Days' : HOME[id] === 'elite' ? `Champions, around level ${UNIQUES[id].lvl}` : MOBS[HOME[id]].name);
// what you have not held yet comes three times as easily
const draw = (p, L) => { const cab = ov(p.c).cab, W = L.map((id) => (has(cab, id) ? 1 : 3)); let r = Math.random() * W.reduce((a, b) => a + b, 0); for (let i = 0; i < L.length; i++) if ((r -= W[i]) <= 0) return L[i]; return L[L.length - 1]; };
export const near = (lv, span = 8) => { let L = UNIQUE_IDS.filter((id) => HOME[id] !== 'counter' && Math.abs(UNIQUES[id].lvl - lv) <= span); if (!L.length) L = UNIQUE_IDS.filter((id) => HOME[id] !== 'counter' && UNIQUES[id].lvl > 70); return L; };
export function award(p, L, x = 0) { // a unique item, straight into the bag
  if (!L.length) return null; const id = draw(p, L), it = p.w.roll(id, 0); if (x) it.w = Math.min(WAKES, x); it.r = 0;
  if (!p.give(it)) { const z = p.z; z.drops.add(z.add({ id: p.w.nextId(), k: 'd', item: it, cr: 0, x: p.x, y: p.y, owner: p.c.name, free: p.w.now + 60, until: p.w.now + 300 })); p.note('Your bag is full. It is lying at your feet.', 'warn'); return id; }
  p.send({ t: 'got', it: id, n: 1, r: 0, uq: 1 }); p.bag(); return id;
}
// what a boss leaves behind when it was beaten on a stage
export function spoils(p, id, k = 1) { const got = (it) => { if (p.give(ITEMS[it].kind === 'gear' ? p.w.roll(it, 0.2) : { id: it, n: 1 })) p.send({ t: 'got', it, n: 1 }); }; if (Math.random() < 0.14 * k) got(BOSS_RELIC[id]); if (Math.random() < 0.12 * k) got(`card_${id}`); if (BOSS_COSTUME[id] && Math.random() < 0.08 * k) got(BOSS_COSTUME[id]); }
export function glass(p, n) { n = Math.max(1, Math.round(n)); if (p.give({ id: 'glass', n })) { p.send({ t: 'got', it: 'glass', n }); p.bag(); } hooks.count(p, 'glass', n); }

// called for every item that reaches a bag
export function held(p, it) {
  const I = ITEMS[it.id]; if (!I || !I.uq) return; const o = ov(p.c), new1 = !has(o.cab, it.id), w = it.w || 0; if (!new1 && o.cab[it.id] >= w) return; o.cab[it.id] = Math.max(o.cab[it.id] || 0, w); const n = Object.keys(o.cab).length;
  hooks.count(p, 'uniqs', n, true); p.dirty = true; if (new1) { lamp(p, 4); p.send({ t: 'cab', id: it.id, n }); if (n % 25 === 0) { p.note(`${n} pieces in your cabinet. You feel it in your arms.`, 'good'); } if (p.D) p.recompute(true); if (I.lvl >= 70 && p.z) p.w.all({ t: 'sys', c: 'evo', m: `${p.c.name} has found ${I.name}.` }, p); }
}
export const CAB_STEP = 25, cabGift = (n) => { const k = Math.floor(n / CAB_STEP); return k ? { hpp: +(1.5 * k).toFixed(1), atkp: k, matkp: k } : null; };
export const wakeCost = (w) => [12, 25, 45, 75, 120][w], meltValue = (it) => 4 + Math.floor(ITEMS[it.id].lvl / 10) + 10 * (it.w || 0);

// ---- the lamp of Lastlight, one for every hero
export const LAMP_CAP = 25, lampNeed = (r) => 60 + 25 * r, lampOf = (pts) => { let r = 0; while (r < LAMP_CAP && pts >= lampNeed(r)) pts -= lampNeed(r++); return [r, pts, lampNeed(r)]; };
export function lamp(p, n) { const o = ov(p.c), a = lampOf(o.lamp)[0]; o.lamp += Math.round(n); const b = lampOf(o.lamp)[0]; p.dirty = true; for (let r = a + 1; r <= b; r++) { p.note(`Your lamp in Lastlight burns brighter. Lamp rank ${r}.`, 'good'); glass(p, 8 + 3 * r); p.c.cr += r * 2500; hooks.count(p, 'lamp', r, true); if (r % 5 === 0) award(p, near(Math.min(80, p.c.level), 12), Math.floor(r / 10)); } if (b > a) { p.recompute(true); p.send({ t: 'lamp', r: b }); } }
export function overMods(c) { const o = c.x2.ov; if (!o) return []; const out = [], g = cabGift(Object.keys(o.cab || {}).length), r = lampOf(o.lamp || 0)[0]; if (g) out.push(g); if (r) out.push({ xpp: r, dropp: r }); return out; }

// ---- the almanac
const G = (c, n, say, min = 0) => ({ c, n, say, min });
export const GOALS = {
  day: [G('kills', 150, 'Defeat 150 monsters'), G('kills', 300, 'Defeat 300 monsters'), G('elites', 4, 'Defeat 4 champions'), G('elites', 8, 'Defeat 8 champions'), G('bosses', 2, 'Defeat 2 bosses'), G('bosses', 4, 'Defeat 4 bosses'), G('rifts', 1, 'Close a rift'), G('contracts', 2, 'Fulfil 2 contracts'), G('hap', 1, 'Help with a happening'), G('dives', 2, 'Live through 2 Unspent Days'), G('dives', 4, 'Live through 4 Unspent Days'), G('echoes', 2, 'Win 2 Second Nights'), G('echoes', 3, 'Win 3 Second Nights'), G('floors', 5, 'Clear 5 floors of the Endless Spire'), G('rail', 1, 'Ride the Nine Forty to the end'), G('mine', 12, 'Mine 12 ore veins'), G('herb', 12, 'Pick 12 herbs'), G('fish', 6, 'Catch 6 fish'), G('craft', 5, 'Craft 5 times'), G('melts', 2, 'Take 2 unique items apart'), G('casts', 200, 'Let your gear cast or strike by itself 200 times'), G('stars', 1, 'Gain a star rank', 80), G('ninesWon', 1, 'Win a game of Nines'), G('levels', 1, 'Gain a level', 0)],
  week: [G('dives', 12, 'Live through 12 Unspent Days'), G('echoes', 10, 'Win 10 Second Nights'), G('raids', 1, 'Get to the end of the Last Minute'), G('overdue', 2, 'Be there when 2 of the Overdue fall'), G('nemesis', 3, 'Settle 3 grudges'), G('bosses', 20, 'Defeat 20 bosses'), G('kills', 2000, 'Defeat 2,000 monsters'), G('elites', 40, 'Defeat 40 champions'), G('rifts', 5, 'Close 5 rifts'), G('watch', 1, 'Keep the Long Watch'), G('floors', 25, 'Clear 25 floors of the Endless Spire'), G('wakes', 2, 'Wake a unique item 2 times')],
};
const DAY = 864e5, dayNo = () => Math.floor(Date.now() / DAY), weekNo = () => Math.floor((Date.now() / DAY + 3) / 7); // weeks begin on a Monday. They would
export { weekNo };
const deal = (p, kind, n) => { const L = GOALS[kind].map((g, i) => i).filter((i) => GOALS[kind][i].min <= p.c.level && !(GOALS[kind][i].c === 'levels' && p.c.level >= 80)), out = [], seen = new Set(); while (out.length < n && L.length) { const i = L.splice(Math.floor(Math.random() * L.length), 1)[0], g = GOALS[kind][i]; if (seen.has(g.c)) continue; seen.add(g.c); out.push([kind, i, 0]); } return out; };
export function freshGoals(p) { const o = ov(p.c), d = dayNo(), w = weekNo(); if (p.c.level < 30) return; if (o.day !== d) { o.day = d; o.goals = [...deal(p, 'day', 5), ...o.goals.filter((g) => g[0] === 'week')]; p.dirty = true; } if (o.week !== w) { o.week = w; o.goals = [...o.goals.filter((g) => g[0] === 'day'), ...deal(p, 'week', 3)]; p.dirty = true; } }
export function onCount(p, k, n) { // every counter in the game passes by here
  const o = p.c.x2.ov; if (!o || !o.goals || !p.z) return; for (const g of o.goals) { const T = GOALS[g[0]] && GOALS[g[0]][g[1]]; if (!T || T.c !== k || g[2] >= T.n) continue; g[2] = Math.min(T.n, g[2] + n); if (g[2] >= T.n) { const wk = g[0] === 'week', l = Math.max(30, p.c.level); p.note(`Almanac: ${T.say}. Done.`, 'good'); p.send({ t: 'goal', m: T.say, w: wk ? 1 : 0 }); glass(p, wk ? 30 : 8); lamp(p, wk ? 60 : 15); p.gain(mobXp(l) * (wk ? 160 : 40) * p.w.xpRate, mobXp(l) * (wk ? 130 : 32) * p.w.xpRate); if (wk) award(p, near(Math.min(80, l), 10)); if (o.goals.filter((q) => q[0] === g[0]).every((q) => q[2] >= GOALS[q[0]][q[1]].n)) { p.note(wk ? 'The whole week, ticked off. Somebody in Lastlight rings a bell.' : 'The whole day, ticked off.', 'good'); glass(p, wk ? 40 : 12); hooks.count(p, wk ? 'fullWeeks' : 'fullDays'); } } p.dirty = true; }
}

// ---- grudges
const FIRST = ['Gristle', 'Old Marmalade', 'Mrs. Teeth', 'Pim', 'Uncle Knuckle', 'Nettle', 'Bad Harold', 'The Duchess', 'Splinter', 'Big Agnes', 'Mister Lovely', 'Crumb', 'Vinegar Tom', 'Lady Soot', 'Hob', 'Hiccup', 'Grandfather Rust', 'Sweet Olga', 'Tuesday', 'The Professor', 'Little Ruin', 'Barnaby', 'Sour Ingrid', 'Number Four'];
const LAST = [', Who Got You', ', Who Got You Twice', ', Who Got You Three Times', ', Your Regular', ', With Your Name on the Wall'];
const JEER = [['There you are! I have told EVERYBODY about you.', 'You left in such a hurry last time.', 'I kept your hat.', 'Do you remember me? I remember you.', 'I have been practising.'], ['Hello, breakfast.', 'I drew a picture of it. You are lying down in it.', 'My mother is so proud.'], ['We really must stop meeting like this. You must, at any rate.', 'I have had a coat made. For the occasion.']];
export const grudgeName = (n) => `${n.n}${LAST[Math.min(LAST.length, n.k) - 1]}`;
export function onFell(p, by) { // a hero has gone down in the open
  if (!by || by.k !== 'm' || by.boss || by.stone || by.raid || p.c.level < 15 || p.z.inst || p.z.def.pvp || p.z.keep || by.M.hid) return; const o = ov(p.c); let g = by.nem && by.nem.who === p.c.name ? o.nem.find((q) => q.id === by.nem.id) : null;
  if (g) { g.k++; g.lv += 2; } else { if (by.nem) return; if (o.nem.length >= 3) o.nem.shift(); const used = o.nem.map((q) => q.n); g = { id: (o.nid = (o.nid || 0) + 1), mob: by.mob, n: pick(FIRST.filter((q) => !used.includes(q))), k: 1, lv: Math.max(by.level, p.c.level - 3), e: by.elite || pick(['swift', 'iron', 'venom', 'blaze', 'void']) }; o.nem.push(g); }
  by.z.at(by.x, by.y, { t: 'say', i: by.id, m: g.k > 1 ? 'AGAIN! HA!' : 'I shall remember THIS.' }); if (by.nem) { by.nem.end = p.w.now + 3; p.hunt = null; } p.nextHunt = p.w.now + 240; p.note(`${grudgeName(g)}. It will be back.`, 'warn'); p.dirty = true;
}
export function hunt(w, p, g) { // it has found you
  const z = p.z; let at = null; for (let i = 0; i < 30 && !at; i++) { const a = Math.random() * 6.283, d = 6 + Math.random() * 3, x = p.x + Math.cos(a) * d, y = p.y + Math.sin(a) * d; if (walkable(z.m, x, y)) at = [x, y]; } if (!at) return null;
  const m = z.spawnMob(g.mob, at[0], at[1], { lvl: g.lv, once: true, loot: true, xpk: 2.5 }); hooks.makeElite(m, g.e); m.hp = m.hpMax = Math.floor(m.hpMax * (1.4 + 0.5 * g.k)); m.atk *= 1.05 + 0.05 * g.k; m.matk = m.atk; m.nem = { id: g.id, who: p.c.name, end: w.now + 150 }; m.M = { ...m.M, name: grudgeName(g), slam: null }; m.tgt = p; p.hunt = m; z.at(m.x, m.y, { t: 'fx', k: 'rift', i: m.id, b: 0, x: m.x, y: m.y, r: 2 }); w.later1(z, 0.8, () => { if (!m.dead) z.at(m.x, m.y, { t: 'say', i: m.id, m: pick(JEER[Math.min(2, g.k - 1)]) }); }); p.send({ t: 'nem', n: m.M.name, i: m.id, k: g.k }); return m;
}
function grudges(w, p, now) {
  const m = p.hunt; if (m) { if (m.dead || m.gone || m.z !== p.z || !m.z.ents.has(m.id)) { p.hunt = null; if (!m.dead && m.z && m.z.ents.has(m.id)) m.z.remove(m, 1); } else if (now > m.nem.end) { m.z.at(m.x, m.y, { t: 'say', i: m.id, m: 'Not today, then.' }); m.z.remove(m, 1); p.hunt = null; } else { if (!m.tgt && !p.dead && dist(m, p) < 16) { m.tgt = p; m.back = false; } m.hx = m.x; m.hy = m.y; } return; }
  const o = p.c.x2.ov; if (!o || !o.nem || !o.nem.length || p.bot) return; if (!p.nextHunt) p.nextHunt = now + 200 + Math.random() * 200; if (now < p.nextHunt) return; p.nextHunt = now + 45; const z = p.z, D = z.def; if (p.dead || p.lock || z.inst || D.pvp || z.keep || !D.mobs || !D.lv || p.calm || p.trade || p.shop || p.sit || now - p.lastHit < 6 || p.hp < p.hpMax * 0.6 || (w.rift && w.rift.z === z) || z.happen) return; if (Math.random() < 0.5) { p.nextHunt = now + 420 + Math.random() * 420; hunt(w, p, pick(o.nem)); }
}

// ---- the Overdue
export const OVERDUE = { every: 1500, last: 540, warn: 75 };
const BIG = ['monday', 'monday', 'birthday', 'undertow'], FIELDS = ['orbit', 'gloam', 'verdigris', 'leftover', 'nightglass', 'hush', 'isles', 'inkwood', 'frost', 'salt'].filter((k) => MAPS[k]);
export function overdue(w, now) {
  const o = (w.over = w.over || { next: now + 600 }); if (o.m) { const m = o.m; if (m.dead || !m.z.ents.has(m.id)) { o.m = null; o.next = now + OVERDUE.every * (0.8 + Math.random() * 0.4); w.all({ t: 'overdue', on: 0, won: m.dead ? 1 : 0 }); return; } if (now > o.end) { m.z.at(m.x, m.y, { t: 'say', i: m.id, m: 'I SHALL COME BACK WHEN YOU ARE LESS BUSY.' }); m.z.remove(m, 1); o.m = null; o.next = now + OVERDUE.every * 0.6; w.all({ t: 'overdue', on: 0 }); w.all({ t: 'sys', c: 'boss', m: `${MOBS[m.mob].name} has gone away again.` }); } return; }
  if (o.at) { if (now < o.t) return; const [z, x, y, id] = o.at; o.at = null; let n = 0; for (const p of z.players) if (!p.bot && Math.hypot(p.x - x, p.y - y) < 40) n++; const m = z.spawnMob(id, x, y, { lvl: 86, once: true, loot: true, overdue: 1, xpk: 1.2 }); m.hp = m.hpMax = Math.floor(900000 * (0.7 + 0.5 * Math.max(1, n))); o.m = m; o.end = now + OVERDUE.last; w.all({ t: 'sys', c: 'boss', m: `${MOBS[id].name} is here. ${z.def.name}. Everybody is welcome.` }); w.all({ t: 'overdue', on: 2, id, map: z.map, x, y, i: m.id, ms: OVERDUE.last * 1000 }); return; }
  if (now < o.next) return; o.next = now + 60; if (![...w.players.values()].some((p) => !p.bot && p.c.level >= OVER_LV)) return; summonOverdue(w, pick(BIG), w.zones[pick(FIELDS)]);
}
export function summonOverdue(w, id, z, warn = OVERDUE.warn) { let at = null; for (let i = 0; i < 80 && !at; i++) { const [x, y] = z.randomSpot(12); let ok = 0; for (let a = 0; a < 8; a++) for (const r of [3, 6]) ok += walkable(z.m, x + Math.cos(a * 0.785) * r, y + Math.sin(a * 0.785) * r) ? 1 : 0; if (ok >= 13) at = [x, y]; } if (!at) at = z.randomSpot(12); w.over = { ...w.over, m: null, at: [z, at[0], at[1], id], t: w.now + warn }; w.all({ t: 'sys', c: 'boss', m: `Something overdue is coming to ${z.def.name}. The ground there has begun to apologise.` }); w.all({ t: 'overdue', on: 1, id, map: z.map, x: at[0], y: at[1], ms: warn * 1000 }); }

// ---- hooks
export function overKill(w, m, shares) {
  for (const [p, s] of shares) {
    if (p.bot || !p.c) continue; const L = p.c.level;
    if (m.overdue) { if (s < 0.004) continue; award(p, near(Math.min(80, L), 10)); if (Math.random() < 0.35) award(p, uniquesOf(m.mob)); glass(p, 25); lamp(p, 40); hooks.count(p, 'overdue'); continue; }
    if (m.nem) { if (m.nem.who === p.c.name) { const o = ov(p.c), g = o.nem.find((q) => q.id === m.nem.id); o.nem = o.nem.filter((q) => q !== g); p.hunt = null; const k = g ? g.k : 1; if (Math.random() < 0.55 + 0.15 * k) award(p, near(m.level, 7)); glass(p, 4 + 4 * k + L / 10); lamp(p, 10 + 8 * k); hooks.count(p, 'nemesis'); p.note(`That is that. ${g ? g.n : 'It'} will not be back.`, 'good'); } continue; }
    if (m.boss && !m.spire) { const own = uniquesOf(m.mob); if (own.length && m.z && !m.z.inst && Math.random() < 0.4 * Math.min(1, s * 4)) award(p, own); if (L >= OVER_LV && MOBS[m.mob].level >= 60) glass(p, 3 + Math.random() * 3); }
    else if (m.elite && m.level >= 8 && Math.random() < (m.elite === 'gold' ? 0.14 : 0.07) * Math.min(1, s * 3)) { const own = uniquesOf('elite').filter((id) => Math.abs(UNIQUES[id].lvl - m.level) < 9); award(p, own.length && Math.random() < 0.75 ? own : near(m.level, 6)); }
  }
}
export function overTick(w, p, now) { if (p.bot) return; if (p.fxSum) { hooks.count(p, 'casts', p.fxSum); p.fxSum = 0; } grudges(w, p, now); if ((p.ovT = (p.ovT || 0) + 1) % 30 === 1) freshGoals(p); }
export const tellOver = (p) => { const o = ov(p.c), st = p.c.x2.star; return { ov: { ...o, casts: undefined }, star: st || null }; };

// ---- what a hero may ask for
const role = (p, r) => p.nearNpc((n) => n.role === r);
export function mayPlay(p) { if (p.dead || p.lock) return false; if (p.z.inst) return p.note('Not from in here.', 'warn'), false; if (p.trade || p.shop) return p.note('Finish your trade first.', 'warn'), false; if (p.w.now - p.lastHit < 4) return p.note('Not in the middle of a fight.', 'warn'), false; return true; }
export function play(p, id, opt) { if (!mayPlay(p)) return null; const folk = [p]; if (p.party && p.party.lead === p) for (const q of p.party.m) if (q !== p && q.z === p.z && !q.dead && !q.trade && !q.shop && dist(p, q) < 14) folk.push(q); const S = new hooks.Stage(p.w, p, id, opt); S.open(folk); return S; }
export const OVER_OPS = {
  star(p, m) {
    const st = starsOf(p.c.x2); if (m.a === 'reset') { if (!st.n.length) return; const fee = 10 + spent(st); if (!p.take('glass', fee)) return p.note(`That takes ${fee} Starglass.`, 'warn'); st.n = []; p.recompute(true); p.bag(); p.note('The night is empty again. Every point is back in your hand.', 'good'); return hooks.sendExt(p); }
    if (typeof m.id !== 'string' || !canLight(st, m.id)) return; st.n.push(m.id); hooks.count(p, 'lit', st.n.length, true); if (STARS[m.id].i === 8) { hooks.count(p, 'signs', st.n.filter((k) => STARS[k] && STARS[k].i === 8).length, true); p.note(`${STARS[m.id].name}. It is yours.`, 'good'); } p.recompute(true); p.z.near(p, { t: 'fx', k: 'refine_ok', i: p.id, b: 0, x: p.x, y: p.y }); hooks.sendExt(p);
  },
  // the cabinet: wake, take apart, or have something made again
  cabinet(p, m) {
    if (!role(p, 'curator')) return p.note('Curator Mabel Thrice does that, in Lastlight.', 'warn'); const find = (u) => p.gear(u) || Object.values(p.c.equip).find((q) => q && q.u === u), it = typeof m.u === 'string' ? find(m.u) : null, o = ov(p.c);
    if (m.a === 'wake') { if (!it || !ITEMS[it.id].uq) return; const w = it.w || 0; if (w >= WAKES) return p.note('It is as awake as it will ever be.', 'warn'); const twin = p.c.inv.find((q) => q.u && q !== it && q.id === it.id && (q.w || 0) <= w); if (m.twin && twin) p.c.inv.splice(p.c.inv.indexOf(twin), 1); else if (!p.take('glass', wakeCost(w))) return p.note(`That takes ${wakeCost(w)} Starglass, or another one just like it.`, 'warn'); it.w = w + 1; o.cab[it.id] = Math.max(o.cab[it.id] || 0, it.w); hooks.count(p, 'wakes'); hooks.count(p, 'awake', Object.values(o.cab).filter((v) => v >= WAKES).length, true); lamp(p, 3 + 2 * w); p.recompute(true); p.bag(); p.note(`${ITEMS[it.id].name} opens one more eye. Woken ${it.w} of ${WAKES}.`, 'good'); p.z.near(p, { t: 'fx', k: 'refine_ok', i: p.id, b: 0, x: p.x, y: p.y }); return hooks.sendExt(p); }
    if (m.a === 'melt') { const L = (Array.isArray(m.l) ? m.l.slice(0, 60) : [m.u]).map((u) => (typeof u === 'string' ? p.gear(u) : null)).filter((q) => q && ITEMS[q.id].uq); let n = 0; for (const q of new Set(L)) { n += meltValue(q); p.c.inv.splice(p.c.inv.indexOf(q), 1); for (const cd of q.c || []) p.give({ id: cd, n: 1 }); hooks.count(p, 'melts'); } if (n) glass(p, n); p.bag(); return hooks.sendExt(p); }
    if (m.a === 'parcel') { if (p.c.inv.length >= 119) return p.note('Your bag is full.', 'warn'); if (!p.take('glass', 40)) return p.note('That takes 40 Starglass.', 'warn'); award(p, near(Math.min(80, p.c.level), 10)); p.bag(); return hooks.sendExt(p); }
    if (m.a === 'order' && has(UNIQUES, m.i) && has(o.cab, m.i)) { if (p.c.inv.length >= 119) return p.note('Your bag is full.', 'warn'); if (!p.take('glass', 60)) return p.note('That takes 60 Starglass.', 'warn'); award(p, [m.i]); return hooks.sendExt(p); }
  },
  dive(p, m) { if (!role(p, 'keeper')) return; if (p.c.level < OVER_LV) return p.note(`Come back at level ${OVER_LV}. The days out there are not kind.`, 'warn'); const o = ov(p.c); play(p, 'unspent', { page: Math.max(1, Math.min(o.dive + 1, Math.floor(+m.n) || 1)) }); },
  echo(p, m) { if (!role(p, 'prompter')) return; if (p.c.level < OVER_LV) return p.note(`Come back at level ${OVER_LV}.`, 'warn'); const o = ov(p.c), id = has(MOBS, m.b) ? m.b : ''; if (!BOSS_IDS.includes(id)) return; if (!p.c.x2.kb[id]) return p.note('You have to have met it once before. That is what makes it a second night.', 'warn'); play(p, 'second', { boss: id, n: Math.max(1, Math.min((o.echo[id] || 0) + 1, ECHO_CAP, Math.floor(+m.n) || 1)) }); },
  raid(p, m) { if (!role(p, 'nan')) return; if (p.c.level < 75) return p.note('Come back at level 75.', 'warn'); const o = ov(p.c); play(p, 'lastminute', { late: Math.max(0, Math.min(o.raid.best, 20, Math.floor(+m.n) || 0)) }); },
  grudge(p, m) { if (!role(p, 'bailiff')) return; const o = ov(p.c), g = o.nem.find((q) => q.id === m.id); if (!g) return; if (m.a === 'call') { if (p.hunt) return p.note('One at a time.', 'warn'); p.nextHunt = p.w.now + 15; p.callG = g.id; p.note(`The bailiff has written to ${g.n}. Go somewhere wild, and wait.`, 'info'); o.nem.sort((a) => (a === g ? -1 : 1)); } else if (m.a === 'drop') { const fee = 2000 * g.k; if (p.c.cr < fee) return p.note('Not enough credits.', 'warn'); p.c.cr -= fee; o.nem = o.nem.filter((q) => q !== g); p.bag(); p.note(`${g.n} has accepted your apology, and a cake.`, 'info'); } hooks.sendExt(p); },
};
export const ECHO_CAP = 30;
export const starLine = (p) => ({ n: p.c.name, l: p.c.line, tr: trOf(p.c) });
void STAR_IDS;
