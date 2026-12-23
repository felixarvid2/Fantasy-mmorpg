// The isometric scene. Everything is drawn into a low-resolution canvas and scaled up by a whole number.
import { A, canvas, monsterSheet, npcSheet, heroSheet } from './assets.js';
import { TERRAIN, LIQUIDS, LIQ0, hash } from '../shared/maps.js';
import { sky } from '../shared/sky.js';
import { MOBS } from '../shared/monsters.js';
import { Vfx, iso, ell } from './vfx.js';

const CW = 256, CH = 128, TAU = Math.PI * 2;
const NONE = new Set(), HARDS = new Set(['deck', 'deckrust', 'flag', 'plaza', 'chrome', 'grate', 'voidtile', 'marble', 'brickf', 'boards'].map((n) => TERRAIN.indexOf(n)));
const GRASSY = new Set(['meadow', 'moss', 'rustgrass', 'bog', 'azure', 'litter'].map((n) => TERRAIN.indexOf(n)));
// light sources: [colour, radius, height, only at night]
const GLOW = {
  lamp: ['#9fe8ff', 105, 52], lamp_a: ['#ffd890', 105, 52], core: ['#8fe8ff', 190, 50], cry_c: ['#6fe0ff', 60, 22], cry_v: ['#c98aff', 70, 28], cry_a: ['#ffc46a', 60, 22], cry_r: ['#ff7da0', 55, 20], cry_big: ['#8fe0ff', 110, 44], gate: ['#7fe8ff', 120, 34], console: ['#6fd8ff', 60, 40],
  shroom_a: ['#8fffd0', 80, 40], shroom_b: ['#d08aff', 80, 34], spire: ['#c06aff', 90, 46], pillar: ['#8fe8ff', 50, 50], pillar_v: ['#c98aff', 60, 50], rock_v: ['#ff7a3d', 55, 12], wall_b: ['#6fd8ff', 40, 30], hull: ['#8fdcff', 150, 60], banner: ['#ffcf80', 30, 40], barrel: ['#c8ff7a', 26, 20],
  house_a: ['#ffc060', 120, 34, 1], house_b: ['#ffc060', 120, 34, 1], house_c: ['#8fe8ff', 130, 50, 1], house_d: ['#ffc060', 130, 50, 1], house_e: ['#d8a0ff', 120, 34, 1], tower_a: ['#8fe8ff', 110, 130, 1], tower_b: ['#c98aff', 110, 150, 1], lighthouse: ['#ffe090', 240, 170], observatory: ['#8fe8ff', 120, 80], greenhouse: ['#a8ffb0', 120, 40], airship: ['#ffc060', 110, 80, 1], clock: ['#ffd080', 100, 90, 1],
  arch: ['#8fe8ff', 60, 60], fountain: ['#9fe8ff', 100, 30], forge: ['#ff9a4a', 100, 24], brazier: ['#ffb050', 120, 38], brazier_v: ['#c98aff', 120, 38], altar: ['#c98aff', 80, 34], obelisk: ['#7fe8ff', 60, 40], obelisk_v: ['#c98aff', 60, 40], tank: ['#b0ff8a', 80, 34], tank_v: ['#c98aff', 80, 34], rack: ['#7fe8ff', 44, 30], holo: ['#7fe8ff', 90, 40], holo_a: ['#ff8ab0', 90, 40], monolith: ['#c98aff', 80, 20],
  stalag_g: ['#7fe8ff', 50, 12], shroomring: ['#8fffe0', 60, 10], wall_r2: ['#7fffe8', 60, 26], wall_r3: ['#c98aff', 60, 26], wall_g2: ['#ffc060', 54, 34], wall_d2: ['#d8a0ff', 60, 34], eggs: ['#c98aff', 46, 12], fern_g: ['#7fe8ff', 44, 10], coral_a: ['#ff9a80', 34, 20], coral_b: ['#d8a0ff', 44, 20], meltclock: ['#ffe0a0', 30, 30], asteroid: ['#c98aff', 60, 44], door_a: ['#ffc060', 60, 50], door_b: ['#7fe8ff', 60, 50], tomb: ['#7fe8ff', 30, 24], workbench: ['#7fe8ff', 44, 34],
  ore_a: ['#ffc060', 44, 16], ore_b: ['#b0ff8a', 44, 16], ore_c: ['#7fe8ff', 44, 16], ore_d: ['#c98aff', 44, 16], herb_b: ['#7fe8ff', 30, 14], herb_c: ['#c98aff', 30, 14], f_circle: ['#c98aff', 60, 0], f_circlec: ['#7fe8ff', 60, 0], f_crackl: ['#ff9a4a', 50, 0], f_crackv: ['#c98aff', 40, 0], dream_a: ['#d8a0ff', 60, 60], chest: ['#ffd870', 40, 14],
};
const TALL = new Set(('tree_a tree_b tree_c rust_a rust_b pine_a pine_b shroom_a shroom_b house_a house_b house_c house_d house_e tower_a tower_b lighthouse observatory greenhouse airship clock arch statue obelisk obelisk_v monolith stall_a stall_b hull wall_a wall_b wall_c wall_v wall_r wall_r2 wall_r3 wall_g wall_g2 wall_g3 wall_d wall_d2 wreck shipwreck spire cry_big tent core pillar pillar_v dead palm palm_b jungle_a jungle_b blossom_a blossom_b dream_a door_a door_b stairs tank tank_v rack gears antenna').split(' '));
const SWAY = { tree_a: 1, tree_b: 1, tree_c: 1, rust_a: 1, rust_b: 1, pine_a: 0.7, pine_b: 0.7, palm: 1.4, palm_b: 1.4, jungle_a: 0.6, jungle_b: 0.6, blossom_a: 1.1, blossom_b: 1.1, dream_a: 1.2, dead: 0.5, grass_a: 7, grass_b: 7, reed: 8, dry: 7, flower_c: 5, flower_r: 5, flower_v: 5, fern: 4, fern_g: 4, bigleaf: 3, bush_a: 1.6, bush_b: 1.6, herb_a: 4, herb_b: 4, herb_c: 4, banner: 1.5 };
// how land meets each liquid: cliff height in px, cliff colours top to bottom, foam colour, whether it mirrors
const SHORE = {
  water: [9, [140, 104, 74], [70, 52, 58], '255,255,255', 1], swamp: [6, [92, 84, 52], [44, 46, 40], '190,230,150', 1], lava: [15, [92, 66, 62], [150, 44, 26], '255,214,120', 0], coolant: [10, [120, 128, 150], [50, 64, 92], '220,255,250', 1],
  void: [44, [112, 88, 150], [34, 20, 66], '200,140,255', 0], sea: [10, [190, 160, 112], [98, 82, 80], '255,255,255', 1], clouds: [58, [176, 164, 172], [96, 104, 150], '255,255,255', 0],
};
const vn = (x, y, s) => { const a = Math.floor(x), b = Math.floor(y), u = x - a, v = y - b; return (hash(a, b, s) * (1 - u) + hash(a + 1, b, s) * u) * (1 - v) + (hash(a, b + 1, s) * (1 - u) + hash(a + 1, b + 1, s) * u) * v; };

