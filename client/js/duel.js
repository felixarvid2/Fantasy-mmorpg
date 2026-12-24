// Duels on the screen: the count, the ring, and how it went.
import { sfx } from './audio.js';
export const duelGame = {
  on_dinv(m) { this.ui.ask(`${m.n}, level ${m.lv}, asks for a duel. Nobody dies, and nothing is lost.`, 'Fight', () => this.send({ t: 'duel', a: 'accept' })); },
  on_duel(m) {
    const U = this.ui, mine = this.duel && [this.duel.a, this.duel.b].includes(this.id);
    if (m.s === 'count') { this.duel = { ...m, on: false }; this.rings = this.rings || new Map(); this.rings.set('duel', { id: 'duel', x: m.x, y: m.y, r: m.r, c: 'gold', at: this.r.t }); if (m.a === this.id || m.b === this.id) { U.closeAll(); this.target = m.a === this.id ? m.b : m.a; U.target(); U.banner(`${m.an} and ${m.bn}`, m.even ? 'You are far apart in level, so the fight is evened out' : 'First to fall loses. Stay in the ring'); for (let i = 3; i > 0; i--) setTimeout(() => { if (this.duel && !this.duel.on) { U.toast(`${i}…`); sfx('click'); } }, (m.n - i) * 1000); } U.duelBar(); return; }
    if (m.s === 'go') { if (this.duel) this.duel.on = true; if (mine) { U.banner('Fight!', ''); sfx('good'); } U.duelBar(); return; }
    if (m.s === 'end') {
      this.duel = null; this.rings?.delete('duel'); U.duelBar(); const how = { left: 'by leaving the ring', yield: 'by saying so', blow: '' }[m.why] || '';
      if (m.me > 0) { U.banner('You win', `${m.rec[0]} won, ${m.rec[1]} lost`); sfx('good'); this.r.fx.burst(this.my.x, this.my.y, 26, 'gold', 60, 4, { vz: 60 }); } else if (m.me < 0) { U.banner(`${m.w} wins`, `${m.rec[0]} won, ${m.rec[1]} lost`); sfx('bad'); } else if (!m.w) U.toast('Time. Nobody wins, and nobody minds.'); else U.toast(`${m.w} beat ${m.l} in a duel${how ? `, ${how}` : ''}.`);
    }
  },
};
export const duelUi = ({ h, put, btn }) => ({
  duelBar() { const D = this.g.duel, on = D && [D.a, D.b].includes(this.g.id); if (!this.duBox) { this.duBox = h('div', { class: 'dubox' }); this.hud.append(this.duBox); } this.duBox.hidden = !on; this.hud.classList.toggle('dueling', !!on); if (on) put(this.duBox, h('b', {}, 'Duel'), h('span', {}, D.on ? 'Stay in the ring' : 'Get ready'), btn('Give in', () => this.send({ t: 'duel', a: 'yield' }), 'sm')); },
});
