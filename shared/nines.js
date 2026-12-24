// Nines: the card game that everybody in the wreck plays. Three by three squares, five cards each, and the sides of the cards do the arguing.
import { MOBS } from './monsters.js';
import { elementMult } from './formulas.js';
let count = () => {}; export const useNineCount = (f) => { count = f; };
const has = (o, k) => typeof k === 'string' && Object.prototype.hasOwnProperty.call(o, k), DAY = () => Math.floor(Date.now() / 864e5);

// ---- the cards. Every monster is one: four sides, north east south west, and one to five stars
const seed = (s) => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619) >>> 0; return () => { h = (Math.imul(h, 1664525) + 1013904223) >>> 0; return (h >>> 8) / 16777216; }; };
export const DECKABLE = Object.keys(MOBS).filter((k) => !MOBS[k].hid && MOBS[k].level && !k.startsWith('kp_'));
export const starsOf = (k) => { const M = MOBS[k]; return M.boss ? 5 : M.level < 15 ? 1 : M.level < 30 ? 2 : M.level < 46 ? 3 : 4; };
const SUM = [0, 13, 16, 19, 22, 26], memo = new Map();
export function sides(k) {
  if (memo.has(k)) return memo.get(k); const r = seed(k), s = starsOf(k), out = [1, 1, 1, 1], W = out.map(() => 0.25 + r() ** 1.6 * 2), top = s > 4 ? 10 : s + 5; let left = SUM[s] - 4 + (r() < 0.3 ? 1 : 0);
  while (left > 0) { let t = 0; const w = W.map((v, i) => (out[i] < top ? v / (0.6 + out[i] * 0.22) : 0)); for (const v of w) t += v; if (!t) break; let q = r() * t, i = 0; while (i < 3 && (q -= w[i]) > 0) i++; if (out[i] >= top) i = out.indexOf(Math.min(...out)); out[i]++; left--; } memo.set(k, out); return out;
}
export const DECK = 5, capOf = (X) => Math.min(20, 12 + Math.floor(Object.keys(X.won).length * 0.6)), // everybody you beat lets you bring a little more to the table
  STARTER = ['glimmop', 'moonhare', 'buzzbit', 'sporeling', 'dewtoad', 'petalwing'];
export const weight = (d) => d.reduce((a, k) => a + starsOf(k), 0);
export const legal = (d, cap = 20) => Array.isArray(d) && d.length === DECK && new Set(d).size === DECK && d.every((k) => DECKABLE.includes(k)) && weight(d) <= cap;
export const beats = (a, b) => a !== b && elementMult(a, b) > 1;

// ---- the rules. A square is null or [monster, side]; a lit square has an element: the right card grows by one there, any other shrinks by one
const AT = [[-3, 0, 2], [1, 1, 3], [3, 2, 0], [-1, 3, 1]], next = (i, d) => { const j = i + AT[d][0]; return j < 0 || j > 8 || (d === 1 && i % 3 === 2) || (d === 3 && i % 3 === 0) ? -1 : j; };
export const edge = (k, d, tile) => Math.max(1, Math.min(11, sides(k)[d] + (tile ? (MOBS[k].el === tile ? 1 : -1) : 0)));
export function lay(B, T, i, k, o) { // lays a card on a copy of the board; gives the new board and what turned over
  const N = B.slice(), won = []; N[i] = [k, o]; for (let d = 0; d < 4; d++) { const j = next(i, d); if (j < 0 || !B[j] || B[j][1] === o) continue; const a = edge(k, d, T[i]), b = edge(B[j][0], (d + 2) % 4, T[j]); if (a > b || (a === b && beats(MOBS[k].el, MOBS[B[j][0]].el))) { N[j] = [B[j][0], o]; won.push(j); } } return [N, won];
}
export const tally = (B, hands) => [0, 1].map((o) => B.filter((q) => q && q[1] === o).length + hands[o].length);
// how a rival thinks: 0 plays whatever is on top, 3 looks at your best answer as well
export function think(M, o, wit, rnd = Math.random) {
  let best = null, top = -99; const open = M.B.map((q, i) => (q ? -1 : i)).filter((i) => i >= 0), you = M.H[1 - o]; for (const k of M.H[o]) for (const i of open) {
    const [N, won] = lay(M.B, M.T, i, k, o); let v = won.length * 1.1 + rnd() * (wit > 2 ? 0.15 : wit > 1 ? 0.8 : wit ? 1.7 : 5); if (wit > 0) for (let d = 0; d < 4; d++) { const j = next(i, d); if (j >= 0 && !N[j]) v -= (10 - edge(k, d, M.T[i])) * 0.05; } v -= starsOf(k) * 0.06;
    if (wit > 1 && you.length) { let bad = 0; for (const q of wit > 2 ? you : you.slice(0, 2)) for (const j of open) if (j !== i) bad = Math.max(bad, lay(N, M.T, j, q, 1 - o)[1].length); v -= bad * 0.8; } if (v > top) { top = v; best = [M.H[o].indexOf(k), i]; } } return best;
}

