// What unique gear does. An effect is plain data: when it happens, how often, and what follows. The same data is read
// aloud in the tooltip by `tell`, so a description can never promise something else than what the item does.
//   { on: 'hit', p: 12, cd: 2, if: {...}, do: [['cast', 'fireball', 1]] }   something happens, and something follows
//   { when: 'still', mods }  { per: 'foe', max: 5, mods }                   true for as long as it is true
//   { conv: ['def', 'atk', 0.2] }                                           one number feeds another
import { SKILLS, STATUS, lv } from './skills.js';
import { ITEMS, addMods, describeMods } from './items.js';
import { SETS, setCount } from './uniques.js';
import { sky, weatherAt } from './sky.js';

export const WAKES = 5; // how often a unique can be woken further
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), pick = (l) => l[Math.floor(Math.random() * l.length)], r2 = (v) => +v.toFixed(2);
export const strongOf = (p) => (p.D.matk > p.D.atk ? { mag: true } : { mag: false }); // what an item does hits with whatever its owner is best at
const grow = (aw) => 1 + 0.1 * aw, FORCE = 1.1; // FORCE: what an item does on its own hits this much harder than the same thing from a level 1 hand

// ---- gathering: called whenever a hero is worked out anew
export function effectsOf(c, more = []) {
  const out = new Map(), put = (id, f, aw, src) => { const o = out.get(id); if (!o || o.aw < aw) out.set(id, { id, f, aw, src }); };
  for (const it of Object.values(c.equip)) { const I = it && ITEMS[it.id]; if (I && I.fx) I.fx.forEach((f, i) => put(`${it.id}.${i}`, f, it.w || 0, I.name)); }
  const n = setCount(c); for (const s in n) for (const [need, b] of SETS[s].gives) if (n[s] >= need && b.fx) b.fx.forEach((f, i) => put(`set.${s}.${need}.${i}`, f, 0, SETS[s].name));
  for (const [id, f, name] of more) put(id, f, 0, name);
  return [...out.values()];
}
export const setMods = (c) => { const n = setCount(c), out = []; for (const s in n) for (const [need, b] of SETS[s].gives) if (n[s] >= need && b.mods) out.push(b.mods); return out; };
// sorts the effects of a hero by what sets them off, and adds what is true right now to the sum `g`
export function gather(p, g, more) {
  const L = effectsOf(p.c, more), on = {}, aura = [], conv = []; for (const E of L) { if (E.f.on) (on[E.f.on] = on[E.f.on] || []).push(E); else if (E.f.conv) conv.push(E); else aura.push(E); }
  p.fxOn = on; p.fxAura = aura; p.fxConv = conv; p.fxAt = p.fxAt || {}; p.fxN = p.fxN || {}; p.auraN = p.auraN || {};
  for (const E of aura) { const n = p.auraN[E.id] || 0; if (n) addMods(g, scale(E.f.mods, n * grow(E.aw))); }
}
export function convert(p) { const D = p.D; for (const E of p.fxConv || []) { const [from, to, r] = E.f.conv, v = Math.floor((D[from] || 0) * r * grow(E.aw)); if (to === 'crit' || to === 'aspdp') { if (to === 'crit') D.crit += v; else D.aps = Math.min(4, D.aps * (1 + v / 100)); } else D[to] = (D[to] || 0) + v; } }
function scale(m, k) { if (k === 1) return m; const o = {}; for (const q in m) o[q] = typeof m[q] === 'number' ? r2(m[q] * k) : typeof m[q] === 'object' && !Array.isArray(m[q]) ? scale(m[q], k) : m[q]; return o; }

