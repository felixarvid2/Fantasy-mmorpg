// Pixel effects drawn in the low-resolution scene: particles, rings, slashes, bolts, beams, projectiles.
import { SKILLS } from '../shared/skills.js';
import { EL_COLOR } from '../shared/formulas.js';

export const iso = (x, y) => [(x - y) * 32, (x + y) * 16];
const TAU = Math.PI * 2, rnd = (a, b) => a + Math.random() * (b - a);
const RAMP = { neutral: ['#ffffff', '#cfe4ff', '#8fa8d8'], fire: ['#fff2b8', '#ffb347', '#f2542d', '#7a2630'], frost: ['#ffffff', '#a8ecff', '#4fb4ea', '#3c62b8'], volt: ['#ffffff', '#fff27a', '#ffc833', '#8b6be8'], terra: ['#f0f0b8', '#b4d468', '#7a9a44', '#6b4d32'], light: ['#ffffff', '#fff4bd', '#ffd45e', '#e09a3a'], void: ['#ffd9ff', '#e08cff', '#9247e0', '#432080'], heal: ['#ffffff', '#c6ffb8', '#6fe07c', '#2f9a68'], blood: ['#ffc4c4', '#ff6b7d', '#c22f4e', '#6b1a3a'], cyan: ['#ffffff', '#a6f4ff', '#46c8e8', '#2a6cb0'], gold: ['#ffffff', '#ffeaa0', '#f2b63d', '#a86a2a'] };

export class Vfx {
  constructor() { this.p = []; this.e = []; this.fields = new Map(); this.shake = 0; }
  clear() { this.p = []; this.e = []; this.fields.clear(); this.shake = 0; }
  // ---- emitters. Positions are world tiles, z is height in pixels.
  part(x, y, z, o) { if (this.p.length < 1400) this.p.push({ x, y, z, vx: 0, vy: 0, vz: 0, g: 0, t: 0, life: 0.6, s: 2, c: RAMP.neutral, drag: 0, ...o }); }
  burst(x, y, z, c, n = 14, sp = 2.4, o = {}) { for (let i = 0; i < n; i++) { const a = Math.random() * TAU, v = rnd(0.3, 1) * sp; this.part(x, y, z, { vx: Math.cos(a) * v, vy: Math.sin(a) * v, vz: rnd(10, 70), g: 130, c: RAMP[c], life: rnd(0.3, 0.7), s: Math.random() < 0.4 ? 3 : 2, ...o }); } }
  rise(x, y, r, c, n = 16, o = {}) { for (let i = 0; i < n; i++) { const a = Math.random() * TAU, d = Math.sqrt(Math.random()) * r; this.part(x + Math.cos(a) * d, y + Math.sin(a) * d, rnd(0, 8), { vz: rnd(20, 60), c: RAMP[c], life: rnd(0.5, 1.1), s: 2, delay: rnd(0, 0.3), ...o }); } }
  suck(x, y, r, c, n = 10) { for (let i = 0; i < n; i++) { const a = Math.random() * TAU, d = r * rnd(0.6, 1.1); this.part(x + Math.cos(a) * d, y + Math.sin(a) * d, rnd(4, 26), { vx: -Math.cos(a) * d * 1.6 - Math.sin(a) * 1.4, vy: -Math.sin(a) * d * 1.6 + Math.cos(a) * 1.4, c: RAMP[c], life: 0.6 }); } }
  add(k, o) { this.e.push({ k, t: 0, life: 0.4, ...o }); return this.e[this.e.length - 1]; }
  ring(x, y, r, c, life = 0.45, o = {}) { this.add('ring', { x, y, r, c: RAMP[c], life, ...o }); }
  slash(x, y, d, c, o = {}) { this.add('slash', { x, y, d, c: RAMP[c], life: 0.24, r: 26, z: 26, ...o }); }
  bolt(x, y, c = 'volt', o = {}) { this.add('bolt', { x, y, c: RAMP[c], life: 0.26, seed: Math.random() * 99, light: 90, ...o }); this.burst(x, y, 2, c, 6, 1.6); }
  beam(x, y, c, o = {}) { this.add('beam', { x, y, c: RAMP[c], life: 0.6, w: 16, light: 120, ...o }); }
  spike(x, y, c, o = {}) { this.add('spike', { x, y, c: RAMP[c], life: 0.7, h: rnd(18, 34), lean: rnd(-6, 6), ...o }); }
  shot(from, to, c, o = {}) { const d = Math.hypot(from.x - to.x, from.y - to.y); return this.add('shot', { a: { x: from.x, y: from.y }, b: to, c: RAMP[c], cn: c, life: Math.max(0.06, d / (o.speed || 18)), z: 28, s: 4, light: 40, ...o }); }
  tele(x, y, r, el, ms) { this.add('tele', { x, y, r, c: RAMP[el] || RAMP.fire, life: ms / 1000, floor: true }); }

