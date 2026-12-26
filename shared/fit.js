// What suits a hero: how much better one piece of gear is than another, the best outfit in a bag, and where stat points do most good.
import { STATS, STAT_CAP, statCost, derive, refineBonus, defMult } from './formulas.js';
import { LINE_IDS, traits } from './classes.js';
import { SKILLS, lv } from './skills.js';
import { ITEMS, SLOTS, canWear } from './items.js';
import { gearMods } from './relics.js';
import { setMods } from './procs.js';
import { inSets } from './sets.js';

const add = (g, m) => { for (const k in m || {}) if (typeof m[k] === 'number') g[k] = (g[k] || 0) + m[k]; };
// the hero as they would stand in this outfit: { hit: damage dealt, stand: punishment taken }, both only good for comparing
export function measure(c, equip = c.equip) {
  const g = {}; for (const k in c.skills) { const s = SKILLS[k]; if (s && s.type === 'passive') { const m = {}; for (const q in s.mods) if (q !== 'statusp') m[q] = lv(s.mods[q], c.skills[k]); add(g, m); } }
  for (const it of Object.values(equip)) if (it && ITEMS[it.id]) { const I = ITEMS[it.id]; add(g, gearMods(I, c.level)); add(g, refineBonus(I.slot, it.r || 0)); for (const q of it.c || []) add(g, ITEMS[q].mods); } for (const m of setMods({ ...c, equip })) add(g, m);
  const D = derive(c, g), L = traits(c), crit = 1 + (Math.min(100, D.crit) / 100) * (D.critdmg - 1), swing = D.atk * D.aps * crit, cast = D.matk * 1.25 / (0.35 + 0.65 * D.cast) / (1 - (D.cdp || 0) / 200);
  const hit = (L.magic ? cast + swing * 0.08 : swing * (1 + (D.cdp || 0) / 300)) * (0.7 + 0.3 * Math.min(1, D.hit / (c.level * 2 + 20)) ), stand = (D.hpMax / (defMult(D.def) * (1 - D.dmgred / 100)) + D.sdef * 6 + D.mdef * D.hpMax * 0.002) * (1 + Math.min(0.35, D.flee / (c.level * 9 + 120))) * (1 + (D.lifesteal || 0) / 60);
  return { hit, stand, move: D.speed };
}
const gain = (a, b, I) => 0.62 * Math.log(b.hit / a.hit) + 0.38 * Math.log(b.stand / a.stand) + 0.25 * Math.log(b.move / a.move) + (I && I.uq ? 0.06 : 0);
const slotsOf = (I) => (I.slot === 'acc' ? ['acc1', 'acc2'] : [I.slot]);
// One item against what is worn now: { slot, hit, stand (per cent), gain, uq }, in the slot where it does most good. Null for hats that are only for show.
export function compare(c, it, equip = c.equip) {
  const I = ITEMS[it.id]; if (!I || I.kind !== 'gear' || I.slot === 'costume') return null; const now = measure(c, equip); let best = null;
  for (const slot of slotsOf(I)) { const old = equip[slot], q = measure(c, { ...equip, [slot]: it }), v = gain(now, q, I) - (old && ITEMS[old.id].uq ? 0.06 : 0); if (!best || v > best.gain) best = { slot, gain: v, hit: Math.round((q.hit / now.hit - 1) * 100), stand: Math.round((q.stand / now.stand - 1) * 100), uq: !!I.uq }; }
  return best;
}
// The best of a bag, one swap at a time: [uid, slot]. Only what the hero may wear now, and nothing for the sake of a hair's breadth.
export function outfit(c, inv, equip = c.equip) {
  const on = { ...equip }, bag = inv.filter((i) => i.u && canWear(ITEMS[i.id], c) && ITEMS[i.id].slot !== 'costume'), out = []; for (let n = 0; n < 12; n++) { let top = null; for (const it of bag) { if (out.some(([u]) => u === it.u)) continue; const r = compare(c, it, on); if (r && r.gain > 0.012 && (!top || r.gain > top[1].gain)) top = [it, r]; } if (!top) break; on[top[1].slot] = top[0]; out.push([top[0].u, top[1].slot]); }
  const last = {}; for (const [u, s] of out) last[s] = u; return Object.entries(last).map(([s, u]) => [u, s]);
}

// Which stats a road leans on: the first two are what the class window says about it, the third keeps it alive.
const ROADS = 'str vit agi|str agi vit|int dex vit|int dex vit|dex agi vit|dex agi vit|str agi vit|str luk agi|int vit dex|str agi vit|str vit dex|str dex vit|dex agi vit|dex agi vit|int dex vit|int vit dex|dex agi vit|dex luk agi|int vit dex|int dex vit|str vit agi|str agi luk'.split('|').map((s) => s.split(' '));
export const leans = (c) => (c.line === 'novice' ? ['str', 'vit', 'agi'] : ROADS[LINE_IDS.indexOf(c.line) * 2 + (c.br ? 1 : 0)]);
const NAMES = { str: 'Strength', agi: 'Agility', vit: 'Vitality', int: 'Intellect', dex: 'Dexterity', luk: 'Luck' };
export const suits = (line, br = 0) => (line === 'novice' ? 'A little of everything' : leans({ line, br }).slice(0, 2).map((k) => NAMES[k]).join(' and '));
export function spend(c) { // -> { str: 3, vit: 1, ... } for every point in hand
  const L = leans(c), w = [1, 0.7, 0.4], v = { ...c.stats }, out = {}; let pts = c.pts;
  for (;;) { const k = L.map((q, i) => [q, v[q] / w[i]]).filter(([q]) => v[q] < STAT_CAP).sort((a, b) => a[1] - b[1]).map((q) => q[0]).concat(STATS.filter((q) => !L.includes(q))).find((q) => v[q] < STAT_CAP); if (!k) break; const cost = statCost(v[k]); if (cost > pts) break; pts -= cost; v[k]++; out[k] = (out[k] || 0) + 1; }
  return out;
}
// Gear that nobody will miss: ordinary, never refined, no card in it, worse than what is worn already, and in none of the hero's sets.
export const outgrown = (c, inv, equip = c.equip, kept = inSets(c.x2 || {})) => inv.filter((it) => { const I = it.u && ITEMS[it.id]; if (kept[it.u] || !I || I.kind !== 'gear' || I.slot === 'costume' || I.unique || I.uq || I.bound || I.proc || it.r || (it.c || []).length) return false; if (I.lvl > c.level + 2 && (!I.lines || I.lines.includes(c.line))) return false; if (I.lines && !I.lines.includes(c.line) && c.line !== 'novice') return true; const r = compare(c, it, equip); return r && r.gain < 0.004; });