const foes = (w, p, r = 5) => { let n = 0; for (const m of p.z.mobs) if (!m.dead && dist(m, p) < r && w.hostile(p, m)) n++; return n; };
const pets = (p) => { let n = 0; for (const s of p.z.sums) if (s.owner === p && !s.fel) n++; return n; };
const COUNT = {
  still: (w, p) => +(!p.path && w.now - (p.movedAt || 0) > 1.5), moving: (w, p) => +!!p.path, low: (w, p) => +(p.hp < p.hpMax * 0.4), high: (w, p) => +(p.hp > p.hpMax * 0.9), alone: (w, p) => +(w.allies(p).length < 2), party: (w, p) => +(w.allies(p).length > 1),
  night: (w, p) => +(p.z.def.dark || sky(w.now).night > 0.5), day: (w, p) => +!(p.z.def.dark || sky(w.now).night > 0.5), rain: (w, p) => +!!weatherAt(p.z.map, w.now), crowd: (w, p) => +(foes(w, p) > 2), duel: (w, p) => +(foes(w, p, 7) === 1), boss: (w, p) => +!!(p.tgt && p.tgt.boss), pets: (w, p) => +(pets(p) > 0), nopets: (w, p) => +(pets(p) < 1), shield: (w, p) => +((p.wall || 0) > 0), dry: (w, p) => +(p.sp < p.D.spMax * 0.3), full: (w, p) => +(p.sp > p.D.spMax * 0.8), calm: (w, p) => +(w.now - p.lastHit > 6), ill: (w, p) => +(Object.keys(p.st).length > 0), sit: (w, p) => +!!p.sit, skin: (w, p) => +!!p.skin,
  foe: (w, p) => foes(w, p), pet: (w, p) => pets(p), ally: (w, p) => w.allies(p).length - 1, lost: (w, p) => Math.floor((1 - p.hp / p.hpMax) * 10), purse: (w, p) => Math.floor(Math.log10(Math.max(1, p.c.cr))), refined: (w, p) => Object.values(p.c.equip).reduce((n, i) => n + ((i && i.r) || 0), 0), uniq: (w, p) => Object.values(p.c.equip).filter((i) => i && ITEMS[i.id].uq).length, buff: (w, p) => Object.keys(p.buffs).length,
};
export function auras(w, p) { let ch = false; for (const E of p.fxAura || []) { const f = E.f, n = Math.min(f.max || 1, COUNT[f.when || f.per](w, p)); if (n !== (p.auraN[E.id] || 0)) { p.auraN[E.id] = n; ch = true; } } if (ch) p.recompute(true); }

