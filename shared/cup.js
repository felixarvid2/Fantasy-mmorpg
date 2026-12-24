// The Little Cup: a knockout for up to eight, held in Haven whenever somebody asks Sigrun nicely. Empty places are filled by whoever is standing about.
import { startDuel, duelOff } from './duel.js';
import { count, rank, sendExt } from './systems.js';
export const PLACES = 8, SIGN = 25, REST = 240, AT = [31.5, 42.5], MINLV = 5;
const dist = (a, x, y) => Math.hypot(a.x - x, a.y - y), nm = (e) => (e ? e.n : ''), one = (l) => l[Math.floor(Math.random() * l.length)];
const tell = (w, C, m) => { for (const p of w.players.values()) if ((p.z && p.z.map === 'haven' && !p.z.inst) || C.list.some((e) => e.p === p)) p.send(m); };
export const cupState = (w) => { const C = w.cup; return C ? { t: 'cup', s: C.s, l: C.list.map((e) => ({ n: e.n, l: e.l, lv: e.lv, b: e.bot })), r: C.rounds.map((q) => q.map((m) => ({ a: nm(m.a), b: nm(m.b), w: nm(m.w) }))), now: C.fight ? [nm(C.fight.a), nm(C.fight.b)] : null, sec: Math.max(0, Math.ceil(C.t - w.now)) } : { t: 'cup', s: '', sec: Math.max(0, Math.ceil((w.cupNext || 0) - w.now)) }; };
const sync = (w) => tell(w, w.cup, cupState(w));
const entry = (p) => ({ p, n: p.c.name, l: p.c.line, lv: p.c.level, bot: p.bot ? 1 : 0 });
const able = (p) => p && !p.gone && !p.dead && !p.duel && !p.lock && !p.trade && !p.glide && !p.gig && !(p.nines && !p.nines.over) && p.z && p.z.map === 'haven' && !p.z.inst;
function draw(w, C) { const L = C.rounds.length ? C.rounds.at(-1).map((m) => m.w) : C.list, M = []; for (let i = 0; i < L.length; i += 2) M.push({ a: L[i], b: L[i + 1] || null, w: null }); C.rounds.push(M); }
function close(w, C, champion) { for (const { p } of C.list) { p.cup = null; if (p.bot && !p.gone && !p.dead && p.homeMap && p.homeMap !== p.z.map) p.enter(p.homeMap, ...w.zones[p.homeMap].randomSpot(3)); } w.cup = null; w.cupNext = w.now + REST; for (const p of w.players.values()) p.send({ ...cupState(w), won: champion ? champion.n : '' }); }
function crown(w, C, e) {
  const p = e.p, second = C.rounds.at(-1)[0], s = second.a === e ? second.b : second.a; w.all({ t: 'sys', m: `${e.n} has won the Little Cup.`, c: 'pvp' });
  const pay = (q, seals, cr, k) => { if (!q || q.bot || q.p.gone) return; q.p.give({ id: 'seal', n: seals }); q.p.c.cr += cr; q.p.send({ t: 'got', it: 'seal', n: seals }); q.p.note(`${k} ${cr.toLocaleString('en-US')} credits.`, 'good'); q.p.bag(); q.p.me(); };
  pay(e, 6, 400 + p.c.level * 60, 'The Little Cup is yours, and so are'); pay(s, 2, 150 + (s ? s.p.c.level * 20 : 0), 'Second place comes with');
  if (!e.bot && !p.gone) { p.c.x2.cup = (p.c.x2.cup || 0) + 1; count(p, 'cups'); rank(w, 'cup', p, p.c.x2.cup); sendExt(p); }
  C.s = 'over'; C.t = w.now + 6; C.fight = null; C.champ = e; sync(w); if (!p.gone) p.z.near(p, { t: 'sc', a: 'fx', k: 'burst', x: p.x, y: p.y, c: 'gold', n: 50, z: 30 });
}
function decide(w, C, m, won) { if (m.w) return; m.w = won; C.fight = null; C.t = w.now + 4; for (const e of [m.a, m.b]) if (e && e.at && !e.p.gone && !e.p.dead) e.p.recv({ t: 'move', x: e.at[0], y: e.at[1] }); sync(w); }
export function tickCup(w, now) { // once a second
  const C = w.cup; if (!C || now < C.t) return;
  if (C.s === 'over') return close(w, C, C.champ);
  if (C.s === 'open') {
    C.list = C.list.filter((e) => able(e.p)); if (!C.list.length) return close(w, C); for (const p of [...w.players.values()].filter((q) => q.bot && !q.shop && !q.pedlar && !q.duel && !q.dead && !q.party).sort(() => Math.random() - 0.5)) { if (C.list.length >= PLACES) break; p.cup = C; C.list.push(entry(p)); }
    if (C.list.length < 2) { C.list[0].p.note('Nobody else came. That is one way of winning.', 'info'); return close(w, C); }
    C.list.sort(() => Math.random() - 0.5); C.s = 'on'; C.t = now + 3; C.list.forEach((e, i) => { const a = (i / C.list.length) * 6.28, q = e.p; if (!q.bot) return; w.halt(q); q.tgt = null; if (q.sit) q.setSit(false); e.at = w.zones.haven.freeSpot(AT[0] + Math.cos(a) * 7, AT[1] + Math.sin(a) * 7, 1); q.enter('haven', ...e.at); }); draw(w, C); return sync(w);
  }
  if (C.fight) { const D = C.fight.duel; if (D && D.over) decide(w, C, C.fight, C.fight.a); return; }
  const R = C.rounds.at(-1), m = R.find((q) => !q.w); if (!m) { if (R.length === 1) return crown(w, C, R[0].w); draw(w, C); C.t = now + 2; return sync(w); }
  const A = able(m.a.p), B = m.b && able(m.b.p); if (!m.b || !B) { if (m.b) tell(w, C, { t: 'note', m: `${m.b.n} is not here. ${m.a.n} goes on.`, c: 'info' }); return decide(w, C, m, m.a); } if (!A) { tell(w, C, { t: 'note', m: `${m.a.n} is not here. ${m.b.n} goes on.`, c: 'info' }); return decide(w, C, m, m.b); }
  for (const [e, dx] of [[m.a, -1.6], [m.b, 1.6]]) { w.halt(e.p); if (dist(e.p, AT[0] + dx, AT[1]) > 0.6) w.warpTo(e.p, ...e.p.z.freeSpot(AT[0] + dx, AT[1], 0.3)); }
  C.fight = m; C.t = now; m.duel = startDuel(w, m.a.p, m.b.p, (won, D) => { const share = (e) => (e.p.gone ? 0 : D.share.get(e.p) || 0); decide(w, C, m, won ? (won === m.a.p ? m.a : m.b) : share(m.a) >= share(m.b) ? m.a : m.b); }, 60); sync(w);
}
export const CUP_OPS = {
  cup(p, m) {
    const w = p.w, C = w.cup; if (m.a === 'see') return p.send(cupState(w)); if (m.a === 'out') { if (!C || p.cup !== C) return; if (C.s === 'open') { C.list = C.list.filter((e) => e.p !== p); p.cup = null; if (!C.list.length) return close(w, C); return sync(w); } if (p.duel) duelOff(p, 'yield'); return; }
    if (m.a !== 'join') return; if (p.c.level < MINLV) return p.note(`From level ${MINLV}.`, 'warn'); if (!p.nearNpc((q) => q.id === 'warmaster')) return; if (!able(p)) return p.note('Not just now.', 'warn');
    if (C) { if (C.s !== 'open') return p.note('It has begun. Watch this one, and join the next.', 'info'); if (p.cup === C || C.list.length >= PLACES) return p.send(cupState(w)); p.cup = C; C.list.push(entry(p)); return sync(w); }
    if (w.now < (w.cupNext || 0)) return p.note('They are still sweeping up. Come back in a few minutes.', 'info'); w.cup = { s: 'open', t: w.now + SIGN, list: [entry(p)], rounds: [], fight: null, champ: null }; p.cup = w.cup; w.all({ t: 'sys', m: `${p.c.name} has called for the Little Cup. Sign up with Warmaster Sigrun in Haven.` }); sync(w);
  },
};
export const cupIdle = (p) => { if (p.cup && !p.duel && Math.random() < 0.05) p.recv({ t: 'emote', e: one([0, 1, 2, 5, 7]) }); return !!p.cup; }; // a computer-run hero who waits for a turn
