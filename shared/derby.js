// Monster racing. Six runners, one lap of honour, and a lady with a cash box. The whole field sees the same race, because the server runs it.
import { Happening } from './happen.js';
import { TRACK } from './downs.js';
import { MOBS } from './monsters.js';
import { PETS } from './items.js';
import { count } from './systems.js';

const R = (a, b) => a + Math.random() * (b - a), pick = (l) => l[Math.floor(Math.random() * l.length)], mix = (a) => a.map((v) => [Math.random(), v]).sort((x, y) => x[0] - y[0]).map((v) => v[1]), int = (v, a, b) => Math.max(a, Math.min(b, Math.floor(+v) || 0)), clean = (s) => String(s).replace(/\s+/g, ' ');
export const STYLE = { front: ['Front runner', 'Goes off like a cork, and then thinks about it.'], late: ['Closer', 'Saves it all for the end. Sometimes too much of it.'], steady: ['Steady', 'Has never surprised anybody.'], wild: ['Wild', 'Could win. Could eat the rail.'] };
const POOL = ['glimmop', 'moonhare', 'buzzbit', 'rustwolf', 'cogbeetle', 'sporeling', 'scorpion', 'glacierhare', 'shellmop', 'pebblecrab', 'brassraptor', 'lullsheep', 'hollowhare', 'comethare', 'cat', 'goose', 'hen', 'cow', 'bogtoad', 'dewtoad', 'cinderhound', 'magmop', 'tomeling', 'glitchcat', 'brineprancer', 'plushling', 'pumpling', 'thornling', 'canopyraptor', 'dartfrog'].filter((k) => MOBS[k]);
const NAMES = ['Soup of the Day', 'Definitely a Horse', 'Third Time Lucky', 'Gerald', 'Biscuit Weather', 'Nobody\'s Fault', 'Wind Advisory', 'A Small Misunderstanding', 'The Late Arrival', 'Thunder Dumpling', 'Left Sock', 'Apology Accepted', 'Unpaid Invoice', 'Grandma Says Go', 'Slightly Haunted', 'Contains Nuts', 'Plan B', 'Behind You', 'My Other Monster', 'Terms Apply', 'Almost Certainly', 'Mind the Gap', 'Two Left Feet', 'Previously Owned', 'Not My Department', 'Last Tuesday', 'Extra Gravy', 'Sir Trots a Lot', 'Bad Influence', 'Moderate Success'];
export const LEN = TRACK.x1 - TRACK.x0, STEP = 0.5, STAKES = [50, 250, 1000];
// A pet knows the voice of its owner, and runs a little better for it. The odds count on that from the beginning, so that shouting is never a way to get rich
export const VOICE = 0.002;
export const topStake = (lv) => 100 + lv * 40;

// one runner for half a second. The same rules make the odds and the race
export function stride(r, s, rnd = Math.random) {
  const q = s.at / LEN; if (s.stop > 0) { s.stop -= STEP; return 0; } if (s.go > 0) s.go -= STEP; s.wob = s.wob * 0.6 + (rnd() - 0.5) * (r.st === 'wild' ? 0.62 : 0.3) * (1.3 - r.nerve * 0.6);
  let v = 1.79 + r.pace * 0.11; v *= r.st === 'front' ? 1.15 - 0.3 * q : r.st === 'late' ? 0.89 + 0.3 * q ** 1.6 : 1; v += s.wob; if (s.go > 0) v *= 1.38; v *= 1 + Math.min(VOICE, s.cheer || 0); s.cheer = Math.max(0, (s.cheer || 0) - 0.006); s.ev = '';
  if (q > 0.08 && q < 0.93) { const u = rnd(), bad = 0.007 + 0.016 * (1 - r.nerve) + (r.st === 'wild' ? 0.006 : 0); if (u < bad) { s.stop = 0.5 + Math.floor(rnd() * 3) * 0.5; s.ev = 'stop'; } else if (u > 0.985 - (r.st === 'wild' ? 0.012 : 0)) { s.go = 1.5; s.ev = 'go'; } } return Math.max(0.5, v);
}
const fresh = () => ({ at: 0, wob: 0, stop: 0, go: 0, cheer: 0, ev: '' });
export function runOut(C, rnd = Math.random) { const S = C.map(fresh); for (let n = 0; n < 200; n++) { let win = -1, far = 0; S.forEach((s, i) => { if (C[i].own) s.cheer = VOICE; s.at += stride(C[i], s, rnd) * STEP; if (s.at >= LEN && s.at > far) { far = s.at; win = i; } }); if (win >= 0) return win; } return 0; }
export function priceUp(C, n = 240, rnd = Math.random) { const w = C.map(() => 0.6); for (let i = 0; i < n; i++) w[runOut(C, rnd)]++; const t = n + 0.6 * C.length; for (const [i, r] of C.entries()) { const o = 0.88 / (w[i] / t); r.odds = Math.max(1.2, Math.min(40, o < 4 ? Math.round(o * 10) / 10 : o < 10 ? Math.round(o * 2) / 2 : Math.round(o))); } return C; }

