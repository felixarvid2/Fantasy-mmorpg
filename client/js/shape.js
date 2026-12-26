// Being something else (shared/shape.js): what the others see, and the wardrobe with everything that a Changeling has ever been.
import { MOBS } from '../shared/monsters.js';
import { kindOf } from '../shared/shape.js';
import { MOB_IDS } from '../shared/monsters.js';
import { beastMug } from './faces.js';
import { sfx } from './audio.js';

export const shapeGame = {
  on_skin(m) { const e = this.ents.get(m.i); if (!e) return; e.mf = m.m || ''; e.scale = m.m && m.sc !== 1 ? m.sc : e.sc0 || 0; e.growTo = 0; const F = this.r.fx; F.puff(e.x, e.y, 7, 0.7, 'dust'); F.burst(e.x, e.y, 24, 'gold', 16, 2); if (m.i === this.id) { sfx(m.m ? 'poof' : 'gust'); if (this.ui.refresh) this.ui.refresh('closet'); } },
  on_closet(m) { this.closet = { ...m, till: performance.now() + 39000 }; this.ui.closetQ = ''; this.ui.open('closet', 'The Wardrobe'); },
};

export const shapeUi = ({ h, btn }) => ({
  w_closet() {
    const C = this.g.closet; if (!C) return [h('p', { class: 'mut' }, 'It is shut.')]; const pick = (m) => { this.send({ t: 'wear', m }); this.close('closet'); }, all = MOB_IDS.filter((k) => !MOBS[k].boss).length, L = [...C.l].sort((a, b) => MOBS[a].level - MOBS[b].level);
    return [h('div', { class: 'closet' }, h('p', { class: 'lead' }, `${L.length} ${L.length === 1 ? 'face' : 'faces'} on the rail, out of some ${Math.floor(all / 10) * 10}. ${C.b ? `Your shapes are ${C.b}% stronger for it. ` : ''}Every ten kinds make all of your shapes one percent stronger, up to twenty.`),
      C.on && h('p', {}, btn(`Hang up ${MOBS[C.on].name}`, () => pick(''))),
      h('div', { class: 'rail', role: 'group', 'aria-label': 'Everything that you have been' }, L.map((k) => h('button', { type: 'button', class: k === C.on ? 'on' : '', 'aria-label': `${MOBS[k].name}: ${kindOf(k)}`, onclick: () => pick(k) }, beastMug(k, MOBS[k].boss ? 0.6 : 1.1), h('b', {}, MOBS[k].name), h('small', {}, `${kindOf(k)}${MOBS[k].el !== 'neutral' ? `, ${MOBS[k].el}` : ''}`)))))];
  },
});