// ---- who plays. id of the person: [wit, level, cards, what they say when you sit down, when they lose, when they win]
export const RIVALS = {
  captain: [0, 5, ['glimmop', 'moonhare', 'buzzbit', 'honeymop', 'puffcap', 'dewtoad'], 'Sit. I must warn you, I taught myself.', 'I was going easy on you. I was going easy on you from the start.', 'And THAT is what we call tactics.'],
  smith: [0, 12, ['cogbeetle', 'timbermimic', 'mossgolem', 'puffcap', 'raider', 'buzzbit'], 'Quick one. While it cools.', 'Bah. Hands too big for the cards.', 'Ha! Hit it until it is yours.'],
  alchemist: [1, 16, ['venomcap', 'mirejelly', 'sporeling', 'fenwisp', 'puffcap', 'dewtoad'], 'Do not touch the green one. It is not a card.', 'Interesting. I shall write that down, and then I shall burn it.', 'It is only chemistry, dear.'],
  ranger: [1, 18, ['rustwolf', 'thornling', 'hollowhare', 'mossgolem', 'gloombat', 'timbermimic'], 'Deal. Quietly. There is an owl.', 'You walk softly. I did not hear that one.', 'You left tracks.'],
  angler: [1, 20, [], 'I had a card THIS big, once. It got away.', 'You have hooked me. Fair is fair.', 'And in she comes! Mind the table.'],
  scholar: [2, 24, ['fenwisp', 'gulper', 'mirestalker', 'sporeacolyte', 'gloombat', 'wisp'], 'There are nine squares. I have written eleven books about them.', 'That is not in the literature. Do it again. Slowly.', 'As I predicted. In chapter four.'],
  nomad: [1, 30, ['scorpion', 'vulturebot', 'sunmantis', 'saltgolem', 'dunechief', 'miragejelly'], 'We play for the shade. Loser stands in the sun.', 'The wind has changed. I will stand over there, then.', 'Drink some water. You look warm.'],
  cantor: [2, 30, [], 'One game, dear, before Evensong.', 'Oh, well PLAYED. I nearly said a word.', 'Amen.'],
  archkeeper: [2, 34, [], 'You have four minutes. I have timed this.', 'You were early. Nobody is ever early.', 'Time.'],
  toymaker: [1, 36, [], 'I painted this set myself! The little one is looking at you!', 'Hooray! You did it! Have a biscuit!', 'I won! Oh, do not be sad! Have a biscuit!'],
  harbormaster: [2, 40, [], 'House rules. No feet, no cats, no credit.', 'I shall log that as weather.', 'Next!'],
  fixer: [3, 46, [], 'I never cheat. I say that first, so that it is out of the way.', 'Okay. OKAY. What did you use? Mirrors?', 'Nothing up my sleeve. It fell out.'],
  gravekeeper: [2, 56, [], 'My friends downstairs like to watch. Do not mind the knocking.', 'They are clapping. Can you hear them? I would not listen for too long.', 'We have all the time in the world, down here.'],
  sleeper: [3, 66, [], 'I dreamt that you would sit there. I dreamt every card. Shall we see?', 'I did not dream that one. ...I did not dream that one! Thank you!', 'It went like that in the dream, too. You were taller.'],
};
// whoever has no cards of their own above plays with what lives round about
const LOCAL = { angler: 'coast', cantor: 'choir', archkeeper: 'reliquary', toymaker: 'yule', fixer: 'warrens', gravekeeper: 'gloam', sleeper: 'dream', harbormaster: '' };
export function useMaps(MAPS) { for (const k in LOCAL) { const M = MAPS[LOCAL[k]] || {}, l = LOCAL[k] ? [...Object.keys(M.mobs || {}), ...(M.boss ? [M.bossMob || M.boss[2]] : [])] : ['sandmaw', 'saltgolem', 'scorpion', 'dunechief', 'mirestalker', 'raider']; if (!RIVALS[k][2].length) RIVALS[k][2] = l.filter((q) => MOBS[q] && DECKABLE.includes(q)); } }
export function rivalDeck(id, rnd = Math.random) { const L = RIVALS[id][2].slice(), out = []; while (out.length < DECK && L.length) { const k = L.splice(Math.floor(rnd() * L.length), 1)[0]; if (starsOf(k) > 4 && out.some((q) => starsOf(q) > 4)) continue; out.push(k); } return out; }

