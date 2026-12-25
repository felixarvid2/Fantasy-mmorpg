// The Practice Yard on the player's side: the clock and the buttons, a board that shows what it was that hurt, and the list of drills.
import { bust } from './faces.js';
import { sfx } from './audio.js';
import { SKILLS } from '../shared/skills.js';
import { ELEMENTS } from '../shared/formulas.js';
import { ALL, BUTTONS, DRILLS, DRILL_IDS, RANKS, buttonsOf, openDrill, rankOf } from '../shared/yard.js';
const clock = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`, COL = ['straw', 'brass', 'gold'], big = (n) => (n >= 1e6 ? `${(n / 1e6).toFixed(1)}M` : n >= 1e4 ? `${Math.round(n / 1e3)}k` : String(Math.round(n)));
const SPAN = 10; // the board counts the last ten seconds
export const yardGame = {
  on_yd(m) {
    if (m.cry) { this.r.fx.rise(m.x, m.y, 0.4, 'gold', 6); const e = { id: this.ydN = (this.ydN || -7000) - 1 }; this.ents.set(e.id, { i: e.id, k: 'x', x: m.x, y: m.y, icon: 'potion', at: -99, sec: 1, fade: 0, st: [], say: { m: m.m, t: this.r.t + 1.5 } }); setTimeout(() => this.ents.delete(e.id), 1500); return; }
    if (m.off) { this.yd = null; this.ui.ydHud(); return; } const o = this.yd; if (!o) this.ydLog = { h: [], sum: new Map(), all: 0, top: 0, t0: 0, n: 0 }; if (o && m.got > o.got && m.on && DRILLS[m.id] && DRILLS[m.id].by === 'down') { sfx('evolve'); this.ui.toast(`${BUTTONS[m.got - 1]}!`, 'good'); } this.yd = m; this.ui.ydHud();
  },
  on_cd0() { this.cds = {}; },
  ydHit(m) { // what somebody has done to the straw, and with what
    const L = this.ydLog, d = m.d.reduce((a, n) => a + n, 0), a = this.ents.get(m.a), b = this.ents.get(m.b); if (!L || !d || !b || b.k !== 'm') return; const pet = a && a.k === 's', k = m.k; if (m.a !== this.id && !pet && k !== 'dot') return;
    const n = pet ? 'Your helpers' : k === 0 ? 'Plain hits' : k === 'dot' ? 'Burning, poison and so on' : k === 're' ? 'Reactions' : SKILLS[k] ? SKILLS[k].name : 'What you are wearing', t = performance.now() / 1000; if (!L.t0 || t - (L.last || 0) > 6) L.t0 = t; L.last = t; L.h.push([t, d]); const q = L.sum.get(n) || { d: 0, n: 0, best: 0, k: SKILLS[k] && !pet ? k : '' }; q.d += d; q.n++; q.best = Math.max(q.best, ...m.d); L.sum.set(n, q); L.all += d;
  },
};
export const yardUi = ({ h, put, btn }) => ({
  ydHud() {
    const g = this.g, m = g.yd; if (!this.ydBox) { this.ydBox = h('section', { class: 'nkbox ydbox', hidden: true, 'aria-label': 'The Practice Yard' }); this.ydMeter = h('aside', { class: 'ydmeter', hidden: true, 'aria-label': 'What it was that hurt' }); this.root.append(this.ydBox, this.ydMeter); }
    const off = !m || !g.stage || !m.on, T = m && (DRILLS[m.id] || (m.id === 'scale' ? { by: 'scale', at: [] } : null)); document.body.classList.toggle('ydon', !off); this.ydBox.hidden = off || !T; this.ydMeter.hidden = off || !!T; if (off) { clearInterval(this.ydT); this.ydT = 0; return; }
    if (!T) { if (!this.ydT) this.ydT = setInterval(() => this.ydBoard(), 500); this.ydBoard(); return; }
    if (T.by === 'scale') return put(this.ydBox, h('p', { class: 'nktop' }, h('b', { class: m.left < 5 ? 'low' : '' }, clock(m.left)), h('span', {}, m.top ? `${big(m.top)} a second` : 'On the scales')), h('p', { class: 'ydrule' }, 'Hit him with everything that you have got'));
    const down = T.by === 'down', next = down ? T.at.find((n) => m.down < n) : 0;
    put(this.ydBox, h('p', { class: 'nktop' }, h('b', { class: m.left < 10 ? 'low' : '' }, clock(m.left)), h('span', { class: 'ydn' }, down ? `${m.down} ${T.of || 'down'}` : `${m.miss} mistake${m.miss === 1 ? '' : 's'}`), h('span', { class: 'ydb' }, T.at.map((n, i) => h('i', { class: `${COL[i]} ${i < m.got ? 'on' : ''}`, title: `${BUTTONS[i]}: ${down ? n : `at most ${n}`}` }, h('em', {}, String(n)))))),
      m.bar >= 0 ? h('div', { class: 'ydbar' }, h('i', { style: `width:${m.bar}%` })) : null, h('p', { class: 'ydrule' }, down && T.of !== 'slices' ? (next ? `${next - m.down} more for ${COL[T.at.indexOf(next)]}` : 'That is gold. Go on!') : T.of === 'slices' ? 'Keep them away from the pie' : m.id === 'floor' ? 'Do not be where it is red' : 'Bring him down in time'));
  },
  ydBoard() {
    const g = this.g, L = g.ydLog, m = g.yd; if (!L || !m || !this.ydMeter) return; const t = performance.now() / 1000; while (L.h.length && L.h[0][0] < t - SPAN) L.h.shift(); const now = L.h.reduce((a, q) => a + q[1], 0) / Math.max(3, Math.min(SPAN, t - (L.t0 || t))); if (t - (L.last || 0) < 1.5 && t - L.t0 > 5) L.top = Math.max(L.top, now);
    const rows = [...L.sum].sort((a, b) => b[1].d - a[1].d).slice(0, 6), mine = g.me ? Object.keys(g.me.skills).filter((k) => g.me.skills[k] > 0 && SKILLS[k] && SKILLS[k].mult && !SKILLS[k].passive && ![...L.sum.values()].some((q) => q.k === k)) : [];
    const key = JSON.stringify([Math.round(now), L.all, m.el]); if (key === this.ydKey) return; this.ydKey = key;
    put(this.ydMeter, h('p', { class: 'ydbig' }, h('b', {}, big(now)), h('span', {}, 'a second'), h('small', {}, `Best ${big(L.top)}`)), rows.length ? h('ol', {}, rows.map(([n, q]) => h('li', { style: `--p:${Math.round((q.d / rows[0][1].d) * 100)}%` }, h('span', {}, n), h('b', {}, `${Math.round((q.d / L.all) * 100)}%`), h('small', {}, `${q.n} time${q.n === 1 ? '' : 's'}, best ${big(q.best)}`)))) : h('p', { class: 'mut' }, 'Hit something. It is what they are for.'),
      rows.length && mine.length ? h('p', { class: 'ydnot' }, `Not used yet: ${mine.slice(0, 3).map((k) => SKILLS[k].name).join(', ')}${mine.length > 3 ? ` and ${mine.length - 3} more` : ''}`) : null,
      h('div', { class: 'row' }, h('label', {}, 'Made of ', h('select', { 'aria-label': 'What the straw is made of', onchange: (e) => { this.send({ t: 'yd', a: 'el', k: e.target.value }); e.target.blur(); } }, ELEMENTS.map((k) => h('option', { value: k, selected: k === m.el }, k === 'neutral' ? 'straw' : k)))), btn('Rest', () => { this.send({ t: 'yd', a: 'fresh' }); }, 'sm'), btn('Wipe', () => { g.ydLog = { h: [], sum: new Map(), all: 0, top: 0, t0: 0 }; this.ydKey = ''; this.ydBoard(); }, 'sm')));
  },
  ydAt(n, o) { if (n.role !== 'yard') return; const x = this.g.ext && this.g.ext.yd, lv = this.g.me.level; o('The Practice Yard', lv < 5 ? 'From level 5' : x && x.n ? `${rankOf(buttonsOf(x))}. ${buttonsOf(x)} of ${ALL} buttons` : 'Eleven drills, and a lot of straw', () => { if (lv < 5) return this.toast('"Level 5. Before that you only hurt yourselves."', 'warn'); this.close('npc', true); this.open('yard', 'The Practice Yard'); }); },
  w_yard() {
    const g = this.g, x = { b: {}, n: 0, ...((g.ext && g.ext.yd) || {}) }, all = buttonsOf(x), go = (n) => () => { this.closeAll(); this.send({ t: 'scene', a: 'start', id: 'yard', n }); }, up = RANKS.find(([n]) => n > all), k = this.ydSel && openDrill(x, this.ydSel) ? this.ydSel : DRILL_IDS.find((q) => !(x.b[q] > 0) && openDrill(x, q)) || DRILL_IDS.find((q) => (x.b[q] || 0) < 3) || 'hello', T = DRILLS[k], b = x.b[k] || 0;
    const dots = (n) => h('span', { class: 'ydb sm', 'aria-label': `${n} of 3 buttons` }, COL.map((c, i) => h('i', { class: `${c} ${i < n ? 'on' : ''}` })));
    return [h('div', { class: 'talk' }, bust('b:colonel', T.tip), h('div', {}, h('p', {}, `"${T.tip}"`), h('p', { class: 'mut' }, `${rankOf(all)}. ${all} of ${ALL} buttons.${up ? ` ${up[0] - all} more to ${up[1]}.` : ''}`))),
      h('div', { class: 'yddrills' }, DRILL_IDS.map((q) => { const ok = openDrill(x, q); return h('button', { type: 'button', class: q === k ? 'on' : '', disabled: !ok, onclick: () => { sfx('click'); this.ydSel = q; this.refresh('yard'); } }, h('span', {}, DRILLS[q].name), ok ? dots(x.b[q] || 0) : h('small', {}, `${DRILLS[q].need} buttons`)); })),
      h('div', { class: 'nkon1' }, h('b', {}, `${T.name} `, dots(b)), h('p', {}, k === 'exam' ? 'Everything that you have learned, all of it at once, and he has been looking forward to it for thirty years.' : T.rule), h('p', { class: 'mut' }, T.by === 'down' ? `${T.at.map((n, i) => `${n} for ${COL[i]}`).join(', ')}. ${T.sec} seconds.` : `${T.at.map((n, i) => `${n ? `at most ${n} mistake${n === 1 ? '' : 's'}` : 'no mistakes'} for ${COL[i]}`).join(', ')}. ${T.sec} seconds.`)),
      h('div', { class: 'row' }, btn('Begin', go(DRILL_IDS.indexOf(k)), 'pri'), btn('Just let me hit something', go(-1))), h('p', { class: 'mut' }, 'The straw is as tough as you are strong, so new gear does not make it easier. In the open yard a board shows which of your skills does what.')];
  },
});
