// A garden of one's own on the island: sixteen beds, twelve kinds of flowers, eight colours, and what comes of it when two of them stand next to each other.
// Every flower is a firework as well (rockets.js): the kind is the shape, and the colour is the colour.
// In the save: x2.gar = { b: 16 beds, each null or [flower, minutes grown, when that was worked out, wet until], s: seeds, f: cut flowers, k: every flower that has been seen in bloom, o: { d: day, l: [[who, flower, how many, 1 when done]] } }
import { settled } from './tales/island.js';

export const COLOURS = [['White', '#fffaf0'], ['Red', '#ff5a52'], ['Yellow', '#ffe04a'], ['Blue', '#58a6ff'], ['Orange', '#ffa042'], ['Green', '#5ee69a'], ['Violet', '#c884ff'], ['Starlit', '#5a4cc8']];
// `by`: the two that it comes from. `min`: how long it takes. `c`: the colour that Wilbur Loam has got it in
export const SPECIES = [
  { n: 'Sunpuff', c: 2, min: 8 }, { n: 'Tidecup', c: 3, min: 8 }, { n: 'Emberlily', c: 1, min: 10 }, { n: 'Moonthistle', c: 0, min: 10 }, { n: 'Glimbell', c: 3, min: 12 }, { n: 'Clockrose', c: 0, min: 12 },
  { n: 'Palmfern', by: [0, 1], min: 18 }, { n: 'Heartsease', by: [2, 5], min: 18 }, { n: 'Whistlepipe', by: [4, 3], min: 20 }, { n: 'Saturnia', by: [0, 4], min: 22 }, { n: 'Butterfly Flag', by: [1, 3], min: 22 }, { n: 'Goatsbeard', by: [7, 6], min: 35 },
];
export const FLOWERS = SPECIES.length * 8, kindOf = (id) => id >> 3, colourOf = (id) => id & 7, flower = (k, c) => k * 8 + c, isFlower = (id) => Number.isInteger(id) && id >= 0 && id < FLOWERS;
const many = (s) => (s === 'Heartsease' ? s : s.endsWith('y') ? `${s.slice(0, -1)}ies` : `${s}s`);
export const flowerName = (id, n = 1) => `${COLOURS[id & 7][0]} ${n === 1 ? SPECIES[id >> 3].n : many(SPECIES[id >> 3].n)}`, flowerPic = (id) => `gd_${id >> 3}_${id & 7}`;
export const rank = (id) => (SPECIES[id >> 3].by ? (id >> 3 === 11 ? 4 : 2) : 1) * [1, 1, 1, 1, 2, 2, 2, 4][id & 7];
export const BEDS = 16, WET = 30, seedPrice = (id) => 30 + 10 * (id >> 3), flowerPrice = (id) => 12 * rank(id), SHOP = SPECIES.slice(0, 6).map((q, k) => flower(k, q.c));
export const bedAt = (i) => [1 + (i % 4), 10 + (i >> 2)], SHED = [6.4, 11.2]; // from the middle of the square
export const bedsOf = (v) => { const n = settled(v).length; return n >= 8 ? 16 : n >= 4 ? 12 : 8; };
export const nextTo = (i) => [i % 4 ? i - 1 : -1, i % 4 < 3 ? i + 1 : -1, i - 4, i + 4 < BEDS ? i + 4 : -1].filter((q) => q >= 0);

// ---- what a bed is doing. Nothing is counted while nobody looks: it is worked out when somebody does
export function grown(b, now) { const dt = Math.max(0, now - b[2]), wet = Math.max(0, Math.min(now, b[3]) - b[2]); return Math.min(SPECIES[b[0] >> 3].min, b[1] + (wet + (dt - wet) * 0.5) / 60000); }
export const inBloom = (b, now) => !!b && grown(b, now) >= SPECIES[b[0] >> 3].min, isWet = (b, now) => !!b && b[3] > now;
export const stageOf = (b, now) => { const f = grown(b, now) / SPECIES[b[0] >> 3].min; return f >= 1 ? 3 : f > 0.5 ? 2 : f > 0.12 ? 1 : 0; };
export function minutesLeft(b, now) { const need = SPECIES[b[0] >> 3].min - grown(b, now); if (need <= 0) return 0; const wet = Math.max(0, b[3] - now) / 60000; return wet >= need ? need : wet + (need - wet) * 2; }
const settle = (b, now) => { b[1] = grown(b, now); b[2] = now; };

