// The races at Cloudline Downs: the card, the strip that shows who is where, and the button that you hit when shouting is not enough.
import { monsterSheet } from './assets.js';
import { MOBS } from '../shared/monsters.js';
import { STYLE, STAKES } from '../shared/derby.js';
import { sfx } from './audio.js';

export const LANES = ['#ff7a9c', '#ffb04a', '#8fe05c', '#5fe0f0', '#b48cff', '#f4efe2'];
const NTH = ['1st', '2nd', '3rd', '4th', '5th', '6th'];
export const derbyGame = {
  on_derby(m) {
    const was = this.derby, U = this.ui; m.at = performance.now(); this.derby = m.ph === 'idle' ? null : m; if (!this.derby) { this.camAt = null; U.derbyStrip(); U.close('derby'); return; } if (!was || was.n !== m.n) { this.pick6 = -1; this.drun = null; } if (m.bet) this.pick6 = m.bet.i;
    if (m.ph === 'race' && (!was || was.ph !== 'race')) { U.close('derby'); this.drun = { o: m.card.map((_, i) => i), q: m.card.map(() => 0) }; if (this.r.folk) this.r.folk.crowd(12); } if (m.ph === 'done') { if (this.r.folk) this.r.folk.crowd(4); if (m.bet || (was && was.bet)) setTimeout(() => sfx(was && was.bet && m.res && was.bet.i === m.res[0] ? 'evolve' : 'bad'), 700); } U.derbyStrip(); U.refresh('derby');
  },
  on_drun(m) { this.drun = m; this.ui.derbyMove(); },
  cheer6() { if (!this.derby || this.derby.ph !== 'race') return; const o = this.derby.card.findIndex((r) => r.own && this.my && r.own === this.my.n), i = this.pick6 >= 0 ? this.pick6 : o >= 0 ? o : this.drun ? this.drun.o[0] : 0; this.send({ t: 'derby', a: 'cheer', i }); if (this.my) { this.my.tk = 0; } const b = this.ui.cheerBtn; if (b) { b.classList.remove('hit'); void b.offsetWidth; b.classList.add('hit'); } if (!this.chAt || performance.now() - this.chAt > 420) { this.chAt = performance.now(); sfx('step'); } },
};
export const derbyUi = ({ h, put, btn, figure }) => {
  const face = (r, px = 44) => figure(() => monsterSheet(r.m), 'idle1', px, MOBS[r.m].size === 'L' ? 0.6 : MOBS[r.m].size === 'S' ? 1 : 0.8, 0.86);
  return {
    derbyStrip() { this.derbyBox(); const b = this.dStrip, on = b && !b.hidden, r = this.sRadio; if (r) r.style.marginTop = on ? `${b.offsetTop + b.offsetHeight + 8 - (r.offsetTop - (parseFloat(r.style.marginTop) || 0))}px` : ''; },
    derbyBox() {
      const g = this.g, D = g.derby; if (!this.dStrip) { this.dStrip = h('section', { class: 'dstrip', 'aria-label': 'Races' }); this.hud.append(this.dStrip); } const B = this.dStrip; B.hidden = !D; if (!D) return; this.dMarks = null; this.cheerBtn = null;
      const mine = g.pick6 >= 0 ? D.card[g.pick6] : null; if (D.ph === 'card') { put(B, h('b', {}, `Race ${D.n}`), this.dTime = h('span', { class: 'tm' }, ''), h('span', { class: 'mut' }, D.bet ? `${D.bet.n.toLocaleString('en')} on ${D.card[D.bet.i].n}` : 'No bet yet'), btn('Race card', () => this.open('derby', 'Cloudline Downs'), 'pri')); this.derbyTick(); return; }
      this.dTime = null; const track = h('div', { class: 'dtrack' }, this.dMarks = D.card.map((r, i) => h('div', { class: `dm ${g.pick6 === i ? 'me' : ''}`, style: `--c:${LANES[i]}`, title: r.n }, face(r, 30))), h('i', { class: 'post' })); this.dLead = h('span', { class: 'dlead' }, '');
      if (D.ph === 'race') put(B, track, h('div', { class: 'row' }, this.dLead, h('button', { type: 'button', class: 'btn', onclick: () => { g.eye6 = g.eye6 === false; g.send({ t: 'derby', a: 'eye', on: g.eye6 ? 1 : 0 }); } }, 'Camera'), this.cheerBtn = h('button', { type: 'button', class: 'btn pri cheer', onpointerdown: (e) => { e.preventDefault(); g.cheer6(); } }, mine ? `Cheer for ${mine.n}` : 'Cheer!', g.touch ? null : h('kbd', {}, 'Space'))));
      else put(B, h('div', { class: 'dres' }, D.res.slice(0, 3).map((i, k) => h('div', { class: `dr${k}`, style: `--c:${LANES[i]}` }, face(D.card[i], 48), h('b', {}, `${NTH[k]} ${D.card[i].n}`), k ? null : h('small', {}, `${D.card[i].o} to 1`)))), btn('Race card', () => this.open('derby', 'Cloudline Downs'))); this.derbyMove();
    },
    derbyMove() { const R = this.g.drun, D = this.g.derby; if (!R || !D || !this.dMarks) return; R.o.forEach((i, k) => { this.dMarks[i].style.left = `${R.q[k] * 0.93}%`; this.dMarks[i].style.zIndex = 10 - k; }); if (this.dLead) this.dLead.textContent = `${D.card[R.o[0]].n} leads`; },
    derbyTick() { const D = this.g.derby; if (!D || !this.dTime || D.ph !== 'card') return; const s = Math.max(0, Math.ceil((D.ms - (performance.now() - D.at)) / 1000)), t = s ? `Bets close in 0:${String(s).padStart(2, '0')}` : 'They are at the gate'; if (this.dTime.textContent !== t) { this.dTime.textContent = t; if (this.dClock) this.dClock.textContent = t; if (s && s < 4) sfx('tick'); } },
    derbyAt(n, o) { if (n.role === 'derby') o('Race card', 'Six runners, one winner, no refunds', () => { this.close('npc', true); this.open('derby', 'Cloudline Downs'); }); if (n.role === 'groom') { const x = this.g.ext, pet = x && x.pets[x.pet]; o(this.g.derby && this.g.derby.ent ? 'Take my companion out again' : 'Enter my companion', pet ? `${pet.n} runs in the next race. The first three win a purse` : 'Bring a companion with you first', () => { this.close('npc', true); this.send({ t: 'derby', a: 'enter' }); }); } },
    w_derby() {
      const g = this.g, D = g.derby; if (!D) return [h('p', { class: 'mut' }, 'The races are run at Cloudline Downs, over the bridge from Skyharbor Vael.')]; const open = D.ph === 'card', sel = g.pick6, M = D.me || {}, stake = Math.min(g.dStake || 250, D.top), have = g.me ? g.me.cr : 0;
      const row = (r, i) => h('button', { type: 'button', class: `drow ${sel === i ? 'on' : ''}`, style: `--c:${LANES[i]}`, disabled: !open, onclick: () => { sfx('click'); g.pick6 = i; this.refresh('derby'); this.derbyStrip(); } }, h('i', { class: 'no' }, String(i + 1)), face(r, 52), h('span', { class: 'who' }, h('b', {}, r.n), h('small', {}, `${STYLE[r.st][0]}. ${STYLE[r.st][1]}`), h('small', {}, r.own ? `${r.own}'s companion` : `${MOBS[r.m].name}. ${r.r ? `Won ${r.w} of ${r.r}. Last out: ${r.f.map((p) => NTH[p - 1]).join(', ')}` : 'First time out'}`)), h('span', { class: 'od' }, String(r.o), h('small', {}, 'to 1')));
      return [h('div', { class: 'dhead' }, h('b', {}, `Race ${D.n}`), this.dClock = h('span', { class: 'tm' }, open ? '' : D.ph === 'race' ? 'They are running' : 'The next card is on its way')), h('div', { class: 'drows' }, D.card.map(row)),
        open && h('div', { class: 'dbet' }, h('span', {}, 'Stake'), [...new Set([...STAKES.filter((n) => n < D.top), D.top])].map((n) => h('button', { type: 'button', class: `btn ${stake === n ? 'on' : ''}`, onclick: () => { g.dStake = n; this.refresh('derby'); } }, n.toLocaleString('en'))), h('button', { type: 'button', class: 'btn pri', disabled: sel < 0 || have + (D.bet ? D.bet.n : 0) < stake, onclick: () => g.send({ t: 'derby', a: 'bet', i: sel, n: stake }) }, sel < 0 ? 'Choose a runner' : `Bet ${stake.toLocaleString('en')} to win ${Math.round(stake * D.card[sel].o).toLocaleString('en')}`), D.bet && btn('Take it back', () => g.send({ t: 'derby', a: 'bet', i: 0, n: 0 }), 'ghost')),
        h('p', { class: 'mut' }, D.bet ? `You have ${D.bet.n.toLocaleString('en')} on ${D.card[D.bet.i].n}. Cheer during the race: your own pet knows your voice, and the others like the noise.` : 'One bet a race, on the winner. Cheer during the race: your own pet knows your voice, and the others like the noise.', M.bets ? ` So far: ${M.wins} of ${M.bets} bets won, ${M.net >= 0 ? 'up' : 'down'} ${Math.abs(M.net).toLocaleString('en')}.${M.pet ? ` Your companions have won ${M.pet}.` : ''}` : '')].filter(Boolean);
    },
  };
};