// ---- something has happened. `b` is the other one, `x` tells more about it
const CHECK = {
  el: (w, p, b, v, x) => x.el === v, st: (w, p, b, v, x) => !!b && !!b.st && [].concat(v).some((k) => b.st[k] || (k === 'sleep' && x.slept)), far: (w, p, b, v) => !!b && dist(p, b) >= v, near: (w, p, b, v) => !!b && dist(p, b) <= v, boss: (w, p, b) => !!b && !!b.boss, small: (w, p, b) => !!b && !b.boss, weak: (w, p, b, v) => !!b && b.hp < b.hpMax * v / 100, fresh: (w, p, b, v) => !!b && b.hp > b.hpMax * v / 100,
  low: (w, p, b, v) => p.hp < p.hpMax * v / 100, high: (w, p, b, v) => p.hp > p.hpMax * v / 100, still: (w, p) => !p.path && w.now - (p.movedAt || 0) > 1.5, moving: (w, p) => w.now - (p.movedAt || -9) < 0.7, night: (w, p) => !!COUNT.night(w, p), day: (w, p) => !!COUNT.day(w, p), foes: (w, p, b, v) => foes(w, p) >= v, pets: (w, p) => pets(p) > 0, type: (w, p, b, v, x) => !!x.s && [].concat(v).includes(x.s.type), auto: (w, p, b, v, x) => !x.k, skill: (w, p, b, v, x) => !!x.k, race: (w, p, b, v) => !!b && [].concat(v).includes(b.race), big: (w, p, b, v, x) => (x.sum || 0) > p.hpMax * v / 100, fight: (w, p) => w.now - Math.max(p.lastHit, p.lastBlow || -99) < 4, tag: (w, p, b, v, x) => !!x.s && [].concat(v).some((k) => x.s[k]),
};
export function trip(w, p, why, b, x = {}) {
  const L = p.fxOn && p.fxOn[why]; if (!L || p.dead || p.gone || !p.z) return; const now = w.now, z = p.z;
  for (const E of L) {
    const f = E.f; if (now < (p.fxAt[E.id] || 0)) continue; if (f.if) { let ok = true; for (const k in f.if) if (!CHECK[k](w, p, b, f.if[k], x)) { ok = false; break; } if (!ok) continue; }
    if (f.nth) { const n = (p.fxN[E.id] || 0) + 1; p.fxN[E.id] = n % f.nth; if (n < f.nth) continue; } else if (Math.random() * 100 >= (f.p || 100) + (f.pw || 0) * E.aw) continue;
    p.fxAt[E.id] = now + (f.cd || 0.25); p.fxSum = (p.fxSum || 0) + 1; const at = b ? { x: b.x, y: b.y } : { x: p.x, y: p.y }; if (!f.quiet) z.near(p, { t: 'proc', i: p.id, n: E.src, el: f.el || elOf(f) });
    z.later.push({ t: now + 0.1, f: () => { if (p.gone || p.dead || p.z !== z) return; for (const [k, ...a] of f.do) ACT[k](w, p, b && !b.gone ? b : null, { at, x, E, g: grow(E.aw), aw: E.aw, dur: (s) => s }, ...a); } });
  }
}
export const elOf = (f) => { for (const d of f.do) { if (d[0] === 'cast') return SKILLS[d[1]].el || 'neutral'; if (['burst', 'nova', 'bolt', 'chain', 'rain', 'pool'].includes(d[0])) return d[1]; } return 'neutral'; };
const live = (w, p, b) => b && !b.dead && b.hp > 0 && w.hostile(p, b), hitOpt = (p, el, mult, C, more) => ({ mult: mult * C.g * FORCE, mag: strongOf(p).mag, el: el === 'neutral' ? undefined : el, sure: true, relic: true, k: 'uq', ...more });
const show = (p, k, C, o) => p.z.near(p, { t: 'fx', k: `uq_${k}`, i: p.id, b: 0, x: r2(C.at.x), y: r2(C.at.y), trig: 1, ...o });
const someone = (w, p, b, r = 9) => (live(w, p, b) ? b : live(w, p, p.tgt) && dist(p, p.tgt) < 12 ? p.tgt : w.targets(p, p.x, p.y, r).filter((e) => e.k !== 'm' || e.tgt).sort((a, c) => dist(a, p) - dist(c, p))[0]);

