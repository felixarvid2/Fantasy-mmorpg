// The cabin on screen: drawing furniture, placing it, and the window for shop, styles and guests.
import { drawTank } from './fishing.js';
import { A, monsterSheet, icon } from './assets.js';
import { easelCard, useEasels } from './album.js';
import { sfx, play, THEMES, TUNE_NAME } from './audio.js';
import { MAPS, buildMap } from '../shared/maps.js';
import { MOBS } from '../shared/monsters.js';
import { HOME, FURN, STATUES, STYLES, piece, flat, tiles, spotOf, fits, spare } from '../shared/home.js';

const kind = (e) => (e.fg ? `st:${e.fg}` : e.s), iso = (x, y) => [(x - y) * 32, (x + y) * 16], fmt = (n) => Math.floor(n).toLocaleString('en-US');
// colour, radius, height, strength of flicker
const LIT = { fu_fire: ['#ff9a4a', 170, 18, 0.12], fu_lamp: ['#ffd890', 180, 48, 0.01], fu_lava: ['#ff8ad0', 90, 28, 0.04], fu_tank: ['#7fe8ff', 110, 26, 0.03], fu_juke: ['#ffb070', 84, 36, 0.06], fu_screen: ['#b08aff', 96, 32, 0.1], fu_arcade: ['#7fe8ff', 74, 40, 0.08], fu_orrery: ['#ffcf7a', 90, 42, 0.02], fu_synth: ['#7fe8ff', 50, 30, 0.02], fu_kitchen: ['#ffb060', 54, 14, 0.04], fu_bed: ['#8fe8ff', 44, 30, 0.02] };

export function drawFurniture(r, e, X, Y, ghost) {
  const g = r.g, f = A.props[e.s]; if (!f) return; const low = e.s[1] === '_'; g.globalAlpha = ghost ? 0.75 : e.fade ?? 1;
  if (!low && !ghost) { const [a, b] = piece(kind(e))[3]; g.fillStyle = '#0e0a28'; g.globalAlpha *= 0.3; g.beginPath(); const [w, d] = e.fl ? [b, a] : [a, b], q = 0.52; [[-w * q, -d * q], [w * q, -d * q], [w * q, d * q], [-w * q, d * q]].forEach(([i, j], n) => { const [x, y] = iso(i, j); g[n ? 'lineTo' : 'moveTo'](X + x, Y + y + 2); }); g.fill(); g.globalAlpha = ghost ? 0.75 : e.fade ?? 1; }
  const put = (img, F, k = 1, up = 0, tint) => { g.save(); g.translate(X, Y - up); if (e.fl) g.scale(-1, 1); if (tint) r.tint({ img }, F, F[4] * k, F[5] * k, tint, k); else g.drawImage(img, F[0], F[1], F[2], F[3], F[4] * k, F[5] * k, F[2] * k, F[3] * k); g.restore(); };
  put(A.propImg, f); e.top = -f[5]; if (e.tk && !ghost) drawTank(r, e, X, Y);
  if (e.fg) { const s = monsterSheet(e.fg), F = s && (s.meta.frames.idle10 || s.meta.frames.idle00); if (F) { const k = Math.min(0.9, 62 / F[3], 60 / F[2]), a = g.globalAlpha; put(s.img, F, k, 13); g.globalAlpha = a * 0.42; put(s.img, F, k, 13, '#a8772c'); g.globalAlpha = a; e.top = 18 + F[3] * k; } }
  g.globalAlpha = 1; const L = LIT[e.s], t = r.t; if (L) r.lights.push([X, Y - L[2], L[1] * (1 + Math.sin(t * 9 + e.x * 5) * L[3] + Math.sin(t * 23 + e.y) * L[3] * 0.5), L[0]]);
  if (ghost) return; r.hits.push([e, X + (e.fl ? -f[4] - f[2] : f[4]), Y - e.top, f[2], e.top + f[3] + f[5]]);
  const m = e.fl ? -1 : 1, dot = (x, y, c, w = 2) => { g.fillStyle = c; g.fillRect(Math.round(X + x * m), Math.round(Y + y), w, w); };
  if (e.s === 'fu_easel') { const c = easelCard(e); if (c) { g.save(); if (e.fl) g.transform(1, 0.5, 0, 1, X - f[4] - 63, Y + f[5] + 8); else g.transform(1, -0.5, 0, 1, X + f[4] + 11, Y + f[5] + 33); g.drawImage(c, 0, 0); g.restore(); } }
  if (e.s === 'fu_fire') for (let i = 0; i < 6; i++) { const q = (t * 1.1 + i * 0.17) % 1; g.globalAlpha = 1 - q; dot(6 + Math.sin(i * 2.4 + t * 4) * 4, 0 - q * 16, i % 2 ? '#ffd070' : '#ff7a3a'); } else if (e.s === 'fu_tank') for (let i = 0; i < 4; i++) { const q = (t * 0.4 + i * 0.25) % 1; g.globalAlpha = 0.8 * (1 - q); dot(-10 + i * 7, -12 - q * 18 - i * 3, '#e8feff', 1); }
  else if (e.s === 'fu_arcade') { g.globalAlpha = 0.9; dot(1 + Math.round(Math.sin(t * 1.5) * 4), -37, '#ffffff', 1); if (t % 0.8 < 0.4) dot(3, -42 + ((t * 20) % 8), '#ffe14d', 1); } else if (e.s === 'fu_juke' && r.tuneOn && Math.random() < 0.05) r.fx.burst(e.x, e.y, 1, 'gold', 5, 1); g.globalAlpha = 1;
}

