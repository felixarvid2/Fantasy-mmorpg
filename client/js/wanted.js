// Posters: brown paper, one nail, a face that did not sit for the picture.
import { OUTLAWS, OUTLAW_IDS } from '../shared/wanted.js';
import { MAPS, hash } from '../shared/maps.js';
import { ITEMS } from '../shared/items.js';
import { monsterSheet, canvas } from './assets.js';
import { sfx } from './audio.js';

function face(id, W, H, dark) { // the culprit in two inks
  const c = canvas(W, H), g = c.getContext('2d'); c.className = 'mugshot'; g.imageSmoothingEnabled = false; let n = 0; const go = () => {
    const s = monsterSheet(OUTLAWS[id].look); if (!s) { if (n++ < 80) setTimeout(go, 120); return; } const f = s.meta.frames.idle10 || s.meta.frames.idle1 || Object.values(s.meta.frames)[0]; if (!f) return; const k = Math.max(1, Math.min(4, Math.min(W * 0.86 / f[2], H * 0.92 / f[3]))), w = f[2] * k, q = f[3] * k; g.clearRect(0, 0, W, H); g.drawImage(s.img, f[0], f[1], f[2], f[3], Math.round((W - w) / 2), Math.round(H - q - 2), Math.round(w), Math.round(q));
    g.globalCompositeOperation = 'source-atop'; g.fillStyle = '#808080'; const m = g.getImageData(0, 0, W, H), d = m.data; for (let i = 0; i < d.length; i += 4) if (d[i + 3]) { const v = (d[i] * 0.35 + d[i + 1] * 0.5 + d[i + 2] * 0.15) / 255, t = dark ? 0.12 : Math.min(1, Math.round(v * 5.4) / 5), a = [58, 34, 24], b = [236, 208, 156]; for (let j = 0; j < 3; j++) d[i + j] = a[j] + (b[j] - a[j]) * t; } g.putImageData(m, 0, 0);
  }; go(); return c;
}
export const wantedGame = {
  on_wanted(m) { const U = this.ui; this.wanted = m; U.quests(); if (m.caught) { const O = OUTLAWS[m.caught]; U.nabbed = m; sfx('evolve'); U.open('wanted', 'Wanted'); U.refresh('wanted'); U.banner('Caught', O.name); } else { if (m.took) sfx('good'); U.refresh('wanted'); } },
  on_wantup(m) { sfx('boss'); this.ui.banner(OUTLAWS[m.k].name, 'Wanted'); this.r.fx.jolt(6); },
};
export const wantedUi = ({ h, btn }) => {
  const poster = (id, foot, stamp, big) => { const O = OUTLAWS[id], q = hash(OUTLAW_IDS.indexOf(id), 3, 9); return h('article', { class: `poster ${stamp ? 'nabbed' : ''} ${big ? 'big' : ''}`, style: `--r:${((q - 0.5) * 3).toFixed(2)}deg` }, h('i', { class: 'nail' }), h('h3', {}, 'Wanted'), face(id, 132, 104), h('b', {}, O.name), h('p', {}, O.crime), h('small', {}, `Level ${O.lv}. ${MAPS[O.at[0]].name}`), foot, stamp && h('span', { class: 'stamp' }, stamp)); };
  return {
    wantedRow() { const W = this.g.wanted; if (!W || !W.on) return null; const O = OUTLAWS[W.on]; return h('div', { class: 'chartbox' }, h('button', { type: 'button', class: 'chartrow', onclick: () => { this.nabbed = null; this.open('wanted', 'Wanted'); this.refresh('wanted'); } }, h('b', {}, `✶ Wanted: ${O.name}`), h('span', {}, `${MAPS[O.at[0]].name}. Read the clue`))); },
    wantedAt(n, o) { if (n.id === 'captain' || n.id === 'harbormaster') o('Wanted posters', 'Three faces, three clues', () => { this.nabbed = null; this.send({ t: 'wanted', a: 'see' }); this.close('npc', true); this.open('wanted', 'Wanted'); }); },
    w_wanted() {
      const g = this.g, W = g.wanted, N = this.nabbed; if (!W) return [h('p', { class: 'mut' }, 'The paste is still wet.')];
      if (N) { const O = OUTLAWS[N.caught]; return [h('div', { class: 'nab' }, poster(N.caught, null, 'Caught', 1), h('div', {}, h('p', { class: 'chartsay' }, `“${O.out}”`), h('ul', { class: 'loot' }, h('li', {}, `${N.cr.toLocaleString('en-US')} credits${N.back ? `, and ${N.back.toLocaleString('en-US')} of that is what they took from you, twice over` : ''}`), N.loot.map(([id, n]) => h('li', {}, `${ITEMS[id].name}${n > 1 ? ` × ${n}` : ''}`))), h('p', { class: 'mut' }, N.first ? 'First time behind bars: double pay.' : 'They know the cell by now. They have got a favourite corner.'), btn('Good', () => { this.nabbed = null; this.close('wanted'); }, 'pri')))]; }
      if (W.on) { const O = OUTLAWS[W.on]; return [h('div', { class: 'nab' }, poster(W.on, null, '', 1), h('div', {}, h('h4', {}, 'What people say'), h('p', { class: 'clue' }, O.clue), h('div', { class: 'row' }, g.mapId !== O.at[0] && btn(`Show me ${MAPS[O.at[0]].name}`, () => { this.showPlace(O.at[0]); this.close('wanted', true); }, 'pri'), btn('Put the poster back', () => this.send({ t: 'wanted', a: 'drop' }), 'ghost sm')), h('p', { class: 'mut' }, 'The arrow finds the area. The rest is up to you.')))]; }
      const at = (g.r.m && g.r.m.npcs || []).some((n) => (n.id === 'captain' || n.id === 'harbormaster') && Math.hypot(n.x - g.my.x, n.y - g.my.y) < 6), low = (O) => g.me.level < O.lv - 9;
      return [h('div', { class: 'wall' }, W.up.map((id) => poster(id, W.paid.includes(id) ? null : low(OUTLAWS[id]) ? h('small', { class: 'warnish' }, `From level ${OUTLAWS[id].lv - 9}`) : at ? btn('Take the poster', () => this.send({ t: 'wanted', a: 'take', k: id }), 'sm pri') : h('small', {}, 'Ask Captain Rook in Haven, or in Vael'), W.paid.includes(id) ? 'Caught' : ''))), h('p', { class: 'mut' }, `New posters go up in ${Math.max(1, Math.round(W.left / 60))} minutes. The first arrest of each pays double.`), h('h4', {}, `Your wall: ${Object.keys(W.got).length} of ${OUTLAW_IDS.length}`), h('div', { class: 'cells' }, OUTLAW_IDS.map((id) => h('div', { class: W.got[id] ? '' : 'un', title: W.got[id] ? `${OUTLAWS[id].name}, ${W.got[id]} time${W.got[id] > 1 ? 's' : ''}` : 'Still out there' }, face(id, 62, 56, !W.got[id]), h('small', {}, W.got[id] ? OUTLAWS[id].name : '?'))))];
    },
  };
};
