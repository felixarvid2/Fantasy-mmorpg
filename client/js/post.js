// The Post: a letterbox, a reading lamp and a pen.
import { LETTERS } from '../shared/letters.js';
import { POSTAGE, LONGEST } from '../shared/post.js';
import { ITEMS } from '../shared/items.js';
import { npcSheet, monsterSheet } from './assets.js';
import { sfx } from './audio.js';

const fmt = (n) => Number(n).toLocaleString('en-US'), full = (l) => !l.tk && !!(l.k || l.cr || l.it);
const who = (l) => (l.k ? LETTERS[l.k][2] : l.f), when = (t) => { const d = Math.floor((Date.now() - t) / 864e5); return d < 1 ? 'Today' : d === 1 ? 'Yesterday' : new Date(t).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }); };
export const postGame = {
  on_post(m) {
    const U = this.ui; if (m.no) { U.sending = false; return U.refresh('post'); }
    if (m.sent) { U.sending = false; U.pen = null; U.writing = false; sfx('good'); U.toast(`Your letter to ${m.sent} is on its way.`, 'good'); return U.refresh('post'); }
    this.post = m.l; if (m.new) { sfx('good'); U.toast(`A letter has come, from ${m.new}.`, 'good'); } U.quests(); U.refresh('post');
  },
};
export const postUi = ({ h, btn, figure }) => ({
  postRow() { const n = (this.g.post || []).filter((l) => !l.rd).length; return n ? h('div', { class: 'ready postrow' }, h('button', { type: 'button', onclick: () => this.openPost() }, h('b', {}, 'The Post'), h('span', { class: 'ok' }, n === 1 ? 'A letter for you' : `${n} letters for you`))) : null; },
  openPost() { this.letter = null; this.writing = false; this.close('npc', true); this.open('post', 'The Post'); },
  postAt(n, o) { if (n.role === 'parcel') o('Letters', 'Read them, or write one', () => this.openPost()); },
  w_post() { const L = this.g.post || [], l = this.letter && L.find((q) => q.i === this.letter); return this.writing ? this.penAndInk() : l ? this.readLetter(l) : this.letterbox(L); },
  letterbox(L) {
    return [h('p', { class: 'mut' }, L.length ? 'People whom you have helped will write to you, when they have had some time to think.' : 'Nothing yet. People write when they have had some time to think. Finish a tale, and give them a while.'),
      L.length > 0 && h('div', { class: 'letters scroll' }, L.map((l) => h('button', { type: 'button', class: l.rd ? '' : 'new', onclick: () => { this.letter = l.i; sfx('click'); this.send({ t: 'post', a: 'read', i: l.i }); this.refresh('post'); } }, h('i', { class: 'env' }), h('b', {}, who(l)), h('span', {}, full(l) ? 'Something inside' : l.rd ? '' : 'New'), h('small', {}, when(l.at))))),
      h('div', { class: 'row' }, btn('Write a letter', () => this.writeTo(''), 'pri'))];
  },
  writeTo(to) { const P = (this.pen = this.pen || { to: '', m: '', cr: 0, it: null }); if (to) P.to = to; this.writing = true; if (this.wins.post) this.refresh('post'); else this.open('post', 'The Post'); },
  readLetter(l) {
    const D = l.k && LETTERS[l.k], g = D && D[5], it = D ? (g[0] === 'coin' ? null : { id: g[0], n: g[1] }) : l.it, cr = D ? g[2] || 0 : l.cr || 0, back = () => { this.letter = null; this.refresh('post'); };
    return [h('div', { class: 'scroll lscroll' }, h('article', { class: 'letter' }, D && h('div', { class: 'stamp', 'aria-hidden': 'true' }, D[3] === 'vantar' ? figure(() => monsterSheet('starknight'), (s) => (s.meta.frames.idle1 ? 'idle1' : Object.keys(s.meta.frames)[0]), 72, 1, 0.95) : figure(() => npcSheet(D[3]), 'idle1', 72, 1.2, 0.95)), (D ? D[4] : l.m).split('\n').map((q) => h('p', {}, q)), h('p', { class: 'sig' }, who(l)))),
      full(l) && h('div', { class: 'inside' }, h('span', { class: 'mut' }, 'In the envelope:'), it && this.cell({ ...it }, { f: () => {} }), it && h('b', {}, ITEMS[it.id].name), cr > 0 && h('b', {}, `${fmt(cr)} credits`), btn('Take it', () => { sfx('coin'); this.send({ t: 'post', a: 'take', i: l.i }); }, 'pri')),
      h('div', { class: 'row' }, btn('All letters', back), !D && btn('Write back', () => this.writeTo(l.f)), !full(l) && btn('Throw away', () => { this.send({ t: 'post', a: 'burn', i: l.i }); back(); }, 'ghost'))];
  },
  penAndInk() {
    const g = this.g, P = this.pen, live = P.it && g.inv.find((q) => (P.it.u ? q.u === P.it.u : q.id === P.it.id && !q.u)); if (!live) P.it = null; else if (!live.u) P.it.n = Math.min(P.it.n, live.n);
    const num = (v, max, f) => h('input', { type: 'number', min: 0, max, value: v, onchange: (e) => { const n = Math.max(0, Math.min(max, Math.floor(+e.target.value) || 0)); e.target.value = n; f(n); } }), left = h('small', { class: 'mut' }, `${LONGEST - P.m.length} left`);
    return [h('label', { class: 'range' }, 'To', h('input', { value: P.to, maxLength: 20, placeholder: 'The name of a hero', autocomplete: 'off', oninput: (e) => { P.to = e.target.value; } })),
      h('textarea', { class: 'pen', maxLength: LONGEST, rows: 7, placeholder: 'Dear…', 'aria-label': 'Your letter', oninput: (e) => { P.m = e.target.value; left.textContent = `${LONGEST - P.m.length} left`; } }, P.m), left,
      h('div', { class: 'inside' }, h('span', { class: 'mut' }, 'Put in the envelope:'), h('label', {}, num(P.cr, Math.max(0, g.me.cr - POSTAGE), (n) => { P.cr = n; }), ' credits'), P.it ? [this.cell(live.u ? live : { id: live.id, n: P.it.n }, { f: () => { P.it = null; this.refresh('post'); } }), h('b', {}, ITEMS[live.id].name), !live.u && live.n > 1 && num(P.it.n, live.n, (n) => { P.it.n = Math.max(1, n); this.refresh('post'); })] : btn(this.stuffing ? 'Nothing' : 'Something from the bag', () => { this.stuffing = !this.stuffing; this.refresh('post'); }, 'sm')),
      this.stuffing && !P.it && h('div', { class: 'grid scroll short' }, g.inv.filter((it) => !ITEMS[it.id].bound).map((it) => this.cell(it, { f: () => { P.it = { id: it.id, u: it.u, n: 1 }; this.stuffing = false; sfx('click'); this.refresh('post'); } }))),
      h('div', { class: 'row' }, h('button', { type: 'button', class: 'btn pri', disabled: !!this.sending, onclick: () => { if (!P.to.trim() || !P.m.trim()) return this.toast('A letter needs a name, and some words.', 'warn'); this.sending = true; setTimeout(() => { if (this.sending) { this.sending = false; this.refresh('post'); } }, 4000); this.send({ t: 'post', a: 'send', to: P.to, m: P.m, cr: P.cr, ...(P.it ? (P.it.u ? { u: P.it.u } : { it: P.it.id, n: P.it.n }) : {}) }); this.refresh('post'); } }, `Post it for ${POSTAGE} credits`), btn('Back', () => { this.writing = false; this.refresh('post'); }))];
  },
});
