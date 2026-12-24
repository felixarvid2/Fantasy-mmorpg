// Photo mode: the game keeps running, but everything that is not the world steps out of the picture.
import { sfx } from './audio.js';
import { EMOTES } from './data.js';

// Each look is a short list of washes: how to mix, a colour, and how much of it. Drawn straight onto the picture, so what you see is what you save.
export const LOOKS = {
  Plain: [], Golden: [['soft-light', '#ffb040', 0.55], ['multiply', '#ffe9c4', 0.5]], Moonlit: [['color', '#3a5cc8', 0.45], ['multiply', '#a9b8f0', 0.6]], Neon: [['soft-light', '#ff2fa8', 0.3], ['screen', '#14305c', 0.5], ['saturation', '#ff0050', 0.14]],
  'Old postcard': [['saturation', '#808080', 0.75], ['multiply', '#f0d3a0', 0.85], ['screen', '#2a1a10', 0.6]], Newsprint: [['saturation', '#808080', 1], ['overlay', '#8a8a8a', 0.35]], Frost: [['soft-light', '#bfe8ff', 0.7], ['screen', '#152a48', 0.5]], Ember: [['soft-light', '#ff5020', 0.6], ['multiply', '#ffd8c0', 0.6]],
};
export const FRAMES = ['No frame', 'Cinema', 'Polaroid', 'Stamp'];
// a fraction of the day
const HOURS = [['Now', null], ['Dawn', 0.24], ['Noon', 0.5], ['Dusk', 0.79], ['Night', 0.02]], SKIES = [['Now', null], ['Clear', { k: '', p: 0 }], ['Rain', { k: 'rain', p: 0.9 }], ['Snow', { k: 'snow', p: 0.9 }]];

export const photoGame = {
  photoFocus(f) { const P = this.photo; if (!P) return f; const x = P.dx / 32, y = P.dy / 16; return { x: f.x + (x + y) / 2, y: f.y + (y - x) / 2 }; },
  photoWash(g, W, H) {
    const P = this.photo; if (!P) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); for (const [mix, col, a] of LOOKS[P.look]) { g.globalCompositeOperation = mix; g.globalAlpha = a; g.fillStyle = col; g.fillRect(0, 0, W, H); }
    g.globalCompositeOperation = 'multiply'; g.globalAlpha = 1; if (P.edge) { const v = g.createRadialGradient(W / 2, H / 2, Math.min(W, H) * 0.35, W / 2, H / 2, Math.hypot(W, H) * 0.55); v.addColorStop(0, '#ffffff'); v.addColorStop(1, '#4a4468'); g.fillStyle = v; g.fillRect(0, 0, W, H); }
    g.restore();
  },
  photoFrame(o, W, H, d) { // on the sharp canvas: frame and caption
    const P = this.photo; if (!P) return; const c = P.words, m = Math.min(W, H); o.save(); o.textAlign = 'center'; o.textBaseline = 'middle'; const F = P.frame;
    if (F === 1) { const b = H * 0.11; o.fillStyle = '#0a0714'; o.fillRect(0, 0, W, b); o.fillRect(0, H - b, W, b); if (c) { o.fillStyle = '#f4f1e8'; o.font = `500 ${Math.max(13 * d, m * 0.028)}px "Chakra Petch", sans-serif`; o.fillText(c, W / 2, H - b / 2, W * 0.9); } }
    else if (F === 2 || F === 3) {
      const s = Math.round(m * 0.045), b = F === 2 ? Math.round(m * 0.15) : s; o.fillStyle = '#f6f2e6'; o.fillRect(0, 0, W, s); o.fillRect(0, H - b, W, b); o.fillRect(0, 0, s, H); o.fillRect(W - s, 0, s, H);
      if (F === 3) { o.fillStyle = '#1b1838'; const r = s * 0.42, dots = (L, put) => { const n = Math.round(L / (r * 3)); for (let i = 0; i <= n; i++) put((i / n) * L); }; o.beginPath(); dots(W, (x) => { o.moveTo(x + r, 0); o.arc(x, 0, r, 0, 7); o.moveTo(x + r, H); o.arc(x, H, r, 0, 7); }); dots(H, (y) => { o.moveTo(r, y); o.arc(0, y, r, 0, 7); o.moveTo(W + r, y); o.arc(W, y, r, 0, 7); }); o.fill(); o.strokeStyle = 'rgba(27,24,56,.35)'; o.lineWidth = Math.max(1, d); o.strokeRect(s, s, W - s * 2, H - s * 2); }
      if (c) { const z = F === 2 ? m * 0.062 : m * 0.05; o.font = `${z}px "Grenze Gotisch", serif`; if (F === 2) { o.fillStyle = '#242748'; o.fillText(c, W / 2, H - b / 2, W * 0.86); } else { o.textAlign = 'right'; o.lineJoin = 'round'; o.lineWidth = z * 0.16; o.strokeStyle = 'rgba(22,16,48,.85)'; o.strokeText(c, W - s * 2, H - s * 2 - z * 0.3, W * 0.8); o.fillStyle = '#fff6dc'; o.fillText(c, W - s * 2, H - s * 2 - z * 0.3, W * 0.8); } }
    } else if (c) { const z = m * 0.05; o.font = `${z}px "Grenze Gotisch", serif`; o.lineJoin = 'round'; o.lineWidth = z * 0.16; o.strokeStyle = 'rgba(22,16,48,.85)'; o.strokeText(c, W / 2, H - z * 1.2, W * 0.9); o.fillStyle = '#fff6dc'; o.fillText(c, W / 2, H - z * 1.2, W * 0.9); }
    o.restore();
  },
};

