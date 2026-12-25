// The Sunday House on the screen: who one is at the moment, the buttons for changing over and for throwing, the small one in the air, and the drawer full of rooms.
import { DRAWER, roomOf } from '../shared/vault/book.js';
import { buildMap } from '../shared/maps.js';
import { setOut } from '../shared/vault/envelope.js';
import { sfx } from './audio.js';
import { keyName } from './keys.js';
export const duoGame = {
  on_duo(m) {
    if (m.a === 'off') { this.duo = null; this.ui.duoHud(); return; } /* the picture for the card is taken now: the size stays as it is until one has left */ if (m.a === 'hud') { this.duo = { ...(this.duo || {}), ...m }; this.duoFit(m.wide); this.ui.duoHud(); return; }
    if (m.a === 'way') { const r = this.r, base = r.m && r.m.stage && r.m.stage.own ? setOut(r.m.stage.own) : buildMap(this.mapId); if (!r.m || r.m.n !== base.n) return; if (!r.m.own) r.m = { ...r.m, block: new Uint8Array(base.block), own: 1 }; for (let i = 0; i < m.no.length; i++) r.m.block[(m.y + ((i / m.w) | 0)) * base.n + m.x + (i % m.w)] = m.no[i] === '#' ? 1 : 0; }
  },
  duoFit(wide = 0) { const r = this.r, was = r.fitAdj || 0; let adj = 0; if (wide) { const z = r.z - was; const least = Math.max(1, Math.ceil((window.devicePixelRatio || 1) * 0.47)); while (z + adj > least && (r.W * r.z) / (z + adj) < (wide - 2) * 32) adj--; } if (adj !== was) { r.fitAdj = adj; r.resize(); } }, // on a telephone one steps back, so that the whole room is there
  duoAct(a) { if (!this.duo || !this.duo.on || (this.stage && this.stage.cut)) return; this.send({ t: 'duo', a }); if (a === 'help' || a === 'again') sfx('click'); },
  duoKey(c, e) { if (c === 'Space') { e.preventDefault(); if (!e.repeat) this.duoAct('swap'); return true; } if (c === 'KeyE') { if (!e.repeat) this.duoAct('toss'); return true; } return false; },
  duoTap(e) { if (!e || !e.act || e.i === this.id || !this.duo.up) return false; this.duoAct('toss'); return true; }, // the small one is standing next to you, and there is somewhere to throw them
  hopTick(e, t) { const H = e.hop, f = Math.min(1, (t - H.t0) / H.s); e.x = H.x0 + (H.x - H.x0) * f; e.y = H.y0 + (H.y - H.y0) * f; e.perch = (H.b || 0) + Math.sin(f * Math.PI) * H.h; if (f >= 1) { e.hop = null; e.perch = H.b || 0; } },
};
export const duoUi = ({ h, put, btn }) => ({
  duoHud() {
    const v = this.g.duo; if (!this.sunBox) {
      this.sunWho = h('div', { class: 'sunwho' }); this.sunRow = h('div', { class: 'vtrow' }, btn('A hint', () => this.g.duoAct('help'), 'sm'), btn('Start the room over', () => this.g.duoAct('again'), 'sm')); this.sunBox = h('div', { class: 'sunbox' }, this.sunWho, this.sunRow); this.hud.querySelector('.mapbox').append(this.sunBox);
      this.sunKeys = h('div', { class: 'sunkeys', role: 'group', 'aria-label': 'What the two of you can do' }); this.hud.append(this.sunKeys);
    }
    document.body.classList.toggle('induo', !!v); this.sunKeys.hidden = !v; if (!v) return;
    put(this.sunWho, h('b', {}, v.n), v.mate ? h('span', {}, `You are the ${v.small ? 'small' : 'big'} one`) : h('span', {}, `${v.turns} ${v.turns === 1 ? 'turn' : 'turns'}${v.par ? `, theirs: ${v.par}` : ''}`)); this.sunRow.hidden = !v.on;
    const B = (a, t, k, on, cls = '') => h('button', { type: 'button', class: `${on ? 'on ' : ''}${cls}`, onclick: () => this.g.duoAct(a) }, h('i', { class: `du_${a}${v.small ? ' s' : ''}` }), h('b', {}, t), h('kbd', {}, keyName(k)));
    put(this.sunKeys, B('swap', v.mate ? (v.ask ? 'Yes, change' : 'Change places?') : v.small ? 'Be the big one' : 'Be the small one', 'Space', true, v.ask ? 'ask' : ''), v.small && !v.mate ? null : B('toss', v.small ? 'Up!' : 'Throw', 'KeyE', v.up || v.small));
  },
  duoAt(n, o) { if (n.id !== 'odile' || !this.sunDone()) return; o('The drawer full of rooms', 'A new one every day', () => { this.close('npc', true); this.openDrawer(); }); },
  sunDone() { const t = this.g.ext && this.g.ext.tale; return !!(t && t.sunday && Object.keys(t.sunday).length); },
  w_drawer() {
    const E = (this.g.ext && this.g.ext.sun) || {}, B = E.b || {}, n = Object.keys(B).length, day = Math.floor(Date.now() / 864e5), today = roomOf(day), open = n + 4, go = (k) => { this.close('drawer', true); this.g.send({ t: 'scene', a: 'start', id: 'sundays', n: k }); }, best = Object.entries(B).filter(([k, t]) => DRAWER[k] && t && t <= DRAWER[k][0]).length;
    if (this.drTab === 'own' || this.drTab === 'got') return [this.drawerTabs(), h('div', { class: 'scroll' }, this.drTab === 'own' ? this.drawerOwn() : this.drawerGot())];
    return [this.drawerTabs(), h('p', {}, 'He drew them on the backs of envelopes, and put them in a drawer. A turn is one time that you change over. The number on the envelope is the fewest that it can be done in. With a friend in your party you are one each, and nobody counts. Mondays are easy. Sundays are not.'),
      h('div', { class: 'row' }, btn(E.d === day ? 'Today\'s room, once more' : 'Today\'s room', () => go(0), 'pri')), h('p', { class: 'mut' }, E.d === day ? 'You have been paid for today. There is a new one tomorrow.' : 'The first time each day there is something in the envelope.'),
      h('div', { class: 'drawer scroll' }, DRAWER.map(([t], i) => { const done = B[i] != null, ok = done || i < open; return h('button', { type: 'button', class: `${done ? 'done' : ''}${done && B[i] && B[i] <= t ? ' best' : ''}${i === today ? ' day' : ''}`, disabled: !ok, title: done ? (B[i] ? `Your best: ${B[i]} turns` : 'Done together') : ok ? 'Not done yet' : 'Do some of the others first', onclick: () => go(i + 1) }, h('b', {}, i + 1), h('small', {}, `${t} turns`)); })),
      h('p', { class: 'mut' }, `${n} of ${DRAWER.length} done, ${best} of them in the fewest turns.`)];
  },
});
