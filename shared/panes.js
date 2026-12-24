// The house with twelve windows: one lamp full of oil an evening, and the door when all of them are lit.
import { TALES, PANE_IDS } from './tales/index.js';
export const HOUSE = { map: 'haven', x: 31, y: 20, lv: 5 };
const day = () => Math.floor(Date.now() / 864e5);
export const lit = (c) => PANE_IDS.filter((k) => c.x2.tale && c.x2.tale[k]).length;
export const nextPane = (c) => PANE_IDS.find((k) => !(c.x2.tale && c.x2.tale[k])) || (c.x2.tale.pane13 ? null : 'pane13');
export const wantsOil = (c) => { const n = lit(c); return n > 0 && n < 12; };
export const fuel = (c) => c.x2.pane !== day(); // is there oil in her can this evening?
// may this one be entered? Those that are lit always, the next one if there is something to light it with
export function paneOpen(p, id) {
  const c = p.c, T = TALES[id]; if (!T || !T.pane) return false; if (p.w.dev && p.anyPane) return true; if (p.z.inst || !p.nearNpc((n) => n.role === 'panes')) { p.note('Wilhelmina stands outside the house, on the square in Haven.', 'info'); return false; } if (c.x2.tale && c.x2.tale[id]) return true; if (c.level < HOUSE.lv) { p.note(`Wilhelmina does not let anybody up the ladder before level ${HOUSE.lv}.`, 'warn'); return false; }
  if (id !== nextPane(c)) return false; if (id === 'pane13' || fuel(c) || p.count('lampoil')) return true; p.note('Her can is empty for tonight. Bring a flask of lamp oil, or come back tomorrow.', 'info'); return false;
}
export function panePaid(p, id, count) { // the first time that a window is lit
  const c = p.c, l = c.level, last = id === 'pane13'; if (!last) { if (fuel(c)) c.x2.pane = day(); else p.take('lampoil', 1); } const k = last ? 6 : 1.6;
  p.gain(l * l * 24 * k * p.w.xpRate, l * l * 18 * k * p.w.xpRate); const cr = Math.round(l * 70 * k); c.cr += cr; p.send({ t: 'got', it: 'credits', n: cr }); count(p, 'panes', lit(c), true); if (last) count(p, 'home12');
}
