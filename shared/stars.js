// After level 80 experience is not lost: it fills star ranks. Every rank gives a point, and points light stars on a map of ten constellations.
// Small stars cost one point and give numbers. The last star of a constellation costs three, and gives an effect of its own (the same kind that unique gear has).
import { needBase } from './formulas.js';
import { BASE_CAP } from './classes.js';
import { addMods } from './items.js';
import { C, hit, crit, kill, dodge, skill, pet, every, low, nth, when, per, on } from './fxkit.js';

export const STAR_CAP = 140, KEY_COST = 3;
export const needStar = (r) => Math.round(needBase(BASE_CAP - 1) * (0.5 + 0.03 * r));
// name, colour, what it says, five numbers for the small stars (left, right, middle), and the last star
const K = (id, name, color, says, a, b, m, key) => ({ id, name, color, says, a, b, m, key });
export const SIGNS = [
  K('hammer', 'The Hammer', '#ff9a6a', 'It is always about to come down.', { atkp: 2.5 }, { critdmg: 5 }, { atkp: 2, hit: 8 }, ['The Second Blow', [nth('hit', 7, ['twin', 90])]]),
  K('inkwell', 'The Inkwell', '#9a8cff', 'Somebody dipped the night in it.', { matkp: 2.5 }, { castp: 2.5 }, { matkp: 2, sp: 60 }, ['Written Twice', [skill(9, 4, ['again', 70])]]),
  K('turtle', 'The Turtle', '#7fe0a0', 'It carries the other ones.', { hpp: 3 }, { def: 14, mdef: 10 }, { hpp: 2, dmgred: 1.5 }, ['In Goes the Head', [low(45, ['shield', 35, 10], ['clean']), when('shield', { atkp: 8, matkp: 8 })]]),
  K('fox', 'The Fox', '#ffb347', 'It was not there a moment ago.', { flee: 14 }, { crit: 2.5 }, { movep: 2.5, flee: 8 }, ['Where Did It Go?', [dodge(35, 3, ['burst', 'light', 1.4, 2.4], ['buff', 5, { crit: 12, critdmg: 15 }])]]),
  K('hive', 'The Hive', '#ffd45e', 'Nine hundred small ones, pretending to be one.', { sump: 5 }, { hpp: 2.5 }, { sump: 4, atkp: 1, matkp: 1 }, ['We, the Undersigned', [per('pet', 6, { atkp: 2.5, matkp: 2.5 }), pet(9, 3, ['chain', 'light', 1.2, 4])]]),
  K('candle', 'The Candle', '#fff0b0', 'It has been burning since before there was anybody to see it.', { healp: 5 }, { hpregen: 0.3, spregen: 8 }, { healp: 4, hpp: 1.5 }, ['Somebody Left It On', [kill(3, ['mend', 6], ['sp', 5]), every(20, ['mend', 8])]]),
  K('clock', 'The Clock', '#7fe8ff', 'It is a quarter past.', { aspdp: 2.5 }, { cdp: 2 }, { aspdp: 2, castp: 1.5 }, ['Ten Seconds in Hand', [nth('skill', 9, ['cds', 6]), every(30, ['ready'])]]),
  K('stormbird', 'The Stormbird', '#c8d2ff', 'It only lands once, and it is the ground that is sorry.', { critdmg: 5 }, { res: { volt: 6, fire: 6 } }, { crit: 2, atkp: 1, matkp: 1 }, ['Out of a Clear Sky', [crit(16, 3.5, C('thunder', 6))]]),
  K('magpie', 'The Magpie', '#e08cff', 'One for sorrow. The rest are for the shed.', { dropp: 4 }, { luk: 5 }, { dropp: 3, luk: 3 }, ['Oh, Shiny', [kill(6, ['gold', 6]), on('kill', 4, 20, ['find', 'glass', 1]), per('uniq', 10, { atkp: 1, matkp: 1, hpp: 0.6 })]]),
  K('door', 'The Door', '#ff8aa8', 'It is open. It has always been open. Go on.', { vs: { boss: 3 } }, { res: { void: 6, light: 6 } }, { vs: { boss: 2 }, dmgred: 1 }, ['Not Today', [when('boss', { dmgred: 8, atkp: 6, matkp: 6 }), hit(8, 3, ['reap', 9])]]),
];
// every constellation is the same nine stars: 0-1 lead in, 2-3-6 go left, 4-5-7 go right, 8 closes it. 3 and 5 touch the neighbours
const LINKS = [[0, 1], [1, 2], [2, 3], [3, 6], [1, 4], [4, 5], [5, 7], [6, 8], [7, 8]];
export const STARS = {};
SIGNS.forEach((s, k) => {
  const give = [s.m, s.m, s.a, s.a, s.b, s.b, s.a, s.b, null], n = SIGNS.length;
  for (let i = 0; i < 9; i++) STARS[`${s.id}.${i}`] = { id: `${s.id}.${i}`, sign: k, i, cost: i === 8 ? KEY_COST : 1, mods: give[i], name: i === 8 ? s.key[0] : '', fx: i === 8 ? s.key[1] : null, to: [] };
  void n;
});
const tie = (a, b) => { STARS[a].to.push(b); STARS[b].to.push(a); };
SIGNS.forEach((s, k) => { for (const [a, b] of LINKS) tie(`${s.id}.${a}`, `${s.id}.${b}`); tie(`${s.id}.5`, `${SIGNS[(k + 1) % SIGNS.length].id}.3`); });
export const STAR_IDS = Object.keys(STARS);

export const starsOf = (x) => (x.star = x.star || { r: 0, xp: 0, n: [] });
export const spent = (st) => st.n.reduce((n, k) => n + (STARS[k] ? STARS[k].cost : 0), 0);
export const left = (st) => st.r - spent(st);
export const canLight = (st, id) => { const S = Object.prototype.hasOwnProperty.call(STARS, id) ? STARS[id] : null; return !!S && !st.n.includes(id) && left(st) >= S.cost && (S.i === 0 || S.to.some((q) => st.n.includes(q))); };
export function starMods(x) { const st = x.star, g = {}; if (!st || !st.n.length) return []; for (const k of st.n) if (STARS[k] && STARS[k].mods) addMods(g, STARS[k].mods); return [g]; }
export function starBoons(x) { const st = x.star, out = []; if (st) for (const k of st.n) if (STARS[k] && STARS[k].fx) STARS[k].fx.forEach((f, i) => out.push([`star.${STARS[k].sign}.${i}`, f, STARS[k].name])); return out; }
// experience of a hero who has nothing left to learn. Gives the number of ranks gained
export function starXp(x, xp) { const st = starsOf(x); if (st.r >= STAR_CAP) { st.xp = 0; return 0; } st.xp += xp; let n = 0; while (st.r < STAR_CAP && st.xp >= needStar(st.r)) { st.xp -= needStar(st.r); st.r++; n++; } return n; }
