// The happenings that somebody has been part of, and where the others tend to be. The rules are in shared/happen.js.
import { MAPS } from '../shared/maps.js';

const where = (l) => { if (!l) return 'Anywhere, outside the towns'; const n = l.map((k) => MAPS[k] && MAPS[k].name).filter(Boolean); return n.length > 3 ? `${n.slice(0, 3).join(', ')}, and ${n.length - 3} more` : n.join(', '); };
export const hapGame = { on_haps(m) { this.hapBook = m.l; this.ui.refresh('haps'); } };
export const hapUi = ({ h, btn }) => ({
  hapRow() { return h('div', { class: 'casetag' }, h('button', { type: 'button', onclick: () => { this.g.hapBook = null; this.send({ t: 'haps' }); this.open('haps', 'Happenings'); } }, h('b', {}, 'Happenings'), h('span', {}, 'What you were there for, and what you have missed'))); },
  w_haps() {
    const L = this.g.hapBook; if (!L) return [h('p', { class: 'mut' }, 'One moment.')]; const got = L.filter((q) => q[3]).sort((a, b) => b[3] - a[3]), not = L.filter((q) => !q[3]);
    return [h('p', { class: 'mut' }, `They begin by themselves, every few minutes, not far from somebody. Walk up, and you are part of it. ${got.length} of ${L.length} seen through.`), h('div', { class: 'scroll talebox' }, got.length > 0 && [h('h4', {}, 'You were there'), h('div', { class: 'tales' }, got.map(([n, m, w, k]) => h('article', { class: 'lived' }, h('header', {}, h('b', {}, n), h('span', {}, k === 1 ? 'Once' : k === 2 ? 'Twice' : `${k} times`)), h('p', {}, w), h('p', { class: 'mut' }, where(m)))))], not.length > 0 && [h('h4', {}, 'Not yet'), h('div', { class: 'askers' }, not.map(([n, m]) => h('div', { class: 'asker' }, h('b', {}, n), h('span', {}, where(m)))))]), h('div', { class: 'row' }, btn('Back to the tales', () => { this.close('haps', true); this.open('tales', 'Tales'); }, 'sm'))];
  },
});
