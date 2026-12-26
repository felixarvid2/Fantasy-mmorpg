// Being something else. A Changeling's shapes are long buffs: `p.skin = { k, m, sc, el }` says which one, and everybody who looks at the hero sees that monster.
// Animals learned by heart have their numbers in the skill itself (`form`). Whoever takes the other road borrows them: from the monster they point at (`borrow`), or from the wardrobe (`closet`).
import { SKILLS, lv } from './skills.js';
import { MOBS } from './monsters.js';
import { elementMult } from './formulas.js';

const KIND = {
  slime: { hpp: 14, hpregen: 0.8, dmgred: 2 }, beast: { atkp: 8, movep: 9, crit: 4 }, machine: { defp: 16, dmgred: 4, aspdp: 3 }, plant: { hpregen: 1.4, hpp: 7, def: 10 }, spirit: { flee: 18, crit: 5, movep: 5 },
  golem: { defp: 20, hpp: 10, dmgred: 5, movep: -6 }, humanoid: { atkp: 6, aspdp: 7, hit: 10 }, undead: { atkp: 7, lifesteal: 2.2, critdmg: 6 }, dragon: { atkp: 11, hpp: 6, critdmg: 10 }, alien: { crit: 7, critdmg: 14, aspdp: 3 },
};
const FEEL = { slime: 'hard to hurt, soft to touch', beast: 'quick and sharp', machine: 'plated', plant: 'always growing back', spirit: 'hardly there', golem: 'a wall with opinions', humanoid: 'good with its hands', undead: 'thirsty', dragon: 'terrible', alien: 'all angles' };
export const kindOf = (m) => FEEL[MOBS[m].race] || 'nothing in particular';
export const canBe = (m, boss) => { const M = MOBS[m]; return !!M && !!KIND[M.race] && !M.hid && (!M.boss || !!boss); };
export const closetOf = (c) => (Array.isArray(c.x2.skins) ? c.x2.skins : []);
export const closetBonus = (c) => Math.min(20, Math.floor(closetOf(c).length / 10)); // one more for every ten kinds
// what it is like to be one of them, at a level of the skill
export function borrowed(m, l) {
  const M = MOBS[m], k = 0.8 + 0.16 * l, o = { atkp: 9 + 3 * l };
  for (const q in KIND[M.race]) o[q] = (o[q] || 0) + KIND[M.race][q] * k; if (M.size === 'L') o.hpp = (o.hpp || 0) + 6 * k; if (M.size === 'S') o.flee = (o.flee || 0) + 8 * k; if (M.boss) o.atkp += 5 * k;
  for (const q in o) o[q] = +o[q].toFixed(1); if (M.el !== 'neutral') Object.assign(o, { endow: M.el, res: { [M.el]: Math.round(12 * k) } }); return o;
}
export function shapeMods(p, s, l, m) {
  const o = m ? borrowed(m, l) : {}, up = 1 + ((p.D.shapep || 0) + closetBonus(p.c)) / 100; if (!m) for (const q in s.mods) o[q] = Array.isArray(s.mods[q]) ? lv(s.mods[q], l) : s.mods[q];
  for (const q in o) if (typeof o[q] === 'number' && o[q] > 0) o[q] = +(o[q] * up).toFixed(1); return o;
}
const show = (p) => p.z.near(p, { t: 'skin', i: p.id, m: p.skin ? p.skin.m : '', sc: p.skin ? p.skin.sc : 1 });
// takes the shape off. Without `quiet` the hero gets their own numbers back at once
export function undress(p, quiet) { const S = p.skin; if (!S) return false; p.skin = null; if (p.buffs[S.k]) { delete p.buffs[S.k]; p.z.near(p, { t: 'bf', i: p.id, k: S.k, on: 0 }); } show(p); if (!quiet) p.recompute(true); return true; }
export function wear(p, k, l, m, sc) {
  const s = SKILLS[k]; undress(p); p.skin = { k, m: m || s.form, sc: sc || s.sc || 1, el: m ? MOBS[m].el : s.mods.endow || 'neutral' }; p.buff(k, lv(s.dur, l), shapeMods(p, s, l, m)); show(p);
}
const known = (p) => p.c.skills.borrowshape || 1;
const small = (m) => (MOBS[m].boss ? 0.62 : 1); // nobody would believe it at full size
export function turn(w, p, k, l, t) {
  const s = SKILLS[k];
  if (s.closet) { if (!closetOf(p.c).length) return p.note('The wardrobe is empty. Borrow a face from a monster first.', 'warn'); p.closetAt = w.now + 40; return p.send({ t: 'closet', l: closetOf(p.c), on: p.skin ? p.skin.m : '', b: closetBonus(p.c) }); }
  if (!s.borrow) { if (p.skin && p.skin.k === k) return void undress(p); return wear(p, k, l); }
  if (!t || t.k !== 'm') return p.note('Only monsters. People need their faces.', 'warn'); const m = t.mob;
  if (p.skin && p.skin.k === k && p.skin.m === m) return void undress(p);
  if (!canBe(m, p.c.skills.bossshape)) return p.note(MOBS[m].boss ? 'That face is too important for you. For now.' : 'There is nothing to take hold of.', 'warn');
  const L = closetOf(p.c); if (!L.includes(m)) { p.c.x2.skins = [...L, m]; p.note(`New in the wardrobe: ${MOBS[m].name}. ${L.length + 1} ${L.length ? 'kinds' : 'kind'} so far.`, 'good'); if ((L.length + 1) % 10 === 0 && L.length < 200) p.note('Ten more kinds. All of your shapes are a little stronger.', 'good'); }
  wear(p, k, l, m, small(m));
}
// chosen in the wardrobe window
export function fromCloset(w, p, m) {
  if (p.dead || !(p.closetAt > w.now) || !p.c.skills.wearagain || w.stunned(p)) return; if (m === '') { p.closetAt = 0; undress(p); return; }
  if (typeof m !== 'string' || !closetOf(p.c).includes(m) || !canBe(m, p.c.skills.bossshape)) return; p.closetAt = 0; wear(p, 'borrowshape', known(p), m, small(m));
}
// a blow that would have been the last one: the shape takes it
export function spared(w, p) {
  if (!p.skin || !p.D.spare || p.duel || w.now < (p.spareAt || 0)) return false; p.spareAt = w.now + 90; undress(p); p.hp = Math.max(1, p.hpMax * Math.min(80, p.D.spare) / 100); p.grace = w.now + 1.5;
  p.z.near(p, { t: 'fx', k: 'nottoday', i: p.id, b: p.id, x: +p.x.toFixed(2), y: +p.y.toFixed(2), d: p.d }); p.note('That was only the shape.', 'good'); p.meHp(); return true;
}
// a borrowed face is never a disadvantage: what its element would lose is let off, and its own kind does not see it coming
export const kin = (a, b, el) => { const f = elementMult(el, b.st && b.st.freeze ? 'frost' : b.el || 'neutral'); return (f < 1 ? 1 / Math.max(0.25, f) : 1) * (a.skin.m === b.mob ? 1.2 : 1); };
// how much more a skill does because of what the hero is at the moment
export const suits = (p, s) => (!p.skin ? 1 : 1 + ((s.skin || 0) + (s.suit && s.suit[0].includes(p.skin.k) ? s.suit[1] : 0)) / 100);
