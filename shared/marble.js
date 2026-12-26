// The Long Way Round: a marble, a table of ten by eight, and things that get in its way on purpose. The same rules run in the window and on the server, so a machine that has worked once will always work.
import { BOARDS, DAILY } from './marbles.js';
export const W = 10, H = 8, N = W * H, CELL = 1.5, TICK = 0.17, LONG = 140;
export const DX = [1, 0, -1, 0], DY = [0, 1, 0, -1]; // east, south, west, north
// what one can be given to put down. r: how many ways it can be turned
export const PIECES = {
  a: { name: 'A Plank on Its Edge', m: 'The marble turns a corner. Tap it to turn it.', r: 2 },
  t: { name: 'A Turnstile', m: 'It turns the marble, and then it turns itself. The next one goes the other way.', r: 2 },
  s: { name: 'A Mousetrap', m: 'The marble is thrown over the next square, whatever is standing there.', r: 1 },
  y: { name: 'A Bread Knife', m: 'One marble goes in, and two come out, to the left and to the right.', r: 1 },
  f: { name: 'A Table Fan', m: 'It blows along its row until something stands in the way. A marble in the draught goes with it.', r: 4 },
  w: { name: 'A Cuckoo Clock', m: 'It holds on to the marble for three ticks, and then it says something.', r: 1 },
};
export const KINDS = Object.keys(PIECES);
export const FIXED = { '#': 'A pile of books. A marble stops there.', b: 'A bell. It has got to ring.', c: 'A cup. A marble has got to end up in it.', d: 'A drain. In at the one, and out at the other.', g: 'A gate. It is opened by the button of the same colour.', p: 'A button. Any marble will do.', k: 'A cat. She bats the first marble back, and then she goes to sleep.', h: 'A mouse. If the marble goes past it, it will thank you.' };
const turnA = (r, d) => (r ? [1, 0, 3, 2][d] : [3, 2, 1, 0][d]); // '/' and '\\'

