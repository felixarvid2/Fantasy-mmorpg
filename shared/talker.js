// A weapon that talks. One for every line, all of them out of lost property. They have opinions, and wishes, and four things to teach whoever listens.
// A wish: [title, what to do, kind, ...]. hold: a mood (MOODS), so many seconds. count: a counter, so many more. maps: other areas, so many. delve: dungeons.
// face: an emote, so often, a mood; every time somewhere else. give: an item, so many, handed over. have: that many pets.
import { ONE } from './talk/one.js';
import { TWO } from './talk/two.js';
import { MOODS } from './hatter.js';
import { ITEMS } from './items.js';
import { sky, weatherAt } from './sky.js';

export const TALKERS = { ...ONE, ...TWO };
export const TALK_AT = [15, 26, 38, 50], TALK_END = 56, HUSH = ['It says what it thinks', 'Only when it matters', 'Not a word'];
const out = (p) => !p.z.inst && p.z.def && ['town', 'field', 'keep'].includes(p.z.def.kind), wx = (p, w) => (p.z.inst ? null : weatherAt(p.z.map, w.now)), is = (W, k) => !!W && W.p > 0.3 && W.k === k;
export const WANTS = {
  ...MOODS, attention: (p, w) => out(p) && !p.sit && !p.path && w.now - (p.hatStill || w.now) >= 1, rain: (p, w) => is(wx(p, w), 'rain'),
  pinklight: (p, w) => { const t = sky(w.now).t; return out(p) && ((t > 0.2 && t < 0.33) || (t > 0.68 && t < 0.82)); },
};
let count = () => {}; export const useTalkCount = (f) => { count = f; };
export const itemOf = (l) => `tk_${l}`, taleOf = (l) => `tk_${l}`;
export const need = (b) => ({ maps: b[3], delve: b[3] }[b[2]] ?? b[4]);
const LIST = { maps: 1, delve: 1, face: 1 }, whole = (v) => (Number.isFinite(v) ? Math.max(0, Math.floor(v)) : 0);
export const holds = (c) => { const T = c.x2 && c.x2.tk, w = c.equip && c.equip.weapon; return !!T && !!w && w.id === itemOf(T.l); }; // in the hand
const ended = (c) => { const T = c.x2.tk; return !!(T && c.x2.tale && c.x2.tale[taleOf(T.l)]); };
// what it has taught you so far, for procs.js
export function talkBoons(c) { if (!holds(c)) return []; const T = c.x2.tk, W = TALKERS[T.l], L = []; for (let i = 0; i < T.pick.length; i++) { const o = W.steps[i][2 + T.pick[i]]; L.push([`tk.${i}`, o[2], o[0]]); } if (ended(c)) L.push(['tk.end', W.sign[2], W.sign[0]]); return L; }

function begin(p) { const T = p.c.x2.tk, B = TALKERS[T.l].steps[T.pick.length]; T.p = B ? B.slice(0, 2).map((b) => (LIST[b[2]] ? [] : b[2] === 'count' ? p.c.x2.cnt[b[3]] || 0 : 0)) : [0, 0]; p.dirty = true; }
export function had(p, i) { const T = p.c.x2.tk, B = TALKERS[T.l].steps[T.pick.length]; if (!B) return 0; const b = B[i], n = need(b), v = T.p[i]; return b[2] === 'count' ? Math.max(0, Math.min(n, (p.c.x2.cnt[b[3]] || 0) - v)) : b[2] === 'have' ? Math.min(n, (p.c.x2.pets || []).length) : Math.min(n, Array.isArray(v) ? v.length : Math.floor(v)); }
export const learned = (p) => { const T = p.c.x2.tk, B = T && TALKERS[T.l].steps[T.pick.length]; return !!B && p.c.level >= TALK_AT[T.pick.length] && [0, 1].every((i) => had(p, i) >= need(B[i])); };
export function tellTalk(p, o) { const T = p.c.x2.tk; if (T) p.send({ t: 'tk', l: T.l, pick: T.pick, q: T.q, p: T.pick.length < 4 ? [had(p, 0), had(p, 1)] : [], end: ended(p.c) ? 1 : 0, ...o }); }
export function cleanTalk(c) {
  const x = c.x2, T = x.tk; if (!T) return; if (typeof T !== 'object' || Array.isArray(T) || !Object.hasOwn(TALKERS, T.l)) { delete x.tk; return; } T.pick = (Array.isArray(T.pick) ? T.pick : []).slice(0, 4).map((v) => (v === 1 ? 1 : 0)); T.q = [0, 1, 2].includes(T.q) ? T.q : 0;
  const B = TALKERS[T.l].steps[T.pick.length]; T.p = B ? B.slice(0, 2).map((b, i) => { const v = Array.isArray(T.p) ? T.p[i] : 0; return LIST[b[2]] ? (Array.isArray(v) ? v.filter((q) => typeof q === 'string').slice(0, 12) : []) : b[2] === 'count' && !Number.isFinite(v) ? (x.cnt && x.cnt[b[3]]) || 0 : whole(v); }) : [0, 0];
}
const mine = (c) => [...c.inv, ...Object.values(c.equip)].find((it) => it && ITEMS[it.id] && ITEMS[it.id].tk);
function take(p) { // out of the box, or out of the next one
  const c = p.c, x = c.x2, l = c.line, was = x.tk; if (!was) { const it = p.w.roll(itemOf(l), 0); if (!p.give(it)) { if (!p.tkFull) p.note('Your bag is full, and something in lost property is calling for you.', 'warn'); p.tkFull = 1; return; } x.tk = { l, pick: [], p: [0, 0], q: 0 }; begin(p); p.bag(); p.send({ t: 'got', it: it.id, n: 1 }); return tellTalk(p, { got: 1 }); }
  const it = mine(c); if (it) { it.id = itemOf(l); } const a = TALKERS[was.l].name; was.l = l; begin(p); p.recompute(true); p.bag(); p.note(`${a} has gone back to lost property, and has sent ${TALKERS[l].full} instead. They have been talking about you.`, 'good'); tellTalk(p, { got: 1 }); // another calling, another weapon. What you have learned, you have learned
}

