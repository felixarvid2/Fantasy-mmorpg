// The sky over whoever is standing under it: rockets that go up, open as the flower that they were made from, and come down as sparks.
// And the programme: a sheet of paper with three tubes and thirty-two moments, where one draws one's own show.
import { SPECIES, COLOURS, FLOWERS, flower, flowerName, flowerPic } from '../shared/garden.js';
import { STEPS, LANES, STEP, SHOWS, ROCKET, canFire, cleanShow, makeShow, isNewYear, nextShow } from '../shared/rockets.js';
import { A, canvas } from './assets.js';
import { sfx } from './audio.js';

const TAU = Math.PI * 2, UP = 0.9, rnd = (a, b) => a + Math.random() * (b - a);
// light, itself, dark: a spark goes through all three
const HUES = [['#ffffff', '#fff3d8', '#b8a890'], ['#ffb0a0', '#ff4038', '#a81828'], ['#fff6b0', '#ffd42a', '#b87810'], ['#c4ecff', '#3f98ff', '#1c3cb0'], ['#ffdca0', '#ff8a20', '#a83c10'], ['#d8ffd0', '#38e080', '#107048'], ['#f0ccff', '#b060ff', '#5a1ca0'], ['#ffe890', '#7a68ff', '#3a24a8']];
const GOLD = ['#fff6d0', '#ffcf5a', '#a86a1c'];

// a spark is a hard little square with a soft light round it. The soft part is painted once for every colour
const HALO = new Map(), halo = (c) => { let q = HALO.get(c); if (!q) { q = canvas(12, 12); const g = q.getContext('2d'), s = g.createRadialGradient(6, 6, 0, 6, 6, 6); s.addColorStop(0, `${c}c0`); s.addColorStop(0.4, `${c}50`); s.addColorStop(1, `${c}00`); g.fillStyle = s; g.fillRect(0, 0, 12, 12); HALO.set(c, q); } return q; };

