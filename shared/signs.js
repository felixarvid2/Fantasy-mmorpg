// The one thing that only this boss does. Three times in a fight it stops hitting, says what it is up to, and plays by a rule. Whoever sees
// through it throws the boss off its balance: for a few seconds it does nothing, and every blow hurts it more.
import { walkable } from './maps.js';

const D = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), R = (a, b) => a + Math.random() * (b - a), r1 = (v) => Math.round(v * 100) / 100;
let count = () => {}; export const useSignCount = (f) => { count = f; };
export const AT = [0.78, 0.5, 0.24], DAZE = 5; // how much is left of it when it does it, and how long it is off its balance

// ---- the twelve kinds of trick, and the rule of each
export const TRICKS = {
  shelter: { rule: 'Get into a green circle', run(k) { const L = k.spots(3, 3.4, 6.4), T = 3.6; L.forEach(([x, y], i) => k.mark(`h${i}`, x, y, 1.7, 'green', { m: 'here', ms: T * 1000 })); k.last(T); return k.after(T, () => { let bad = 0; k.boom(k.m.x, k.m.y, 9, 7); for (const e of k.foes()) if (!L.some(([x, y]) => Math.hypot(e.x - x, e.y - y) < 1.95)) bad += k.burn(e, 0.42); return !bad; }); } },
  still: { rule: 'Stand still while the ring is red', run(k) { let n = 0, red = false, at = k.now() + 1.7, bad = 0; const was = new Map(), ring = () => k.mark('eye', k.m.x, k.m.y, 2.4, red ? 'red' : 'green', { i: k.m.id, m: red ? 'STILL!' : 'move', ms: 4000 }); k.last(9.6); ring(); return (dt, now) => {
    if (now > at) { if (red && ++n === 3) return !bad; red = !red; at = now + (red ? 1.5 : R(1.4, 2.1)); was.clear(); ring(); if (red) { k.say(k.S.shout); was.t = now + 0.45; } }
    if (red && now > was.t) for (const e of k.foes()) { const q = was.get(e); if (!q) was.set(e, [e.x, e.y]); else if (q.length === 2 && Math.hypot(e.x - q[0], e.y - q[1]) > 0.3) { q.push(1); k.boom(e.x, e.y, 1.2, 1); bad += k.burn(e, 0.24); } } }; } },
  bomb: { rule: 'If you carry it, take it back to its owner', run(k) { const v = k.pick(); if (!v) return () => false; const T = 5.2; k.mark('bm', v.x, v.y, 2.8, 'red', { i: v.id, m: 'yours!', ms: T * 1000, tick: 1 }); k.last(T); return k.after(T, () => { if (v.gone || v.dead || v.z !== k.m.z) return false; if (D(v, k.m) < 3.6) { k.boom(k.m.x, k.m.y, 3, 4); k.hurtBoss(v, 0.03); return true; } k.boom(v.x, v.y, 2.8, 4); for (const e of k.foes()) if (D(e, v) < 3) k.burn(e, 0.36); return false; }); } },
  orbs: { rule: 'Catch the lights before they reach it', run(k) { const T = 7.5, L = k.spots(5, 7, 9, 2.6).map(([x, y], i) => ({ x, y, x0: x, y0: y, i, t0: k.now() + i * 0.35, on: 1 })); let got = 0; for (const o of L) k.mark(`o${o.i}`, o.x, o.y, 0.8, 'gold', { to: [r1(k.m.x), r1(k.m.y)], d: Math.round(o.i * 350), ms: T * 1000 }); k.last(T + 1.4); return (dt, now) => {
    for (const o of L) if (o.on) { const q = Math.max(0, Math.min(1, (now - o.t0) / T)); o.x = o.x0 + (k.m.x - o.x0) * q; o.y = o.y0 + (k.m.y - o.y0) * q; if (k.foes().some((e) => Math.hypot(e.x - o.x, e.y - o.y) < 1.25)) { o.on = 0; got++; k.unmark(`o${o.i}`); k.fx('gather', o.x, o.y); } else if (q >= 0.93) { o.on = 0; k.unmark(`o${o.i}`); k.heal(0.02); } }
    if (L.every((o) => !o.on)) return got >= 4; }; } },
  hand: { rule: 'Walk round with the hand, and stay ahead of it', run(k) { const T = 7, v = k.pick() || k.m, s = Math.random() < 0.5 ? 1 : -1, a0 = Math.atan2(v.y - k.m.y, v.x - k.m.x) + Math.PI, t0 = k.now() + 1.2, w = (s * Math.PI * 2.2) / T, hit = new Map(); let bad = 0, n = 0; k.last(T + 1.2); for (let i = 0; i < 2; i++) k.line(k.m.x, k.m.y, a0, 9, 0.8, 1.2); return (dt, now) => {
    const a = a0 + w * Math.max(0, now - t0); if (now - t0 > n * 0.2 - 0.7) { const q = n++ * 0.2; if (q < T) k.line(k.m.x, k.m.y, a0 + w * q, 9, 0.75, 0.7, 1); } if (now < t0) return undefined; if (now > t0 + T) return bad < 1; for (const e of k.foes()) if (now > (hit.get(e) || 0) && k.inLine(e, k.m.x, k.m.y, a, 9, 0.8)) { hit.set(e, now + 1.2); bad += k.burn(e, 0.2); } }; } },
  wall: { rule: 'Three waves. Run to the gap in each of them', run(k) { const L = []; let bad = 0; const t0 = k.now(), dir = Math.floor(R(0, 4)) * (Math.PI / 2); for (let i = 0; i < 3; i++) { const a = dir + (i % 2 ? Math.PI : 0), g = R(-4, 4); for (let r = 0; r < 8; r++) L.push({ t: t0 + 0.2 + i * 2.9 + r * 0.26, a, g, u: -8 + r * 2.2 }); } L.sort((a, b) => a.t - b.t); let i = 0; const Q = []; k.last(10); return (dt, now) => {
    while (i < L.length && L[i].t <= now) { const w = L[i++], c = Math.cos(w.a), s = Math.sin(w.a), p = w.a + Math.PI / 2, at = (v) => [k.m.x + c * w.u - s * v, k.m.y + s * w.u + c * v], A = at(-8), B = at(w.g + 1.7); k.line(A[0], A[1], p, w.g - 1.7 + 8, 1, 1.05, i > 1 ? 1 : 0); k.line(B[0], B[1], p, 8 - w.g - 1.7, 1, 1.05, 1); Q.push({ ...w, t: now + 1.05 }); }
    while (Q.length && Q[0].t <= now) { const w = Q.shift(), c = Math.cos(w.a), s = Math.sin(w.a); for (const v of [-6, -3, 0, 3, 6]) if (Math.abs(v - w.g) > 2) k.fx('slam', k.m.x + c * w.u - s * v, k.m.y + s * w.u + c * v, 1); for (const e of k.foes()) { const dx = e.x - k.m.x, dy = e.y - k.m.y, u = dx * c + dy * s, v = -dx * s + dy * c; if (Math.abs(u - w.u) < 1.05 && Math.abs(v) < 8 && Math.abs(v - w.g) > 1.75) bad += k.burn(e, 0.2); } }
    if (i >= L.length && !Q.length) return !bad; }; } },
  sides: { rule: 'It strikes on the side that it says', run: (k) => sides(k, false) },
  liar: { rule: 'It is lying. Go to the side that it says', run: (k) => sides(k, true) },
  catch: { rule: 'Be in the gold circle when it lands', run(k) { let n = 0, bad = 0, at = 0, c = null; k.last(9.6); return (dt, now) => { if (c && now < at) return undefined; if (c) { k.boom(c[0], c[1], 1.8, 1); if (!k.foes().some((e) => Math.hypot(e.x - c[0], e.y - c[1]) < 2)) { bad++; k.boom(k.m.x, k.m.y, 6, 5); for (const e of k.foes()) k.burn(e, 0.26); } if (++n === 3) return !bad; } const v = k.pick() || k.m; for (let i = 0; i < 20; i++) { c = k.spots(1, 2.6, 7)[0]; const d = Math.hypot(c[0] - v.x, c[1] - v.y); if (d > 2.8 && d < 7) break; } at = now + 3; k.mark('ct', c[0], c[1], 1.8, 'gold', { m: `${n + 1}`, ms: 3000, tick: 1 }); }; } },
  guards: { rule: 'Get rid of its helpers. Quickly', run(k) { const kind = k.m.M.adds && k.m.M.adds[0]; if (!kind) return () => false; const T = 18, L = k.spots(3, 3, 5.5).map(([x, y]) => { const e = k.m.z.spawnMob(kind, x, y, { lvl: k.m.level, once: true, tgt: k.m.tgt }); e.hp = e.hpMax = Math.max(1, Math.floor(e.hpMax * 0.4)); e.helper = 1; k.m.z.near(e, { t: 'hp', i: e.id, hp: e.hp, mx: e.hpMax }); return e; }), t1 = k.now() + T; k.m.guard = t1; k.last(T); return (dt, now) => { const left = L.filter((e) => !e.dead && !e.gone && e.hp > 0); if (!left.length) { k.m.guard = 0; return true; } if (now > t1) { k.m.guard = 0; k.heal(0.04); return false; } }; } },
  echo: { rule: 'Three circles light up. Stand in them, in the same order', run(k) { const o = R(0, 1.5), L = [0, 1, 2, 3].map((i) => { const a = o + i * 1.5708; return [k.m.x + Math.cos(a) * 3.6, k.m.y + Math.sin(a) * 3.6]; }), O = [0, 1, 2, 3].sort(() => Math.random() - 0.5).slice(0, 3), t0 = k.now() + 0.5; let s = 0, bad = 0; L.forEach(([x, y], i) => k.mark(`e${i}`, x, y, 1.9, 'white', { ms: 14000 })); k.last(11.4); return (dt, now) => {
    if (s < 3) { if (now > t0 + s) { const [x, y] = L[O[s]]; k.mark('ec', x, y, 1.9, 'gold', { m: `${s + 1}`, ms: 850 }); k.fx('note', x, y, s + 1); s++; } return undefined; }
    if (now > t0 + 3.4 + (s - 2) * 2.4) { const [x, y] = L[O[s - 3]]; k.boom(k.m.x, k.m.y, 6, 5); k.mark('ec', x, y, 1.9, 'green', { ms: 600 }); for (const e of k.foes()) if (Math.hypot(e.x - x, e.y - y) > 2.1) bad += k.burn(e, 0.24); if (++s === 6) return !bad; } }; } },
  chase: { rule: 'Do not stand anywhere for long', run(k) { const T = 7.5, t0 = k.now(), Q = [], hit = new Map(); let n = 0, bad = 0; k.last(T + 1); return (dt, now) => { if (now > t0 + n * 0.5 && n * 0.5 < T) { n++; for (const e of k.foes()) { k.circle(e.x, e.y, 1.35, 1); Q.push([now + 1, r1(e.x), r1(e.y)]); } } while (Q.length && Q[0][0] <= now) { const [, x, y] = Q.shift(); k.fx('slam', x, y, 1.35); for (const e of k.foes()) if (Math.hypot(e.x - x, e.y - y) < 1.4 && now > (hit.get(e) || 0)) { hit.set(e, now + 1.2); bad += k.burn(e, 0.13); } } if (now > t0 + T + 1) return bad < 2; }; } },
  pull: { rule: 'Get out of the ring before it closes', run(k) { const T = 3.6; k.mark('pl', k.m.x, k.m.y, 7, 'violet', { i: k.m.id, m: 'out!', ms: T * 1000, tick: 1 }); k.last(T); return k.after(T, () => { let bad = 0; k.boom(k.m.x, k.m.y, 6, 6); for (const e of k.foes()) if (D(e, k.m) < 7.1) { bad += k.burn(e, 0.32); if (e.k === 'p' && !e.dead) { const a = Math.atan2(e.y - k.m.y, e.x - k.m.x), x = k.m.x + Math.cos(a) * 1.6, y = k.m.y + Math.sin(a) * 1.6; if (walkable(k.m.z.m, x, y)) k.w.warpTo(e, x, y); } } return !bad; }); } },
};
function sides(k, lie) {
  let n = 0, bad = 0, at = k.now() + 0.6, S = 0; const [A, B] = k.S.words || ['LEFT!', 'RIGHT!']; k.last(8.8);
  return (dt, now) => {
    if (now < at) { if (S && !S.t && at - now < 0.9) { S.t = 1; for (const [a, b] of S.at) k.circle(a, b, 2.9, 0.9); } return undefined; }
    if (S) { for (const [a, b] of S.at) k.fx('slam', a, b, 2.9); for (const e of k.foes()) { const s = e.x - e.y - (k.m.x - k.m.y); if (s * S.s > 0) bad += k.burn(e, 0.26); } if (++n === 3) return !bad; }
    const s = Math.random() < 0.5 ? -1 : 1, hit = lie ? -s : s; S = { s: hit, at: [[2.4, -2.4], [5.6, -1], [1, -5.6], [5.4, -5.4], [2.2, 2], [-2, -2.2]].map(([a, b]) => [k.m.x + a * hit, k.m.y + b * hit]) }; k.say(s < 0 ? A : B); at = now + 2.6;
  };
}

