// What a weapon shows of what it is: well refined ones shine, and unique ones look like the thing that they do. '' for an ordinary one, or a kind and a strength from 1 to 4.
import { ITEMS } from './items.js';
import { SKILLS } from './skills.js';
import { elOf } from './procs.js';
const FROM = { bleed: 'blood', poison: 'terra', slow: 'frost', stun: 'volt', sleep: 'void', burn: 'fire', mark: 'gold', freeze: 'frost' }, DOES = { gold: 'gold', leech: 'blood', reap: 'blood', frenzy: 'blood', heal: 'light', mend: 'light', cheer: 'light', shield: 'light', hush: 'void', hide: 'void', pull: 'void', again: 'volt', twin: 'volt', step: 'volt', cds: 'volt', ready: 'volt' };
const LINE = { strider: 'wind', caller: 'wind', shade: 'blood', gunner: 'gold', tinker: 'gold', acolyte: 'light', summoner: 'void', changer: 'fire', arcanist: 'void' }, seen = new Map();
export function nature(id) { // of a kind of weapon
  if (seen.has(id)) return seen.get(id); const I = ITEMS[id]; let k = I.glow || (I.proc && I.proc.el) || ''; if ((!k || k === 'neutral') && Array.isArray(I.fx)) for (const f of I.fx) if (f.do && (!k || k === 'neutral')) { const [a, b] = f.do[0], el = elOf(f); k = el !== 'neutral' ? el : a === 'status' ? FROM[b] || '' : a === 'cast' ? LINE[SKILLS[b].line] || '' : DOES[a] || ''; }
  k = k && k !== 'neutral' ? k : 'steel'; seen.set(id, k); return k;
}
export const strength = (I, r = 0) => Math.min(4, (I.proc ? 2 : I.uq || I.unique ? 1 : 0) + (r >= 10 ? 3 : r >= 7 ? 2 : r >= 4 ? 1 : 0));
export function gleam(equip) { const w = equip.weapon, I = w && ITEMS[w.id]; if (!I) return ''; const n = strength(I, w.r); return n ? `${nature(w.id)}${n}` : ''; }
