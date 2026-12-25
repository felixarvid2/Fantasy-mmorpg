// Rooms that people draw themselves, on the back of an envelope. What may be in one, how it is folded up into a piece of text that can be sent to somebody,
// and what is kept in the save: x2.sun.own = envelopes of one's own, x2.sun.got = [envelope, fewest turns so far, or -1] from others.
import { lay, PAPER } from './playroom.js';
import { PLANS } from '../plans.js';
import { read, start, sees, solve } from './duo.js';
import { buildMap, MAPS } from '../maps.js';

export const INK = '.#~=:mabcABC123456O><^vxLl', MIN = 5, MAXW = 16, MAXH = 14, MANY = { O: 4, cat: 4 }, OWN = 12, GOT = 24, TITLE = 28, SIGN = 'ENV1-';
const CATS = '><^v', ALPHA = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-';
export const blank = (w = 11, h = 9) => Array.from({ length: h }, (_, y) => [...Array(w)].map((_, x) => (!x || !y || x === w - 1 || y === h - 1 ? '#' : y === h - 2 && (x === w - 3 || x === w - 4) ? 'x' : y === 2 && x === 2 ? 'L' : y === 4 && x === 2 ? 'l' : '.')).join(''));
const tidy = (s, n) => String(s == null ? '' : s).replace(/[^\p{L}\p{N}\p{P}\p{Zs}]/gu, '').replace(/\s+/g, ' ').trim().slice(0, n);
export const count = (m, set) => m.reduce((a, r) => a + [...r].filter((c) => set.includes(c)).length, 0);

