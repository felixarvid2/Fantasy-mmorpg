// Rebirth. At the very top there is nowhere left to go but round: level one again, any class, and one lasting gift from the life before.
import { LINES } from './classes.js';
import { ITEMS } from './items.js';
export const REBIRTH = false; // switched off for now: the Oracle does not offer it. Heroes who have already begun again keep what they were given
export const DAWNS = 5;
export const GIFTS = {
  hide: ['A thicker skin', { hpp: 8, defp: 4 }, 'It has been hit by everything, and it kept a list.'], hand: ['A surer hand', { atkp: 5, matkp: 5 }, 'It knows where to aim before you do.'], feet: ['Quicker feet', { movep: 3, aspdp: 4, flee: 8 }, 'They remember every red circle.'], luck: ['Better luck', { dropp: 12, crit: 3 }, 'You have had the bad sort already.'], mind: ['A longer memory', { xpp: 12, spp: 10 }, 'Every lesson only has to be learned one and a half times.'],
};
export const dawnMods = (x) => Object.entries(x.em || {}).map(([k, n]) => (GIFTS[k] ? Object.fromEntries(Object.entries(GIFTS[k][1]).map(([m, v]) => [m, v * n])) : {}));
export const dawnXp = (x) => (x.re ? 1.4 + 0.1 * Math.min(DAWNS, x.re) : 1); // the road is shorter when you know it
export const dawnStart = (re) => ({ pts: 6 + 14 * re, skp: 1 + 2 * re });

// what the ceremony chose is waiting in x2.dawn. Everything you own stays yours; what you were does not
export function reborn(p, count) {
  const c = p.c, x = c.x2, D = x.dawn; x.dawn = null; if (!D || !LINES[D.line] || !GIFTS[D.gift] || (x.re || 0) >= DAWNS || c.level < 70) return false; const L = LINES[D.line];
  x.re = (x.re || 0) + 1; x.em = x.em || {}; x.em[D.gift] = (x.em[D.gift] || 0) + 1; const old = [];
  for (const s of Object.keys(c.equip)) if (c.equip[s] && ITEMS[c.equip[s].id].slot !== 'costume' && s !== 'costume') { old.push(c.equip[s]); delete c.equip[s]; } c.inv.push(...old); // even into a full bag: nothing may be lost here
  const st = p.w.roll; void st; Object.assign(c, { line: D.line, tier: 1, level: 1, xp: 0, job: 1, jxp: 0, stats: { ...L.start }, skills: {}, quests: {}, done: ['p0', 'dawn'], hot: (c.hot || []).map((h) => (h && h.startsWith('i:') ? h : null)), ...dawnStart(x.re) });
  c.equip.weapon = p.w.roll(`w_${L.weapon}_1`, 0); c.equip.armor = p.w.roll(`a_${L.armor}_1`, 0); p.buffs = {}; for (const s of [...p.z.sums]) if (s.owner === p) p.z.remove(s); if (p.hidden) p.unhide();
  p.recompute(); p.hp = p.hpMax; p.sp = p.D.spMax; p.dirty = true; count(p, 'dawns', x.re, true); p.w.all({ t: 'sys', c: 'evo', m: `${c.name} has begun again${x.re > 1 ? `, for the ${['', '', 'second', 'third', 'fourth', 'fifth'][x.re]} time` : ''}. Somewhere, a star went out, and came back on.` }); p.send({ t: 'reborn', n: x.re, g: D.gift, l: D.line }); return true;
}