const newcomer = (w) => { const D = w.derby, used = new Set(D.stable.map((r) => r.n)), n = pick(NAMES.filter((q) => !used.has(q))) || 'Gerald the Second'; return { m: pick(POOL.filter((m) => D.stable.filter((r) => r.m === m).length < 2)), n, st: pick(Object.keys(STYLE)), pace: R(0.1, 1), nerve: R(0.1, 1), form: [], won: 0, ran: 0 }; };
export function setupDerby(w) { const D = (w.derby = { stable: [], ph: 'idle', card: [], bets: new Map(), pets: new Map(), n: 0 }); while (D.stable.length < 16) D.stable.push(newcomer(w)); }
const host = (w, z) => Object.assign(Object.create(Happening.prototype), { w, z, id: 'derby', x: 33, y: 16, mem: {}, easy: 0, fails: 0, loops: new Set(), actors: new Set(), rings: new Map(), beams: new Map(), eyes: new Set(), bits: new Set(), foes: [], score: new Map(), t0: w.now, tag: 0, cp: 0, empty: 0, slow: 0, name: 'The Derby', send(m) { for (const p of z.players) p.send(m); }, crowd: () => [...z.players], H: {} });
const race = (p) => (p.c.x2.derby = p.c.x2.derby || { bets: 0, wins: 0, best: 0, pet: 0, net: 0 });

const card = (D, p, now) => { const b = p && D.bets.get(p.c.name); return { t: 'derby', ph: D.ph, n: D.n, ms: Math.max(0, Math.round((D.until - now) * 1000)), card: D.card.map((r) => ({ m: r.m, n: r.n, st: r.st, o: r.odds, f: r.form.slice(-4), w: r.won, r: r.ran, ...(r.own ? { own: r.own } : {}) })), bet: b || null, top: p ? topStake(p.c.level) : 0, me: p ? race(p) : null, ent: p && D.pets.has(p.c.name) ? 1 : 0, ...(D.res ? { res: D.res } : {}) }; };
const tell = (w, p) => p.send(card(w.derby, p, w.now)), all = (w) => { for (const p of w.zones.derby.players) tell(w, p); };
const call = (D, m, s) => D.S.radio(D.voice || (D.voice = { name: 'Old Halloo', sprite: 'fk_elder' }), clean(m), s || 2.2 + m.length * 0.04);
const lane = (i) => TRACK.y0 + i;

