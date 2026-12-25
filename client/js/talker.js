// A weapon that talks (shared/talker.js): what it says, in its own bubble, and the window where one listens to it.
import { TALKERS, TALK_AT, TALK_END, HUSH, need } from '../shared/talker.js';
import { ITEMS, describeMods } from '../shared/items.js';
import { tell } from '../shared/procs.js';
import { gearMods } from '../shared/relics.js';
import { sfx, cheer } from './audio.js';
import { bust, mug } from './faces.js';

const GO = ['Say something', 'And then?', 'Go on', 'Is that so?'], STEP = ['The first thing', 'The second thing', 'The third thing', 'The fourth thing'], EMO = ['!', '?', '♥', '♪', '…', '😄', '😢', '😡', '👍', '🙏', '💤', '✨'];
const got = (g) => { const id = `tk_${g.tk.l}`; return [...Object.values(g.eq || {}), ...(g.inv || [])].find((q) => q && q.id === id); };
export const talkerGame = {
  on_tk(m) { const was = this.tk; this.tk = m; const U = this.ui, W = TALKERS[m.l]; if (m.new !== undefined) { cheer('level'); U.tkNew = m.new; U.weaponSays({ m: W.says.wish[1] || W.says.wish[0], f: 'glad' }); } else if (m.got) { cheer('level'); U.toast(`${W.full} is in your bag. It would like to be held.`, 'good'); } else if (was && was.p && m.p.some((v, i) => v > (was.p[i] || 0))) U.tkBump = performance.now(); U.refresh('talker'); if (U.quests) U.quests(); },
  on_tks(m) { this.ui.weaponSays(m); },
};
export const talkerUi = ({ h, btn, put }) => ({
  // on the screen, while one is out and about
  weaponSays(m) {
    const T = this.g.tk; if (!T) return; const W = TALKERS[T.l], f = bust(`tk_${T.l}`, m.m); if (m.f) f.mood(m.f);
    if (this.wins.talker) { this.tkLine = m.m; this.refresh('talker'); return; } if (this.crewBox && !this.crewBox.hidden && document.body.classList.contains('insail')) return;
    if (!this.tkBox) { this.tkBox = h('div', { class: 'crewsay tksay', 'aria-live': 'polite', hidden: true }); this.root.append(this.tkBox); } const b = this.tkBox; put(b, f, h('p', {}, h('b', {}, W.name), h('span', {}, m.m))); b.hidden = true; void b.offsetWidth; b.hidden = false; clearTimeout(this.tkT); this.tkT = setTimeout(() => { b.hidden = true; }, 3400 + m.m.length * 55); sfx('chat');
  },
  talkLines() { const T = this.g.tk; if (!T) return null; const W = TALKERS[T.l], L = T.pick.map((a, i) => W.steps[i][2 + a]); if (T.end) L.push(W.sign); return L.length ? h('ul', { class: 'uqfx' }, L.map((o) => h('li', {}, h('b', {}, `${o[0]}. `), tell(o[2])))) : h('p', { class: 'relic' }, 'It has got a good deal to say, and four things to teach you.'); },
  openTalker() { if (!this.g.tk) return; this.tkLine = ''; this.tkNew = undefined; if (this.tkBox) this.tkBox.hidden = true; this.send({ t: 'tk', a: 'state' }); this.open('talker', TALKERS[this.g.tk.l].full); this.send({ t: 'tk', a: 'say' }); },
  talkerAt(n, o) { const g = this.g; if (n.role !== 'lostprop' || !g.tk) return; o('About my weapon', TALKERS[g.tk.l].full, () => { this.close('npc', true); this.openTalker(); }); if (!got(g)) o('I have lost it', 'He is not going to laugh', () => { this.send({ t: 'tk', a: 'again' }); this.close('npc', true); }); },
  talkerRow() { // among the things one is in the middle of
    const T = this.g.tk; if (!T || T.pick.length > 3) return null; const n = T.pick.length, B = TALKERS[T.l].steps[n], lv = this.g.me.level, at = [0, 1].findIndex((i) => (T.p[i] || 0) < need(B[i])), w = Object.values(this.g.eq || {}).some((q) => q && q.id === `tk_${T.l}`); if (!w || (lv < TALK_AT[n] && at < 0)) return null;
    return h('div', { class: 'chartbox' }, h('button', { type: 'button', class: 'chartrow', onclick: () => this.openTalker() }, h('b', {}, `${TALKERS[T.l].name} ${at < 0 ? 'has learned something' : 'would like'}`), h('span', {}, at < 0 ? 'Listen to it, and choose' : `${B[at][0]}${need(B[at]) > 1 ? `, ${T.p[at] || 0} of ${need(B[at])}` : ''}`)));
  },
  tkHint(b) { if (b[2] === 'hold') return this.hatHelp(b); if (b[2] === 'face') return `Say it with ${EMO[b[3]]} among the faces in the chat.`; if (b[2] === 'give') return `${this.count(b[3])} in your bag.`; return ''; },
  w_talker() {
    const g = this.g, T = g.tk; if (!T) return [h('p', { class: 'mut' }, 'Nobody is saying anything.')]; const W = TALKERS[T.l], lv = g.me.level, n = T.pick.length, it = got(g), held = Object.values(g.eq || {}).includes(it), I = ITEMS[`tk_${T.l}`];
    if (!this.tkFace || this.tkFace.l !== T.l) this.tkFace = { l: T.l, c: mug({ s: `tk_${T.l}` }) }; const F = this.tkFace; const line = this.tkLine || (held ? '...' : W.says.out[0]); if (F.m !== line) { F.m = line; const q = bust(`tk_${T.l}`, line); F.c = q; }
    const wish = (b, i) => { const full = need(b), v = Math.min(full, T.p[i] || 0), ok = v >= full, hint = !ok && this.tkHint(b); return h('li', { class: ok ? 'ok' : '' }, h('b', {}, b[0], !ok && full > 1 ? h('span', {}, ` ${v}/${full}${b[2] === 'hold' ? '\u00a0s' : ''}`) : null, ok && h('span', {}, ' got it')), h('span', {}, b[1]), hint ? h('small', {}, hint) : null, !ok && full > 1 && h('i', { class: 'mete' }, h('i', { style: `width:${(v / full) * 100}%` })), !ok && b[2] === 'give' && btn('Give it', () => this.send({ t: 'tk', a: 'give', i }), 'sm')); };
    const card = (o, on, f, no) => h(f ? 'button' : 'div', { ...(f ? { type: 'button', onclick: f, disabled: !!no } : {}), class: `lesson ${on ? 'on' : ''}` }, h('b', {}, o[0]), h('em', {}, o[1]), h('span', {}, tell(o[2])));
    const rows = W.steps.map((B, i) => {
      if (i < n) { const a = T.pick[i], near = g.my && g.mapId === 'haven' && Math.hypot(g.my.x - 45.5, g.my.y - 31.5) < 9; return h('section', { class: `tkstep done ${this.tkNew === i ? 'new' : ''}` }, card(B[2 + a], true), near && btn(`Learn "${B[3 - a][0]}" instead, ${(400 + lv * lv * 3).toLocaleString('en-US')} credits`, () => this.send({ t: 'tk', a: 'other', s: i }), 'sm ghost')); }
      if (i > n) return null; const ready = lv >= TALK_AT[i] && [0, 1].every((k) => (T.p[k] || 0) >= need(B[k]));
      return h('section', { class: 'tkstep' }, h('h4', {}, STEP[i]), ready ? h('p', {}, 'It has got something to teach you. You can only have the one.') : h('p', { class: 'mut' }, lv < TALK_AT[i] ? `It would like two things. And it will not teach you before level ${TALK_AT[i]}.` : `It would like two things. Then it will teach you something.${held ? '' : ' It has to be in your hand when they happen.'}`), !ready && h('ul', { class: 'odd3' }, B.slice(0, 2).map(wish)), h('div', { class: 'lessons' }, B.slice(2).map((o, k) => card(o, false, ready ? () => { sfx('good'); this.send({ t: 'tk', a: 'pick', i: k }); } : null, !held))));
    });
    const end = n > 3 && h('section', { class: `tkstep ${T.end ? 'done' : ''}` }, T.end ? card(W.sign, true) : h('div', {}, h('h4', {}, 'Something that it has not said'), h('p', {}, lv < TALK_END ? `It goes quiet, sometimes. It will tell you about it at level ${TALK_END}.` : 'It has been quiet since this morning. Leopold Umber, in lost property, has got a message for you.')));
    return [h('div', { class: 'tkbody' }, h('div', { class: 'tkwho' }, h('div', { class: 'tkpic' }, F.c), h('p', { class: 'tkline', 'aria-live': 'polite' }, line), h('div', { class: 'row' }, held && T.q < 2 ? btn(GO[(this.tkGo || 0) % GO.length], () => { this.tkGo = (this.tkGo || 0) + 1; this.send({ t: 'tk', a: 'say' }); }, 'sm') : null, it && !held ? btn('Take it in your hand', () => { this.send({ t: 'equip', u: it.u }); sfx('equip'); }, 'pri') : null, !it && h('p', { class: 'mut' }, 'You have not got it on you. If it is gone for good, ask Leopold Umber.')), h('p', { class: 'mut' }, W.what, '. ', describeMods(gearMods(I, lv)).join(', '), '. It grows with you.'),
      h('div', { class: 'tkhush', role: 'group', 'aria-label': 'How much it talks' }, HUSH.map((t, q) => h('button', { type: 'button', class: T.q === q ? 'on' : '', 'aria-pressed': T.q === q, onclick: () => { this.send({ t: 'tk', a: 'hush', q }); sfx('click'); } }, t)))), h('div', { class: 'tkall' }, rows, end))];
  },
});
