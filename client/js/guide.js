// Showing the way: an arrow that knows which gate leads where, and a short list of first steps for people who have just arrived.
import { MAPS } from '../shared/maps.js';
import { route, whereTo, npcAt } from '../shared/way.js';
import { formName } from '../shared/classes.js';
import { sfx } from './audio.js';
import { suits } from './forms.js';


export const guideGame = {
  setWay(w) { this.way = w; this.wayLast = ''; if (this.ui) { this.ui.quests(); } },
  wayPoint() { // the spot on this map to walk to next
    const w = this.way || this.stepWay; if (!w || !this.my || !this.r.m || this.r.m.stage) return null; const here = this.mapId;
    if (w.to === here) { if (w.x == null) { if (w === this.way) { this.ui.toast(`This is the place: ${MAPS[here].name}.`, 'good'); this.setWay(null); } return null; } if (w === this.way && Math.hypot(w.x - this.my.x, w.y - this.my.y) < 2.2) { this.setWay(null); return null; } return { x: w.x, y: w.y, dim: 1, n: w.n }; }
    const r = route(here, w.to); if (!r || !r.length) return null; return { x: r[0].x + 0.5, y: r[0].y + 0.5, dim: 1, n: `To ${MAPS[r[0].to].name}` };
  },
};

export const guideUi = ({ h, btn, store }) => ({
  showWay(id) {
    const g = this.g, w = whereTo(id, this.qstate(id), g.me.quests[id], g.mapId); if (g.way && g.way.q === id) { g.setWay(null); sfx('click'); return; }
    if (!w) { this.toast('Nobody can say for certain where that is.', 'info'); return; } if (!route(g.mapId, w.to)) { this.toast(`No road leads to ${MAPS[w.to].name} from here.`, 'info'); return; }
    if (w.to === g.mapId && w.x == null) { this.toast(`${w.n}: right here, in ${MAPS[g.mapId].name}.`, 'good'); return; } g.setWay({ ...w, q: id, st: this.qstate(id) }); sfx('good'); this.toast(w.to === g.mapId ? `Follow the arrow to ${w.n}.` : `Follow the arrow. ${w.n} is in ${MAPS[w.to].name}.`, 'good');
  },
  showNpc(id) { const g = this.g, w = npcAt(id, g.mapId); if (!w) return this.toast('Nobody can say for certain where that is.', 'info'); g.setWay(w); sfx('good'); this.toast(w.to === g.mapId ? `Follow the arrow to ${w.n}.` : `Follow the arrow. ${w.n} is in ${MAPS[w.to].name}.`, 'good'); },
  showPlace(k) { const g = this.g; if (!route(g.mapId, k)) { this.toast(`No road leads to ${MAPS[k].name} from here.`, 'info'); return; } g.setWay({ to: k, n: MAPS[k].name }); sfx('good'); this.toast(`Follow the arrow to ${MAPS[k].name}.`, 'good'); this.close('world', true); },
  wayBtn(id) { const on = this.g.way && this.g.way.q === id; return btn(on ? 'Stop showing' : 'Show me the way', () => { this.showWay(id); this.refresh('quests'); }, `sm${on ? ' pri' : ''}`); },
  // The first steps. Nothing is stored except that somebody closed the card: where you are is read from the hero.
  step() {
    const g = this.g, m = g.me, touch = matchMedia('(pointer: coarse)').matches; if (!m || !g.ext || (g.ext.re || 0) > 0 || g.stage) return null; if (this.stepOff == null || this.stepFor !== m.name) { this.stepFor = m.name; this.stepOff = !!store.get(`hs.steps.${m.name}`) || m.level > 7; } if (this.stepOff || m.level > 7) return null;
    const q = (id) => this.qstate(id), done = m.done.includes('s1'), cap = () => npcAt('captain', g.mapId), wild = MAPS[g.mapId].mobs;
    if (!done && q('s1') === 'avail') return { n: 1, t: 'Talk to Captain Rook', s: touch ? 'Tap the ground to walk. Follow the arrow, then tap the captain.' : 'Click the ground to walk, or use W A S D. Follow the arrow, then click the captain.', w: cap() };
    if (!done && q('s1') === 'active') return { n: 2, t: 'Stand the first watch', s: g.mapId === 'haven' ? 'Go through the town gate. The arrow knows where it is.' : 'Walk into the light.', w: whereTo('s1', 'active', m.quests.s1, g.mapId) };
    if (!done) return { n: 3, t: 'Tell the captain about it', s: 'He is back in Haven. He pays.', w: cap() };
    if (m.skp > 0 && !Object.keys(m.skills).length) return { n: 4, t: 'Learn your first skill', s: 'Open Skills and choose one. It jumps onto your bar by itself.', o: 'skills' };
    if (m.pts >= 6) return { n: 5, t: 'Grow a little', s: m.line === 'novice' ? 'Open Hero and spend your points. Nothing is wasted: they all come back when you choose a class.' : `Open Hero and spend your points. ${suits(m.line, m.br)} suit a ${formName(m.line, m.tr)}.`, o: 'char' };
    if (m.level < 4) return { n: 6, t: 'Reach level 4', s: wild ? (touch ? 'Tap a monster to fight it. Tap the chair to sit and recover, and the arrow to jump aside.' : 'Click a monster to fight it. Press V to sit and recover, Z to pick things up, Shift to jump aside.') : 'The meadow is full of slimes. They started it.', w: wild ? null : { to: 'meadow', n: MAPS.meadow.name } };
    return { n: 7, t: 'You know enough', s: 'Yellow marks are people with stories. Four of them are in the Weather Orchard, north of the meadow, and it is made for beginners. In Quests, “Show me the way” points to any of them. At level 8 you may knock at the Hall of Eleven Doors, through the gate in Haven. Behind each door there is a guild, and each guild has got a trial.', last: 1 };
  },
  stepRow() {
    const W = this.g.way; if (W && W.q) { const st = this.qstate(W.q), w = st && whereTo(W.q, st, this.g.me.quests[W.q], this.g.mapId); if (!w) this.g.way = null; else if (st !== W.st) this.g.way = { ...w, q: W.q, st }; } // the quest moved on: so does the arrow
    const s = this.step(), g = this.g; g.stepWay = s && s.w ? s.w : null; if (!s) return null; if (this.stepN != null && s.n > this.stepN) sfx('good'); this.stepN = s.n;
    return h('div', { class: 'steps' }, h('b', {}, s.t), h('span', {}, s.s), h('div', { class: 'row' }, s.o && btn('Open', () => this.open(s.o, s.o === 'char' ? 'Hero' : 'Skills'), 'sm pri'), btn(s.last ? 'Good' : 'Skip', () => { this.stepOff = true; store.set(`hs.steps.${g.me.name}`, 1); g.stepWay = null; this.quests(); }, 'sm ghost'), h('small', {}, `${s.n} of 7`)));
  },
});