  // ---- events from the server
  basic(a, b, ranged, el, line) {
    if (!b) return; if (ranged) { const mag = line === 'arcanist' || line === 'acolyte'; this.shot(a, b, line === 'arcanist' ? 'void' : line === 'acolyte' ? 'light' : a.k === 'm' ? el || 'neutral' : a.k === 's' ? 'volt' : 'cyan', { arrow: line === 'strider', s: mag ? 5 : 3, speed: 20 }); } else this.slash((a.x + b.x) / 2, (a.y + b.y) / 2, Math.atan2(...iso(b.x - a.x, b.y - a.y).reverse()), a.k === 'm' ? 'blood' : line === 'shade' ? 'blood' : line === 'tinker' ? 'gold' : 'cyan', { r: a.k === 'm' ? 16 : 24 });
  }
  impact(b, el, crit) { this.burst(b.x, b.y, 22, el === 'neutral' ? (crit ? 'gold' : 'neutral') : el, crit ? 14 : 6, crit ? 2.6 : 1.6); if (crit) this.add('star', { x: b.x, y: b.y, z: 24, c: RAMP.gold, life: 0.22, r: 22 }); }
  skill(m, a, b) {
    const s = SKILLS[m.k], x = m.x, y = m.y, P = a || { x, y }, el = s ? s.el || { arcanist: 'void', acolyte: 'light', shade: 'blood', tinker: 'gold', strider: 'heal', vanguard: 'cyan' }[s.line] : 'neutral', r = m.r || 1.4;
    const ang = Math.atan2(...iso(x - P.x, y - P.y).reverse());
    switch (m.k) {
      case 'bash': case 'wallop': this.slash(x, y, ang, el, { r: 34, life: 0.28 }); this.ring(x, y, 1.1, el); this.burst(x, y, 14, el, 14); this.jolt(3); break;
      case 'provoke': for (let i = 0; i < 3; i++) this.ring(P.x, P.y, 4, 'blood', 0.6, { delay: i * 0.12 }); break;
      case 'sweep': this.add('spin', { x: P.x, y: P.y, r: 2.4, c: RAMP.cyan, life: 0.35 }); this.ring(P.x, P.y, 2.4, 'cyan', 0.35); break;
      case 'spiral': for (let i = 0; i < 4; i++) this.slash(x + rnd(-0.2, 0.2), y + rnd(-0.2, 0.2), ang + i * 1.6, 'cyan', { delay: i * 0.07, r: 28 }); break;
      case 'charge': case 'phasestep': case 'backstep': case 'blink': this.rise(P.x, P.y, 0.6, el, 18); this.ring(P.x, P.y, 1.2, el); this.burst(x, y, 14, el, 12); if (s.mult) this.slash(x, y, ang, el, { r: 32 }); break;
      case 'starfall': this.beam(x, y, 'light', { w: 22, life: 0.5 }); this.ring(x, y, 3, 'light', 0.5); this.burst(x, y, 6, 'light', 34, 4); this.jolt(6); break;
      case 'firebolt': case 'frostlance': if (b) this.shot(P, b, el, { s: 6, trail: el, end: (q) => { this.burst(q.x, q.y, 18, el, 14); if (el === 'frost') for (let i = 0; i < 4; i++) this.spike(q.x + rnd(-0.4, 0.4), q.y + rnd(-0.4, 0.4), 'frost'); this.ring(q.x, q.y, 0.9, el); } }); break;
      case 'fireball': if (b) this.shot(P, b, 'fire', { s: 10, trail: 'fire', light: 70, end: (q) => this.boom(q.x, q.y, 2, 'fire') }); break;
      case 'bomb': if (b || m.x) this.shot(P, b || { x, y }, 'fire', { s: 6, arc: 46, bomb: true, trail: 'terra', speed: 18, end: (q) => this.boom(q.x, q.y, r, 'fire') }); break;
      case 'voidrift': this.add('rift', { x, y, c: RAMP.void, life: 0.5, light: 70 }); this.burst(x, y, 20, 'void', 16); break;
      case 'shadowbind': for (let i = 0; i < 7; i++) this.spike(x + rnd(-0.6, 0.6), y + rnd(-0.6, 0.6), 'void', { life: 1 }); this.ring(x, y, 1.2, 'void'); break;
      case 'doubleshot': case 'railshot': case 'photonvolley': { const n = s.hits || 1; for (let i = 0; i < Math.min(5, n); i++) if (b) this.shot(P, b, el, { arrow: true, delay: i * 0.07, speed: m.k === 'railshot' ? 34 : 22, trail: el, s: m.k === 'railshot' ? 5 : 3 }); if (m.k === 'railshot' && b) this.add('rail', { a: { x: P.x, y: P.y }, b: { x: P.x + ((x - P.x) / (Math.hypot(x - P.x, y - P.y) || 1)) * 12, y: P.y + ((y - P.y) / (Math.hypot(x - P.x, y - P.y) || 1)) * 12 }, c: RAMP.volt, life: 0.3, light: 60 }); break; }
      case 'arrowrain': for (let i = 0; i < 18; i++) { const t = Math.random() * TAU, d = Math.sqrt(Math.random()) * r; this.add('fall', { x: x + Math.cos(t) * d, y: y + Math.sin(t) * d, c: RAMP.heal, life: 0.3, delay: Math.random() * 0.3, arrow: true }); } this.ring(x, y, r, 'heal'); break;
      case 'snare': if (m.trig) { this.bolt(x, y); this.ring(x, y, r + 0.4, 'volt'); } break;
      case 'doublestab': case 'venom': for (let i = 0; i < 2; i++) this.slash(x, y, ang + (i ? 0.9 : -0.9), m.k === 'venom' ? 'terra' : 'blood', { delay: i * 0.08, r: 26 }); if (m.k === 'venom') this.rise(x, y, 0.5, 'terra', 12); break;
      case 'bladedance': this.add('spin', { x: P.x, y: P.y, r: r || 2.2, c: RAMP.blood, life: 0.5, n: 3 }); for (let i = 0; i < 6; i++) this.slash(P.x + rnd(-1, 1), P.y + rnd(-1, 1), i * 1.1, 'blood', { delay: i * 0.05 }); break;
      case 'assassinate': this.slash(x, y, ang, 'blood', { r: 48, life: 0.35 }); this.slash(x, y, ang + 2.4, 'void', { r: 44, life: 0.35, delay: 0.1 }); this.burst(x, y, 20, 'blood', 26, 3.4); this.jolt(4); break;
      case 'smite': this.beam(x, y, 'light', { w: 10, life: 0.35 }); this.burst(x, y, 10, 'light', 14); break;
      case 'mend': case 'repair': { const q = b || P; this.rise(q.x, q.y, 0.6, 'heal', 18); this.ring(q.x, q.y, 1, 'heal'); break; }
      case 'choir': this.ring(P.x, P.y, 7, 'light', 0.8); this.ring(P.x, P.y, 5, 'heal', 0.8, { delay: 0.12 }); this.rise(P.x, P.y, 3, 'heal', 34); break;
      case 'revive': { const q = b || P; this.beam(q.x, q.y, 'light', { life: 1 }); this.rise(q.x, q.y, 0.9, 'light', 30); break; }
      case 'purge': { const q = b || P; this.ring(q.x, q.y, 1.4, 'frost'); this.rise(q.x, q.y, 0.6, 'frost', 18); break; }
      case 'quake': this.jolt(9); for (let i = 0; i < 3; i++) this.ring(P.x, P.y, 3.6 - i * 0.7, 'terra', 0.5, { delay: i * 0.08 }); for (let i = 0; i < 16; i++) { const t = Math.random() * TAU, d = rnd(0.8, 3.4); this.spike(P.x + Math.cos(t) * d, P.y + Math.sin(t) * d, 'terra', { delay: d * 0.06, life: 0.6 }); } break;
      case 'slam': this.boom(x, y, r, m.el || 'fire'); this.jolt(8); break;
      case 'rift': for (let i = 0; i < 3; i++) this.ring(x, y, r - i * 0.8, 'void', 0.7, { delay: i * 0.1 }); this.burst(x, y, 20, 'void', 40, 4); this.add('rift', { x, y, c: RAMP.void, life: 0.7, light: 120 }); this.jolt(5); break;
      case 'love': this.rise(P.x, P.y, 0.7, 'blood', 16); this.ring(P.x, P.y, 1.1, 'gold'); break;
      case 'splash': this.burst(x, y, 4, 'frost', 26, 1.4); this.ring(x, y, 1.1, 'frost', 0.6); break;
      case 'refine_ok': this.rise(x, y, 0.7, 'gold', 26); this.ring(x, y, 1.2, 'gold'); break;
      case 'refine_bad': this.burst(x, y, 14, 'terra', 18); break;
      case 'megaturret': case 'turret': this.ring(x, y, 1.2, 'gold'); this.burst(x, y, 4, 'gold', 14); break;
      default: if (s && s.type === 'buff') { const q = b || P; for (const h of s.aim === 'party' ? [2.6, 1.4] : [1.2]) this.ring(q.x, q.y, h, el, 0.6); this.rise(q.x, q.y, 0.7, el, 22); } else if (s && s.type === 'hit') { this.burst(x, y, 16, el, 14); this.ring(x, y, r, el); }
    }
  }
  boom(x, y, r, c) { this.ring(x, y, r, c, 0.4); this.ring(x, y, r * 0.7, c, 0.5, { delay: 0.06 }); this.add('ball', { x, y, r: r * 20, c: RAMP[c] || RAMP.fire, life: 0.35, light: 130 }); this.burst(x, y, 8, RAMP[c] ? c : 'fire', 30, r * 1.8); this.jolt(4); }
  jolt(n) { this.shake = Math.min(12, Math.max(this.shake, n)); }
  levelUp(q, big) { this.beam(q.x, q.y, big ? 'gold' : 'cyan', { life: 1.1, w: big ? 26 : 16 }); this.rise(q.x, q.y, 1, big ? 'gold' : 'cyan', big ? 50 : 26); this.ring(q.x, q.y, 2, big ? 'gold' : 'cyan', 0.8); if (big) for (let i = 0; i < 8; i++) this.add('feather', { x: q.x, y: q.y, i, c: RAMP.light, life: 1.4 }); }
  evolve(q) { for (let i = 0; i < 5; i++) this.ring(q.x, q.y, 1.5 + i, ['cyan', 'void', 'light', 'gold', 'cyan'][i], 0.9, { delay: i * 0.14 }); this.beam(q.x, q.y, 'light', { life: 2, w: 44, light: 220 }); this.rise(q.x, q.y, 2, 'light', 70, { life: 1.6 }); this.rise(q.x, q.y, 2, 'void', 50, { life: 1.6 }); this.jolt(7); }

