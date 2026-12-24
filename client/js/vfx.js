// Pixel effects drawn in the low-resolution scene: particles, rings, slashes, bolts, beams, projectiles.
import { SKILLS } from '../shared/skills.js';
import { A, drawFx } from './assets.js';
import { EL_COLOR } from '../shared/formulas.js';
import { cook, simmer, words, PIC, drawBit, FLIES } from './spells.js';
import { sign, signOf, drawThing, draw as drawPic } from './gestures.js';

export const iso = (x, y) => [(x - y) * 32, (x + y) * 16];
const TAU = Math.PI * 2, rnd = (a, b) => a + Math.random() * (b - a);
const HUE = { fire: 'fire', frost: 'frost', volt: 'volt', light: 'light', void: 'void', terra: 'terra', blood: 'blood', gold: 'gold', wind: 'heal' }; // a blow has the colour of the weapon that gave it
const RAMP = { neutral: ['#ffffff', '#cfe4ff', '#8fa8d8'], fire: ['#fff2b8', '#ffb347', '#f2542d', '#7a2630'], frost: ['#ffffff', '#a8ecff', '#4fb4ea', '#3c62b8'], volt: ['#ffffff', '#fff27a', '#ffc833', '#8b6be8'], terra: ['#f0f0b8', '#b4d468', '#7a9a44', '#6b4d32'], light: ['#ffffff', '#fff4bd', '#ffd45e', '#e09a3a'], void: ['#ffd9ff', '#e08cff', '#9247e0', '#432080'], heal: ['#ffffff', '#c6ffb8', '#6fe07c', '#2f9a68'], blood: ['#ffc4c4', '#ff6b7d', '#c22f4e', '#6b1a3a'], cyan: ['#ffffff', '#a6f4ff', '#46c8e8', '#2a6cb0'], dust: ['#ffffff', '#e8e0d8', '#b8aca8', '#7a7078'], gold: ['#ffffff', '#ffeaa0', '#f2b63d', '#a86a2a'], rose: ['#ffffff', '#ffc4de', '#f2719c', '#9a3a6a'] }, ramp = (c) => RAMP[c] || RAMP.neutral;

const FIELD = { blackhole: 'vortex', eclipse: 'vortex', voidrift: 'vortex' };

export class Vfx {
  constructor() { this.p = []; this.e = []; this.fields = new Map(); this.shake = 0; }
  ramp(c) { return ramp(c); }
  clear() { this.p = []; this.e = []; this.fields.clear(); this.shake = 0; }
  // ---- emitters. Positions are world tiles, z is height in pixels.
  part(x, y, z, o) { if (this.p.length < 1400) this.p.push({ x, y, z, vx: 0, vy: 0, vz: 0, g: 0, t: 0, life: 0.6, s: 2, c: RAMP.neutral, drag: 0, ...o }); }
  burst(x, y, z, c, n = 14, sp = 2.4, o = {}) { for (let i = 0; i < n; i++) { const a = Math.random() * TAU, v = rnd(0.3, 1) * sp; this.part(x, y, z, { vx: Math.cos(a) * v, vy: Math.sin(a) * v, vz: rnd(10, 70), g: 130, c: ramp(c), life: rnd(0.3, 0.7), s: Math.random() < 0.4 ? 3 : 2, ...o }); } }
  rise(x, y, r, c, n = 16, o = {}) { for (let i = 0; i < n; i++) { const a = Math.random() * TAU, d = Math.sqrt(Math.random()) * r; this.part(x + Math.cos(a) * d, y + Math.sin(a) * d, rnd(0, 8), { vz: rnd(20, 60), c: ramp(c), life: rnd(0.5, 1.1), s: 2, delay: rnd(0, 0.3), ...o }); } }
  suck(x, y, r, c, n = 10) { for (let i = 0; i < n; i++) { const a = Math.random() * TAU, d = r * rnd(0.6, 1.1); this.part(x + Math.cos(a) * d, y + Math.sin(a) * d, rnd(4, 26), { vx: -Math.cos(a) * d * 1.6 - Math.sin(a) * 1.4, vy: -Math.sin(a) * d * 1.6 + Math.cos(a) * 1.4, c: ramp(c), life: 0.6 }); } }
  add(k, o) { this.e.push({ k, t: 0, life: 0.4, ...o }); return this.e[this.e.length - 1]; }
  ring(x, y, r, c, life = 0.45, o = {}) { this.add('ring', { x, y, r, c: ramp(c), life, ...o }); }
  anim(n, x, y, c, life, o = {}) { return this.add('anim', { n, x, y, c: ramp(c), life, z: 0, s: 1, ...o }); } // one pass through a flipbook
  puff(x, y, n = 3, r = 0.5, c = 'dust') { for (let i = 0; i < n; i++) { const a = (i / n) * TAU + Math.random(); this.anim('puff', x + Math.cos(a) * r, y + Math.sin(a) * r, c, 0.5, { delay: Math.random() * 0.06, s: rnd(0.8, 1.2) }); } }
  rune(x, y, r, c, life = 0.8, o = {}) { this.anim('rune', x, y, c, life, { floor: true, r, loop: 1.1, ...o }); }
  muzzle(a, b, c) { const d = Math.hypot(b.x - a.x, b.y - a.y) || 1, x = a.x + (b.x - a.x) / d * 0.55, y = a.y + (b.y - a.y) / d * 0.55; this.anim('impact', x, y, c, 0.14, { z: 30, s: 0.55 }); for (let i = 0; i < 2; i++) this.part(x, y, 30, { vx: rnd(-0.2, 0.2), vy: rnd(-0.2, 0.2), vz: rnd(12, 24), c: ramp('dust'), life: 0.6, s: 3 }); } // a flash and a little smoke
  slash(x, y, d, c, o = {}) { this.add('slash', { x, y, d, c: ramp(c), life: 0.24, r: 26, z: 26, ...o }); }
  bolt(x, y, c = 'volt', o = {}) { this.add('bolt', { x, y, c: ramp(c), life: 0.26, seed: Math.random() * 99, light: 90, ...o }); this.burst(x, y, 2, c, 6, 1.6); }
  beam(x, y, c, o = {}) { this.add('beam', { x, y, c: ramp(c), life: 0.6, w: 16, light: 120, ...o }); }
  spike(x, y, c, o = {}) { this.add('spike', { x, y, c: ramp(c), life: 0.7, h: rnd(18, 34), lean: rnd(-6, 6), ...o }); }
  shot(from, to, c, o = {}) { const d = Math.hypot(from.x - to.x, from.y - to.y); return this.add('shot', { a: { x: from.x, y: from.y }, b: to, c: ramp(c), cn: c, life: Math.max(0.06, d / (o.speed || 18)), z: 28, s: 4, light: 40, ...o }); }
  tele(x, y, r, el, ms, o = {}) { this.add('tele', { x, y, r, ...o, c: RAMP[el] || RAMP.fire, life: ms / 1000, floor: true }); }