export const photoUi = ({ h, put, btn }) => ({
  photoOn() {
    const g = this.g, r = g.r; if (g.photo || !g.playing || !g.my) return; if (g.enc || (g.stage && g.stage.cut)) { this.toast('Not just now.', 'bad'); return; }
    this.closeAll(); g.keys.clear(); g.holding = false; g.aim = null; g.photo = { dx: 0, dy: 0, look: 'Plain', frame: 0, words: '', edge: false, hour: 0, wx: 0, was: { zoom: r.zoomAdj, wx: r.wxSet, map: g.mapId, hp: g.me.hp }, tab: 'Look' };
    this.root.classList.add('shooting'); const P = g.photo; let at = null; const fingers = new Map(); let gap = 0;
    const pad = h('div', { class: 'ph-pad', onpointerdown: (e) => { fingers.set(e.pointerId, [e.clientX, e.clientY]); at = [e.clientX, e.clientY]; gap = 0; if (P.bare) this.photoBare(false); try { pad.setPointerCapture(e.pointerId); } catch { /* gone already */ } }, onpointermove: (e) => {
      if (!fingers.has(e.pointerId)) return; fingers.set(e.pointerId, [e.clientX, e.clientY]); if (fingers.size > 1) { const [a, b] = [...fingers.values()], q = Math.hypot(a[0] - b[0], a[1] - b[1]); if (!gap) gap = q; else if (q > gap * 1.35) { gap = q; this.photoZoom(1); } else if (q < gap / 1.35) { gap = q; this.photoZoom(-1); } return; }
      const k = g.r.k; P.dx = Math.max(-330, Math.min(330, P.dx - (e.clientX - at[0]) / k)); P.dy = Math.max(-210, Math.min(210, P.dy - (e.clientY - at[1]) / k)); at = [e.clientX, e.clientY];
    }, onpointerup: (e) => { fingers.delete(e.pointerId); at = [...fingers.values()][0] || at; }, onpointercancel: (e) => { fingers.delete(e.pointerId); }, onwheel: (e) => { e.preventDefault(); this.photoZoom(e.deltaY < 0 ? 1 : -1); } });
    this.phBox = h('div', { class: 'ph' }, pad, this.phBar = h('section', { class: 'ph-bar', 'aria-label': 'Photo mode' })); this.root.append(this.phBox); this.photoBar(); sfx('open');
    this.phKey = (e) => { if (/^(INPUT|TEXTAREA)$/.test(e.target.tagName || '')) { if (e.code === 'Escape' || e.code === 'Enter') e.target.blur(); e.stopImmediatePropagation(); return; } if (e.code === 'Tab' || (e.code === 'Space' && e.target.tagName === 'BUTTON')) return; e.stopImmediatePropagation(); if (e.code === 'Escape') { if (P.bare) this.photoBare(false); else this.photoOff(); } else if (e.code === 'KeyH') this.photoBare(!P.bare); else if (e.code === 'Space') { e.preventDefault(); this.photoTake(); } };
    addEventListener('keydown', this.phKey, true); this.phWatch = setInterval(() => { if (!g.playing || !g.me || g.mapId !== P.was.map || g.dead || (g.stage && g.stage.cut) || g.me.hp < g.me.D.hpMax * 0.35) this.photoOff(); else { if (g.me.hp < P.was.hp - 1) { this.phBar.classList.remove('hurt'); void this.phBar.offsetWidth; this.phBar.classList.add('hurt'); } P.was.hp = g.me.hp; } if ((P.tick = (P.tick || 0) + 1) % 7 === 1) this.send({ t: 'press', a: 'look' }); }, 200);
  },
  photoOff() { const g = this.g, P = g.photo; if (!P) return; g.photo = null; clearInterval(this.phWatch); clearTimeout(this.phT); removeEventListener('keydown', this.phKey, true); this.root.classList.remove('shooting'); this.phBox.remove(); g.r.hourSet = null; g.r.wxSet = P.was.wx; g.r.zoomAdj = P.was.zoom; g.r.resize(); sfx('close'); },
  photoZoom(d) { const r = this.g.r, z = r.z, a = r.zoomAdj; r.zoomAdj = Math.max(-3, Math.min(4, a + d)); r.resize(); if (r.z === z) { r.zoomAdj = a; r.resize(); } },
  photoBare(on) { const P = this.g.photo; if (!P) return; P.bare = on; this.phBar.hidden = on; clearTimeout(this.phT); if (on) this.phT = setTimeout(() => this.photoBare(false), 12000); },
  photoBar() {
    const g = this.g, P = g.photo, tab = P.tab, chip = (t, on, f) => h('button', { type: 'button', class: `ph-chip ${on ? 'on' : ''}`, 'aria-pressed': on ? 'true' : 'false', onclick: () => { sfx('click'); f(); this.photoBar(); } }, t), row = (n, ...k) => h('div', { class: 'ph-row' }, h('span', {}, n), h('div', {}, k));
    const body = tab === 'Press' ? this.pressTab() : tab === 'Look' ? [row('Colour', Object.keys(LOOKS).map((k) => chip(k, P.look === k, () => { P.look = k; }))), row('Edges', chip('Dark edges', P.edge, () => { P.edge = !P.edge; }))]
      : tab === 'Pose' ? [row('Stance', chip('Turn left', false, () => { g.my.d = (g.my.d + 7) % 8; }), chip('Turn right', false, () => { g.my.d = (g.my.d + 1) % 8; }), chip('Sit or stand', false, () => this.send({ t: 'sit' }))), row('Say it', EMOTES.map((q, i) => chip(q, false, () => this.send({ t: 'emote', e: i }))))]
      : tab === 'Sky' ? [row('Hour', HOURS.map(([n, v], i) => chip(n, P.hour === i, () => { P.hour = i; g.r.hourSet = v; }))), row('Weather', SKIES.map(([n, v], i) => chip(n, P.wx === i, () => { P.wx = i; g.r.wxSet = v || P.was.wx; })))]
      : [row('Frame', FRAMES.map((n, i) => chip(n, P.frame === i, () => { P.frame = i; }))), row('Caption', this.phIn = h('input', { value: P.words, maxLength: 48, placeholder: 'Wish you were here', 'aria-label': 'Caption', oninput: (e) => { P.words = e.target.value; } }))];
    put(this.phBar, h('div', { class: 'ph-tabs' }, ['Look', 'Pose', 'Sky', 'Frame', 'Press'].map((k) => h('button', { type: 'button', class: k === tab ? 'on' : '', onclick: () => { P.tab = k; sfx('click'); this.photoBar(); } }, k))), h('div', { class: 'ph-body' }, body),
      h('div', { class: 'ph-row end' }, btn('−', () => this.photoZoom(-1), 'sm'), btn('+', () => this.photoZoom(1), 'sm'), btn('Hide buttons', () => { this.photoBare(true); }, 'sm'), this.canSave() ? btn('Save picture', () => this.photoTake(), 'sm pri') : null, btn('Done', () => this.photoOff(), 'sm')), h('p', { class: 'mut' }, this.canSave() ? 'Drag to move the camera. Scroll or pinch to zoom.' : 'Drag to move the camera, scroll or pinch to zoom. Hide the buttons, then take a screenshot.'));
  },
  canSave: () => document.documentElement.dataset.mode !== 'solo',
  photoShot() { const r = this.g.r, c = document.createElement('canvas'), W = r.over.width, H = r.over.height; c.width = W; c.height = H; const x = c.getContext('2d'); x.imageSmoothingEnabled = false; x.drawImage(r.cv, 0, 0, r.W * r.z, r.H * r.z); x.drawImage(r.over, 0, 0); return c; },
  photoTake() {
    if (!this.canSave()) { this.photoBare(true); return; } const c = this.photoShot(), f = h('div', { class: 'ph-flash' }); this.phBox.append(f); setTimeout(() => f.remove(), 500); sfx('click');
    c.toBlob((b) => { if (!b) { this.toast('The picture could not be saved.', 'bad'); return; } const u = URL.createObjectURL(b), a = h('a', { href: u, download: `hollowstar-${this.g.mapId}-${Date.now()}.png` }); a.click(); setTimeout(() => URL.revokeObjectURL(u), 5000); }, 'image/png');
  },
});
