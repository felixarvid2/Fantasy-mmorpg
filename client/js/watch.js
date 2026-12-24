// The Long Watch on the player's side: oil, light and the next wave at a glance, and a workbench for every plinth.
import { TOWERS, NIGHT_MAX, priceUp, worth, LIGHT } from '../shared/tales/watch.js';
import { npcSheet, A, canvas } from './assets.js';
import { sfx } from './audio.js';
const pct = (v) => `${Math.round(v * 100)}%`, pic = (k, h) => { const f = A.props[k], c = canvas(96, 92), g = c.getContext('2d'); g.imageSmoothingEnabled = false; if (f) g.drawImage(A.propImg, f[0], f[1], f[2], f[3], (96 - f[2]) / 2 | 0, 90 - f[3], f[2], f[3]); c.className = 'vgpic'; c.setAttribute('aria-hidden', 'true'); void h; return c; };
export const facts = (k, l) => { const T = TOWERS[k], o = [`Reach ${T.r[l]}`]; if (k === 'gram') o.push(`Others ${pct(T.boost[l])} faster`); else { if (k !== 'horn') o.push(`Harm ${Math.round(T.dmg[l] * 100)}`); o.push(`Every ${T.every[l]} s`); } if (T.area) o.push(`Spreads ${T.area[l]}`); if (T.chain) o.push(`Jumps to ${T.chain[l]}`); if (T.slow) o.push(`Slows for ${T.slow[l]} s`); return o; };
export const watchGame = {
  on_watch(m) {
    const U = this.ui; if (m.off) { this.vg = null; U.vgHud(); U.close('plinth', true); this.vgRing(); return; } if (m.open != null) { this.vgAt = m.open; U.open('plinth', 'Plinth'); U.refresh('plinth'); this.vgRing(); return; }
    this.vg = m; U.vgHud(); if (U.wins.plinth) { const s = JSON.stringify([m.oil, m.sp[this.vgAt]]); if (s !== this.vgSeen) { this.vgSeen = s; U.refresh('plinth'); this.vgRing(); } }
  },
  vgRing(r) { // how far it reaches, drawn on the ground while the workbench is open
    if (!this.rings) return; const s = this.vg && this.ui.wins.plinth && this.vg.sp[this.vgAt], e = s && this.ents.get(s[0]); if (!e) { this.rings.delete('vgr'); return; } this.rings.set('vgr', { id: 'vgr', x: e.x, y: e.y, r: r || (s[1] ? TOWERS[s[1]].r[s[2]] : 5), c: 'gold', at: this.r.t });
  },
};
const NIGHTS = ['An ordinary tide. She has done it alone, with a book.', 'A good tide. They have told their friends.', 'High water. The friends have friends.', 'A spring tide. There is a queue on the seabed.', 'The harbour is closed. The lamp is not.', 'The sea has come to the second step.', 'She has moved the flowerpots indoors.', 'There is a jelly in the letterbox already.', 'It is less a tide, and more a parade.', 'All of them. Every one that there is. Bring a gramophone.'];
export const watchUi = ({ h, put, btn, figure }) => ({
  vgHud() {
    const g = this.g, m = g.vg; if (!this.vgBox) { this.vgBox = h('section', { class: 'vgbox', hidden: true, 'aria-label': 'The Long Watch' }); this.root.append(this.vgBox); } const B = this.vgBox; if (!m || !g.stage) { B.hidden = true; return; } B.hidden = false; const rest = m.next >= 0 && m.w < m.of, key = JSON.stringify([m.oil, m.light, m.w, m.next, m.live]); if (key === this.vgKey) return; this.vgKey = key;
    put(B, h('p', { class: `vgl ${m.light <= 5 ? 'low' : ''}` }, h('b', {}, String(m.light)), ` of ${LIGHT} light`, h('span', { class: 'gauge2' }, h('i', { style: `width:${(m.light / LIGHT) * 100}%` }))), h('p', {}, h('b', {}, String(m.oil)), ' oil'), h('p', {}, `Wave ${Math.min(m.of, m.w + 1)} of ${m.of}${rest ? '' : `, ${m.live} left`}`), rest && h('button', { type: 'button', class: 'btn sm pri', onclick: () => { sfx('click'); this.send({ t: 'watch', a: 'bell' }); } }, `Ring the bell (${m.next})`));
  },
  watchAt(n, o) { if (n.role !== 'watch') return; const x = this.g.ext && this.g.ext.vg, lv = this.g.me.level; o('Take the long watch', lv < 20 ? 'From level 20' : x && x.n ? `${x.n} night${x.n > 1 ? 's' : ''} kept` : 'Ten waves, one lamp. Bring friends', () => { if (lv < 20) return this.toast('"Level 20. I have only got the one mop, and it is not for you."', 'warn'); this.close('npc', true); this.send({ t: 'board' }); this.vgNight = Math.min(NIGHT_MAX, x ? x.best : 0); this.open('watch', 'The Long Watch'); }); },
  w_watch() {
    const x = (this.g.ext && this.g.ext.vg) || { n: 0, best: 0 }, max = Math.min(NIGHT_MAX, x.best), l = Math.min(this.vgNight || 0, max), b = this.g.board; return [
      h('div', { class: 'talk' }, figure(() => npcSheet('lightkeeper'), 'idle1', 110, 1.6, 0.95), h('p', {}, NIGHTS[l])),
      h('div', { class: 'late' }, Array.from({ length: NIGHT_MAX + 1 }, (_, i) => h('button', { type: 'button', class: i === l ? 'on' : '', disabled: i > max, 'aria-label': `Night ${i + 1}`, onclick: () => { sfx('click'); this.vgNight = i; this.refresh('watch'); } }, String(i + 1)))),
      h('p', { class: 'mut' }, l ? `Everything out of the sea has ${l * 5}% more health. Wages are higher, and there may be Star Alloy.` : 'Build contraptions beside the roads, and keep twenty points of light alive through ten waves. You fight as well. Takes about ten minutes.'),
      h('p', { class: 'mut' }, this.g.party ? 'Party members standing close by come along, and everybody can build.' : 'You can go alone. Party members standing close by would come along, and everybody can build.'),
      h('div', { class: 'row' }, btn('Take the watch', () => { this.closeAll(); this.send({ t: 'scene', a: 'start', id: 'watch', n: l }); }, 'pri')), h('h4', {}, 'Highest tides'), this.ranks(b && b.b.watch, (q) => `Night ${q.v + 1}`)];
  },
  w_plinth() {
    const g = this.g, m = g.vg, s = m && m.sp[g.vgAt]; if (!s) return []; const [, k, l] = s, go = (o) => this.send({ t: 'watch', i: g.vgAt, ...o }), oil = h('p', { class: 'money' }, `${m.oil} oil`);
    if (!k) return [oil, h('div', { class: 'vglist' }, Object.entries(TOWERS).map(([q, T]) => h('button', { type: 'button', disabled: m.oil < T.cost, onpointerenter: () => g.vgRing(T.r[0]), onclick: () => { sfx('click'); go({ a: 'build', k: q }); this.close('plinth', true); g.vgRing(); } }, pic(`vg_${q}0`), h('span', {}, h('b', {}, T.n), h('em', {}, `${T.cost} oil`), h('small', {}, T.s)))))];
    const T = TOWERS[k], up = l < 2 && priceUp(k, l), next = up && facts(k, l + 1); return [oil, h('div', { class: 'vgone' }, pic(`vg_${k}${l}`), h('div', {}, h('b', {}, T.n), h('small', {}, `Step ${l + 1} of 3. ${T.s}`), h('ul', {}, facts(k, l).map((f, i) => h('li', {}, f, next && next[i] !== f ? h('span', {}, ` → ${next[i].replace(/^[A-Za-z ]+? (?=[\d.])/, '')}`) : null))))), h('div', { class: 'row' }, up ? h('button', { type: 'button', class: 'btn pri', disabled: m.oil < up, onclick: () => { sfx('click'); go({ a: 'up' }); } }, `Improve (${up} oil)`) : h('span', { class: 'mut' }, 'It does not get better than this.'), btn(`Take down (+${worth(k, l)})`, () => { go({ a: 'sell' }); this.close('plinth', true); g.vgRing(); }))];
  },
});
