// The hunting book: the Forty, one page each. Who it is, where to hear about it, how it ended, how fast, and whether it has been beaten in a bad mood as well.
import { MAPS } from '../shared/maps.js';
import { MOBS } from '../shared/monsters.js';
import { TALES, HUNT_IDS } from '../shared/tales/index.js';
import { TWISTS, dayHunt, huntDay } from '../shared/tales/huntkit.js';
import { placeOf } from './casebook.js';
import { monsterSheet } from './assets.js';

const LATE = 'hu_bill', L = HUNT_IDS.slice().sort((a, b) => TALES[a].lv - TALES[b].lv), clock = (s) => (s < 60 ? `${s} s` : `${Math.floor(s / 60)} min ${s % 60} s`);
export const huntUi = ({ h, btn, figure }) => ({
  huntRow() { const x = (this.g.ext && this.g.ext.tale) || {}, n = L.filter((k) => x[k]).length; return h('div', { class: 'casetag' }, h('button', { type: 'button', onclick: () => this.open('hunts', 'The hunting book') }, h('b', {}, 'The hunting book'), h('span', {}, n ? `${n} of the Forty beaten` : 'Forty monsters, and only one of each'))); },
  w_hunts() {
    const g = this.g, e = g.ext || {}, x = e.tale || {}, B = e.hu || {}, lv = g.me.level, n = L.filter((k) => x[k]).length, cross = L.filter((k) => B[k] && B[k][1]).length, all = L.reduce((q, k) => q + Object.keys(x[k] || {}).length, 0);
    const F = this.huntF || 'all', keep = { all: () => true, now: (k) => !x[k] && TALES[k].lv <= lv, done: (k) => !!x[k] }[F], play = (k, m) => () => { this.close('hunts', true); this.send({ t: 'scene', a: 'start', id: k, n: m }); };
    const card = (k) => {
      const T = TALES[k], M = MOBS[T.hunt], done = x[k], b = B[k], to = placeOf(T.npc), low = lv < T.lv, on = g.me.quests[`t_${k}`];
      return h('article', { class: `prey${done ? ' had' : ''}` }, h('div', { class: 'preypic', 'aria-hidden': 'true' }, figure(() => monsterSheet(T.hunt), 'idle1', 84, M.size === 'L' ? 0.62 : 0.85, 0.92)),
        h('div', { class: 'preytx' }, h('div', { class: 'preyhd' }, h('b', {}, done ? M.name : low ? '?' : T.name), h('span', {}, `Level ${T.lv}`)),
          done ? [h('p', {}, T.name), h('ul', {}, T.ends.map((E) => h('li', { class: done[E[0]] ? 'ok' : '' }, done[E[0]] ? E[1] : 'Another ending')), h('li', { class: b && b[1] ? 'ok' : '' }, 'Beaten in a bad mood')), b && h('small', {}, `Best time ${clock(b[0])}`)]
            : h('p', {}, `${this.npcName(T.npc)}${to ? `, ${MAPS[to].name}` : ''}${on ? '. You have promised' : ''}`),
          done ? h('div', { class: 'row' }, btn('Meet it again', play(k, 0), 'sm'), btn('In a bad mood', play(k, 1), 'sm')) : !low && h('div', { class: 'row' }, btn('Show me the way', () => { this.close('hunts', true); this.showWay(`t_${k}`); }, 'sm'))));
    };
    const S = [...L, ...(n === 40 ? [LATE] : [])].filter(keep), D = dayHunt(x), got = e.hud === huntDay();
    return [h('p', { class: 'mut' }, `${n} of 40 beaten, ${all} of 80 endings, ${cross} of 40 in a bad mood. In a bad mood everything is quicker and hurts more, and the first time there is something extra in it for you.`),
      D && h('div', { class: 'preyday' }, h('div', { class: 'preypic', 'aria-hidden': 'true' }, figure(() => monsterSheet(TALES[D.id].hunt), 'idle1', 72, D.twist === 'tiny' ? 0.45 : 0.75, 0.92)), h('div', { class: 'preytx' }, h('b', {}, `The hunt of the day: ${MOBS[TALES[D.id].hunt].name}`), h('p', {}, `${TWISTS[D.twist][0]}. ${TWISTS[D.twist][1]}`), h('div', { class: 'row' }, btn(got ? 'Once more, for fun' : 'Go', play(D.id, 2), got ? 'sm' : 'sm pri')))),
      h('div', { class: 'tabs' }, [['all', 'All'], ['now', 'Ready for you'], ['done', 'Beaten']].map(([k, m]) => h('button', { type: 'button', class: F === k ? 'on' : '', onclick: () => { this.huntF = k; this.refresh('hunts'); } }, m))),
      h('div', { class: 'scroll talebox' }, S.length ? h('div', { class: 'preys' }, S.map(card)) : h('p', { class: 'mut' }, F === 'done' ? 'None yet. The first ones wait at level 5.' : 'You have beaten every one that is of your size. More of them are waiting further on.'))];
  },
});
