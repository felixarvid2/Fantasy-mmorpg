// The Open Sky: a ship of one's own. Sailing, trading, guns, a crew with opinions, errands, odd islands, and one light too many.
// In the save: x2.ship = { t: ship, nm: its name, cl: cloth, f: { hull, sails, guns, hold }, hp, has: crew that one has met, on: crew aboard, cg: { good: n }, fl: { flag: 1 }, cu: pages in the logbook, day: { d, l: odd places that have paid today }, pt: last port, mk: { 'port:good:b|s': [pressure, when] }, job, best: { sunk, port, job }, end }
import { PORTS, PORT_IDS, GOODS, GOOD_IDS, SHIPS, SHORE, FIT, FIT_MAX, fitPrice, CLOTH, CLOTH_PRICE, NAMES, ORDERS, CREW, SKY } from './skychart.js';
import { ODD_SKY, ODD_SKY_IDS, CLUES, CLUE_IDS, LURE } from './skyodd.js';
import { steer, wayTo, shipStats, turnTo, ringOf, LANDS } from './helm.js';
import { ERRANDS, FARES } from './skyfolk.js';
import { FOES, foeTick, foeHurt, spawnFoe, anglerTick, startAngler } from './skyfoes.js';
import { mobXp } from './formulas.js';

const TAU = Math.PI * 2, far = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), clamp = (v, a, b) => Math.max(a, Math.min(b, v)), r2 = (v) => Math.round(v * 100) / 100, has = (o, k) => Object.prototype.hasOwnProperty.call(o, k), one = (l) => l[Math.floor(Math.random() * l.length)];
const int = (v, a, b) => { v = Math.floor(Number(v)); return Number.isFinite(v) ? clamp(v, a, b) : a; }, today = () => Math.floor(Date.now() / 864e5);
export const SAIL_LV = 20;
let count = () => {}; export const useSailCount = (f) => { count = f; };

