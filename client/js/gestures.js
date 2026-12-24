// Things that turn up when a skill is used. Every skill has a picture of its own, so the frying pan is really swung, the lunch box
// really opens and the throne really comes down. What is not in the lists: buffs and healing hold up their picture, the rest does not.
import { SKILLS } from '../shared/skills.js';
import { A } from './assets.js';
const TAU = Math.PI * 2, rnd = (a, b) => a + Math.random() * (b - a), SIGN = {};
const put = (g, s, n = 1) => { for (const k of s.split(' ')) SIGN[k] = [g, n]; };
put('toss', 'throwastone shoelace spanner halothrow fetch pennies borrowedspell emberseal powderkeg firebottle acidflask catch verysticky fizz shrinkingtonic knockout quillbolt shieldtoss papercut returntosender skewer tripwire smellingsalts');
put('toss', 'marbles threematches onecoineach smallwish', 3); put('toss', 'pocketknife', 2);
put('drop', 'wallfall drawbridge noonbell mountaincame thronefall wreckingball colossuspunch orbitalcrane tollbell opendoor knockknock smallcandle gatecrash landslide wholenightsky');
put('hit', 'openpalm palmofmercy cometfist waterfall deadeyemark coldhand callingcard wantedposter redink smallprint finalclause smite asip venom shadowbind pinpoint peck lookhere goonthen stringsnap');
put('hit', 'threereasons sevenstars', 3);
put('swing', 'wallop whack kitchensink dustpan harvest collectthedue assassinate skysplit hundredstorms worldbreaker battlehymn drillhead');
put('ward', 'aegis rampart worldwall potlid interpose fourwalls foldedwall glassskin morningward antlerring likeamountain holddoor borrowedscales');
put('', 'charge blink phasestep backstep cloak bladedance nottoday');
export const signOf = (k) => { if (SIGN[k]) return SIGN[k][0] ? SIGN[k] : null; const s = SKILLS[k]; return s && (s.type === 'buff' || s.type === 'heal') ? ['pop', 1] : null; };

// the picture with a dark line round it, so that it shows on any ground
const done = new Map();
function pic(k) {
  if (done.has(k)) return done.get(k); const p = A.icons && A.icons.i[`s:${k}`]; if (!p || !A.iconImg) return null; const s = A.icons.size, c = document.createElement('canvas'), d = document.createElement('canvas'); c.width = c.height = d.width = d.height = s + 4;
  const g = c.getContext('2d'), q = d.getContext('2d'); g.drawImage(A.iconImg, p[0] * s, p[1] * s, s, s, 2, 2, s, s); q.imageSmoothingEnabled = false; for (const [x, y] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) q.drawImage(c, x, y); q.globalCompositeOperation = 'source-in'; q.fillStyle = '#1a1230'; q.fillRect(0, 0, s + 4, s + 4); q.globalCompositeOperation = 'source-over'; q.drawImage(c, 0, 0); done.set(k, d); return d;
}
export function draw(g, k, x, y, o = {}) { const c = pic(k); if (!c) return; const w = c.width; g.save(); g.imageSmoothingEnabled = false; g.translate(Math.round(x), Math.round(y)); if (o.a) g.rotate(o.a); g.scale((o.sx || 1) * (o.flip ? -1 : 1), o.sy || o.sx || 1); g.drawImage(c, -w / 2 - (o.px || 0), -w / 2 - (o.py || 0)); g.restore(); }