  // ---- events from the server
  basic(a, b, ranged, el, line) {
    if (b && a.k === 'p' && a.tr > 10 && line === 'acolyte') { cook(this, 'punch:gold', { x: b.x, y: b.y }, a, b, a, 'gold', 0); return; } if (b && ranged && line === 'novice') { this.shot(a, b, 'gold', { pic: 'stone', arc: 14, speed: 17 }); return; }
    if (!b) return; if (ranged) { if (line === 'minstrel') { this.shot(a, b, 'blood', { note: true, s: 4, speed: 17 }); return; } if (line === 'gunner') { this.muzzle(a, b, 'gold'); this.shot(a, b, 'gold', { pic: 'bullet', z: 30, speed: 44, light: 60 }); return; } if (line === 'summoner') { this.shot(a, b, 'void', { pic: 'page', speed: 15, arc: 10 }); return; } const mag = line === 'arcanist' || line === 'acolyte' || line === 'caller'; this.shot(a, b, line === 'arcanist' ? 'void' : line === 'acolyte' ? 'light' : line === 'caller' ? 'heal' : a.k === 'm' ? el || 'neutral' : a.k === 's' ? 'volt' : 'cyan', { arrow: line === 'strider', s: mag ? 5 : 3, speed: 20 }); } else this.slash((a.x + b.x) / 2, (a.y + b.y) / 2, Math.atan2(...iso(b.x - a.x, b.y - a.y).reverse()), a.k === 'm' ? 'blood' : a.k === 's' ? 'cyan' : HUE[(a.wg || '').slice(0, -1)] || (line === 'shade' ? 'blood' : line === 'tinker' ? 'gold' : 'cyan'), { r: a.k === 'm' ? 16 : 24 });
  }
  impact(b, el, crit) { this.burst(b.x, b.y, 22, el === 'neutral' ? (crit ? 'gold' : 'neutral') : el, crit ? 14 : 6, crit ? 2.6 : 1.6); this.anim('impact', b.x, b.y, crit ? 'gold' : el === 'neutral' ? 'neutral' : el, crit ? 0.3 : 0.2, { z: 22, s: crit ? 1.15 : 0.6 }); }
  skill(m, a, b) {
    const s = SKILLS[m.k], x = m.x, y = m.y, P = a || { x, y }, el = s ? s.el || { arcanist: 'void', acolyte: 'light', shade: 'blood', tinker: 'gold', strider: 'heal', vanguard: 'cyan', minstrel: 'blood', caller: 'heal', gunner: 'gold', summoner: 'void' }[s.line] : 'neutral', r = m.r || 1.4;
    const ang = Math.atan2(...iso(x - P.x, y - P.y).reverse());
    if (s && s.type !== 'field' && !m.plain && sign(this, m, a, b, P, el, () => this.skill({ ...m, plain: 1 }, a, b))) return;
    if (s && s.v && s.type !== 'field') { let v = s.v; if (m.plain && (signOf(m.k) || [])[0] === 'toss') { const L = v.split(' '); if (L.length > 1 && FLIES.test(L[0])) v = L.slice(1).join(' '); } cook(this, v, m, a, b, P, el, ang); return; } if (s && s.type === 'field' && ['toss', 'drop'].includes((signOf(m.k) || [])[0])) sign(this, m, a, null, P, el, () => {});
    if (s && s.v) { this.rune(x, y, r, el, 0.9); this.ring(x, y, r, el); return; }
    switch (m.k) {
      case 'nottoday': this.beam(x, y, 'gold', { w: 30, life: 1 }); this.rune(x, y, 2, 'light', 1.4); this.rise(x, y, 1, 'gold', 40); for (let i = 0; i < 3; i++) this.ring(x, y, 1.6 + i, 'light', 0.8, { delay: i * 0.12 }); this.jolt(5); break;
      case 'bash': case 'wallop': this.slash(x, y, ang, el, { r: 34, life: 0.28 }); this.ring(x, y, 1.1, el); this.burst(x, y, 14, el, 14); this.jolt(3); break;
      case 'provoke': this.anim('impact', P.x, P.y, 'blood', 0.35, { z: 44, s: 1 }); for (let i = 0; i < 3; i++) this.ring(P.x, P.y, 4, 'blood', 0.6, { delay: i * 0.12 }); break;
      case 'sweep': this.add('spin', { x: P.x, y: P.y, r: 2.4, c: RAMP.cyan, life: 0.35 }); this.ring(P.x, P.y, 2.4, 'cyan', 0.35); break;
      case 'spiral': this.puff(x, y, 3, 0.5); for (let i = 0; i < 4; i++) this.slash(x + rnd(-0.2, 0.2), y + rnd(-0.2, 0.2), ang + i * 1.6, 'cyan', { delay: i * 0.07, r: 28 }); break;
      case 'charge': case 'phasestep': case 'backstep': case 'blink': this.puff(P.x, P.y, 4, 0.4, el === 'void' ? 'void' : 'dust'); this.rise(P.x, P.y, 0.6, el, 10); this.ring(P.x, P.y, 1.2, el); this.burst(x, y, 14, el, 12); if (s.mult) this.slash(x, y, ang, el, { r: 32 }); break;
      case 'starfall': this.boom(x, y, 2.6, 'light'); this.rune(x, y, 2.8, 'light', 0.9); this.beam(x, y, 'light', { w: 22, life: 0.5 }); this.ring(x, y, 3, 'light', 0.5); this.burst(x, y, 6, 'light', 34, 4); this.jolt(6); break;
      case 'firebolt': case 'frostlance': if (b) this.shot(P, b, el, { s: 6, trail: el, end: (q) => { this.burst(q.x, q.y, 18, el, 14); if (el === 'frost') for (let i = 0; i < 4; i++) this.spike(q.x + rnd(-0.4, 0.4), q.y + rnd(-0.4, 0.4), 'frost'); this.ring(q.x, q.y, 0.9, el); } }); break;
      case 'fireball': if (b) this.shot(P, b, 'fire', { s: 10, trail: 'fire', light: 70, end: (q) => this.boom(q.x, q.y, 2, 'fire') }); break;
      case 'bomb': if (b || m.x) this.shot(P, b || { x, y }, 'fire', { s: 6, arc: 46, bomb: true, trail: 'terra', speed: 18, end: (q) => this.boom(q.x, q.y, r, 'fire') }); break;
      case 'voidrift': this.anim('vortex', x, y, 'void', 0.9, { floor: true, r: 1.8, loop: 0.6 }); this.add('rift', { x, y, c: RAMP.void, life: 0.5, light: 70 }); this.burst(x, y, 20, 'void', 16); break;
      case 'shadowbind': this.rune(x, y, 1.6, 'void', 1.2); for (let i = 0; i < 7; i++) this.spike(x + rnd(-0.6, 0.6), y + rnd(-0.6, 0.6), 'void', { life: 1 }); this.ring(x, y, 1.2, 'void'); break;
      case 'doubleshot': case 'railshot': case 'photonvolley': { const n = s.hits || 1; for (let i = 0; i < Math.min(5, n); i++) if (b) this.shot(P, b, el, { arrow: true, delay: i * 0.07, speed: m.k === 'railshot' ? 34 : 22, trail: el, s: m.k === 'railshot' ? 5 : 3 }); if (m.k === 'railshot' && b) this.add('rail', { a: { x: P.x, y: P.y }, b: { x: P.x + ((x - P.x) / (Math.hypot(x - P.x, y - P.y) || 1)) * 12, y: P.y + ((y - P.y) / (Math.hypot(x - P.x, y - P.y) || 1)) * 12 }, c: RAMP.volt, life: 0.3, light: 60 }); break; }
      case 'arrowrain': for (let i = 0; i < 18; i++) { const t = Math.random() * TAU, d = Math.sqrt(Math.random()) * r; this.add('fall', { x: x + Math.cos(t) * d, y: y + Math.sin(t) * d, c: RAMP.heal, life: 0.3, delay: Math.random() * 0.3, arrow: true }); } this.ring(x, y, r, 'heal'); break;
      case 'stone': this.boom(x, y, 4, 'light'); this.beam(x, y, 'light', { w: 40, life: 1.2 }); for (let i = 0; i < 5; i++) this.ring(x, y, 3 + i * 2, i % 2 ? 'gold' : 'light', 0.9, { delay: i * 0.12 }); for (let i = 0; i < 12; i++) this.spike(x + rnd(-3, 3), y + rnd(-3, 3), 'void', { life: 1.2 }); this.burst(x, y, 40, 'light', 90, 5); this.jolt(14); break;
      case 'horn': for (let i = 0; i < 4; i++) this.ring(x, y, 4 + i * 4, 'blood', 0.9, { delay: i * 0.16 }); this.jolt(5); break;
      case 'chord': if (b) { this.shot(P, b, 'blood', { note: true, s: 7, trail: 'blood', speed: 16, end: (q) => { this.waves(q.x, q.y, 1.5, 'blood', 2); this.burst(q.x, q.y, 16, 'blood', 16); } }); this.ring(P.x, P.y, 0.8, 'blood', 0.3); } break;
      case 'crescendo': for (let i = 0; i < 6; i++) if (b) this.shot(P, b, ['blood', 'gold', 'light'][i % 3], { note: true, s: 5 + i, delay: i * 0.08, arc: 10 + i * 7, speed: 17, trail: 'gold', end: (q) => { this.ring(q.x, q.y, 0.7 + i * 0.25, 'gold', 0.4); this.burst(q.x, q.y, 7, 'light', 14); if (i === 5) { this.boom(q.x, q.y, 1.6, 'light'); this.jolt(4); } } }); break;
      case 'discord': this.waves(P.x, P.y, r + 0.6, 'void', 5); this.notes(P.x, P.y, r, 'void', 12); this.jolt(4); break;
      case 'lullaby': this.rune(x, y, r, 'frost', 1.4); this.waves(x, y, r, 'frost', 3); this.notes(x, y, r, 'frost', 12); this.rise(x, y, r * 0.8, 'light', 18); break;
      case 'marchsong': case 'battlehymn': case 'ovation': { const c = m.k === 'marchsong' ? 'heal' : m.k === 'ovation' ? 'light' : 'gold'; this.rune(P.x, P.y, m.k === 'ovation' ? 3.6 : 2.4, c, 1.1); this.waves(P.x, P.y, m.k === 'ovation' ? 7 : 5, c, 4); this.notes(P.x, P.y, 1.6, c, m.k === 'ovation' ? 22 : 14); if (m.k === 'ovation') { this.beam(P.x, P.y, 'light', { w: 26, life: 0.9 }); this.burst(P.x, P.y, 26, 'gold', 60, 4); } break; }
      case 'refrain': case 'feedback': this.waves(P.x, P.y, r + 1, m.k === 'refrain' ? 'heal' : 'volt', 4); this.notes(P.x, P.y, 1.5, m.k === 'refrain' ? 'heal' : 'volt', 12); break;
      case 'spiritdart': if (b) this.shot(P, b, 'heal', { s: 7, trail: 'heal', arc: 14, speed: 16, end: (q) => { this.burst(q.x, q.y, 18, 'heal', 14); this.ring(q.x, q.y, 1, 'terra'); this.anim('impact', q.x, q.y, 'heal', 0.25, { z: 16, s: 0.9 }); } }); break;
      case 'bramblegrip': this.rune(x, y, 1.5, 'terra', 1.3); for (let i = 0; i < 9; i++) { const t = i * 0.7; this.spike(x + Math.cos(t) * 0.6, y + Math.sin(t) * 0.6, 'terra', { life: 1.3, delay: i * 0.02 }); } this.puff(x, y, 5, 0.6); break;
      case 'callwolf': case 'callmoth': case 'callbear': { const c = m.k === 'callwolf' ? 'cyan' : m.k === 'callmoth' ? 'heal' : 'frost', big = m.k === 'callbear'; this.rune(P.x, P.y, big ? 3 : 1.7, c, 1.2); this.waves(P.x, P.y, big ? 4 : 2.4, 'gold', 3); this.rise(P.x, P.y, big ? 1.8 : 1, c, big ? 44 : 22); this.beam(P.x, P.y, c, { w: big ? 20 : 8, life: 0.6 }); if (big) this.jolt(7); break; }
      case 'mothlight': if (a && b) this.shot(a, b, 'heal', { s: 5, trail: 'heal', arc: 16, speed: 10, end: (q) => { this.rise(q.x, q.y, 0.5, 'heal', 12); this.ring(q.x, q.y, 0.8, 'heal'); } }); break;
      case 'packhowl': this.waves(P.x, P.y, 6, 'cyan', 5); this.rise(P.x, P.y, 1.4, 'cyan', 24); this.jolt(2); break;
      case 'communion': this.rune(P.x, P.y, 4.4, 'heal', 1.2); this.ring(P.x, P.y, 6.5, 'heal', 0.8); this.ring(P.x, P.y, 4.5, 'terra', 0.8, { delay: 0.12 }); this.rise(P.x, P.y, 3, 'heal', 40); break;
      case 'astralform': this.rune(P.x, P.y, 2.6, 'frost', 1.6); this.rune(P.x, P.y, 1.6, 'light', 1.6, { loop: 0.6 }); this.beam(P.x, P.y, 'frost', { w: 28, life: 1.1 }); this.rise(P.x, P.y, 1.2, 'light', 34); break;
      case 'snare': if (m.trig) { this.bolt(x, y); this.ring(x, y, r + 0.4, 'volt'); } break;
      case 'doublestab': case 'venom': for (let i = 0; i < 2; i++) this.slash(x, y, ang + (i ? 0.9 : -0.9), m.k === 'venom' ? 'terra' : 'blood', { delay: i * 0.08, r: 28, flip: i }); if (m.k === 'venom') this.rise(x, y, 0.5, 'terra', 12); break;
      case 'bladedance': this.puff(P.x, P.y, 6, 1.4); this.add('spin', { x: P.x, y: P.y, r: r || 2.2, c: RAMP.blood, life: 0.5, n: 3 }); for (let i = 0; i < 6; i++) this.slash(P.x + rnd(-1, 1), P.y + rnd(-1, 1), i * 1.1, 'blood', { delay: i * 0.05 }); break;
      case 'assassinate': this.slash(x, y, ang, 'blood', { r: 48, life: 0.35 }); this.slash(x, y, ang + 2.4, 'void', { r: 44, life: 0.35, delay: 0.1 }); this.burst(x, y, 20, 'blood', 26, 3.4); this.jolt(4); break;
      case 'smite': this.anim('impact', x, y, 'light', 0.3, { z: 18, s: 1.1 }); this.beam(x, y, 'light', { w: 10, life: 0.35 }); this.burst(x, y, 10, 'light', 14); break;
      case 'mend': case 'repair': { const q = b || P; this.rune(q.x, q.y, 1.1, 'heal', 0.7); this.rise(q.x, q.y, 0.6, 'heal', 18); this.ring(q.x, q.y, 1, 'heal'); break; }
      case 'choir': this.rune(P.x, P.y, 5, 'light', 1.1); this.ring(P.x, P.y, 7, 'light', 0.8); this.ring(P.x, P.y, 5, 'heal', 0.8, { delay: 0.12 }); this.rise(P.x, P.y, 3, 'heal', 34); break;
      case 'revive': { const q = b || P; this.rune(q.x, q.y, 1.8, 'light', 1.4); this.beam(q.x, q.y, 'light', { life: 1 }); this.rise(q.x, q.y, 0.9, 'light', 30); break; }
      case 'purge': { const q = b || P; this.ring(q.x, q.y, 1.4, 'frost'); this.rise(q.x, q.y, 0.6, 'frost', 18); break; }
      case 'quake': this.jolt(9); for (let i = 0; i < 8; i++) this.puff(P.x + Math.cos(i * 0.785) * 2.6, P.y + Math.sin(i * 0.785) * 2.6, 1, 0.2); for (let i = 0; i < 3; i++) this.ring(P.x, P.y, 3.6 - i * 0.7, 'terra', 0.5, { delay: i * 0.08 }); for (let i = 0; i < 16; i++) { const t = Math.random() * TAU, d = rnd(0.8, 3.4); this.spike(P.x + Math.cos(t) * d, P.y + Math.sin(t) * d, 'terra', { delay: d * 0.06, life: 0.6 }); } break;
      case 'rw_wall': this.boom(x, y, 2.2, 'light'); this.ring(x, y, r, 'gold', 0.6); this.ring(x, y, r * 0.7, 'light', 0.7, { delay: 0.08 }); for (let i = 0; i < 12; i++) this.spike(x + Math.cos(i * 0.524) * r * 0.8, y + Math.sin(i * 0.524) * r * 0.8, 'light', { life: 0.9, delay: i * 0.012 }); this.beam(x, y, 'gold', { w: 20, life: 0.5 }); break;
      case 'rw_collapse': this.anim('vortex', x, y, 'void', 0.9, { floor: true, r: r * 0.9, loop: 0.5 }); this.ring(x, y, r, 'void', 0.4); this.boom(x, y, r * 0.8, 'void'); this.burst(x, y, 24, 'light', 26, 3.4); this.jolt(3); break;
      case 'rw_starfall': this.add('fall', { x, y, c: RAMP.light, life: 0.28, arrow: true }); this.beam(x, y, 'light', { w: 14, life: 0.45 }); this.boom(x, y, r, 'light'); this.anim('impact', x, y, 'gold', 0.35, { z: 14, s: 1.3 }); break;
      case 'rw_echo': for (let i = 0; i < 3; i++) this.slash(x, y, ang + i * 2.1, i % 2 ? 'void' : 'blood', { r: 42, life: 0.32, delay: i * 0.08 }); this.puff(x, y, 6, 0.8, 'void'); this.burst(x, y, 20, 'void', 20, 3); break;
      case 'rw_dawn': this.rune(P.x, P.y, 3.4, 'light', 1.2); this.rise(P.x, P.y, 2.4, 'light', 34); this.ring(P.x, P.y, r, 'gold', 0.8); if (b) { this.beam(b.x, b.y, 'light', { w: 18, life: 0.6 }); this.boom(b.x, b.y, 1.4, 'light'); } break;
      case 'rw_aftershock': this.boom(x, y, r * 0.8, 'terra'); for (let i = 0; i < 3; i++) this.ring(x, y, r * (0.5 + i * 0.25), i % 2 ? 'gold' : 'terra', 0.55, { delay: i * 0.1 }); for (let i = 0; i < 9; i++) this.spike(x + rnd(-r, r) * 0.7, y + rnd(-r, r) * 0.7, 'terra'); this.puff(x, y, 7, r * 0.7); this.jolt(5); break;
      case 'rw_encore': { let p = { x: P.x, y: P.y }; (m.to || []).forEach(([u, v], i) => { this.shot(p, { x: u, y: v }, i % 2 ? 'gold' : 'volt', { note: true, s: 7, trail: 'volt', speed: 26, delay: i * 0.07, end: (q) => { this.bolt(q.x, q.y); this.ring(q.x, q.y, 0.9, 'volt'); } }); p = { x: u, y: v }; }); this.waves(P.x, P.y, 2, 'volt', 3); break; }
      case 'rw_ninetenth': this.boom(x, y, r, 'fire'); this.ring(x, y, r, 'gold', 0.4); this.puff(x, y, 7, 0.8); this.burst(x, y, 20, 'gold', 30, 4); this.jolt(4); break;
      // what unique gear does by itself: m.el is its colour
      case 'uq_bolt': if (b) this.shot(P, b, m.el, { s: 7, trail: m.el, arc: 18, speed: 20, end: (q) => { this.burst(q.x, q.y, 18, m.el, 14); this.ring(q.x, q.y, 0.9, m.el, 0.35); } }); break;
      case 'uq_burst': this.boom(x, y, r, m.el); this.burst(x, y, 16, m.el, 22, 3); break;
      case 'uq_nova': this.waves(P.x, P.y, r, m.el, 3); this.rune(P.x, P.y, r * 0.7, m.el, 0.6); for (let i = 0; i < 9; i++) { const t = i * 0.698; this.burst(P.x + Math.cos(t) * r * 0.75, P.y + Math.sin(t) * r * 0.75, 10, m.el, 4, 1.6); } break;
      case 'uq_chain': { let p = { x: P.x, y: P.y }; (m.to || []).forEach(([u, v], i) => { this.shot(p, { x: u, y: v }, m.el, { s: 6, trail: m.el, speed: 28, delay: i * 0.06, end: (q) => { if (m.el === 'volt') this.bolt(q.x, q.y); this.ring(q.x, q.y, 0.8, m.el, 0.35); } }); p = { x: u, y: v }; }); break; }
      case 'uq_fall': this.add('fall', { x, y, c: ramp(m.el), life: 0.26, arrow: true }); this.boom(x, y, r, m.el); this.burst(x, y, 12, m.el, 12); break;
      case 'uq_pool': this.fields.set(`u${Math.random()}`, { k: '', el: m.el, x, y, r, ms: m.ms, t: 0, life: (m.ms || 3000) / 1000 }); this.rune(x, y, r, m.el, (m.ms || 3000) / 1000); this.rise(x, y, r * 0.8, m.el, 26); break;
      case 'uq_shield': this.ring(P.x, P.y, 1.2, 'light', 0.5); this.rune(P.x, P.y, 1.5, 'light', 0.9); this.rise(P.x, P.y, 0.7, 'gold', 16); break;
      case 'uq_pull': this.suck(x, y, r, 'void', 34); this.anim('vortex', x, y, 'void', 0.6, { floor: true, r: r * 0.5, loop: 0.5 }); break;
      case 'uq_reap': this.slash(x, y, ang, 'void', { r: 54, life: 0.4 }); this.slash(x, y, ang + 2.6, 'light', { r: 50, life: 0.36, delay: 0.09 }); this.burst(x, y, 22, 'void', 30, 3.6); this.jolt(3); break;
      case 'rw_firstpage': cook(this, 'pages6:light puddle:void ring2:void', m, a, null, P, 'void', ang); break;
      case 'sic': if (a && b) { this.shot(a, b, 'void', { s: 5, trail: 'void', arc: 16, speed: 18, end: (q) => { this.anim('impact', q.x, q.y, 'gold', 0.3, { z: 20, s: 1 }); this.burst(q.x, q.y, 18, 'gold', 9); } }); } break;
      case 'pop': this.boom(x, y, 1.8, 'void'); this.burst(x, y, 12, 'void', 22, 3); this.ring(x, y, r, 'light', 0.4); break;
      case 'rw_homecoming': this.rune(x, y, r * 0.8, 'heal', 1.2); for (let i = 0; i < 7; i++) { const t = i * 0.9; this.shot({ x: x + Math.cos(t) * (r + 2), y: y + Math.sin(t) * (r + 2) }, { x: x + Math.cos(t) * 0.5, y: y + Math.sin(t) * 0.5 }, i % 2 ? 'heal' : 'cyan', { s: 6, trail: 'heal', arc: 22, speed: 13, delay: i * 0.04 }); } this.ring(x, y, r, 'terra', 0.7); this.burst(x, y, 16, 'heal', 26, 3); break;
      case 'mount': this.ring(x, y, 0.9, 'cyan', 0.4); this.burst(x, y, 12, 'light', 8, 2); break;
      case 'slam': this.boom(x, y, r, m.el || 'fire'); this.jolt(r > 2 ? 8 : 3); break;
      case 'rift': for (let i = 0; i < 3; i++) this.ring(x, y, r - i * 0.8, 'void', 0.7, { delay: i * 0.1 }); this.burst(x, y, 20, 'void', 40, 4); this.add('rift', { x, y, c: RAMP.void, life: 0.7, light: 120 }); this.jolt(5); break;
      case 'love': this.rise(P.x, P.y, 0.7, 'blood', 16); this.ring(P.x, P.y, 1.1, 'gold'); break;
      case 'splash': this.burst(x, y, 4, 'frost', 26, 1.4); this.ring(x, y, 1.1, 'frost', 0.6); break;
      case 'refine_ok': this.rise(x, y, 0.7, 'gold', 26); this.ring(x, y, 1.2, 'gold'); break;
      case 'refine_bad': this.burst(x, y, 14, 'terra', 18); break;
      case 'megaturret': case 'turret': this.ring(x, y, 1.2, 'gold'); this.burst(x, y, 4, 'gold', 14); break;
      default: if (s && s.type === 'buff') { const q = b || P; for (const h of s.aim === 'party' ? [2.6, 1.4] : [1.2]) this.ring(q.x, q.y, h, el, 0.6); this.rune(q.x, q.y, s.aim === 'party' ? 2.4 : 1.2, el, 0.8); this.rise(q.x, q.y, 0.7, el, 22); } else if (s && s.type === 'hit') { this.burst(x, y, 16, el, 14); this.ring(x, y, r, el); this.anim('impact', x, y, el, 0.3, { z: 18, s: 1 }); }
    }
  }
  glyph(g, x, y, s, c) { // an eighth note
    x = Math.round(x); y = Math.round(y); const h = Math.round(s * 2.2), w = Math.max(3, Math.round(s * 0.75)); for (const [o, col] of [[1, c[3] || c[2]], [0, c[1]]]) { g.fillStyle = col; ell(g, x - o * 0, y + o, w + o, Math.max(2, w * 0.7) + o); g.fill(); g.fillRect(x + w - 2 - o, y - h - o, 2 + o * 2, h + o); g.fillRect(x + w - o, y - h - o, Math.round(w * 0.9) + o * 2, 2 + o * 2); g.fillRect(x + w + Math.round(w * 0.7) - o, y - h + 1, 2 + o * 2, Math.round(h * 0.35) + o); } g.fillStyle = c[0]; g.fillRect(x - w + 2, y - 1, 2, 1);
  }
  waves(x, y, r, c, n = 3) { for (let i = 0; i < n; i++) this.ring(x, y, r * (0.55 + 0.45 * (i + 1) / n), c, 0.55, { delay: i * 0.09 }); }
  notes(x, y, r, c, n) { for (let i = 0; i < n; i++) { const t = Math.random() * TAU, d = Math.sqrt(Math.random()) * r; this.add('note', { x: x + Math.cos(t) * d, y: y + Math.sin(t) * d, c: ramp(c), life: rnd(0.8, 1.4), delay: Math.random() * 0.35, h: rnd(26, 54), s: rnd(4, 6.5), w: rnd(3, 8) }); } }
  boom(x, y, r, c) { this.ring(x, y, r, c, 0.4); this.ring(x, y, r * 0.7, c, 0.5, { delay: 0.06 }); const k = Math.min(2, Math.max(0.6, r * 0.72)); this.anim('boom', x, y, ramp(c) ? c : 'fire', 0.55 + k * 0.08, { s: k, z: 6, light: 130 }); if (r > 2.4) for (let i = 0; i < 5; i++) { const a = i * 1.257 + Math.random(), d = r * rnd(0.5, 0.75); this.anim('boom', x + Math.cos(a) * d, y + Math.sin(a) * d, ramp(c) ? c : 'fire', 0.5, { s: rnd(0.6, 1), z: 4, delay: 0.05 + Math.random() * 0.14 }); } this.burst(x, y, 8, ramp(c) ? c : 'fire', 30, r * 1.8); this.jolt(4); }
  jolt(n) { if (this.calm) return; this.shake = Math.min(12, Math.max(this.shake, n)); }
  levelUp(q, big) { this.rune(q.x, q.y, big ? 2.6 : 1.8, big ? 'gold' : 'cyan', 1.4); this.beam(q.x, q.y, big ? 'gold' : 'cyan', { life: 1.1, w: big ? 26 : 16 }); this.rise(q.x, q.y, 1, big ? 'gold' : 'cyan', big ? 50 : 26); this.ring(q.x, q.y, 2, big ? 'gold' : 'cyan', 0.8); if (big) for (let i = 0; i < 8; i++) this.add('feather', { x: q.x, y: q.y, i, c: RAMP.light, life: 1.4 }); }
  evolve(q) { this.rune(q.x, q.y, 4, 'light', 2.2); this.rune(q.x, q.y, 2.4, 'void', 2.2, { loop: 0.7 }); for (let i = 0; i < 5; i++) this.ring(q.x, q.y, 1.5 + i, ['cyan', 'void', 'light', 'gold', 'cyan'][i], 0.9, { delay: i * 0.14 }); this.beam(q.x, q.y, 'light', { life: 2, w: 44, light: 220 }); this.rise(q.x, q.y, 2, 'light', 70, { life: 1.6 }); this.rise(q.x, q.y, 2, 'void', 50, { life: 1.6 }); this.jolt(7); }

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
    const v = SKILLS[f.k] && SKILLS[f.k].v; if (v) { simmer(this, v, f, dt, at, go); return; }
    switch (f.k) {
      case 'thunder': case 'magfield': if (go(f.k === 'thunder' ? 7 : 3)) this.bolt(...at(), 'volt'); break; case 'meteor': if (go(4)) { const [x, y] = at(); this.add('fall', { x, y, c: RAMP.fire, life: 0.45, big: true, light: 60, b: { x, y }, end: (q) => this.boom(q.x, q.y, 1.5, 'fire') }); } break;
      case 'blackhole': if (go(40)) this.suck(f.x, f.y, f.r, 'void', 2); break; case 'orbital': case 'judgement': if (go(6)) this.beam(...at(), 'light', { w: f.k === 'orbital' ? 12 : 18, life: 0.35 }); break;
      case 'sanctuary': if (go(20)) this.rise(...at(), 0.1, Math.random() < 0.5 ? 'light' : 'heal', 1); break; case 'eclipse': if (go(30)) { const [x, y] = at(); this.part(x, y, 0, { vz: rnd(20, 50), c: RAMP.void, life: 0.7 }); } if (go(6)) this.slash(...at(), Math.random() * 6, 'void'); break;
      case 'refrain': if (go(5)) this.notes(...at(), 0.1, Math.random() < 0.5 ? 'heal' : 'light', 1); if (go(8)) this.rise(...at(), 0.1, 'heal', 1); if (go(1.4)) this.ring(f.x, f.y, f.r, 'heal', 0.8); break;
      case 'feedback': if (go(3)) this.waves(f.x, f.y, f.r, 'volt', 2); if (go(4)) this.bolt(...at(), 'volt'); if (go(6)) this.notes(...at(), 0.1, 'volt', 1); break;
      case 'sporecloud': if (go(12)) { const [x, y] = at(); this.puff(x, y, 1, 0.4, 'terra'); } if (go(26)) { const [x, y] = at(); this.part(x, y, rnd(2, 20), { vx: rnd(-0.3, 0.3), vy: rnd(-0.3, 0.3), vz: rnd(4, 14), c: Math.random() < 0.3 ? RAMP.void : RAMP.terra, life: 1.2 }); } break;
      case 'wildhunt': if (go(9)) { const o = rnd(-f.r, f.r) * 0.8, c = ['cyan', 'light', 'heal'][Math.floor(Math.random() * 3)], A_ = { x: f.x - f.r * 1.3, y: f.y + o }, B_ = { x: f.x + f.r * 1.3, y: f.y + o + rnd(-0.6, 0.6) }; this.shot(A_, B_, c, { hound: true, s: 9, trail: c, speed: 13, z: 8, light: 50, end: (q) => this.burst(q.x, q.y, 8, c, 10) }); } if (go(10)) this.puff(...at(), 1, 0.3); break;
      default: if (go(8)) this.rise(...at(), 0.1, f.el || 'volt', 1);
    }
  }
  drawFloor(g, cx, cy) { // on the ground, under every sprite
    for (const f of this.fields.values()) { const [sx, sy] = iso(f.x, f.y), X = Math.round(sx - cx), Y = Math.round(sy - cy), W = f.r * 45.25, c = RAMP[f.el || SKILLS[f.k]?.el] || RAMP.light, a = Math.min(1, f.t * 4, (f.life - f.t) * 3);
      const v = SKILLS[f.k]?.v, pit = v && words(v).some((q) => q.w === 'suck' || q.w === 'vortex'), dark = f.k === 'blackhole' || f.k === 'eclipse' || pit, L = FIELD[f.k] || (dark ? 'vortex' : 'rune'), n = L === 'vortex' ? 112 : 104; const soft = f.fw && !dark ? 0.45 : 1; g.globalAlpha = 0.3 * a * soft; g.fillStyle = dark ? '#1a0a30' : c[1]; ell(g, X, Y, W, W / 2); g.fill(); g.globalAlpha = 0.85 * a * soft; if (f.k !== 'snare') drawFx(g, L, Math.floor(f.t * (L === 'vortex' ? 14 : 7)) % 8, c, X, Y, W / n); else { g.strokeStyle = c[1]; g.lineWidth = 2; ell(g, X, Y, W, W / 2); g.stroke(); }
      if (f.k === 'blackhole') { g.globalAlpha = a; g.fillStyle = '#07030f'; ell(g, X, Y - 16, 22 + Math.sin(f.t * 9) * 2, 20); g.fill(); g.lineWidth = 2; g.strokeStyle = c[1]; ell(g, X, Y - 16, 34, 11); g.stroke(); } if (SKILLS[f.k]?.trap) { g.globalAlpha = a; drawPic(g, f.k, X, Y - 10 - Math.max(0, 0.25 - f.t) * 300, { sx: 0.85 }); } }
    for (const e of this.e) if (e.k === 'anim' && e.floor && !(e.delay > 0) && A.fx) { const [sx, sy] = iso(e.x, e.y), f = e.t / e.life, n = A.fx.n[e.n], W = (e.r * 45.25) / (e.n === 'vortex' ? 112 : 104), k = W * (0.6 + 0.4 * Math.min(1, f * 5)); g.globalAlpha = Math.min(1, f * 8, (1 - f) * 4) * 0.9; drawFx(g, e.n, Math.floor((e.t / (e.loop || e.life)) * n) % n, e.c, Math.round(sx - cx), Math.round(sy - cy), k); }
    for (const e of this.e) if (e.floor && e.k === 'tele' && !(e.delay > 0)) { const [sx, sy] = iso(e.x, e.y), X = Math.round(sx - cx), Y = Math.round(sy - cy), W = e.r * 45.25, f = e.t / e.life;
      if (e.w) { const cs = Math.cos(e.a), sn = Math.sin(e.a), lane = (k) => { g.beginPath(); for (const [u, v] of [[0, -1], [k, -1], [k, 1], [0, 1]]) { const [a, b] = iso(e.x + cs * u * e.r - sn * v * e.w, e.y + sn * u * e.r + cs * v * e.w); g.lineTo(Math.round(a - cx), Math.round(b - cy)); } g.closePath(); }; g.globalAlpha = 0.25; g.fillStyle = '#ff2f4d'; lane(1); g.fill(); g.globalAlpha = 1; g.strokeStyle = '#ffd0d6'; g.lineWidth = 2; g.stroke(); g.globalAlpha = 0.45; lane(f); g.fill(); continue; }
      if (e.i) { const I = e.i * 45.25, band = (R) => { g.beginPath(); g.ellipse(X, Y, R, R / 2, 0, 0, TAU); g.ellipse(X, Y, I, I / 2, 0, 0, TAU, true); }; g.fillStyle = '#ff2f4d'; g.globalAlpha = 0.25; band(W); g.fill(); g.globalAlpha = 0.45; band(I + (W - I) * f); g.fill(); g.globalAlpha = 1; g.strokeStyle = '#ffd0d6'; g.lineWidth = 2; ell(g, X, Y, W, W / 2); g.stroke(); ell(g, X, Y, I, I / 2); g.stroke(); continue; }
      g.globalAlpha = 0.25; g.fillStyle = '#ff2f4d'; ell(g, X, Y, W, W / 2); g.fill(); g.globalAlpha = 0.45; ell(g, X, Y, W * f, (W * f) / 2); g.fill(); g.globalAlpha = 1; g.strokeStyle = '#ffd0d6'; g.lineWidth = 2; ell(g, X, Y, W, W / 2); g.stroke(); }
    g.globalAlpha = 1;
  }
  draw(g, cx, cy, lights) {
    for (const e of this.e) {
      if (e.delay > 0 || e.floor) continue; const f = e.t / e.life, c = e.c; let [X, Y] = iso(e.x ?? 0, e.y ?? 0); X = Math.round(X - cx); Y = Math.round(Y - cy); if (e.light && e.k !== 'rail') lights.push([X, Y - 16, e.light * (1 - f * 0.5), c[1]]); g.globalAlpha = 1;
      if (e.k === 'ring') { const r = e.r * 45.25 * (1 - (1 - f) ** 3); g.globalAlpha = 1 - f; g.lineWidth = Math.max(1, 5 * (1 - f)); g.strokeStyle = c[1]; ell(g, X, Y, r, r / 2); g.stroke(); g.lineWidth = 1; g.strokeStyle = c[0]; ell(g, X, Y, r * 0.94, r * 0.47); g.stroke(); }
      else if (e.k === 'slash') { const k = e.r / 34; drawFx(g, 'slash', Math.min(6, Math.floor(f * 7)), c, X, Y - e.z, k, k * (e.flip ? -1 : 1), e.d); }
      else if (e.k === 'anim') { const n = A.fx ? A.fx.n[e.n] : 1, i = e.loop ? Math.floor((e.t / e.loop) * n) % n : Math.min(n - 1, Math.floor(f * n)); if (e.fade) g.globalAlpha = Math.min(1, (1 - f) * 3); drawFx(g, e.n, i, c, X, Y - e.z, e.s * (e.flip ? -1 : 1), e.s); }
      else if (e.k === 'spin') { const R = e.r * 45.25; for (let j = 0; j < (e.n || 1); j++) for (let i = 0; i < 20; i++) { const a = f * 9 + (j * TAU) / (e.n || 1) - i * 0.13; g.globalAlpha = (1 - i / 20) * (1 - f * f); g.fillStyle = i < 5 ? c[0] : c[1]; const w = 6 - i * 0.22; g.fillRect(Math.round(X + Math.cos(a) * R * 0.85 - w / 2), Math.round(Y - 18 + Math.sin(a) * R * 0.42 - w / 2), w, w); } }
      else if (e.k === 'bolt') { g.globalAlpha = f < 0.5 ? 1 : 2 - f * 2; for (const [w, col] of [[5, c[2]], [2, c[0]]]) { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); let px = X + Math.sin(e.seed) * 30, py = Y - 230; g.moveTo(px, py); for (let i = 1; i <= 9; i++) { const q = i / 9; g.lineTo(X + Math.sin(e.seed) * 30 * (1 - q) + (i < 9 ? Math.sin(e.seed * 7 + i * 5 + Math.floor(e.t * 24)) * 13 : 0), Y - 230 * (1 - q)); } g.stroke(); } }
      else if (e.k === 'beam') { const q = f < 0.15 ? f / 0.15 : f > 0.55 ? (1 - f) / 0.45 : 1, w = (e.w / 15) * (0.25 + 0.75 * q), i = Math.floor(e.t * 22) % 8; g.globalAlpha = Math.min(1, q * 1.6); g.globalCompositeOperation = 'lighter'; g.globalAlpha *= 0.35; g.fillStyle = c[2]; ell(g, X, Y, w * 34, w * 17); g.fill(); g.globalCompositeOperation = 'source-over'; g.globalAlpha = Math.min(1, q * 1.6); drawFx(g, 'pillar', i, c, X, Y, w, 1.5); }
      else if (e.k === 'spike') { const up = f < 0.2 ? f / 0.2 : f > 0.75 ? (1 - f) / 0.25 : 1, k = e.h / 36; e.v ??= Math.floor(Math.random() * 6); g.save(); g.beginPath(); g.rect(X - 60, Y - 160, 120, 164); g.clip(); drawFx(g, 'crystal', e.v, c, X, Y + 2 + Math.round((1 - up) * 50 * k), e.lean > 0 ? k : -k, k); g.restore(); }
      else if (e.k === 'shot') { const Z = Y - Math.round(e.h ?? e.z), [bx, by] = iso(e.b.x - e.a.x, e.b.y - e.a.y), a = Math.atan2(by, bx); if (e.thing) drawPic(g, e.thing, X, Z, { a: e.t * e.turn }); else if (e.note) this.glyph(g, X, Z, e.s, c); else if (e.pic) PIC[e.pic](g, X, Z, a, c, e.t, bx < 0 ? -1 : 1); else if (e.hound) { const w = bx < 0 ? -1 : 1, up = Math.sin(e.t * 22) * 3; g.globalAlpha = 0.85 * Math.min(1, (1 - f) * 5, f * 6); for (const [k, col] of [[2, c[2]], [0, c[1]]]) { g.fillStyle = col; ell(g, X, Z - 8 + up, 13 + k, 6 + k); g.fill(); ell(g, X + 13 * w, Z - 14 + up, 6 + k, 5 + k); g.fill(); g.fillRect(X + 12 * w - 2, Z - 23 + up - k, 3, 6); g.fillRect(X - 11 - k, Z - 5 + up, 3 + k, 8 - up); g.fillRect(X + 8, Z - 5 + up, 3 + k, 8 + up); g.fillRect(X - (w > 0 ? 22 : -14), Z - 14 + up, 9, 3); } g.fillStyle = c[0]; g.fillRect(X + 15 * w, Z - 16 + up, 2, 2); g.globalAlpha = 1; } else if (e.arrow) { for (const [w, col, L] of [[3, c[2], 16], [1, c[0], 18]]) { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(X, Z); g.lineTo(X - Math.cos(a) * L, Z - Math.sin(a) * L); g.stroke(); } } else if (!e.bomb && e.s >= 5) { drawFx(g, 'orb', Math.floor(e.t * 18) % 6, c, X, Z, e.s / 8.5); } else { g.fillStyle = e.bomb ? '#2a2a3c' : c[2]; ell(g, X, Z, e.s + 2, e.s + 2); g.fill(); g.fillStyle = e.bomb ? '#ffb347' : c[1]; ell(g, X - 1, Z - 1, e.s * 0.7, e.s * 0.7); g.fill(); g.fillStyle = c[0]; g.fillRect(X - 1, Z - 2, 2, 2); } }
      else if (e.k === 'bit') drawBit(g, e, X, Y, f); else if (e.k === 'thing') drawThing(g, e, X, Y, f);
      else if (e.k === 'lock') { const r = e.r * 45 * (1.9 - 0.9 * Math.min(1, f * 3)); g.globalAlpha = Math.min(1, (1 - f) * 3); g.strokeStyle = c[1]; g.lineWidth = 2; ell(g, X, Y - 18, r, r * 0.6); g.stroke(); ell(g, X, Y - 18, r * 0.45, r * 0.27); g.stroke(); for (const [u, v] of [[1, 0], [-1, 0], [0, 0.6], [0, -0.6]]) { g.fillStyle = c[0]; g.fillRect(Math.round(X + u * r - (u ? 6 : 1)), Math.round(Y - 18 + v * r - (v ? 5 : 1)), u ? 12 : 2, v ? 10 : 2); } }
      else if (e.k === 'note') { g.globalAlpha = Math.min(1, f * 6, (1 - f) * 2.5); this.glyph(g, X + Math.sin(e.t * e.w) * 5, Y - 14 - f * e.h, e.s, c); }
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