// ---- the save
export const newShip = (nm) => ({ t: 1, nm: nm || NAMES[0], cl: 0, f: {}, hp: 100, has: [], on: [], cg: {}, fl: {}, cu: [], day: { d: 0, l: [] }, pt: 'haven', mk: {}, job: null, best: {} });
export function cleanShip(x) { // saves can come from anywhere
  const s = x.ship; if (s == null) return; if (typeof s !== 'object' || Array.isArray(s)) { delete x.ship; return; } const obj = (o) => (o && typeof o === 'object' && !Array.isArray(o) ? o : {}), arr = (a, L) => [...new Set(Array.isArray(a) ? a.filter((k) => typeof k === 'string' && has(L, k)) : [])];
  const o = { ...newShip(cleanName(s.nm)), t: int(s.t, 1, 3), cl: int(s.cl, 0, CLOTH.length) }; for (const k in FIT) o.f[k] = int(obj(s.f)[k], 0, FIT_MAX); o.has = arr(s.has, CREW); o.on = arr(s.on, CREW).filter((k) => o.has.includes(k)).slice(0, SHIPS[o.t].crew); const S = shipStats(o); let room = S.hold; for (const k of GOOD_IDS) { const n = Math.min(room, int(obj(s.cg)[k], 0, 99)); if (n) { o.cg[k] = n; room -= n; } }
  for (const [k, v] of Object.entries(obj(s.fl)).slice(0, 90)) if (/^[a-z]{2,10}$/.test(k) && v) o.fl[k] = 1; o.cu = arr(s.cu, CLUES); if (o.cl === CLOTH.length && s.end !== 'keep') o.cl = 0; o.day = { d: int(obj(s.day).d, 0, 1e6), l: arr(obj(s.day).l, { ...ODD_SKY, whale: 1, lure: 1, errand: 1 }) }; if (typeof s.pt === 'string' && has(PORTS, s.pt)) o.pt = s.pt; o.hp = clamp(Number.isFinite(s.hp) ? s.hp : S.hp, 1, S.hp);
  for (const [k, v] of Object.entries(obj(s.mk)).slice(0, 200)) { const [a, b, c] = k.split(':'); if (has(PORTS, a) && has(GOODS, b) && (c === 'b' || c === 's') && Array.isArray(v) && Number.isFinite(v[0]) && Number.isFinite(v[1])) o.mk[k] = [clamp(v[0], 0, 0.8), Math.min(v[1], Date.now())]; } for (const k of ['sunk', 'port', 'job', 'ports']) if (Number.isFinite(obj(s.best)[k])) o.best[k] = int(s.best[k], 0, 1e7);
  if (typeof s.end === 'string' && ['out', 'keep', 'bell'].includes(s.end)) o.end = s.end; if (s.job && typeof s.job === 'object' && has(PORTS, String(s.job.to)) && has(ERRANDS, String(s.job.k))) o.job = { k: s.job.k, to: s.job.to, w: int(s.job.w, 0, FARES.length - 1), pay: int(s.job.pay, 0, 4e5), n: int(s.job.n, 0, 20), left: int(s.job.left, 0, 900), hurt: Number.isFinite(s.job.hurt) ? clamp(s.job.hurt, 0, 9) : 0 };
  { const J = obj(s.dj); o.dj = { d: int(J.d, 0, 1e6), l: (Array.isArray(J.l) ? J.l : []).filter((k) => typeof k === 'string' && has(PORTS, k.slice(0, -1))).slice(0, 30) }; } x.ship = o;
}
export const cleanName = (m) => String(m ?? '').replace(/[^\p{L}\p{N} '’.,!&-]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 22) || NAMES[0];
const load = (s) => GOOD_IDS.reduce((n, k) => n + (s.cg[k] || 0), 0);

// ---- what things cost. Every port changes its mind every ten minutes, and it remembers for a while what you have been buying
const wave = (port, good) => { const t = Date.now() / 6e5, a = PORT_IDS.indexOf(port) * 2.3 + GOOD_IDS.indexOf(good) * 1.7; return 1 + 0.1 * Math.sin(t * 0.7 + a) + 0.05 * Math.sin(t * 0.23 + a * 3); };
const push = (s, k) => { const m = s.mk[k]; return m ? m[0] * 0.5 ** ((Date.now() - m[1]) / 3e5) : 0; };
const slip = (s) => 0.25 / shipStats(s).hold; // a full hold of one thing moves the price by a quarter
export const baseOf = (port, good) => GOODS[good].p * (PORTS[port].mk.includes(good) ? 0.72 : PORTS[port].wt.includes(good) ? 1.35 : 1) * wave(port, good);
export const sells = (port, good) => PORTS[port].mk.includes(good) || good === 'timber';
export function priceOf(s, port, good, side, n = 1) { // for n crates one after another
  let d = push(s, `${port}:${good}:${side}`), sum = 0; const b = baseOf(port, good), p = (s.on || []).includes('purse') ? 0.03 : 0; for (let i = 0; i < n; i++) { sum += side === 'b' ? b * (1 - p) * (1 + d) : b * (0.93 + p) * (1 - d); d = Math.min(0.8, d + slip(s)); } return Math.max(1, Math.round(sum));
}
export const repairCost = (s) => { const S = shipStats(s); return Math.ceil((S.hp - s.hp) * [0, 4, 9, 18][s.t]); };

// ---- the sky itself: there is one, and it is there as long as somebody is in it
export function skyZone(w) { let z = w.sea; if (z && w.zones[z.id] === z && !z.players.size) { w.dropInstance(z); z = null; } if (!z || w.zones[z.id] !== z) { z = w.sea = w.addInstance(`sky#${w.nextId()}`, 'sky', true); z.sail = { foes: new Set(), shots: [], next: w.now + 6, lure: null, boss: null }; whale(z); } return z; }
const tell = (p, m) => p.send({ t: 'sl', ...m });
export const seaAll = (z, at, m, r = 26) => { for (const p of z.players) if (!at || (Math.abs(p.x - at.x) < r && Math.abs(p.y - at.y) < r)) tell(p, m); };
export const boatLook = (b) => ({ s: `s${b.s.t}`, h: r2(b.h), v: r2(b.v), hp: Math.ceil(b.hp), mx: b.S.hp, n: b.s.nm, c: b.s.cl, ...(b.dock ? { dk: 1 } : {}), ...(b.fx.smoke > b.w.now ? { sm: 1 } : {}) });
export const vesselLook = (e) => ({ k: 'v', s: e.s, h: r2(e.h || 0), v: r2(e.v || 0), hp: Math.ceil(e.hp || 1), mx: e.hpMax || 1, ...(e.n ? { n: e.n } : {}), ...(e.cl != null ? { c: e.cl } : {}), ...(e.crate ? { cr8: e.crate } : {}), ...(e.boss ? { bo: 1 } : {}), ...(e.under ? { ud: 1 } : {}) });
const save = (p) => { const b = p.boat, s = p.c.x2.ship; if (b) s.hp = Math.max(1, b.hp); p.dirty = true; };
function refit(p) { const b = p.boat, f = b.hp / b.S.hp; b.S = shipStats(b.s); b.hp = Math.min(b.S.hp, f * b.S.hp); }
export function tellShip(p, o = {}) {
  const s = p.c.x2.ship; if (!s) return; const b = p.boat, d = b && b.dock, port = d && has(PORTS, d) ? d : ''; save(p);
  tell(p, { a: 'me', s, st: shipStats(s), dock: d || '', load: load(s), ...(port ? { px: GOOD_IDS.map((g) => [g, sells(port, g) ? priceOf(s, port, g, 'b') : 0, priceOf(s, port, g, 's')]), fix: repairCost(s), jobs: jobsAt(p, port) } : {}), ...(d && !port ? nodeFor(p, d) : {}), ...(b && b.won && !s.end ? { won: 1 } : {}), ...o });
}
export function castOff(p, from) { // away from the quay
  const s = p.c.x2.ship; if (!s) return p.note('You have not got a ship.', 'info'); if (p.dead || p.lock || p.trade || p.shop) return; const w = p.w, z = skyZone(w), k = has(PORTS, from || '') ? from : s.pt; if (!p.z.inst) p.homeBack = { map: p.z.map, x: p.x, y: p.y }; if (p.sit) p.setSit(false);
  const [x, y] = berth(k); p.boat = { w, s, S: shipStats(s), x, y, h: Math.PI / 2, v: 0, a: null, g: 0, go: 1, hp: s.hp, dock: '', cd: { fire: 0, ord: 0, patch: 0 }, fx: {}, talk: w.now + 20, seen: {}, ghost: 0, mates: 0 }; p.boat.hp = Math.min(s.hp, p.boat.S.hp); p.enter(z, x, y); tellShip(p); tell(p, { a: 'on', port: k }); z.sail.next = Math.max(z.sail.next, w.now + 5); bark(p, 'cast'); count(p, 'casts'); pub(p);
}
const berth = (k) => { const [x, y, r] = PORTS[k].at; return [x + 1.8, y + r + 3.2]; };
const pub = (p) => p.z.near(p, { t: 'sl', a: 'look', i: p.id, bt: boatLook(p.boat) });
export function ashore(p) { // back on one's own feet
  const b = p.boat; if (!b) return; const s = b.s, k = has(PORTS, b.dock) ? b.dock : s.pt, L = SHORE[k]; save(p); s.pt = k; p.boat = null; const back = p.homeBack && !['sky'].includes(p.homeBack.map) ? p.homeBack : { map: 'haven', x: 30.5, y: 36.5 }; if (!L) return p.enter('haven', 30.5, 36.5); if (L[0] === back.map) return p.enter(back.map, back.x, back.y); p.enter(L[0], L[1] ?? -1, L[2] ?? -1);
}
export const sailLeft = (p) => { if (p.boat) { save(p); p.boat = null; } };

// ---- who says what
export function bark(p, k, gap = 0) {
  const b = p.boat; if (!b || !b.s.on.length) return; const now = p.w.now; if (gap && now < (b.said || 0) + gap) return; b.said = now; const c = one(b.s.on), l = CREW[c][k]; tell(p, { a: 'bark', c, m: Array.isArray(l) ? one(l) : l });
}

// ---- once every tick
export function tickSail(z, dt, now) {
  const Q = z.sail; for (const p of [...z.players]) if (p.boat) tickBoat(z, p, dt, now);
  for (const e of [...Q.foes]) if (Q.foes.has(e)) { if (e.boss) anglerTick(z, e, dt, now); else foeTick(z, e, dt, now); }
  for (let i = Q.shots.length - 1; i >= 0; i--) { const s = Q.shots[i]; if (tickShot(z, s, dt, now)) Q.shots.splice(i, 1); }
  if (now > Q.next) { Q.next = now + 2.6; fill(z, now); }
  if (now - (Q.sent || 0) >= 0.14) { Q.sent = now; const all = []; for (const p of z.players) if (p.boat && !p.boat.dock) all.push([p, p.boat]); for (const e of Q.foes) all.push([e, e]); const row = ([e, b]) => [e.id, r2(b.x), r2(b.y), r2(b.h || 0), r2(b.v || 0), Math.ceil(b.hp), e.under || (e.boat && e.boat.fx.smoke > now) ? 1 : 0, e.jaw ? 1 : 0]; for (const p of z.players) { const l = all.filter(([e]) => Math.abs(e.x - p.x) < 24 && Math.abs(e.y - p.y) < 24); if (l.length) tell(p, { a: 'p', l: l.map(row) }); } }
}
function tickBoat(z, p, dt, now) {
  const b = p.boat, S = b.S; if (b.down) { if (now > b.down) towed(p); return; } if (p.hp < p.hpMax) p.hp = Math.min(p.hpMax, p.hp + p.hpMax * 0.02 * dt);
  if (!b.dock) {
    b.go = (b.fx.shanty > now ? 1.4 : 1) * (b.fx.wind > now ? 1.55 : 1) * (b.fx.song > now ? 1.25 : 1) * (b.fx.held > now ? 0.25 : 1); if (b.to) { const d = Math.hypot(b.to[0] - b.x, b.to[1] - b.y); if (d < 1.3) { b.to = null; b.a = null; b.g = 0; } else { b.a = wayTo(b, b.to[0], b.to[1]); b.g = Math.min(1, 0.3 + d / 4); } }
    const v = b.v, hit = steer(b, S, dt); p.x = b.x; p.y = b.y; if (hit && now > (b.bump || 0)) { b.bump = now + 1.2; hurt(p, hit === 2 ? 4 + v : 1, null); tell(p, { a: 'bump' }); }
    if (b.pull) { b.x += b.pull[0] * dt; b.y += b.pull[1] * dt; b.pull = null; }
    if (b.fire && now >= b.cd.fire) broadside(z, p, now); if (b.fx.turret > now && now > (b.tGun || 0)) { b.tGun = now + 0.7; const e = nearest(z, p, 9); if (e) shoot(z, p, Math.atan2(e.y - b.y, e.x - b.x), S.dmg * 0.55, 0, 13); }
    for (const e of z.sail.foes) if (e.crate && far(e, b) < S.reach) grab(z, p, e); if (b.s.on.includes('bosun') && now - (b.hit || -99) > 6 && b.hp < S.hp) b.hp = Math.min(S.hp, b.hp + S.hp * 0.012 * dt);
    const J = b.s.job; if (J && J.left) { J.left = Math.max(0, J.left - dt); if (!J.left) { b.s.job = null; p.note(ERRANDS[J.k].late, 'warn'); tellShip(p); } }
    if (now > b.talk) { b.talk = now + 70 + Math.random() * 60; bark(p, 'idle'); } see(z, p, now);
  } else if (now > (b.sync || 0)) { b.sync = now + 20; if (has(PORTS, b.dock)) tellShip(p); }
}
function see(z, p, now) { // is there something to come alongside to?
  const b = p.boat; let at = ''; for (const [k, q] of [...Object.entries(PORTS), ...Object.entries(ODD_SKY)]) if (Math.hypot(q.at[0] - b.x, q.at[1] - b.y) < q.at[2] + 3.4) at = k; const L = z.sail.lure; if (L && far(L, b) < 6) at = 'lure'; if (at !== b.near) { b.near = at; tell(p, { a: 'near', k: at }); }
  const W = z.sail.whale; if (W && z.sail.foes.has(W) && far(W, b) < 6.5) { b.song = (b.song || 0) + 0.1; if (!b.met) { b.met = 1; bark(p, 'whale'); } if (b.song > 9 && !b.sung) { b.sung = 1; b.fx.song = now + 90; const d = dayOf(b.s); tell(p, { a: 'song', x: r2(W.x), y: r2(W.y) }); if (!d.l.includes('whale')) { d.l.push('whale'); const l = Math.min(80, p.c.level); p.gain(mobXp(l) * 14 * p.w.xpRate, mobXp(l) * 10 * p.w.xpRate); count(p, 'whale'); } p.note('The whale sings with you for a while. Your sails fill by themselves.', 'good'); } }
}
const dayOf = (s) => { if (s.day.d !== today()) s.day = { d: today(), l: [] }; return s.day; };
export const nearest = (z, p, r, ok) => { let B = null, d = r; for (const e of z.sail.foes) { if (e.crate || e.calm || e.under || e.s === 'lure' || (ok && !ok(e))) continue; const q = far(e, p.boat || p) - (e.r || 0.6); if (q < d) { d = q; B = e; } } return B; };

// ---- guns
export function shoot(z, who, a, dmg, off = 0, sp = 11, o = {}) { const b = who.boat || who, s = { id: z.w.nextId(), x: b.x + Math.cos(b.h || 0) * off, y: b.y + Math.sin(b.h || 0) * off, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, t: z.w.now + (o.life || 0.85), dmg, by: who, ...o }; z.sail.shots.push(s); seaAll(z, s, { a: 'sh', i: s.id, x: r2(s.x), y: r2(s.y), vx: r2(s.vx), vy: r2(s.vy), ms: (s.t - z.w.now) * 1000, ...(o.k ? { k: o.k } : {}), ...(who.boat ? { m: who.id } : {}) }); return s; }
function broadside(z, p, now) {
  const b = p.boat, S = b.S, e = nearest(z, p, 10), sm = b.fx.dbl ? 2 : 1; let side = b.side || 1; if (e) side = turnTo(b.h, Math.atan2(e.y - b.y, e.x - b.x)) > 0 ? 1 : -1; b.side = side; b.cd.fire = now + S.rel * (b.fx.shanty > now ? 0.6 : 1); if (b.fx.dbl) b.fx.dbl = 0; if (b.fx.smoke > now) { b.fx.smoke = 0; pub(p); }
  let a = b.h + side * Math.PI / 2; if (e) { const d = far(e, b), t = d / 11, X = e.x + Math.cos(e.h) * (e.v || 0) * t, Y = e.y + Math.sin(e.h) * (e.v || 0) * t; a += clamp(turnTo(a, Math.atan2(Y - b.y, X - b.x)), -0.42, 0.42); }
  for (let i = 0; i < S.guns; i++) shoot(z, p, a + (Math.random() - 0.5) * 0.05, S.dmg * sm, (i - (S.guns - 1) / 2) * 0.62, 11); tell(p, { a: 'cd', k: 'fire', ms: (b.cd.fire - now) * 1000 }); b.v = Math.max(0, b.v - 0.2);
}
function tickShot(z, s, dt, now) {
  s.x += s.vx * dt; s.y += s.vy * dt; if (s.home) { const e = z.sail.foes.has(s.home) ? s.home : nearest(z, s, 9); if (e) { const sp = Math.hypot(s.vx, s.vy), a = Math.atan2(s.vy, s.vx), n = a + clamp(turnTo(a, Math.atan2(e.y - s.y, e.x - s.x)), -3.4 * dt, 3.4 * dt); s.vx = Math.cos(n) * sp; s.vy = Math.sin(n) * sp; } }
  if (now > s.t || LANDS.some((q) => (q[0] - s.x) ** 2 + (q[1] - s.y) ** 2 < (q[2] * 0.7) ** 2)) { seaAll(z, s, { a: 'end', i: s.id, x: r2(s.x), y: r2(s.y) }); return true; }
  if (s.by.boat) { for (const e of z.sail.foes) if (!e.crate && !e.under && e.s !== 'lure' && far(e, s) < (e.r || 0.8)) { seaAll(z, s, { a: 'end', i: s.id, x: r2(s.x), y: r2(s.y), h: 1 }); foeHurt(z, e, s.dmg, s.by); return true; } } else for (const p of z.players) { const b = p.boat; if (b && !b.dock && !b.down && far(b, s) < 0.5 + b.S.len * 0.42) { seaAll(z, s, { a: 'end', i: s.id, x: r2(s.x), y: r2(s.y), h: 1 }); hurt(p, s.dmg, s.by); return true; } } return false;
}
export function hurt(p, d, by) {
  const b = p.boat, now = p.w.now; if (!b || b.dock || b.down || now < (b.safe || 0)) return; if (b.fx.brace > now) d *= 0.22; d = Math.max(1, Math.round(d)); const was = b.hp / b.S.hp; b.hp -= d; b.hit = now; if (b.s.job) b.s.job.hurt += d / b.S.hp; seaAll(p.z, p, { a: 'hit', i: p.id, d, hp: Math.max(0, Math.ceil(b.hp)) });
  if (b.hp <= 0) { if (b.s.on.includes('ghost') && !b.ghost) { b.ghost = 1; b.hp = b.S.hp * 0.3; b.safe = now + 3; bark(p, 'low'); tell(p, { a: 'ghost' }); return; } sunk(p); return; } if (was >= 0.35 && b.hp / b.S.hp < 0.35) bark(p, 'low', 3); else if (by && by.id) bark(p, 'foe', 45);
}
function sunk(p) { const b = p.boat, s = b.s; b.hp = 0; b.down = p.w.now + 3.4; b.fire = 0; b.to = null; b.v = 0; let lost = 0; for (const k of GOOD_IDS) { const n = Math.ceil((s.cg[k] || 0) / 2); if (n) { s.cg[k] -= n; lost += n; if (!s.cg[k]) delete s.cg[k]; } } b.lost = lost; seaAll(p.z, p, { a: 'down', i: p.id, x: r2(b.x), y: r2(b.y) }); }
function towed(p) { // nobody is ever lost. It only costs half of what was in the hold, and some pride
  const b = p.boat; let k = b.s.pt, d = 1e9; for (const q of PORT_IDS) { const e = Math.hypot(PORTS[q].at[0] - b.x, PORTS[q].at[1] - b.y); if (e < d) { d = e; k = q; } } b.down = 0; b.hp = b.S.hp * 0.4; b.ghost = 0; b.safe = p.w.now + 4; if (b.s.job) { const J = b.s.job; b.s.job = null; p.note(ERRANDS[J.k].sunk, 'warn'); } place(p, k); p.note(b.lost ? `You were towed to ${PORTS[k].n}. ${b.lost} ${b.lost === 1 ? 'crate is' : 'crates are'} somewhere below the clouds.` : `You were towed to ${PORTS[k].n}. Nobody has said anything. They are all very kind about it.`, 'warn'); dock(p, k);
}
function place(p, k) { const b = p.boat; [b.x, b.y] = berth(k); b.h = Math.PI / 2; b.v = 0; b.a = null; b.to = null; b.g = 0; p.x = b.x; p.y = b.y; p.z.near(p, { t: 'tp', i: p.id, x: b.x, y: b.y }); p.w.view(p); }

// ---- what floats about
function fill(z, now) {
  const Q = z.sail; for (const e of [...Q.foes]) if (e.until && e.until < now) { Q.foes.delete(e); z.remove(e, 0); } if (![...Q.foes].includes(Q.whale)) whale(z);
  for (const p of z.players) {
    const b = p.boat; if (!b || b.dock || b.down || Q.boss) continue; const R = ringOf(b.x, b.y), n = [...Q.foes].filter((e) => !e.crate && !e.calm && e.s !== 'lure' && far(e, b) < 34).length; if (n >= 1 + R || LANDS.slice(0, PORT_IDS.length).some((q) => Math.hypot(q[0] - b.x, q[1] - b.y) < 16) || Math.random() > (n ? 0.22 : 0.4)) continue;
    const a = b.h + (Math.random() - 0.5) * 2.4, d = 21 + Math.random() * 4, x = b.x + Math.cos(a) * d, y = b.y + Math.sin(a) * d; if (x < 12 || y < 12 || x > SKY - 12 || y > SKY - 12 || LANDS.some((q) => Math.hypot(q[0] - x, q[1] - y) < q[2] + 4)) continue; const L = Object.keys(FOES).filter((k) => FOES[k].ring && FOES[k].ring.includes(R)), k = one(L.flatMap((q) => Array(FOES[q].w || 1).fill(q))); for (let i = 0; i < (FOES[k].pack || 1); i++) spawnFoe(z, k, x + i * 1.4, y + (i % 2) * 1.6, R);
  }
  if (!Q.lure && !Q.boss && now > (Q.lureAt || 0)) { Q.lure = z.add({ id: z.w.nextId(), k: 'v', s: 'lure', x: LURE[0], y: LURE[1], h: 0, v: 0, hp: 1, hpMax: 1, n: 'Haven Roads', seen: 0, calm: 1 }); Q.foes.add(Q.lure); }
}
function whale(z) { const W = z.add({ id: z.w.nextId(), k: 'v', s: 'whale', x: 90 + Math.random() * 40, y: 60 + Math.random() * 60, h: Math.random() * TAU, v: 1.3, hp: 1e6, hpMax: 1e6, calm: 1, r: 2.6, n: '' }); z.sail.whale = W; z.sail.foes.add(W); }
export function dropCrate(z, x, y, what, own) { const e = z.add({ id: z.w.nextId(), k: 'v', s: 'crate', x, y, h: 0, v: 0, hp: 1, hpMax: 1, crate: what.good ? 2 : 1, what, own, until: z.w.now + 40 }); z.sail.foes.add(e); return e; }
function grab(z, p, e) {
  if (e.own && !e.own.includes(p.c.name)) return; const s = p.boat.s, W = e.what; if (W.good) { if (load(s) >= p.boat.S.hold) { if (z.w.now > (p.boat.full || 0)) { p.boat.full = z.w.now + 12; p.note('The hold is full.', 'info'); } return; } s.cg[W.good] = (s.cg[W.good] || 0) + 1; } if (W.cr) { p.c.cr += W.cr; p.me(); } z.sail.foes.delete(e); z.remove(e, 0); tell(p, { a: 'got', ...(W.good ? { g: W.good } : {}), ...(W.cr ? { cr: W.cr } : {}), load: load(s) }); if (W.good) tellShip(p); else p.dirty = true;
}
export function beaten(z, e, folk) { // whoever had a hand in it
  const F = e.F, own = folk.map((p) => p.c.name); for (const p of folk) { const l = Math.min(80, p.c.level), k = 1 + (e.ring - 1) * 0.35; p.gain(mobXp(l) * F.xp * k * p.w.xpRate, mobXp(l) * F.xp * 0.8 * k * p.w.xpRate); const s = p.boat && p.boat.s; if (s) { s.best.sunk = (s.best.sunk || 0) + 1; count(p, 'sunk'); const J = s.job; if (J && J.k === 'hunt') { J.n = Math.max(0, J.n - 1); if (!J.n) pay(p); else tellShip(p); } bark(p, 'win', 20); } }
  if (F.crates) for (let i = 0; i < F.crates; i++) { const L = Math.min(80, Math.max(...folk.map((p) => p.c.level), 20)), a = Math.random() * TAU; dropCrate(z, e.x + Math.cos(a) * (0.6 + i * 0.5), e.y + Math.sin(a) * (0.6 + i * 0.5), i % 2 || F.coin ? { cr: Math.round(L * (3 + Math.random() * 3) * e.ring * (F.coin || 1)) } : { good: one(F.loot || ['turnip', 'oil', 'wool', 'timber', 'toys', 'clock'].slice(0, 3 + e.ring)) }, own); }
}

// ---- alongside
function dock(p, k) {
  const b = p.boat, s = b.s; b.dock = k; b.v = 0; b.g = 0; b.a = null; b.to = null; b.fire = 0; if (has(PORTS, k)) { s.pt = k; if (!s.fl[`p${k}`]) { s.fl[`p${k}`] = 1; count(p, 'ports', PORT_IDS.filter((q) => s.fl[`p${q}`]).length, true); } const J = s.job; if (J && J.to === k && J.k !== 'hunt') pay(p); } pub(p); tellShip(p, { open: 1 });
}
const ok = (p, N) => { const s = p.c.x2.ship; if (!N) return true; if (N.good && (s.cg[N.good[0]] || 0) < N.good[1]) return false; if (N.cr && p.c.cr < N.cr * Math.min(80, p.c.level)) return false; if (N.crew && !s.on.includes(N.crew)) return false; if (N.flag && !(s.fl[N.flag] || (N.flag === 'won' && s.end))) return false; return !(N.no && s.fl[N.no]); };
const nodeOf = (p, k) => { const L = ODD_SKY[k].nodes, i = L.findIndex((n) => ok(p, n.if)); return [L[i], i]; };
const nodeFor = (p, k) => { if (!has(ODD_SKY, k)) return {}; const [, i] = nodeOf(p, k), n = ODD_SKY[k].nodes[i]; return { odd: k, node: i, can: n.c.map((c) => (ok(p, c[1]) ? 1 : 0)), done: p.boat.told === k || dayOf(p.c.x2.ship).l.includes(k) ? 1 : 0 }; };
function choose(p, k, i) {
  const s = p.c.x2.ship, [n] = nodeOf(p, k), c = n.c[i], D = dayOf(s); if (!c || D.l.includes(k) || p.boat.told === k || !ok(p, c[1])) return; const N = c[1] || {}, L = Math.min(80, p.c.level); if (N.good) { s.cg[N.good[0]] -= N.good[1]; if (!s.cg[N.good[0]]) delete s.cg[N.good[0]]; } if (N.cr) p.c.cr -= N.cr * L;
  let r = Math.random() * c[2].reduce((q, o) => q + o[0], 0), R = c[2][0]; for (const o of c[2]) { r -= o[0]; if (r <= 0) { R = o; break; } } const j = c[2].indexOf(R), E = R[2], got = []; D.l.push(k); p.boat.told = k;
  if (E.cr) { const v = Math.max(-p.c.cr, Math.round(E.cr * L)); p.c.cr += v; got.push([v < 0 ? 'lost' : 'cr', Math.abs(v)]); } if (E.xp) { const x = mobXp(L) * E.xp; p.gain(x * p.w.xpRate, x * 0.7 * p.w.xpRate); } if (E.hull) { const b = p.boat; b.hp = clamp(b.hp + b.S.hp * E.hull, b.S.hp * 0.1, b.S.hp); got.push([E.hull > 0 ? 'mend' : 'hole', Math.round(Math.abs(E.hull) * 100)]); }
  if (E.good) { const room = shipStats(s).hold - load(s), q = Math.min(room, E.good[1]); if (q > 0) { s.cg[E.good[0]] = (s.cg[E.good[0]] || 0) + q; got.push(['good', E.good[0], q]); } else got.push(['full']); } if (E.flag) s.fl[E.flag] = 1; if (E.clue && !s.cu.includes(E.clue)) { s.cu.push(E.clue); got.push(['clue', E.clue]); count(p, 'clues', s.cu.length, true); } if (E.crew && !s.has.includes(E.crew)) { s.has.push(E.crew); got.push(['crew', E.crew]); if (s.on.length < SHIPS[s.t].crew) s.on.push(E.crew); refit(p); }
  if (!s.fl[`o${k}`]) { s.fl[`o${k}`] = 1; count(p, 'oddsky', ODD_SKY_IDS.filter((q) => s.fl[`o${q}`]).length, true); } p.me(); tellShip(p, { said: [i, j, got] });
}

// ---- errands: three on the board in every port, new every day
export function jobsAt(p, port) {
  const D = today(), P = PORT_IDS.indexOf(port), L = Math.min(80, p.c.level), rnd = (i, k) => { const s = Math.sin(D * 12.99 + P * 78.2 + i * 37.7 + k * 9.1) * 43758.5453; return s - Math.floor(s); }, J = p.c.x2.ship.dj, did = J && J.d === D ? J.l : [];
  return [0, 1, 2].map((i) => { const k = ['fare', 'rush', 'hunt'][i], others = PORT_IDS.filter((q) => q !== port), to = others[Math.floor(rnd(i, 1) * others.length)], d = Math.hypot(PORTS[to].at[0] - PORTS[port].at[0], PORTS[to].at[1] - PORTS[port].at[1]), ring = Math.max(ringOf(...PORTS[to].at), ringOf(...PORTS[port].at)); return { k, to, w: Math.floor(rnd(i, 2) * FARES.length), n: k === 'hunt' ? 3 + Math.floor(rnd(i, 3) * 3) : 0, left: k === 'rush' ? Math.round(d / 3.1 + 14) : 0, pay: Math.round(L * (k === 'hunt' ? 60 + 25 * ring : (14 + d * 1.05) * (k === 'rush' ? 1.25 : 1)) * (0.8 + ring * 0.2)) , ...(did.includes(port + i) ? { did: 1 } : {}) }; });
}
function pay(p) { const s = p.c.x2.ship, J = s.job, F = ERRANDS[J.k]; s.job = null; const k = J.k === 'fare' ? (J.hurt > 0.5 ? 0.5 : J.hurt < 0.05 ? 1.25 : 1) : 1, cr = Math.round(J.pay * k), l = Math.min(80, p.c.level), d = dayOf(s), full = !d.l.includes('errand'); p.c.cr += cr; const x = mobXp(l) * (full ? 14 : 6); if (full) d.l.push('errand'); p.gain(x * p.w.xpRate, x * 0.8 * p.w.xpRate); s.best.job = (s.best.job || 0) + 1; count(p, 'errands'); p.me(); tell(p, { a: 'paid', k: J.k, w: J.w, cr, m: J.k === 'fare' ? FARES[J.w][k < 1 ? 4 : k > 1 ? 3 : 2] : F.done }); tellShip(p); }

// ---- the captain gives an order
export function order(z, p, now) {
  const b = p.boat; let k = p.c.line; if (!has(ORDERS, k)) k = 'novice'; const O = ORDERS[k]; if (now < b.cd.ord) return; const e = nearest(z, p, 10); if (['strider', 'summoner', 'arcanist'].includes(k) && !e) return p.note('There is nobody near enough.', 'info'); b.cd.ord = now + O.cd * (b.s.on.includes('stow') ? 0.68 : 1); let does = k; if (k === 'novice') does = one(['vanguard', 'acolyte', 'minstrel', 'caller', 'gunner', 'changer', ...(e ? ['arcanist'] : [])]); const D = b.S.dmg;
  if (does === 'vanguard') b.fx.brace = now + 5; if (does === 'changer') { b.fx.brace = now + 6; b.fx.wind = now + 4; b.fx.dbl = 1; } if (does === 'arcanist') for (const i of [-1, 0, 1]) shoot(z, p, Math.atan2(e.y - b.y, e.x - b.x) + i * 0.7, D * 1.5, 0, 9, { home: e, k: 'fire', life: 2 }); if (does === 'strider') { e.held = now + 5; foeHurt(z, e, D * 1.6, p); } if (does === 'shade') { b.fx.smoke = now + 5; b.fx.dbl = 1; pub(p); for (const f of z.sail.foes) if (f.tgt === p) f.tgt = null; } if (does === 'acolyte') b.hp = Math.min(b.S.hp, b.hp + b.S.hp * 0.25);
  if (does === 'tinker') b.fx.turret = now + 10; if (does === 'minstrel') b.fx.shanty = now + 8; if (does === 'caller') { b.fx.wind = now + 5; for (const f of z.sail.foes) if (!f.crate && !f.calm && !f.boss && far(f, b) < 9) { const a = Math.atan2(f.y - b.y, f.x - b.x); f.blow = [Math.cos(a) * 9, Math.sin(a) * 9, now + 0.9]; } } if (does === 'gunner') for (const s of [-1, 1]) for (let i = -4; i <= 4; i++) shoot(z, p, b.h + s * Math.PI / 2 + i * 0.13, D * 0.42, i * 0.1, 11 + Math.random() * 2, { life: 0.6, k: 'grape' }); if (does === 'summoner') { e.held = now + 5; e.squeeze = [p, D * 0.55, now + 5]; }
  seaAll(z, p, { a: 'ord', i: p.id, k: does, ...(e ? { e: e.id } : {}) }); tell(p, { a: 'cd', k: 'ord', ms: (b.cd.ord - now) * 1000 });
}

// ---- what a captain may ask for
export const SAIL_OK = new Set(['sl', 'chat', 'party', 'hot', 'emote', 'env', 'album', 'title', 'hat', 'equip', 'unequip', 'stat', 'learn', 'guild', 'wanted', 'use', 'card', 'trade', 'star', 'cabinet', 'fellow', 'pet', 'costume', 'leave']);
export const SAIL_OPS = {
  sl(p, m, now) {
    const s = p.c.x2.ship, b = p.boat, z = p.z; if (m.a === 'off') { if (!s || b) return; if (z.inst || !(p.nearNpc((n) => n.id === 'orla') || (SHORE[s.pt] && SHORE[s.pt][0] === z.map))) return p.note('Your ship is at Haven Roads. Orla Tidewell on the square knows the way.', 'info'); return castOff(p, z.map === 'haven' ? 'haven' : s.pt); }
    if (m.a === 'state') return tellShip(p); if (!b || !z.sail || b.down) return; const port = has(PORTS, b.dock) ? b.dock : '';
    if (m.a === 'go') { if (b.dock) return; b.to = null; b.a = Number.isFinite(m.h) ? m.h : b.a; b.g = clamp(Number(m.g) || 0, 0, 1); if (!b.g) b.a = null; return; } if (m.a === 'to') { if (!b.dock && Number.isFinite(m.x) && Number.isFinite(m.y)) b.to = [clamp(m.x, 4, SKY - 4), clamp(m.y, 4, SKY - 4)]; return; }
    if (m.a === 'fire') { b.fire = m.on && !b.dock ? 1 : 0; return; } if (m.a === 'ord') { if (!b.dock) order(z, p, now); return; }
    if (m.a === 'patch') { if (b.dock || now < b.cd.patch) return; if (b.hp >= b.S.hp) return p.note('There is not a hole in her.', 'info'); if (!s.cg.timber) return p.note('That takes one crate of Sky Timber.', 'warn'); s.cg.timber--; if (!s.cg.timber) delete s.cg.timber; b.hp = Math.min(b.S.hp, b.hp + b.S.hp * 0.24); b.cd.patch = now + 10; tell(p, { a: 'cd', k: 'patch', ms: 10000 }); seaAll(z, p, { a: 'mend', i: p.id, hp: Math.ceil(b.hp) }); return tellShip(p); }
    if (m.a === 'dock') { if (b.dock || !b.near) return; if (nearest(z, p, 6, (e) => e.tgt === p)) return p.note('Not with somebody shooting at you.', 'warn'); if (b.near === 'lure') return startAngler(z, p); b.told = ''; return dock(p, b.near); }
    if (m.a === 'leave') { if (!b.dock) return; if (port) place(p, port); b.dock = ''; b.near = ''; b.safe = now + 3; pub(p); if (port && Math.random() < 0.5) bark(p, 'cast', 30); return tell(p, { a: 'free' }); } if (m.a === 'ashore') { if (port) ashore(p); return; }
    if (m.a === 'pick' && has(ODD_SKY, b.dock)) return choose(p, b.dock, int(m.n, 0, 5)); if (m.a === 'end' && b.won && ['out', 'keep', 'bell'].includes(m.k) && !s.end) { s.end = m.k; if (m.k === 'keep') s.cl = CLOTH.length; b.won = 0; count(p, 'ninth'); pub(p); return tellShip(p); }
    if (!port) return; const no = (t) => p.note(t, 'warn'), T = s.t; if (m.a === 'buy' || m.a === 'sell') { const g = typeof m.g === 'string' && has(GOODS, m.g) ? m.g : '', side = m.a === 'buy' ? 'b' : 's'; if (!g) return; let n = int(m.n, 1, 99); if (side === 'b') { if (!sells(port, g)) return; n = Math.min(n, b.S.hold - load(s)); if (n < 1) return no('The hold is full.'); while (n > 1 && priceOf(s, port, g, 'b', n) > p.c.cr) n--; } else n = Math.min(n, s.cg[g] || 0); if (n < 1) return; const c = priceOf(s, port, g, side, n); if (side === 'b' && c > p.c.cr) return no('Not enough credits.');
      p.c.cr += side === 'b' ? -c : c; s.cg[g] = (s.cg[g] || 0) + (side === 'b' ? n : -n); if (!s.cg[g]) delete s.cg[g]; const k = `${port}:${g}:${side}`; s.mk[k] = [Math.min(0.8, push(s, k) + n * slip(s)), Date.now()]; if (side === 's') count(p, 'freight', n); p.me(); return tellShip(p, { did: side }); }
    if (m.a === 'fix') { const c = repairCost(s); if (c < 1) return; if (p.c.cr < c) return no('Not enough credits.'); p.c.cr -= c; b.hp = b.S.hp; p.me(); return tellShip(p, { did: 'fix' }); }
    if (m.a === 'fit' && typeof m.k === 'string' && has(FIT, m.k)) { const lv = s.f[m.k] || 0; if (lv >= FIT_MAX) return; const c = fitPrice(T, lv); if (p.c.cr < c) return no('Not enough credits.'); p.c.cr -= c; s.f[m.k] = lv + 1; refit(p); if (m.k === 'hull') b.hp = b.S.hp; p.me(); return tellShip(p, { did: 'fit' }); }
    if (m.a === 'ship') { const N = SHIPS[T + 1]; if (!N) return; if (p.c.cr < N.price) return no('Not enough credits.'); p.c.cr -= N.price; s.t = T + 1; s.f = {}; refit(p); b.hp = b.S.hp; count(p, 'shipT', s.t, true); p.me(); pub(p); return tellShip(p, { did: 'ship' }); }
    if (m.a === 'cloth') { const i = int(m.n, 0, CLOTH.length); if (i === s.cl || (i === CLOTH.length && s.end !== 'keep')) return; if (i && i < CLOTH.length) { if (p.c.cr < CLOTH_PRICE) return no('Not enough credits.'); p.c.cr -= CLOTH_PRICE; } s.cl = i; p.me(); pub(p); return tellShip(p, { did: 'cloth' }); } if (m.a === 'name') { s.nm = cleanName(m.m); pub(p); return tellShip(p, { did: 'name' }); }
    if (m.a === 'hire' && typeof m.k === 'string' && has(CREW, m.k)) { const C = CREW[m.k]; if (s.has.includes(m.k) || C.at !== port) return; if (p.c.cr < C.fee) return no('Not enough credits.'); p.c.cr -= C.fee; s.has.push(m.k); if (s.on.length < SHIPS[T].crew) s.on.push(m.k); refit(p); count(p, 'crew', s.has.length, true); p.me(); return tellShip(p, { did: 'hire' }); }
    if (m.a === 'berth' && typeof m.k === 'string' && s.has.includes(m.k)) { if (s.on.includes(m.k)) s.on = s.on.filter((q) => q !== m.k); else { if (s.on.length >= SHIPS[T].crew) return no('There is no bed left.'); s.on.push(m.k); } if (load(s) > shipStats(s).hold) return; refit(p); return tellShip(p, { did: 'berth' }); }
    if (m.a === 'job') { if (s.job) { if (m.drop) { s.job = null; return tellShip(p); } return no('One errand at a time.'); } const i = int(m.n, 0, 2), J = jobsAt(p, port)[i]; if (J.did) return; if (!s.dj || s.dj.d !== today()) s.dj = { d: today(), l: [] }; s.dj.l.push(port + i); s.job = { ...J, hurt: 0 }; return tellShip(p, { did: 'job' }); }
  },
};
