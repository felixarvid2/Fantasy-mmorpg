// The eight who come along, as you see them: beside you in the field, by the wall in Haven when they are resting, and in their own window.
import { bust } from './faces.js';
import { FELLOWS, FELLOW_IDS, CLOSE, SUPPER, need, traitOf, supped } from '../shared/fellows.js';
import { ITEMS, describeMods } from '../shared/items.js';
import { MAPS } from '../shared/maps.js';
import { npcSheet } from './assets.js';
import { sfx } from './audio.js';

const SEATS = [[29.5, 40.5], [33, 39.5], [36, 41.5], [32.5, 43], [29, 44.5], [25.5, 43.5], [32, 46.5], [35.5, 45.5]]; // the corner behind the armoury, where they wait
const HINT = { bo: 'A bridge, and a door, and somebody behind it.', tilly: 'Follow the bangs.', amble: 'He is on his way. He has been on his way for some time.', vex: 'Nobody saw anything.', kaydee: 'Somebody down there is still open for business.', ingrith: 'Hoo.', morwen: 'So many lamps, for one person.', solveig: 'She came out here to be left alone.' };
export const fellowGame = {
  metFel(npc) { const f = this.ext && this.ext.fel; return !!(npc && npc.startsWith('fl_') && f && f[npc.slice(3)]); },
  rest() { // whoever is not with you has gone to Haven, and those who have joined you no longer stand where you found them
    for (const [i, e] of this.ents) if (e.k === 'n' && !e.act && this.metFel(e.npc)) this.ents.delete(i);
    if (this.mapId !== 'haven' || !this.ext || (this.r.m && this.r.m.stage)) return; let i = 0;
    for (const id of FELLOW_IDS) { const at = SEATS[FELLOW_IDS.indexOf(id)], m = (this.ext.fel || {})[id]; if (!m || this.ext.felOn === id) continue; const T = FELLOWS[id], q = -1200 - i++; this.ents.set(q, { i: q, k: 'n', act: 1, x: at[0], y: at[1], v: 2, u: 'Talk', gst: 1, li: 0, lines: T.lines.idle, n: T.name, s: T.sprite, d: [1, 2, 7, 1][i % 4], hp: 1, mx: 1, fade: 1, scale: T.scale || 1, anim: i % 3 ? 'sit' : 'idle', at: 0, st: [] }); }
  },
  on_felact(m) { const e = this.ents.get(m.i); if (!e) return; this.anim(e, 'cast', 0.7); e.say = { m: `${m.n}!`, t: this.r.t + 1.3 }; },
  on_felnew(m) { this.ui.felSel = m.id; this.ui.petTab = 'fel'; sfx('evolve'); },
};
export function fellowUi({ h, btn, figure, icon, bar }) {
  const word = (x, id) => { const m = x.fel[id], t = m && FELLOWS[id].talks[m.t || 0]; return t && t[0] <= m.b ? t : null; };
  return {
    felWord() { const x = this.g.ext; return !!(x && x.fel && Object.keys(x.fel).some((id) => FELLOWS[id] && word(x, id))); },
    felChip() { // with the party, at the edge of the screen
      const x = this.g.ext, id = x && x.felOn; if (!id || !FELLOWS[id] || !x.fel[id]) return null; return this.felEl = h('button', { type: 'button', class: 'fel', onclick: () => { this.petTab = 'fel'; this.felSel = id; this.open('pets'); } }, h('b', {}, FELLOWS[id].name), h('span', {}, `${FELLOWS[id].role} · Bond ${x.fel[id].b}`), h('i', { class: 'mhp', style: '--v:100%' }));
    },
    felTick() { const e = this.felEl; if (!e || !e.isConnected) return; let s = null; const nm = FELLOWS[this.g.ext.felOn]; if (nm) for (const q of this.g.ents.values()) if (q.k === 's' && q.fe === this.g.ext.felOn && q.o === this.g.id && !q.gone) s = q; const v = s ? Math.round((s.hp / s.mx) * 100) : 0; if (v !== this.felWas) { this.felWas = v; e.lastChild.style.setProperty('--v', `${v}%`); e.classList.toggle('dead', !s); } },
    w_fellows() {
      const x = this.g.ext, B = x.fel || {}, id = this.felSel || x.felOn || Object.keys(B)[0] || 'bo', T = FELLOWS[id], m = B[id], n = Object.keys(B).length;
      const row = h('div', { class: 'petrow felrow' }, FELLOW_IDS.map((k) => h('button', { type: 'button', class: `mob ${k === id ? 'boss' : ''} ${B[k] ? '' : 'unmet'}`, 'aria-label': B[k] ? FELLOWS[k].name : 'Somebody you have not met', onclick: () => { this.felSel = k; this.felRead = null; sfx('click'); this.refresh('pets'); } }, figure(() => npcSheet(FELLOWS[k].sprite), 'idle1', 64, 0.8, 0.9), h('b', {}, B[k] ? FELLOWS[k].name.replace(/^(Captain|Brother) /, '').split(' ')[0] : '???'), h('small', {}, B[k] ? `Bond ${B[k].b}${x.felOn === k ? ' · here' : ''}${word(x, k) ? ' !' : ''}` : MAPS[FELLOWS[k].map].name))));
      if (!m) return [row, h('div', { class: 'petbox' }, h('div', { class: 'unmet' }, figure(() => npcSheet(T.sprite), 'idle1', 130, 1.5, 0.9)), h('div', {}, h('h3', {}, 'Somebody you have not met'), h('p', {}, HINT[id]), h('p', { class: 'mut' }, `Look in ${MAPS[T.map].name}, at about level ${T.lv}. There is something that you will have to help with first.`))), !n && h('p', { class: 'mut' }, 'Eight people in the world would come along with you, if you got to know them. They fight at your side, they have opinions, and one of them walks with you at a time.')];
      const tr = traitOf(id, m), on = x.felOn === id, w = word(x, id), heard = T.talks.slice(0, m.t || 0), read = this.felRead != null && heard[this.felRead], day = Math.floor(Date.now() / 864e5);
      return [row, n === FELLOW_IDS.length && !supped({ x2: x }) && h('p', { class: 'mut' }, 'All eight of them are up to something, behind the armoury. Steward Maren Holt has been told not to say what.'), h('div', { class: 'petbox' }, bust(T.sprite, read ? read[2] : ''), h('div', {}, h('h3', {}, T.name, on && h('span', {}, 'With you')), h('p', { class: 'mut' }, `${T.role}. "${T.title}"`), bar(m.b >= CLOSE ? 1 : m.x, m.b >= CLOSE ? 1 : need(m.b), m.b >= CLOSE ? `Bond ${m.b}, as close as can be` : `Bond ${m.b}: ${m.x}/${need(m.b)}`), h('p', {}, h('b', {}, `${tr.name}: `), `${describeMods(tr.mods).join(', ')}${on ? '' : ' while with you'}. ${!on && supped({ x2: x }) ? `From Haven, ${Math.round(SUPPER * 100)}% of it. ` : ''}`, h('span', { class: 'mut' }, tr.text)), h('div', { class: 'row' }, on ? btn('Send to Haven', () => this.send({ t: 'fellow', a: 'rest' }), '') : btn('Come along', () => { sfx('good'); this.send({ t: 'fellow', a: 'call', id }); }, 'pri'), w && btn(`"${w[1]}"`, () => { this.felRead = m.t || 0; sfx('chat'); this.send({ t: 'fellow', a: 'talk', id }); }, 'pri talk')))),
        read ? h('blockquote', { class: 'feltalk' }, h('b', {}, read[1]), h('p', {}, read[2]), btn('Close', () => { this.felRead = null; this.refresh('pets'); }, 'sm')) : h('p', {}, T.about),
        h('div', { class: 'felacts' }, T.acts.map((a) => h('div', { class: a[0] <= m.b ? '' : 'locked' }, h('b', {}, a[1]), h('small', {}, a[0] <= m.b ? a[6] : `Learned at bond ${a[0]}.`)))),
        m.b < CLOSE && [h('h4', {}, m.g === day ? 'You have given a present today' : 'A present. One a day'), h('div', { class: 'row' }, T.likes.map((k) => { const have = this.count(k); return h('button', { type: 'button', class: 'opt', disabled: !have || m.g === day, onclick: () => { sfx('pickup'); this.send({ t: 'fellow', a: 'gift', id, i: k }); } }, icon(ITEMS[k].icon), ITEMS[k].name, h('small', {}, have ? `You have ${have}` : 'You have none')); }))],
        heard.length > 0 && h('div', { class: 'row' }, h('span', { class: 'mut' }, 'What they have told you:'), heard.map((t, i) => btn(t[1], () => { this.felRead = i; sfx('click'); this.refresh('pets'); }, 'sm ghost')))];
    },
  };
}
