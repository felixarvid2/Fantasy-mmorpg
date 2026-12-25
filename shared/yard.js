// The Practice Yard: eleven drills that teach how to fight, a field of straw to try things out on, and buttons to sew on. The rules; the drills themselves are in tales/yard.js.
import { DPS } from './craft/kit.js'; import { mobHp } from './formulas.js'; import { CALL, EVOLVE_BASE } from './classes.js';
const D = (name, sec, by, at, rule, tip, o = {}) => ({ name, sec, by, at, rule, tip, ...o });
// by: what a button is given for. 'down': how many have been knocked over, at least. 'miss': how many mistakes, at most, when the work is done
export const DRILLS = {
  hello: D('Good Morning', 40, 'down', [6, 10, 14], 'Knock over as many as you can. For everyone who falls down, another one comes.', 'Your quick skills are for one that is almost down. Keep the big ones for one that is fresh.'),
  rows: D('All at Once', 50, 'down', [2, 4, 6], 'They come in fives. When the first one falls, the others have five seconds left. Whoever is standing after that helps the rest up again.', 'Do not hit one of them until it falls. Hit all of them until they wobble.', { of: 'rows' }),
  floor: D('Mind the Floor', 40, 'miss', [5, 2, 0], 'When the floor turns red, do not be there.', 'Do not run far. One step is enough, as long as it is the right one.'),
  flag: D('The One with the Flag', 45, 'down', [5, 9, 13], 'Only the one with the flag counts. The flag gets passed on when it falls, and also when you take too long.', 'Tab, or a tap, picks another target. Look for the flag first, and move your hands after.', { of: 'flags' }),
  back: D('Round the Back', 50, 'down', [3, 5, 8], 'They have got shields, in front. They turn round, but they are slow about it.', 'Walk past them, and not away from them. Whoever stands close has the shorter way round.'),
  baker: D('Not the Baker', 45, 'down', [6, 10, 14], 'Bakers have got to walk through here to get to work. Each one that you hit costs you one.', 'What hits everybody, hits everybody. Look at who is standing there before you throw it.'),
  pie: D('The Pie', 55, 'down', [2, 4, 6], 'There is a pie on the table. It has got six slices. They would like to have it.', 'The one that is nearest to the pie, and not the one that is nearest to you. If you can slow them down, now is the time.', { of: 'slices' }),
  big: D('Moving House', 60, 'miss', [6, 3, 1], 'He has got a mattress, and he wants to put it down exactly where you are. Bring him down before the time is up, and do not get run over.', 'It is heavy. When he puts it down to get his breath back, that is your turn. Hit, walk, hit, walk. Nobody has ever won an argument with a mattress by standing still.'),
  stop: D('Stop When I Say Stop', 50, 'miss', [5, 2, 0], 'Hit him. When he puts out his spikes, stop. Bring him down before the time is up.', 'You stop hitting by walking a step. A big skill that is halfway out when the spikes come is your own fault.'),
  monday: D('Monday Morning', 70, 'down', [8, 13, 18], 'Everything at once. The floor, the bakers, the ones who want to be knocked over. That is what it is like out there.', 'If it gets too much, do one thing. Then do the next thing. That is all that anybody does.'),
  exam: D('The Colonel', 150, 'miss', [10, 6, 3], 'Me.', 'You know all of it already.', { need: 12 }),
}, DRILL_IDS = Object.keys(DRILLS), BUTTONS = ['Straw button', 'Brass button', 'Gold button'], ALL = DRILL_IDS.length * 3;
export const RANKS = [[0, 'Sack'], [3, 'Private'], [9, 'Corporal'], [16, 'Sergeant'], [23, 'Captain'], [28, 'Major'], [33, 'Colonel']];
export const rankOf = (n) => RANKS.filter(([k]) => n >= k).at(-1)[1];
export const buttonsOf = (r) => DRILL_IDS.reduce((a, k) => a + ((r && r.b && r.b[k]) || 0), 0);
export const openDrill = (r, k) => Object.hasOwn(DRILLS, k) && buttonsOf(r) >= (DRILLS[k].need || 0);
// how many buttons a result is worth
export const worth = (k, down, miss, done) => { const T = DRILLS[k]; return T.by === 'down' ? T.at.filter((n) => down >= n).length : done ? T.at.filter((n) => miss <= n).length : 0; };
// what a hero of this kind ought to be able to do in a second. Whoever does more gets sturdier straw
export function ought(c) { const t = Math.min(5, c.tier || 1), L = DPS[c.line], b = c.br && t > 2 ? 3 : 0, base = L && t > 1 ? L[t - 2 + b] : 45, at = L && t > 1 ? EVOLVE_BASE[t - 1] : CALL.lv; return base * (mobHp(c.level) / mobHp(at)); }
export const might = (c) => { const r = yardOf(c), o = ought(c); return Math.max(o * 0.5, r.w ? r.w * (mobHp(c.level) / mobHp(r.l || c.level)) : o * 0.75); };
export const yardOf = (c) => (c.x2.yd = c.x2.yd || { b: {}, n: 0, w: 0, l: 0 });
const num = (v, a, b) => (Number.isFinite(+v) ? Math.max(a, Math.min(b, +v)) : a);
export function cleanYard(c) { const r = c.x2.yd; if (r === undefined) return; if (!r || typeof r !== 'object' || Array.isArray(r)) { delete c.x2.yd; return; } const b = {}; for (const k of DRILL_IDS) { const v = r.b && Object.hasOwn(r.b, k) ? Math.floor(num(r.b[k], 0, 3)) : 0; if (v) b[k] = v; } c.x2.yd = { b, n: Math.floor(num(r.n, 0, 1e9)), w: num(r.w, 0, 1e9), l: Math.floor(num(r.l, 0, 999)), ...(r.d ? { d: Math.floor(num(r.d, 0, 1e7)), k: Math.floor(num(r.k, 0, 99)) } : {}), ...(r.end ? { end: 1 } : {}) }; }
export const YARD_OPS = { yd(p, m) { const V = p.z && p.z.stage && p.z.stage.yd; if (V && V.free && ['el', 'fresh', 'race'].includes(m.a)) V.free(m.a, String(m.k || '')); } };