function openCard(w, now) {
  const D = w.derby, z = w.zones.derby; for (const a of D.run || []) D.S.drop(a.a); D.S = host(w, z); D.res = null; D.bets.clear(); D.n++; D.ph = 'card'; D.until = now + 46; for (const r of [...D.stable]) if (r.ran > 14 && Math.random() < 0.25) { D.stable.splice(D.stable.indexOf(r), 1); D.stable.push(newcomer(w)); }
  const own = []; for (const [name, e] of D.pets) { const p = w.players.get(name.toLowerCase()); if (p && p.z === z && own.length < 3) own.push(e); } D.pets.clear(); for (const e of own) D.pets.set(e.own, e); D.card = mix([...own, ...mix(D.stable).slice(0, TRACK.lanes - own.length)]); priceUp(D.card); D.up = 0; D.told = 0;
  D.run = D.card.map((r, i) => ({ r, i, s: fresh(), a: D.S.beast(r.m, TRACK.x0 - 0.9, lane(i), { name: r.n, d: 1, ghost: 1, mute: true, speed: 2, scale: MOBS[r.m].size === 'L' ? 0.72 : MOBS[r.m].size === 'S' ? 1.1 : 0.9 }) })); for (const q of D.run) q.a.seen = 1; // the whole field is visible from everywhere
  const fav = D.card.reduce((a, b) => (b.odds < a.odds ? b : a)), out = D.card.reduce((a, b) => (b.odds > a.odds ? b : a)); D.fav = fav;
  call(D, `Race number ${D.n}! ${fav.n} is the favourite at ${fav.odds}. ${out.n} is ${out.odds} to one, and has not been told. Place your bets!`); all(w);
}
const SEE = ['a butterfly!', 'ooh, a flower', '...what was I doing?', 'is that my mother?', 'a CLOUD', 'hello, you there', 'snack?', 'mud!'], GO = ['ZOOM!', 'NOW!', 'wheee!', 'biscuits!!'];
function off(w, now) { const D = w.derby; D.ph = 'race'; D.next = now; D.until = now + 40; D.lead = -1; D.S.sfx('bell'); D.S.sfx('horn'); for (const p of D.S.z.players) p.path && 0; D.hare = D.S.npc('robot', '', TRACK.x0 + 1, lane(2.5), { mute: true, scale: 0.01, ghost: 'fly', speed: 2 }); D.hare.seen = 1; if (D.eye !== false) D.S.send({ t: 'sc', a: 'cam', i: D.hare.id, x: D.hare.x, y: D.hare.y, ms: 900 }); call(D, pick(['And they are OFF!', 'The gates are open, and so are their mouths! They are OFF!', 'They are OFF! Most of them are off in the same direction!'])); all(w); }
function stepRace(w, now) {
  const D = w.derby, S = D.S; D.next = now + STEP; const L = D.run; for (const q of L) {
    if (q.done) continue; const v = stride(q.r, q.s); q.s.at += v * STEP; const x = TRACK.x0 + q.s.at; if (v) q.a.walk(x + v * 0.35, lane(q.i), v); else S.w.halt(q.a);
    if (q.s.ev === 'stop') { q.a.say(pick(SEE), 1.6); D.word = [q, 'stop']; } else if (q.s.ev === 'go') { q.a.say(pick(GO), 1.2); S.fx('dust', q.a.x, q.a.y); D.word = [q, 'go']; }
    if (q.s.at >= LEN && !q.done) { q.done = 1; q.t = now - (q.s.at - LEN) / Math.max(0.5, v); }
  }
  const O = [...L].sort((a, b) => (a.t || 1e12) - (b.t || 1e12) || b.s.at - a.s.at), a = O[0], b = O[1], lead = a.i, q = a.s.at / LEN; S.send({ t: 'drun', o: O.map((e) => e.i), q: O.map((e) => Math.round(Math.min(1, e.s.at / LEN) * 100)) }); const mid = (a.a.x + b.a.x + O[2].a.x) / 3; D.hare.walk(Math.min(TRACK.x1 - 1, mid + 1), lane(2.5), 2.6);
  if (now > (D.quiet || 0)) { let m = ''; if (D.lead >= 0 && lead !== D.lead) m = pick([`${a.r.n} takes it from ${L[D.lead].r.n}!`, `And there goes ${a.r.n}, right past ${L[D.lead].r.n}!`, `${a.r.n}! Where did THAT come from?`]); else if (D.word) { const [e, k] = D.word; m = k === 'stop' ? pick([`${e.r.n} has stopped. ${e.r.n} is looking at something.`, `Oh dear. ${e.r.n} has seen a butterfly.`, `${e.r.n} would like to know what all the running is for.`]) : pick([`${e.r.n} has found another gear!`, `Look at ${e.r.n} GO!`, `Somebody has shown ${e.r.n} a biscuit!`]); } else if (q > 0.8 && !D.told) { D.told = 1; m = a.s.at - b.s.at < 0.8 ? `It is ${a.r.n} and ${b.r.n}! Nothing in it! I cannot LOOK!` : `They are coming up to the post, and it is all ${a.r.n}!`; } if (m) { call(D, m, 2.6); D.quiet = now + 2.7; } D.word = null; } D.lead = lead;
  if (O[2].done || now > D.until) finish(w, O, now);
}
function finish(w, O, now) {
  const D = w.derby, S = D.S, win = O[0]; D.ph = 'done'; D.until = now + 13; D.res = O.map((e) => e.i); O.forEach((e, k) => { e.r.form.push(k + 1); if (e.r.form.length > 8) e.r.form.shift(); e.r.ran++; }); win.r.won++; S.sfx('evolve'); S.flash('#fff4c8', 350); for (let i = 0; i < 4; i++) S.later(i * 0.4, () => S.fx('burst', TRACK.x1 + R(-1, 2), TRACK.y0 + R(-1, 6), { c: pick(['gold', 'rose', 'cyan', 'light']), n: 34, z: 50, sp: 4 }));
  for (const e of O) if (!e.done) e.a.walk(TRACK.x1 + 0.8, lane(e.i), 2.4); else if (e !== win) S.w.halt(e.a); win.a.say(pick(['I won? I WON!', 'Is there cake?', 'What was the question?', 'Again! AGAIN!']), 5);
  const gap = O[1].done ? O[1].t - win.t : 9; call(D, `${gap < 0.18 ? 'By a WHISKER! It is' : gap < 0.6 ? 'It is' : 'By a mile! It is'} ${win.r.n}, at ${win.r.odds} to one! ${O[1].r.n} second, ${O[2].r.n} third!`, 6.5);
  for (const p of S.z.players) {
    const b = D.bets.get(p.c.name), X = race(p); if (b) { X.bets++; X.net -= b.n; if (b.i === win.i) { const pay = Math.round(b.n * win.r.odds); p.c.cr += pay; X.wins++; X.net += pay; X.best = Math.max(X.best, pay); p.send({ t: 'got', it: 'credits', n: pay }); p.note(`${win.r.n} came home! Penny counts out ${pay.toLocaleString('en')} credits, slowly.`, 'good'); count(p, 'flutter'); if (win.r.odds >= 10) count(p, 'longshot'); S.fx('burst', p.x, p.y, { c: 'gold', n: 30, z: 30 }); } }
    const e = D.pets.get(p.c.name), k = e ? O.findIndex((q) => q.r === e) : -1; if (k >= 0 && k < 3) { const purse = Math.round((120 + p.c.level * 34) * [1, 0.5, 0.25][k]); p.c.cr += purse; p.send({ t: 'got', it: 'credits', n: purse }); p.note(`${e.n} came ${['first', 'second', 'third'][k]}! The purse is ${purse.toLocaleString('en')} credits.`, 'good'); if (!k) { X.pet++; count(p, 'petwin'); } } if (b || k >= 0) p.dirty = true;
  } D.bets.clear(); D.pets.clear(); all(w); S.later(6, () => { S.send({ t: 'sc', a: 'cam' }); if (D.hare) S.drop(D.hare); D.hare = null; });
}
const shut = (w) => { const D = w.derby; if (D.S) { for (const e of D.S.bits) if (D.S.z.ents.has(e.id)) D.S.z.remove(e, 0); } D.S = null; D.run = []; D.ph = 'idle'; D.bets.clear(); };
export function tickDerby(w, dt, now) {
  const D = w.derby, z = w.zones.derby; if (!z) return; if (!z.players.size) { if (D.ph !== 'idle') { for (const [n, b] of D.bets) { const p = w.players.get(n.toLowerCase()); if (p) p.c.cr += b.n; } shut(w); } return; }
  if (D.S) { for (const a of D.S.actors) if (a.path && !w.stuck(a)) w.step(a, dt); } for (const p of z.players) if (!D.seen || !D.seen.has(p)) { (D.seen = D.seen || new WeakSet()).add(p); if (D.ph !== 'idle') tell(w, p); }
  if (D.ph === 'idle') return openCard(w, now); if (D.ph === 'card') { const l = D.until - now; if (l < 10 && !D.up) { D.up = 1; call(D, pick(['Last bets! LAST bets! Penny is closing the box!', 'Ten seconds! Would somebody please get that one off the rail!'])); } if (l < 3.2 && D.up < 2) { D.up = 2; D.S.sfx('drum'); D.S.goal(''); } if (now >= D.until) off(w, now); } else if (D.ph === 'race') { if (now >= D.next) stepRace(w, now); } else if (now >= D.until) openCard(w, now);
}
export const leaveDerby = (w, p) => { const D = w.derby, b = D.bets.get(p.c.name); if (b && D.ph === 'card') p.c.cr += b.n; D.bets.delete(p.c.name); D.pets.delete(p.c.name); D.seen && D.seen.delete(p); p.send({ t: 'derby', ph: 'idle' }); p.send({ t: 'sc', a: 'cam' }); };
export const DERBY_OPS = {
  derby(p, m, now) {
    const w = p.w, D = w.derby; if (p.z.map !== 'derby' || p.dead) return; if (m.a === 'see') return tell(w, p); if (m.a === 'eye') return p.send(m.on && D.hare ? { t: 'sc', a: 'cam', i: D.hare.id, x: D.hare.x, y: D.hare.y, ms: 700 } : { t: 'sc', a: 'cam' });
    if (m.a === 'bet') { if (D.ph !== 'card') return p.note('The box is shut. There will be another race. There is always another race.', 'info'); const i = int(m.i, 0, TRACK.lanes - 1), was = D.bets.get(p.c.name), n = int(m.n, 0, topStake(p.c.level)), have = p.c.cr + (was ? was.n : 0); if (n < 10) { if (was) { p.c.cr += was.n; D.bets.delete(p.c.name); p.dirty = true; } return tell(w, p); } if (have < n) return p.note('Penny looks at your purse. She has seen fuller ones.', 'info'); p.c.cr = have - n; D.bets.set(p.c.name, { i, n }); p.dirty = true; p.send({ t: 'sc', a: 'sfx', k: 'coin' }); return tell(w, p); }
    if (m.a === 'cheer') { if (D.ph !== 'race' || now < (p.chT || 0)) return; p.chT = now + 0.45; const i = int(m.i, 0, TRACK.lanes - 1), q = D.run[i]; if (!q || q.done) return; if (q.r.own === p.c.name) q.s.cheer = VOICE + 0.006; D.S.send({ t: 'sc', a: 'fx', k: 'rise', x: q.a.x, y: q.a.y, c: 'rose', n: 5, r: 0.3 }); if (now > (p.chS || 0)) { p.chS = now + 2.6; const s = clean(q.r.n).split(' ')[0].toUpperCase(); D.S.send({ t: 'sc', a: 'bub', i: p.id, m: pick([`${s}! ${s}!`, `GO ON, ${s}!`, `COME ON, ${s}!`, 'RUN!!', 'MOVE, YOU LUMP!']), s: 1.6 }); } return; }
    if (m.a === 'enter') { const x = p.c.x2, pet = x.pets[x.pet]; if (!pet || !PETS[pet.id]) return p.note('Bring a companion with you, and Fennick will find it a number.', 'info'); if (D.pets.has(p.c.name)) { D.pets.delete(p.c.name); p.note(`${pet.n} is out of the next race.`, 'info'); return tell(w, p); } if (D.pets.size >= 3 && D.ph !== 'card') return p.note('Three companions a race. Try the one after.', 'info'); const b = pet.b || 1; D.pets.set(p.c.name, { m: pet.id, n: pet.n, st: ['front', 'late', 'steady', 'wild'][(pet.id.length + pet.id.charCodeAt(0)) % 4], pace: Math.min(1, 0.3 + b * 0.07), nerve: Math.min(1, 0.25 + b * 0.075), form: [], won: 0, ran: 0, own: p.c.name }); p.note(`${pet.n} will run in the next race. ${pet.n} has no idea.`, 'good'); return tell(w, p); }
  },
};