// ---- the shapes: a list of [x, y, what it is], one across. y goes down, as on every screen
const ball = (n, r = 1) => Array.from({ length: n }, (_, i) => { const y = 1 - (2 * (i + 0.5)) / n, a = i * 2.39996, q = Math.sqrt(1 - y * y); return [Math.cos(a) * q * r, y * r, 0]; });
const along = (P, n, k = 0) => { const L = []; let sum = 0; const seg = P.slice(1).map((b, i) => { const a = P[i], l = Math.hypot(b[0] - a[0], b[1] - a[1]); sum += l; return [a, b, l]; }); for (const [a, b, l] of seg) { const m = Math.max(1, Math.round((n * l) / sum)); for (let i = 0; i < m; i++) L.push([a[0] + ((b[0] - a[0]) * i) / m, a[1] + ((b[1] - a[1]) * i) / m, k]); } return L; };
const oval = (x, y, a, b, n, k = 0, from = 0, to = TAU) => Array.from({ length: n }, (_, i) => { const t = from + ((to - from) * i) / (n - (to - from < 6 ? 1 : 0)); return [x + Math.cos(t) * a, y + Math.sin(t) * b, k]; });
const SHAPE = [
  () => [...ball(96), ...ball(30, 0.5).map((q) => [q[0], q[1], 1])],
  () => Array.from({ length: 60 }, (_, i) => { const a = (i / 60) * TAU, q = 0.5 + 0.5 * Math.random(); return [Math.cos(a) * q, Math.sin(a) * q * 0.75 - 0.25, 0]; }),
  () => { const P = Array.from({ length: 11 }, (_, i) => { const a = (i / 10) * TAU - Math.PI / 2, r = i % 2 ? 0.42 : 1.05; return [Math.cos(a) * r, Math.sin(a) * r]; }); return [...along(P, 90), ...ball(8, 0.2).map((q) => [q[0], q[1], 1])]; },
  () => ball(84),
  () => { const t = rnd(-0.6, 0.6), c = Math.cos(t), s = Math.sin(t), f = (r, n, k) => oval(0, 0, r, r * 0.42, n, k).map(([x, y, q]) => [x * c - y * s, x * s + y * c, q]); return [...f(1.1, 58, 0), ...f(0.72, 32, 1)]; },
  () => Array.from({ length: 78 }, (_, i) => { const arm = i % 3, u = Math.floor(i / 3) / 26, a = (arm / 3) * TAU + u * 3.6; return [Math.cos(a) * u * 1.05, Math.sin(a) * u * 1.05, u < 0.12 ? 1 : 0]; }),
  () => { const L = []; for (let i = 0; i < 9; i++) { const a = -Math.PI / 2 + (i - 4) * 0.46; for (let j = 1; j < 9; j++) L.push([Math.cos(a) * j * 0.125, Math.sin(a) * j * 0.125 + 0.02 * j * Math.abs(i - 4) * 0.4, j > 6 ? 1 : 0]); } return L; },
  () => [0.98, 0.62].flatMap((k, j) => Array.from({ length: j ? 30 : 48 }, (_, i) => { const t = (i / (j ? 30 : 48)) * TAU; return [Math.sin(t) ** 3 * k, (-(13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t)) / 16) * k, j]; })),
  () => Array.from({ length: 16 }, (_, i) => { const a = (i / 16) * TAU; return [Math.cos(a), Math.sin(a), 0]; }),
  () => { const t = -0.32, c = Math.cos(t), s = Math.sin(t); return [...ball(46, 0.56), ...oval(0, 0, 1.2, 0.3, 48, 1).map(([x, y, k]) => [x * c - y * s, x * s + y * c, k])]; },
  () => [...[-1, 1].flatMap((s) => [...oval(0.52 * s, -0.34, 0.46, 0.42, 26), ...oval(0.38 * s, 0.4, 0.32, 0.3, 18), ...oval(0.56 * s, -0.34, 0.17, 0.16, 8, 1), ...along([[0.03 * s, -0.42], [0.12 * s, -0.75], [0.3 * s, -0.92]], 7, 1)]), ...along([[0, -0.45], [0, 0.6]], 12, 1)],
  () => [...oval(0, 0.1, 0.42, 0.55, 34), ...oval(0, 0.42, 0.24, 0.19, 14, 2), ...[-1, 1].flatMap((s) => [...along([[0.4 * s, -0.12], [0.82 * s, 0.02], [0.44 * s, 0.1]], 12), ...along([[0.16 * s, -0.42], [0.3 * s, -0.8], [0.62 * s, -0.98], [0.86 * s, -0.8], [0.8 * s, -0.54], [0.62 * s, -0.56]], 22, 1), ...oval(0.17 * s, 0, 0.055, 0.075, 5, 2), [0.08 * s, 0.4, 2]]), ...along([[-0.16, 0.62], [-0.06, 1.02], [0.06, 1.02], [0.16, 0.62]], 12, 2)],
];
// how it moves: [how wide, how long it lives, how much it sinks, how long a tail]
const WAY = [[58, 1.9, 0.3, 3], [60, 2.8, 1.05, 7], [54, 2.1, 0.14, 2], [54, 2.1, 0.26, 2], [58, 2.0, 0.18, 2], [58, 2.1, 0.16, 3], [66, 2.5, 0.6, 5], [48, 2.3, 0.12, 2], [54, 1.9, 0.1, 5], [46, 2.2, 0.14, 2], [54, 2.4, 0.1, 2], [58, 3.0, 0.08, 1]];