  // ---- per frame
  update(dt, find) {
    this.shake *= Math.pow(0.02, dt); if (this.shake < 0.3) this.shake = 0; const p = this.p; let n = 0;
    for (let i = 0; i < p.length; i++) { const q = p[i]; if (q.delay > 0) { q.delay -= dt; p[n++] = q; continue; } q.t += dt; if (q.t >= q.life) continue; q.x += q.vx * dt; q.y += q.vy * dt; q.vz -= q.g * dt; q.z += q.vz * dt; if (q.z < 0) { q.z = 0; q.vz *= -0.35; q.vx *= 0.6; q.vy *= 0.6; } p[n++] = q; } p.length = n;
    const live = this.e; this.e = []; // an effect's end() may add new effects while we iterate
    for (const e of live) {
      if (e.delay > 0) { e.delay -= dt; this.e.push(e); continue; } e.t += dt;
      if (e.k === 'shot') { const f = Math.min(1, e.t / e.life); e.x = e.a.x + (e.b.x - e.a.x) * f; e.y = e.a.y + (e.b.y - e.a.y) * f; e.h = e.z + (e.arc ? Math.sin(f * Math.PI) * e.arc : 0); if (e.trail && Math.random() < dt * 90) this.part(e.x, e.y, e.h, { vx: rnd(-0.4, 0.4), vy: rnd(-0.4, 0.4), vz: rnd(-8, 12), c: RAMP[e.trail], life: 0.35 }); }
      if (e.t < e.life) this.e.push(e); else if (e.end) e.end({ x: e.b.x, y: e.b.y });
    }
    for (const [id, f] of this.fields) { f.t += dt; if (f.t > f.life) { this.fields.delete(id); continue; } if (f.fw) { const o = find(f.o); if (o) { f.x = o.x; f.y = o.y; } } this.fieldTick(f, dt); }
  }
  fieldTick(f, dt) {
    const at = (r = f.r) => { const a = Math.random() * TAU, d = Math.sqrt(Math.random()) * r; return [f.x + Math.cos(a) * d, f.y + Math.sin(a) * d]; }, go = (rate) => Math.random() < dt * rate;
    switch (f.k) {
      case 'thunder': case 'magfield': if (go(f.k === 'thunder' ? 7 : 3)) this.bolt(...at(), 'volt'); break; case 'meteor': if (go(4)) { const [x, y] = at(); this.add('fall', { x, y, c: RAMP.fire, life: 0.45, big: true, light: 60, b: { x, y }, end: (q) => this.boom(q.x, q.y, 1.5, 'fire') }); } break;
      case 'blackhole': if (go(40)) this.suck(f.x, f.y, f.r, 'void', 2); break; case 'orbital': case 'judgement': if (go(6)) this.beam(...at(), 'light', { w: f.k === 'orbital' ? 12 : 18, life: 0.35 }); break;
      case 'sanctuary': if (go(20)) this.rise(...at(), 0.1, Math.random() < 0.5 ? 'light' : 'heal', 1); break; case 'eclipse': if (go(30)) { const [x, y] = at(); this.part(x, y, 0, { vz: rnd(20, 50), c: RAMP.void, life: 0.7 }); } if (go(6)) this.slash(...at(), Math.random() * 6, 'void'); break;
      default: if (go(8)) this.rise(...at(), 0.1, 'volt', 1);
    }
  }
  drawFloor(g, cx, cy) { // on the ground, under every sprite
    for (const f of this.fields.values()) { const [sx, sy] = iso(f.x, f.y), X = Math.round(sx - cx), Y = Math.round(sy - cy), W = f.r * 45.25, c = RAMP[SKILLS[f.k]?.el || 'light'], a = Math.min(1, f.t * 4, (f.life - f.t) * 3);
      g.globalAlpha = 0.3 * a; g.fillStyle = f.k === 'blackhole' || f.k === 'eclipse' ? '#1a0a30' : c[1]; ell(g, X, Y, W, W / 2); g.fill(); g.globalAlpha = 0.9 * a; g.strokeStyle = c[1]; g.lineWidth = 2; ell(g, X, Y, W, W / 2); g.stroke();
      g.strokeStyle = c[2]; g.setLineDash([7, 5]); g.lineDashOffset = -f.t * 30; ell(g, X, Y, W * 0.78, W * 0.39); g.stroke(); g.setLineDash([]); if (f.k === 'blackhole') { g.globalAlpha = a; g.fillStyle = '#07030f'; ell(g, X, Y - 16, 22 + Math.sin(f.t * 9) * 2, 20); g.fill(); g.strokeStyle = c[1]; ell(g, X, Y - 16, 34, 11); g.stroke(); } if (f.k === 'snare') { g.fillStyle = c[1]; g.fillRect(X - 2, Y - 3, 4, 4); } }
    for (const e of this.e) if (e.floor && !(e.delay > 0)) { const [sx, sy] = iso(e.x, e.y), X = Math.round(sx - cx), Y = Math.round(sy - cy), W = e.r * 45.25, f = e.t / e.life; g.globalAlpha = 0.25; g.fillStyle = '#ff2f4d'; ell(g, X, Y, W, W / 2); g.fill(); g.globalAlpha = 0.45; ell(g, X, Y, W * f, (W * f) / 2); g.fill(); g.globalAlpha = 1; g.strokeStyle = '#ffd0d6'; g.lineWidth = 2; ell(g, X, Y, W, W / 2); g.stroke(); }
    g.globalAlpha = 1;
  }
  draw(g, cx, cy, lights) {
    for (const e of this.e) {
      if (e.delay > 0 || e.floor) continue; const f = e.t / e.life, c = e.c; let [X, Y] = iso(e.x ?? 0, e.y ?? 0); X = Math.round(X - cx); Y = Math.round(Y - cy); if (e.light && e.k !== 'rail') lights.push([X, Y - 16, e.light * (1 - f * 0.5), c[1]]); g.globalAlpha = 1;
      if (e.k === 'ring') { const r = e.r * 45.25 * (1 - (1 - f) ** 3); g.globalAlpha = 1 - f; g.lineWidth = Math.max(1, 5 * (1 - f)); g.strokeStyle = c[1]; ell(g, X, Y, r, r / 2); g.stroke(); g.lineWidth = 1; g.strokeStyle = c[0]; ell(g, X, Y, r * 0.94, r * 0.47); g.stroke(); }
      else if (e.k === 'slash') { const n = 11, a0 = e.d - 1.3, sw = 2.6; for (let i = 0; i < n; i++) { const q = i / n; if (q > f * 2.2 || q < f * 2 - 1) continue; const a = a0 + sw * q, w = Math.sin(q * Math.PI) * 7 * (1 - f * 0.6); g.fillStyle = q > f * 1.8 - 0.2 ? c[0] : c[1]; const px = X + Math.cos(a) * e.r, py = Y - e.z + Math.sin(a) * e.r * 0.7; g.fillRect(Math.round(px - w / 2), Math.round(py - w / 2), Math.ceil(w) + 1, Math.ceil(w) + 1); } }
      else if (e.k === 'spin') { const R = e.r * 45.25; for (let j = 0; j < (e.n || 1); j++) for (let i = 0; i < 20; i++) { const a = f * 9 + (j * TAU) / (e.n || 1) - i * 0.13; g.globalAlpha = (1 - i / 20) * (1 - f * f); g.fillStyle = i < 5 ? c[0] : c[1]; const w = 6 - i * 0.22; g.fillRect(Math.round(X + Math.cos(a) * R * 0.85 - w / 2), Math.round(Y - 18 + Math.sin(a) * R * 0.42 - w / 2), w, w); } }
      else if (e.k === 'bolt') { g.globalAlpha = f < 0.5 ? 1 : 2 - f * 2; for (const [w, col] of [[5, c[2]], [2, c[0]]]) { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); let px = X + Math.sin(e.seed) * 30, py = Y - 230; g.moveTo(px, py); for (let i = 1; i <= 9; i++) { const q = i / 9; g.lineTo(X + Math.sin(e.seed) * 30 * (1 - q) + (i < 9 ? Math.sin(e.seed * 7 + i * 5 + Math.floor(e.t * 24)) * 13 : 0), Y - 230 * (1 - q)); } g.stroke(); } }
      else if (e.k === 'beam') { const w = e.w * (f < 0.15 ? f / 0.15 : 1 - (f - 0.15) * 0.9); g.globalAlpha = 0.45; g.fillStyle = c[2]; g.fillRect(Math.round(X - w), Y - 320, Math.round(w * 2), 320); ell(g, X, Y, w * 1.6, w * 0.8); g.fill(); g.globalAlpha = 0.7; g.fillStyle = c[1]; g.fillRect(Math.round(X - w * 0.6), Y - 320, Math.round(w * 1.2), 320); g.globalAlpha = 0.95; g.fillStyle = c[0]; g.fillRect(Math.round(X - w * 0.25), Y - 320, Math.max(1, Math.round(w * 0.5)), 322); }
      else if (e.k === 'spike') { const h = e.h * (f < 0.2 ? f / 0.2 : f > 0.7 ? (1 - f) / 0.3 : 1); for (const [w, col, o] of [[6, c[3] || c[2], 0], [5, c[2], -1], [2, c[0], -2]]) { g.fillStyle = col; g.beginPath(); g.moveTo(X - w + o, Y); g.lineTo(X + w + o, Y); g.lineTo(X + e.lean, Y - h); g.fill(); } }
      else if (e.k === 'shot') { const Z = Y - Math.round(e.h ?? e.z), [bx, by] = iso(e.b.x - e.a.x, e.b.y - e.a.y), a = Math.atan2(by, bx); if (e.arrow) { for (const [w, col, L] of [[3, c[2], 16], [1, c[0], 18]]) { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(X, Z); g.lineTo(X - Math.cos(a) * L, Z - Math.sin(a) * L); g.stroke(); } } else { g.fillStyle = e.bomb ? '#2a2a3c' : c[2]; ell(g, X, Z, e.s + 2, e.s + 2); g.fill(); g.fillStyle = e.bomb ? '#ffb347' : c[1]; ell(g, X - 1, Z - 1, e.s * 0.7, e.s * 0.7); g.fill(); g.fillStyle = c[0]; g.fillRect(X - 1, Z - 2, 2, 2); } }
      else if (e.k === 'rail') { const [ax, ay] = iso(e.a.x, e.a.y), [bx, by] = iso(e.b.x, e.b.y); g.globalAlpha = 1 - f; for (const [w, col] of [[7 * (1 - f), c[2]], [2, c[0]]]) { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(ax - cx, ay - cy - 26); g.lineTo(bx - cx, by - cy - 26); g.stroke(); } }
      else if (e.k === 'fall') { const h = (1 - f) * 190, dx = e.big ? (1 - f) * -90 : (1 - f) * -20; if (e.big) { for (let i = 5; i >= 0; i--) { g.fillStyle = c[Math.min(3, i >> 1)]; ell(g, X + dx - i * 5, Y - h - i * 10, 10 - i, 10 - i); g.fill(); } g.fillStyle = '#5a3030'; ell(g, X + dx, Y - h, 7, 7); g.fill(); } else { g.strokeStyle = c[1]; g.lineWidth = 2; g.beginPath(); g.moveTo(X + dx, Y - h); g.lineTo(X + dx - 2, Y - h - 16); g.stroke(); } }
      else if (e.k === 'ball') { const r = e.r * (0.4 + f * 0.6); g.globalAlpha = 1 - f; for (const [k, col] of [[1, c[2]], [0.72, c[1]], [0.4, c[0]]]) { g.fillStyle = col; ell(g, X, Y - 14 - f * 10, r * k, r * k * 0.8); g.fill(); } }
      else if (e.k === 'rift') { const w = 12 * Math.sin(f * Math.PI); g.fillStyle = c[1]; ell(g, X, Y - 26, w + 3, 34); g.fill(); g.fillStyle = '#12061f'; ell(g, X, Y - 26, w, 29); g.fill(); }
      else if (e.k === 'star') { const r = e.r * (1 - f); g.fillStyle = c[0]; g.fillRect(X - r, Y - e.z - 1, r * 2, 2); g.fillRect(X - 1, Y - e.z - r, 2, r * 2); g.fillStyle = c[1]; const q = r * 0.5; for (let i = -q; i < q; i += 2) { g.fillRect(X + i, Y - e.z + i, 2, 2); g.fillRect(X + i, Y - e.z - i, 2, 2); } }
      else if (e.k === 'feather') { const a = (e.i / 8) * TAU + f * 3; g.globalAlpha = 1 - f; g.fillStyle = c[0]; g.fillRect(Math.round(X + Math.cos(a) * 26), Math.round(Y - 60 + f * 50 + Math.sin(a) * 10), 3, 5); }
    }
    for (const q of this.p) { if (q.delay > 0) continue; const [sx, sy] = iso(q.x, q.y), f = q.t / q.life; g.globalAlpha = f > 0.7 ? (1 - f) / 0.3 : 1; g.fillStyle = q.c[Math.min(q.c.length - 1, Math.floor(f * q.c.length))]; const s = f > 0.6 ? Math.max(1, q.s - 1) : q.s; g.fillRect(Math.round(sx - cx), Math.round(sy - cy - q.z), s, s); }
    g.globalAlpha = 1;
  }
}
export function ell(g, x, y, a, b) { g.beginPath(); g.ellipse(x, y, Math.max(0.1, a), Math.max(0.1, b), 0, 0, TAU); }
export { RAMP, EL_COLOR };
