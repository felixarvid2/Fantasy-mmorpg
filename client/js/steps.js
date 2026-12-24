// What feet leave behind: prints in soft ground, kicked-up dust, and splashes when it rains.
import { TERRAIN } from '../shared/maps.js';
import { MOBS } from '../shared/monsters.js';
import { iso } from './vfx.js';
import { foot } from './audio.js';
const LAWN = new Set(['meadow', 'moss', 'rustgrass', 'azure', 'litter', 'gloamgrass', 'skygrass', 'verdgrass', 'partygrass', 'field', 'dewgrass', 'rainsoil']);

// ground: [print colour, lit rim, strength, dust particle ramp]
const SOFT = {
  snow: ['#7f97cc', '#ffffff', 0.84, 'frost'], sand: ['#8a6230', '#fff0c8', 0.68, 'dust'], redsand: ['#7a3622', '#f0b090', 0.61, 'dust'], wetsand: ['#5e4526', '#e8cfa0', 0.81, 0], mud: ['#2e1f1a', '#8a6a54', 0.81, 0], gravesoil: ['#1c1016', '#6e4a50', 0.81, 0],
  glassrime: ['#24365c', '#d8f0ff', 0.5, 'light'],
  ash: ['#241a1c', '#7a6a68', 0.74, 'dust'], field: ['#4a3020', '#a08058', 0.68, 0], dirt: ['#3e2a18', '#b89468', 0.43, 0], path: ['#54401f', '#e0c898', 0.52, 0], cave: ['#1c2234', '#5a6890', 0.47, 0], dreamf: ['#8a6ac8', '#ffffff', 0.54, 'light'], reef: ['#1c5a5c', '#8fe0d0', 0.47, 0], bog: ['#1a2418', '#5a7048', 0.61, 0], strata: ['#6e3220', '#f0a878', 0.4, 'dust'], ballast: ['#2c2620', '#a89c8c', 0.36, 'dust'], waxf: ['#9a6420', '#fff0c0', 0.6, 0], saltpan: ['#8c98b8', '#ffffff', 0.6, 'frost'], inked: ['#141020', '#6a6088', 0.66, 0], page: ['#3a3450', '#ffffff', 0.4, 0],
};
const BY = TERRAIN.map((n) => SOFT[n] || null), HARD = new Set(['deck', 'deckrust', 'flag', 'plaza', 'chrome', 'grate', 'marble', 'cobble', 'asphalt', 'tilework', 'keepstone', 'oldcobble', 'patina', 'shipdeck', 'comb', 'gingham', 'nightglass', 'hushf', 'chalkf'].map((n) => TERRAIN.indexOf(n)));
const LIFE = 11, PAWS = new Set(['beast', 'dragon']);

export class Steps {
  constructor() { this.all = []; this.map = null; }
  set(m) { if (this.map !== m) { this.map = m; this.all.length = 0; } }
  update(r, dt, ents) {
    const m = this.map, wet = r.wx && r.wx.k === 'rain' && r.wx.p > 0.3; if (!m) return; for (const p of this.all) p.t += dt; while (this.all.length && (this.all[0].t > LIFE || this.all.length > 420)) this.all.shift();
    for (const e of ents) {
      if (e.k === 'd' || e.k === 'g' || e.k === 'n' || e.mo || e.anim !== 'walk') continue; const M = e.k === 'm' ? MOBS[e.m] : null; if (M && (M.fly || M.race === 'spirit')) continue; const big = M ? (M.boss ? 2.2 : { S: 0.7, M: 1, L: 1.5 }[M.size] || 1) : 1, gap = 0.36 * Math.max(0.8, big); if (e.fs == null || e.dist < e.fs) e.fs = e.dist; if (e.dist - e.fs < gap) continue; e.fs = e.dist; e.ft = !e.ft;
      const x = e.x | 0, y = e.y | 0, k = m.g[y * m.n + x], S = BY[k], a = (e.d - 1) * Math.PI / 4, fx = Math.cos(a), fy = Math.sin(a), o = (e.ft ? 1 : -1) * 0.075 * big, px = e.x - fy * o, py = e.y + fx * o; // direction 1 runs along world +x
      if (e.k === 'p' && e.i === r.own) foot(TERRAIN[k], LAWN.has(TERRAIN[k]), wet);
      if (S && !(M && M.race === 'slime')) this.all.push({ x: px, y: py, c: S[0], l: S[1], a: S[2], s: big, w: M && PAWS.has(M.race) ? 1 : 0, t: 0 });
      if (S && S[3] && Math.random() < 0.7) for (let i = 0; i < 2; i++) r.fx.part(px, py, 1, { vx: -fx * 0.5 + (Math.random() - 0.5) * 0.5, vy: -fy * 0.5 + (Math.random() - 0.5) * 0.5, vz: 9 + Math.random() * 9, g: 42, life: 0.38, s: 2, c: S[3] === 'dust' ? [S[1], S[0]] : ['#ffffff', S[0]] });
      else if (wet && HARD.has(k)) { r.fx.add('ring', { x: px, y: py, r: 0.2, c: ['#d8ecff', '#a8c8f0', '#7fa0d8'], life: 0.3 }); for (let i = 0; i < 2; i++) r.fx.part(px, py, 1, { vx: (Math.random() - 0.5) * 1.1, vy: (Math.random() - 0.5) * 1.1, vz: 16 + Math.random() * 14, g: 90, life: 0.3, s: 1, c: ['#ffffff', '#bcd8ff'] }); }
      if (big > 2) { r.fx.puff(px, py, 2, 0.4); if (Math.hypot(e.x - r.fo.x, e.y - r.fo.y) < 9) r.fx.jolt(1.6); }
    }
  }
  draw(g, cx, cy) {
    for (const p of this.all) { const [a, b] = iso(p.x, p.y), X = Math.round(a - cx), Y = Math.round(b - cy), al = p.a * Math.min(1, (LIFE - p.t) / 5); if (al <= 0) continue; const w = Math.round(4 * p.s), h = Math.max(2, Math.round(2 * p.s)), x0 = X - (w >> 1), y0 = Y - (h >> 1);
      if (p.w) { g.globalAlpha = al; g.fillStyle = p.c; g.fillRect(x0 + 1, y0 + 1, Math.max(2, w - 2), h - 1); g.fillRect(x0, y0 - 1, 1, 1); g.fillRect(x0 + (w >> 1), y0 - 1, 1, 1); g.fillRect(x0 + w - 1, y0, 1, 1); }
      else { g.globalAlpha = al * 0.7; g.fillStyle = p.l; g.fillRect(x0 + 1, y0 + h, w - 2, 1); g.globalAlpha = al; g.fillStyle = p.c; g.fillRect(x0, y0, w, h); g.globalAlpha = al * 0.5; g.fillRect(x0 + 1, y0 - 1, w - 2, 1); }
    } g.globalAlpha = 1;
  }
}