// ---- at the table
const state = (p) => (p.c.x2.nines = p.c.x2.nines || { own: Object.fromEntries(STARTER.map((k) => [k, 1])), deck: STARTER.slice(0, DECK), won: {}, w: 0, l: 0 });
// cards won at the table, cards pressed into the album, and the ones in your bag: they all play
export const holds = (p, k) => { const X = state(p); return !!(X.own[k] || (p.c.x2.alb || {})[k] || p.count(`card_${k}`) > 0); };
const usable = (p) => { const X = state(p); return X.deck.every((k) => holds(p, k)) && legal(X.deck, capOf(X)) ? X.deck : STARTER.slice(0, DECK); };
export const tellNines = (p) => p.send({ t: 'nines', a: 'me', ...state(p), cap: capOf(state(p)) });
const TURN = 45, ELS = ['fire', 'frost', 'volt', 'terra', 'light', 'void'];
let ID = 1; export const liveNines = new Set();
export function openTable(w, p, foe, o = {}) { // foe: { p } another player, or { name, sprite, deck, wit }
  const rnd = o.rnd || Math.random, T = Array(9).fill(''); for (let n = Math.floor(rnd() * 3); n > 0; n--) T[Math.floor(rnd() * 9)] = ELS[Math.floor(rnd() * ELS.length)];
  const M = { id: ID++, w, T: o.tiles || T, B: Array(9).fill(null), P: [p, foe.p || null], foe, H: [(o.deck || usable(p)).slice(), foe.p ? usable(foe.p).slice() : foe.deck.slice()], turn: o.first ?? (rnd() < 0.5 ? 0 : 1), o, at: w.now, n: 0, first: 0, last: null, rnd }; for (const q of M.P) if (q) { if (q.nines) closeTable(q.nines, q); q.nines = M; w.halt(q); } M.first = M.turn; liveNines.add(M); turn(M, 2.2); show(M); return M;
}
const turn = (M, wait = 1.5) => { const q = M.P[M.turn]; M.until = M.w.now + (q ? TURN : wait + M.rnd() * 1.3); };
function show(M, ev) { for (const s of [0, 1]) { const p = M.P[s]; if (!p) continue; const you = M.P[1 - s]; p.send({ t: 'nines', a: 'table', id: M.id, s, T: M.T, B: M.B, my: M.H[s], n: M.H[1 - s].length, ...(M.o.open || M.foe.open ? { th: M.H[1 - s] } : {}), turn: M.turn === s ? 1 : 0, f: M.first === s ? 1 : 0, left: Math.round(M.until - M.w.now), ...(M.o.tale ? { tale: 1 } : {}), foe: you ? { n: you.c.name, l: you.c.line, tr: you.c.tier, x: you.c.sex } : { n: M.foe.name, s: M.foe.sprite, say: M.foe.say }, ev: ev || null, over: M.over ? M.over(s) : null }); } }
export function move(M, s, h, i) { // side s lays the card h of the hand on square i
  if (M.over || M.turn !== s || !(h >= 0 && h < M.H[s].length) || !(i >= 0 && i < 9) || M.B[i]) return false; const [k] = M.H[s].splice(h, 1), [N, won] = lay(M.B, M.T, i, k, s); M.B = N; M.n++; M.turn = 1 - s; if (won.length > 2 && M.P[s]) count(M.P[s], 'ninesBig');
  if (M.n >= 9) return finish(M, { i, won }), true; turn(M); show(M, { i, won }); return true;
}
function finish(M, ev) {
  const t = tally(M.B, M.H), res = t[0] === t[1] ? M.first : t[0] > t[1] ? 0 : 1; // level: whoever laid the first card has it, for having had the harder job
  M.res = res; M.score = t; const pay = [null, null];
  for (const s of [0, 1]) { const p = M.P[s]; if (!p) continue; const X = state(p); if (res === s) { X.w++; count(p, 'ninesWon'); if (M.P[1 - s]) count(p, 'ninesPvp'); } else X.l++; }
  const p = M.P[0], id = M.foe.id; if (p && id && !M.o.tale) { // against somebody in the world: a card off their table, and a little money
    const X = state(p), R = RIVALS[id]; if (res === 0) { const first = !X.won[id]; X.won[id] = (X.won[id] || 0) + 1; if (X.d !== DAY()) { X.d = DAY(); X.n = 0; } const paid = first || X.n < 12, cr = !paid ? 0 : Math.round((60 + R[1] * 24) * (first ? 4 : 1)); if (!first) X.n++; if (cr) { p.c.cr += cr; p.gain(cr * (first ? 3 : 1.6), cr); p.me(); } if (first) { p.give({ id: 'seal', n: 2 }); p.bag(); count(p, 'ninesFolk', Object.keys(X.won).length, true); } const pick = M.foe.deck.filter((k) => !X.own[k]); M.pick = paid ? pick : []; pay[0] = { cr, first: first ? 1 : 0, pick: M.pick, say: R[4] }; } else pay[0] = { say: R[5] };
  }
  M.over = (s) => ({ t: s ? [t[1], t[0]] : t, r: res === s ? 1 : -1, lv: t[0] === t[1] ? 1 : 0, ...(pay[s] || {}) }); M.until = M.w.now + 90; show(M, ev); for (const q of M.P) if (q) tellNines(q); if (M.o.done) M.o.done(res === 0 ? 1 : -1, M);
}
export function closeTable(M, who) { // somebody stands up. Before the end that is a loss
  if (!liveNines.has(M)) return; liveNines.delete(M); for (const q of M.P) if (q && q.nines === M) { q.nines = null; q.send({ t: 'nines', a: 'close', m: !M.over && q !== who && who ? `${who.c.name} has left the table.` : '' }); if (!M.over && who === q) state(q).l++; } if (!M.over && M.o.done) M.o.done(-1, M);
}
export function tickNines(w) { for (const M of [...liveNines]) { if (M.w !== w) continue; const p = M.P[0], q = M.P[1]; if (!p || p.gone || p.dead || (q && (q.gone || q.dead)) || !p.z || !!p.z.stage !== !!M.o.tale) { closeTable(M, q && (q.gone || q.dead) ? q : p); continue; } if (w.now < M.until || (p.z && p.z.hold)) continue; if (M.over) { closeTable(M); continue; } const s = M.turn, t = think(M, s, M.P[s] ? 1 : M.foe.wit, M.rnd); move(M, s, ...t); } }

