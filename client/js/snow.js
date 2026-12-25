// The snowball war on the player's side: three ways to throw, who is how cold, and who comes along.
import { bust, mug } from './faces.js';
import { npcSheet } from './assets.js';
import { sfx } from './audio.js';
import { season } from '../shared/maps.js';
import { AMMO, FOLK, MATCHES, THROWS, TWIST, bits3, friends, openTo, snowy, starsOf, teamOf } from '../shared/snow.js';
const T2 = Math.PI * 2, clock = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`, SIDE = ['#ff5c74', '#2fc4b4'], KEYS = ['throw', 'lob', 'big'], STAR = ['Win', 'Win by three', 'Never on the bench'];
export const snowGame = {
  on_sn(m) {
    if (m.off) { this.sn = null; this.snMe = null; this.ui.snHud(); return; } if (m.hit) { this.snHit = this.r.t; return; } if (m.pack) { sfx('tick'); return; } if (m.me) { this.snMe = m.me; this.ui.snHud(); return; } if (!this.sn) this.duoFit(23); this.sn = m; this.ui.snHud();
  },
  on_snt(m) { // a snowball out in the world, with no war to go with it
    const a = this.ents.get(m.i), b = this.ents.get(m.b), f = this.r.fx; if (!a) return; a.d = Math.round(Math.atan2(m.y - a.y, m.x - a.x) / (Math.PI / 4) + 8) % 8; this.anim(a, a.k === 'n' ? 'talk' : 'attack', 0.4); if (this.near(a)) sfx('swing');
    const to = { x: m.x, y: m.y }; f.shot(a, to, 'frost', { pic: 'snow', arc: 34, light: 0, life: m.s, end: () => { f.burst(m.x, m.y, 12, 'light', 20, 2.2); f.puff(m.x, m.y, 3, 0.35); if (b && Math.hypot(b.x - m.x, b.y - m.y) < 0.9) b.shake = this.r.t; if (this.near(to)) sfx('tick'); } }); if (m.i === this.id) { this.snAgain = { i: m.b, t: this.r.t + 9 }; this.ui.snMore(); }
  },
  snAt(i) { const e = this.ents.get(i); if (!e || e.gone) { this.ui.toast('Nobody there any more.', 'info'); return; } this.send({ t: 'sn', a: 'at', i }); },
  snSnow() { return snowy(this.mapId, season) && !this.stage; },
  snThrow(a) { // at whoever is closest to the pointer, or closest to you
    let best = 0; if (this.mouse && !this.touch && this.sn) { const [x, y] = this.r.toWorld(...this.mouse); let d = 3.2; for (const [id, s, w] of this.sn.f) { const e = s && w ? this.ents.get(id) : null, q = e ? Math.hypot(e.x - x, e.y - y) : 99; if (q < d) { d = q; best = id; } } } this.send({ t: 'sn', a, i: best });
  },
  snFocus(f) { // halfway between you and those who are after you
    let x = 0, y = 0, n = 0; for (const [id, s, w] of this.sn.f) { const e = s && w ? this.ents.get(id) : null; if (!e) continue; const k = 1 / (1 + Math.hypot(e.x - f.x, e.y - f.y) ** 2); x += e.x * k; y += e.y * k; n += k; } const r = this.r, lie = r.cssH < 500 ? 1.4 : 0, tall = r.cssW < 560, k = tall ? 0.58 : 0.6, X = (n ? x / n : this.sn.o[0]) * (1 - k) + f.x * k + lie, Y = (n ? y / n : this.sn.o[1]) * (1 - k) + f.y * k + lie * 0.6, q = this.snF && r.t - this.snF.t < 0.5 ? this.snF : { x: f.x, y: f.y, t: r.t }, a = 1 - Math.exp(-(r.t - q.t) * 2.2); this.snF = { x: q.x + (X - q.x) * a, y: q.y + (Y - q.y) * a, t: r.t }; return this.snF;
  },
  snKey(c, e) { const i = ['Digit1', 'Digit2', 'Digit3'].indexOf(c), k = i >= 0 ? KEYS[i] : c === 'Space' ? 'throw' : c === 'KeyQ' ? 'lob' : c === 'KeyE' ? 'big' : ''; if (!k) return false; e.preventDefault(); if (!e.repeat) this.snThrow(k); return true; },
  snOver(r) { this.snFrost(r); this.snWar(r); },
  snWar(r) {
    const m = this.sn; if (!m || !this.stage || this.stage.cut) return; const o = r.o, d = r.dpr, k = Math.max(0.8, Math.min(1.15, r.k)); o.save();
    for (const [id, side, warm, top, out] of m.f) {
      const e = this.ents.get(id); if (!e) continue; const [x, y] = r.toScreen(e.x, e.y); if (!out) { o.strokeStyle = SIDE[side]; o.lineWidth = (id === this.id ? 3.5 : 2.5) * d; o.beginPath(); o.ellipse(x * d, y * d, 20 * r.k * d, 10 * r.k * d, 0, 0, T2); o.stroke(); }
      const y1 = y - ((e.top || 60) + 9) * r.k - 6 * k; if (out) { r.text(`Cocoa ${out}`, x, y1, '#ffd97a', 13); continue; } for (let i = 0; i < top; i++) { const X = x + (i - (top - 1) / 2) * 11 * k; o.beginPath(); o.arc(X * d, y1 * d, 4.2 * k * d, 0, T2); o.fillStyle = i < warm ? SIDE[side] : 'rgba(20,16,40,.55)'; o.fill(); o.lineWidth = 1.5 * d; o.strokeStyle = '#fff'; o.stroke(); }
    }
    o.restore();
  },
  snFrost(r) { // some of it got you
    const o = r.o, d = r.dpr, t = r.t - (this.snHit || -9); if (t < 0.6) { const g = o.createRadialGradient(r.cssW * d / 2, r.cssH * d / 2, Math.min(r.cssW, r.cssH) * d * 0.3, r.cssW * d / 2, r.cssH * d / 2, Math.max(r.cssW, r.cssH) * d * 0.62); g.addColorStop(0, 'rgba(235,246,255,0)'); g.addColorStop(1, `rgba(235,246,255,${0.85 * (1 - t / 0.6)})`); o.fillStyle = g; o.save(); o.fillRect(0, 0, r.cssW * d, r.cssH * d); o.restore(); }
  },
};
export const snowUi = ({ h, put, btn }) => ({
  snHud() {
    const g = this.g, m = g.sn, q = g.snMe; if (!this.snBox) { this.snBox = h('section', { class: 'nkbox snbox', hidden: true, 'aria-label': 'The snowball war' }); this.snActs = h('div', { class: 'snacts', hidden: true }); this.root.append(this.snBox, this.snActs); }
    const off = !m || !q || !g.stage || !m.on; this.snBox.hidden = this.snActs.hidden = off; document.body.classList.toggle('snon', !off); if (!g.kit && !g.hb) document.body.classList.toggle('nkon', !off); if (off) { this.snKeyed = ''; return; }
    const key = JSON.stringify([m.sc, m.left, m.w]); if (key !== this.snTop) { this.snTop = key; put(this.snBox, h('p', { class: 'nktop' }, h('span', { class: 'sna' }, 'Lower Street'), h('b', { class: 'snsc' }, `${m.sc[0]} : ${m.sc[1]}`), h('span', { class: 'snb' }, 'Upper Street'), h('span', { class: m.left < 15 ? 'low' : '' }, m.left ? clock(m.left) : 'One more!')), h('p', { class: 'ydrule' }, `First to ${m.to}`, m.w ? h('span', { class: 'snwind', title: 'The wind takes what you throw', style: `--a:${m.w > 0 ? 135 : -45}deg` }, ' Wind ', h('i', {}, Math.abs(m.w) > 1 ? '⇒' : '→')) : null)); }
    const k2 = JSON.stringify(q); if (k2 === this.snKeyed) return; this.snKeyed = k2; const dots = h('p', { class: 'sndots', 'aria-label': `${q.a} of ${AMMO} snowballs` }, Array.from({ length: AMMO }, (_, i) => h('i', { class: i < q.a ? 'on' : '' })));
    put(this.snActs, dots, h('div', {}, KEYS.map((a, i) => h('button', { type: 'button', class: `btn ${a === 'throw' ? 'pri' : ''} sn-${a}`, disabled: !!q.cold || q.a < THROWS[a].cost, onpointerdown: (e) => { e.preventDefault(); g.snThrow(a); }, onkeydown: (e) => { if (e.key === 'Enter') g.snThrow(a); } }, h('b', {}, THROWS[a].n), h('small', {}, g.touch || matchMedia('(pointer: coarse)').matches ? (THROWS[a].cost > 1 ? 'Three balls' : '') : `${i + 1}`)))));
  },
  snMore() { // one is never enough
    const g = this.g, m = g.snAgain; if (!this.snAg) { this.snAg = h('div', { class: 'snagain', hidden: true }, btn('Another one!', () => { if (g.snAgain) g.snAt(g.snAgain.i); }, 'pri')); this.hud.append(this.snAg); } clearTimeout(this.snAgT); const on = m && g.snSnow(); this.snAg.hidden = !on; if (on) this.snAgT = setTimeout(() => { this.snAg.hidden = true; }, 7000);
  },
  snToss(n, o) { if (this.g.snSnow()) { const e = [...this.g.ents.values()].find((q) => q.k === 'n' && q.npc === n.id); if (e) o('Throw a snowball', 'At them, yes', () => { this.close('npc', true); this.g.snAt(e.i); }); } },
  snAt(n, o) { if (n.role !== 'snow') return; const x = this.g.ext && this.g.ext.sn, lv = this.g.me.level; o('The Snowball War', lv < 4 ? 'From level 4' : x && x.n ? `${starsOf(x)} of ${MATCHES.length * 3} stars` : 'Two streets, and nineteen winters', () => { if (lv < 4) return this.toast('"Level 4. We do not throw at people who are smaller than the snowballs."', 'warn'); this.close('npc', true); this.snSel = null; this.open('snow', 'The Snowball War'); }); },
  w_snow() {
    const g = this.g, x = { s: [], n: 0, team: [], ...((g.ext && g.ext.sn) || {}) }, open = Math.min(openTo(x), MATCHES.length - 1), n = this.snSel != null && this.snSel <= open ? this.snSel : open, M = MATCHES[n], L = friends(x).filter((k) => !M.who.includes(k)), size = M.who.length - 1 - (M.tw === 'last' ? 1 : 0), T = teamOf(x, size, M), won = (x.s[n] || 0);
    const face = (k) => mug({ s: FOLK[k].s }, () => npcSheet(FOLK[k].s)), stars = (v) => h('span', { class: 'snst', 'aria-label': `${bits3(v)} of 3 stars` }, [1, 2, 4].map((b, i) => h('i', { class: v & b ? 'on' : '', title: STAR[i] }, '★')));
    return [h('div', { class: 'talk' }, bust('sb_halla', M.say), h('div', {}, h('p', {}, `"${M.say}"`), h('p', { class: 'mut' }, `${starsOf(x)} of ${MATCHES.length * 3} stars.`))),
      h('div', { class: 'yddrills' }, MATCHES.map((q, i) => h('button', { type: 'button', class: i === n ? 'on' : '', disabled: i > open, onclick: () => { sfx('click'); this.snSel = i; this.refresh('snow'); } }, h('span', {}, i > open ? 'Not yet' : q.n), i > open ? null : stars(x.s[i] || 0)))),
      h('div', { class: 'nkon1' }, h('b', {}, M.n, ' ', stars(won)), h('p', {}, `First to ${M.to}. ${M.tw ? `${TWIST[M.tw]}.` : ''} Against ${M.who.map((k) => FOLK[k].n).join(', ')}.`), won & 1 ? null : h('p', { class: 'mut' }, `Win, and ${FOLK[M.join].n} joins Lower Street.`)),
      h('h4', {}, size ? `Who comes along? ${size} of these` : 'Who comes along?'), h('div', { class: 'snteam' }, L.map((k) => h('button', { type: 'button', class: T.includes(k) ? 'on' : '', 'aria-pressed': String(T.includes(k)), title: FOLK[k].w, onclick: () => { sfx('click'); this.send({ t: 'sn', a: 'team', k }); } }, face(k), h('span', {}, h('b', {}, FOLK[k].n), h('small', {}, FOLK[k].w))))),
      h('div', { class: 'row' }, btn('To the slope!', () => { this.closeAll(); this.send({ t: 'scene', a: 'start', id: 'snow', n }); }, 'pri')), h('p', { class: 'mut' }, 'Friends in your party take the places of the neighbours. Tap somebody to throw at them, tap the ground to walk, stand still to pack snow.')];
  },
});