// ---- what comes of two of them. `r`: something that gives a number between nought and one
const MIX = { 12: 4, 23: 5, 13: 6 };
export function mixColour(a, b, r) {
  if (a === b) return a; const [x, y] = a < b ? [a, b] : [b, a]; if (x === 0) return r() < (y === 7 ? 0.6 : 0.5) ? y : 0; if (y === 7) return r() < 0.45 ? 7 : x;
  if (y <= 3) return r() < 0.65 ? MIX[x * 10 + y] : r() < 0.5 ? x : y; if (x > 3) return r() < 0.4 ? 7 : r() < 0.5 ? x : y; const whole = { 4: 3, 5: 1, 6: 2 }[y] === x; return whole && r() < 0.5 ? 7 : r() < 0.5 ? x : y; // red, yellow and blue all at once: that is a night sky
}
export const hybrid = (a, b) => (a === b ? a : SPECIES.findIndex((s) => s.by && s.by.includes(a) && s.by.includes(b)));
export function cross(a, b, r = Math.random) { const k = hybrid(a >> 3, b >> 3), kind = k >= 0 && r() < 0.55 ? k : r() < 0.5 ? a >> 3 : b >> 3; return flower(kind, mixColour(a & 7, b & 7, r)); }

// ---- the save
const today = () => Math.floor(Date.now() / 864e5), START = { [flower(0, 2)]: 2, [flower(1, 3)]: 2, [flower(2, 1)]: 2 };
export const newGarden = () => ({ b: Array(BEDS).fill(null), s: { ...START }, f: {}, k: [], o: { d: 0, l: [] } });
export function cleanGarden(x, now = Date.now()) { // saves can come from anywhere
  const g = x.gar; if (!g) return; if (typeof g !== 'object' || Array.isArray(g)) { delete x.gar; return; } const num = (v, lo, hi) => (Number.isFinite(v) ? Math.max(lo, Math.min(hi, v)) : lo), bag = (o) => Object.fromEntries(Object.entries(o && typeof o === 'object' ? o : {}).filter(([k, n]) => /^\d{1,2}$/.test(k) && isFlower(+k) && Number.isInteger(n) && n > 0).map(([k, n]) => [k, Math.min(99, n)]));
  const o = g.o && typeof g.o === 'object' ? g.o : {}; x.gar = { b: Array.from({ length: BEDS }, (_, i) => { const b = Array.isArray(g.b) ? g.b[i] : null; return Array.isArray(b) && isFlower(b[0]) ? [b[0], num(b[1], 0, 60), num(b[2], 0, now), num(b[3], 0, now + WET * 60000)] : null; }), s: bag(g.s), f: bag(g.f), k: [...new Set(Array.isArray(g.k) ? g.k.filter(isFlower) : [])], o: { d: Number.isInteger(o.d) ? o.d : 0, l: (Array.isArray(o.l) ? o.l : []).filter((q) => Array.isArray(q) && typeof q[0] === 'string' && q[0].length < 12 && isFlower(q[1])).slice(0, 3).map((q) => [q[0], q[1], num(Math.round(q[2]), 1, 9), q[3] ? 1 : 0]) } };
}
const put = (o, id, n) => { const v = Math.max(0, Math.min(99, (o[id] || 0) + n)); if (v) o[id] = v; else delete o[id]; };
export function ordersFor(g, v, day, r = Math.random) { // three notes on the shed door every morning, from those who live here
  const who = settled(v), L = who.length ? [...who] : ['loam'], out = [], easy = [...new Set([...SHOP, ...g.k])]; for (let i = L.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [L[i], L[j]] = [L[j], L[i]]; }
  for (const k of L.slice(0, 3)) { const id = easy[Math.floor(r() * easy.length)]; out.push([k, id, rank(id) > 3 ? 1 : rank(id) > 1 ? 2 : 3, 0]); } g.o = { d: day, l: out };
}
export function surprise(k, r = Math.random) { const L = []; for (let id = 0; id < FLOWERS; id++) if (!k.includes(id)) L.push(id); L.sort((a, b) => rank(a) - rank(b)); return L.length ? L[Math.floor(r() * Math.min(12, L.length))] : Math.floor(r() * FLOWERS); } // a seed of something new, and not of the very hardest

