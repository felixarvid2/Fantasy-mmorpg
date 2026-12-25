// The Kitchen Table War: an old war, played again on a tablecloth. Nothing here is left to chance once a turn has begun: whoever is going to hit you has already said where.
// The same rules run on the server, in the window (which shows what a move will do before it is made) and in the solver that proves that every battle can be won.
export const N = 8, DIRS = [[1, 0], [0, 1], [-1, 0], [0, -1]];
// tiles: '.' cloth, 'b' a stack of books, 't' spilled tea, 'j' jam (whoever stands in it stays), 'g' butter (whoever is pushed onto it slides), 'p' pepper (whoever is pushed onto it sneezes one step further), ' ' no table
export const TILES = { b: ['Books', 'Nobody gets past a stack of books.'], t: ['Spilled tea', 'Lead does not float. Do not end up in it.'], j: ['Jam', 'Whoever stands in jam at the start of a turn stays there.'], g: ['Butter', 'Whoever is pushed onto butter keeps on sliding.'], p: ['Pepper', 'Whoever is pushed onto pepper sneezes one step further.'] };
// yours. act: what it does, and to whom
export const PIECES = {
  knight: { n: 'Sir Button', hp: 3, mv: 3, act: 'shove', a: 'Shove', w: 'Hits the one next to him for 1, and pushes them a step back.', open: 0, say: 'He has lost his sword twice. He uses the shield.' },
  cannon: { n: 'Aunt Bertha', hp: 2, mv: 3, act: 'lob', a: 'Boom', w: 'Shoots over everything in a straight line, from two steps and up. 1 damage where it lands, and everybody next to that is pushed away from it.', open: 0, say: 'Loud, and very sorry about it afterwards.' },
  hook: { n: 'The Fishwife', hp: 2, mv: 3, act: 'pull', a: 'Haul in', w: 'Pulls the first piece in a straight line all the way in to her. No damage.', open: 0, say: 'She has never let go of anything in her life.' },
  pepper: { n: 'The Pepper Pot', hp: 3, mv: 3, act: 'sneeze', a: 'Sneeze', w: 'Everybody next to it is pushed one step away. No damage.', open: 2, say: 'It is not a soldier. It was on the table, and it would not leave.' },
  rider: { n: 'Thursday\'s Cavalry', hp: 2, mv: 4, act: 'charge', a: 'Charge', w: 'Rides in a straight line until something is in the way. 2 damage to that, and a push.', open: 4, say: 'The other horses are under the sofa. We have looked.' },
  drum: { n: 'The Drummer', hp: 2, mv: 4, act: 'turn', a: 'About turn!', w: 'The first enemy in a straight line turns round, and aims the other way.', open: 6, say: 'They have all been told to listen to the drum. All of them. That was the mistake.' },
  nurse: { n: 'Sister Sugar', hp: 2, mv: 3, act: 'mend', a: 'Bandage', w: 'Somebody next to her, or a piece of china, gets 1 back, and is spared the next hit.', open: 8, say: 'She has got a very small needle, and no patience.' },
  thimble: { n: 'The Thimble', hp: 2, mv: 2, act: 'swap', a: 'Beg your pardon', w: 'Changes places with any piece within four steps that is not china.', open: 11, say: 'Nobody has ever seen it move. It has just always been standing somewhere else.' },
  cork: { n: 'Corporal Cork', hp: 2, mv: 3, act: 'block', a: 'Put a cork in it', w: 'Puts a cork down, one or two steps away in a straight line. It takes one hit.', open: 13, say: 'There is no problem that he has not put a cork in.' },
};
export const PIECE_IDS = Object.keys(PIECES);
// theirs. at: how it hits
export const FOES = {
  ginger: { n: 'Gingerbread Guard', hp: 2, mv: 3, at: 'near', d: 1, w: 'Hits the one in front of it.' },
  nut: { n: 'Nutcracker', hp: 3, mv: 2, at: 'near', d: 2, w: 'Bites the one in front of it, hard.' },
  pop: { n: 'Popgun', hp: 2, mv: 3, at: 'line', d: 1, w: 'Hits the first thing in a straight line.' },
  frog: { n: 'Jelly Mortar', hp: 1, mv: 3, at: 'lob', d: 1, w: 'Drops something wobbly two to four steps away, over everybody.' },
  mouse: { n: 'Clockwork Mouse', hp: 2, mv: 4, at: 'run', d: 2, w: 'Runs until it hits something. It does not look where the table ends.' },
  blanc: { n: 'Blancmange', hp: 4, mv: 2, at: 'all', d: 1, w: 'Wobbles into everybody next to it.' },
  moth: { n: 'Moth', hp: 1, mv: 5, at: 'near', d: 1, fly: 1, w: 'Flies. Tea and table edges are nothing to it.' },
  major: { n: 'Drum Major', hp: 2, mv: 3, at: '', d: 0, w: 'As long as it stands, all the others hit 1 harder.' },
  king: { n: 'The Wooden King', hp: 5, mv: 2, at: 'wide', d: 2, heavy: 1, w: 'Hits the three in front of him. Cannot be pushed by anybody.' },
};
export const CHINA = { cup: { n: 'A cup', hp: 1 }, pot: { n: 'The teapot', hp: 2 }, clock: { n: 'The egg timer', hp: 2 } };
const CORK = { n: 'A cork', hp: 1 };
export const defOf = (u) => (u.s === 'p' ? PIECES[u.k] : u.s === 'e' ? FOES[u.k] : u.s === 'c' ? CHINA[u.k] : CORK);
export const inOn = (s, x, y) => x >= 0 && y >= 0 && x < N && y < N && s.t[y * N + x] !== ' ', tile = (s, x, y) => (x >= 0 && y >= 0 && x < N && y < N ? s.t[y * N + x] : ' '), at = (s, x, y) => s.u.find((u) => u.x === x && u.y === y);
export const clone = (s) => ({ ...s, u: s.u.map((u) => ({ ...u, aim: u.aim && { ...u.aim } })), sp: s.sp.map((q) => [...q]), cat: s.cat && { ...s.cat }, n: { ...s.n } });
const rnd = (s) => { s.r = (s.r + 0x6d2b79f5) | 0; let t = Math.imul(s.r ^ (s.r >>> 15), 1 | s.r); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
export const china = (s) => s.u.reduce((a, u) => a + (u.s === 'c' ? 1 : 0), 0), mine = (s) => s.u.filter((u) => u.s === 'p'), foes = (s) => s.u.filter((u) => u.s === 'e');

// ---- what happens to a piece
function out(s, u, how, ev) { s.u = s.u.filter((q) => q !== u); ev.push({ t: how, i: u.i, x: u.x, y: u.y, k: u.k, s: u.s }); s.n[u.s] = (s.n[u.s] || 0) + 1; if (how === 'fall' && u.s === 'e') s.n.edge = (s.n.edge || 0) + 1; if (how === 'sink' && u.s === 'e') s.n.tea = (s.n.tea || 0) + 1; }
function hurt(s, u, d, ev, by = '') { if (!d || !s.u.includes(u)) return; if (u.sh) { u.sh = 0; ev.push({ t: 'spare', i: u.i }); return; } u.hp -= d; ev.push({ t: 'hit', i: u.i, d }); if (u.hp <= 0) { if (by === 'e' && u.s === 'e') s.n.own = (s.n.own || 0) + 1; out(s, u, u.s === 'c' ? 'smash' : 'out', ev); } }
function push(s, u, dx, dy, ev) {
  const D = defOf(u); if (u.s === 'c' || D.heavy) return; for (let k = 0; k < 9; k++) {
    const x = u.x + dx, y = u.y + dy; if (!inOn(s, x, y)) { if (D.fly) return; ev.push({ t: 'push', i: u.i, x, y }); out(s, u, 'fall', ev); return; } const c = tile(s, x, y); if (c === 'b') { ev.push({ t: 'bump', i: u.i, dx, dy }); hurt(s, u, 1, ev); return; }
    const o = at(s, x, y); if (o) { ev.push({ t: 'bump', i: u.i, dx, dy }); hurt(s, u, 1, ev); hurt(s, o, 1, ev); return; } u.x = x; u.y = y; ev.push({ t: 'push', i: u.i, x, y }); if (c === 't' && !D.fly) { out(s, u, 'sink', ev); return; } if (D.fly || (c !== 'g' && c !== 'p')) return; if (c === 'p') ev.push({ t: 'achoo', x, y });
  }
}
// ---- where a piece may go, and what it may do there
export function moves(s, u) { // straight round corners, never through anybody
  if (u.s === 'p' && (u.did || u.mvd)) return []; if (u.stuck) return []; const D = defOf(u), seen = new Map([[u.y * N + u.x, 0]]), q = [[u.x, u.y]], L = []; while (q.length) { const [x, y] = q.shift(), d = seen.get(y * N + x); if (d >= D.mv) continue; for (const [dx, dy] of DIRS) { const a = x + dx, b = y + dy, k = b * N + a, c = tile(s, a, b); if (seen.has(k) || !inOn(s, a, b) || (!D.fly && (c === 'b' || c === 't')) || (at(s, a, b) && !(D.fly && at(s, a, b)))) continue; seen.set(k, d + 1); q.push([a, b]); if (!at(s, a, b) && c !== 'b' && c !== 't') L.push([a, b]); } } return L;
}
const first = (s, x, y, dx, dy, self) => { for (let k = 1; k < N; k++) { const a = x + dx * k, b = y + dy * k; if (!inOn(s, a, b)) return null; if (tile(s, a, b) === 'b') return { x: a, y: b, k }; const o = at(s, a, b); if (o && o !== self) return { x: a, y: b, k, o }; } return null; };
export function targets(s, u, x = u.x, y = u.y) {
  if (u.did) return []; const L = [], act = PIECES[u.k].act, see = (a, b) => { const o = at(s, a, b); return o === u ? null : o; };
  if (act === 'sneeze') return DIRS.some(([dx, dy]) => see(x + dx, y + dy)) ? [[x, y]] : [];
  if (act === 'swap') { for (const o of s.u) if (o !== u && o.s !== 'c' && Math.abs(o.x - x) + Math.abs(o.y - y) <= 4 && !defOf(o).heavy) L.push([o.x, o.y]); return L; }
  for (const [dx, dy] of DIRS) {
    const a = x + dx, b = y + dy; if (act === 'shove') { if (see(a, b)) L.push([a, b]); } else if (act === 'mend') { const o = see(a, b); if (o && o.s !== 'e' && o.s !== 'n') L.push([a, b]); }
    else if (act === 'block') { for (let k = 1; k <= 2; k++) { const p = x + dx * k, q = y + dy * k, c = tile(s, p, q); if (!inOn(s, p, q) || c === 'b' || see(p, q)) break; if (c !== 't') L.push([p, q]); } }
    else if (act === 'lob') { for (let k = 2; k < N; k++) if (inOn(s, x + dx * k, y + dy * k)) L.push([x + dx * k, y + dy * k]); }
    else { const f = first(s, x, y, dx, dy, u); if (!f || !f.o) continue; if (act === 'pull' && (f.k < 2 || f.o.s === 'c' || defOf(f.o).heavy)) continue; if (act === 'turn' && (f.o.s !== 'e' || !f.o.aim)) continue; L.push([f.x, f.y]); }
  } return L;
}
function perform(s, u, x, y, ev) {
  const act = PIECES[u.k].act, dx = Math.sign(x - u.x), dy = Math.sign(y - u.y), o = at(s, x, y); u.did = 1; ev.push({ t: 'act', i: u.i, a: act, x, y });
  if (act === 'shove') { hurt(s, o, 1, ev); if (s.u.includes(o)) push(s, o, dx, dy, ev); } else if (act === 'sneeze') { for (const [a, b] of DIRS) { const q = at(s, u.x + a, u.y + b); if (q) push(s, q, a, b, ev); } }
  else if (act === 'lob') { if (o) hurt(s, o, 1, ev); for (const [a, b] of DIRS) { const q = at(s, x + a, y + b); if (q) push(s, q, a, b, ev); } }
  else if (act === 'pull') { for (let k = 0; k < N && s.u.includes(o) && Math.abs(o.x - u.x) + Math.abs(o.y - u.y) > 1; k++) { const was = o.x * N + o.y; push(s, o, -dx, -dy, ev); if (o.x * N + o.y === was) break; } }
  else if (act === 'charge') { const nx = x - dx, ny = y - dy; for (let k = 0; k < N && (u.x !== nx || u.y !== ny); k++) { u.x += dx; u.y += dy; if (tile(s, u.x, u.y) === 't') { ev.push({ t: 'run', i: u.i, x: u.x, y: u.y }); out(s, u, 'sink', ev); return; } } ev.push({ t: 'run', i: u.i, x: u.x, y: u.y }); hurt(s, o, 2, ev); if (s.u.includes(o)) push(s, o, dx, dy, ev); }
  else if (act === 'turn') { o.aim.dx = -o.aim.dx; o.aim.dy = -o.aim.dy; ev.push({ t: 'turn', i: o.i }); s.n.turn = (s.n.turn || 0) + 1; }
  else if (act === 'mend') { o.hp = Math.min(o.top, o.hp + 1); o.sh = 1; ev.push({ t: 'mend', i: o.i }); }
  else if (act === 'swap') { const [a, b] = [u.x, u.y]; u.x = o.x; u.y = o.y; o.x = a; o.y = b; ev.push({ t: 'swap', i: u.i, j: o.i, x: u.x, y: u.y, a, b }); }
  else if (act === 'block') { s.u.push({ i: ++s.id, k: 'cork', s: 'n', x, y, hp: 1, top: 1 }); ev.push({ t: 'new', i: s.id, k: 'cork', s: 'n', x, y }); }
}
// ---- the other side
export function hits(s, u, x = u.x, y = u.y, A = u.aim) { // the squares it is going to hit, from where it stands now
  if (!A) return []; const D = FOES[u.k], { dx, dy } = A, a = x + dx, b = y + dy; if (D.at === 'near') return inOn(s, a, b) ? [[a, b]] : []; if (D.at === 'lob') { const p = x + dx * A.d, q = y + dy * A.d; return inOn(s, p, q) ? [[p, q]] : []; } if (D.at === 'all') return DIRS.map(([p, q]) => [x + p, y + q]).filter(([p, q]) => inOn(s, p, q)); if (D.at === 'wide') return [[a - dy, b - dx], [a, b], [a + dy, b + dx]].filter(([p, q]) => inOn(s, p, q)); const f = first(s, x, y, dx, dy, u); return f ? [[f.x, f.y]] : [];
}
export const louder = (s) => (s.u.some((u) => u.s === 'e' && u.k === 'major') ? 1 : 0);
function strike(s, ev) { // everybody does what they said that they would
  for (const u of foes(s)) { if (!s.u.includes(u) || !u.aim) continue; const D = FOES[u.k], A = u.aim, d = D.d + louder(s), L = hits(s, u); ev.push({ t: 'atk', i: u.i, k: u.k, how: D.at, dx: A.dx, dy: A.dy, h: L });
    if (D.at === 'run') { let f = first(s, u.x, u.y, A.dx, A.dy, u); for (let k = 0; k < N; k++) { const x = u.x + A.dx, y = u.y + A.dy; if (f && x === f.x && y === f.y) break; if (!inOn(s, x, y)) { ev.push({ t: 'run', i: u.i, x, y }); out(s, u, 'fall', ev); f = null; break; } u.x = x; u.y = y; if (tile(s, x, y) === 't') { ev.push({ t: 'run', i: u.i, x, y }); out(s, u, 'sink', ev); f = null; break; } } if (s.u.includes(u)) ev.push({ t: 'run', i: u.i, x: u.x, y: u.y }); if (f && f.o) hurt(s, f.o, d, ev, 'e'); }
    else for (const [x, y] of L) { const o = at(s, x, y); if (o) hurt(s, o, d, ev, 'e'); } u.aim = null; }
  if (s.cat) { const { x, y, dx, dy } = s.cat, L = s.u.filter((u) => (dx ? u.y === y : u.x === x)).sort((a, b) => (b.x - a.x) * dx + (b.y - a.y) * dy); ev.push({ t: 'paw', x, y, dx, dy }); for (const u of L) for (let k = 0; k < 2 && s.u.includes(u); k++) push(s, u, dx, dy, ev); s.cat = null; }
}
function plan(s, ev) {
  const T = BATTLES[s.b]; for (const u of foes(s)) {
    const D = FOES[u.k], from = [u.x, u.y]; let best = null, bv = -1e9; for (const [x, y] of [from, ...moves(s, u)]) {
      const c = tile(s, x, y), goal = Math.min(...s.u.map((o) => (o.s === 'c' || o.s === 'p' ? Math.abs(o.x - x) + Math.abs(o.y - y) + (o.s === 'p' ? 2 : 0) : 99))), edge = DIRS.filter(([a, b]) => !inOn(s, x + a, y + b) || tile(s, x + a, y + b) === 't').length, base = (D.at ? -goal * 0.35 : goal * 0.2) - (D.fly ? 0 : edge * 0.55) - (c === 'j' ? 1.2 : 0) - (s.sp.some((q) => q[0] === x && q[1] === y) ? 3 : 0) + rnd(s) * 0.7; if (!D.at) { if (base > bv) { bv = base; best = [x, y, null]; } continue; }
      const L = D.at === 'all' ? [{ dx: 1, dy: 0 }] : D.at === 'lob' ? DIRS.flatMap(([dx, dy]) => [2, 3, 4].map((d) => ({ dx, dy, d }))) : DIRS.map(([dx, dy]) => ({ dx, dy }));
      for (const A of L) { let v = base; const H = hits(s, u, x, y, A); for (const [a, b] of H) { const o = at(s, a, b); if (!o || o === u) continue; v += o.s === 'c' ? 5 + (T.greedy ? 2 : 0) : o.s === 'p' ? 4.4 + (o.hp <= D.d ? 1 : 0) : o.s === 'e' ? -4 : 0.4; } if (D.at === 'run' && !H.length) v -= 9; if (v > bv) { bv = v; best = [x, y, H.some(([a, b]) => { const o = at(s, a, b); return o && o !== u; }) ? A : null]; } }
    }
    if (best[0] !== u.x || best[1] !== u.y) { u.x = best[0]; u.y = best[1]; ev.push({ t: 'mv', i: u.i, x: u.x, y: u.y }); } u.aim = best[2]; if (u.aim) ev.push({ t: 'aim', i: u.i });
  }
}
function arrive(s, ev) { const next = []; for (const [x, y, k] of s.sp) { const o = at(s, x, y); if (o) { ev.push({ t: 'plug', x, y }); s.n.plug = (s.n.plug || 0) + 1; hurt(s, o, 1, ev); if (at(s, x, y)) next.push([x, y, k]); else spawn(s, k, 'e', x, y, ev); } else spawn(s, k, 'e', x, y, ev); } s.sp = next; }
function spawn(s, k, side, x, y, ev) { const u = { i: ++s.id, k, s: side, x, y, hp: 0, top: 0 }; u.hp = u.top = defOf(u).hp; s.u.push(u); if (ev) ev.push({ t: 'new', i: u.i, k, s: side, x, y }); return u; }
function announce(s, ev) { // who comes next, and from where; and if the cat has seen something
  const T = BATTLES[s.b], L = (T.waves && T.waves[s.turn - 1]) || ''; if (s.turn < T.turns) for (const k of L.split(' ').filter(Boolean)) { const free = T.holes.filter(([x, y]) => !at(s, x, y) && !s.sp.some((q) => q[0] === x && q[1] === y)), c = free.length ? free[Math.floor(rnd(s) * free.length)] : null; if (c) s.sp.push([...c, k]); }
  const C = T.cat && T.cat[s.turn - 1]; if (C) { const L2 = [0, 1, 2, 3, 4, 5, 6, 7].map((q) => [q, s.u.filter((u) => (C[0] === 'r' ? u.y === q : u.x === q) && u.s !== 'c').length + rnd(s) * 0.5]).sort((a, b) => b[1] - a[1])[0][0], back = C[1] === '-'; s.cat = C[0] === 'r' ? { x: back ? 7 : 0, y: L2, dx: back ? -1 : 1, dy: 0 } : { x: L2, y: back ? 7 : 0, dx: 0, dy: back ? -1 : 1 }; ev.push({ t: 'cat' }); }
}
function judge(s) {
  const T = BATTLES[s.b]; if (s.over) return; if (!mine(s).length) s.over = 'none'; else if (T.goal === 'peace' && (s.n.p || s.n.e || s.n.c)) s.over = 'lost'; else if (china(s) < T.need) s.over = 'china'; else if (T.goal === 'clear' && !foes(s).length && !s.sp.length && !(T.waves || []).slice(s.turn).some(Boolean)) s.over = 'win'; else if (T.goal === 'reach' && s.u.some((u) => u.s === 'p' && u.x === T.to[0] && u.y === T.to[1])) s.over = 'win'; else if (T.goal === 'king' && !s.u.some((u) => u.k === 'king')) s.over = 'win'; else if (s.turn > T.turns) s.over = T.goal === 'hold' || T.goal === 'peace' ? 'win' : 'late';
}
export function begin(b, squad, seed = 0) {
  const T = BATTLES[b], s = { b, t: '', u: [], id: 0, turn: 1, sp: [], cat: null, r: (b + 1) * 7919 + seed, over: '', n: {} }, rows = T.map.map((r) => r.padEnd(N, ' ')); let t = ''; const later = []; rows.forEach((r, y) => [...r].forEach((c, x) => { const k = LEGEND[c]; if (/[123]/.test(c)) { later[+c - 1] = [x, y]; t += '.'; } else if (k) { spawn(s, k, FOES[k] ? 'e' : 'c', x, y); t += '.'; } else t += c === 'o' ? '.' : c; })); s.t = t; later.forEach(([x, y], i) => { if (squad[i]) spawn(s, squad[i], 'p', x, y); }); s.c0 = china(s); const ev = []; announce(s, ev); plan(s, ev); return s;
}
// one thing at a time. Hands back what happened, in order, or nothing if it may not be done
export function go(s, a) {
  if (s.over || !a) return null; const ev = []; if (a.k === 'end') {
    strike(s, ev); judge(s); if (s.over) return ev; s.turn++; judge(s); if (s.over) return ev; arrive(s, ev); judge(s); if (s.over) return ev; for (const u of s.u) { u.did = u.mvd = 0; u.sh = u.s === 'p' || u.s === 'c' ? 0 : u.sh; u.stuck = tile(s, u.x, u.y) === 'j' && !defOf(u).fly ? 1 : 0; } announce(s, ev); ev.push({ t: 'turn!' }); plan(s, ev); return ev;
  }
  const u = s.u.find((q) => q.i === a.i && q.s === 'p'); if (!u) return null; const has = (L) => L.some(([x, y]) => x === a.x && y === a.y);
  if (a.k === 'mv') { if (!has(moves(s, u))) return null; u.x = a.x; u.y = a.y; u.mvd = 1; ev.push({ t: 'mv', i: u.i, x: u.x, y: u.y }); judge(s); return ev; }
  if (a.k === 'do') { if (!has(targets(s, u))) return null; perform(s, u, a.x, a.y, ev); judge(s); return ev; } return null;
}
export const WISH = {
  all: ['Bring all three of them home', (s) => !s.n.p], edge: (n) => [`Push ${n} of them off the table`, (s) => (s.n.edge || 0) >= n], tea: (n) => [`Drop ${n} of them in the tea`, (s) => (s.n.tea || 0) >= n], own: (n) => [`Let them hit ${n === 1 ? 'one' : n} of their own`, (s) => (s.n.own || 0) >= n], out: (n) => [`Get rid of ${n} of them`, (s) => (s.n.e || 0) >= n], plug: (n) => [`Stand on the crumbs ${n} times`, (s) => (s.n.plug || 0) >= n], kind: ['Nobody at all is hurt', (s) => !s.n.p && !s.n.e], fast: (n) => [`Be done before turn ${n}`, (s) => s.turn < n],
};
export const wishOf = (T) => (Array.isArray(T.wish) ? WISH[T.wish[0]](T.wish[1]) : WISH[T.wish]);
export const GOAL = { hold: (T) => `Hold out for ${T.turns} turns`, clear: (T) => `Clear the table within ${T.turns} turns`, reach: (T) => `Get somebody to the flag within ${T.turns} turns`, king: (T) => `Knock over the Wooden King within ${T.turns} turns`, peace: (T) => `${T.turns} turns, and everybody comes home. Both sides` };
export const chinaWish = (T) => (T.br ? 'No more than one piece of china broken' : T.map.some((r) => /[cTC]/.test(r)) ? 'No china broken' : 'Everybody is still standing');
export const starBits = (s) => (s.over !== 'win' ? 0 : 1 | (china(s) >= s.c0 - (BATTLES[s.b].br || 0) ? 2 : 0) | (wishOf(BATTLES[s.b])[1](s) ? 4 : 0));
export const bits3 = (b) => (b & 1) + ((b >> 1) & 1) + ((b >> 2) & 1), starsOf = (x) => ((x && x.s) || []).reduce((a, b) => a + bits3(b), 0), openTo = (x) => { let n = 0; for (const b of (x && x.s) || []) { if (!(b & 1)) break; n++; } return Math.min(n, BATTLES.length - 1); }, wonOf = (x) => ((x && x.s) || []).filter((b) => b & 1).length, gotPiece = (x, k) => wonOf(x) >= PIECES[k].open;
export const tableOf = (c) => (c.x2.tw ??= { s: [], n: 0 });
export function cleanTable(c) { const x = c.x2 && c.x2.tw; if (x === undefined) return; if (!x || typeof x !== 'object' || Array.isArray(x)) { delete c.x2.tw; return; } const int = (v, t = 1e6) => Math.max(0, Math.min(t, Math.floor(+v) || 0)); c.x2.tw = { s: (Array.isArray(x.s) ? x.s : []).slice(0, BATTLES.length).map((v) => int(v) & 7), n: int(x.n), ...(x.d ? { d: int(x.d), k: int(x.k, 9) } : {}), q: squadOf(x) }; }
export const squadOf = (x, L = x && x.q) => { const q = [...new Set(Array.isArray(L) ? L : [])].filter((k) => PIECE_IDS.includes(k) && gotPiece(x, k)).slice(0, 3); for (const k of PIECE_IDS) if (q.length < 3 && !q.includes(k)) q.push(k); return q; };
const LEGEND = { c: 'cup', T: 'pot', C: 'clock', G: 'ginger', N: 'nut', P: 'pop', F: 'frog', M: 'mouse', B: 'blanc', O: 'moth', D: 'major', K: 'king' };
export const EVENINGS = ['Monday: The Breakfast Campaign', 'Tuesday: The Siege of the Tea Tray', 'Wednesday: The Butter Retreat', 'Thursday: The Animal', 'Friday: Crumb Hill'];
// holes: where the crumbs lie, and new ones come up. waves: who is announced on turn 1, 2, 3...
const B = (n, map, o) => ({ n, map, goal: 'hold', turns: 4, need: 1, wish: 'all', holes: [], waves: [], ...o });
export const BATTLES = [
  B('The First Biscuit', ['........', '...c...G', '........', '.....1..', '..2.....', '...3....', '......c.', '.....G..'], { goal: 'clear', turns: 4, wish: ['edge', 1], say: 'We begin at breakfast. We always begin at breakfast. That is a gingerbread guard, and it is going to hit that cup. It has already said so. In a war, my dear, everybody always says so. Nobody listens.' }),
  B('A Difference of Opinion', ['........', '..G...c.', '........', 'c...1...', '....2.P.', '...3....', '.c......', '........'], { goal: 'hold', turns: 3, wish: 'all', need: 2, say: 'A popgun hits the first thing in its way. So put something in its way. It does not matter whose it is.' }),
  B('More of Them', ['.o....o.', '...cc...', '.G......', '...1.2..', '....3...', '......G.', '..c..c..', 'o......o'], { waves: ['ginger', 'pop'], need: 2, wish: 'all', turns: 4, say: 'Do you see the crumbs? There is one of them under every crumb. Stand on it, and it cannot come up. It will hurt your foot.' }),
  B('The Toast Rack', ['..bb....', '.c..G...', '....b.o.', '.1......', '..2.b..N', '.3..c.c.', '....b.o.', '........'], { waves: ['pop', 'ginger'], need: 1, wish: ['out', 2], turns: 4, say: 'That one bites. He did not in the beginning. It was a very long war.' }),

  B('The Tray', ['..tt..o.', '.ct..G..', '.....t..', 'c.1..t.F', '...2....', '.t.3.t..', '.tc..tG.', '..o.....'], { waves: ['ginger', 'frog'], need: 1, wish: ['tea', 2], turns: 4, say: 'Hubert has spilled his tea again. He says that it is a river now. He ALWAYS says that it is a river now.' }),
  B('Two Bridges', ['...tt...', '.G.tt.c.', '........', '.P.tt.1.', '...tt2c.', '........', '.N.tt3..', '...tt.c.'], { goal: 'hold', waves: ['', 'ginger'], holes: [[0, 2], [0, 5]], need: 2, wish: ['tea', 3], turns: 5, say: 'Two bridges, and three of us. That is one bridge too many or one of us too few. I have never decided which.' }),
  B('The Messenger', ['1....G..', '2..b....', '3..bt..P', '...tt...', '.G....b.', 'c.......', '.o....N.', '.....o..'], { goal: 'reach', to: [7, 7], waves: ['ginger', 'pop'], need: 0, wish: 'all', turns: 5, say: 'Somebody has to get to the salt cellar with a letter. It does not matter who. It mattered a great deal to whoever it was.' }),
  B('The Drum Major', ['..o..o..', '.c.D....', '....G.c.', '..P.....', '........', '.1.2.3..', 'c......c', '...tt...'], { waves: ['ginger', 'moth'], need: 2, wish: 'all', turns: 4, say: 'He does not do anything at all. He just stands there, and everybody else hits harder. I have met a number of them since then. Some of them were in the government.' }),

  B('The Butter Dish', ['....o...', '.G.ggg..', '...g.gc.', '.c.ggg.G', '........', '..1.2.3.', '..ggg.c.', '.Mg.g..o'], { waves: ['ginger', 'mouse'], need: 1, wish: ['edge', 2], turns: 4, say: 'Nobody can stand still in butter. That goes for them, and it goes for you. The mouse has not understood that a table stops somewhere. We let it find out.' }),
  B('A Sticky Business', ['.jj...o.', '.c...N..', '..j1....', 'o..2.j.c', '...3.j..', '.B...j..', '.....c..', '..o...j.'], { waves: ['ginger', 'frog', 'moth'], need: 1, wish: ['plug', 2], turns: 5, say: 'Raspberry. Whoever wakes up in it stays in it. ...Did we have raspberry? Hubert. Did we have raspberry, the last time?' }),
  B('The Retreat', ['G..g...G', '..1.....', '.2.jj.P.', '..3..b..', 'M...gg..', '..g...b.', '....F...', '......c.'], { goal: 'reach', to: [7, 7], holes: [[0, 6], [7, 1], [3, 0]], waves: ['mouse', 'ginger', 'pop'], need: 0, wish: 'all', turns: 5, say: 'This is where we ran away. In the books it says that we "withdrew in good order". I had one shoe.' }),
  B('The Spice Rack', ['..p..o..', '.c..P...', '..p..p.c', '.G.12...', '...3.p..', 'c.p..G..', '....p.N.', '.o....p.'], { waves: ['mouse', 'moth'], need: 1, wish: ['edge', 3], turns: 4, say: 'Pepper. If you push somebody into it they take an extra step all by themselves. My brother-in-law was exactly like that.' }),

  B('Something on the Chair', ['..o...o.', '.G...c..', '....1...', '.c..2...', '....3.G.', '..P...c.', '........', '...o....'], { waves: ['ginger', 'pop'], cat: ['', 'r+', 'c+'], need: 1, wish: 'all', turns: 4, say: 'We do not talk about Thursday. It is not in any of the books. On Thursday, there was an animal. ...Her name is Marmalade. She lives here.' }),
  B('The Paw', ['o..c...o', '..G..G..', '........', '.1.2.3..', '....b...', '..N...M.', '.c....c.', '...oo...'], { waves: ['ginger moth', 'pop'], cat: ['r-', '', 'c-', 'r+'], need: 1, wish: ['edge', 3], turns: 5, say: 'She does not take sides. She has never taken sides. That is what is so terrible about her.' }),
  B('Moths', ['.O....O.', '...T....', '........', '..1.2...', '...3..t.', '.O....t.', '..c..c..', 'o......o'], { waves: ['moth moth', 'moth ginger', 'moth'], cat: ['', 'c+', '', 'r-'], need: 1, wish: ['out', 6], turns: 5, say: 'They come when we light the lamp. We could put out the lamp. Nobody ever thought of that. Forty years, and nobody thought of it.' }),
  B('The Quiet Hour', ['..tbt...', '.C...G..', '...1....', 'o..2..Po', '...3....', '.G...t..', '..N..tC.', '...o....'], { waves: ['frog', 'mouse major', 'ginger'], cat: ['r+', '', 'r-', 'c+'], need: 1, wish: ['own', 2], turns: 5, say: 'Two egg timers. When they are both broken nobody knows how long it has been going on. I sometimes think that somebody did it on purpose.' }),

  B('The Wooden King', ['...K....', '.G....G.', '........', '.c....c.', '........', '..1.2.3.', '...cc...', 'o......o'], { goal: 'king', waves: ['', 'ginger', '', 'pop'], need: 1, wish: 'all', turns: 7, say: 'That is their king. He is a clothes peg. Nobody can push him anywhere. We had one just like that. I had to salute it.' }),
  B('The Last Tuesday', ['o.t..t.o', '..c..c.N', '........', '...1....', 'P...2...', '...3....', '..c..c.B', 'o.t..t.o'], { waves: ['ginger', 'mouse', ''], need: 1, br: 1, wish: ['tea', 2], turns: 5, say: 'It was over by then. Everybody knew that it was over. There was a letter on the way that said so. It had got stuck behind a mule.' }),
  B('The Night Before', ['o.jj...o', '......b.', '..b.c...', '..1..g..', '.2..Tg.K', '..3..g..', '..b.c...', 'o...jjMo'], { br: 1, waves: ['', 'frog ginger', 'moth pop', ''], cat: ['', '', 'r+', ''], need: 1, wish: 'all', turns: 5, say: 'We could hear them singing, on the other side of the hill. It was the same song. They had other words to it. I liked theirs better.' }),
  B('Crumb Hill', ['.G....P.', '........', '...bb...', '...bb...', 'M......G', '........', '..12.3..', '........'], { goal: 'peace', turns: 4, need: 0, wish: 'kind', say: '...' }),
];
for (const T of BATTLES) T.map.forEach((r, y) => [...r].forEach((c, x) => { if (c === 'o') T.holes.push([x, y]); }));
