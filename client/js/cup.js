// The Little Cup: who meets whom.
import { LINES } from '../shared/classes.js';
import { sfx } from './audio.js';
export const cupGame = {
  on_cup(m) {
    const U = this.ui, was = this.cup, me = this.me && this.me.name, mine = (l) => l.some((q) => q.n === me); this.cup = m.s ? { ...m, at: performance.now() } : null; this.cupWait = m.sec; if (m.s === 'on' && (!was || was.s === 'open') && mine(m.l)) { U.open('cup', 'The Little Cup'); sfx('good'); }
    if (m.now && m.now.includes(me)) U.close('cup', true); else if (m.now && (!was || JSON.stringify(was.now) !== JSON.stringify(m.now)) && (was ? mine(m.l) : 0)) U.toast(`${m.now[0]} against ${m.now[1]}`);
    if (m.won) U.toast(m.won === me ? 'The Little Cup is yours!' : `${m.won} has won the Little Cup.`, 'good'); U.quests(); U.refresh('cup');
  },
};
export const cupUi = ({ h, btn }) => ({
  cupAt(n, o) { if (n.id !== 'warmaster') return; const C = this.g.cup, lv = this.g.me.level; o('The Little Cup', lv < 5 ? 'From level 5' : C ? (C.s === 'open' ? 'People are signing up' : 'It is being fought now') : 'A knockout for eight. Nobody dies', () => { this.send({ t: 'cup', a: C ? 'see' : 'join' }); if (C && C.s === 'open') this.send({ t: 'cup', a: 'join' }); this.close('npc', true); this.open('cup', 'The Little Cup'); }); },
  cupRow() { const C = this.g.cup; if (!C || !C.l.some((q) => q.n === this.g.me.name)) return null; return h('div', { class: 'postrow' }, h('button', { type: 'button', onclick: () => this.open('cup', 'The Little Cup') }, h('b', {}, 'The Little Cup'), h('span', {}, C.s === 'open' ? `${C.l.length} signed up` : C.now ? `${C.now[0]} against ${C.now[1]}` : 'The next two are getting ready'))); },
  w_cup() {
    const g = this.g, C = g.cup, me = g.me.name; if (!C) return [h('p', {}, 'Eight heroes, three rounds, one cup. It is not a large cup. Everybody is put back together afterwards, and heroes who are far apart in level are evened out.'), g.cupWait > 0 && h('p', { class: 'mut' }, 'They are still sweeping up after the last one. Come back in a few minutes.')];
    const who = (n) => C.l.find((q) => q.n === n), side = (n, m) => h('span', { class: `${m.w && m.w !== n ? 'out' : ''} ${n === me ? 'me' : ''}` }, n || '…', n && who(n) && h('small', {}, `${LINES[who(n).l].forms[0]} ${who(n).lv}`));
    if (C.s === 'open') return [h('p', {}, 'Signing up. Empty places are filled by whoever is standing about.'), h('ul', { class: 'cuplist' }, C.l.map((q) => h('li', {}, h('b', {}, q.n), h('span', {}, `Level ${q.lv} ${LINES[q.l].forms[0]}`)))), h('div', { class: 'row' }, C.l.some((q) => q.n === me) ? btn('Change my mind', () => this.send({ t: 'cup', a: 'out' }), 'ghost') : btn('Sign up', () => this.send({ t: 'cup', a: 'join' }), 'pri'))];
    const N = ['First round', 'Second round', 'Final'].slice(-Math.max(1, Math.ceil(Math.log2(C.l.length)))); return [h('div', { class: 'cups' }, N.map((t, i) => h('div', {}, h('h4', {}, t), (C.r[i] || Array.from({ length: Math.max(1, 2 ** (N.length - 1 - i)) }, () => ({ a: '', b: '', w: '' }))).map((m) => h('div', { class: `cupm ${C.now && m.a === C.now[0] && m.b === C.now[1] && !m.w ? 'now' : ''}` }, side(m.a, m), m.b || !m.w ? side(m.b, m) : h('span', { class: 'mut' }, 'Nobody'))))))];
  },
});