// ---- who does what, and what they call it
const T = (kind, name, shout, words) => ({ kind, name, shout, words });
export const SIGNS = {
  thunderhead: [T('shelter', 'Without an Umbrella', 'IS IT TUESDAY YET?')], tidemaw: [T('wall', 'The Long Wave', 'The tide comes in. The tide comes in. The tide comes in.')], bramble: [T('chase', 'Roots Everywhere', 'You are standing on me.')],
  tenpastnine: [T('sides', 'Mind the Doors', 'This train divides here!', ['DOORS ON THE LEFT!', 'DOORS ON THE RIGHT!'])], lumora: [T('orbs', 'Moths to the Lamp', 'Come closer, little ones...')], mothergulp: [T('pull', 'A Deep Breath', 'Hhhhhhhhhhhhh...')], basso: [T('echo', 'Three Notes', 'After me, please.')],
  queenbee: [T('guards', 'For the Queen', 'GUARDS!')], sandmaw: [T('still', 'It Hears Footsteps', '...Who is there?')], orrery: [T('hand', 'The Second Hand', 'Tick.')], nineforty: [T('catch', 'All Aboard', 'All aboard! ALL of you!')], grimbuck: [T('bomb', 'A Present for You', 'Ho. Ho. Ho. Do not open it yet.')],
  warden: [T('catch', 'Authorised Personnel', 'STAND ON THE PLATE.')], drownedmoon: [T('pull', 'The Pull', 'Everything comes to me in the end.')], rootfather: [T('guards', 'Seedlings', 'Children. Say hello.')], aurorawyrm: [T('shelter', 'Whiteout', '(It takes a very deep breath.)')], fullstop: [T('liar', 'It Never Means What It Says', 'I am telling the truth.', ['THE LEFT ONE.', 'THE RIGHT ONE.'])],
  manekitron: [T('echo', 'Beckoning', 'Lucky, lucky, lucky!')], windrose: [T('wall', 'Crosswind', 'Hold on to your hats!')], vulkar: [T('chase', 'The Floor Is Lava', 'THE FLOOR IS MINE.')], pumpkinregent: [T('bomb', 'Trick or Treat', 'Trick! ...Or treat?')], nhalzur: [T('orbs', 'It Is Hungry', 'Light. Give me light.'), T('shelter', 'No Sky', 'Look up.')],
  exmachina: [T('catch', 'Everybody on Stage', 'EVERYBODY ON! TAKE A BOW!'), T('still', 'The Tableau', 'AND HOLD IT. HOLD IT. LOVELY.')],
  fathom: [T('pull', 'The Plug Is Out', 'NOT THE PLUG!'), T('still', 'He Is Not Dressed', 'NOBODY LOOK! NOBODY MOVE!')],
  forbest: [T('still', 'Mind the China', 'NOBODY. MOVE.'), T('guards', 'The Second-Best Cups', 'They have been waiting as well!')], quetzalcoil: [T('hand', 'One Long Coil', 'Round, and round, and round.'), T('guards', 'The Percussion Section', 'Louder!')], oneiros: [T('still', 'Do Not Wake It', 'Zzz... hm?'), T('echo', 'The Same Dream Again', 'We have been here before.')], autopilot: [T('catch', 'Assume the Position', 'PLEASE PROCEED TO THE MARKED AREA.'), T('sides', 'Evasive Action', 'BANKING.', ['BANKING LEFT.', 'BANKING RIGHT.'])],
  birthday: [T('orbs', 'Blow Out the Candles', 'Make a wish!'), T('bomb', 'Pass the Parcel', 'The music has stopped!')], doorman: [T('liar', 'The Wrong Door', 'Certainly, sir. This way.', ['ON THE LEFT, SIR.', 'ON THE RIGHT, SIR.']), T('pull', 'A Word in Private', 'Could I have a word?')], undertow: [T('wall', 'Three Old Waves', 'One for each of us.'), T('pull', 'The Undertow', 'It is not far down.')],
  twelve: [T('hand', 'The Minute Hand', 'It is nearly time.'), T('echo', 'Three Strokes', 'BONG.')], monday: [T('chase', 'No Rest', 'Are you BUSY?'), T('catch', 'A Short Meeting', 'This will only take a minute.')], shush: [T('still', 'Not a Sound', 'Shh.'), T('shelter', 'Quiet Please', 'SHHHHHHHH.')], nevermind: [T('liar', 'It Does Not Matter', 'It does not matter.', ['LEFT. OR NOT.', 'RIGHT. OR NOT.']), T('orbs', 'What You Were Going to Say', 'What were you going to say?'), T('still', 'Nobody Is Looking', 'There is nobody here.')],
};
export const signsOf = (id) => (SIGNS[id] || []).map((s) => ({ ...s, rule: TRICKS[s.kind].rule }));