export const homeGame = {
  on_home(m) { this.home = m.h; this.homeAt = m.at; this.homeMine = !!m.mine; useEasels(m.mine ? this.me.name : null); this.homeOpen = m.open || []; if (!m.at) { this.placing = null; this.r.tuneOn = false; } this.ui.homeBar(); this.ui.refresh('home'); if (this.placing && this.home && spare(this.home, this.placing.k) < 1) { this.placing = null; this.ui.homeBar(); } },
  on_hometook(m) { this.placing = { k: m.k, fl: m.f }; sfx('pickup'); this.ui.homeBar(); },
  on_homeuse(m) { if (m.u === 'easel') { const e = this.ents.get(m.i); if (e) this.ui.pickCard(e); } else if (m.u === 'store') { this.ui.open('store', 'Storage chest'); this.send({ t: 'store', d: 'in' }); } else this.ui.open('craft', 'Galley'); },
  on_tune(m) { const k = THEMES[m.n % THEMES.length]; play(k, true); this.r.tuneOn = true; this.ui.toast(`Now playing: ${TUNE_NAME(k)}`, 'info'); },
  inRoom() { return this.playing && MAPS[this.mapId]?.kind === 'cabin'; },
  roomTick() { // keep the client's own idea of blocked tiles in step with the furniture
    if (!this.inRoom() || (this.roomT = (this.roomT || 0) - 1) > 0) return; this.roomT = 12; const base = buildMap(this.mapId), m = this.r.m; if (m.block === base.block) m.own = 0; if (!m.own) { this.r.m = { ...m, block: new Uint8Array(base.block), own: 1 }; } else m.block.set(base.block);
    for (const e of this.ents.values()) if (e.hf && !flat(e.s)) { const [a, b] = piece(kind(e))[3], [w, h] = e.fl ? [b, a] : [a, b]; for (const [x, y] of tiles(kind(e), Math.round(e.x - w / 2), Math.round(e.y - h / 2), e.fl)) this.r.m.block[y * m.n + x] = 1; }
  },
  placed() { return this.home ? this.home.f : []; },
  spotAt(x, y) { const P = this.placing, [wx, wy] = this.r.toWorld(x, y), [a, b] = piece(P.k)[3], [w, h] = P.fl ? [b, a] : [a, b]; return [Math.round(wx - w / 2), Math.round(wy - h / 2)]; },
  tapRoom(x, y, e) { // returns true when the tap was about furniture
    if (!this.inRoom()) return false; const P = this.placing;
    if (P) { const [a, b] = this.spotAt(x, y); if (fits(this.placed(), P.k, a, b, P.fl)) { this.send({ t: 'home', a: 'put', k: P.k, x: a, y: b, f: P.fl }); sfx('good'); if (spare(this.home, P.k) <= 1) this.placing = null; this.ui.homeBar(); } else sfx('bad'); return true; }
    if (!e || !e.hf) return false; if (this.homeMine && this.arrange) { this.send({ t: 'home', a: 'take', id: e.i }); return true; }
    if (e.use) { this.want = e.i; this.wantT = 0; if (Math.hypot(e.x - this.my.x, e.y - this.my.y) > 2.2) this.moveTo(e.x + (e.fl ? 0 : 1.2), e.y + (e.fl ? 1.2 : 0)); sfx('click'); return true; } return false;
  },
  drawRoom(g, r) { // under everything that stands: rugs, then the grid and the ghost while placing
    if (!this.inRoom()) return; this.roomTick(); for (const e of this.ents.values()) if (e.hf && flat(e.s)) { const [a, b] = iso(e.x, e.y); drawFurniture(r, e, Math.round(a - r.cx), Math.round(b - r.cy)); }
    const P = this.placing; if (!P && !(this.arrange && this.homeMine)) return; g.lineWidth = 1; g.strokeStyle = 'rgba(190,240,255,.28)'; g.beginPath(); for (let i = HOME.x0; i <= HOME.x1 + 1; i++) { let [a, b] = iso(i, HOME.y0), [c, d] = iso(i, HOME.y1 + 1); g.moveTo(a - r.cx, b - r.cy); g.lineTo(c - r.cx, d - r.cy); [a, b] = iso(HOME.x0, i); [c, d] = iso(HOME.x1 + 1, i); g.moveTo(a - r.cx, b - r.cy); g.lineTo(c - r.cx, d - r.cy); } g.stroke();
    if (!P || !this.mouse) return; const [x, y] = this.spotAt(...this.mouse), ok = fits(this.placed(), P.k, x, y, P.fl); g.fillStyle = ok ? 'rgba(110,255,170,.42)' : 'rgba(255,90,110,.42)'; for (const [c, d] of tiles(P.k, x, y, P.fl)) { g.beginPath(); [[c, d], [c + 1, d], [c + 1, d + 1], [c, d + 1]].forEach(([i, j], n) => { const [a, b] = iso(i, j); g[n ? 'lineTo' : 'moveTo'](a - r.cx, b - r.cy); }); g.fill(); } this.ghost = [P, x, y];
  },
  drawGhost(r) { if (!this.placing || !this.ghost || !this.inRoom()) return; const [P, x, y] = this.ghost, st = P.k.startsWith('st:'), [a, b] = iso(...spotOf(P.k, x, y, P.fl)); drawFurniture(r, { s: st ? 'fu_plinth' : P.k, fg: st ? P.k.slice(3) : 0, fl: P.fl, x, y }, Math.round(a - r.cx), Math.round(b - r.cy), true); },
  turn() { if (this.placing) { this.placing.fl = this.placing.fl ? 0 : 1; sfx('click'); } },
};