const ACT = {
  cast(w, p, b, C, k, l = 1) { autocast(w, p, k, l + C.aw, b, C.at); },
  again(w, p, b, C, pct) { const s = C.x.s; if (s && !['buff', 'summon', 'taunt', 'res', 'shape'].includes(s.type)) autocast(w, p, C.x.sk, C.x.l, C.x.t || b, C.x.q || C.at, pct * C.g / 100 / FORCE); },
  bolt(w, p, b, C, el, m, n = 1) { const t = someone(w, p, b); if (!t) return; show(p, 'bolt', { at: t }, { el, b: t.id }); w.strike(p, t, hitOpt(p, el, m, C, { hits: n })); },
  burst(w, p, b, C, el, m, r = 2) { show(p, 'burst', C, { el, r }); for (const e of w.targets(p, C.at.x, C.at.y, r)) if (e.hp > 0) w.strike(p, e, hitOpt(p, el, m, C)); },
  nova(w, p, b, C, el, m, r = 3) { show(p, 'nova', { at: p }, { el, r }); for (const e of w.targets(p, p.x, p.y, r)) if (e.hp > 0) w.strike(p, e, hitOpt(p, el, m, C)); },
  chain(w, p, b, C, el, m, n = 4) { const t = someone(w, p, b); if (!t) return; const L = w.links(p, t, n); show(p, 'chain', C, { el, to: L.map((e) => [r2(e.x), r2(e.y)]) }); L.forEach((e, i) => w.strike(p, e, hitOpt(p, el, m * 0.9 ** i, C))); },
  rain(w, p, b, C, el, m, n = 5) { const z = p.z; for (let i = 0; i < n; i++) z.later.push({ t: w.now + 0.15 * i, f: () => { if (p.gone || p.dead || p.z !== z) return; const L = w.targets(p, C.at.x, C.at.y, 5).filter((e) => e.hp > 0), t = L.length ? pick(L) : null, a = t ? { x: t.x, y: t.y } : { x: C.at.x + Math.random() * 4 - 2, y: C.at.y + Math.random() * 4 - 2 }; show(p, 'fall', { at: a }, { el, r: 1.2 }); for (const e of w.targets(p, a.x, a.y, 1.2)) if (e.hp > 0) w.strike(p, e, hitOpt(p, el, m, C)); } }); },
  pool(w, p, b, C, el, m, r = 2, sec = 4) { const z = p.z, at = C.at; show(p, 'pool', C, { el, r, ms: sec * 1000 }); for (let i = 1; i <= sec * 2; i++) z.later.push({ t: w.now + i * 0.5, f: () => { if (p.gone || p.z !== z) return; for (const e of w.targets(p, at.x, at.y, r)) if (e.hp > 0) w.strike(p, e, hitOpt(p, el, m, C)); } }); },
  status(w, p, b, C, k, sec) { if (live(w, p, b)) w.afflict(b, k, sec, p); },
  hush(w, p, b, C, k, sec, r = 3) { show(p, 'nova', { at: p }, { el: STATUS[k].el || 'void', r }); for (const e of w.targets(p, p.x, p.y, r)) w.afflict(e, k, sec, p); },
  spread(w, p, b, C, k, sec, r = 3) { for (const e of w.targets(p, C.at.x, C.at.y, r)) w.afflict(e, k, sec, p); show(p, 'burst', C, { el: k === 'burn' ? 'fire' : k === 'freeze' ? 'frost' : k === 'poison' ? 'terra' : 'void', r }); },
  buff(w, p, b, C, sec, mods, max = 1) { const k = `u:${C.E.id}`, o = p.buffs[k], n = Math.min(max, ((o && o.n) || 0) + 1); p.buff(k, sec, scale(mods, n * C.g)); if (p.buffs[k]) p.buffs[k].n = n; },
  cheer(w, p, b, C, sec, mods) { for (const a of w.allies(p)) a.buff(`u:${C.E.id}`, sec, scale(mods, C.g)); },
  shield(w, p, b, C, pct, sec = 8) { p.wall = Math.max(p.wall || 0, p.hpMax * pct * C.g / 100); p.wallEnd = Math.max(p.wallEnd || 0, w.now + sec); show(p, 'shield', { at: p }, { el: 'light', b: p.id }); p.z.near(p, { t: 'wal', i: p.id, a: 0, n: Math.round(p.wall) }); },
  heal(w, p, b, C, pct) { p.heal(p.hpMax * pct * C.g / 100); }, sp(w, p, b, C, pct) { p.sp = Math.min(p.D.spMax, p.sp + p.D.spMax * pct * C.g / 100); p.meHp(); },
  mend(w, p, b, C, pct) { for (const a of w.allies(p)) a.heal(a.hpMax * pct * C.g / 100); for (const s of p.z.sums) if (s.owner === p) { s.hp = Math.min(s.hpMax, s.hp + s.hpMax * pct * C.g / 100); p.z.near(s, { t: 'hp', i: s.id, hp: Math.ceil(s.hp) }); } },
  leech(w, p, b, C, pct) { p.heal(Math.min(p.hpMax * 0.2, (C.x.sum || 0) * pct * C.g / 100)); },
  cds(w, p, b, C, sec) { let n = 0; for (const k in p.cds) if (p.cds[k] > w.now) { p.cds[k] = Math.max(w.now, p.cds[k] - sec * C.g); p.send({ t: 'cd', k, ms: Math.max(0, (p.cds[k] - w.now) * 1000) }); n++; } return n; },
  ready(w, p) { const L = Object.keys(p.cds).filter((k) => p.cds[k] > w.now + 0.5); if (!L.length) return; const k = pick(L); p.cds[k] = 0; p.send({ t: 'cd', k, ms: 0 }); },
  pull(w, p, b, C, r = 5) { show(p, 'pull', C, { el: 'void', r }); for (const e of w.targets(p, C.at.x, C.at.y, r)) if (e.k === 'm' && !e.M.still) w.shove(e, C.at.x, C.at.y, -3); },
  push(w, p, b, C, d = 2, r = 3) { show(p, 'nova', { at: p }, { el: 'neutral', r }); for (const e of w.targets(p, p.x, p.y, r)) if (e.k === 'm' && !e.M.still) w.shove(e, p.x, p.y, d); },
  step(w, p) { const [x, y] = p.z.freeSpot(p.x, p.y, 3); w.warpTo(p, x, y); }, clean(w, p) { for (const k in p.st) w.cure(p, k); },
  reap(w, p, b, C, pct) { if (live(w, p, b) && b.k === 'm' && !b.boss && b.hp < b.hpMax * pct * C.g / 100) { show(p, 'reap', { at: b }, { el: 'void', b: b.id }); w.hurt(p, b, b.hp + 1, true); } },
  twin(w, p, b, C, pct) { if (live(w, p, b)) { const d = Math.max(1, Math.floor((C.x.sum || 0) * pct * C.g / 100)); show(p, 'bolt', { at: b }, { el: C.x.el || 'neutral', b: b.id }); p.z.near(b, { t: 'dmg', a: p.id, b: b.id, d: [d], c: 0, el: C.x.el || 'neutral', k: 'uq', hp: Math.max(0, Math.ceil(b.hp - d)) }); w.hurt(p, b, d); } },
  back(w, p, b, C, pct) { if (live(w, p, b)) { const d = Math.max(1, Math.floor(Math.min(p.D.atk + p.D.matk, (C.x.sum || 0) * pct * C.g / 100) * 1)); p.z.near(b, { t: 'dmg', a: p.id, b: b.id, d: [d], c: 0, el: 'neutral', k: 'uq', hp: Math.max(0, Math.ceil(b.hp - d)) }); w.hurt(p, b, d); } },
  gold(w, p, b, C, n) { const v = Math.floor((b ? b.level || 10 : p.c.level) * n * C.g * (0.7 + Math.random() * 0.6)); p.c.cr += v; p.send({ t: 'got', it: 'credits', n: v }); p.bag(); },
  find(w, p, b, C, id, n = 1) { if (p.give({ id, n })) { p.send({ t: 'got', it: id, n }); p.bag(); } },
  taunt(w, p, b, C, r = 5) { for (const m of w.targets(p, p.x, p.y, r)) if (m.k === 'm') { m.tgt = p; m.back = false; m.taunt = w.now + 5; } },
  hide(w, p, b, C, sec) { p.buff(`u:${C.E.id}`, sec, {}, true); }, frenzy(w, p) { p.nextAtk = 0; },
};
// one of the game's own skills, cast by an item: no SP, no cooldown, and it sets off nothing by itself
export function autocast(w, p, k, l, b, at, mult = 1) {
  const s = SKILLS[k], z = p.z; if (!s) return; l = Math.min(l, Math.max(s.max, 1)); let q = { x: p.x, y: p.y, id: 0 };
  if (s.aim === 'enemy') { const t = someone(w, p, b); if (!t) return; q = { x: t.x, y: t.y, id: t.id }; } else if (s.aim === 'ground' && s.type !== 'dash') { const t = live(w, p, b) ? b : at || p; q = { x: t.x, y: t.y, id: 0 }; if (s.type === 'summon') [q.x, q.y] = z.freeSpot(p.x, p.y, 1.5); } else if (s.aim === 'ally') q.id = p.id;
  if (s.type === 'buff' && p.buffs[k] && !p.buffs[k].free) return; // never writes over the stronger one you cast yourself
  w.fire(p, k, l, q, { mult: s.type === 'hit' || s.type === 'field' || s.type === 'dash' || s.type === 'summon' ? mult * FORCE : mult }); if (s.type === 'buff' && p.buffs[k]) p.buffs[k].free = 1;
}
export function tickProcs(w, p, now) { if (p.wallEnd && p.wallEnd <= now) { p.wallEnd = 0; if (!p.D.wall) { p.wall = 0; p.z.near(p, { t: 'wal', i: p.id, a: 0, n: 0 }); } } auras(w, p); trip(w, p, 'tick', p.tgt); }