// ---- the fight
function kit(w, m, S) {
  const z = m.z, own = `${m.id}`, ease = m.level < 16 ? 0.6 : m.level < 30 ? 0.75 : m.level < 55 ? 0.9 : 1, el = m.M.slam ? m.M.slam.el : m.el, k = {
    w, m, S, ids: new Set(), now: () => w.now, foes: () => [...z.players].filter((e) => !e.dead && !e.gone && D(e, m) < 15 && w.hostile(m, e)),
    pick() { const L = k.foes().filter((e) => !e.bot && !e.hidden); return L.includes(m.tgt) && Math.random() < 0.6 ? m.tgt : L[Math.floor(Math.random() * L.length)] || k.foes()[0]; },
    spots(n, a, b, gap = 3.4) { const L = []; for (let i = 0; i < 160 && L.length < n; i++) { const t = R(0, 6.283), r = R(a, b), x = m.x + Math.cos(t) * r, y = m.y + Math.sin(t) * r; if (walkable(z.m, x, y) && (i > 110 || (walkable(z.m, x + 0.6, y) && walkable(z.m, x - 0.6, y) && L.every((q) => Math.hypot(q[0] - x, q[1] - y) > gap)))) L.push([r1(x), r1(y)]); } while (L.length < n) L.push([r1(m.x + R(-1, 1)), r1(m.y + R(-1, 1))]); return L; },
    mark(id, x, y, r, c, o = {}) { k.ids.add(id); z.at(m.x, m.y, { t: 'mk', id: `s${own}${id}`, x: r1(x), y: r1(y), r, c, ...o }); }, unmark(id) { k.ids.delete(id); z.at(m.x, m.y, { t: 'mk', id: `s${own}${id}` }); }, clear() { for (const id of [...k.ids]) k.unmark(id); },
    say(t) { z.at(m.x, m.y, { t: 'say', i: m.id, m: t }); }, last(sec) { k.ms = Math.round(sec * 1000); }, after(sec, f) { const at = w.now + sec; return (dt, now) => (now >= at ? f() : undefined); },
    line(x, y, a, len, wd, warn, soft) { if (len > 0.5) z.at(m.x, m.y, { t: 'tg', x: r1(x), y: r1(y), r: r1(len), a: r1(a), w: wd, ms: warn * 1000, el, ...(soft ? { s: 1 } : {}) }); }, circle(x, y, r, warn) { z.at(m.x, m.y, { t: 'tg', x: r1(x), y: r1(y), r, ms: warn * 1000, el, s: 1 }); },
    fx(kind, x, y, r = 1.4) { z.at(m.x, m.y, { t: 'fx', k: kind === 'slam' ? 'slam' : 'sign', s: kind, i: m.id, b: 0, el, x: r1(x), y: r1(y), r }); }, boom(x, y, r, n) { if (r > 4) { k.fx('blast', x, y, r); return; } k.fx('slam', x, y, r); void n; },
    inLine: (e, x, y, a, len, wd) => { const dx = e.x - x, dy = e.y - y, u = dx * Math.cos(a) + dy * Math.sin(a), v = -dx * Math.sin(a) + dy * Math.cos(a); return u > 0.3 && u < len && Math.abs(v) < wd; },
    burn(e, pct) { w.hurt(m, e, Math.max(1, Math.round(e.hpMax * pct * ease)), true); return e.bot ? 0 : 1; }, heal(q) { if (m.dead || m.hp <= 0) return; m.hp = Math.min(m.hpMax, m.hp + m.hpMax * q); z.near(m, { t: 'hp', i: m.id, hp: Math.ceil(m.hp) }); }, hurtBoss(v, q) { if (m.hp > m.hpMax * q * 1.5) w.hurt(v, m, Math.round(m.hpMax * q), true); },
  }; return k;
}
export function signOff(m) { if (m.sig) { m.sig.k.clear(); m.sig = null; m.guard = 0; m.z.at(m.x, m.y, { t: 'sig', i: m.id, s: 'off' }); } if (m.daze) { m.daze = 0; m.soft = 0; } }
export function startSign(w, m, n = m.sgn || 0) {
  const L = SIGNS[m.mob]; if (!L || m.sig) return null; const S = L[n % L.length], X = TRICKS[S.kind], k = kit(w, m, S); w.halt(m); m.sig = { k, S, tick: X.run(k) }; k.say(S.shout); m.z.at(m.x, m.y, { t: 'sig', i: m.id, s: 'on', n: S.name, m: X.rule, ms: k.ms || 6000 }); return m.sig;
}
// true as long as the boss has got something better to do than to fight
export function signTick(w, m, dt, now) {
  if (m.daze) { if (now < m.daze) return true; m.daze = 0; m.soft = 0; m.nextSlam = now + 1.5; m.z.at(m.x, m.y, { t: 'sig', i: m.id, s: 'off' }); return false; }
  if (m.sig) {
    const { k, tick } = m.sig; if (!k.foes().length) { signOff(m); return false; } const v = tick(dt, now); if (v === undefined || !m.sig) return !!m.sig; k.clear(); m.sig = null; m.wind = false; m.nextSlam = now + 2.4; m.sgAt = now + 9;
    if (v) { m.daze = now + DAZE; m.soft = 1; w.halt(m); for (const p of k.foes()) if (!p.bot) count(p, 'tricks'); } m.z.at(m.x, m.y, { t: 'sig', i: m.id, s: v ? 'ok' : 'miss', ms: v ? DAZE * 1000 : 1800 }); return !!v;
  }
  if (!SIGNS[m.mob] || m.z.stage || m.rift || !m.tgt || m.wind || m.back || now < (m.sgAt || 0) || m.hp > m.hpMax * AT[m.sgn || 0] || (m.sgn || 0) >= AT.length || D(m, m.tgt) > 11) return false;
  startSign(w, m); m.sgn = (m.sgn || 0) + 1; return true;
}