export class Sky {
  constructor(quiet) { this.shows = []; this.up = []; this.open = []; this.word = null; this.dark = 0; this.quiet = quiet; this.on = null; }
  get busy() { return this.shows.length + this.up.length + this.open.length > 0 || !!this.word; }
  start(m) { const q = []; this.flat = !!m.flat; /* small ones while somebody is busy on the ground: no dark, and nobody has to look up */ for (let i = 0; i + 2 < m.p.length; i += 3) q.push([m.p[i] * STEP, m.p[i + 1], m.p[i + 2]]); this.shows.push({ x: m.x, y: m.y, q, t: 0, i: 0, tx: m.tx }); }
  stop() { this.shows = []; this.up = []; this.open = []; this.word = null; }
  update(dt) {
    dt = Math.min(dt, 0.1); const want = this.busy && !this.flat ? 1 : 0; this.dark += (want - this.dark) * Math.min(1, dt * (want ? 2.4 : 1.2)); if (this.dark < 0.01 && !want) this.dark = 0;
    for (const s of this.shows) { s.t += dt; while (s.i < s.q.length && s.q[s.i][0] <= s.t) { const [, l, id] = s.q[s.i++]; this.up.push({ x: s.x, y: s.y, l, id, t: 0, dx: (l - 1) * 92 + rnd(-14, 14), h: this.flat ? rnd(78, 104) : rnd(112, 158), w: rnd(0, 9) }); if (!this.quiet) sfx(id >> 3 === 8 ? 'rkWee' : 'rkUp', 0.09); } }
    this.shows = this.shows.filter((s) => { if (s.i < s.q.length || s.t < (s.q.length ? s.q[s.q.length - 1][0] : 0) + UP + 0.7) return true; if (s.tx) this.word = this.letters(s.tx, s.x, s.y); return false; });
    for (const u of this.up) u.t += dt / UP; this.up = this.up.filter((u) => { if (u.t < 1) return true; this.burst(u); return false; });
    for (const b of this.open) b.t += dt / b.life; this.open = this.open.filter((b) => b.t < 1); if (this.word && (this.word.t += dt / 5.2) >= 1) this.word = null;
  }
  burst(u) { const k = u.id >> 3, W = WAY[k]; this.open.push({ x: u.x, y: u.y, dx: u.dx, h: u.h, k, c: u.id & 7, t: 0, life: W[1], R: W[0] * rnd(0.92, 1.1), P: SHAPE[k](), s: Math.random() * 99 }); if (!this.quiet) { sfx('rkBoom', 0.07); if (k === 3) setTimeout(() => sfx('rkCrack', 0.2), 800); } if (this.on) this.on(k); }
  letters(tx, x, y) { // a word is written on a scrap of paper, and every dot of ink gets a spark of its own
    const c = canvas(260, 26), g = c.getContext('2d', { willReadFrequently: true }); let size = 22; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#fff'; do g.font = `700 ${size}px "Chakra Petch", sans-serif`; while (g.measureText(tx).width > 118 && --size > 9); g.fillText(tx, 130, 13); const d = g.getImageData(0, 0, 260, 26).data, P = [];
    for (let j = 0; j < 26; j++) for (let i = 0; i < 260; i++) if (d[(j * 260 + i) * 4 + 3] > 130) P.push([i - 130, j - 13, Math.random()]); return { x, y, P, t: 0 };
  }
  lights(X, Y, add) { for (const b of this.open) if (b.t < 0.75) { const f = 1 - b.t / 0.75; add(X(b) + b.dx, Y(b) - b.h * 0.35, 150 * f + 40, HUES[b.c][b.c === 7 ? 1 : 2]); add(X(b) + b.dx, Y(b) - b.h, 90 * f + 20, HUES[b.c][1]); } }
  draw(g, X, Y, t, k = 1, few) { // X and Y: where the tubes stand on this piece of glass; k: how large
    const dot = (x, y, s) => g.fillRect(Math.round(x), Math.round(y), s, s), soft = (c, x, y) => g.drawImage(halo(c), Math.round(x) - 5, Math.round(y) - 5); g.save();
    for (const u of this.up) { const x0 = X(u), y0 = Y(u), f = 1 - (1 - u.t) ** 1.7, pt = (q) => [x0 + (u.dx * q + Math.sin(q * 16 + u.w) * (u.id >> 3 === 8 ? 5 : 1.4)) * k, y0 - u.h * q * k]; for (let i = 0; i < 9; i++) { const q = f - i * 0.022 * (1.3 - u.t); if (q < 0) break; const [x, y] = pt(q); g.globalAlpha = (1 - i / 9) * 0.9; g.fillStyle = i < 2 ? '#fff6d8' : i < 5 ? '#ffc060' : '#c05a28'; dot(x + (i ? rnd(-1, 1) : 0), y, i < 2 && k >= 1 ? 2 : 1); if (!i) soft('#ffcf5a', x, y); } }
    for (const b of this.open) {
      const x0 = X(b) + b.dx * k, y0 = Y(b) - b.h * k, W = WAY[b.k], R = b.R * k, u = b.t, H = HUES[b.c], tail = few ? Math.min(2, W[3]) : W[3], star = b.c === 7, G = b.k === 1 && b.c !== 7 ? H : GOLD, big = k >= 1 ? 2 : 1;
      if (u < 0.1) { g.globalCompositeOperation = 'lighter'; const s = R * (0.5 + u * 5), q = g.createRadialGradient(x0, y0, 0, x0, y0, s); q.addColorStop(0, '#fff'); q.addColorStop(0.25, H[0]); q.addColorStop(1, `${H[1]}00`); g.globalAlpha = 1 - u * 10; g.fillStyle = q; g.fillRect(x0 - s, y0 - s, s * 2, s * 2); g.globalCompositeOperation = 'source-over'; }
      for (let q = tail; q >= 0; q--) {
        const v = u - q * 0.022; if (v < 0) continue; const e = 1 - (1 - Math.min(1, v * (b.k === 11 || b.k === 7 || b.k === 10 || b.k === 9 ? 2.6 : 1.7))) ** 3, sink = v * v * W[2] * R * 1.5, fade = v < 0.55 ? 1 : 1 - (v - 0.55) / 0.45, step = v < 0.2 ? 0 : v < 0.75 ? 1 : 2, flap = b.k === 10 ? 0.72 + 0.28 * Math.cos(v * 26) : 1, turn = b.k === 5 ? v * 2.2 : 0, ct = Math.cos(turn), st = Math.sin(turn), n = few ? 2 : 1; let last = '';
        g.globalAlpha = Math.max(0, fade * (q ? 0.55 * (1 - q / (tail + 1)) : 1)); for (let i = 0; i < b.P.length; i += n) {
          const p = b.P[i], z = (i * 7.31 + b.s) % 1; if (v > 0.6 && z < (v - 0.6) * 1.7) continue; let x = p[0], y = p[1]; if (turn) { const a = x * ct - y * st; y = x * st + y * ct; x = a; } if (b.k === 8) { x = x * (0.3 + v) + Math.sin(v * 24 + i * 2) * 0.17; y = y * (0.3 + v) + Math.cos(v * 21 + i * 3) * 0.17; } const pop = b.k === 3 && v > 0.42 + z * 0.3, col = pop ? ((t * 24 + i) | 0) % 3 ? '' : '#ffffff' : p[2] === 1 ? G[step] : p[2] === 2 ? HUES[b.c ? 0 : 6][step ? 1 : 0] : star && (i & 1) ? GOLD[step] : H[step];
          if (!col) continue; const px = x0 + x * e * R * flap, py = y0 + y * e * R + sink * (b.k === 1 || b.k === 6 ? 0.6 + z * 0.6 : 1); if (!q && v < 0.72 && (!few || i % 4 === 0)) { g.globalCompositeOperation = 'lighter'; soft(p[2] === 1 ? G[1] : p[2] === 2 ? '#fff3d8' : H[1], px, py); g.globalCompositeOperation = 'source-over'; } if (col !== last) g.fillStyle = last = col; dot(px, py, q > 1 || v > 0.8 || (few && k < 1) ? 1 : big);
        }
      }
    }
    if (this.word) { const w = this.word, u = w.t, e = 1 - (1 - Math.min(1, u * 7)) ** 3, x0 = X(w), y0 = Y(w) - 138 * k, fall = Math.max(0, u - 0.66) / 0.34; let last = ''; for (let i = 0; i < w.P.length; i++) { const [x, y, z] = w.P[i]; if (fall > z) continue; const c = (x * 0.02 + t * 0.35 + 9) % 1 < 0.5 ? (z < 0.5 ? '#fff6d0' : '#ffcf5a') : z < 0.5 ? '#ffd0e8' : '#ff8ac0'; if (c !== last) g.fillStyle = last = c; g.globalAlpha = 0.7 + 0.3 * Math.sin(t * 11 + z * 40); if (z < 0.3) { g.globalCompositeOperation = 'lighter'; soft('#ff9a50', x0 + x * 2 * e * k, y0 + (y * 2 * e + fall * fall * 46 * (0.4 + z)) * k); g.globalCompositeOperation = 'source-over'; } dot(x0 + x * 2 * e * k, y0 + (y * 2 * e + fall * fall * 46 * (0.4 + z)) * k, k >= 1 ? 2 : 1); } }
    g.restore();
  }
}