// Starts the gesture. Returns true if the rest of the effect has to wait for it: go() is then called when it is time.
export function sign(X, m, a, b, P, el, go) {
  const s = signOf(m.k); if (!s || !pic(m.k)) return false; const [how, n] = s, at = b && !m.r ? b : { x: m.x, y: m.y }, way = (at.x - P.x) - (at.y - P.y) < 0 ? -1 : 1, T = (g, q, o) => X.add('thing', { g, x: q.x, y: q.y, k2: m.k, c: X.ramp(el), way, ...o });
  if (how === 'pop') { const q = b && b !== a && SKILLS[m.k].type === 'heal' && !m.r ? b : P; T('pop', q, { life: 1.05 }); return false; }
  if (how === 'ward') { T('ward', P, { life: 1.7, delay: 0.3 }); return false; }
  if (how === 'toss') { for (let i = 0; i < n; i++) X.shot(P, i ? { x: at.x + rnd(-0.4, 0.4), y: at.y + rnd(-0.4, 0.4) } : at, el, { thing: m.k, arc: 30 + i * 12, speed: 13, z: 28, delay: i * 0.07, turn: rnd(9, 15) * way, end: (q) => { T('hop', q, { life: 0.42, turn: rnd(3, 7) * way }); if (i === 0) go(); } }); return true; }
  if (how === 'drop') { T('fall', at, { life: 0.26, b: at, end: (q) => { T('sit', q, { life: 0.7 }); X.puff(q.x, q.y, 6, 0.7); X.ring(q.x, q.y, 1.5, 'dust', 0.35); X.jolt(5); go(); } }); return true; }
  for (let i = 0; i < n; i++) T(how, at, { life: how === 'swing' ? 0.42 : 0.4, delay: i * 0.11, ox: i ? rnd(-14, 14) : 0, oy: i ? rnd(-12, 12) : 0, flip: i % 2 }); T('', at, { life: how === 'swing' ? 0.13 : 0.07, b: at, end: go }); return true;
}
export function drawThing(g, e, X, Y, f) {
  const k = e.k2, w = e.way, out = Math.min(1, (1 - f) * 4);
  if (e.g === 'pop') { const s = f < 0.16 ? 0.4 + f / 0.16 * 0.8 : f < 0.26 ? 1.2 - (f - 0.16) * 2 : 1; g.globalAlpha = Math.min(1, (1 - f) * 3.2); draw(g, k, X, Y - 84 - (1 - (1 - f) ** 3) * 14, { sx: s, a: Math.sin(f * 16) * 0.14 * (1 - f) }); }
  else if (e.g === 'ward') { for (let i = 0; i < 3; i++) { const t = f * 5.2 + i * TAU / 3, S = Math.sin(t); g.globalAlpha = Math.min(1, f * 8, (1 - f) * 4) * (S < 0 ? 0.55 : 1); draw(g, k, X + Math.cos(t) * 46, Y - 34 + S * 19, { sx: (0.85 + S * 0.15) * Math.min(1, f * 7) }); } }
  else if (e.g === 'hop') { g.globalAlpha = out; draw(g, k, X - w * 16 * f, Y - 10 - Math.sin(Math.min(1, f * 1.3) * Math.PI) * 22, { sx: 0.8, a: -e.turn * f }); }
  else if (e.g === 'fall') { g.globalAlpha = 0.35; g.fillStyle = '#120a24'; g.beginPath(); g.ellipse(X, Y, 10 + 16 * f, 5 + 8 * f, 0, 0, TAU); g.fill(); g.globalAlpha = 1; draw(g, k, X, Y - 34 - (1 - f * f) * 230, { sx: 1.75, sy: 1.9 }); }
  else if (e.g === 'sit') { const q = f < 0.18 ? Math.sin(f / 0.18 * Math.PI) * 0.35 : 0; g.globalAlpha = out; draw(g, k, X, Y - 34 + q * 26, { sx: 1.75 * (1 + q * 0.7), sy: 1.75 * (1 - q) }); }
  else if (e.g === 'hit') { const q = Math.min(1, f / 0.22), s = 2 - 0.65 * q; g.globalAlpha = Math.min(1, f * 12) * out; draw(g, k, X + e.ox - w * (1 - q) * 46, Y - 28 + e.oy, { sx: s * (f > 0.22 && f < 0.36 ? 1.12 : 1), sy: s, flip: (w < 0) !== !!e.flip, a: (1 - q) * -0.3 * w }); }
  else if (e.g === 'swing') { const q = Math.min(1, f / 0.36), a = -1.9 + q * q * 2.5, s = 1.35; for (let i = f < 0.4 ? 3 : 0; i >= 0; i--) { g.globalAlpha = (i ? 0.22 / i : 1) * Math.min(1, (1 - f) * 3.5); g.save(); g.translate(Math.round(X - w * 24), Math.round(Y - 16)); g.scale(w, 1); draw(g, k, 0, 0, { sx: -s, sy: s, a: a - i * 0.26, px: 15, py: 17 }); g.restore(); } }
  g.globalAlpha = 1;
}
