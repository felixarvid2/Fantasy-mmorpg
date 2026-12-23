// The isometric scene. Everything is drawn into a low-resolution canvas and scaled up by a whole number.
import { A, canvas, monsterSheet, npcSheet, heroSheet } from './assets.js';
import { TERRAIN, LIQUIDS, LIQ0, hash } from '../shared/maps.js';
import { MOBS } from '../shared/monsters.js';
import { Vfx, iso, ell } from './vfx.js';

const CW = 256, CH = 128, TAU = Math.PI * 2;
const NONE = new Set(), HARDS = new Set(['deck', 'deckrust', 'flag', 'plaza', 'chrome', 'grate', 'voidtile'].map((n) => TERRAIN.indexOf(n)));
const GLOW = { lamp: ['#ffd890', 95, 52], lamp_a: ['#9fe8ff', 95, 52], core: ['#8fe8ff', 190, 50], cry_c: ['#6fe0ff', 60, 22], cry_v: ['#c98aff', 70, 28], cry_a: ['#ffc46a', 60, 22], cry_r: ['#ff7da0', 55, 20], cry_big: ['#8fe0ff', 110, 44], gate: ['#7fe8ff', 120, 34], console: ['#6fd8ff', 60, 40], shroom_a: ['#8fffd0', 80, 40], shroom_b: ['#d08aff', 80, 34], spire: ['#c06aff', 90, 46], pillar_v: ['#c98aff', 60, 50], rock_v: ['#ff7a3d', 55, 12], wall_b: ['#6fd8ff', 40, 30], hull: ['#8fdcff', 150, 60], banner: ['#ffcf80', 30, 40] };
const TALL = new Set(['tree_a', 'tree_b', 'tree_c', 'rust_a', 'rust_b', 'pine_a', 'pine_b', 'shroom_a', 'shroom_b', 'house_a', 'house_b', 'stall_a', 'stall_b', 'hull', 'wall_a', 'wall_b', 'wall_c', 'wall_v', 'wreck', 'spire', 'cry_big', 'tent', 'core', 'pillar', 'pillar_v', 'dead']);
const vn = (x, y, s) => { const a = Math.floor(x), b = Math.floor(y), u = x - a, v = y - b; return (hash(a, b, s) * (1 - u) + hash(a + 1, b, s) * u) * (1 - v) + (hash(a, b + 1, s) * (1 - u) + hash(a + 1, b + 1, s) * u) * v; };

export class Renderer {
  constructor(cv, over) {
    this.cv = cv; this.over = over; this.g = cv.getContext('2d', { alpha: false }); this.o = over.getContext('2d'); this.light = canvas(8, 8); this.lg = this.light.getContext('2d'); this.fx = new Vfx(); this.zoomAdj = 0; this.cam = { x: 0, y: 0 }; this.t = 0; this.air = []; this.nums = []; this.chunks = new Map(); this.lightCache = new Map(); this.hits = []; this.resize();
  }
  resize() {
    const dpr = Math.min(4, window.devicePixelRatio || 1), w = this.cv.clientWidth || innerWidth, h = this.cv.clientHeight || innerHeight; this.dpr = dpr;
    this.z = Math.max(1, Math.round((Math.min(w, h) * dpr) / 400) + this.zoomAdj); this.z = Math.max(1, Math.min(this.z, Math.ceil((Math.max(w, h) * dpr) / 330)));
    this.W = Math.ceil((w * dpr) / this.z); this.H = Math.ceil((h * dpr) / this.z); this.cv.width = this.W; this.cv.height = this.H; this.over.width = Math.round(w * dpr); this.over.height = Math.round(h * dpr); this.g.imageSmoothingEnabled = false;
    this.light.width = Math.ceil(this.W / 4); this.light.height = Math.ceil(this.H / 4); this.k = this.z / dpr; // css px per scene px
    this.cv.style.width = `${(this.W * this.z) / dpr}px`; this.cv.style.height = `${(this.H * this.z) / dpr}px`; this.cssW = w; this.cssH = h;
  }
  setMap(m) {
    this.m = m; this.chunks.clear(); this.fx.clear(); this.nums = []; this.air = []; this.snapCam = true; const D = m.def; this.liq = D.kind === 'dungeon' ? 4 : D.kind === 'arena' ? 2 : D.kind === 'town' ? 0 : D.edge ? LIQUIDS.indexOf(D.edge) : LIQUIDS.indexOf(D.liquid[0]);
    this.grid = new Map(); for (const p of m.props) { const k = ((p.y / 6) | 0) * 100 + ((p.x / 6) | 0); (this.grid.get(k) || this.grid.set(k, []).get(k)).push(p); } this.pat = null; this.mini = null;
  }
  toScreen(x, y, z = 0) { const [a, b] = iso(x, y); return [(a - this.cx) * this.k, (b - this.cy - z) * this.k]; } // css px
  toWorld(px, py) { const a = (px / this.k + this.cx) / 32, b = (py / this.k + this.cy) / 16; return [(a + b) / 2, (b - a) / 2]; }