export function homeUi({ h, put, btn, figure }) {
  const pic = (k, s = 58) => { const st = k.startsWith('st:'); if (st) return figure(() => monsterSheet(k.slice(3)), 'idle1', s, 0.5, 0.9); const f = A.props[k], c = h('canvas', { width: s, height: s, class: 'fpic' }); if (f) { const q = c.getContext('2d'), z = Math.min(1, (s - 4) / f[2], (s - 4) / f[3]); q.imageSmoothingEnabled = z < 1; q.drawImage(A.propImg, f[0], f[1], f[2], f[3], (s - f[2] * z) / 2, (s - f[3] * z) / 2, f[2] * z, f[3] * z); } return c; };
  return {
    homeBar() {
      const g = this.g, at = g.homeAt, P = g.placing; if (!at) { this.hmBox.hidden = true; g.arrange = false; return; } this.hmBox.hidden = false;
      if (P) return put(this.hmBox, h('b', {}, piece(P.k)[0]), h('span', {}, 'Pick a spot'), btn('Turn (R)', () => g.turn(), 'sm'), btn('Put away', () => { g.placing = null; this.homeBar(); }, 'sm'));
      put(this.hmBox, h('b', {}, g.homeMine ? 'Your cabin' : `${at}'s cabin`), g.homeMine && btn(g.arrange ? 'Done' : 'Furnish', () => { g.arrange = !g.arrange; sfx('click'); if (g.arrange) { this.homeTab = 'own'; this.pos = this.pos || {}; if (!this.pos.home && innerWidth > 1000) this.pos.home = [12, 104]; this.open('home'); } else this.close('home'); this.homeBar(); }, 'sm'), g.arrange && h('span', {}, 'Click a piece to lift it'), btn('Leave', () => this.send({ t: 'home', a: 'leave' }), 'sm'));
    },
    w_home() {
      const g = this.g, H = g.home, me = g.me, send = (a, o) => () => { sfx('click'); this.send({ t: 'home', a, ...o }); };
      const guests = h('div', { class: 'opts' }, g.homeOpen && g.homeOpen.length ? g.homeOpen.map((n) => h('button', { type: 'button', class: 'opt', onclick: send('visit', { n }) }, `${n}'s cabin`, h('small', {}, 'Open to all'))) : h('p', { class: 'mut' }, 'No open cabins right now. Party members can always visit each other.'), g.party && g.party.m.filter((q) => q.i !== g.id).map((q) => h('button', { type: 'button', class: 'opt', onclick: send('visit', { n: q.n }) }, `${q.n}'s cabin`, h('small', {}, 'Party'))));
      if (!H) return [h('p', {}, `A cabin is a room of your own aboard the ship. Steward Maren Holt lets them beside the hull in Haven, from level ${HOME.level}, for ${fmt(HOME.price)} credits.`), h('h4', {}, 'Visit someone'), guests];
      const tab = this.homeTab || 'own', head = h('div', { class: 'tabs' }, [['own', 'Yours'], ['shop', 'Furniture'], ['style', 'Rooms'], ['guests', 'Guests']].map(([k, t]) => h('button', { type: 'button', class: tab === k ? 'on' : '', onclick: () => { this.homeTab = k; sfx('click'); this.refresh('home'); } }, t)));
      if (tab === 'guests') return [head, h('label', { class: 'chk' }, h('input', { type: 'checkbox', checked: !!H.open, onchange: (e) => this.send({ t: 'home', a: 'open', v: e.target.checked ? 1 : 0 }) }), 'Anyone may visit my cabin'), h('h4', {}, 'Visit someone'), guests];
      if (tab === 'style') return [head, h('div', { class: 'opts' }, STYLES.map(([m, n, c], i) => h('button', { type: 'button', class: `opt ${H.st === i ? 'on' : ''}`, disabled: H.st === i || !g.homeMine || (!H.styles.includes(i) && me.cr < c), onclick: send('style', { n: i }) }, pic(`wall_h1${'abcd'[i]}`, 64), n, h('small', {}, H.st === i ? 'Yours now' : H.styles.includes(i) ? 'Owned' : `${fmt(c)} credits`)))), !g.homeMine && h('p', { class: 'mut' }, 'Go to your cabin to change the room.')];
      if (tab === 'shop') { const K = [...Object.keys(FURN).filter((k) => k !== 'fu_twelve' || (g.ext && g.ext.tale && g.ext.tale.pane13)), ...STATUES.filter((k) => g.ext && g.ext.kb[k] > 0).map((k) => `st:${k}`)], G = [...new Set(K.map((k) => piece(k)[2]))], cur = this.homeGrp && G.includes(this.homeGrp) ? this.homeGrp : G[0]; return [head, h('div', { class: 'tabs sub' }, G.map((q) => h('button', { type: 'button', class: q === cur ? 'on' : '', onclick: () => { this.homeGrp = q; sfx('click'); this.refresh('home'); } }, q))), h('div', { class: 'scroll furn' }, K.filter((k) => piece(k)[2] === cur).map((k) => { const P = piece(k); return h('div', {}, pic(k, 72), h('div', {}, h('b', {}, P[0]), h('small', {}, P[5]), H.own[k] ? h('small', {}, `You own ${H.own[k]}`) : null), btn(fmt(P[1]), send('buy', { k }), me.cr >= P[1] ? 'sm pri' : 'sm')); })), !G.includes('Trophies') && h('p', { class: 'mut' }, 'Defeat a boss and its statue appears here.'), h('p', { class: 'mut' }, `You have ${fmt(me.cr)} credits.`)]; }
      const L = Object.keys(H.own).filter((k) => piece(k) && spare(H, k) > 0); return [head, g.homeMine ? h('p', { class: 'mut' }, `Pick something, then a spot on the floor. ${H.f.length} of ${HOME.max} pieces placed.`) : btn('Go to my cabin', send('go'), 'pri'), L.length ? h('div', { class: 'scroll furn' }, L.map((k) => h('div', {}, pic(k, 72), h('div', {}, h('b', {}, piece(k)[0]), h('small', {}, `${spare(H, k)} in storage`)), g.homeMine && btn('Place', () => { g.placing = { k, fl: 0 }; g.arrange = true; sfx('click'); if (innerWidth < 760) this.close('home', true); this.homeBar(); }, 'sm pri')))) : h('p', {}, 'Everything you own is on the floor. The Furniture tab has more.')];
    },
  };
}