export class Renderer {
  constructor(cv, over) {
    this.cv = cv; this.over = over; this.g = cv.getContext('2d', { alpha: false }); this.o = over.getContext('2d'); this.light = canvas(8, 8); this.hq = true; this.shc = canvas(8, 8); this.shg = this.shc.getContext('2d'); this.blo = canvas(8, 8); this.blg = this.blo.getContext('2d'); this.clock = 400; this.sky = sky(0.4); this.lg = this.light.getContext('2d'); this.fx = new Vfx(); this.zoomAdj = 0; this.cam = { x: 0, y: 0 }; this.t = 0; this.air = []; this.nums = []; this.chunks = new Map(); this.lightCache = new Map(); this.hits = []; this.resize();
  }
  resize() {
    const dpr = Math.min(4, window.devicePixelRatio || 1), w = this.cv.clientWidth || innerWidth, h = this.cv.clientHeight || innerHeight; this.dpr = dpr;
    this.z = Math.max(1, Math.round((Math.min(w, h) * dpr) / 400) + this.zoomAdj); this.z = Math.max(1, Math.min(this.z, Math.ceil((Math.max(w, h) * dpr) / 330)));
    this.W = Math.ceil((w * dpr) / this.z); this.H = Math.ceil((h * dpr) / this.z); this.cv.width = this.W; this.cv.height = this.H; this.over.width = Math.round(w * dpr); this.over.height = Math.round(h * dpr); this.g.imageSmoothingEnabled = false;
    this.light.width = Math.ceil(this.W / 4); this.light.height = Math.ceil(this.H / 4); this.shc.width = this.W; this.shc.height = this.H; this.blo.width = Math.ceil(this.W / 4); this.blo.height = Math.ceil(this.H / 4); this.k = this.z / dpr; // css px per scene px
    this.cv.style.width = `${(this.W * this.z) / dpr}px`; this.cv.style.height = `${(this.H * this.z) / dpr}px`; this.cssW = w; this.cssH = h;
  }
  setMap(m) {
    this.m = m; this.chunks.clear(); this.fx.clear(); this.nums = []; this.air = []; this.snapCam = true; const D = m.def; this.liq = LIQUIDS.indexOf(D.sea || (D.kind === 'dungeon' ? 'void' : D.kind === 'arena' ? 'lava' : D.edge || (D.liquid ? D.liquid[0] : 'water'))); this.shore = SHORE[LIQUIDS[this.liq]];
    this.grid = new Map(); for (const p of m.props) { const k = ((p.y / 6) | 0) * 100 + ((p.x / 6) | 0); (this.grid.get(k) || this.grid.set(k, []).get(k)).push(p); } this.mini = null; this.wetAt = (x, y) => { const n = m.n; for (let i = 0; i < 4; i++) for (const [a, b] of [[i, i], [i, i + 1], [i + 1, i]]) { const X = (x + a) | 0, Y = (y + b) | 0; if (X >= 0 && Y >= 0 && X < n && Y < n && m.g[Y * n + X] >= LIQ0) return true; } return false; }; for (const p of m.props) { p.wet = this.wetAt(p.x, p.y); p.a = 1; }
  }
  toScreen(x, y, z = 0) { const [a, b] = iso(x, y); return [(a - this.cx) * this.k, (b - this.cy - z) * this.k]; } // css px
  toWorld(px, py) { const a = (px / this.k + this.cx) / 32, b = (py / this.k + this.cy) / 16; return [(a + b) / 2, (b - a) / 2]; }