  // ---- ground
  chunk(ix, iy) {
    const key = ix * 1000 + iy; let c = this.chunks.get(key); if (c) { this.chunks.delete(key); this.chunks.set(key, c); return c; } if (this.budget <= 0) return null; this.budget--;
    const { n, g, block } = this.m, cv = canvas(CW, CH), q = cv.getContext('2d'), im = q.createImageData(CW, CH), px = new Uint32Array(im.data.buffer), ids = new Int16Array(CW * (CH + 6)); const S = this.m.def.seed, dungeon = this.m.def.kind === 'dungeon', HARD = this.m.def.kind === 'field' ? NONE : HARDS;
    const tile = (x, y) => g[Math.max(0, Math.min(n - 1, y | 0)) * n + Math.max(0, Math.min(n - 1, x | 0))]; const X0 = ix * CW, Y0 = iy * CH;
    for (let y = -2; y < CH + 4; y++) for (let x = 0; x < CW; x++) {
      const a = (X0 + x) / 32, b = (Y0 + y) / 16, wx = (a + b) / 2, wy = (b - a) / 2; let t = tile(wx, wy);
      if (!HARD.has(t) && !dungeon) { const j = tile(wx + (vn(wx * 3.1, wy * 3.1, S) - 0.5) * 1.1, wy + (vn(wx * 3.1 + 50, wy * 3.1, S) - 0.5) * 1.1); if (!HARD.has(j)) t = j; } ids[(y + 2) * CW + x] = t;
    }
    let wet = false; const mul = (c, k) => (0xff000000 | (Math.min(255, ((c >> 16) & 255) * k) << 16) | (Math.min(255, ((c >> 8) & 255) * k) << 8) | Math.min(255, (c & 255) * k)) >>> 0;
    for (let y = 0; y < CH; y++) for (let x = 0; x < CW; x++) {
      const i = (y + 2) * CW + x, t = ids[i]; if (t >= LIQ0) { wet = true; if (ids[i - CW * 2] < LIQ0 || ids[i - CW] < LIQ0) px[y * CW + x] = this.liq === 4 ? 0x66ff9ac8 : 0x88ffffff; continue; }
      const a = (X0 + x) / 32, b = (Y0 + y) / 16, wx = (a + b) / 2, wy = (b - a) / 2; let c = A.terPix[t][(((Y0 + y) % 128 + 128) % 128) * 256 + (((X0 + x) % 256 + 256) % 256)], k = 1;
      if (ids[i + CW * 4] >= LIQ0) k = 0.5; else if (ids[i + CW * 3] >= LIQ0 || (x < CW - 2 && ids[i + 2] >= LIQ0) || (x > 1 && ids[i - 2] >= LIQ0)) k = 1.18;
      else if (ids[i + CW] !== t || (x < CW - 1 && ids[i + 1] !== t)) k = 0.8; else if (ids[i - CW] !== t) k = 1.1;
      const out = Math.max(-wx, -wy, wx - n, wy - n, 0); if (out) k *= Math.max(0.12, 1 - out * 0.12); k *= 0.94 + vn(wx / 5, wy / 5, S + 77) * 0.13; px[y * CW + x] = k === 1 ? c : mul(c, k);
    }
    q.putImageData(im, 0, 0); q.globalCompositeOperation = 'source-atop'; // baked contact shadows
    const [wx, wy] = [((X0 + 128) / 32 + (Y0 + 64) / 16) / 2, ((Y0 + 64) / 16 - (X0 + 128) / 32) / 2];
    for (const p of this.m.props) if (Math.abs(p.x - wx) < 11 && Math.abs(p.y - wy) < 11) { const f = A.props[p.k]; if (!f || f[3] < 26) continue; const [sx, sy] = iso(p.x, p.y), r = p.r ? p.r * 50 + 24 : /^wall/.test(p.k) ? 40 : Math.min(34, f[2] * 0.42); q.save(); q.translate(sx - X0 + (p.r ? 10 : 5), sy - Y0 + 2); q.scale(1, 0.5); const G = q.createRadialGradient(0, 0, r * 0.2, 0, 0, r); G.addColorStop(0, 'rgba(14,10,40,.5)'); G.addColorStop(1, 'rgba(14,10,40,0)'); q.fillStyle = G; q.fillRect(-r, -r, r * 2, r * 2); q.restore(); }
    c = { cv, wet }; this.chunks.set(key, c); if (this.chunks.size > 150) this.chunks.delete(this.chunks.keys().next().value); return c;
  }
  ground() {
    const g = this.g, L = A.liq, fr = Math.floor(this.t * 5) % 4; const ox = ((this.cx % 256) + 256) % 256, oy = ((this.cy % 128) + 128) % 128;
    for (let y = -oy; y < this.H; y += 128) for (let x = -ox; x < this.W; x += 256) g.drawImage(L, fr * 256, this.liq * 128, 256, 128, x, y, 256, 128);
    this.budget = this.snapCam ? 99 : 2; const x0 = Math.floor(this.cx / CW), y0 = Math.floor(this.cy / CH), x1 = Math.floor((this.cx + this.W) / CW), y1 = Math.floor((this.cy + this.H) / CH);
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { const c = this.chunk(x, y); if (c) g.drawImage(c.cv, x * CW - this.cx, y * CH - this.cy); }
    if (this.budget > 0 && !this.snapCam) { const d = [[-1, 0], [1, 0], [0, -1], [0, 1]][Math.floor(this.t * 9) % 4]; const X = d[0] < 0 ? x0 - 1 : d[0] ? x1 + 1 : x0 + Math.floor(Math.random() * (x1 - x0 + 1)), Y = d[1] < 0 ? y0 - 1 : d[1] ? y1 + 1 : y0 + Math.floor(Math.random() * (y1 - y0 + 1)); this.budget = 1; this.chunk(X, Y); }
  }
  // ---- sprites
  sheetOf(e) { return e.k === 'p' ? heroSheet(e.l, e.tr, e.sx, e.h, e.dy) : e.k === 'n' ? npcSheet(e.s) : monsterSheet(e.k === 's' ? e.s : e.m); }
  frameOf(e, s) {
    const t = this.t - (e.at || 0), D = s.meta.anims; let a = e.anim || 'idle', i = 0; if (!D[a]) a = 'idle'; const n = D[a];
    if (a === 'attack') i = Math.min(n - 1, Math.floor((t / (e.dur || 0.5)) * n)); else if (a === 'dead') i = Math.min(n - 1, Math.floor(t * 5)); else if (a === 'walk') i = Math.floor(((e.dist || 0) * (e.k === 'p' ? 3.1 : 2.6)) % n); else i = Math.floor((this.t + (e.i % 7) * 0.13) * (a === 'cast' ? 6 : 4)) % n;
    return s.meta.frames[`${a}${e.d}${i}`] || s.meta.frames[`idle${e.d}0`];
  }
  drawEnt(e) {
    const g = this.g, [sx, sy] = iso(e.x, e.y), X = Math.round(sx - this.cx), Y = Math.round(sy - this.cy); if (X < -160 || X > this.W + 160 || Y < -80 || Y > this.H + 200) return;
    if (e.k === 'd') return this.drawDrop(e, X, Y); const s = this.sheetOf(e), M = e.k === 'm' ? MOBS[e.m] : null, big = M ? (M.boss ? 34 : { S: 11, M: 15, L: 22 }[M.size] || 15) : 13; const alpha = (e.fade ?? 1) * (e.hid ? 0.4 : 1);
    if (e.i === this.target) { g.strokeStyle = M ? '#ff5a72' : '#7fe8ff'; g.lineWidth = 2; const r = big + 7 + Math.sin(this.t * 6) * 1.5; ell(g, X, Y, r, r / 2); g.stroke(); g.strokeStyle = 'rgba(255,255,255,.8)'; g.setLineDash([4, 6]); g.lineDashOffset = this.t * 14; g.stroke(); g.setLineDash([]); }
    g.globalAlpha = 0.32 * alpha; g.fillStyle = '#0e0a28'; ell(g, X, Y, big, big / 2); g.fill(); g.globalAlpha = alpha;
    if (e.k === 'p' && e.pt && e.pt === this.party && e.i !== this.me) { g.strokeStyle = '#7df0b0'; g.lineWidth = 1; ell(g, X, Y, 15, 7.5); g.stroke(); }
    if (!s) return; const f = this.frameOf(e, s); if (!f) return; let dx = X + f[4], dy = Y + f[5]; if (e.shakeT > 0) dx += Math.round(Math.sin(e.shakeT * 60) * 2); if (e.scale && e.scale !== 1) { g.drawImage(s.img, f[0], f[1], f[2], f[3], X + f[4] * e.scale, Y + f[5] * e.scale, f[2] * e.scale, f[3] * e.scale); } else g.drawImage(s.img, f[0], f[1], f[2], f[3], dx, dy, f[2], f[3]);
    e.top = -(s.meta.frames[`idle${e.d}0`] || f)[5]; // height above the feet, for names and bars
    if (e.flash > 0 || (e.st && e.st.length)) { const tint = e.flash > 0 ? 'rgba(255,255,255,.75)' : { freeze: 'rgba(110,210,255,.6)', stun: 'rgba(255,240,120,.3)', burn: 'rgba(255,110,40,.4)', poison: 'rgba(130,220,60,.4)', slow: 'rgba(90,140,255,.35)', root: 'rgba(150,80,220,.4)', blind: 'rgba(20,10,40,.45)', silence: 'rgba(160,160,190,.4)' }[e.st[0]]; if (tint) this.tint(s, f, dx, dy, tint); }
    g.globalAlpha = 1; this.hits.push([e, dx, dy, f[2], f[3]]);
    if (e.st && e.st.includes('stun')) for (let i = 0; i < 3; i++) { const a = this.t * 5 + (i * TAU) / 3; g.fillStyle = '#ffe66b'; g.fillRect(Math.round(X + Math.cos(a) * 11), Math.round(Y - e.top - 4 + Math.sin(a) * 4), 3, 3); }
    if (e.bf && e.bf.length && Math.random() < 0.08) this.fx.rise(e.x, e.y, 0.4, { paragon: 'gold', ascension: 'light', umbral: 'void', overclock: 'fire', exoframe: 'gold', aegis: 'cyan', haste: 'heal', blessing: 'light', runeblade: 'light', windstep: 'heal', timewarp: 'void', hunterspact: 'heal' }[e.bf[e.bf.length - 1]] || 'cyan', 1);
    if (M && ['fire', 'light', 'volt', 'void'].includes(M.el)) this.lights.push([X, Y - e.top / 2, M.boss ? 130 : 46, { fire: '#ff9a50', light: '#fff0b0', volt: '#ffe97a', void: '#b070ff' }[M.el]]);
  }
  tint(s, f, x, y, col) { if (!this.tc) { this.tc = canvas(256, 256); this.tg = this.tc.getContext('2d'); } const g = this.tg, w = Math.min(256, f[2]), h = Math.min(256, f[3]); g.globalCompositeOperation = 'copy'; g.drawImage(s.img, f[0], f[1], w, h, 0, 0, w, h); g.globalCompositeOperation = 'source-in'; g.fillStyle = col; g.fillRect(0, 0, w, h); this.g.drawImage(this.tc, 0, 0, w, h, x, y, w, h); }
  drawDrop(e, X, Y) {
    const g = this.g, t = this.t - e.at, b = t < 0.4 ? Math.sin((t / 0.4) * Math.PI) * 26 : Math.abs(Math.sin(this.t * 2 + e.i)) * 2, p = A.icons.i[e.icon]; g.globalAlpha = 0.3; g.fillStyle = '#0e0a28'; ell(g, X, Y, 9, 4); g.fill(); g.globalAlpha = 1; if (e.rare) { g.globalAlpha = 0.35 + Math.sin(this.t * 4) * 0.1; g.fillStyle = e.rare; g.fillRect(X - 3, Y - 90, 6, 90); g.fillRect(X - 1, Y - 110, 2, 110); g.globalAlpha = 1; this.lights.push([X, Y - 10, 50, e.rare]); }
    if (p) g.drawImage(A.iconImg, p[0] * 40, p[1] * 40, 40, 40, X - 12, Math.round(Y - 22 - b), 24, 24); this.hits.push([e, X - 13, Y - 24, 26, 28]);
  }
  drawProp(p, focus) {
    const f = A.props[p.k]; if (!f) return; const [sx, sy] = iso(p.x, p.y), X = Math.round(sx - this.cx), Y = Math.round(sy - this.cy), x = X + f[4], y = Y + f[5]; if (x > this.W || y > this.H || x + f[2] < 0 || y + f[3] < 0) return; const g = this.g;
    if (focus && TALL.has(p.k)) { let hide = false; for (const q of this.see) if (p.x + p.y > q[2] && q[0] > x + 2 && q[0] < x + f[2] - 2 && q[1] > y - 4 && q[1] < y + f[3] - 8) { hide = true; break; } p.a = (p.a ?? 1) + ((hide ? 0.4 : 1) - (p.a ?? 1)) * 0.15; g.globalAlpha = p.a; }
    g.drawImage(A.propImg, f[0], f[1], f[2], f[3], x, y, f[2], f[3]); g.globalAlpha = 1; const G = GLOW[p.k]; if (G) this.lights.push([X, Y - G[2], G[1] * (0.94 + Math.sin(this.t * 3 + p.x * 7) * 0.06), G[0]]);
    if (p.portal) { const n = 9; for (let i = 0; i < n; i++) { const a = this.t * 1.6 + (i * TAU) / n, r = 20; g.fillStyle = i % 2 ? '#c5f7ff' : '#58d4f0'; g.fillRect(Math.round(X + Math.cos(a) * r), Math.round(Y - 34 + Math.sin(a) * r * 1.1), 3, 3); } g.globalAlpha = 0.35; g.fillStyle = '#7fe8ff'; ell(g, X, Y - 34, 17, 20); g.fill(); g.globalAlpha = 1; }
    if (p.k === 'core') { const h = Math.sin(this.t * 1.4) * 3; g.globalAlpha = 0.5; g.fillStyle = '#d8fbff'; for (let i = 0; i < 6; i++) { const a = this.t * 0.9 + i; g.fillRect(Math.round(X + Math.cos(a) * 32), Math.round(Y - 60 + h + Math.sin(a) * 14 + i * 3), 2, 2); } g.globalAlpha = 1; }
  }
  // ---- numbers
  num(e, text, col, big) { if (this.nums.length < 90) this.nums.push({ x: e.x, y: e.y, z: (e.top || 40) + 4, text: String(text), col, big, t: 0, vx: (Math.random() - 0.5) * 34 }); }
  drawNums(dt) { // crisp, on the overlay
    const o = this.o, d = this.dpr; this.nums = this.nums.filter((n) => (n.t += dt) < 0.95); o.textAlign = 'center'; o.lineJoin = 'round';
    for (const n of this.nums) { const f = n.t / 0.95, up = Math.sin(Math.min(1, f * 1.5) * Math.PI * 0.62) * 34, [x, y] = this.toScreen(n.x, n.y, n.z + up), s = (n.big ? 30 : 20) * (f < 0.12 ? 1.7 - f * 5.8 : 1); o.globalAlpha = f > 0.7 ? (1 - f) / 0.3 : 1; o.font = `700 ${s * d}px "Chakra Petch", sans-serif`; o.lineWidth = 5 * d; o.strokeStyle = '#1c1034'; const X = (x + n.vx * f * this.k) * d; o.strokeText(n.text, X, y * d); o.fillStyle = n.col; o.fillText(n.text, X, y * d); } o.globalAlpha = 1;
  }
  // ---- light and weather
  glow(col) { let c = this.lightCache.get(col); if (!c) { c = canvas(64, 64); const g = c.getContext('2d'), G = g.createRadialGradient(32, 32, 2, 32, 32, 32); G.addColorStop(0, col); G.addColorStop(0.4, `${col}88`); G.addColorStop(1, `${col}00`); g.fillStyle = G; g.fillRect(0, 0, 64, 64); this.lightCache.set(col, c); } return c; }
  lighting() {
    const a = this.m.def.ambient, dark = 1 - Math.min(1, (a[0] + a[1] + a[2]) / 3), g = this.g, l = this.lg, W = this.light.width, H = this.light.height;
    if (dark > 0.03) { l.globalCompositeOperation = 'source-over'; l.globalAlpha = 1; l.fillStyle = `rgb(${a.map((v) => Math.min(255, Math.round(v * 255))).join()})`; l.fillRect(0, 0, W, H); l.globalCompositeOperation = 'lighter'; for (const [x, y, r, c] of this.lights) { l.globalAlpha = 0.35 + dark; const R = r / 4; l.drawImage(this.glow(c), x / 4 - R, y / 4 - R, R * 2, R * 2); } g.globalCompositeOperation = 'multiply'; g.imageSmoothingEnabled = true; g.drawImage(this.light, 0, 0, W * 4, H * 4); g.imageSmoothingEnabled = false; g.globalCompositeOperation = 'source-over'; }
    g.globalCompositeOperation = 'lighter'; g.globalAlpha = 0.12 + dark * 0.22; for (const [x, y, r, c] of this.lights) { const R = r * 0.5; g.drawImage(this.glow(c), x - R, y - R, R * 2, R * 2); } g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
  }
  weather(dt) {
    const k = this.m.def.air, W = this.W, H = this.H, n = { motes: 24, leaves: 16, spores: 42, sand: 46, sparks: 14, snow: 90, embers: 44, stars: 40, void: 40 }[k] || 0, C = { motes: ['#fff6c4', '#c8fff0'], leaves: ['#e08a4a', '#c25a3a'], spores: ['#9fffd8', '#d6a8ff'], sand: ['#ffe9c0', '#f0cf98'], sparks: ['#ffe08a', '#8fe0ff'], snow: ['#ffffff', '#dff2ff'], embers: ['#ffb45a', '#ff6b3d'], stars: ['#ffffff', '#b8c8ff'], void: ['#c98aff', '#7a4ae0'] }[k];
    while (this.air.length < n) this.air.push({ x: Math.random() * W, y: Math.random() * H, p: Math.random() * 9, s: 0.4 + Math.random() * 0.8 }); const g = this.g, dx = this.dcx || 0, dy = this.dcy || 0;
    for (const p of this.air) { const s = p.s, w = Math.sin(this.t * 1.3 + p.p); let vx = 0, vy = 0; if (k === 'snow') { vx = 10 + w * 14; vy = 38; } else if (k === 'leaves') { vx = 18 + w * 26; vy = 22; } else if (k === 'sand') { vx = 130; vy = 12 + w * 8; } else if (k === 'embers' || k === 'void') { vx = w * 14; vy = -26; } else { vx = w * 9; vy = Math.cos(this.t + p.p) * 6 - 3; } p.x = (((p.x + vx * s * dt - dx * s) % W) + W) % W; p.y = (((p.y + vy * s * dt - dy * s) % H) + H) % H; g.globalAlpha = k === 'snow' || k === 'leaves' ? 0.9 : k === 'sand' ? 0.35 : 0.35 + 0.5 * Math.abs(Math.sin(this.t * 1.7 + p.p)); g.fillStyle = C[p.p > 4.5 ? 1 : 0]; const z = s > 0.85 ? 2 : 1; g.fillRect(p.x | 0, p.y | 0, k === 'sand' ? 7 : z, z); } g.globalAlpha = 1;
  }
  // ---- one frame. st: { ents: Map, me, target, party, focus }
  frame(dt, st) {
    this.t += dt; if (!this.m) return; const g = this.g, f = st.focus; this.target = st.target; this.me = st.me; this.party = st.party; this.lights = []; this.hits = [];
    const [tx, ty] = iso(f.x, f.y), px = this.cx, py = this.cy; if (this.snapCam) { this.cam.x = tx; this.cam.y = ty; } else { const k = 1 - Math.pow(0.0004, dt); this.cam.x += (tx - this.cam.x) * k; this.cam.y += (ty - this.cam.y) * k; }
    const sh = this.fx.shake; this.cx = Math.round(this.cam.x - this.W / 2 + (sh ? (Math.random() - 0.5) * sh : 0)); this.cy = Math.round(this.cam.y - this.H / 2 - 18 + (st.shiftY || 0) + (sh ? (Math.random() - 0.5) * sh : 0)); this.dcx = this.snapCam ? 0 : this.cx - px; this.dcy = this.snapCam ? 0 : this.cy - py;
    this.ground(); this.snapCam = false; this.fx.update(dt, (id) => st.ents.get(id)); this.fx.drawFloor(g, this.cx, this.cy); if (st.under) st.under(g, this);
    const list = [], R = (this.W / 32 + this.H / 16) / 4 + 6, [cx, cy] = this.toWorld(this.cssW / 2, this.cssH / 2); for (let j = Math.floor((cy - R) / 6); j <= (cy + R) / 6; j++) for (let i = Math.floor((cx - R) / 6); i <= (cx + R) / 6; i++) { const c = this.grid.get(j * 100 + i); if (c) for (const p of c) list.push(p); }
    for (const e of st.ents.values()) list.push(e); for (const p of list) p.zz = p.x + p.y + (p.k === 'd' ? -0.2 : 0) + (p.anim === 'dead' ? -0.3 : 0); list.sort((a, b) => a.zz - b.zz); this.see = []; // screen points that tall props must not hide
    for (const e of st.ents.values()) if (e.k !== 's' && !e.gone && Math.abs(e.x - f.x) < 9 && Math.abs(e.y - f.y) < 9) { const [a, b] = iso(e.x, e.y); this.see.push([a - this.cx, b - this.cy - (e.k === 'd' ? 6 : 20), e.x + e.y]); }
    for (const p of list) if (p.i) this.drawEnt(p); else this.drawProp(p, st.noFade ? null : f);
    this.fx.draw(g, this.cx, this.cy, this.lights); this.lighting(); this.weather(dt); this.o.clearRect(0, 0, this.over.width, this.over.height); if (st.labels) this.labels(st); this.drawNums(dt);
  }
  // ---- crisp text on the overlay canvas
  text(s, x, y, col, size = 12, w = 700) { const o = this.o; o.font = `${w} ${size * this.dpr}px "Chakra Petch", sans-serif`; o.textAlign = 'center'; o.lineJoin = 'round'; o.lineWidth = 3.4 * this.dpr; o.strokeStyle = 'rgba(22,16,48,.9)'; o.strokeText(s, x * this.dpr, y * this.dpr); o.fillStyle = col; o.fillText(s, x * this.dpr, y * this.dpr); }
  bar(x, y, w, f, col, h = 4) { const o = this.o, d = this.dpr; o.fillStyle = 'rgba(22,16,48,.9)'; o.fillRect((x - w / 2 - 1) * d, (y - 1) * d, (w + 2) * d, (h + 2) * d); o.fillStyle = col; o.fillRect((x - w / 2) * d, y * d, w * Math.max(0, Math.min(1, f)) * d, h * d); }
  labels(st) {
    for (const e of st.ents.values()) {
      if (e.fade != null && e.fade < 0.6) continue; const [x, y] = this.toScreen(e.x, e.y), top = y - (e.top || 40) * this.k; if (x < -80 || x > this.cssW + 80 || y < -20 || top > this.cssH + 40) continue; const hov = st.hover === e.i || st.target === e.i;
      if (e.k === 'm') { const M = MOBS[e.m]; if (e.anim === 'dead') continue; if (hov || M.boss) this.text(`${M.name}  Lv ${M.level}`, x, y + 17, M.boss ? '#ffb0ea' : M.level > st.level + 5 ? '#ff9a8a' : M.level < st.level - 8 ? '#b9c2d6' : '#ffffff', M.boss ? 14 : 12); if (e.hp < e.mx || hov) this.bar(x, y + 22, M.boss ? 90 : 42, e.hp / e.mx, '#ff5a72'); }
      else if (e.k === 'n') { this.text(e.n, x, y + 17, '#ffe9a8', 12); const q = st.marks && st.marks[e.npc]; if (q) { const b = Math.sin(this.t * 4) * 3; this.text(q, x, top - 8 + b, q === '?' ? '#8dff9a' : '#ffd54a', 30); } }
      else if (e.k === 'p') { const own = e.i === st.me; this.text(e.n, x, y + 17, own ? '#ffffff' : e.pt && e.pt === st.party ? '#9dffc4' : '#cfe8ff', 12); if (own || e.hp < e.mx || (e.pt && e.pt === st.party)) this.bar(x, y + 22, 40, e.hp / e.mx, own ? '#5fe08a' : '#7fd4ff'); if (own && st.sp != null) this.bar(x, y + 27, 40, st.sp, '#5f9bff', 3); }
      else if (e.k === 's') this.bar(x, y + 8, 34, e.hp / e.mx, '#ffc04a', 3); else if (e.k === 'd' && hov) this.text(e.label, x, y - 30 * this.k, e.rare || '#ffffff', 12);
      if (e.cast) { const f = (this.t - e.cast.t) / e.cast.d; if (f >= 1) e.cast = null; else { this.bar(x, top - 10, 54, f, '#8dffb0', 5); this.text(e.cast.n, x, top - 15, '#e9fff0', 11); } }
      if (e.say) { if (this.t > e.say.t) e.say = null; else this.bubble(e.say.m, x, top - (e.cast ? 34 : 14)); } if (e.emo) { if (this.t > e.emo.t) e.emo = null; else { const o = this.o, d = this.dpr; o.font = `${30 * d}px sans-serif`; o.textAlign = 'center'; o.fillStyle = '#fff'; o.fillText(e.emo.m, x * d, (top - 10 - Math.min(8, (this.t - e.emo.s) * 60)) * d); } }
    }
  }
  bubble(m, x, y) { const o = this.o, d = this.dpr; o.font = `500 ${13 * d}px "Chakra Petch", sans-serif`; o.textAlign = 'center'; const words = m.split(' '), lines = ['']; for (const w of words) { const t = `${lines[lines.length - 1]} ${w}`.trim(); if (o.measureText(t).width > 190 * d && lines[lines.length - 1]) lines.push(w); else lines[lines.length - 1] = t; } lines.length = Math.min(4, lines.length); const W = Math.max(...lines.map((l) => o.measureText(l).width)) + 16 * d, H = lines.length * 16 * d + 10 * d, X = x * d - W / 2, Y = y * d - H - 6 * d; o.fillStyle = '#f4f1e8'; o.strokeStyle = '#242748'; o.lineWidth = 1.5 * d; o.beginPath(); o.roundRect(X, Y, W, H, 6 * d); o.fill(); o.stroke(); o.beginPath(); o.moveTo(x * d - 5 * d, Y + H - 1); o.lineTo(x * d, Y + H + 6 * d); o.lineTo(x * d + 5 * d, Y + H - 1); o.fill(); o.fillStyle = '#242748'; lines.forEach((l, i) => o.fillText(l, x * d, Y + (17 + i * 16) * d)); }
  pick(px, py, filter) { const x = px / this.k, y = py / this.k; for (let i = this.hits.length - 1; i >= 0; i--) { const [e, hx, hy, w, h] = this.hits[i], pad = filter && filter.touch ? 10 : 3; if (x >= hx - pad && x <= hx + w + pad && y >= hy - pad && y <= hy + h + pad && (!filter || !filter.ok || filter.ok(e))) return e; } return null; }
  minimap(size) { // a top view rotated 45 degrees, matching the screen
    if (this.mini && this.mini.width === size) return this.mini; const c = canvas(size, size), g = c.getContext('2d'), { n, g: G, block } = this.m, col = A.terPix.map((p) => { let r = 0, q = 0, b = 0; for (let i = 0; i < p.length; i += 97) { r += p[i] & 255; q += (p[i] >> 8) & 255; b += (p[i] >> 16) & 255; } const k = p.length / 97; return [r / k, q / k, b / k]; }), LC = [[70, 140, 200], [90, 130, 80], [240, 110, 40], [60, 200, 190], [30, 16, 60]]; const s = size / n / 1.42;
    g.translate(size / 2, size / 2); g.scale(1, 1); g.rotate(Math.PI / 4); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const t = G[y * n + x], v = t >= LIQ0 ? LC[t - LIQ0] : col[t], k = t >= LIQ0 ? 0.8 : block[y * n + x] ? 0.6 : 1.05; g.fillStyle = `rgb(${v.map((q) => Math.min(255, q * k) | 0).join()})`; g.fillRect((x - n / 2) * s - 0.3, (y - n / 2) * s - 0.3, s + 0.6, s + 0.6); } return (this.mini = c);
  }
  miniPos(x, y, size) { const n = this.m.n, s = size / n / 1.42, a = (x - n / 2) * s, b = (y - n / 2) * s, r = Math.SQRT1_2; return [size / 2 + (a - b) * r, size / 2 + (a + b) * r]; }
}