// a board as text: 80 letters for what is nailed down, where it starts, and what is in the box
export function read(s) {
  const [g, st, inv] = s.split('|'), f = {}; let n = 0; for (const m of g.matchAll(/(\d+)|([a-z#])(\d?)/g)) { if (m[1]) { n += +m[1]; continue; } f[n++] = [m[2], +m[3] || 0]; } const box = {}; for (const m of inv.matchAll(/([a-z])(\d)/g)) box[m[1]] = +m[2]; return { f, at: +st.slice(1), dir: +st[0], box };
}
export function write(B) {
  let s = '', e = 0; for (let i = 0; i < N; i++) { const c = B.f[i]; if (!c) { e++; continue; } if (e) s += e; e = 0; s += c[0] + ('dgpatf'.includes(c[0]) ? c[1] : ''); } return `${s.replace(/([dgpatf]\d|[bchkswy#])(?=\d)/g, '$1.')}|${B.dir}${B.at}|${Object.entries(B.box).map(([k, n]) => k + n).join('')}`;
}
export function start(B, put = {}) {
  const P = { ...B.f }; for (const i in put) if (!P[i] && +i !== B.at) P[i] = [...put[i]]; const S = { P, t: 0, balls: [{ id: 0, i: B.at, d: B.dir, w: 0 }], n: 1, open: {}, need: 0, got: 0, mouse: 0, seen: new Map([[B.at, 0]]), ev: [], over: 0, wind: {} };
  for (const i in P) { const [k] = P[i]; if (k === 'b' || k === 'c') S.need++; } gusts(S); return S;
}
// every fan blows over bare table until it meets something
function gusts(S) { S.wind = {}; for (const i in S.P) { const [k, r] = S.P[i]; if (k !== 'f') continue; let x = i % W, y = (i / W) | 0; for (;;) { x += DX[r]; y += DY[r]; const j = y * W + x; if (x < 0 || y < 0 || x >= W || y >= H || S.P[j]) break; S.wind[j] = r; } } }
const shut = (S, j) => { const c = S.P[j]; return c && (c[0] === '#' || (c[0] === 'g' && !S.open[c[1]])); };
const on = (i, d, k = 1) => { const x = (i % W) + DX[d] * k, y = ((i / W) | 0) + DY[d] * k; return x < 0 || y < 0 || x >= W || y >= H ? -1 : y * W + x; };
export function step(S) {
  if (S.over) return S; S.t++; S.ev = []; const E = (k, i, x) => S.ev.push([k, i, x]), out = [], from = new Map();
  for (const b of S.balls) { from.set(b, b.i); if (b.w > 0) { b.w--; if (!b.w) E('cuckoo', b.i); out.push(b); continue; } const j = on(b.i, b.d, b.j ? 2 : 1); b.j = 0; if (j < 0 || shut(S, j)) { E(j < 0 ? 'fall' : 'thud', b.i, b.id); b.i = j < 0 ? -1 : b.i; continue; } b.i = j; b.new = 1; out.push(b); }
  // two that meet, or that would have gone straight through one another, turn round
  for (let a = 0; a < out.length; a++) for (let c = a + 1; c < out.length; c++) { const p = out[a], q = out[c]; if (p.hit || q.hit) continue; if (p.i === q.i || (p.new && q.new && p.i === from.get(q) && q.i === from.get(p))) { E('clack', p.i); for (const b of [p, q]) { b.hit = 1; if (p.i !== q.i || b.new) b.i = from.get(b); b.d = (b.d + 2) % 4; b.new = 0; } } }
  const next = []; for (const b of out) { delete b.hit; if (!b.new) { next.push(b); continue; } b.new = 0; if (!S.seen.has(b.i)) S.seen.set(b.i, S.t); const c = S.P[b.i]; if (!c) { if (S.wind[b.i] != null && S.wind[b.i] !== b.d) { b.d = S.wind[b.i]; E('gust', b.i); } next.push(b); continue; } const [k, r] = c;
    if (k === 'a') { b.d = turnA(r, b.d); E('tock', b.i); } else if (k === 't') { b.d = turnA(r, b.d); S.P[b.i] = ['t', 1 - r]; E('turn', b.i); } else if (k === 's') { b.j = 1; E('snap', b.i); } else if (k === 'f') { b.d = r; E('gust', b.i); } else if (k === 'w') { b.w = 3; E('tick', b.i); }
    else if (k === 'b') { if (!S.got1?.has(b.i)) { (S.got1 = S.got1 || new Set()).add(b.i); S.got++; } E('bell', b.i); } else if (k === 'c') { if (!S.got1?.has(b.i)) { (S.got1 = S.got1 || new Set()).add(b.i); S.got++; E('cup', b.i, b.id); continue; } } // a full cup lets the next one by
    else if (k === 'h') { if (!S.mouse) E('mouse', b.i); S.mouse = 1; } else if (k === 'p') { if (!S.open[r]) E('open', b.i, r); S.open[r] = 1; } else if (k === 'k') { if (!S.cat?.has(b.i)) { (S.cat = S.cat || new Set()).add(b.i); b.d = (b.d + 2) % 4; E('cat', b.i); } }
    else if (k === 'd') { const o = +Object.keys(S.P).find((q) => +q !== b.i && S.P[q][0] === 'd' && S.P[q][1] === r); if (o >= 0) { E('drain', b.i, o); b.i = o; if (!S.seen.has(o)) S.seen.set(o, S.t); } } else if (k === 'y') { const q = { id: S.n++, i: b.i, d: (b.d + 1) % 4, w: 0 }; b.d = (b.d + 3) % 4; next.push(q); E('split', b.i, q.id); }
    next.push(b); }
  S.balls = next; if (S.need && S.got >= S.need) S.over = 1; else if (!next.length || S.t >= LONG || next.length > 12) S.over = -1; return S;
}
export function run(B, put) { const S = start(B, put); while (!S.over) step(S); return S; }
export const used = (put) => Object.keys(put).length;
export function fits(B, put) { const n = {}; for (const i in put) { const [k, r] = put[i]; if (!Number.isInteger(+i) || +i < 0 || +i >= N || B.f[i] || +i === B.at || !PIECES[k] || !(r >= 0 && r < PIECES[k].r)) return false; n[k] = (n[k] || 0) + 1; if (n[k] > (B.box[k] || 0)) return false; } return true; }
// the shortest answer there is, if there is one: a piece is only any use where a marble has been. `most`: how many pieces to try with
export function solve(B, most, { mouse = false, cap = 4e5 } = {}) {
  let left = cap; for (let k = 0; k <= most; k++) { const box = { ...B.box }, put = {}; const go = (d, t0) => { if (--left < 0) return null; const S = run(B, put); if (S.over > 0 && (!mouse || S.mouse) && d === 0) return structuredClone(put); if (!d) return null; for (const [i, t] of S.seen) { if (t < t0 || i < 0 || i === B.at || S.P[i]) continue; for (const q in box) { if (!box[q]) continue; box[q]--; for (let r = 0; r < PIECES[q].r; r++) { put[i] = [q, r]; const a = go(d - 1, t); if (a) return a; } delete put[i]; box[q]++; } } return null; }; const a = go(k, 0); if (a) return a; if (left < 0) return undefined; } return null;
}
export const boardOf = (n) => read(BOARDS[n].b);
export const parOf = (n) => BOARDS[n].p;
export const LAST = BOARDS.length, ROOMS = 5, EACH = 6;
export const starsOf = (S, put, par) => (S.over > 0 ? 1 + (used(put) <= par ? 1 : 0) + (S.mouse ? 1 : 0) : 0);
export const today = (now = Date.now()) => Math.floor(now / 864e5);
export const dailyOf = (d) => { const [b, p, h] = DAILY[((d % DAILY.length) + DAILY.length) % DAILY.length]; return { B: read(b), p, h }; };
export const roomOpen = (c, r) => { const s = (c.x2.lw || {}).s || []; return r === 0 || (r - 1) * EACH + EACH <= s.length && s.slice((r - 1) * EACH, r * EACH).filter(Boolean).length >= EACH - 1; };
export function cleanLong(c) {
  const v = c.x2.lw; if (!v) return; if (typeof v !== 'object' || Array.isArray(v)) { delete c.x2.lw; return; } const num = (q, m) => (Number.isFinite(q) ? Math.max(0, Math.min(m, Math.floor(q))) : 0);
  c.x2.lw = { s: Array.from({ length: LAST }, (_, i) => num((v.s || [])[i], 3)), seen: num(v.seen, 63), d: num(v.d, 1e6), k: num(v.k, 1e6), n: num(v.n, 1e6) };
}

// the house, room by room, and what the sisters have to say to each other in it. H: Hester, C: Constance. They have not spoken for nineteen years, so it all goes by way of whoever is standing there
export const HOUSE = [
  ['The Kitchen', [['H', 'It went through the whole house. You put a marble in up here, and it took the long way round, and at the other end the kettle went on. Uncle Barnaby built it, so that we would get up in the morning.'], ['H', 'It has stood still since we put the wall up. I have got half of it, and she has got the other half. Would you look at mine? I only want to hear the bell. Do not tell her that I asked.']]],
  ['The Parlour', [['H', 'That is Clementine. She bats the first one back, and then she is satisfied, and goes to sleep. You can not be angry with her. I have tried.'], ['C', '(From behind the wallpaper, quite clearly.) Is somebody RUNNING it? ...You may tell my sister that she has got the green chair on my side of the pipe.']]],
  ['The Bathroom', [['C', 'Tell her that the fans were my idea. I was nine. He put them in the next day, and he wrote CONSTANCE on the back, and nobody has ever turned one round to look.'], ['H', '...(She turns one round. She stands there with it for some time.) Tell her that it is very dusty.']]],
  ['The Attic', [['H', 'What did we quarrel about? The house. Who was to have it. We were both so sad, and it was the only thing in the room that one could shout about.'], ['C', 'There is a box up there with my name on it. There are nineteen birthday cards in it. She has not posted one of them. I know, because I have got nineteen as well.']]],
  ['The Wall', [['C', 'He left a hole in the wall for the marble. When we had it built. The builder said, "Who asked for that hole?", and nobody had.'], ['H', 'This is the last bit. It begins with me, and it ends with her. ...Is my hair all right? Do not tell her that I asked that, either.']]],
];