export const NINE_OPS = {
  nines(p, m) {
    const M = p.nines, X = state(p), w = p.w; if (m.a === 'see') return tellNines(p);
    if (m.a === 'lay') { if (M) move(M, M.P.indexOf(p), Math.floor(+m.h), Math.floor(+m.i)); return; } if (m.a === 'up') { if (M) closeTable(M, p); return; }
    if (m.a === 'pick') { if (!M || !M.pick || !M.pick.includes(m.k) || p !== M.P[0]) return; M.pick = null; X.own[m.k] = 1; count(p, 'ninesCards', Object.keys(X.own).length, true); p.note(`${MOBS[m.k].name} is in your set now.`, 'good'); return tellNines(p); }
    if (m.a === 'deck') { const d = Array.isArray(m.d) ? m.d.map(String) : []; if (!legal(d, capOf(X)) || !d.every((k) => holds(p, k))) return p.note(`Five different cards, and no more than ${capOf(X)} stars.`, 'info'); X.deck = d; return tellNines(p); }
    if (p.lock || p.dead || p.z.stage || p.trade || p.shop) return; if (M && !M.over) return;
    if (m.a === 'sit') { if (!has(RIVALS, m.k)) return; if (!p.nearNpc((n) => n.id === m.k)) return p.note('Too far away.', 'warn'); const R = RIVALS[m.k], n = p.z.m.npcs.find((q) => q.id === m.k); count(p, 'ninesPlayed'); openTable(w, p, { id: m.k, name: n.name, sprite: n.sprite, deck: rivalDeck(m.k), wit: R[0], say: R[3] }); return; }
    if (m.a === 'ask') { const q = w.players.get(String(m.n || '').toLowerCase()); if (!q || q === p || q.z !== p.z || q.bot || Math.hypot(p.x - q.x, p.y - q.y) > 9 || (q.nines && !q.nines.over) || q.lock || q.dead || q.trade || q.shop) return p.note('They cannot play right now.', 'warn'); if (w.now - (p.nineAsk || -9) < 3) return; p.nineAsk = w.now; q.ninv = { from: p, t: w.now + 30 }; q.send({ t: 'ninv', n: p.c.name }); return p.note(`Asked ${q.c.name} for a game of Nines.`); }
    if (m.a === 'yes') { const v = p.ninv; p.ninv = null; if (!v || v.t < w.now || v.from.gone || v.from.z !== p.z || (v.from.nines && !v.from.nines.over) || v.from.lock || v.from.dead) return p.note('Too late.', 'info'); openTable(w, v.from, { p }); }
  },
};
