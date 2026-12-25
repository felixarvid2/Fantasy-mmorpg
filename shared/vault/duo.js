// The Sunday House: rooms for a big one and a small one. This is only the arithmetic of it, with no pictures and no clock: what a room is made of,
// who can stand where, and how it is done. The play itself is in sunday.js.
//   # wall   . floor   ~ nothing at all   = a railing, that one can only be thrown over   : paper floor and m a mouse hole, for the small one only
//   a b c  a plate that anything will hold down     A B C  a plate for the big one, or for a block      1 2 3  doors that open while every plate of that colour is down     4 5 6  doors that shut while they are
//   O a block, that the big one pushes      > < ^ v  a tin cat, and which way it is looking    x the two mats by the way out    L where the big one begins    l where the small one does
export const RIGHT = [1, 0], DIRS = [[1, 0], [0, 1], [-1, 0], [0, -1]], FAR = 3; // FAR: how many tiles past where they stood the small one flies
const CAT = { '>': 0, v: 1, '<': 2, '^': 3 };

export function read(map) { // the drawing, taken apart once
  const w = map[0].length, h = map.length, R = { w, h, n: w * h, map, c: [], plates: [[], [], []], cats: [], mats: [], O: [], big: -1, small: -1 };
  map.forEach((row, y) => [...row].forEach((ch, x) => {
    const i = y * w + x; let c = ch; if (ch === 'L') { R.big = i; c = '.'; } else if (ch === 'l') { R.small = i; c = '.'; } else if (ch === 'O') { R.O.push(i); c = '.'; } else if (ch === 'x') R.mats.push(i); else if (ch in CAT) R.cats.push([i, CAT[ch]]);
    const p = 'abcABC'.indexOf(ch); if (p >= 0) R.plates[p % 3].push([i, p > 2]); R.c.push(c);
  })); R.step = [1, w, -1, -w]; return R;
}
export const start = (R) => ({ b: R.big, s: R.small, O: [...R.O].sort((a, z) => a - z) });
export const down = (R, S, k) => R.plates[k].length > 0 && R.plates[k].every(([i, heavy]) => S.b === i || S.O.includes(i) || (!heavy && S.s === i)); // is that colour held down?
const doors = (R, S) => [down(R, S, 0), down(R, S, 1), down(R, S, 2)];
// can anybody stand there at all? `small` is who is asking
export function stand(R, S, i, small, D = doors(R, S)) {
  const c = R.c[i]; if (c === '.' || c === 'x' || (c >= 'a' && c <= 'c') || (c >= 'A' && c <= 'C')) return !S.O.includes(i); if (c === ':' || c === 'm') return small; if (c >= '1' && c <= '3') return D[c - 1] && !S.O.includes(i); if (c >= '4' && c <= '6') return !D[c - 4] && !S.O.includes(i); return c === '~' && S.full ? S.full.includes(i) : false;
}
const tall = (R, S, i, D) => { const c = R.c[i]; return c === '#' || c === 'm' || c in CAT || (c >= '1' && c <= '3' && !D[c - 1]) || (c >= '4' && c <= '6' && D[c - 4]); };
// what a cat is looking at: everything in a straight line, until something stands in the way
export function sees(R, S, D = doors(R, S)) { for (const [i, d] of R.cats) { let k = i; for (;;) { k += R.step[d]; if (k === S.s) return i; if (tall(R, S, k, D) || k === S.b || S.O.includes(k)) break; } } return -1; }
export function gaze(R, S, D = doors(R, S)) { const out = []; for (const [i, d] of R.cats) { let k = i; for (;;) { k += R.step[d]; if (tall(R, S, k, D) || k === S.b || S.O.includes(k)) break; out.push(k); } } return out; }
// where the small one comes down, if the big one throws them now; -1 if they are not next to each other
export function flight(R, S, D = doors(R, S)) { const d = R.step.indexOf(S.s - S.b); if (d < 0) return -1; let k = S.s, at = -1; for (let i = 0; i < FAR; i++) { k += R.step[d]; if (tall(R, S, k, D)) break; if (stand(R, S, k, true, D)) at = k; } return at; }
// one step of one of them. Gives the new state, or null
export function step(R, S, small, d, D = doors(R, S)) {
  const k = (small ? S.s : S.b) + R.step[d]; if (small) { if (k === S.b || !stand(R, S, k, true, D)) return null; const N = { ...S, s: k }; return sees(R, N) < 0 ? N : null; }
  if (k === S.s) return null; if (S.O.includes(k)) { const q = k + R.step[d]; if (q === S.s || !(stand(R, S, q, false, D) || (R.c[q] === '~' && !(S.full || []).includes(q)))) return null; const hole = R.c[q] === '~' && !(S.full || []).includes(q), N = { ...S, b: k, O: S.O.filter((o) => o !== k) }; if (hole) N.full = [...(S.full || []), q].sort((a, z) => a - z); else N.O = [...N.O, q].sort((a, z) => a - z); return !under(R, N, k) || sees(R, N) >= 0 ? null : N; }
  if (!stand(R, S, k, false, D)) return null; const N = { ...S, b: k }; return sees(R, N) < 0 ? N : null;
}
const under = (R, S, i) => R.c[i] !== ':' && R.c[i] !== 'm';
export const won = (R, S) => R.mats.length > 1 && R.mats.includes(S.b) && R.mats.includes(S.s);
const key = (S, who) => `${who}|${S.b}|${S.s}|${S.O}|${S.full || ''}`;

