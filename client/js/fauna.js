// Background life. Purely decorative and local to each player: nothing here reaches the server.
import { A } from './assets.js';
import { iso, ell } from './vfx.js';

const TAU = Math.PI * 2, rnd = (a, b) => a + Math.random() * (b - a), pick = (l) => l[Math.floor(Math.random() * l.length)];
const dirOf = (dx, dy) => (Math.round(Math.atan2((dx + dy) / 2, dx - dy) / (Math.PI / 4)) + 8) % 8;
// ground: groups that peck about and bolt when you get close. sky: flocks that pass over. flutter: butterflies. school: fish. lane: traffic. big: now and then.
const LIFE = {
  haven: { ground: ['pigeon', 'pigeon', 'sparrow'], sky: ['gull', 'pigeon'], flutter: ['fly_a', 'fly_c'], big: 'whale' }, vael: { ground: ['gull', 'finch'], sky: ['gull', 'finch'], big: 'whale', every: 40 },
  meadow: { ground: ['sparrow', 'finch'], sky: ['sparrow', 'gull'], flutter: ['fly_a', 'fly_b', 'fly_c'], big: 'whale', every: 110 }, rustwood: { ground: ['crow', 'sparrow'], sky: ['crow'], flutter: ['fly_a'] }, mire: { ground: ['crow'], flutter: ['fly_b', 'fly_b'] },
  dunes: { ground: ['lizard'], sky: ['vulture'] }, coast: { ground: ['crab', 'crab', 'gull'], sky: ['gull'] }, dome: { ground: ['parrot'], sky: ['parrot'], flutter: ['fly_a', 'fly_b', 'fly_c'] }, frost: { ground: ['finch'], sky: ['finch'], big: 'whale', every: 120 }, keep: { ground: ['crow'], sky: ['crow'] },
  orchard: { ground: ['sparrow', 'finch'], sky: ['finch', 'gull'], flutter: ['fly_a', 'fly_b', 'fly_c'] }, copper: { ground: ['lizard', 'crow'], sky: ['vulture', 'vulture'] }, comb: { flutter: ['fly_a', 'fly_a', 'fly_c'] }, salt: { ground: ['gull', 'crab'], sky: ['gull'], big: 'ray', every: 60 }, inkwood: { ground: ['crow', 'sparrow'], sky: ['crow', 'finch'], flutter: ['fly_b', 'fly_c'] }, backstage: { flutter: ['fly_c'] }, ebb: { ground: ['gull', 'crab'], sky: ['gull'], flutter: ['fly_b'] }, willow: { ground: ['sparrow', 'finch'], sky: ['gull', 'finch'], flutter: ['fly_b', 'fly_c'] }, verdigris: { ground: ['parrot', 'lizard'], sky: ['parrot'], flutter: ['fly_a', 'fly_b', 'fly_c'] },
  lastlight: { ground: ['gull', 'pigeon'], sky: ['gull'], flutter: ['fly_b'], big: 'whale', every: 50 }, leftover: { ground: ['sparrow', 'finch', 'pigeon'], sky: ['finch', 'sparrow'], flutter: ['fly_a', 'fly_b', 'fly_c'] }, nightglass: { big: 'ray', every: 30 },
  choir: { school: ['fish_a', 'fish_b'], big: 'ray', every: 22 }, yule: { ground: ['finch', 'sparrow'] }, derby: { ground: ['gull', 'pigeon'], sky: ['gull', 'finch'], flutter: ['fly_a', 'fly_b', 'fly_c'], big: 'whale', every: 60 }, isles: { ground: ['gull', 'finch'], sky: ['gull', 'gull', 'finch'], flutter: ['fly_a', 'fly_c'], big: 'whale', every: 50 }, gloam: { ground: ['crow', 'crow'], sky: ['crow'], flutter: ['fly_b', 'fly_c'] }, warrens: { ground: ['pigeon'], lane: ['car_a', 'car_b', 'car_c'] }, orbit: { big: 'ray', every: 16 }, dream: { big: 'whale', every: 45, flutter: ['fly_b', 'fly_c'], sky: ['ray'] }, glowcap: { flutter: ['fly_b'] },
};
const RUNS = { crab: 1, lizard: 1 };