// ---- what it says
const LOUD = { low: 1, down: 1, level: 1, wish: 1, ready: 1, boss: 1, in: 1, out: 1, back: 1 }, FACE = { boss: 'glad', crit: 'glad', level: 'glad', wish: 'glad', back: 'glad', fish: 'glad', uq: 'sad', out: 'sad', low: 'shock', down: 'shock', refine: 'shock', ready: 'glad', rich: 'glad', poor: 'sad' };
export function talk(p, k, chance = 1, gap = 14) {
  const c = p.c, T = c && c.x2 && c.x2.tk; if (!T || p.gone || (!holds(c) && k !== 'out') || p.lock || (p.z && p.z.stage)) return false; if (T.q === 2 || (T.q === 1 && !LOUD[k])) return false; const now = p.w.now; if (now < (p.tkAt || 0) + (k === 'low' || k === 'down' ? 3 : gap) || Math.random() > chance) return false;
  const L = TALKERS[T.l].says[k]; if (!L) return false; const last = (p.tkLast ||= {}); let i = Math.floor(Math.random() * L.length); if (L.length > 1 && i === last[k]) i = (i + 1) % L.length; last[k] = i; p.tkAt = now; p.send({ t: 'tks', k, m: L[i], ...(FACE[k] ? { f: FACE[k] } : {}) }); return true;
}
export function talkKill(p, m) { if (!p.c.x2.tk) return; if (m.boss) talk(p, 'boss', 1, 5); else talk(p, 'kill', m.elite ? 0.5 : 0.07, 45); }
const COLD = { frost: 1, yule: 1 }, HOT = { dunes: 1, foundry: 1, copper: 1 };
function place(p) { const z = p.z; if (z.sail) return 'ship'; if (z.inst) return ''; const k = z.def.kind; return k === 'town' ? 'town' : k === 'dungeon' ? 'dark' : COLD[z.map] ? 'cold' : HOT[z.map] ? 'hot' : k === 'isles' ? 'sky' : ''; }
export function tickTalk(w) { // once a second
  const now = w.now; for (const p of w.players.values()) {
    if (p.bot || !p.z || !p.c.x2) continue; const x = p.c.x2, T = x.tk; if (!T || T.l !== p.c.line) { if ((T || (x.tale && x.tale.tk_open)) && !p.z.inst && !p.lock && !p.dead) take(p); continue; }
    const on = holds(p.c); if (p.tkOn !== on) { if (p.tkOn !== undefined || on) { if (on) { talk(p, now - (p.tkOff ?? now) > 420 ? 'back' : 'in', 1, 0); } else { p.tkOff = now; talk(p, 'out', 1, 0); } } p.tkOn = on; }
    if (p.dead || p.lock || p.z.stage) continue; if (ended(p.c) && !x.cnt.talkEnd) count(p, 'talkEnd', 1, true); const B = TALKERS[T.l].steps[T.pick.length]; let told = false;
    if (B && on) for (let i = 0; i < 2; i++) {
      const b = B[i], full = need(b); if (had(p, i) < full) {
        if (b[2] === 'hold') { if (WANTS[b[3]](p, w)) { T.p[i]++; p.dirty = true; } }
        else if (b[2] === 'maps' || b[2] === 'delve') { const m = p.z.map; if (!p.z.inst && (b[2] === 'maps' ? p.z.def.kind !== 'town' : p.z.def.kind === 'dungeon') && !T.p[i].includes(m)) { T.p[i].push(m); p.dirty = true; } }
        else if (b[2] === 'face' && p.lastEm && p.lastEm[0] === b[3] && now - p.lastEm[1] < 1.6 && p.lastEm[1] !== p.tkEm) { p.tkEm = p.lastEm[1]; const s = `${p.z.map}${Math.round(p.x / 9)},${Math.round(p.y / 9)}`; if (!T.p[i].includes(s)) { T.p[i].push(s); p.dirty = true; } else p.note('Somewhere else this time.', 'info'); }
      }
    }
    if (B) { const V = (p.tkV ||= {}); for (let i = 0; i < 2; i++) { const b = B[i], v = had(p, i), key = `${T.l}${T.pick.length}${i}`, old = V[key]; V[key] = v; if (old === undefined || v === old) continue; told = true; if (v >= need(b) && old < need(b)) { p.note(`${TALKERS[T.l].name}: "${b[0]}". Done.`, 'good'); talk(p, 'wish', 1, 0); } } const r = learned(p); if (r && !p.tkReady) { told = true; p.tkLater = now + 6; } p.tkReady = r; if (p.tkLater && now > p.tkLater) { p.tkLater = 0; talk(p, 'ready', 1, 0); } }
    if (told) tellTalk(p); if (!on) continue;
    const at = place(p), W = wx(p, w), wet = is(W, 'rain') || is(W, 'blizzard'), dark = sky(now).night > 0.6 && out(p), low = p.hp < p.hpMax * 0.28; // and what it has to say about it all
    if (p.tkMap !== p.z.map) { p.tkMap = p.z.map; p.tkNew = now + 7; } if (low && !p.tkLow) talk(p, 'low', 0.7); else if (p.tkNew && now > p.tkNew) { p.tkNew = 0; if (at) talk(p, at, 0.75, 25); } else if (wet && !p.tkWet) talk(p, 'rain', 0.6, 40); else if (dark && !p.tkDark) talk(p, 'night', 0.6, 40); else if (p.sit && !p.tkSat) talk(p, 'sit', 0.6, 40); else if (now > (p.tkIdle || 0)) { if (p.tkIdle) { const cr = p.c.cr, l = p.c.level; if (!p.tgt) talk(p, cr > l * l * 900 && Math.random() < 0.15 ? 'rich' : cr < l * 12 && Math.random() < 0.3 ? 'poor' : 'idle', 1, 60); } p.tkIdle = now + 130 + Math.random() * 150; }
    p.tkLow = low; p.tkWet = wet; p.tkDark = dark; p.tkSat = !!p.sit;
  }
}
export const TALK_OPS = {
  tk(p, m) {
    const x = p.c.x2, T = x.tk; if (!T || T.l !== p.c.line) return; const n = T.pick.length, B = TALKERS[T.l].steps[n];
    if (m.a === 'state') return tellTalk(p);
    if (m.a === 'hush') { if (![0, 1, 2].includes(m.q)) return; T.q = m.q; p.dirty = true; return tellTalk(p); }
    if (m.a === 'say') { p.tkAt = 0; return talk(p, 'idle', 1, 0); }
    if (m.a === 'give') { if (![0, 1].includes(m.i) || !B || B[m.i][2] !== 'give') return; if (!holds(p.c)) return p.note('It cannot see it from in there. Take it in your hand.', 'warn'); const b = B[m.i], k = Math.min(p.count(b[3]), b[4] - T.p[m.i]); if (k < 1) return p.note(`You have not got a ${ITEMS[b[3]].name}.`, 'warn'); p.take(b[3], k); T.p[m.i] += k; p.dirty = true; return p.bag(); }
    if (m.a === 'pick') { if (![0, 1].includes(m.i) || !learned(p)) return; if (!holds(p.c)) return p.note('It wants to be in your hand for that.', 'warn'); T.pick.push(m.i); p.tkV = {}; p.tkReady = false; begin(p); count(p, 'talk', T.pick.length, true); p.recompute(true); p.bag(); p.z.near(p, { t: 'fx', k: 'refine_ok', i: p.id, b: 0, x: p.x, y: p.y }); return tellTalk(p, { new: n }); }
    if (m.a === 'other') { if (![0, 1, 2, 3].includes(m.s) || m.s >= n || !p.nearNpc((q) => q.id === 'lostprop', 9)) return; const cost = 400 + p.c.level * p.c.level * 3; if (p.c.cr < cost) return p.note('You cannot afford that.', 'warn'); p.c.cr -= cost; T.pick[m.s] ^= 1; p.recompute(true); p.bag(); return tellTalk(p); } // it can learn the other one instead, at the counter
    if (m.a === 'again') { if (mine(p.c) || !p.nearNpc((q) => q.id === 'lostprop', 9)) return; if (!p.give(p.w.roll(itemOf(T.l), 0))) return p.note('Your bag is full.', 'warn'); p.bag(); p.send({ t: 'got', it: itemOf(T.l), n: 1 }); }
  },
};
