// The Cheese War on the screen: a rolling cheese, who stands where, Old Magda's opinion, and how it ended.
import { LINES } from '../shared/classes.js';
import { WAR, SIDES, MID } from '../shared/cheesefield.js';
import { A } from './assets.js';
import { iso } from './vfx.js';
import { play, sfx } from './audio.js';
const TURN = Math.PI * 2 / 24, PICK = { cw_mustard: 'found mustard: harder blows', cw_bell: 'rang the cowbell: everybody runs', cw_cracker: 'ate a cracker', cw_fondue: 'spilled the fondue: the others are stuck' };
export const warGame = {
  on_cw(m) {
    const U = this.ui, now = performance.now(), W = this.war;
    if (m.s === 'queue') { this.warQ = m.n ? { n: m.n, at: now + m.ms } : null; return U.warBar(); }
    if (m.s === 'state') { this.warQ = null; const T = new Map(); m.tm.forEach((l, i) => l.forEach((q) => T.set(q, i))); const fresh = !W || W.id !== m.cheese, on = m.ph === 'on' && (!W || W.ph !== 'on'); this.war = { ...(fresh ? { say: [], down: 0, n: [0, 0], spin: 0 } : W), id: m.cheese, ph: m.ph, me: m.me, x: m.x, v: m.v, at: now, end: now + m.ms, T }; if (fresh) { U.closeAll(); U.banner(`You are ${SIDES[m.me].n}`, `Roll the cheese to the ${m.me ? 'blue' : 'red'} gate. Stand close to it, and keep the others away`); } if (on) { sfx('bell'); U.banner('The cheese is free!', ''); } return U.warBar(); }
    if (!W) return;
    if (m.s === 'at') { Object.assign(W, { x: m.x, v: m.v, at: now, n: m.n, end: now + m.ms, late: m.o }); return U.warBar(); }
    if (m.s === 'say') { W.say = { m: m.m, t: now + 3200 + m.m.length * 45 }; sfx('chat', 0.2); return U.warBar(); }
    if (m.s === 'ev') { W.ev = m.k ? { k: m.k, end: now + m.ms, d: m.d } : null; if (m.k === 'tea') sfx('bell2'); if (m.k === 'geese') { sfx('gull'); this.r.fx.tele(m.x, m.y, 2.2, 'light', m.ms, {}); } if (m.k === 'hill') { sfx('rumble'); this.r.fx.shake = 7; } return U.warBar(); }
    if (m.s === 'pick') { sfx(m.k === 'cw_bell' ? 'bell2' : 'pick'); return U.warFeed(m.n, PICK[m.k], W.T.get(m.i)); }
    if (m.s === 'fell') { if (m.by === this.id) sfx('good', 0.3); return U.warFeed(m.a || 'The cheese', `over ${m.b}`, m.by ? W.T.get(m.by) : 1 - W.T.get(m.i)); }
    if (m.s === 'out') { W.down = now + m.n * 1000; this.target = 0; return U.warBar(); } if (m.s === 'back') { W.down = 0; return U.warBar(); }
    if (m.s === 'end') { W.ph = 'end'; W.v = 0; W.x = m.x; W.end = 0; W.ev = null; W.down = 0; W.res = m; W.say = null; this.target = 0; U.warBar(); sfx(m.me ? 'good' : 'bad'); play(m.me ? 'finale' : 'tender', true); setTimeout(() => { if (this.war === W) U.open('warend', m.me ? 'You have won the cheese' : 'They have got the cheese'); }, 1700); }
  },
  warX(now = performance.now()) { const W = this.war; return Math.max(-WAR.goal, Math.min(WAR.goal, W.x + (W.v || 0) * Math.min(1.2, (now - W.at) / 1000))); },
  warTick(dt) {
    const W = this.war; if (!W) return; if (this.mapId !== 'cheese') { if (W.seen) { this.war = null; this.ui.close('warend', true); this.ui.warBar(); } return; } W.seen = 1; const c = this.ents.get(W.id); if (!c) return;
    const to = this.warX(), d = to - (W.sx ?? to); W.sx = (W.sx ?? to) + d * Math.min(1, dt * 9); c.x = MID[0] + W.sx; c.y = MID[1]; const f = ((Math.floor(W.sx / TURN) % 8) + 8) % 8; if (c.s !== `cw_c${f}`) { c.s = `cw_c${f}`; if (W.v && Math.random() < 0.5) this.r.fx.burst(c.x - Math.sign(W.v) * 0.8, c.y, 3, 'sand', 8, 0.8); }
    if (W.v && this.r.t > (W.hum || 0)) { W.hum = this.r.t + 1.7; if (this.near(c)) sfx('rumble', 0.12); }
  },
  warFoe(e) { const W = this.war, a = W.T.get(e.i); return W.ph === 'on' && !(W.ev && W.ev.k === 'tea') && a != null && a !== W.me && !e.dead; },
  warCol(i) { const a = this.war && this.war.T.get(i); return a == null ? null : ['#9cc9ff', '#ffb0a4'][a]; },
  drawWar(g, r) {
    const W = this.war, c = W && this.ents.get(W.id); if (!c) return; const t = r.t, disc = (x, y, R, col, a, dash) => { const [p, q] = iso(x, y); g.globalAlpha = a * 0.28; g.fillStyle = col; g.beginPath(); g.ellipse(p - r.cx, q - r.cy, R * 45.25, R * 22.6, 0, 0, 7); g.fill(); g.globalAlpha = a; g.strokeStyle = col; g.lineWidth = 2; if (dash) { g.setLineDash([9, 7]); g.lineDashOffset = -t * 14; } g.stroke(); g.setLineDash([]); g.globalAlpha = 1; };
    const lead = W.v > 0 ? 0 : W.v < 0 ? 1 : -1; disc(c.x, c.y, WAR.reach, lead < 0 ? '#ffe7a0' : SIDES[lead].c, 0.6, true); if (lead >= 0) for (let i = 0; i < 3; i++) { const k = (t * 0.9 + i / 3) % 1, s = lead ? -1 : 1, [p, q] = iso(c.x + s * (1.3 + k * 2), c.y); g.globalAlpha = (1 - k) * 0.8; g.strokeStyle = SIDES[lead].c; g.lineWidth = 4; g.beginPath(); g.moveTo(p - r.cx - s * 12, q - r.cy + s * 2); g.lineTo(p - r.cx, q - r.cy); g.lineTo(p - r.cx - s * 2, q - r.cy - s * 9); g.stroke(); g.globalAlpha = 1; }
    for (const [i, a] of W.T) { const e = this.ents.get(i); if (e && !e.dead && !e.hid) disc(e.x, e.y, i === this.id ? 0.52 : 0.42, SIDES[a].c, i === this.id ? 1 : 0.75); }
  },
};
export const warUi = ({ h, put, btn }) => {
  const pic = (k, s = 1) => { const f = A.props && A.props[k]; if (!f) return null; const c = h('canvas', { width: f[2], height: f[3], 'aria-hidden': 'true', style: `width:${f[2] * s}px;height:${f[3] * s}px` }); c.getContext('2d').drawImage(A.propImg, f[0], f[1], f[2], f[3], 0, 0, f[2], f[3]); return c; }, mmss = (ms) => { const s = Math.max(0, Math.ceil(ms / 1000)); return `${s / 60 | 0}:${String(s % 60).padStart(2, '0')}`; };
  return {
    warAt(n, o) {
      if (n.id !== 'magda') return; const lv = this.g.me.level, r = (this.g.ext && this.g.ext.cw) || [0, 0], done = () => this.close('npc', true);
      o('The Cheese War', lv < WAR.lv ? `From level ${WAR.lv}` : r[0] + r[1] ? `${r[0]} won, ${r[1]} lost` : 'Five against five, about a cheese', () => { done(); if (this.g.warQ) this.send({ t: 'cw', a: 'out' }); else this.send({ t: 'cw', a: 'join' }); }); o('How does one win?', 'Everything there is to know', () => { done(); this.open('war', 'The Cheese War'); }); o('Spend cheese rinds', `${this.count('rind')} in your bag`, () => { this.tokShop = 'rind'; done(); this.open('tokens', 'Cheese Rinds'); });
    },
    warTock(now) { if (now - (this.warT || 0) > 200) { this.warT = now; this.warBar(); } },
    warFeed(a, m, side) { if (!this.warLog) return; const row = h('div', { class: side ? 'lo' : 'up' }, h('b', {}, a), ` ${m}`); this.warLog.append(row); while (this.warLog.children.length > 4) this.warLog.firstChild.remove(); setTimeout(() => row.remove(), 5200); },
    warBar() {
      const g = this.g, W = g.war, Q = g.warQ, now = performance.now();
      if (!this.warBox) {
        const C = h('i', { class: 'ch' }); this.warParts = { C, v: h('span', { class: 'ar' }), t: h('b', { class: 'tm' }), a: h('em', { class: 'up' }), b: h('em', { class: 'lo' }), ev: h('div', { class: 'ev' }), say: h('div', { class: 'magda', 'aria-live': 'polite' }), down: h('div', { class: 'wdown' }) }; const P = this.warParts; this.warLog = h('div', { class: 'wlog' });
        this.warBox = h('div', { class: 'warbar' }, h('div', { class: 'lane' }, P.a, h('div', { class: 'wroad' }, h('u'), C, P.v), P.b), P.t, P.ev, P.say); this.hud.append(this.warBox, this.warLog, P.down);
        this.warQue = h('div', { class: 'dubox' }); this.hud.append(this.warQue);
      }
      this.warQue.hidden = !Q; if (Q) put(this.warQue, h('b', {}, 'The Cheese War'), h('span', {}, `${Q.n} waiting, ${mmss(Q.at - now)}`), btn('Change my mind', () => this.send({ t: 'cw', a: 'out' }), 'sm'));
      const P = this.warParts, on = !!W && g.mapId === 'cheese'; this.warBox.hidden = !on; P.down.hidden = !on || !(W.down > now); this.hud.classList.toggle('warring', on); if (!on) { put(this.warLog); return; }
      if (!P.C.firstChild) { const c = pic('cw_c0', 0.42); if (c) P.C.append(c); } const x = g.warX(now), pc = 50 + (x / WAR.goal) * 50; P.C.style.left = `${pc}%`; P.v.style.left = `${pc}%`; P.v.textContent = W.v > 0 ? '›››'.slice(0, W.v > 0.7 ? 3 : 2) : W.v < 0 ? '‹‹‹'.slice(0, W.v < -0.7 ? 3 : 2) : ''; P.v.className = `ar ${W.v < 0 ? 'l' : ''}`;
      put(P.a, W.me === 0 ? 'You' : SIDES[0].n, h('small', {}, `${W.n[0]}`)); put(P.b, h('small', {}, `${W.n[1]}`), W.me === 1 ? 'You' : SIDES[1].n); P.t.textContent = W.ph === 'end' ? '' : W.ph === 'count' ? `Starts in ${Math.max(0, Math.ceil((W.end - now) / 1000))}` : W.late ? `Overtime ${mmss(W.end - now)}` : mmss(W.end - now); P.t.classList.toggle('hot', !!W.late || (W.ph === 'on' && W.end - now < 30000));
      const E = W.ev && W.ev.end > now ? W.ev : null; P.ev.textContent = !E ? '' : E.k === 'tea' ? `Tea! Nobody may hit anybody for ${Math.ceil((E.end - now) / 1000)}` : E.k === 'geese' ? 'Geese! Get off the road!' : `The field is tilting ${E.d > 0 ? 'towards the red gate' : 'towards the blue gate'}`;
      const S = W.say && W.say.t > now ? W.say.m : ''; if (P.say.dataset.m !== S) { P.say.dataset.m = S; P.say.textContent = S ? `Old Magda: ${S}` : ''; } if (!P.down.hidden) put(P.down, h('b', {}, 'You are having a little lie-down'), h('span', {}, `Up again in ${Math.ceil((W.down - now) / 1000)}`));
    },
    w_war() {
      const r = (this.g.ext && this.g.ext.cw) || [0, 0]; return [h('div', { class: 'warhow' }, h('p', {}, 'Upper Nettle and Lower Nettle have been fighting about one cheese since 1821. They are always a few people short, and it does not matter where one comes from.'), h('ul', {}, h('li', {}, 'Stand close to the cheese, and it rolls towards the other village. The more you are, the faster it goes. What rolls, rolls easier.'), h('li', {}, 'If somebody from the other village stands there too, it goes slowly, or not at all. Persuade them to leave.'), h('li', {}, 'Nobody dies. One lies down for a moment, and gets up at one\'s own gate. Levels are evened out.'), h('li', {}, 'After five minutes, whoever has pushed it further wins. As long as the others are still touching it, the game goes on a little.')),
        h('div', { class: 'snacks' }, [['cw_mustard', 'Mustard', 'You hit harder'], ['cw_bell', 'Cowbell', 'All of you run faster'], ['cw_cracker', 'Crackers', 'Half your health back'], ['cw_fondue', 'Fondue', 'The others get stuck']].map(([k, a, b]) => h('div', {}, pic(k, 1.4), h('b', {}, a), h('small', {}, b)))), h('p', { class: 'mut' }, r[0] + r[1] ? `You have won ${r[0]} and lost ${r[1]}.` : 'You have not been to one yet.'), h('div', { class: 'row' }, btn('Sign up', () => { this.close('war', true); this.send({ t: 'cw', a: 'join' }); }, 'pri')))];
    },
    w_warend() {
      const W = this.g.war, m = W && W.res; if (!m) return []; const table = (l, i) => h('div', { class: `wteam ${i ? 'lo' : 'up'} ${m.won === i ? 'won' : ''}` }, h('h4', {}, SIDES[i].n, m.won === i && h('span', {}, 'Won')), h('table', {}, h('thead', {}, h('tr', {}, ['', 'Felled', 'Fell', 'Push'].map((q) => h('th', {}, q)))), h('tbody', {}, l.slice().sort((a, b) => b.push * 0.4 + b.k * 3 + b.dmg * 2 - a.push * 0.4 - a.k * 3 - a.dmg * 2).map((q) => h('tr', { class: q.i === this.g.id ? 'me' : '' }, h('td', {}, q.i === m.best ? '★ ' : '', q.n, h('small', {}, LINES[q.l].forms[0])), h('td', {}, q.k), h('td', {}, q.d), h('td', {}, `${Math.round(q.push)} s`))))));
      const best = [...m.b[0], ...m.b[1]].find((q) => q.i === m.best), lead = Math.round(Math.abs(m.x) / WAR.goal * 100);
      return [h('div', { class: 'warend' }, h('p', {}, m.why === 'home' ? `${SIDES[m.won].n} rolled it all the way home.` : m.x ? `Time. ${SIDES[m.won].n} had pushed it ${lead} percent of the way.` : 'Time. The cheese has not moved. Old Magda tossed a coin, and is not showing it to anybody.', best ? ` ${best.i === this.g.id ? 'You were' : `${best.n} was`} the best on the field.` : ''), h('div', { class: 'wteams' }, table(m.b[0], 0), table(m.b[1], 1)),
        m.ok ? h('p', { class: 'wgain' }, `${m.rind} cheese rinds and ${m.cr} credits. You have won ${m.rec[0]} and lost ${m.rec[1]}.`) : h('p', { class: 'mut' }, 'One has to take part to be paid. Stand by the cheese, or knock somebody over.'), h('div', { class: 'row' }, btn('Once more', () => this.send({ t: 'cw', a: 'join' }), 'pri'), btn('Leave the field', () => this.send({ t: 'cw', a: 'leave' }), 'ghost')))];
    },
  };
};