export class Fauna {
  constructor() { this.all = []; this.map = null; }
  set(id, m) { if (this.map === m) return; this.map = m; this.L = LIFE[id] || {}; this.all = []; this.next = { sky: rnd(2, 7), lane: 0, big: rnd(6, 20) }; this.t = 0; this.first = true; }
  open(x, y) { const m = this.map; x |= 0; y |= 0; return x > 1 && y > 1 && x < m.n - 2 && y < m.n - 2 && !m.block[y * m.n + x]; }
  spot(f, a, b) { for (let i = 0; i < 14; i++) { const t = Math.random() * TAU, d = rnd(a, b), x = f.x + Math.cos(t) * d, y = f.y + Math.sin(t) * d; if (this.open(x, y)) return [x, y]; } return null; }
  add(o) { if (this.all.length < 90) this.all.push({ fa: 1, k: '~', z: 0, vx: 0, vy: 0, vz: 0, p: Math.random() * 9, d: Math.floor(Math.random() * 8), t: 0, ...o }); }
  // a formation that enters on one side of the view and leaves on the other
  flock(kind, f, n, speed, z, o = {}) {
    const a = o.a ?? Math.random() * TAU, ca = Math.cos(a), sa = Math.sin(a), far = o.far || 22, off = rnd(-7, 7);
    for (let i = 0; i < n; i++) { const row = Math.ceil(i / 2) * (o.gap || 0.9), side = (i % 2 ? 1 : -1) * row * 0.8; this.add({ s: kind, m: 'fly', x: f.x - ca * (far + row) - sa * (off + side), y: f.y - sa * (far + row) + ca * (off + side), z: z + rnd(-6, 6), vx: ca * speed, vy: sa * speed, d: dirOf(ca, sa), die: (far * 2 + 8) / speed, a: o.alpha }); }
  }
  update(dt, f, foes) {
    const L = this.L, N = this.next; if (!this.map || !A.fauna) return; this.t += dt; const night = this.night > 0.6, count = (m) => this.all.reduce((q, e) => q + (e.m === m ? 1 : 0), 0);
    if (L.ground && !night && count('ground') < 14 && (this.first || Math.random() < dt * 0.5)) for (let q = this.first ? 3 : 1; q--;) { const c = this.spot(f, this.first ? 4 : 12, 17), s = pick(L.ground); if (c) for (let i = 0, n = RUNS[s] ? 2 : 3 + Math.floor(Math.random() * 4); i < n; i++) { const x = c[0] + rnd(-1.6, 1.6), y = c[1] + rnd(-1.6, 1.6); if (this.open(x, y)) this.add({ s, m: 'ground', x, y, nx: rnd(0.3, 2) }); } }
    if (L.flutter && count('flutter') < (night ? 0 : 9) && (this.first || Math.random() < dt)) for (let q = this.first ? 6 : 1; q--;) { const c = this.spot(f, this.first ? 2 : 11, 15); if (c) this.add({ s: pick(L.flutter), m: 'flutter', x: c[0], y: c[1], hx: c[0], hy: c[1], z: 14 }); }
    if (L.school && count('school') < 26 && (this.first || Math.random() < dt * 0.8)) for (let q = this.first ? 3 : 1; q--;) { const c = this.spot(f, this.first ? 3 : 12, 16), s = pick(L.school), g = { x: c ? c[0] : 0, y: c ? c[1] : 0, a: Math.random() * TAU }; if (c) for (let i = 0; i < 8; i++) this.add({ s, m: 'school', g, ox: rnd(-1.3, 1.3), oy: rnd(-1.3, 1.3), x: g.x, y: g.y, z: rnd(14, 44), lead: i === 0 }); }
    if (L.sky && (N.sky -= dt) < 0) { N.sky = rnd(12, 26); if (!night) { const s = pick(L.sky); this.flock(s, f, s === 'ray' ? 3 : s === 'vulture' ? 3 : 5 + Math.floor(Math.random() * 4), s === 'ray' ? 1.8 : 4.6, s === 'ray' ? 90 : 130, { gap: s === 'ray' ? 2.4 : 0.9 }); } }
    if (L.lane && (N.lane -= dt) < 0) { N.lane = rnd(0.5, 1.6); const a = pick([0, 1, 2, 3]) * (Math.PI / 2); this.flock(pick(L.lane), { x: f.x + rnd(-9, 9), y: f.y + rnd(-9, 9) }, 1, rnd(7, 10), 118 + (a > 2 ? 34 : 0) + (a % 3 ? 14 : 0), { a, far: 24 }); }
    if (L.big && !document.body.classList.contains('ontale') && (N.big -= dt) < 0) { N.big = (L.every || 70) * rnd(0.8, 1.4); if (L.big === 'whale') this.flock('whale', f, 1, 1.5, 96, { far: 24, a: pick([0, 1, 2, 3, 4, 5, 6, 7]) * (Math.PI / 4) }); else this.flock('ray', f, 1 + Math.floor(Math.random() * 3), 1.7, L.school ? 40 : 80, { gap: 2.6 }); }
    this.first = false;
    for (const e of this.all) {
      e.t += dt;
      if (e.m === 'fly') { e.x += e.vx * dt; e.y += e.vy * dt; if (e.t > e.die) e.gone = true; continue; } if (Math.abs(e.x - f.x) + Math.abs(e.y - f.y) > 36) { e.gone = true; continue; }
      if (e.m === 'ground' || e.m === 'school') { let near = null, bd = e.m === 'school' ? 1.5 : 2.3; for (const q of foes) { const d = Math.hypot(q.x - e.x, q.y - e.y); if (d < bd) { bd = d; near = q; } }
        if (e.m === 'ground' && near && !e.run) { const a = Math.atan2(e.y - near.y, e.x - near.x) + rnd(-0.5, 0.5); e.vx = Math.cos(a) * (RUNS[e.s] ? 3.4 : 3); e.vy = Math.sin(a) * (RUNS[e.s] ? 3.4 : 3); e.d = dirOf(e.vx, e.vy); if (RUNS[e.s]) e.run = rnd(0.7, 1.3); else { e.m = 'away'; e.t = 0; continue; } }
        if (e.m === 'school' && near) { const a = Math.atan2(e.y - near.y, e.x - near.x); e.vx += Math.cos(a) * dt * 26; e.vy += Math.sin(a) * dt * 26; } }
      if (e.m === 'away') { e.x += e.vx * dt; e.y += e.vy * dt; e.z += (40 + e.t * 40) * dt; if (e.t > 3.6) e.gone = true; }
      else if (e.m === 'ground') { if (e.run > 0) { e.run -= dt; const x = e.x + e.vx * dt, y = e.y + e.vy * dt; if (this.open(x, y)) { e.x = x; e.y = y; } if (e.run <= 0) e.run = 0; } else if ((e.nx -= dt) < 0) { e.nx = rnd(0.6, 3.2); if (Math.random() < 0.5) { e.pk = 0.45; } else { const a = Math.random() * TAU, x = e.x + Math.cos(a) * 0.5, y = e.y + Math.sin(a) * 0.5; e.d = dirOf(Math.cos(a), Math.sin(a)); if (this.open(x, y)) { e.hop = { x0: e.x, y0: e.y, x, y, t: 0 }; } } } if (e.pk > 0) e.pk -= dt; if (e.hop) { const h = e.hop; h.t = Math.min(1, h.t + dt * (RUNS[e.s] ? 2 : 4)); e.x = h.x0 + (h.x - h.x0) * h.t; e.y = h.y0 + (h.y - h.y0) * h.t; e.z = RUNS[e.s] ? 0 : Math.sin(h.t * Math.PI) * 4; if (h.t >= 1) e.hop = null; } }
      else if (e.m === 'flutter') { const a = e.t * 0.9 + e.p, x = e.hx + Math.cos(a) * 1.3 + Math.sin(a * 2.3) * 0.7, y = e.hy + Math.sin(a * 1.2) * 1.3; e.d = dirOf(x - e.x || 1, y - e.y); e.x = x; e.y = y; e.z = 15 + Math.sin(e.t * 2.6 + e.p) * 7; e.hx += Math.sin(e.t * 0.2 + e.p) * dt * 0.3; if (e.t > 40) e.gone = true; }
      else if (e.m === 'school') { const g = e.g; if (e.lead) { g.a += Math.sin(this.t * 0.5 + e.p) * dt * 0.9; const x = g.x + Math.cos(g.a) * dt * 1.2, y = g.y + Math.sin(g.a) * dt * 1.2; if (this.open(x, y)) { g.x = x; g.y = y; } else g.a += 1.6; } e.vx *= 1 - Math.min(1, dt * 2.4); e.vy *= 1 - Math.min(1, dt * 2.4); const tx = g.x + e.ox - e.x, ty = g.y + e.oy - e.y, mx = tx * dt * 1.6 + e.vx * dt, my = ty * dt * 1.6 + e.vy * dt; e.x += mx; e.y += my; if (Math.hypot(mx, my) > dt * 0.3) e.d = dirOf(mx, my); }
    }
    this.all = this.all.filter((e) => !e.gone);
  }
  frame(e) { const S = A.fauna && A.fauna[e.s]; if (!S) return null; let i = 0; const t = this.t + e.p, up = e.m === 'fly' || e.m === 'away'; if (e.s === 'whale') i = Math.floor(t * 2.2) % 4; else if (e.s === 'ray') i = Math.floor(t * 4) % 4; else if (e.s.startsWith('fish')) i = [0, 1, 2, 1][Math.floor(t * 9) % 4]; else if (e.s.startsWith('fly')) i = Math.floor(t * 12) % 4; else if (RUNS[e.s]) i = e.run > 0 || e.hop ? Math.floor(t * 14) % 2 : 0; else if (e.s === 'gull' || e.s === 'vulture') i = up ? (Math.sin(t * 0.8) > 0.2 ? 0 : Math.floor(t * 8) % 4) : 0; else if (!e.s.startsWith('car')) i = up ? 2 + (Math.floor(t * 13) % 4) : e.pk > 0 ? 1 : 0; return S[`${e.d}${i}`]; }
  shadows(g, cx, cy) { if (!A.fauna) return; g.fillStyle = '#120a34'; for (const e of this.all) { const [a, b] = iso(e.x, e.y), X = Math.round(a - cx + e.z * 0.5), Y = Math.round(b - cy), w = e.s === 'whale' ? 78 : e.s === 'ray' ? 22 : e.s.startsWith('car') ? 20 : e.s.startsWith('fly_') ? 3 : 6; g.globalAlpha = e.z > 60 ? 0.14 : 0.26; ell(g, X, Y, w, w * 0.45); g.fill(); } g.globalAlpha = 1; }
  draw(r, e) {
    const f = this.frame(e); if (!f) return; const g = r.g, [a, b] = iso(e.x, e.y), X = Math.round(a - r.cx), Y = Math.round(b - r.cy - e.z + (e.s === 'whale' ? Math.sin(this.t * 0.7) * 5 : 0)); if (X < -180 || X > r.W + 180 || Y < -120 || Y > r.H + 160) return;
    const car = e.s.startsWith('car'), edge = e.m === 'fly' ? Math.min(1, e.t * 1.5, (e.die - e.t) * 1.5) : Math.min(1, e.t * 2, e.m === 'away' ? (3.6 - e.t) * 1.4 : 1);
    if (car) { const [bx, by] = iso(-e.vx, -e.vy), L = Math.hypot(bx, by), c = { car_a: '#ff5fa0', car_b: '#4fe8ff', car_c: '#ffc84a' }[e.s]; g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 9; i++) { g.globalAlpha = 0.3 * (1 - i / 9) * edge; g.fillStyle = c; g.fillRect(Math.round(X + (bx / L) * (20 + i * 9)) - 4, Math.round(Y - 14 + (by / L) * (20 + i * 9)), 9, 3); } g.globalCompositeOperation = 'source-over'; r.lights.push([X, Y - 8, 70, c]); }
    // something huge overhead should never hide the fight below it
    g.globalAlpha = Math.max(0, edge) * (e.s === 'whale' ? 0.16 + 0.66 * Math.min(1, Math.max(0, Math.hypot(X - r.W / 2, (Y - r.H / 2) * 1.5) - 70) / 90) : car ? 0.92 : 1); g.drawImage(A.faunaImg, f[0], f[1], f[2], f[3], X + f[4], Y + f[5], f[2], f[3]); g.globalAlpha = 1;
  }
}