  // ---- ground
  chunk(ix, iy) {
    const key = ix * 1000 + iy; let c = this.chunks.get(key); if (c) { this.chunks.delete(key); this.chunks.set(key, c); return c; } if (this.budget <= 0) return null; this.budget--;
    const { n, g } = this.m, D = this.m.def, cv = canvas(CW, CH), q = cv.getContext('2d'), im = q.createImageData(CW, CH), px = new Uint32Array(im.data.buffer), S = D.seed, dungeon = D.kind === 'dungeon', HARD = D.kind === 'field' ? NONE : HARDS;
    const tile = (x, y) => g[Math.max(0, Math.min(n - 1, y | 0)) * n + Math.max(0, Math.min(n - 1, x | 0))], X0 = ix * CW, Y0 = iy * CH, w0 = (X0 / 32 + Y0 / 16) / 2, v0 = (Y0 / 16 - X0 / 32) / 2;
    let near = false; for (let y = Math.floor(v0) - 6; y <= v0 + 6 && !near; y++) for (let x = Math.floor(w0) - 4; x <= w0 + 10; x++) if (tile(x, y) >= LIQ0) { near = true; break; }
    const [CLIFF, TOP, BOT, FOAM] = this.shore, MY = near ? CLIFF + 8 : 6, MX = near ? 10 : 2, SW = CW + MX * 2, SH = CH + MY + 12, ids = new Int16Array(SW * SH);
    for (let y = 0; y < SH; y++) for (let x = 0; x < SW; x++) {
      const a = (X0 + x - MX) / 32, b = (Y0 + y - MY) / 16, wx = (a + b) / 2, wy = (b - a) / 2; let t = tile(wx, wy);
      if (!HARD.has(t) && !dungeon) { const j = tile(wx + (vn(wx * 3.1, wy * 3.1, S) - 0.5) * 1.1, wy + (vn(wx * 3.1 + 50, wy * 3.1, S) - 0.5) * 1.1); if (!HARD.has(j)) t = j; } ids[y * SW + x] = t;
    }
    let wet = false, dist = null, foam = null; const mul = (c, k) => (0xff000000 | (Math.min(255, ((c >> 16) & 255) * k) << 16) | (Math.min(255, ((c >> 8) & 255) * k) << 8) | Math.min(255, (c & 255) * k)) >>> 0;
    if (near) { // distance from every liquid pixel to the closest land, for shallows and foam
      dist = new Uint8Array(SW * SH); for (let i = 0; i < ids.length; i++) dist[i] = ids[i] >= LIQ0 ? 40 : 0;
      for (let y = 1; y < SH; y++) for (let x = 1; x < SW - 1; x++) { const i = y * SW + x; if (dist[i]) dist[i] = Math.min(dist[i], dist[i - 1] + 1, dist[i - SW] + 2, dist[i - SW - 1] + 2, dist[i - SW + 1] + 2); } for (let y = SH - 2; y >= 0; y--) for (let x = SW - 2; x > 0; x--) { const i = y * SW + x; if (dist[i]) dist[i] = Math.min(dist[i], dist[i + 1] + 1, dist[i + SW] + 2, dist[i + SW + 1] + 2, dist[i + SW - 1] + 2); }
    }
    const deep = CLIFF > 30, rings = near && !deep ? [0, 1].map(() => q.createImageData(CW, CH)) : null, rp = rings && rings.map((r) => new Uint32Array(r.data.buffer)), [fr, fg, fb] = FOAM.split(',').map(Number), foamc = (al) => ((al << 24) | (fb << 16) | (fg << 8) | fr) >>> 0;
    for (let y = 0; y < CH; y++) for (let x = 0; x < CW; x++) {
      const i = (y + MY) * SW + x + MX, o = y * CW + x; let t = ids[i]; const a = (X0 + x) / 32, b = (Y0 + y) / 16, wx = (a + b) / 2, wy = (b - a) / 2;
      if (t >= LIQ0) {
        wet = true; let d = 1; const H = dungeon ? 26 : deep ? Math.round(CLIFF * (0.55 + 0.45 * vn((X0 + x) / 9, 7, S) * (0.6 + 0.4 * vn((X0 + x) / 2.5, 3, S)))) : CLIFF; while (d <= H && ids[i - d * SW] >= LIQ0) d++;
        if (d <= H) { // the side of the land
          const f = d / H, strata = vn((X0 + x) / 5 + d * 0.13, (Y0 + y) / 3.2, S + 5) * 0.34 + (vn((X0 + x) / 1.7, d / 5, S + 6) - 0.5) * 0.24, k = (d <= 2 ? 0.5 : 0.86) + strata - 0.18; const e = deep && f > 0.8 ? 1 - (f - 0.8) * 3 : 1;
          px[o] = ((((255 * Math.max(0.15, e)) | 0) << 24) | (Math.min(255, (TOP[2] + (BOT[2] - TOP[2]) * f) * k) << 16) | (Math.min(255, (TOP[1] + (BOT[1] - TOP[1]) * f) * k) << 8) | Math.min(255, (TOP[0] + (BOT[0] - TOP[0]) * f) * k)) >>> 0; continue;
        }
        if (deep || dungeon) continue; let ds = dist[i]; const up = i - H * SW; if (up >= 0) ds = Math.min(ds, dist[up] || 1); // measured from the foot of the bank
        if (ds < 26) px[o] = foamc((70 * (1 - ds / 26)) | 0); const w = vn((X0 + x) / 7, (Y0 + y) / 4, S + 9) * 5; if (ds > 1 + w && ds < 3.2 + w) rp[0][o] = foamc(210); if (ds > 6 + w && ds < 8 + w && vn((X0 + x) / 4, (Y0 + y) / 3, S + 12) > 0.35) rp[1][o] = foamc(150); if (ds <= 2) px[o] = foamc(150); continue;
      }
      if (!GRASSY.has(t) && !dungeon) { const l = 1 + ((hash(X0 + x, 3, S) * 4.2) | 0); for (let q2 = 1; q2 <= l; q2++) { const u = ids[i - q2 * SW]; if (GRASSY.has(u)) { t = u; break; } } } // blades hang over paths and paving
      let col = A.terPix[t][(((Y0 + y) % 128 + 128) % 128) * 256 + (((X0 + x) % 256 + 256) % 256)], k = 1; const dn = ids[i + SW], up = ids[i - SW];
      if (ids[i + SW] >= LIQ0) k = 1.32; else if (ids[i + SW * 2] >= LIQ0) k = 1.2; else if (dn !== t || ids[i + 1] !== t) k = dn >= LIQ0 ? 1.2 : GRASSY.has(t) ? 0.72 : 0.84; else if (up !== t && up < LIQ0) k = GRASSY.has(up) ? 0.7 : 1.08; else if (ids[i - SW * 2] !== t && GRASSY.has(ids[i - SW * 2])) k = 0.82;
      const out = Math.max(-wx, -wy, wx - n, wy - n, 0); if (out) k *= Math.max(0.12, 1 - out * 0.12); k *= 0.9 + vn(wx / 5, wy / 5, S + 77) * 0.2; px[o] = k === 1 ? col : mul(col, k);
    }
    q.putImageData(im, 0, 0);
    const [wx, wy] = [((X0 + 128) / 32 + (Y0 + 64) / 16) / 2, ((Y0 + 64) / 16 - (X0 + 128) / 32) / 2], around = this.m.props.filter((p) => Math.abs(p.x - wx) < 12 && Math.abs(p.y - wy) < 12); q.globalCompositeOperation = 'source-atop'; q.imageSmoothingEnabled = false;
    for (const p of around) if (p.k[1] === '_') { const f = A.props[p.k]; if (!f) continue; const [sx, sy] = iso(p.x, p.y); q.globalAlpha = p.al || 0.85; q.drawImage(A.propImg, f[0], f[1], f[2], f[3], Math.round(sx - X0) + f[4], Math.round(sy - Y0) + f[5], f[2], f[3]); q.globalAlpha = 1; }
    for (const p of around) if (p.k[1] !== '_') { const f = A.props[p.k]; if (!f || f[3] < 22) continue; const [sx, sy] = iso(p.x, p.y), r = p.r ? p.r * 50 + 24 : /^wall/.test(p.k) ? 46 : Math.min(34, f[2] * 0.42); q.save(); q.translate(sx - X0 + (p.r ? 10 : 5), sy - Y0 + 2); q.scale(1, 0.5); const G = q.createRadialGradient(0, 0, r * 0.2, 0, 0, r); G.addColorStop(0, 'rgba(14,10,40,.55)'); G.addColorStop(1, 'rgba(14,10,40,0)'); q.fillStyle = G; q.fillRect(-r, -r, r * 2, r * 2); q.restore(); }
    if (wet && rings) foam = rings.map((r) => { const f = canvas(CW, CH); f.getContext('2d').putImageData(r, 0, 0); return f; });
    c = { cv, wet, foam }; this.chunks.set(key, c); if (this.chunks.size > 150) this.chunks.delete(this.chunks.keys().next().value); return c;
  }
  ground(list) {
    const g = this.g, L = A.liq, N = A.ter.frames || 4, fr = Math.floor(this.t * 7) % N, drift = this.liq === 6 ? this.t * 6 : 0; const ox = (((this.cx + drift) % 256) + 256) % 256, oy = ((this.cy % 128) + 128) % 128; const x0 = Math.floor(this.cx / CW), y0 = Math.floor(this.cy / CH), x1 = Math.floor((this.cx + this.W) / CW), y1 = Math.floor((this.cy + this.H) / CH);
    this.budget = this.snapCam ? 99 : 2; const cs = []; let wet = !this.chunks.size; for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { const c = this.chunk(x, y); if (c) { cs.push([c, x * CW - this.cx, y * CH - this.cy]); wet = wet || c.wet; } else wet = true; }
    if (wet) {
      for (let y = -oy; y < this.H; y += 128) for (let x = -ox; x < this.W; x += 256) g.drawImage(L, fr * 256, this.liq * 128, 256, 128, x, y, 256, 128);
      if (this.liq === 4 && this.m.def.kind !== 'dungeon' || this.liq === 6) this.stars(g);
      if (this.shore[4] && this.hq) this.mirror(list);
    }
    for (const [c, x, y] of cs) g.drawImage(c.cv, x, y);
    if (wet) for (const [c, x, y] of cs) if (c.foam) { g.globalAlpha = 0.45 + 0.4 * Math.sin(this.t * 1.6 + x * 0.004); g.drawImage(c.foam[0], x, y); g.globalAlpha = Math.max(0, 0.5 * Math.sin(this.t * 1.6 + 1.9)); g.drawImage(c.foam[1], x, y + Math.round(Math.sin(this.t * 1.6) * 1.5)); g.globalAlpha = 1; }
    if (this.budget > 0 && !this.snapCam) { const d = [[-1, 0], [1, 0], [0, -1], [0, 1]][Math.floor(this.t * 9) % 4]; const X = d[0] < 0 ? x0 - 1 : d[0] ? x1 + 1 : x0 + Math.floor(Math.random() * (x1 - x0 + 1)), Y = d[1] < 0 ? y0 - 1 : d[1] ? y1 + 1 : y0 + Math.floor(Math.random() * (y1 - y0 + 1)); this.budget = 1; this.chunk(X, Y); }
  }
  stars(g) { // far-away lights that move slower than the ground: depth under floating islands
    const W = this.W, H = this.H, cl = this.liq === 6; for (let i = 0; i < (cl ? 0 : 90); i++) { const s = 0.15 + hash(i, 1, 9) * 0.25, x = (((hash(i, 2, 9) * W * 1.3 - this.cx * s) % W) + W) % W, y = (((hash(i, 3, 9) * H * 1.3 - this.cy * s) % H) + H) % H; g.globalAlpha = 0.4 + 0.6 * Math.abs(Math.sin(this.t * (0.5 + s * 3) + i)); g.fillStyle = i % 5 ? '#e8dcff' : '#ffc0f0'; const z = i % 7 ? 1 : 2; g.fillRect(x | 0, y | 0, z, z); } g.globalAlpha = 1;
  }
  mirror(list) { // upside-down copies under the ground layer: they only show where there is water
    const g = this.g, H = this.shore[0]; g.globalAlpha = 0.34; for (const p of list) { const ent = p.i; if (ent ? p.k === 'd' || p.k === 'g' : !p.wet) continue; if (ent && !this.wetAt(p.x, p.y)) continue; const [sx, sy] = iso(p.x, p.y), X = Math.round(sx - this.cx), Y = Math.round(sy - this.cy); if (X < -120 || X > this.W + 120 || Y < -60 || Y > this.H + 60) continue; let img, f; if (ent) { const s = this.sheetOf(p); if (!s) continue; img = s.img; f = this.frameOf(p, s); } else { img = A.propImg; f = A.props[p.k]; if (p.k[1] === '_') continue; } if (!f) continue; const w = Math.round(Math.sin(this.t * 2 + p.x) * 1.2); g.setTransform(1, 0, 0, -0.86, X + w, Y + H * 1.6); g.drawImage(img, f[0], f[1], f[2], f[3], f[4], f[5], f[2], f[3]); } g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1;
  }
  shadows(list) { // every sprite laid flat on the ground, away from the light the art was lit with
    const D = this.m.def, g = this.shg; if (D.kind === 'dungeon' || D.dim || !this.hq) return false; const k = this.sky.sun, a = 0.42 + 0.34 * this.sky.long, b = 0.24 + 0.05 * this.sky.long; g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, this.W, this.H); g.imageSmoothingEnabled = false;
    for (const p of list) { if (p.k[1] === '_' || p.k === 'd') continue; const [sx, sy] = iso(p.x, p.y), X = Math.round(sx - this.cx), Y = Math.round(sy - this.cy); if (X < -300 || X > this.W + 60 || Y < -60 || Y > this.H + 200) continue; let img, f, h = 1; if (p.i) { if (p.k === 'g') { f = A.props[p.s]; img = A.propImg; } else { const s = this.sheetOf(p); if (!s) continue; img = s.img; f = this.frameOf(p, s); if (p.anim === 'dead' || p.hid) continue; h = p.scale || 1; } } else { img = A.propImg; f = A.props[p.k]; if (p.r > 3) continue; } if (!f) continue; g.setTransform(1, 0, -a, b, X, Y - (p.r ? 6 : 1)); g.drawImage(img, f[0], f[1], f[2], f[3], f[4] * h, f[5] * h, f[2] * h, f[3] * h); }
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = '#120a34'; g.fillRect(0, 0, this.W, this.H); this.g.globalAlpha = 0.16 + 0.22 * k; this.g.drawImage(this.shc, 0, 0); this.g.globalAlpha = 1; return true;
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
    g.globalAlpha = (this.cast ? 0.24 : 0.36) * alpha; g.fillStyle = '#0e0a28'; ell(g, X, Y, big * (this.cast ? 0.85 : 1), big * (this.cast ? 0.42 : 0.5)); g.fill(); g.globalAlpha = alpha;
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
    const sw = this.hq && SWAY[p.k]; if (sw) { let b = (Math.sin(this.t * 1.25 + p.x * 0.55 + p.y * 0.35) + 0.4 * Math.sin(this.t * 2.9 + p.x * 1.7)) * 0.012 * sw; if (sw > 2.5 && focus) { const dx = p.x - focus.x, dy = p.y - focus.y, d = Math.hypot(dx, dy); if (d < 0.9) b -= (dx - dy >= 0 ? 1 : -1) * (0.9 - d) * 0.7; } g.setTransform(1, 0, b, 1, X, Y); g.drawImage(A.propImg, f[0], f[1], f[2], f[3], f[4], f[5], f[2], f[3]); g.setTransform(1, 0, 0, 1, 0, 0); } else g.drawImage(A.propImg, f[0], f[1], f[2], f[3], x, y + (p.k === 'asteroid' || p.k === 'airship' ? Math.round(Math.sin(this.t * 0.9 + p.x) * 2.4) : 0), f[2], f[3]);
    g.globalAlpha = 1; const G = GLOW[p.k]; if (G && (!G[3] || this.sky.night > 0.15)) this.lights.push([X, Y - G[2], G[1] * (0.94 + Math.sin(this.t * (/^bra|forge/.test(p.k) ? 11 : 3) + p.x * 7) * 0.06) * (G[3] ? this.sky.night : 1), G[0]]); this.life(p, X, Y);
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
  life(p, X, Y) { // small always-on motion for set pieces
    const g = this.g, t = this.t; if (p.k === 'forge' || p.k === 'brazier' || p.k === 'brazier_v') { const v = p.k === 'brazier_v', top = p.k === 'forge' ? 16 : 44, ox = p.k === 'forge' ? 14 : 0; for (let i = 0; i < 5; i++) { const q = (t * 0.9 + i * 0.21 + p.x) % 1; g.globalAlpha = 1 - q; g.fillStyle = v ? (i % 2 ? '#d8a0ff' : '#8a5aff') : i % 2 ? '#ffd070' : '#ff7a3a'; g.fillRect(Math.round(X + ox + Math.sin(i * 2.4 + t * 3) * 4), Math.round(Y - top - q * 22), 2, 2); } g.globalAlpha = 1; }
    else if (/^house|^airship/.test(p.k) && this.hq) { const sm = { house_a: [-6, 162], house_b: [-6, 162], house_c: [-6, 210], house_d: [-6, 210] }[p.k]; if (sm) for (let i = 0; i < 6; i++) { const q = (t * 0.16 + i / 6 + p.x * 0.3) % 1, r = 2 + q * 6; g.globalAlpha = 0.34 * (1 - q); g.fillStyle = '#e8e4f0'; g.fillRect(Math.round(X - 27 + q * 26 + Math.sin(t + i) * 2 - r / 2), Math.round(Y - sm[1] + 44 - q * 34 - r / 2), r | 0, r | 0); } g.globalAlpha = 1; }
    else if (p.k === 'lighthouse') { const a = t * 0.7; g.globalCompositeOperation = 'lighter'; for (const o of [0, Math.PI]) { const dx = Math.cos(a + o), dy = Math.sin(a + o) * 0.5; g.globalAlpha = 0.1 + 0.12 * this.sky.night; g.fillStyle = '#ffe6a0'; g.beginPath(); g.moveTo(X, Y - 172); g.lineTo(X + dx * 260 - dy * 60, Y - 172 + dy * 260 + dx * 26); g.lineTo(X + dx * 260 + dy * 60, Y - 172 + dy * 260 - dx * 26); g.fill(); } g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; }
    else if (/^holo/.test(p.k)) { g.globalAlpha = 0.25; g.fillStyle = '#d8fbff'; g.fillRect(X - 14, Math.round(Y - 24 - ((t * 14 + p.x * 9) % 34)), 28, 1); g.globalAlpha = 1; }
  }
  noise() { // one soft tiling cloud texture for cloud shadows and fog
    if (this.nz) return this.nz; const n = 128, c = canvas(n, n), g = c.getContext('2d'), im = g.createImageData(n, n), f = (x, y, s, k) => { const X = (x / n) * k, Y = (y / n) * k, a = Math.floor(X), b = Math.floor(Y), u = X - a, v = Y - b, U = u * u * (3 - 2 * u), V = v * v * (3 - 2 * v), h = (i, j) => hash((a + i) % k, (b + j) % k, s); return (h(0, 0) * (1 - U) + h(1, 0) * U) * (1 - V) + (h(0, 1) * (1 - U) + h(1, 1) * U) * V; };
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const v = f(x, y, 5, 4) * 0.6 + f(x, y, 8, 8) * 0.28 + f(x, y, 13, 16) * 0.12, i = (y * n + x) * 4; im.data[i] = im.data[i + 1] = im.data[i + 2] = 255; im.data[i + 3] = Math.max(0, Math.min(255, (v - 0.46) * 900)); } g.putImageData(im, 0, 0); return (this.nz = c);
  }
  tinted(col) { const k = `n${col}`; let c = this.lightCache.get(k); if (!c) { c = canvas(128, 128); const g = c.getContext('2d'); g.drawImage(this.noise(), 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = col; g.fillRect(0, 0, 128, 128); this.lightCache.set(k, c); } return c; }
  sheet2(img, S, ox, oy, al, op) { const g = this.g, x0 = (((-this.cx * 1 + ox) % S) - S) % S, y0 = (((-this.cy * 1 + oy) % (S / 2)) - S / 2) % (S / 2); g.globalCompositeOperation = op; g.globalAlpha = al; g.imageSmoothingEnabled = true; for (let y = y0; y < this.H; y += S / 2) for (let x = x0; x < this.W; x += S) g.drawImage(img, x, y, S, S / 2); g.imageSmoothingEnabled = false; g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; }
  lighting() {
    const D = this.m.def, sk = this.sky, out = !D.dim && D.kind !== 'dungeon', a = D.ambient.map((v, i) => v * (out ? sk.amb[i] : 1)), dark = Math.max(0, 1 - Math.min(1, (a[0] + a[1] + a[2]) / 3)), g = this.g, l = this.lg, W = this.light.width, H = this.light.height;
    if (this.hq && out && D.kind !== 'arena') this.sheet2(this.tinted('#1a1440'), 900, this.t * 13, this.t * 5, 0.2 * (0.3 + 0.7 * sk.sun), 'source-over'); // drifting cloud shadows
    if (dark > 0.02 || a.some((v) => v < 0.97)) { l.globalCompositeOperation = 'source-over'; l.globalAlpha = 1; l.fillStyle = `rgb(${a.map((v) => Math.min(255, Math.round(v * 255))).join()})`; l.fillRect(0, 0, W, H); l.globalCompositeOperation = 'lighter'; for (const [x, y, r, c] of this.lights) { l.globalAlpha = Math.min(1, 0.3 + dark * 1.2); const R = (r * 1.15) / 4; l.drawImage(this.glow(c), x / 4 - R, y / 4 - R, R * 2, R * 2); } g.globalCompositeOperation = 'multiply'; g.imageSmoothingEnabled = true; g.drawImage(this.light, 0, 0, W * 4, H * 4); g.imageSmoothingEnabled = false; g.globalCompositeOperation = 'source-over'; }
    g.globalCompositeOperation = 'lighter'; g.globalAlpha = 0.1 + dark * 0.26; for (const [x, y, r, c] of this.lights) { const R = r * 0.5; g.drawImage(this.glow(c), x - R, y - R, R * 2, R * 2); } g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
    if (!this.hq) return; if (D.fog) { this.sheet2(this.tinted(D.fog), 640, this.t * 9, this.t * 3, 0.13, 'screen'); this.sheet2(this.tinted(D.fog), 420, -this.t * 14, this.t * 2, 0.08, 'screen'); }
    if (D.rays && sk.sun > 0.2) this.rays(sk.sun); this.bloom(0.3 + dark * 0.35);
  }
  rays(k) { const g = this.g; g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 6; i++) { const w = 26 + hash(i, 1, 4) * 60, span = this.W + 400, x = ((((hash(i, 2, 4) * span - this.cx * 0.8 + this.t * 3) % span) + span) % span) - 200; g.globalAlpha = (0.05 + 0.05 * Math.sin(this.t * 0.6 + i * 1.7)) * k; g.fillStyle = this.m.def.rays; g.beginPath(); g.moveTo(x, -10); g.lineTo(x + w, -10); g.lineTo(x + w + this.H * 0.62, this.H + 10); g.lineTo(x + this.H * 0.62 - w * 0.4, this.H + 10); g.fill(); } g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; }
  bloom(k) { const b = this.blg, g = this.g, W = this.blo.width, H = this.blo.height; b.globalCompositeOperation = 'copy'; b.globalAlpha = 1; b.imageSmoothingEnabled = true; b.drawImage(this.cv, 0, 0, W, H); b.globalCompositeOperation = 'multiply'; b.drawImage(this.blo, 0, 0); b.drawImage(this.blo, 0, 0); g.globalCompositeOperation = 'screen'; g.imageSmoothingEnabled = true; g.globalAlpha = k * 0.6; g.drawImage(this.blo, 0, 0, W * 4, H * 4); g.globalAlpha = k * 0.4; g.drawImage(this.blo, -6, -4, W * 4 + 12, H * 4 + 8); g.imageSmoothingEnabled = false; g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; }
  weather(dt) {
    const D = this.m.def, k = this.sky.night > 0.5 && ['motes', 'leaves', 'petals'].includes(D.air) && !D.dim ? 'fireflies' : D.air, W = this.W, H = this.H, n = { motes: 24, leaves: 16, spores: 42, sand: 46, sparks: 14, snow: 90, embers: 44, stars: 40, void: 40, fireflies: 34, petals: 34, bubbles: 26, dreams: 44, steam: 26, pollen: 40 }[k] || 0, C = { motes: ['#fff6c4', '#c8fff0'], leaves: ['#e08a4a', '#c25a3a'], spores: ['#9fffd8', '#d6a8ff'], sand: ['#ffe9c0', '#f0cf98'], sparks: ['#ffe08a', '#8fe0ff'], snow: ['#ffffff', '#dff2ff'], embers: ['#ffb45a', '#ff6b3d'], stars: ['#ffffff', '#b8c8ff'], void: ['#c98aff', '#7a4ae0'], fireflies: ['#e8ff8a', '#b8ffb0'], petals: ['#ffc8dc', '#fff0f6'], bubbles: ['#c8f8ff', '#ffffff'], dreams: ['#ffd0f8', '#a8e8ff'], steam: ['#f4ece4', '#d8c8c0'], pollen: ['#f0ff9a', '#c8ffb0'] }[k]; if (this.airK !== k) { this.airK = k; this.air = []; } this.air.length = Math.min(this.air.length, n);
    while (this.air.length < n) this.air.push({ x: Math.random() * W, y: Math.random() * H, p: Math.random() * 9, s: 0.4 + Math.random() * 0.8 }); const g = this.g, dx = this.dcx || 0, dy = this.dcy || 0;
    for (const p of this.air) { const s = p.s, w = Math.sin(this.t * 1.3 + p.p); let vx = 0, vy = 0; if (k === 'snow') { vx = 10 + w * 14; vy = 38; } else if (k === 'leaves' || k === 'petals') { vx = 18 + w * 26; vy = 22; } else if (k === 'sand') { vx = 130; vy = 12 + w * 8; } else if (k === 'embers' || k === 'void' || k === 'bubbles' || k === 'steam') { vx = w * 14; vy = -26; } else { vx = w * 9; vy = Math.cos(this.t + p.p) * 6 - 3; } p.x = (((p.x + vx * s * dt - dx * s) % W) + W) % W; p.y = (((p.y + vy * s * dt - dy * s) % H) + H) % H; g.globalAlpha = k === 'snow' || k === 'leaves' || k === 'petals' ? 0.9 : k === 'sand' ? 0.35 : 0.35 + 0.5 * Math.abs(Math.sin(this.t * 1.7 + p.p)); g.fillStyle = C[p.p > 4.5 ? 1 : 0]; const z = s > 0.85 ? 2 : 1; g.fillRect(p.x | 0, p.y | 0, k === 'sand' ? 7 : z, z); if (k === 'fireflies' || k === 'dreams') { g.globalCompositeOperation = 'lighter'; g.globalAlpha *= 0.4; g.drawImage(this.glow(C[0]), (p.x | 0) - 7, (p.y | 0) - 7, 16, 16); g.globalCompositeOperation = 'source-over'; } } g.globalAlpha = 1;
  }
  // ---- one frame. st: { ents: Map, me, target, party, focus }
  frame(dt, st) {
    this.t += dt; this.clock += dt; if (!this.m) return; this.sky = sky(this.clock); const g = this.g, f = st.focus; this.target = st.target; this.me = st.me; this.party = st.party; this.lights = []; this.hits = [];
    const [tx, ty] = iso(f.x, f.y), px = this.cx, py = this.cy; if (this.snapCam) { this.cam.x = tx; this.cam.y = ty; } else { const k = 1 - Math.pow(0.0004, dt); this.cam.x += (tx - this.cam.x) * k; this.cam.y += (ty - this.cam.y) * k; }
    const sh = this.fx.shake; this.cx = Math.round(this.cam.x - this.W / 2 + (sh ? (Math.random() - 0.5) * sh : 0)); this.cy = Math.round(this.cam.y - this.H / 2 - 18 + (st.shiftY || 0) + (sh ? (Math.random() - 0.5) * sh : 0)); this.dcx = this.snapCam ? 0 : this.cx - px; this.dcy = this.snapCam ? 0 : this.cy - py;
        const list = [], R = (this.W / 32 + this.H / 16) / 4 + 6, [cx, cy] = this.toWorld(this.cssW / 2, this.cssH / 2); g.setTransform(1, 0, 0, 1, 0, 0); for (let j = Math.floor((cy - R) / 6); j <= (cy + R) / 6; j++) for (let i = Math.floor((cx - R) / 6); i <= (cx + R) / 6; i++) { const c = this.grid.get(j * 100 + i); if (c) for (const p of c) list.push(p); }
    for (const e of st.ents.values()) list.push(e); this.ground(list); this.snapCam = false; this.fx.update(dt, (id) => st.ents.get(id)); this.cast = this.shadows(list); this.fx.drawFloor(g, this.cx, this.cy); if (st.under) st.under(g, this); for (const p of list) p.zz = p.x + p.y + (p.k === 'd' ? -0.2 : 0) + (p.anim === 'dead' ? -0.3 : 0); list.sort((a, b) => a.zz - b.zz); this.see = []; // screen points that tall props must not hide
    for (const e of st.ents.values()) if (e.k !== 's' && !e.gone && Math.abs(e.x - f.x) < 9 && Math.abs(e.y - f.y) < 9) { const [a, b] = iso(e.x, e.y); this.see.push([a - this.cx, b - this.cy - (e.k === 'd' ? 6 : 20), e.x + e.y]); }
    const own = st.ents.get(st.me); if (own && (this.sky.night > 0.2 || this.m.def.dim || this.m.def.kind === 'dungeon')) { const [a, b] = iso(own.x, own.y); this.lights.push([a - this.cx, b - this.cy - 20, 130, '#6e6048']); }
    for (const p of list) if (p.i) this.drawEnt(p); else if (p.k[1] === '_') { const G = GLOW[p.k]; if (G) { const [a, b] = iso(p.x, p.y); this.lights.push([a - this.cx, b - this.cy, G[1], G[0]]); } } else this.drawProp(p, st.noFade ? null : f);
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
    if (this.mini && this.mini.width === size) return this.mini; const c = canvas(size, size), g = c.getContext('2d'), { n, g: G, block } = this.m, col = A.terPix.map((p) => { let r = 0, q = 0, b = 0; for (let i = 0; i < p.length; i += 97) { r += p[i] & 255; q += (p[i] >> 8) & 255; b += (p[i] >> 16) & 255; } const k = p.length / 97; return [r / k, q / k, b / k]; }), LC = [[70, 140, 200], [90, 130, 80], [240, 110, 40], [60, 200, 190], [30, 16, 60], [50, 120, 170], [170, 190, 220]]; const s = size / n / 1.42;
    g.translate(size / 2, size / 2); g.scale(1, 1); g.rotate(Math.PI / 4); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const t = G[y * n + x], v = t >= LIQ0 ? LC[t - LIQ0] : col[t], k = t >= LIQ0 ? 0.8 : block[y * n + x] ? 0.6 : 1.05; g.fillStyle = `rgb(${v.map((q) => Math.min(255, q * k) | 0).join()})`; g.fillRect((x - n / 2) * s - 0.3, (y - n / 2) * s - 0.3, s + 0.6, s + 0.6); } return (this.mini = c);
  }
  miniPos(x, y, size) { const n = this.m.n, s = size / n / 1.42, a = (x - n / 2) * s, b = (y - n / 2) * s, r = Math.SQRT1_2; return [size / 2 + (a - b) * r, size / 2 + (a + b) * r]; }
}
