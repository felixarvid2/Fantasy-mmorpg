// The Rumpus: companions pushing one another over a rope. Both sides choose at the same time, and every animal gives itself away beforehand, to whoever has learned to look.
import { BEASTS, EXTRA, KINDS, LOAN, LOAN_NAME } from './rumpbeasts.js';
import { CUPS, GUEST, RIVALS, RUNGS } from './rumpfolk.js';
import { MOBS } from './monsters.js';
import { elementMult } from './formulas.js';
export { BEASTS, EXTRA, KIND, KINDS, LOAN, LOAN_NAME } from './rumpbeasts.js';
export { CUPS, GUEST, RIVALS, RUNGS } from './rumpfolk.js';

export const EDGE = 6, TEAM = 3, LONG = 7, COST = { r: 1, t: 1, s: 0, x: 3, z: 0 };
const BEAT = { r: 't', t: 's', s: 'r' }, has = (o, k) => Object.prototype.hasOwnProperty.call(o, k), int = (v, a, b) => (Number.isFinite(+v) ? Math.max(a, Math.min(b, Math.floor(+v))) : a);
export const beats = (a, b) => BEAT[a] === b, over = (k) => KINDS.find((q) => BEAT[q] === k); // what beats k
export const breathOf = (k, b = 1) => BEASTS[k][1] + (b >= 4 ? 1 : 0), clings = (b) => b >= 8;
export const strong = (a, b) => a !== b && elementMult(MOBS[a].el, MOBS[b].el) > 1;
const SIZE = { S: 0, M: 1, L: 2 };
// ---- one animal in the ring, and one go
export const enter = (k, b = 1, n = '') => ({ k, b, n, max: breathOf(k, b), br: breathOf(k, b), daze: 0, nap: 0, glue: 0, cheer: 0, peek: 0, clung: 0 });
export const kindOf = (c, m) => (m === 'x' ? BEASTS[c.k][2][1] : m);
export const can = (c, m) => (m === 'z' ? false : !has(COST, m) || c.nap ? false : c.br >= COST[m] && !(c.glue && kindOf(c, m) === 'r'));
export const choices = (c) => ['r', 't', 's', 'x'].filter((m) => can(c, m));
// how far a kind would push, if it came off
export function pushOf(a, b, m, S = {}) { const k = kindOf(a, m), i = KINDS.indexOf(k); let n = BEASTS[a.k][0][i] + (strong(a.k, b.k) ? 1 : 0) + (m === 'x' ? 1 : 0) + (S.grease ? 1 : 0) + (a.cheer ? 2 : 0) + Math.floor(Math.max(0, (S.n || 0) - LONG + 1) / 2); if (k === 'r' && SIZE[MOBS[a.k].size] > SIZE[MOBS[b.k].size]) n++; if (k === 't' && SIZE[MOBS[a.k].size] < SIZE[MOBS[b.k].size]) n++; if (m === 'x' && BEASTS[a.k][2][2] === 'far') n++; return n; }
// S: { at: where they stand (above nought is good for the first), n: goes so far, grease, C: [one, two] }. Changes S, and returns what happened
export function go(S, m0, m1) {
  const C = S.C, M = [m0, m1].map((m, i) => (C[i].nap ? 'z' : can(C[i], m) ? m : 's')), K = M.map((m, i) => (m === 'z' ? 'z' : kindOf(C[i], m))), X = M.map((m, i) => (m === 'x' ? BEASTS[C[i].k][2][2] : '')), ev = { m: M, k: K, from: S.at, win: -1, push: 0, x: ['', ''], out: -1, cling: 0 };
  let w = -1; if (K[0] === 'z' && K[1] !== 'z') w = 1; else if (K[1] === 'z' && K[0] !== 'z') w = 0; else if (beats(K[0], K[1])) w = 0; else if (beats(K[1], K[0])) w = 1; else if ((X[0] === 'echo') !== (X[1] === 'echo')) w = X[0] === 'echo' ? 0 : 1; const tie = w < 0 && K[0] !== 'z' && K[0] !== 's';
  if (K[1 - w] === 'z' && w >= 0 && K[w] === 's') w = -1; // sitting tight in front of somebody who is asleep does nothing at all
  let n = 0; if (w >= 0) n = pushOf(C[w], C[1 - w], M[w], S); else if (tie) { const a = pushOf(C[0], C[1], M[0], S), b = pushOf(C[1], C[0], M[1], S); if (a !== b) { w = a > b ? 0 : 1; n = 1; ev.even = 1; } }
  for (const i of [0, 1]) { const c = C[i]; c.br = Math.max(0, c.br - COST[M[i]]); if (M[i] === 's') c.br = Math.min(c.max, c.br + 2); if (M[i] === 'z') c.br = Math.min(c.max, c.br + 1); for (const k of ['daze', 'nap', 'glue', 'peek']) if (c[k]) c[k]--; } if (S.grease) S.grease--;
  if (w >= 0 && X[1 - w] === 'hold') { n = 0; ev.x[1 - w] = 'hold'; } if (w >= 0 && !ev.even && C[w].cheer) C[w].cheer = 0;
  if (w >= 0) { ev.win = w; ev.push = n; S.at += w ? -n : n; }
  for (const i of [0, 1]) { const x = X[i], a = C[i], b = C[1 - i], won = w === i && !ev.even; if (!x || (EXTRA[x][0] === 'win' && !won)) continue; ev.x[i] = x;
    if (x === 'wind') b.br = Math.max(0, b.br - 2); else if (x === 'thief') { const q = Math.min(2, b.br); b.br -= q; a.br = Math.min(a.max, a.br + q); } else if (x === 'daze') b.daze = 1; else if (x === 'nap') b.nap = 1; else if (x === 'glue') b.glue = 2; else if (x === 'peek') a.peek = 2; else if (x === 'mend') a.br = a.max; else if (x === 'cheer') a.cheer = 1; else if (x === 'grease') S.grease = 3; else if (x === 'swap') { const good = i ? -ev.from : ev.from; if (good < 0) { S.at = -ev.from + (i ? -1 : 1); ev.push = Math.abs(S.at - ev.from); } else ev.x[i] = ''; } }
  if (Math.abs(S.at) >= EDGE) { const o = S.at > 0 ? 1 : 0; if (clings(C[o].b) && !C[o].clung) { C[o].clung = 1; S.at = o ? EDGE - 1 : 1 - EDGE; ev.cling = o + 1; } else { S.at = o ? EDGE : -EDGE; ev.out = o; } }
  S.n++; ev.to = S.at; return ev;
}
// ---- somebody else's head: what they do next. `like` how they are, `wit` how clever, `seen` what the other side has been doing
export function choose(S, i, like, wit, seen = [], rnd = Math.random) {
  const a = S.C[i], b = S.C[1 - i], L = choices(a); if (!L.length) return 'z'; const W = {}; for (const m of L) { const k = kindOf(a, m); W[m] = like[KINDS.indexOf(k)] * (m === 'x' ? 0.45 + wit * 0.12 : 1) + 0.2; if (wit > 1) W[m] *= 0.6 + pushOf(a, b, m, S) * 0.2; }
  if (a.br <= 1 && W.s) W.s *= 2 + wit * 0.4; if (a.br === a.max && W.s) W.s *= 0.7;
  if (wit > 0) { const them = choices(b), P = { r: 0, t: 0, s: 0 }; for (const m of them) P[kindOf(b, m)] += 1; if (b.nap) { P.r = P.s = 0; P.t = 0; if (W.s) W.s *= 0.05; } if (wit > 1) for (const q of seen.slice(-4)) if (P[q]) P[q] += wit > 2 ? 0.9 : 0.55; const t = P.r + P.t + P.s; if (t) for (const m of L) { const k = kindOf(a, m), good = P[BEAT[k]] / t, bad = P[over(k)] / t; W[m] *= Math.max(0.12, 1 + (good - bad) * (0.5 + wit * 0.45)); } }
  let t = 0; for (const m of L) t += W[m]; t *= rnd(); for (const m of L) { t -= W[m]; if (t <= 0) return m; } return L[0];
}
const some = (c, rnd) => { const L = choices(c); return L.length ? L[Math.floor(rnd() * L.length)] : 'z'; };
// what the eye sees: the look before the go. [text, which look (0..2) or -1, is it true]
export function lookFor(c, m, hide, lie, rnd = Math.random) { const k = kindOf(c, m), i = KINDS.indexOf(k); if (i < 0) return ['is fast asleep', -1, 1]; if (rnd() < hide) return ['looks at you, and gives nothing away', -1, 1]; const j = rnd() < lie ? (i + 1 + Math.floor(rnd() * 2)) % 3 : i; return [BEASTS[c.k][3][j], j, j === i ? 1 : 0]; }