// ---- in words
const el = (e) => (e === 'neutral' ? '' : `${e} `), pc = (v) => `${Math.round(v * 100)}%`, S = (v) => `${+(+v).toFixed(1)} s`;
const WHY = { hit: 'when you hit', crit: 'on a critical hit', kill: 'when something falls to you', hurt: 'when you are hit', dodge: 'when you dodge', skill: 'when you use a skill', pet: 'when one of your creatures or turrets hits', low: 'when your HP falls under 35%', tick: 'by itself', drink: 'when you drink or eat something' };
const COND = { el: (v) => `with ${v}`, st: (v) => `if it is ${[].concat(v).map((k) => STATUS[k].name.toLowerCase()).join(' or ')}`, far: (v) => `from ${v} steps away or more`, near: (v) => `within ${v} steps`, boss: () => 'against a boss', small: () => 'if it is no boss', weak: (v) => `if it is under ${v}% HP`, fresh: (v) => `if it still has more than ${v}% HP`, low: (v) => `while you are under ${v}% HP`, high: (v) => `while you are above ${v}% HP`, still: () => 'while you stand still', moving: () => 'on the move', night: () => 'at night', day: () => 'by day', foes: (v) => `with ${v} or more enemies near`, pets: () => 'with a creature at your side', type: (v) => `(${[].concat(v).map((k) => ({ hit: 'attack', field: 'field', heal: 'healing', buff: 'boost', dash: 'movement', summon: 'summoning', taunt: 'taunt' }[k])).join(' or ')} skills)`, auto: () => 'with a plain attack', skill: () => 'with a skill', race: (v) => `against ${[].concat(v).join(' or ')} kinds`, big: (v) => `for more than ${v}% of your HP`, fight: () => 'in a fight', tag: () => '(with an area)' };
const WHEN = { still: 'While you stand still', moving: 'While you are moving', low: 'Under 40% HP', high: 'Above 90% HP', alone: 'With nobody from your party near', party: 'With a party member near', night: 'At night and underground', day: 'By day', rain: 'In bad weather', crowd: 'With three or more enemies near', duel: 'With exactly one enemy near', boss: 'While you fight a boss', pets: 'With a creature or turret out', nopets: 'With no creature or turret out', shield: 'While you have a barrier', dry: 'Under 30% SP', full: 'Above 80% SP', calm: 'When you have not been hit for 6 seconds', ill: 'While something ails you', sit: 'While you sit', skin: 'While you are in another shape' };
const PER = { foe: 'enemy within 5 steps', pet: 'creature or turret of yours', ally: 'party member near', lost: '10% of HP that you lack', purse: 'digit in your purse', refined: 'refinement on what you wear', uniq: 'unique item that you wear', buff: 'boost on you' };
const DN = { def: 'DEF', mdef: 'MDEF', atk: 'ATK', matk: 'MATK', hpMax: 'max HP', spMax: 'max SP', flee: 'FLEE', hit: 'HIT', crit: 'critical %', reflect: 'reflect %', sump: 'spirit power %', healp: 'healing %', aspdp: 'attack speed %' };
const mods = (m, g) => describeMods(scale(m, g)).join(', ');
const SAY = {
  cast: (C, k, l = 1) => `casts level ${Math.min(l + C.aw, SKILLS[k].max)} ${SKILLS[k].name}`, again: (C, v) => `the skill goes off again at ${Math.round(v * C.g)}% power`,
  bolt: (C, e, m, n = 1) => `a ${el(e)}bolt strikes for ${pc(m * C.g * FORCE)}${n > 1 ? `, ${n} times` : ''}`, burst: (C, e, m, r = 2) => `${el(e) || 'a '}blast for ${pc(m * C.g * FORCE)} around the spot`, nova: (C, e, m, r = 3) => `${el(e) || 'a '}ring for ${pc(m * C.g * FORCE)} to everything within ${r} steps`, chain: (C, e, m, n = 4) => `${el(e) || 'a '}spark jumps between up to ${n} enemies for ${pc(m * C.g * FORCE)}`, rain: (C, e, m, n = 5) => `${n} ${el(e)}strikes fall from above for ${pc(m * C.g * FORCE)} each`, pool: (C, e, m, r = 2, s = 4) => `leaves a ${el(e)}pool for ${S(s)}, ${pc(m * C.g * FORCE)} twice a second`,
  status: (C, k, s) => `it is ${STATUS[k].name.toLowerCase()} for ${S(s)}`, hush: (C, k, s, r = 3) => `everything within ${r} steps is ${STATUS[k].name.toLowerCase()} for ${S(s)}`, spread: (C, k, s, r = 3) => `everything within ${r} steps of it is ${STATUS[k].name.toLowerCase()} for ${S(s)}`,
  buff: (C, s, m, max = 1) => `${mods(m, C.g)} for ${S(s)}${max > 1 ? `, up to ${max} times over` : ''}`, cheer: (C, s, m) => `${mods(m, C.g)} for ${S(s)}, for your whole party`, shield: (C, v, s = 8) => `a barrier for ${Math.round(v * C.g)}% of your max HP`, heal: (C, v) => `you get ${+(v * C.g).toFixed(1)}% HP back`, sp: (C, v) => `you get ${+(v * C.g).toFixed(1)}% SP back`, mend: (C, v) => `your party and your creatures get ${+(v * C.g).toFixed(1)}% HP back`, leech: (C, v) => `you drink ${+(v * C.g).toFixed(1)}% of the damage as HP`,
  cds: (C, v) => `all your cooldowns lose ${S(v * C.g)}`, ready: () => 'one of your skills is ready again at once', pull: () => 'everything near is pulled to the spot', push: () => 'everything near you is pushed away', step: () => 'you are suddenly standing somewhere else, not far off', clean: () => 'whatever ails you is gone', reap: (C, v) => `anything but a boss that has less than ${Math.round(v * C.g)}% HP left simply stops`, twin: (C, v) => `the blow lands again for ${Math.round(v * C.g)}% of its damage`, back: (C, v) => `${Math.round(v * C.g)}% of the damage goes back to the sender`,
  gold: () => 'some credits fall out', find: (C, id) => `you find a ${ITEMS[id].name}`, taunt: () => 'every enemy near turns on you', hide: (C, s) => `nobody can see you for ${S(s)}`, frenzy: () => 'your next attack comes at once',
};
const cap = (s) => s[0].toUpperCase() + s.slice(1);
export function tell(f, aw = 0) {
  const C = { aw, g: grow(aw) }; if (f.conv) return `${+(f.conv[2] * C.g * 100).toFixed(1)}% of your ${DN[f.conv[0]]} is added to your ${DN[f.conv[1]]}.`; if (f.when) return `${WHEN[f.when]}: ${mods(f.mods, C.g)}.`; if (f.per) return `For every ${PER[f.per]}${f.max ? ` (up to ${f.max})` : ''}: ${mods(f.mods, C.g)}.`;
  const cond = f.if ? ` ${Object.entries(f.if).map(([k, v]) => COND[k](v)).join(' ')}` : '', how = f.nth ? `every ${f.nth}${f.nth % 100 > 10 && f.nth % 100 < 14 ? 'th' : ['th', 'st', 'nd', 'rd'][f.nth % 10] || 'th'} time` : f.on === 'tick' ? `every ${S(f.cd)}` : [f.p && f.p < 100 && `${f.p + (f.pw || 0) * aw}% chance`, f.cd >= 1 && `at most every ${S(f.cd)}`].filter(Boolean).join(', ');
  return `${f.on === 'tick' ? cap(how) : cap(WHY[f.on])}${cond}${how && f.on !== 'tick' ? ` (${how})` : ''}: ${f.do.map(([k, ...a]) => SAY[k](C, ...a)).join(', and ')}.`;
}
export { ACT, CHECK, COUNT, SAY };
