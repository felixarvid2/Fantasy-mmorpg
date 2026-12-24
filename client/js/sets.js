// Sets, as you see them: four tabs above the bag, Alt and a number to change, and a line on every piece that belongs to one.
import { SETS, dressed, inSets } from '../shared/sets.js';
import { SLOTS } from '../shared/items.js';
import { sfx } from './audio.js';

export const setGame = { on_setok() { sfx('equip'); } };
export function setUi({ h, btn }) {
  return {
    wearSet(i) { const L = (this.g.ext && this.g.ext.sets) || []; if (!L[i]) return this.toast(`There is no set ${i + 1} yet. You make one in the bag.`, 'info'); this.send({ t: 'set', a: 'wear', i }); },
    setRow() {
      const g = this.g, L = (g.ext && g.ext.sets) || [], open = this.setOpen, s = open != null && L[open], turn = (i) => { this.setOpen = this.setOpen === i ? null : i; this.setAsk = false; this.refresh('bag'); };
      const row = h('div', { class: 'sets', role: 'group', 'aria-label': 'Sets' }, Array.from({ length: SETS }, (_, i) => { const q = L[i]; return h('span', { class: `${q ? '' : 'none'} ${q && dressed(q, g.eq) ? 'on' : ''}` }, h('button', { type: 'button', title: q ? `Put on ${q.n} (Alt+${i + 1})` : 'Remember what you are wearing, and what is on your keys', onclick: () => { if (q) this.wearSet(i); else { this.send({ t: 'set', a: 'save', i }); this.setOpen = i; } } }, h('small', {}, i + 1), q ? q.n : 'Save'), q && h('button', { type: 'button', class: 'more', 'aria-label': `Change ${q.n}`, 'aria-expanded': open === i, onclick: () => turn(i) }, open === i ? '▴' : '▾')); }));
      if (!s) return row; const have = new Set([...g.inv, ...Object.values(g.eq)].filter((q) => q && q.u).map((q) => q.u)), lost = SLOTS.filter((k) => s.e[k] && !have.has(s.e[k])).length; let name;
      const keep = () => { if (name.value.trim() && name.value.trim() !== s.n) this.send({ t: 'set', a: 'name', i: open, n: name.value }); };
      return [row, h('div', { class: 'setedit' }, name = h('input', { type: 'text', value: s.n, maxlength: 11, 'data-hold': 1, 'aria-label': 'What to call this set', onchange: keep, onkeydown: (e) => { if (e.key === 'Enter') { e.preventDefault(); keep(); name.blur(); } } }), btn('Save what I wear now', () => { this.send({ t: 'set', a: 'save', i: open, n: name.value }); this.setOpen = null; }, 'sm pri'), this.setAsk ? btn('Really forget it?', () => { this.send({ t: 'set', a: 'drop', i: open }); this.setOpen = null; this.setAsk = false; }, 'sm bad') : btn('Forget', () => { this.setAsk = true; this.refresh('bag'); }, 'sm ghost'), h('small', { class: 'mut' }, `${Object.keys(s.e).length} pieces and your keys${lost ? `. ${lost} of them you no longer have` : ''}`))];
    },
    setNote(it) { const n = it.u && this.g.ext && inSets(this.g.ext)[it.u]; return n ? h('p', { class: 'mut' }, `In your ${n.length > 1 ? 'sets' : 'set'} ${n.join(' and ')}`) : null; },
  };
}
