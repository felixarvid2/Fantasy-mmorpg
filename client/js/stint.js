// Being the boss, on the player's side: what you can do, how they are doing, how good the evening is, and what they wrote about it afterwards.
import { bust, mug, beastMug } from './faces.js';
import { heroSheet } from './assets.js';
import { sfx } from './audio.js';
import { MOBS } from '../shared/monsters.js';
import { GOALS, HEROES, MOVES, SHIFTS, SPEECH, STAR3, FULL, WISHES, bits3, openTo, starsOf } from '../shared/stint.js';
const T2 = Math.PI * 2, clock = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`, five = (h, s) => h('span', { class: 'snst', 'aria-label': `${s} of 5 stars` }, [1, 2, 3, 4, 5].map((i) => h('i', { class: i <= s ? 'on' : '' }, '★')));
export const stintGame = {
  on_bs(m) {
    if (m.off) { this.bs = null; this.ui.bsHud(); this.ui.bsReviews(null); return; } if (m.rev) { this.bs = null; this.ui.bsHud(); this.ui.bsReviews(m); return; }
    if (!this.bs) this.duoFit(23); const was = this.bs; this.bs = m; if (was && m.hp < was.hp) this.bsHurt = this.r.t; this.ui.bsHud();
  },
  bsDo(k) { // at the pointer. On a touch screen, and from the keyboard of somebody who has not pointed at anything, the boss works it out
    const D = this.bs && this.bs.on ? SHIFTS[this.bs.n] : null; if (!D) return; if (k === 'speech' || k === 'fall' || MOVES[k].self || this.touch || !this.mouse || this.padOn) return this.send({ t: 'bs', a: 'go', k }); const [x, y] = this.r.toWorld(...this.mouse); this.send({ t: 'bs', a: 'go', k, x: +x.toFixed(2), y: +y.toFixed(2) });
  },
  bsFocus(f) { // a little towards whoever is after you
    let x = 0, y = 0, n = 0; for (const [id, , , st] of this.bs.h) { const e = this.ents.get(id); if (!e || st === 1) continue; const k = 1 / (1 + (e.x - f.x) ** 2 + (e.y - f.y) ** 2); x += e.x * k; y += e.y * k; n += k; } const r = this.r, low = r.cssW < 560 ? 1.3 : r.cssH < 500 ? 1 : 0.5, X = (n ? f.x * 0.62 + (x / n) * 0.38 : f.x) + low, Y = (n ? f.y * 0.62 + (y / n) * 0.38 : f.y) + low, q = this.bsF && r.t - this.bsF.t < 0.5 ? this.bsF : { x: f.x, y: f.y, t: r.t }, a = 1 - Math.exp(-(r.t - q.t) * 2.4); this.bsF = { x: q.x + (X - q.x) * a, y: q.y + (Y - q.y) * a, t: r.t }; return this.bsF;
  },
  bsKey(c, e) { const D = SHIFTS[this.bs.n], i = /^Digit[1-4]$/.test(c) ? +c[5] - 1 : c === 'Space' ? 0 : -1, k = i >= 0 ? D.kit[i] : c === 'Digit5' || c === 'KeyE' ? 'speech' : c === 'Digit6' || c === 'KeyF' ? 'fall' : ''; if (!k) return false; e.preventDefault(); if (!e.repeat) this.bsDo(k); return true; },
  bsPad(hit) { const D = SHIFTS[this.bs.n]; ['a', 'x', 'y', 'b'].forEach((b, i) => { if (hit(b) && D.kit[i]) this.bsDo(D.kit[i]); }); if (hit('rb')) this.bsDo('speech'); if (hit('lb')) this.bsDo('fall'); },
  bsOver(r) { // hearts, and what is the matter with them
    const m = this.bs; if (!m || !m.on || !this.stage || this.stage.cut) return; const o = r.o, d = r.dpr, k = Math.max(0.8, Math.min(1.15, r.k)); o.save();
    for (const [id, hp, top, st, help, cake] of m.h) {
      const e = this.ents.get(id); if (!e) continue; const [x, y] = r.toScreen(e.x, e.y), y1 = y - (st === 1 ? 30 : (e.top || 60) + 9) * r.k - 6 * k; if (help) { o.beginPath(); o.arc(x * d, y1 * d - 12 * k * d, 8 * k * d, -Math.PI / 2, -Math.PI / 2 + (T2 * help) / 100); o.strokeStyle = '#8dffb0'; o.lineWidth = 4 * k * d; o.stroke(); }
      if (st === 1) { r.text('Down', x, y1, '#ff9aa8', 13); continue; } if (st) r.text(st === 2 ? 'Zzz' : 'Help!', x, y1 - 13 * k, st === 2 ? '#c9b8ff' : '#ffd97a', 13); if (cake) r.text('Cake!', x, y1 - 13 * k, '#ffd97a', 14);
      const w = Math.min(64, 26 + top * 2) * k * d, X = x * d - w / 2, Y = y1 * d - 4 * k * d; o.fillStyle = 'rgba(20,16,40,.85)'; o.fillRect(X - 1.5 * d, Y - 1.5 * d, w + 3 * d, 8 * k * d + 3 * d); o.fillStyle = hp <= top / 3 ? '#ff5c74' : '#7be08a'; o.fillRect(X, Y, (w * hp) / top, 8 * k * d);
    }
    o.restore();
  },
};
export const stintUi = ({ h, put, btn }) => ({
  bsHud() {
    const g = this.g, m = g.bs; if (!this.bsBox) { this.bsBox = h('section', { class: 'nkbox bsbox', hidden: true, 'aria-label': 'Your shift' }); this.bsActs = h('div', { class: 'snacts bsacts', hidden: true }); this.root.append(this.bsBox, this.bsActs); }
    const off = !m || !g.stage || !m.on; this.bsBox.hidden = this.bsActs.hidden = off; document.body.classList.toggle('snon', !off || !!(g.sn && g.sn.on)); document.body.classList.toggle('bson', !off); if (!g.kit && !g.hb && !g.sn) document.body.classList.toggle('nkon', !off); if (off) { this.bsK1 = this.bsK2 = ''; return; } const D = SHIFTS[m.n];
    const k1 = JSON.stringify([m.hp, m.sh, m.left, m.cake, m.full]); if (k1 !== this.bsK1) { this.bsK1 = k1; const bar = (c, n, v, t, mark) => h('div', { class: `bsbar ${c}` }, h('span', {}, n), h('div', { role: 'meter', 'aria-label': n, 'aria-valuenow': v, 'aria-valuemax': t }, h('i', { style: `width:${(v / t) * 100}%` }), mark ? h('em', { style: `left:${mark}%` }) : null), h('b', {}, v)); put(this.bsBox, bar(m.hp < m.top / 3 ? 'you low' : 'you', 'You', m.hp, m.top, D.goal === 'fall' ? 33 : 0), bar(m.sh < 25 ? 'eve low' : 'eve', 'The evening', m.sh, 100, D.goal === 'fall' ? FULL : STAR3), h('p', { class: 'ydrule' }, m.full === 2 ? 'Now! Fall over!' : m.full ? 'Let them hit you' : GOALS[D.goal], D.sec ? h('b', { class: m.left < 11 ? 'low' : '' }, `  ${clock(m.left)}`) : null, D.goal === 'guard' ? `  Cake: ${m.cake} of 6` : null)); }
    const k2 = JSON.stringify([m.cd, m.sc, m.sp, m.full, m.n]); if (k2 === this.bsK2) return; this.bsK2 = k2; const tap = g.touch || matchMedia('(pointer: coarse)').matches, one = (k, n, w, cd, key, c = '') => h('button', { type: 'button', class: `btn ${c}`, disabled: cd > 0, title: w, onpointerdown: (e) => { e.preventDefault(); g.bsDo(k); }, onkeydown: (e) => { if (e.key === 'Enter') g.bsDo(k); } }, h('b', {}, n), h('small', {}, cd > 0 ? `${cd} s` : tap ? '' : key));
    put(this.bsActs, h('div', {}, D.kit.map((k, i) => one(k, MOVES[k].n, MOVES[k].w, m.cd[i], `${i + 1}`, 'pri')), m.full === 2 ? one('fall', 'Fall over', 'Do it properly', 0, '6', 'bsp') : one('speech', SPEECH.n, SPEECH.w, m.sp ? 1 : m.sc, '5', 'bsp')));
  },
  bsReviews(m) { // one card each, and nobody was asked to be kind
    if (this.bsRev) { this.bsRev.remove(); this.bsRev = null; } if (!m) return; const ok = () => { this.g.send({ t: 'bs', a: 'ok' }); this.bsReviews(null); }, b = btn('Hang up the costume', ok, 'pri');
    this.bsRev = h('section', { class: 'win bsrev', role: 'dialog', 'aria-label': 'What they wrote' }, h('header', {}, h('h3', {}, 'What they wrote about it')), h('div', { class: 'scroll' }, h('p', { class: 'bsavg' }, h('b', {}, m.avg.toFixed(1)), five(h, Math.round(m.avg)), h('span', {}, `${m.rev.length} ${m.rev.length === 1 ? 'review' : 'reviews'}`)), m.rev.map(([k, s, t]) => { const K = HEROES[k], [l, tr, sx, hr, dy] = K.look; return h('article', {}, mug({ l, tr, sx, h: hr, dy }, () => heroSheet(l, tr, sx, hr, dy)), h('div', {}, h('p', {}, h('b', {}, K.n), ' ', five(h, s)), h('p', {}, `"${t}"`))); }), h('div', { class: 'row' }, b))); this.root.append(this.bsRev); sfx('good'); b.focus({ preventScroll: true });
  },
  bsAt(n, o) { if (n.role !== 'stint') return; const x = this.g.ext && this.g.ext.bs, lv = this.g.me.level; o('Stand in for a boss', lv < 12 ? 'From level 12' : x && x.n ? `${starsOf(x)} of ${SHIFTS.length * 3} stars` : 'They need a day off as well', () => { if (lv < 12) return this.toast('"Level 12, please. The costume is heavy, and it bites."', 'warn'); this.close('npc', true); this.bsSel = null; this.open('stint', 'Relief & Daughter'); }); },
  w_stint() {
    const g = this.g, x = { s: [], n: 0, ...((g.ext && g.ext.bs) || {}) }, open = Math.min(openTo(x), SHIFTS.length - 1), n = this.bsSel != null && this.bsSel <= open ? this.bsSel : open, D = SHIFTS[n], v = x.s[n] || 0, B = MOBS[D.b], star = (b, t) => h('li', { class: v & b ? 'on' : '' }, h('i', {}, '★'), t), stars = (q) => h('span', { class: 'snst', 'aria-label': `${bits3(q)} of 3 stars` }, [1, 2, 4].map((b) => h('i', { class: q & b ? 'on' : '' }, '★')));
    const face = (k) => { const K = HEROES[k], [l, tr, sx, hr, dy] = K.look; return h('figure', {}, mug({ l, tr, sx, h: hr, dy }, () => heroSheet(l, tr, sx, hr, dy)), h('figcaption', {}, K.n)); };
    return [h('div', { class: 'talk' }, bust('bs_ada', ''), h('div', {}, h('p', {}, `"${D.away || 'This is the last one in the book. It is Father\'s handwriting. Come here, and I will tell you about it.'}"`), h('p', { class: 'mut' }, `${starsOf(x)} of ${SHIFTS.length * 3} stars.`))),
      h('div', { class: 'yddrills' }, SHIFTS.map((q, i) => h('button', { type: 'button', class: i === n ? 'on' : '', disabled: i > open, onclick: () => { sfx('click'); this.bsSel = i; this.refresh('stint'); } }, h('span', {}, i > open ? 'Not yet' : q.n), i > open ? null : stars(x.s[i] || 0)))),
      h('div', { class: 'nkon1 bsone' }, beastMug(D.b, 0.8), h('div', {}, h('b', {}, `You are ${B.name}`), h('ul', { class: 'bsgoals' }, star(1, GOALS[D.goal]), star(2, WISHES[D.wish][0]), star(4, 'A good evening for everybody')), h('p', { class: 'mut' }, D.kit.map((k) => MOVES[k].n).join(', '), ', and a speech.'))),
      h('h4', {}, 'Who has booked'), h('div', { class: 'bswho' }, D.who.map(face)), h('div', { class: 'row' }, btn('Put on the costume', () => { this.closeAll(); this.send({ t: 'scene', a: 'start', id: 'stint', n }); }, 'pri'))];
  },
});