// ---- over the world. The renderer calls these three
export function skyLights(r, dt) { const S = r.rk; if (!S) return; S.update(dt); if (!S.busy) return; const P = (o) => r.spot(o.x, o.y); S.lights((o) => P(o)[0], (o) => P(o)[1], (x, y, z, c) => r.lights.push([x, y, z, c])); }
export const skyTilt = (r) => (r.rk && r.rk.dark ? -r.rk.dark * Math.max(0, Math.min(84, 262 - r.H / 2)) : 0); // one looks up
export function skyDraw(r) {
  const S = r.rk; if (!S || (!S.busy && !S.dark)) return; const g = r.g; if (S.dark > 0) { g.globalAlpha = S.dark * (0.64 - 0.34 * r.sky.night); g.fillStyle = '#0c0a2c'; g.fillRect(0, 0, r.W, r.H); g.globalAlpha = 1; }
  if (S.busy) { S.draw(g, (o) => r.spot(o.x, o.y)[0], (o) => Math.min(r.H * 0.94, Math.max(Math.min(216, r.H * 0.62), r.spot(o.x, o.y)[1])), r.t, 1, !r.hq); }
}
export function skyOver(r) { const c = r.rkCount; if (!c) return; const u = (r.t - c.t) / 0.95; if (u > 1) { r.rkCount = null; return; } r.o.globalAlpha = Math.min(1, (1 - u) * 2.2); r.text(String(c.n), r.cssW / 2, r.cssH * 0.36, '#ffe9a8', 96 + (1 - u) * 40); r.o.globalAlpha = 1; }