// ---- in the world
let count = () => {}; export const useGardenCount = (f) => { count = f; };
const state = (p) => p.c.x2.gar || (p.c.x2.gar = newGarden());
export const tellGarden = (p, o) => p.send({ t: 'gar', g: p.c.x2.gar || null, now: Date.now(), ...o });
export function gardenAdd(z, sq, nextId) { // sixteen pieces of ground, and what stands on them
  const g = state(z.vil), n = bedsOf(z.vil.c.x2.vil), now = Date.now(); z.beds = []; for (let i = 0; i < BEDS; i++) {
    const [a, b] = bedAt(i), x = sq[0] + a, y = sq[1] + b, e = z.add({ id: nextId(), k: 'g', st1: 1, vi: 1, s: i >= n ? 'gd_raked' : isWet(g.b[i], now) ? 'gd_bedw' : 'gd_bed', x, y: y - 0.02, reach: 5, ...(i < n ? { use: 'Look', on: (q) => touch(q, i) } : {}) }); z.beds.push({ e, sig: '', top: null });
  } look(z, nextId);
}
const PLANT = ['gd_s0', 'gd_s1', 'gd_s2'];
function look(z, nextId, burst = -1) { // the beds are drawn again when they have become something else
  const g = state(z.vil), now = Date.now(), n = bedsOf(z.vil.c.x2.vil); for (let i = 0; i < n; i++) {
    const b = g.b[i], q = z.beds[i], s = b ? stageOf(b, now) : -1, w = isWet(b, now), sig = `${b ? b[0] : ''}|${s}|${w}`; if (sig === q.sig) continue; const was = q.e; q.sig = sig; z.remove(was); q.e = z.add({ ...was, id: nextId(), s: w ? 'gd_bedw' : 'gd_bed', near: b ? 2 : 1, use: !b ? 'Sow something' : s === 3 ? 'Pick' : w ? 'Look' : 'Water' });
    if (q.top) z.remove(q.top); q.top = b ? z.add({ id: nextId(), k: 'g', st1: 1, vi: 1, s: s === 3 ? flowerPic(b[0]) : PLANT[s], x: was.x, y: was.y + 0.04, reach: 5, near: 1, use: q.e.use, on: (p) => touch(p, i), ...(s === 3 && (b[0] & 7) === 7 ? { glow: 'violet' } : {}) }) : null;
    if (i === burst) for (const p of z.players) p.send({ t: 'fx', k: 'mend', i: p.id, b: p.id, x: was.x, y: was.y });
  }
}
export function tickGarden(z) { if (z.beds) look(z, () => z.w.nextId()); }
function touch(p, i) { // a hand on a bed: whatever it needs most
  const g = state(p.z.vil), b = g.b[i], now = Date.now(); if (p.z.vil !== p) return p.note(b ? `${stageOf(b, now) === 3 ? flowerName(b[0]) : 'Something is coming up here'}. ${p.z.vil.c.name} is going to be proud of it.` : 'Earth. It smells of rain.', 'info');
  if (!b) return tellGarden(p, { open: 1, at: i }); if (inBloom(b, now)) return pick(p, i); if (!isWet(b, now)) return water(p, i); tellGarden(p, { open: 1, at: i });
}
const after = (p, o) => { look(p.z, () => p.w.nextId()); tellGarden(p, o); };
function water(p, i) { const g = state(p), now = Date.now(); let n = 0; for (let j = 0; j < BEDS; j++) { const b = g.b[j]; if (!b || (i >= 0 && j !== i) || inBloom(b, now) || b[3] > now + (WET - 1) * 60000) continue; settle(b, now); b[3] = now + WET * 60000; n++; } if (n) after(p, { did: 'water' }); }
function pick(p, i) {
  const g = state(p), now = Date.now(), b = g.b[i]; if (!inBloom(b, now)) return; const id = b[0], c = p.c, l = c.level, next = nextTo(i).filter((j) => inBloom(g.b[j], now)), got = []; put(g.f, id, 2);
  if (next.length) { const mate = g.b[next[Math.floor(Math.random() * next.length)]][0], child = cross(id, mate); put(g.s, child, 1); got.push(child); if (Math.random() < 0.3) { put(g.s, id, 1); got.push(id); } } else if (Math.random() < 0.7) { put(g.s, id, 1); got.push(id); }
  const first = !g.k.includes(id); if (first) { g.k.push(id); const R = rank(id), z = Math.min(l, 80); p.gain(z * z * 1.3 * R * p.w.xpRate, z * z * R * p.w.xpRate); c.cr += z * 6 * R; count(p, 'gBloom', g.k.length, true); if ((id & 7) === 7) count(p, 'gStars', g.k.filter((q) => (q & 7) === 7).length, true); count(p, 'gKinds', new Set(g.k.map(kindOf)).size, true); p.me(); }
  g.b[i] = [id, SPECIES[id >> 3].min * 0.15, now, b[3]]; after(p, { did: 'pick', id, got, first: first ? 1 : 0 });
}
const int = (v) => (Number.isInteger(v) ? v : -1);
export const GARDEN_OPS = {
  gar(p, m) {
    if (m.a === 'state') return void tellGarden(p); const v = p.c.x2.vil; if (!v || !p.z || p.z.vil !== p || p.dead) return void (m.a !== 'state' && p.note('Your garden is on your island. You have to stand in it.', 'warn')); if (p.trade || p.shop) return; const g = state(p), c = p.c, now = Date.now(), i = int(m.b), id = int(m.id), mine = i >= 0 && i < bedsOf(v);
    if (g.o.d !== today()) ordersFor(g, v, today()); if (m.a === 'open') return tellGarden(p, { open: 1 }); if (m.a === 'water') return water(p, i); if (m.a === 'pick' && mine) return pick(p, i);
    if (m.a === 'plant' && mine && isFlower(id)) { if (g.b[i] || !g.s[id]) return; put(g.s, id, -1); g.b[i] = [id, 0, now, now + WET * 60000]; return after(p, { did: 'plant' }); }
    if (m.a === 'dig' && mine && g.b[i]) { if (!inBloom(g.b[i], now)) put(g.s, g.b[i][0], 1); g.b[i] = null; return after(p, { did: 'dig' }); }
    if (m.a === 'buy' && SHOP.includes(id)) { const q = seedPrice(id); if (c.cr < q) return p.note('Not enough credits.', 'warn'); if ((g.s[id] || 0) >= 99) return; c.cr -= q; put(g.s, id, 1); p.me(); return tellGarden(p, { did: 'buy' }); }
    if (m.a === 'sell' && isFlower(id) && g.f[id]) { const n = m.all ? g.f[id] : 1, q = n * flowerPrice(id); put(g.f, id, -n); c.cr += q; p.me(); return tellGarden(p, { did: 'sell' }); }
    if (m.a === 'give') { const o = g.o.l[int(m.n)]; if (!o || o[3] || (g.f[o[1]] || 0) < o[2]) return; put(g.f, o[1], -o[2]); o[3] = 1; const z = Math.min(c.level, 80), R = 1 + Math.sqrt(rank(o[1])), s = surprise(g.k), cr = Math.round(z * 14 * R); p.gain(z * z * 2 * R * p.w.xpRate, z * z * 1.6 * R * p.w.xpRate); c.cr += cr; put(g.s, s, 1); count(p, 'gPosy'); p.me(); return tellGarden(p, { did: 'give', who: o[0], cr, got: [s] }); }
  },
};
