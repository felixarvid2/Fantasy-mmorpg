// The booking window for the Nine Forty: how late should it be tonight?
import { LATE_MAX } from '../shared/tales/express.js';
import { npcSheet } from './assets.js';
import { sfx } from './audio.js';
const SAY = ['On time. The gentlest it gets.', 'Ten minutes. The luggage is restless.', 'Twenty. The tea has gone cold, and it is angry about it.', 'Half an hour. The dining car has formed a committee.', 'Forty. People have started to sigh.', 'Fifty. The sighing has a rhythm now.', 'An hour. There is a strongly worded letter.', 'Seventy. The letter has teeth.', 'Eighty. I would wear a hat.', 'Ninety minutes late. Nobody has ever... well. You go on, dear.'];
export const expressUi = ({ h, btn, figure }) => ({
  expressAt(n, o) { if (n.role !== 'train') return; const x = this.g.ext && this.g.ext.ex, lv = this.g.me.level; o('Board the Nine Forty', lv < 30 ? 'From level 30' : x && x.n ? `Arrived ${x.n} time${x.n > 1 ? 's' : ''}` : 'Five carriages and an engine. Bring friends', () => { if (lv < 30) return this.toast('The guard looks you up and down. "Level 30, dear. The luggage bites."', 'warn'); this.close('npc', true); this.send({ t: 'board' }); this.exLate = Math.min(LATE_MAX, x ? x.best : 0); this.open('express', 'The Nine Forty'); }); },
  w_express() {
    const x = (this.g.ext && this.g.ext.ex) || { n: 0, best: 0 }, max = Math.min(LATE_MAX, x.best), l = Math.min(this.exLate || 0, max), b = this.g.board; return [
      h('div', { class: 'talk' }, figure(() => npcSheet('railguard'), 'idle1', 110, 1.6, 0.95), h('p', {}, SAY[l])),
      h('div', { class: 'late' }, Array.from({ length: LATE_MAX + 1 }, (_, i) => h('button', { type: 'button', class: `${i === l ? 'on' : ''}`, disabled: i > max, 'aria-label': i ? `${i * 10} minutes late` : 'On time', onclick: () => { sfx('click'); this.exLate = i; this.refresh('express'); } }, i ? `+${i * 10}` : '9:40'))),
      h('p', { class: 'mut' }, l ? `Everything on board has ${l * 14}% more health and hits ${l * 7}% harder. Wages are ${Math.round((1.6 + l * 0.35) / 1.6 * 100 - 100)}% higher, and there may be Star Alloy.` : 'Five carriages out of eight, in a new order every time, and then the engine. After each carriage, you choose one of three tickets. There are twelve.'),
      h('p', { class: 'mut' }, this.g.party ? 'Party members standing close by come along.' : 'You can go alone. Party members standing close by would come along.'),
      h('div', { class: 'row' }, btn('All aboard', () => { this.closeAll(); this.send({ t: 'scene', a: 'start', id: 'express', n: l }); }, 'pri')), h('h4', {}, 'Latest arrivals'), this.ranks(b && b.b.express, (q) => (q.v ? `${q.v * 10} min late` : 'On time'))];
  },
});
