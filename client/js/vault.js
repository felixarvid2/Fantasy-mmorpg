// The five vaults on the screen: a map of the rooms you have been in, what is in your pockets, the tools, and blocks that give way when one leans on them.
import { VAULTS, TOOLS, SIDE } from '../shared/vault/rooms.js';
import { buildMap } from '../shared/maps.js';
import { STRAY, STRAY_MAPS, TURNS, strayId, strayLook } from '../shared/vault/stray.js';
import { A, icon } from './assets.js';
import { sfx } from './audio.js';
import { keyName } from './keys.js';

export const VT_ICON = { lamp: 'vlamp:amber', magnet: 'vmagnet:rose', mirror: 'vmirror:cyan', watch: 'vwatch:white' };
const LEAN = 190; // so long one has to lean on a block before it moves
export const vaultGame = {
  on_vt(m) {
    const was = this.vt, now = performance.now(); this.vt = { ...m, coolAt: now + m.cool, stillAt: now + m.still }; if (!was || was.at !== m.at) { this.vtLean = null; this.vtBlock(1); }
    if (!this.vtTool || !m.tools.includes(this.vtTool) || (was && m.tools.length > was.tools.length)) this.vtTool = m.tools[m.tools.length - 1]; this.ui.vtHud();
  },
  vtRoom() { const v = this.vt; return v && VAULTS[v.id] && this.r.m && this.mapId === `vault_${v.id}` ? VAULTS[v.id].rooms[v.at] : null; },
  // one's own idea of what is in the way: the room as it was drawn, and then everything that stands in it
  vtBlock(now) {
    const R = this.vtRoom(); if (!R || ((this.vtT = (this.vtT || 0) - 1) > 0 && !now)) return; this.vtT = 6; const base = buildMap(this.mapId), m = this.r.m; if (!m.own) this.r.m = { ...m, block: new Uint8Array(base.block), own: 1 }; const B = this.r.m.block, n = m.n, ox = R.at[0] * 40 + 12, oy = R.at[1] * 40 + 12; B.set(base.block);
    R.map.forEach((row, y) => [...row].forEach((c, x) => { if (c === '~' || c === 'O' || c === 'o') B[(oy + y) * n + ox + x] = 1; }));
    for (const e of this.ents.values()) { if (!e.st1 || e.gone) continue; const i = Math.floor(e.y) * n + Math.floor(e.x), s = e.s; if (s === 'v_board1' || s === 'v_board2' || s.startsWith('v_sunk')) B[i] = 0; else if (s === 'v_board0' || (s[1] !== '_' && s !== 'vt_saw' && !s.endsWith('_open'))) B[i] = 1; }
  },
  vtTick(sx, sy) { // leaning on a block is the same as pushing it; true while one leans
    if (!this.stage) { this.vt = null; this.ui.vtHud(); return false; } this.vtBlock(); const now = performance.now(), my = this.my; let hit = null;
    if (my && (sx || sy)) { const dx = sx + sy, dy = sy - sx, L = Math.hypot(dx, dy); for (const e of this.ents.values()) { if (e.gone || (e.s !== 'vt_block' && e.s !== 'vt_tin')) continue; const a = e.x - my.x, b = e.y - my.y, A = Math.abs(a), Q = Math.abs(b); if (Math.max(A, Q) > 1.25 || Math.min(A, Q) > 0.5) continue; const dot = A > Q ? (Math.sign(a) * dx) / L : (Math.sign(b) * dy) / L; if (dot > 0.6) hit = e; } }
    if (!hit || hit.s === 'vt_tin') { this.vtLean = null; return false; } if (!this.vtLean || this.vtLean.i !== hit.i) this.vtLean = { i: hit.i, at: now + LEAN }; else if (now > this.vtLean.at) { this.vtLean.at = now + 300; this.send({ t: 'scene', a: 'use', id: hit.i }); }
    return true;
  },
  // ---- what he hid out of doors
  strayGot(k) { const v = this.ext && this.ext.vaults; return !!v && v.h.includes(strayId(k)); },
  strayTick() { if (this.r.t < (this.strT || 0)) return; this.strT = this.r.t + 0.4; if (!STRAY[this.mapId]) return; for (const e of this.ents.values()) if (e.sy && !e.busy) { const L = strayLook(e.sy), got = this.strayGot(e.sy); e.s = L[got ? 2 : 0]; e.u = got ? 'Read' : L[1]; e.gw = got && L[2] === 'vt_lamp1' ? 'gold' : ''; } },
  on_stray(m) {
    const e = m.i ? this.ents.get(m.i) : null, f = this.r.fx, kind = STRAY[m.k][0], show = () => { this.ui.strayAt = m; this.ui.close('stray', true); this.ui.open('stray', STRAY[m.k][1]); };
    if (m.no) { if (e && kind === 'watch') { const a = this.my ? Math.atan2(e.y - this.my.y, e.x - this.my.x) : 0; e.ox = Math.cos(a) * 3; e.oy = Math.sin(a) * 3; f.puff(e.x, e.y, 5, 0.5); sfx('whoosh'); const x = e.x, y = e.y; setTimeout(() => { e.ox = x - e.x; e.oy = y - e.y; }, 3200); } else sfx(kind === 'magnet' ? 'clank' : 'miss'); return; }
    if (!m.new) { sfx('page'); return show(); } const v = this.ext.vaults || (this.ext.vaults = { h: [], t: [], d: [] }); if (!v.h.includes(strayId(m.k))) v.h = [...v.h, strayId(m.k)]; if (!e) return show(); const { x, y } = e; e.busy = 1;
    if (kind === 'lamp') { e.s = 'vt_lamp1'; e.gw = 'gold'; sfx('light'); f.burst(x, y, 26, 'fire', 18, 2); } else if (kind === 'magnet') { sfx('zap'); f.puff(x, y, 6, 0.8); f.burst(x, y, 24, 'cyan', 20, 2); setTimeout(() => { e.s = 'vt_gift1'; sfx('clang'); }, 500); } else if (kind === 'mirror') { sfx('chime'); f.burst(x, y, 30, 'light', 24, 3); } else { sfx('tick'); this.ui.flash?.('#fff6d8', 300); setTimeout(() => { e.s = 'vt_gift1'; sfx('good'); }, 600); }
    setTimeout(() => { e.busy = 0; f.rise(x, y, 0.8, 'gold', 40); f.ring(x, y, 1.4, 'gold', 0.6); sfx('evolve'); show(); }, 1000);
  },
  vtUse(k = this.vtTool) { const v = this.vt; if (!v || !k || !v.tools.includes(k) || (this.stage && this.stage.cut)) return; this.vtTool = k; this.ui.vtHud(); if (k === 'watch' && v.coolAt > performance.now()) return sfx('miss'); this.send({ t: 'vt', a: 'tool', k }); },
  vtNext() { const v = this.vt; if (!v || v.tools.length < 2) return; const L = Object.keys(TOOLS).filter((k) => v.tools.includes(k)); this.vtTool = L[(L.indexOf(this.vtTool) + 1) % L.length]; sfx('click'); this.ui.vtHud(); },
};
export const vaultUi = ({ h, put, btn }) => ({
  vtHud() {
    const g = this.g, v = g.vt, V = v && VAULTS[v.id];
    if (!this.vtBox) {
      this.vtMap = h('canvas', { class: 'vtmap', width: 344, height: 260 }); this.vtBag = h('div', { class: 'vtbag' }); this.vtBox = h('div', { class: 'vtbox' }, this.vtMap, this.vtBag, h('div', { class: 'vtrow' }, this.vtAsk = btn('A hint', () => this.send({ t: 'vt', a: 'hint' }), 'sm'), this.vtBack = btn('Start the room over', () => this.send({ t: 'vt', a: 'again' }), 'sm')));
      this.hud.querySelector('.mapbox').append(this.vtBox); this.vtTools = h('div', { class: 'vttools', role: 'group', 'aria-label': 'Tools' }); this.hud.append(this.vtTools); this.vtHeld = h('div', { class: 'vtheld' }); this.root.prepend(this.vtHeld);
    }
    document.body.classList.toggle('invault', !!V); this.vtHeld.classList.toggle('on', !!V && v.stillAt > performance.now()); this.vtTools.hidden = !V || !v.tools.length; if (!V) return; const R = V.rooms[v.at], done = v.o.includes(`${v.at}!`); this.vtAsk.hidden = !R.hints; this.vtBack.hidden = done || !!R.arena || !!R.end;
    const chip = (k, n, t) => (n ? h('span', { title: t }, icon(k), n > 1 ? `×${n}` : '') : null), got = Object.values(V.rooms).length && v.o.filter((q) => { const m = /^(\w)C(\d)$/.exec(q); return m && V.rooms[m[1]].C && V.rooms[m[1]].C[m[2]] === 'heart'; }).length;
    put(this.vtBag, chip('vkey:white', v.k, 'Small keys'), chip('vkey:gold', v.big, 'The big key'), chip('cog:amber', v.g, 'Cogs'), h('span', { title: 'Turns of the key found in here' }, icon('vturn:rose'), `${got}/${this.vtHearts(V)}`));
    put(this.vtTools, ...Object.keys(TOOLS).filter((k) => v.tools.includes(k)).map((k) => { const on = k === g.vtTool, b = h('button', { type: 'button', class: on ? 'on' : '', 'data-k': k, title: `${TOOLS[k].n}. ${TOOLS[k].s}`, 'aria-label': TOOLS[k].n, onclick: () => g.vtUse(k) }, icon(VT_ICON[k]), h('u'), on && h('kbd', {}, keyName('KeyU'))); return b; }), v.tools.length > 1 && h('small', {}, `${keyName('KeyJ')}: next`));
    this.vtDraw(V, v);
  },
  vtHearts: (V) => Object.values(V.rooms).reduce((a, R) => a + (R.C || []).filter((c) => c === 'heart').length + (R.H === 'heart' ? 1 : 0), 0),
  vtTock(now) { const v = this.g.vt; if (!v || !this.vtTools) return; const b = this.vtTools.querySelector('[data-k=watch] u'), l = v.coolAt - now; if (b) b.style.height = l > 0 ? `${Math.min(100, (l / 9000) * 100)}%` : '0'; this.vtHeld.classList.toggle('on', v.stillAt > now); },
  vtDraw(V, v) {
    const c = this.vtMap, x = c.getContext('2d'), L = Object.entries(V.rooms), X = L.map(([, r]) => r.at[0]), Y = L.map(([, r]) => r.at[1]), x0 = Math.min(...X), y0 = Math.min(...Y), W = Math.max(...X) - x0 + 1, H = Math.max(...Y) - y0 + 1, cw = Math.min(104, 330 / W), ch = Math.min(74, 246 / H), px = (r) => c.width / 2 + (r.at[0] - x0 - W / 2) * cw, py = (r) => c.height / 2 + (r.at[1] - y0 - H / 2) * ch, seen = new Set(v.r), near = new Set(); x.clearRect(0, 0, c.width, c.height);
    for (const [k, R] of L) if (seen.has(k)) for (const s of Object.keys(R.doors || {}).concat(R.map.join('').match(/[\^<>v]/g) || [])) { const [dx, dy] = SIDE[s], q = L.find(([, o]) => o.at[0] === R.at[0] + dx && o.at[1] === R.at[1] + dy); if (q && !seen.has(q[0])) near.add(q[0]); }
    for (const [k, R] of L) { const at = k === v.at, on = seen.has(k); if (!on && !near.has(k)) continue; const a = px(R) + 5, b = py(R) + 5, w = cw - 10, q = ch - 10; x.fillStyle = at ? '#ffd76a' : on ? (v.o.includes(`${k}!`) || R.end ? '#8f7ff0' : '#6a5cc0') : '#0000'; x.strokeStyle = at ? '#fff' : on ? '#cfc6ff' : '#8a80c8'; x.lineWidth = 2; x.setLineDash(on ? [] : [5, 5]); x.beginPath(); x.roundRect(a, b, w, q, 5); x.fill(); x.stroke(); x.setLineDash([]); }
    for (const [k, R] of L) { if (!seen.has(k)) { if (near.has(k)) { x.fillStyle = '#b9afee'; x.font = '700 22px "Chakra Petch"'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('?', px(R) + cw / 2, py(R) + ch / 2 + 1); } continue; }
      for (const s of new Set(R.map.join('').match(/[\^<>v]/g) || [])) { const [dx, dy] = SIDE[s], t = (R.doors || {})[s], open = v.o.includes(`${k}${s}`), A = px(R) + cw / 2 + (dx * cw) / 2, B = py(R) + ch / 2 + (dy * ch) / 2; x.fillStyle = !open && t === 'big' ? '#ff7a9a' : !open && t === 'key' ? '#ffb84a' : '#fff'; x.fillRect(A - (dx ? 7 : 6), B - (dy ? 7 : 6), dx ? 14 : 12, dy ? 14 : 12); }
      const left = (R.C || []).some((_, i) => !v.o.includes(`${k}C${i}`)) || (R.H && v.o.includes(`${k}!`) && !v.o.includes(`${k}H`)); if (left) { const a = px(R) + cw / 2, b = py(R) + ch / 2; x.fillStyle = '#3a1838'; x.fillRect(a - 11, b - 9, 22, 20); x.fillStyle = '#ff6f8e'; x.fillRect(a - 9, b - 7, 18, 16); x.fillStyle = '#ffe9a8'; x.fillRect(a - 2, b - 7, 4, 16); x.fillRect(a - 9, b - 1, 18, 4); x.fillRect(a - 6, b - 12, 5, 5); x.fillRect(a + 1, b - 12, 5, 5); } }
  },
  vaultAt(n, o) { if (n.id === 'odile' || n.id === 'gull') o('Holes, and what is in them', `${this.vtTotal()} of ${TURNS} turns of the key`, () => { this.close('npc', true); this.open('vaults', 'Presents Under the Ground'); }); },
  vtTotal() { const v = this.g.ext && this.g.ext.vaults; return v ? v.h.length : 0; },
  w_vaults() {
    const E = (this.g.ext && this.g.ext.vaults) || { h: [], t: [], d: [] }, n = E.h.length, pc = (n * 0.5).toFixed(1).replace('.0', '');
    return [h('p', {}, 'Presents that never reached the person they were meant for. Here and there one finds a small heart on a wind-up key among them. Turn it, and you are a little stronger for good.'),
      h('div', { class: 'vtlist' }, Object.entries(VAULTS).map(([id, V]) => { const got = E.h.filter((q) => q.startsWith(`${id}:`)).length, d = E.d.includes(id); return h('article', { class: d ? 'got' : '' }, h('b', {}, `${V.n}. ${d || got ? V.name : 'Not opened yet'}`), h('span', { class: 'turns' }, Array.from({ length: this.vtHearts(V) }, (_, i) => { const q = icon('vturn:rose'); q.style.opacity = i < got ? 1 : 0.22; return q; })), d && got < this.vtHearts(V) && h('small', {}, 'There is a heart left in there. The tale can be played again, from the book of tales.')); })),
      E.t.length ? h('article', { class: 'strays' }, h('b', {}, 'Out of doors'), h('span', {}, `${E.h.filter((q) => q.startsWith('w:')).length} of ${STRAY_MAPS.length} Sunday presents`), h('small', {}, 'He hid something on every walk that they were going to take. An area on the map says if there is something there, and what it looks like.')) : null,
      E.t.length ? h('div', { class: 'vtkit' }, E.t.filter((k) => TOOLS[k]).map((k) => h('div', {}, icon(VT_ICON[k]), h('b', {}, TOOLS[k].n), h('small', {}, TOOLS[k].s)))) : null,
      h('p', { class: 'mut' }, n ? `You have been wound up ${n} time${n > 1 ? 's' : ''}: ${pc} percent more health and spirit.` : 'Odile Underhay stands by her hole in Haven, east of the square, from level 12.')];
  },
  strayPic(k, s = 120) { const f = A.props[k], c = h('canvas', { width: s, height: s, class: 'oddpic' }); if (f) { const g = c.getContext('2d'), z = Math.min((s - 8) / f[2], (s - 8) / f[3], 2); g.imageSmoothingEnabled = false; g.drawImage(A.propImg, f[0], f[1], f[2], f[3], (s - f[2] * z) / 2, (s - f[3] * z) / 2, f[2] * z, f[3] * z); } return c; },
  w_stray() { const m = this.strayAt; if (!m) return []; const [, , , note, thing] = STRAY[m.k]; return [h('div', { class: 'oddcard stray' }, this.strayPic('vt_gift1'), h('div', {}, h('p', { class: 'dad' }, note), h('p', {}, thing))), m.new ? h('p', { class: 'turned' }, icon('vturn:rose'), `A turn of the key. That makes ${m.n} of ${TURNS}: ${(m.n * 0.5).toFixed(1).replace('.0', '')} percent more health and spirit.`) : null, h('div', { class: 'row' }, btn('Go on', () => this.close('stray'), 'pri'))]; },
  strayRow(map) { const q = STRAY[map], v = this.g.ext && this.g.ext.vaults; if (!q || !v || !v.t.length) return null; const got = this.g.strayGot(map); return h('div', { class: 'odds' }, h('h4', {}, 'A Sunday present ', h('span', {}, got ? 'Found' : `Needs ${TOOLS[q[0]].n}`)), h('ul', {}, h('li', {}, got ? h('button', { type: 'button', class: 'lnk', onclick: () => { this.strayAt = { k: map }; this.close('stray', true); this.open('stray', q[1]); } }, q[1]) : h('i', {}, v.t.includes(q[0]) ? q[2] : 'You have not got the right thing with you yet.')))); },
});