// ---- the ring itself
let count = () => {}, grow = () => {}; export const useRumpCount = (f, g) => { count = f; grow = g; };
export const rumpOf = (c) => { const x = c.x2; return (x.rump = x.rump || { won: {}, w: 0, l: 0, seen: {}, d: 0, n: 0, cup: 0 }); };
export function cleanRump(c) { const x = c.x2, R = x.rump; if (!R) return; if (typeof R !== 'object' || Array.isArray(R)) { delete x.rump; return; } const O = (v) => (v && typeof v === 'object' && !Array.isArray(v) ? v : {}); R.won = Object.fromEntries(Object.entries(O(R.won)).filter(([k, v]) => has(RIVALS, k) && v > 0)); R.seen = Object.fromEntries(Object.entries(O(R.seen)).filter(([k, v]) => has(BEASTS, k) && v > 0 && v < 8)); for (const k of ['w', 'l', 'd', 'n', 'cup']) R[k] = int(R[k], 0, 1e9); if (!Array.isArray(R.t)) delete R.t; }
export const rungOf = (R) => { const i = RUNGS.findIndex(([k]) => !R.won[k]); return i < 0 ? RUNGS.length : i; };
const DAY = () => Math.floor(Date.now() / 864e5); let ID = 1; export const liveRumps = new Set();
// who one brings: numbers for one's own, 'l0'.. for the League's
export function teamOf(p, t) { const P = p.c.x2.pets || [], out = [], used = new Set(); for (const q of Array.isArray(t) ? t.slice(0, TEAM) : []) { const s = String(q); if (used.has(s)) continue; used.add(s); if (/^l[0-2]$/.test(s)) { const k = LOAN[+s[1]]; out.push({ k, b: 1, n: LOAN_NAME[k], loan: 1 }); } else if (Number.isInteger(q) && P[q] && has(BEASTS, P[q].id)) out.push({ k: P[q].id, b: P[q].b, n: P[q].n, pet: P[q] }); } for (let i = 0; out.length < TEAM && i < 3; i++) if (!used.has(`l${i}`)) out.push({ k: LOAN[i], b: 1, n: LOAN_NAME[LOAN[i]], loan: 1 }); return out; }
export function openRump(w, p, team, foe, o = {}) { // foe: { p, team } another player, or { id, name, sprite, team, like, wit, hide, lie }
  const M = { id: ID++, w, P: [p, foe.p || null], foe, o, T: [team, foe.team], i: [0, 0], S: { at: 0, n: 0, grease: 0, C: [enter(team[0].k, team[0].b, team[0].n), enter(foe.team[0].k, foe.team[0].b || 1, foe.team[0].n || '')] }, pick: [null, null], seen: [[], []], rnd: o.rnd || Math.random, no: 0, at: w.now, over: null };
  for (const q of M.P) if (q) { if (q.rump) closeRump(q.rump, q); q.rump = M; w.halt(q); } liveRumps.add(M); ready(M, null); return M;
}
const brain = (M) => { const c = M.S.C[1], F = M.foe; return c.nap ? 'z' : c.daze ? some(c, M.rnd) : choose(M.S, 1, F.like, F.wit, M.seen[0], M.rnd); };
function ready(M, ev) { // the next go: they make up their mind first, and it shows
  M.no++; M.until = M.w.now + (M.P[1] ? 30 : 240) + (ev ? 3 : 0); M.pick = [null, null]; M.look = null; if (!M.P[1]) { M.pick[1] = brain(M); const c = M.S.C[1]; M.look = c.daze ? ['is seeing stars, and could do anything', -1, 1] : lookFor(c, M.pick[1], M.foe.hide, M.foe.lie, M.rnd); if (M.S.C[0].peek && !c.nap) M.sure = M.pick[1]; else M.sure = ''; }
  show(M, ev); for (const s of [0, 1]) if (M.P[s] && M.S.C[s].nap) { M.pick[s] = 'z'; } M.auto = M.w.now + (ev ? 3.6 : 1.6);
}
const side = (c, t, i) => ({ k: c.k, n: c.n, b: c.b, br: c.br, max: c.max, st: ['daze', 'nap', 'glue', 'cheer'].filter((k) => c[k]), left: t.slice(i).map((q) => q.k) });
function show(M, ev) {
  for (const s of [0, 1]) { const p = M.P[s]; if (!p) continue; const you = M.P[1 - s], S = M.S, F = M.foe, c = S.C[s]; const flip = (e) => (!e ? null : s ? { ...e, m: [e.m[1], e.m[0]], k: [e.k[1], e.k[0]], x: [e.x[1], e.x[0]], from: -e.from, to: -e.to, win: e.win < 0 ? -1 : 1 - e.win, out: e.out < 0 ? -1 : 1 - e.out, cling: e.cling ? 3 - e.cling : 0, look: null } : e);
    p.send({ t: 'rump', a: 'ring', id: M.id, no: M.no, at: s ? -S.at : S.at, n: S.n, gr: S.grease, me: side(c, M.T[s], M.i[s]), you: side(S.C[1 - s], M.T[1 - s], M.i[1 - s]), can: choices(c), look: M.look ? M.look.slice(0, 2) : null, sure: s === 0 ? M.sure : '', ev: flip(ev), where: M.o.where || F.where || 'quay', left: Math.round(M.until - M.w.now), ...(M.o.tale ? { tale: 1 } : {}), foe: you ? { n: you.c.name, l: you.c.line, tr: you.c.tier, x: you.c.sex, h: you.c.hair, dy: you.c.dye } : { id: F.id, n: F.name, s: F.sprite, say: F.say }, over: M.over ? M.over(s) : null }); }
}
export function rumpDo(M, s, m) { if (M.over || M.pick[s] != null || !has(COST, m) || !can(M.S.C[s], m)) return false; M.pick[s] = m; if (M.pick[1 - s] != null) play(M); else if (M.P[1 - s]) M.P[1 - s].send({ t: 'rump', a: 'wait' }); return true; }
function play(M) {
  const S = M.S, L = M.look, c1 = S.C[1], k1 = c1.k; const pick = M.pick.map((m, i) => (M.P[i] && S.C[i].daze ? some(S.C[i], M.rnd) : m)), ev = go(S, pick[0], pick[1]); for (const i of [0, 1]) if (ev.k[i] !== 'z') M.seen[i].push(ev.k[i]);
  if (L && L[1] >= 0 && M.P[0]) { ev.look = [L[1], L[2]]; if (L[2]) { const R = rumpOf(M.P[0].c), was = R.seen[k1] || 0, now = was | (1 << L[1]); if (now !== was) { R.seen[k1] = now; ev.learn = 1; M.P[0].dirty = true; count(M.P[0], 'rumpSeen', Object.values(R.seen).reduce((a, v) => a + (v & 1) + ((v >> 1) & 1) + (v >> 2), 0), true); tellRump(M.P[0]); } } }
  if (ev.push >= 5 && ev.win >= 0 && M.P[ev.win]) count(M.P[ev.win], 'rumpFar');
  if (ev.out >= 0) { const o = ev.out; M.i[o]++; if (M.i[o] >= M.T[o].length) return finish(M, 1 - o, ev); const t = M.T[o][M.i[o]]; ev.next = o; ev.gone = [S.C[0].k, S.C[1].k]; S.C[o] = enter(t.k, t.b || 1, t.n || ''); S.at = 0; S.n = 0; S.grease = 0; S.C[1 - o].br = Math.min(S.C[1 - o].max, S.C[1 - o].br + 1); M.seen = [[], []]; }
  ready(M, ev);
}
function finish(M, res, ev) {
  M.res = res; M.pick = [0, 0]; M.look = null; const pay = [{}, {}], w = M.w; for (const s of [0, 1]) { const p = M.P[s]; if (!p) continue; const R = rumpOf(p.c); if (!M.o.tale) { if (res === s) { R.w++; count(p, 'rumpWon'); if (M.P[1 - s]) count(p, 'rumpPvp'); } else R.l++; } for (const t of M.T[s]) if (t.pet) grow(p, t.pet, res === s ? 12 : 5); if (res === s && !M.o.tale && M.i[s] === 0) count(p, 'rumpClean'); }
  const p = M.P[0], id = M.foe.id; if (p && has(RIVALS, id) && !M.o.tale) {
    const R = rumpOf(p.c), F = RIVALS[id], lv = p.c.level; if (res === 0) { const first = !R.won[id]; R.won[id] = (R.won[id] || 0) + 1; if (R.d !== DAY()) { R.d = DAY(); R.n = 0; } const paid = first || R.n < 5, L = Math.min(lv, F[2] + 6), cr = paid ? Math.round((80 + L * L * 1.6) * (first ? 3 : 1)) : 0; if (!first) R.n++; if (cr) { p.c.cr += cr; p.gain(L * L * (first ? 14 : 4) * w.xpRate, L * L * (first ? 9 : 3) * w.xpRate); p.me(); }
      const ci = CUPS.findIndex((c) => c.folk.includes(id)), C = CUPS[ci]; let cup = 0; if (first) { p.give({ id: 'seal', n: 2 }); count(p, 'rumpFolk', Object.keys(R.won).length, true); if (C.folk.every((k) => R.won[k]) && R.cup <= ci) { R.cup = ci + 1; cup = ci + 1; count(p, 'rumpCup', R.cup, true); p.give({ id: C.prize[0], n: 1 }); p.send({ t: 'got', it: C.prize[0], n: 1 }); } p.bag(); } p.dirty = true; pay[0] = { cr, first: first ? 1 : 0, cup, say: F[10] }; } else pay[0] = { say: F[9] };
  } else if (M.foe.lines) pay[0] = { say: M.foe.lines[res === 0 ? 1 : 0] };
  M.over = (s) => ({ r: res === s ? 1 : -1, ...pay[s] }); M.until = w.now + 120; show(M, ev); for (const q of M.P) if (q) tellRump(q); if (M.o.done) M.o.done(res === 0 ? 1 : -1, M);
}
export function closeRump(M, who) { // somebody walks off. Before the end that is a loss
  if (!liveRumps.has(M)) return; liveRumps.delete(M); for (const q of M.P) if (q && q.rump === M) { q.rump = null; q.send({ t: 'rump', a: 'close', m: !M.over && q !== who && who ? `${who.c.name} has taken their animals and gone home.` : '' }); if (!M.over && who === q && !M.o.tale) rumpOf(q.c).l++; } if (!M.over && M.o.done) M.o.done(-1, M);
}
export function tickRumps(w) { for (const M of [...liveRumps]) { if (M.w !== w) continue; const p = M.P[0], q = M.P[1]; if (!p || p.gone || p.dead || (q && (q.gone || q.dead)) || !p.z || !!p.z.stage !== !!M.o.tale) { closeRump(M, q && (q.gone || q.dead) ? q : p); continue; } if (M.over) { if (w.now > M.until) closeRump(M); continue; } if (w.now > M.auto && M.pick[0] != null && M.pick[1] != null) { play(M); continue; } if (w.now < M.until) continue; for (const s of [0, 1]) if (!M.over && M.pick[s] == null) rumpDo(M, s, 's'); } }
export const tellRump = (p) => p.send({ t: 'rump', a: 'me', ...rumpOf(p.c) });
const foeOf = (id) => { const R = RIVALS[id] || GUEST[id], c = CUPS.find((q) => q.folk.includes(id)), lv = R[2]; return { id, name: R[0], sprite: R[1], team: R[3].map((k) => ({ k, b: lv < 20 ? 1 : lv < 45 ? 4 : lv < 60 ? 6 : 8, n: '' })), like: R[4], wit: R[5], hide: R[6], lie: R[7], say: R[8], lines: [R[9], R[10]], where: c ? c.where : 'quay' }; };
export { foeOf };
export const RUMP_OPS = {
  rump(p, m) {
    const M = p.rump, w = p.w; if (m.a === 'see') return tellRump(p); if (m.a === 'do') { if (M) rumpDo(M, M.P.indexOf(p), String(m.m)); return; } if (m.a === 'up') { if (M) closeRump(M, p); return; }
    if (Array.isArray(m.team)) { const R = rumpOf(p.c); R.t = m.team.slice(0, TEAM).filter((q) => /^l[0-2]$/.test(String(q)) || Number.isInteger(q)); p.dirty = true; if (m.a === 'team') return; }
    if (p.lock || p.dead || p.z.stage || p.trade || p.shop || (M && !M.over)) return;
    if (m.a === 'go') { if (!has(RIVALS, m.k)) return; if (!p.nearNpc((n) => n.id === 'rumpus')) return p.note('Dame Philomena Ruck keeps the ring, in Skyharbor Vael.', 'warn'); const R = rumpOf(p.c), i = RUNGS.findIndex(([k]) => k === m.k); if (i > rungOf(R)) return p.note('One at a time. There is a list.', 'warn'); if (!R.won[m.k] && p.c.inv.length >= 118) return p.note('Make a little room in your bag first. There may be a prize.', 'warn'); count(p, 'rumpPlayed'); openRump(w, p, teamOf(p, m.team), foeOf(m.k)); return; }
    if (m.a === 'ask') { const q = w.players.get(String(m.n || '').toLowerCase()); if (!q || q === p || q.z !== p.z || q.bot || Math.hypot(p.x - q.x, p.y - q.y) > 9 || (q.rump && !q.rump.over) || q.lock || q.dead || q.trade || q.shop) return p.note('They cannot come to the ring right now.', 'warn'); if (w.now - (p.rumpAsk || -9) < 3) return; p.rumpAsk = w.now; p.rumpTeam = teamOf(p, m.team); q.rinv = { from: p, t: w.now + 40 }; q.send({ t: 'rinv', n: p.c.name }); return p.note(`Asked ${q.c.name} for a rumpus.`); }
    if (m.a === 'yes') { const v = p.rinv; p.rinv = null; if (!v || v.t < w.now || v.from.gone || v.from.z !== p.z || (v.from.rump && !v.from.rump.over) || v.from.lock || v.from.dead || !v.from.rumpTeam) return p.note('Too late.', 'info'); openRump(w, v.from, v.from.rumpTeam, { p, team: teamOf(p, m.team) }, { where: 'barn' }); }
  },
};
