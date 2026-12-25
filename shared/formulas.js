// Combat maths, in the spirit of classic Ragnarok: six stats, HIT/FLEE, ASPD, elements, size-free.
import { traits } from './classes.js';

export const STATS = ['str', 'agi', 'vit', 'int', 'dex', 'luk'];
export const STAT_CAP = 99;
export const statCost = (v) => 2 + Math.floor((v - 1) / 10);
export const statPointsAt = (level) => 3 + Math.floor(level / 5);

export const mobXp = (l) => Math.round(5 * l ** 1.4 + 4);
export const needBase = (l) => Math.round(mobXp(l) * (4 + 1.2 * l));
// a job level costs what a base level costs at about the point where a hero in that form stands
const JOB_FROM = [0, 19, 38, 54, 69], JOB_STEP = [1, 1, 0.8, 0.8, 0.5], JOB_K = [0.85, 0.85, 0.7, 0.7, 0.85];
export const needJob = (tier, j) => Math.round(needBase(JOB_FROM[tier - 1] + j * JOB_STEP[tier - 1]) * JOB_K[tier - 1]);

export const ELEMENTS = ['neutral', 'fire', 'frost', 'volt', 'terra', 'light', 'void'];
export const EL_COLOR = { neutral: '#e8ecf4', fire: '#ff8a3d', frost: '#7fdcff', volt: '#ffe14d', terra: '#a4d65e', light: '#fff3b0', void: '#c56bff' };
const strong = { frost: 'fire', fire: 'terra', terra: 'volt', volt: 'frost', light: 'void', void: 'light' };
export function elementMult(atk, def) {
  if (atk === 'neutral') return def === 'void' ? 0.8 : 1;
  if (atk === def) return 0.4;
  if (strong[atk] === def) return 1.6;
  if (strong[def] === atk && atk !== 'light' && atk !== 'void') return 0.7;
  return 1;
}

// c: { line, tier, level, stats }, g: summed gear/buff/passive mods -> derived combat stats
export function derive(c, g = {}) {
  const L = traits(c), m = (k) => g[k] || 0;
  const s = {};
  for (const k of STATS) s[k] = c.stats[k] + m(k);
  const lvl = c.level, tierHp = [1, 1.15, 1.35, 1.5, 1.65][c.tier - 1], tierSp = L.magic ? 1 : 1 + (c.tier - 1) * 0.2;
  const main = L.dexAtk ? s.dex : s.str, sub = L.dexAtk ? s.str : s.dex;
  const d = { s };
  d.hpMax = Math.floor((40 + lvl * L.hp * 8 + lvl * lvl * L.hp * 0.35) * tierHp * (1 + s.vit * 0.01) * (1 + m('hpp') / 100) + m('hp'));
  d.spMax = Math.floor((20 + lvl * L.sp * 3.2) * tierSp * (1 + s.int * 0.01) * (1 + m('spp') / 100) + m('sp'));
  d.atk = Math.floor((main + (main / 10) ** 2 + sub / 5 + s.luk / 5 + lvl / 3 + m('atk')) * (1 + m('atkp') / 100) * (1 + (L.pow || 0) * Math.min(1, lvl / 40))); // pow: physical classes keep pace with magic
  d.matk = Math.floor((s.int * 1.15 + (s.int / 8) ** 2 + s.dex / 6 + lvl / 3 + m('matk')) * (1 + m('matkp') / 100));
  d.def = Math.floor(m('def') * (1 + m('defp') / 100));
  d.sdef = Math.floor(s.vit * 0.6);
  d.mdef = Math.floor(m('mdef') + s.int / 4);
  d.hit = Math.floor(lvl + s.dex + m('hit') + 10);
  d.flee = Math.floor(lvl + s.agi + m('flee'));
  d.crit = 1 + s.luk * 0.3 + m('crit');
  d.critdmg = 1.4 + m('critdmg') / 100;
  // attacks per second
  d.aps = Math.min(4, L.aspd * (0.75 + s.agi * 0.012 + s.dex * 0.003) * (1 + m('aspdp') / 100));
  d.cast = Math.max(0.15, (1 - s.dex / 160) * (1 - m('castp') / 100));
  d.speed = Math.min(8, 4.2 * (1 + m('movep') / 100));
  d.range = L.range + m('range');
  d.hpRegen = 1 + d.hpMax / 180 + s.vit / 6 + d.hpMax * m('hpregen') / 100;
  d.spRegen = (c.tier + d.spMax / 90 + s.int / 7) * (1 + m('spregen') / 100);
  d.dmgred = Math.min(70, m('dmgred'));
  d.reflect = m('reflect'); d.lifesteal = m('lifesteal'); d.healp = m('healp'); d.sump = m('sump');
  d.cdp = Math.min(40, m('cdp')); d.spc = Math.min(50, m('spc')); d.rage = m('rage'); d.dbl = m('dbl'); d.nott = m('nott'); d.wall = m('wall');
  d.endow = g.endow || 'neutral';
  d.vs = g.vs || {}; d.res = g.res || {};
  return d;
}

export const hitChance = (hit, flee) => Math.min(1, Math.max(0.08, (82 + hit - flee) / 100));
export const defMult = (def) => 100 / (100 + def);
// a, b: combatants with { atk|matk, def, sdef, mdef, el, race, dmgred, vs, res }
export function damage(a, b, { mult = 1, mag = false, el = 'neutral', crit = false, rnd = Math.random } = {}) {
  const base = (mag ? a.matk : a.atk) * (0.92 + rnd() * 0.16) * mult;
  let d = mag ? base * defMult(b.mdef * 1.4) : crit ? base * (a.critdmg || 1.4) : base * defMult(b.def) - b.sdef * Math.min(1, mult);
  d *= elementMult(el, b.el || 'neutral');
  d *= 1 + ((a.vs && (a.vs[b.race] || 0) + (a.vs[b.boss ? 'boss' : 'normal'] || 0)) || 0) / 100;
  d *= 1 - Math.min(80, (b.res && b.res[el]) || 0) / 100;
  d *= 1 - (b.dmgred || 0) / 100;
  return Math.max(1, Math.floor(d));
}

// monster stat curves
export const mobHp = (l) => 28 + l * 14 + l * l * 0.28;
export const mobAtk = (l) => 7 + l * 3.2;
// heroes grow faster than a straight line: the common monsters go a little easier on those between ten and forty, who have got few skills and thin coats, and hit harder out in the fields after fifty
export const mobMood = (l, field = true) => 1 - 0.18 * Math.max(0, Math.min(1, (l - 5) / 6, (45 - l) / 11)) + (field ? 0.18 * Math.max(0, Math.min(1, (l - 48) / 14, (84 - l) / 5)) : 0);
export const mobDef = (l) => Math.round(l * 0.9);

export const refineRate = (r) => [1, 1, 1, 1, 0.8, 0.65, 0.5, 0.4, 0.3, 0.2][r] ?? 0; // chance to go from +r to +r+1
export const refineBonus = (slot, r) => (slot === 'weapon' ? { atk: r * 4 + Math.max(0, r - 6) * 6, matk: r * 4 + Math.max(0, r - 6) * 6 } : { def: r * 2 });
