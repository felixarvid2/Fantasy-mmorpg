// Odd Things, as you see them: a glint on whatever you have not looked at yet, a card with a few words, and the hints on the map.
import { ODD, ODD_IDS, LAST, oddOf } from '../shared/odd.js';
import { MAPS } from '../shared/maps.js';
import { A } from './assets.js';
import { sfx } from './audio.js';

export const oddGame = {
  on_odd(m) {
    const x = this.ext; if (x && m.new) { x.odd = [...(x.odd || []).filter((k) => k !== m.k), m.k]; } const e = [...this.ents.values()].find((q) => q.od === m.k); if (m.new && e) { this.r.fx.rise(e.x, e.y, 0.8, 'gold', 26); this.r.fx.ring(e.x, e.y, 1.2, 'gold', 0.5); } sfx(m.new ? (m.page ? 'good' : 'find') : 'page'); this.ui.oddAt = m; const q = oddOf(m.k); this.ui.close('odd', true); this.ui.open('odd', q.name);
  },
  oddSeen(k) { const x = this.ext; return !!(x && x.odd && x.odd.includes(k)); },
};
// three small stars, one after the other
export function drawGlint(r, e, x, top) {
  const g = r.o, d = r.dpr, t = r.t * 1.3 + e.i, h = Math.max(24, Math.min(70, (e.top || 34) * r.k)); g.fillStyle = '#fff3b0'; g.strokeStyle = 'rgba(70, 38, 10, .8)'; g.lineWidth = 2.5 * d; g.lineJoin = 'round';
  for (let i = 0; i < 3; i++) { const q = (t + i * 0.9) % 2.7; if (q > 1.5) continue; const s = Math.sin((q / 1.5) * Math.PI) * 15, X = x + [-20, 19, 2][i], Y = top + h * [0.55, 0.3, 0.05][i]; g.beginPath(); for (let k = 0; k < 8; k++) { const R = k % 2 ? s * 0.3 : s; g.lineTo((X + Math.cos(k * 0.7854) * R) * d, (Y + Math.sin(k * 0.7854) * R) * d); } g.closePath(); g.stroke(); g.fill(); }
}
export const oddUi = ({ h, btn }) => ({
  oddPic(k, s = 120) { const q = oddOf(k), f = A.props[q.prop], c = h('canvas', { width: s, height: s, class: 'oddpic' }); if (f) { const g = c.getContext('2d'), z = Math.min((s - 8) / f[2], (s - 8) / f[3], 2); g.imageSmoothingEnabled = false; g.drawImage(A.propImg, f[0], f[1], f[2], f[3], (s - f[2] * z) / 2, (s - f[3] * z) / 2, f[2] * z, f[3] * z); } return c; },
  w_odd() {
    const m = this.oddAt; if (!m) return []; const q = oddOf(m.k), n = (this.g.ext.odd || []).length, mine = (this.g.ext.odd || []).filter((k) => oddOf(k).map === q.map).length;
    return [h('div', { class: 'oddcard' }, this.oddPic(m.k), h('p', {}, q.text)), m.new ? h('p', { class: 'mut' }, m.page ? `That was the last of the three in ${MAPS[q.map].name}. There is something extra in your bag. ${n} of ${ODD_IDS.length} in the whole world.` : `An odd thing, ${mine} of 3 in ${MAPS[q.map].name}. The map has a hint for each of the others.`) : null, m.all ? h('div', { class: 'oddcard last' }, h('p', {}, h('b', {}, LAST.name), h('br'), LAST.text)) : null, h('div', { class: 'row' }, btn('Go on', () => this.close('odd'), 'pri'))];
  },
  // under an area on the map: what has been found there, and a hint for what has not
  oddRow(map) { const L = ODD[map]; if (!L || !this.g.ext) return null; const n = L.filter((_, i) => this.g.oddSeen(`${map}${i}`)).length; return h('div', { class: 'odds' }, h('h4', {}, 'Odd things ', h('span', {}, `${n} of 3 here, ${(this.g.ext.odd || []).length} of ${ODD_IDS.length} in the world`)), h('ul', {}, L.map((q, i) => { const k = `${map}${i}`; return h('li', {}, this.g.oddSeen(k) ? h('button', { type: 'button', class: 'lnk', onclick: () => { this.oddAt = { k }; this.close('odd', true); this.open('odd', q[2]); } }, q[2]) : h('i', {}, q[3])); }))); },
});