const AHH = ['Oooh.', 'Aaah.', 'Ooooh!', 'LOOK!', '(claps)', 'Again! Again!', 'That one was mine.', 'I dropped my bun.', 'Oh, that is a lovely one.', 'Did you see THAT?'], SEEN = { 3: 'It fizzes!', 7: 'Oh. A heart.', 8: 'EEEEEE!', 9: 'It has got a RING.', 10: 'A butterfly! It flapped!', 11: 'Is that... the Mayor?' };
export const rocketGame = {
  on_rk(m) {
    const r = this.r; if (m.cd) { r.rkCount = { n: m.cd, t: r.t }; sfx('rkTick'); return; } if (!r.rk) { r.rk = new Sky(); r.rk.on = (k) => { if (Math.random() > (k > 5 ? 0.3 : 0.14)) return; const L = [...this.ents.values()].filter((e) => (e.k === 'n' || (e.k === 'p' && e.b)) && !e.say && this.near(e)); if (L.length) { const e = L[Math.floor(Math.random() * L.length)]; e.say = { m: SEEN[k] && Math.random() < 0.6 ? SEEN[k] : AHH[Math.floor(Math.random() * AHH.length)], t: r.t + 2.2 }; } }; }
    if (m.grand === 1) { r.rkCount = { n: 'Happy New Year!', t: r.t + 0.4 }; sfx('level'); } r.rk.start(m); if (m.by && this.me && m.by !== this.me.name) this.ui.toast(m.by === 'Fuse Wetherby' ? 'Look up! Fuse Wetherby is letting off rockets over the square.' : `Look up! ${m.by} is letting off rockets.`, 'info');
  },
  on_rks(m) { this.shows = m.s; if (m.saved) this.ui.toast('Written down in the book.', 'good'); this.ui.refresh('rockets'); },
};

// ---- pictures of flowers, for this sheet and for the garden
export function flowerImg(id, k = 1, box = 0) { const f = A.props[flowerPic(id)]; const w = box || (f ? f[2] : 30), h0 = box ? Math.round(box * 1.25) : f ? f[3] : 40, c = canvas(w * k, h0 * k), g = c.getContext('2d'); c.className = 'flo'; if (!f) return c; g.imageSmoothingEnabled = false; const z = k; g.drawImage(A.propImg, f[0], f[1], f[2], f[3], Math.round((w * k - f[2] * z) / 2), Math.round((h0 * k - f[3] * z) / 2), f[2] * z, f[3] * z); return c; }

