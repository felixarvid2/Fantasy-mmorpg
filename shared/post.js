// The Post. People from the tales write once they have had time to think; heroes write to each other, awake or asleep, and can put something in the envelope.
import { ITEMS } from './items.js';
import { LETTERS } from './letters.js';
import { count, sendExt } from './systems.js';
const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k), int = (v, a, b) => Math.max(a, Math.min(b, Math.floor(Number(v)) || a));
export const POSTAGE = 40, LONGEST = 500, BOX = 40, PER = 6, KEEP = 45 * 864e5;
const mine = (p) => p.c.x2.post || (p.c.x2.post = { got: [], box: [] }), sack = (w) => w.meta.post || (w.meta.post = {}), key = (n) => n.toLowerCase(), own = (w, n) => (has(sack(w), key(n)) ? sack(w)[key(n)] : []);
const loaded = (l) => !l.tk && !!(l.cr || l.it || l.k);
export function tellPost(p, extra = {}) {
  const A = mine(p).box.map((l) => ({ i: l.i, k: l.k, at: l.at, rd: l.rd, tk: l.tk })), B = own(p.w, p.c.name).map((l) => ({ i: l.i, f: l.f, m: l.m, at: l.at, rd: l.rd, tk: l.tk, cr: l.cr, it: l.it }));
  p.send({ t: 'post', l: [...A, ...B].sort((a, b) => b.at - a.at), ...extra });
}
// which of the people one has met still have something to say
export const owed = (p) => { const T = p.c.x2.tale || {}, got = mine(p).got; return Object.keys(LETTERS).filter((k) => !got.includes(k) && has(T, LETTERS[k][0]) && (LETTERS[k][1] === '*' || LETTERS[k][1].some((e) => T[LETTERS[k][0]][e]))); };
export function postJoin(p) { p.postAt = p.w.now + 100; tellPost(p); }
export function tickPost(w, now) { // once a second
  for (const p of w.players.values()) {
    if (!p.postAt || now < p.postAt || p.dead || p.lock || (p.z && p.z.stage)) continue; p.postAt = now + 420 + Math.random() * 240; const L = owed(p); if (!L.length) continue; const M = mine(p), k = L[Math.floor(Math.random() * L.length)];
    M.got.push(k); M.box.push({ i: `n${k}`, k, at: Date.now() }); while (M.box.length > BOX) { const i = M.box.findIndex((l) => l.rd && l.tk); if (i < 0) break; M.box.splice(i, 1); } p.dirty = true; tellPost(p, { new: LETTERS[k][2] });
  }
}
export function dropPost(w, name) { if (has(sack(w), key(name))) { delete sack(w)[key(name)]; w.metaDirty = true; } } // somebody has moved away for good
const clean = (m) => String(m ?? '').replace(/[\u0000-\u0009\u000b-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g, '').replace(/\n{3,}/g, '\n\n').trim().slice(0, LONGEST);
const find = (p, i) => { const M = mine(p), a = M.box.find((l) => l.i === i); if (a) return [a, M.box]; const B = own(p.w, p.c.name), b = B.find((l) => l.i === i); return b ? [b, B] : []; };
export const POST_OPS = {
  post(p, m, now) {
    const w = p.w; if (m.a === 'see') return tellPost(p); const [l, box] = typeof m.i === 'string' ? find(p, m.i) : [], theirs = l && !l.k;
    if (m.a === 'read' && l) { if (!l.rd) { l.rd = 1; if (theirs) w.metaDirty = true; else { count(p, 'letters'); sendExt(p); } tellPost(p); } return; }
    if (m.a === 'take' && l) {
      if (!loaded(l)) return; const g = l.k ? LETTERS[l.k][5] : null, it = g ? (g[0] === 'coin' ? null : { id: g[0], n: g[1] }) : l.it, cr = g ? g[2] || 0 : l.cr || 0; if (it && !p.give({ ...it })) return p.note('Your bag is full.', 'warn');
      l.tk = 1; if (theirs) { delete l.it; delete l.cr; w.metaDirty = true; } p.c.cr += cr; p.bag(); p.me(); if (it) p.send({ t: 'got', it: it.id, n: it.n || 1 }); if (cr) p.note(`${cr.toLocaleString('en-US')} credits were in the envelope.`, 'good'); w.commit(p); return tellPost(p);
    }
    if (m.a === 'burn' && l) { if (loaded(l)) return p.note('There is still something in the envelope.', 'info'); box.splice(box.indexOf(l), 1); if (theirs) w.metaDirty = true; return tellPost(p); }
    if (m.a !== 'send') return; const no = (s) => { p.note(s, 'warn'); p.send({ t: 'post', no: 1 }); };
    if (p.trade || p.shop || p.dead || (p.z && p.z.stage)) return no('Not just now.'); if (now < (p.wrote || 0)) return no('The ink is still wet. A moment.'); const to = String(m.to ?? '').trim().slice(0, 20), text = clean(m.m); if (!to || !text) return no('A letter needs a name, and some words.');
    if (key(to) === key(p.c.name)) return no('You know all of that already.'); const on = w.players.get(key(to)), name = on ? on.c.name : w.known ? w.known(to) : ''; if (!name) return no(`Nobody called ${to} lives here.`);
    const cr = int(m.cr || 0, 0, 1e9); if (p.c.cr < cr + POSTAGE) return no('Not enough credits.'); const B = own(w, name); if (B.length >= BOX) return no(`${name}'s letterbox is full.`); if (B.filter((q) => q.f === p.c.name && !q.rd).length >= PER) return no(`${name} has not read your last ones yet.`);
    let it = null; if (m.u) { const g = p.gear(String(m.u)); if (!g) return no('You do not have that any more.'); if (ITEMS[g.id].bound) return no('This one stays with you.'); p.c.inv.splice(p.c.inv.indexOf(g), 1); it = g; } else if (m.it != null) { if (!has(ITEMS, m.it) || ITEMS[m.it].bound) return no('That cannot be sent.'); const n = int(m.n, 1, 9999); if (!p.take(m.it, n)) return no('You do not have that many.'); it = { id: m.it, n }; }
    p.c.cr -= cr + POSTAGE; p.wrote = now + 8; const S = sack(w); if (!has(S, key(name))) S[key(name)] = []; S[key(name)].push({ i: `p${w.nextId()}${Math.random().toString(36).slice(2, 7)}`, f: p.c.name, m: text, at: Date.now(), ...(cr ? { cr } : {}), ...(it ? { it } : {}), ...(cr || it ? {} : { tk: 1 }) }); w.metaDirty = true;
    count(p, 'wrote'); p.bag(); p.me(); sendExt(p); w.commit(p); p.send({ t: 'post', sent: name }); if (on) tellPost(on, { new: p.c.name });
  },
};
export function sweepPost(w) { const S = sack(w), t = Date.now(); for (const k of Object.keys(S)) { S[k] = S[k].filter((l) => t - l.at < KEEP || loaded(l)); if (!S[k].length) delete S[k]; } } // old ones go to the stove, full ones never do