// The shortest way, counted in turns: how often one lets go of the one and takes hold of the other. A list of { who, to, throw, push }, or null
export function solve(R, S0 = start(R), who0 = -1, cap = 400000) {
  let now = [], next = [], seen = new Set(), n = 0; const add = (L, S, who, from, how) => { L.push({ S, who, from, how }); };
  for (const w of who0 < 0 ? [0, 1] : [who0]) add(now, S0, w, null, '');
  for (let turns = 0; now.length || next.length; turns++) {
    for (let i = 0; i < now.length; i++) {
      const q = now[i], { S, who } = q, k = key(S, who); if (seen.has(k)) continue; seen.add(k); if (++n > cap) return { over: 1 }; if (won(R, S)) return trace(q, turns, n); const D = doors(R, S);
      for (let d = 0; d < 4; d++) { const N = step(R, S, !!who, d, D); if (N && !seen.has(key(N, who))) add(now, N, who, q, N.O !== S.O ? 'push' : 'walk'); }
      if (!who) { const f = flight(R, S, D); if (f >= 0) { const N = { ...S, s: f }; if (sees(R, N) < 0 && !seen.has(key(N, who))) add(now, N, who, q, 'throw'); } }
      if (!seen.has(key(S, 1 - who))) add(next, S, 1 - who, q, 'swap');
    }
    now = next; next = [];
  }
  return null;
}
function trace(q, turns, n) { const L = []; for (let e = q; e; e = e.from) L.push(e); L.reverse(); return { turns, n, way: L.map(({ S, who, how }) => ({ S, who, how })) }; }
// the next thing to do, in words that a person can use: who, and where to
export function advice(R, S, who, me = who, cap = 400000) { // `who` -1: anybody may begin
  const r = solve(R, S, who, cap); if (r && r.over) return { over: 1 }; if (!r || !r.way) return null; const W = r.way; let i = 1; if (!W[i]) return null; if (W[0].who !== me && me >= 0) return { swap: 1, ...(advice2(W, i) || {}) }; if (W[i].how === 'swap') return { swap: 1, ...(advice2(W, i + 1) || {}) }; return advice2(W, i);
}
function advice2(W, i) { if (!W[i]) return null; const who = W[i].who; if (W[i].how === 'throw') return { who, how: 'throw', to: W[i].S.s }; let j = i; while (W[j + 1] && W[j + 1].who === who && W[j + 1].how === 'walk' && W[j].how === 'walk') j++; if (W[i].how === 'push') return { who, how: 'push', to: W[i].S.b }; return { who, how: 'walk', to: who ? W[j].S.s : W[j].S.b }; }