export const rocketUi = ({ h, btn }) => ({
  rocketsAt(n, o) {
    if (n.role !== 'rockets') return; const d = new Date(), k = nextShow(d); o('Make a show', 'Three tubes, thirty-two moments', () => { this.close('npc', true); this.openShow(); }); if (k > 0) o('When is the next one?', k === 1 ? 'In a minute. Do not blink' : `In ${k} minutes`, () => { this.close('npc', true); this.toast(d.getMonth() === 11 && d.getHours() === 23 && d.getMinutes() >= 50 ? 'Now we wait. It is the most difficult part of the whole trade.' : `One every ten minutes, all through the night and the day. ${d.getMonth() === 11 ? 'And at midnight: THE one. Bring somebody.' : 'It is the first day of a year. One has to show it that it is welcome.'}`, 'info'); });
  },
  fuseSays() { const d = new Date(); return isNewYear(d) ? (d.getMonth() === 11 ? 'New Year\'s Eve! Do I look as if I have slept? I have not slept! There is a show every ten minutes, and at midnight there is THE show, and if anybody asks, I have got nine fingers BECAUSE I am careful.' : 'Happy New Year! We are all still here, and so is the roof. There is a show every ten minutes until I run out. I do not intend to run out.') : null; },
  openShow() { if (!this.rkDraft) { this.rkDraft = []; this.rkSlot = -1; this.rkBrush = this.rkBrush ?? flower(0, 2); } this.send({ t: 'rk', a: 'state' }); this.send({ t: 'gar', a: 'state' }); this.open('rockets', 'The programme'); },
  rkSet(p) { this.rkDraft = p; this.refresh('rockets'); },
  rkPlay(cv) { // on the little sky at the top of the sheet
    this.wins.rockets.body.scrollTop = 0;
    const S = (this.rkSky = this.rkSky || new Sky()); S.stop(); S.start({ x: 0, y: 0, p: this.rkDraft, tx: this.rkSign ? this.g.me.name : '' }); this.rkCv = cv; if (this.rkRun) return; this.rkRun = true; let was = performance.now(), t = 0;
    const f = (now) => { const dt = Math.min(0.1, (now - was) / 1000); was = now; t += dt; const c = this.rkCv; if (!c || !c.isConnected || !this.wins.rockets) { this.rkRun = false; S.stop(); return; } S.update(dt); this.rkNight(c); S.draw(c.getContext('2d'), () => c.width / 2, () => c.height + 12, t, 1); if (S.busy) requestAnimationFrame(f); else { this.rkRun = false; this.rkNight(c); } }; requestAnimationFrame(f);
  },
  rkNight(c) { const g = c.getContext('2d'), W = c.width, H = c.height; g.globalAlpha = 1; const s = g.createLinearGradient(0, 0, 0, H); s.addColorStop(0, '#0d0b2e'); s.addColorStop(1, '#2c2458'); g.fillStyle = s; g.fillRect(0, 0, W, H); for (let i = 0; i < 40; i++) { g.fillStyle = i % 5 ? '#5a56a0' : '#a8a4e0'; g.fillRect((i * 97) % W, (i * 53) % (H * 0.8), 1, 1); } g.fillStyle = '#0a0820'; for (let i = 0, x = 0; x < W; i++) { const w = 14 + ((i * 37) % 22), k = 8 + ((i * 53) % 16); g.fillRect(x, H - k, w, k); if (i % 3 === 0) { g.fillStyle = '#ffcf6a'; g.fillRect(x + 5, H - k + 4, 2, 3); g.fillStyle = '#0a0820'; } x += w; } },
  w_rockets() {
    const g = this.g, gar = g.gar, P = this.rkDraft || [], shows = g.shows || [], at = new Map(), B = this.rkBrush; for (let i = 0; i + 2 < P.length; i += 3) at.set(P[i] * LANES + P[i + 1], P[i + 2]); const n = at.size, cost = n * ROCKET, have = new Set((gar && gar.k) || []), can = (id) => canFire(id, gar), same = (q) => JSON.stringify(q || []) === JSON.stringify(P);
    const cv = this.rkCv && this.rkRun ? this.rkCv : h('canvas', { width: 330, height: 190, class: 'night', 'aria-label': 'The night sky' }); if (!this.rkRun) this.rkNight(cv);
    const tap = (k) => () => { if (at.get(k) === B) at.delete(k); else at.set(k, B); this.rkSet([...at.entries()].sort((a, b) => a[0] - b[0]).flatMap(([q, id]) => [Math.floor(q / LANES), q % LANES, id])); sfx('click'); };
    const strip = h('div', { class: 'strip scroll', role: 'group', 'aria-label': 'The show, from left to right' }, Array.from({ length: STEPS }, (_, t) => h('div', { class: t % 4 ? '' : 'beat' }, h('small', {}, t % 4 ? '' : `${(t * STEP).toFixed(0)}s`), [0, 1, 2].map((l) => { const k = t * LANES + l, id = at.get(k); return h('button', { type: 'button', 'aria-label': `Moment ${t + 1}, tube ${l + 1}: ${id == null ? 'empty' : flowerName(id)}`, title: id == null ? '' : flowerName(id), style: id == null ? '' : `--c:${COLOURS[id & 7][1]}`, class: id == null ? '' : 'on', onclick: tap(k) }, id == null ? '' : flowerImg(id, 1, 26)); }))));
    const kinds = h('div', { class: 'kinds', role: 'group', 'aria-label': 'Which flower' }, SPECIES.map((s, k) => { const cs = COLOURS.map((_, c) => flower(k, c)).filter(can), id = can(flower(k, B & 7)) ? flower(k, B & 7) : cs[0]; return h('button', { type: 'button', class: `${B >> 3 === k ? 'on' : ''} ${cs.length ? '' : 'not'}`, title: cs.length ? s.n : 'Nobody has grown this one here yet', 'aria-label': cs.length ? s.n : 'A flower that you have not grown yet', disabled: !cs.length, onclick: () => { this.rkBrush = id; this.refresh('rockets'); } }, flowerImg(id ?? flower(k, 0), 1, 34)); }));
    const cols = h('div', { class: 'cols', role: 'group', 'aria-label': 'Which colour' }, COLOURS.map(([nm, c], i) => { const id = flower(B >> 3, i); return h('button', { type: 'button', class: `${(B & 7) === i ? 'on' : ''} ${i === 7 ? 'starry' : ''}`, style: `--c:${c}`, title: can(id) ? nm : `${nm}: grow it first`, 'aria-label': nm, disabled: !can(id), onclick: () => { this.rkBrush = id; this.refresh('rockets'); } }); }));
    const roof = !['town', 'field'].includes(g.r.m.def.kind) && g.mapId !== 'village';
    return [h('div', { class: 'isle prog' }, h('div', { class: 'top' }, cv, h('div', { class: 'desk' }, h('b', {}, flowerName(B)), kinds, cols, h('p', { class: 'mut' }, `${[...have].length > 0 ? `${have.size} of ${FLOWERS} flowers from your garden go up as well.` : 'The first six kinds are in the cart. All the others have to be grown, on your own island.'}`))), strip,
      h('div', { class: 'row' }, btn('Have a look', () => { if (n) this.rkPlay(this.wins.rockets.body.querySelector('canvas.night')); else this.toast('Pick a flower, and then a square on the strip.', 'info'); }), btn('Fuse, surprise me', () => { const p = cleanShow(makeShow(Math.floor(Math.random() * 1e6), false, SPECIES.map((_, k) => k).filter((k) => k < 6 || COLOURS.some((_c, c) => have.has(flower(k, c))))), gar); this.rkSet(p); this.rkPlay(this.wins.rockets.body.querySelector('canvas.night')); }, 'sm'), n > 0 && btn('Start again', () => this.rkSet([]), 'sm'), h('label', { class: 'sign' }, h('input', { type: 'checkbox', checked: !!this.rkSign, onchange: (e) => { this.rkSign = e.target.checked; } }), ' My name at the end')),
      h('div', { class: 'row fire' }, btn(n ? `Light it (${n} ${n === 1 ? 'rocket' : 'rockets'}, ${cost} credits)` : 'Light it', () => { this.close('rockets', true); this.send({ t: 'rk', a: 'fire', p: P, sign: this.rkSign ? 1 : 0 }); }, n && !roof && g.me.cr >= cost ? 'pri' : ''), h('small', { class: 'mut' }, roof ? 'You have to stand under the open sky.' : 'Everybody who is standing here will see it.')),
      h('div', { class: 'row books' }, h('span', { class: 'mut' }, 'The book:'), Array.from({ length: SHOWS }, (_, i) => { const s = shows[i] || [], on = s.length > 0; return h('span', { class: 'page' }, btn(on ? `Show ${i + 1}` : `Page ${i + 1} is empty`, () => on && this.rkSet([...s]), `sm ${on && same(s) ? 'on' : ''}`), n > 0 && !same(s) && btn('Write it here', () => this.send({ t: 'rk', a: 'save', n: i, p: P }), 'sm')); })))];
  },
});