// Can this be built at all? '' if it can, or else what is the matter with it
export function flaw(m) {
  if (!Array.isArray(m) || m.length < MIN || m.length > MAXH || m.some((r) => typeof r !== 'string' || r.length !== m[0].length || [...r].some((c) => !INK.includes(c))) || m[0].length < MIN || m[0].length > MAXW) return 'That is not a room.';
  if (/[^#]/.test(m[0] + m[m.length - 1] + m.map((r) => r[0] + r[r.length - 1]).join(''))) return 'There is a hole in the outer wall.';
  if (count(m, 'L') !== 1) return 'Nobody has drawn the big one yet.'; if (count(m, 'l') !== 1) return 'Nobody has drawn the small one yet.'; if (count(m, 'x') !== 2) return 'It needs two mats, one for each of them.';
  if (count(m, 'O') > MANY.O) return `More than ${MANY.O} blocks, and nobody finds the floor.`; if (count(m, CATS) > MANY.cat) return `${MANY.cat} cats are enough for one room.`; return '';
}
// how it is done, or why it is not. `cap`: how many positions to look at before one gives up
export function weigh(m, cap = 60000) {
  const why = flaw(m); if (why) return { why }; const R = read(m), S = start(R); if (sees(R, S) >= 0) return { why: 'The cat can see the small one before anybody has moved.' }; const r = solve(R, S, -1, cap); if (!r) return { no: 1 }; return r.over ? { over: 1 } : { t: r.turns, n: r.way.length, way: r.way };
}

const put1 = (m, x, y, c) => m.map((r, j) => (j === y ? r.slice(0, x) + c + r.slice(x + 1) : r));
export const whole = (c) => (c === 'L' || c === 'l');
// one stroke of the pencil. There is only ever one of each of them, and two mats
export function stroke(m, x, y, c) {
  const w = m[0].length, h = m.length; if (x < 1 || y < 1 || x > w - 2 || y > h - 2 || m[y][x] === c) return m; let n = m; if (whole(c)) n = n.map((r) => r.replace(c, '.')); if (c === 'x') { const L = []; n.forEach((r, j) => [...r].forEach((q, i) => { if (q === 'x') L.push([i, j]); })); if (L.length > 1) { L.sort((a, b) => Math.hypot(b[0] - x, b[1] - y) - Math.hypot(a[0] - x, a[1] - y)); n = put1(n, ...L[0], '.'); } } return put1(n, x, y, c);
}
export function resize(m, w, h) { // cut off or added on the right and at the bottom. Nobody is lost on the way
  w = Math.max(MIN, Math.min(MAXW, w)); h = Math.max(MIN, Math.min(MAXH, h)); const e = '#'.repeat(w), body = m.slice(1, -1).map((r) => r.slice(1, -1)); return [e, ...Array.from({ length: h - 2 }, (_, y) => `#${(body[y] || '').slice(0, w - 2).padEnd(w - 2, '.')}#`), e];
}

// ---- folded up: five bits for what it is, then one bit for "and more of it", and four for how many more
class Bits { constructor(s) { this.b = []; this.i = 0; if (s) for (const c of s) { const v = ALPHA.indexOf(c); for (let k = 5; k >= 0; k--) this.b.push((v >> k) & 1); } } put(v, n) { for (let k = n - 1; k >= 0; k--) this.b.push((v >> k) & 1); } get(n) { let v = 0; while (n--) v = v * 2 + (this.b[this.i++] || 0); return v; } get text() { let s = ''; for (let i = 0; i < this.b.length; i += 6) { let v = 0; for (let k = 0; k < 6; k++) v = v * 2 + (this.b[i + k] || 0); s += ALPHA[v]; } return s; } }
const check = (s) => { let h = 7; for (const c of s) h = (h * 33 + c.codePointAt(0)) % 262139; return h; }, put8 = (B, s) => { const u = [...new TextEncoder().encode(s)].slice(0, 63); B.put(u.length, 6); for (const v of u) B.put(v, 8); }, get8 = (B) => { const n = B.get(6); return new TextDecoder().decode(Uint8Array.from({ length: n }, () => B.get(8))); };
export function fold({ m, n = '', by = '', t = null }) {
  const B = new Bits(), w = m[0].length, h = m.length, L = m.slice(1, -1).map((r) => r.slice(1, -1)).join(''); B.put(w, 5); B.put(h, 5); B.put(t == null ? 0 : Math.min(63, (t | 0) + 1), 6);
  for (let i = 0; i < L.length;) { let k = 1; while (k < 17 && L[i + k] === L[i]) k++; B.put(INK.indexOf(L[i]), 5); B.put(k > 1 ? 1 : 0, 1); if (k > 1) B.put(k - 2, 4); i += k; } put8(B, tidy(n, TITLE)); put8(B, tidy(by, 16)); const s = B.text; return `${SIGN}${s}${[12, 6, 0].map((k) => ALPHA[(check(s) >> k) & 63]).join('')}`;
}
// anything at all in, a room or null out. It may have been broken over several lines on the way, and there may be words after it: `cut` finds out where it ends
export function cut(text) {
  const t = typeof text === 'string' ? text.slice(0, 4000) : '', i = t.indexOf(SIGN); if (i < 0) return ''; const ends = (s) => s.slice(-3) === [12, 6, 0].map((k) => ALPHA[(check(s.slice(0, -3)) >> k) & 63]).join('');
  const one = /^[\w-]*/.exec(t.slice(i + SIGN.length))[0].slice(0, 700); if (one.length > 14 && ends(one)) return SIGN + one; const all = /^[\w-]*/.exec(t.slice(i + SIGN.length).replace(/\s+/g, ''))[0].slice(0, 700); for (let n = all.length; n > 14; n--) if (ends(all.slice(0, n))) return SIGN + all.slice(0, n); return '';
}
export function unfold(code) {
  const q = cut(code); if (!q) return null; const s = q.slice(SIGN.length, -3);
  const B = new Bits(s), w = B.get(5), h = B.get(5), t = B.get(6) - 1; if (w < MIN || w > MAXW || h < MIN || h > MAXH) return null; const N = (w - 2) * (h - 2); let L = ''; while (L.length < N) { if (B.i > B.b.length) return null; const c = INK[B.get(5)]; if (!c) return null; L += c.repeat(B.get(1) ? B.get(4) + 2 : 1); } if (L.length !== N) return null;
  const e = '#'.repeat(w), m = [e, ...Array.from({ length: h - 2 }, (_, y) => `#${L.slice(y * (w - 2), (y + 1) * (w - 2))}#`), e], n = tidy(get8(B), TITLE), by = tidy(get8(B), 16); return flaw(m) ? null : { m, n: n || 'A Room Without a Name', by: by || 'Somebody', t: t < 0 ? null : t };
}
export const same = (a, b) => a.join() === b.join();
export function cleanEnvelopes(x) { const s = x.sun; if (!s || typeof s !== 'object') return; const L = (v, n) => (Array.isArray(v) ? v : []).slice(0, n); if (s.own) s.own = L(s.own, OWN).filter((c) => unfold(c)); if (s.got) s.got = L(s.got, GOT).filter((q) => Array.isArray(q) && unfold(q[0])).map(([c, t]) => [c, Number.isInteger(t) && t >= 0 ? t : -1]); }

// ---- set up: a map of its own, made when it is wanted and thrown away afterwards. All of them are the same size, so that an empty one can stand in for it
// somebody has got through one. Whoever drew it has to have done it before it can go in the post
export function playedPaper(p, room, turns, tally) {
  const s = p.c.x2.sun || (p.c.x2.sun = {}), O = s.own || [], G = s.got || [], i = O.findIndex((c) => same(unfold(c).m, room.m)); p.dirty = true; if (turns == null) return '';
  if (i >= 0) { const q = unfold(O[i]), proof = q.t == null; if (proof || turns < q.t) O[i] = fold({ ...q, t: turns }); if (proof) tally('envOwn'); return proof ? 'proof' : ''; }
  const g = G.find(([c]) => same(unfold(c).m, room.m)); if (g) { if (g[1] < 0) tally('envGot'); if (g[1] < 0 || turns < g[1]) g[1] = turns; } return '';
}
let last = null, was = ''; export function setOut(m) { const k = m.join('/'); if (was === k) return last; const id = 'envelope+'; lay(id, [m], 1, PAPER); MAPS[id] = { ...PLANS[id], seed: MAPS.envelope.seed }; last = { ...buildMap(id, true), id: 'envelope' }; delete MAPS[id]; delete PLANS[id]; was = k; return last; }
