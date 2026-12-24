// Reactions, as you see them: a small light over whatever carries a trace, the bang, the keys that would set it off, and the notebook.
import { REACT, REACT_IDS, reacts } from '../shared/react.js';
import { EL_COLOR } from '../shared/formulas.js';
import { SKILLS } from '../shared/skills.js';
import { sfx } from './audio.js';

const COL = { ...EL_COLOR, ice: '#bfefff', steel: '#d6deee', bleeding: '#ff5a6e', poison: '#8fe05a' }, FX = { ice: 'frost', steel: 'neutral', bleeding: 'blood', poison: 'terra' }, fxOf = (el) => FX[el] || el;
const LOUD = { steam: 'steam', overload: 'boom', glass: 'frost', sunspot: 'fire', blackflame: 'fire', barewire: 'zap', permafrost: 'frost', prism: 'chime', deepcold: 'gust', grounded: 'volt', daybreak: 'volt', blackout: 'void', bloom: 'heal', rot: 'bubble', eclipse: 'blackhole', shatter: 'crit', fester: 'splash' };
export const reactGame = {
  on_tr(m) { const e = this.ents.get(m.i); if (e) e.tr = { el: m.el, t: this.r.t, until: this.r.t + m.ms / 1000 }; },
  on_re(m) {
    const Q = REACT[m.k], e = this.ents.get(m.i), F = this.r.fx, at = { x: m.x, y: m.y }, a = fxOf(Q.a), b = fxOf(Q.b), own = m.o === this.id || m.m === this.id; if (e) e.tr = null; if (!this.near(at)) return;
    F.ring(m.x, m.y, m.r || 1.1, a, 0.35); F.ring(m.x, m.y, (m.r || 1.1) * 1.15, b, 0.5, { delay: 0.07 }); F.burst(m.x, m.y, 20, a, 14, 3); F.burst(m.x, m.y, 26, b, 14, 3); F.anim('impact', m.x, m.y, b, 0.35, { z: 24, s: 1.5 });
    if (m.k === 'steam') F.puff(m.x, m.y, 9, 1.4, 'dust'); if (m.k === 'overload') F.boom(m.x, m.y, 2.2, 'fire'); if (m.k === 'sunspot') F.beam(m.x, m.y, 'light', { w: 26, life: 0.6 }); if (m.k === 'permafrost' || m.k === 'shatter' || m.k === 'glass') for (let i = 0; i < 6; i++) F.spike(m.x + Math.cos(i * 1.05) * 0.6, m.y + Math.sin(i * 1.05) * 0.6, m.k === 'glass' ? 'fire' : 'frost');
    if (m.k === 'grounded' || m.k === 'barewire') F.bolt(m.x, m.y); if (m.k === 'eclipse' || m.k === 'deepcold') F.anim('vortex', m.x, m.y, 'void', 0.7, { floor: true, r: m.r || 1.6, loop: 0.6 }); if (m.k === 'eclipse') F.beam(m.x, m.y, 'light', { w: 34, life: 0.7 }); if (m.k === 'bloom') F.rise(m.x, m.y, 1.4, 'heal', 26);
    for (const [x, y] of m.to || []) F.shot(at, { x, y }, b, { s: 5, trail: a, speed: 26 }); if (own) { F.jolt(m.k === 'eclipse' || m.k === 'overload' ? 4 : 2); this.r.word(at, `${Q.name}!`, COL[Q.a], COL[Q.b]); } else this.r.num(e || at, Q.name, COL[Q.b]); sfx(LOUD[m.k], own ? 0.05 : 0.2);
  },
  on_rx(m) { const Q = REACT[m.k]; this.ui.toast(`New in the notebook: ${Q.name}. ${Q.say} ${m.n} of ${REACT_IDS.length}.`, 'good'); sfx('find'); },
  // would this skill set something off on what you are aiming at?
  wouldReact(k) { const S = SKILLS[k], e = S && S.mult && S.type !== 'passive' && this.ents.get(this.target); if (!e || e.k !== 'm') return ''; if (!S.el || S.el === 'neutral') return S.dmg === 'phys' && (e.st || []).includes('freeze') ? 'shatter' : ''; return e.tr && e.tr.until > this.r.t && e.tr.el !== S.el ? reacts(e.tr.el, S.el) : ''; },
};
export const drawTrace = (r, e, x, y, w) => { const T = e.tr; if (!T) return; const left = T.until - r.t; if (left <= 0) { e.tr = null; return; } if (left < 1.2 && (r.t * 8 | 0) % 2) return; const o = r.o, d = r.dpr, X = (x - w / 2 - 9) * d, Y = (y + 2) * d, q = (5 + Math.max(0, 0.25 - (r.t - T.t)) * 16) * d; o.save(); o.translate(X, Y); o.rotate(Math.PI / 4); o.fillStyle = 'rgba(22,16,48,.95)'; o.fillRect(-q / 2 - 1.5 * d, -q / 2 - 1.5 * d, q + 3 * d, q + 3 * d); o.fillStyle = COL[T.el]; o.fillRect(-q / 2, -q / 2, q, q); o.restore(); };
export const reactUi = ({ h, btn }) => ({
  reactBtn() { const g = this.g, n = Object.keys((g.ext && g.ext.rx) || {}).length; return btn(`Reactions ${n}/${REACT_IDS.length}`, () => this.open('react', 'Reactions'), 'sm'); },
  w_react() {
    const X = (this.g.ext && this.g.ext.rx) || {}, dot = (el) => h('span', { class: 'rel', style: `--c:${COL[el]}` }, el[0].toUpperCase() + el.slice(1));
    return [h('p', {}, 'An element leaves its trace on a monster for five seconds: a small light beside its health. Put a different one on top, and something happens. It does not matter whose it is. Fellows count, and so do friends, and what two people do together is a quarter stronger. A key with a bright edge would set something off right now.'),
      h('div', { class: 'scroll reacts' }, REACT_IDS.map((k) => { const Q = REACT[k], n = X[k] || 0; return h('div', { class: n ? '' : 'unmet' }, h('div', {}, dot(Q.a), ' + ', dot(Q.b)), h('b', {}, n ? Q.name : '???'), h('small', {}, n ? Q.say : 'You have not tried this yet.'), n > 0 && h('i', {}, `${n.toLocaleString('en')}×`)); }))];
  },
});
