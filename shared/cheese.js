// The Cheese War: five against five, one road, and one very large cheese. Upper Nettle and Lower Nettle have been fighting about it since 1821.
// Whoever stands round the cheese rolls it towards the other village. Empty places are filled by villagers, who are computer-run and take it very seriously.
import { WAR, SIDES, MID, at } from './cheesefield.js';
import { walkable } from './maps.js';
import { mobXp } from './formulas.js';
import { LINE_IDS } from './classes.js';
import { count, sendExt } from './systems.js';
import { pace } from './duel.js';

export { WAR, SIDES, MID, at } from './cheesefield.js';

// ---- people. They are as good as you are, and they have had longer to be angry
const VILLAGE = [['Aunt Berta', 'Cousin Pim', 'Young Osgar', 'The Vicar', 'Big Olga', 'Mr. Tibbs', 'Nan Hobble', 'Uncle Fred'], ['Aunt Bertha', 'Cousin Pam', 'Old Osgar', 'The Other Vicar', 'Small Olga', 'Mrs. Tibbs', 'Gran Hobble', 'Uncle Ferd']];
const YELL = ['For UPPER!', 'For LOWER!'], ROLL = ['It is moving! It is MOVING!', 'Lift with the knees!', 'Heave!', 'It smells of VICTORY!', 'Mind the rind!', 'Who had garlic?'], FELL = ['My hip!', 'Tell my goose I loved her.', 'I was only holding the coats!', 'Same time next year.', 'Not the good apron!'], HIT = ['That is for 1821!', 'That is for the fence!', 'You still have got our ladder!', 'Your jam is RUNNY!', 'We are the SAME height!'];
export const MAGDA = {
  open: ['Welcome to the four hundred and seventh Cheese War! I am Old Magda, and I have seen three hundred of them. It felt like that.', 'A lovely day for it! The cheese is from March. Do not stand behind it.', 'Both teams are shaking hands. Oh. No. That was not a handshake.'],
  go: ['And they are OFF!', 'The cheese is free! May the higher village win!'], push: ['%s has got it moving!', 'Look at it roll! %s is singing.', '%s has found its knees!'], hold: ['Nobody gives a centimetre!', 'They are all leaning on it. It is confused.', 'This is what I come for!'], half: ['%s is halfway to the other side\'s cellar!', 'They can smell it in the kitchen now! %s is coming!'], near: ['It is ON THE DOORSTEP! %s only has to say please!', 'Somebody hold the cellar door! No, from the INSIDE!'],
  tea: ['TEA! Everybody stop! There are rules!'], teaoff: ['Cups down! As you were!'], geese: ['GEESE! Mind the geese!', 'The geese are coming through! They are not on anybody\'s side!'], hill: ['The field has tilted! %s is suddenly the LOWER village!', 'Oh, it is one of those days. The ground has changed its mind!'], over: ['Time is up, but somebody is still touching the cheese! House rules: play on!'], fell: ['%s is down! And up again in a moment. That is the wonderful thing.', '%s is having a little lie-down.'], king: ['%s cannot be stopped! Has anybody tried asking?', 'Who IS %s? Who let them in?'],
};
const one = (l) => l[Math.floor(Math.random() * l.length)], clamp = (v, a, b) => Math.max(a, Math.min(b, v)), far = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), r2 = (v) => Math.round(v * 100) / 100;
export const MODS = { mustard: { atkp: 30, matkp: 30 }, cowbell: { movep: 28, aspdp: 10 } };
const PICKS = { cw_mustard: 'Mustard', cw_bell: 'A cowbell', cw_cracker: 'Crackers', cw_fondue: 'Fondue' }, SPOTS = [[-11.5, -7.5], [11.5, 7.5], [0, 7.5], [0, -7.5], [-11.5, 7.5], [11.5, -7.5]];

const own = (e) => (e.k === 's' ? e.owner : e), humans = (W) => [...W.z.players].filter((p) => !p.bot && !p.gone), all = (W, m) => { for (const p of W.z.players) if (!p.bot) p.send({ t: 'cw', ...m }); };
export const sideOf = (W, p) => (W.team[0].includes(p) ? 0 : W.team[1].includes(p) ? 1 : -1);
const say = (W, k, who) => { const now = W.z.w.now; if (now - (W.said || -9) < 4 && !['go', 'tea', 'teaoff', 'geese', 'hill', 'over'].includes(k)) return; W.said = now; all(W, { s: 'say', m: one(MAGDA[k]).replace('%s', who || '') }); };
export function warHostile(a, b) { const W = a.z.war, x = own(a), y = own(b); if (x.k !== 'p' || y.k !== 'p') return null; const i = sideOf(W, x), j = sideOf(W, y); return W.s === 'on' && !(W.tea > a.z.w.now) && i >= 0 && j >= 0 && i !== j && !y.dead && !b.hidden && !(y.grace > a.z.w.now); }
const young = (W) => clamp((60 - W.lv) / 48, 0, 1); // beginners hit softly and miss often, so their cheese is a lighter one
const PACE = 22, STURDY = { vanguard: 0.6, tinker: 0.6, shade: 0.68, acolyte: 0.78, changer: 0.72 }, BITE = { tinker: 1.5, vanguard: 1.15, acolyte: 1.1, minstrel: 0.9, arcanist: 0.9, gunner: 0.92, changer: 1.1 }; // seconds for one to bring down another, and who has to stand closest to it
export const warAllies = (p) => p.z.war.team[Math.max(0, sideOf(p.z.war, p))].filter((q) => q.z === p.z && !q.dead && far(p, q) < 16);
export function warScale(a, b) { const W = a.z.war, x = own(a), k = `${x.id}:${b.id}`, now = a.z.w.now; let q = W.even.get(k); if (!q || q[1] < now) W.even.set(k, q = [pace(x, b, PACE - 6 * young(W)) * (STURDY[b.c && b.c.line] || 1) * (BITE[x.c.line] || 1), now + 20]); return q[0] * (a.k === 's' ? 0.45 : 1); }

// ---- opening and closing
const board = (W) => W.team.map((T) => T.map((p) => ({ i: p.id, n: p.c.name, l: p.c.line, b: p.bot ? 1 : 0, ...W.st.get(p) })));
export const warState = (W, p) => ({ t: 'cw', s: 'state', ph: W.s, me: sideOf(W, p), x: r2(W.x), v: W.v, ms: Math.max(0, Math.round((W.t - W.z.w.now) * 1000)), cheese: W.cheese.id, tm: W.team.map((T) => T.map((q) => q.id)) });
const tellAll = (W) => { for (const p of humans(W)) p.send(warState(W, p)); };
const home = (W, i) => W.z.freeSpot(...at(i ? 27 : -27, 0), 2.2);
const blank = () => ({ k: 0, d: 0, push: 0, dmg: 0 });
function villager(W, i) {
  const w = W.z.w, used = W.team[i].map((p) => p.c.name), base = VILLAGE[i].filter((n) => !used.includes(n)), n0 = one(base); let n = n0; for (let k = 2; w.players.has(n.toLowerCase()); k++) n = `${n0} the ${k === 2 ? 'Second' : k === 3 ? 'Third' : `${k}th`}`; const have = W.team[i].map((p) => p.c.line), need = !have.includes('acolyte') ? 'acolyte' : !have.some((l) => l === 'vanguard' || l === 'tinker') ? 'vanguard' : null, line = need || one(LINE_IDS.filter((l) => !have.includes(l)));
  const p = w.recruit({ name: n, line, level: W.lv, z: W.z, at: home(W, i), hat: i ? 'cos_nettle1' : 'cos_nettle0' }); join(W, p, i); return p;
}
function join(W, p, i) { W.team[i].push(p); W.st.set(p, blank()); }
export function startWar(w, folk, o = {}) {
  const z = w.addInstance(`cheese#${w.nextId()}`, 'cheese', true), W = z.war = { z, s: 'count', t: w.now + WAR.count, x: 0, v: 0, team: [[], []], st: new Map(), even: new Map(), picks: SPOTS.map((q, i) => ({ q, t: w.now + WAR.count + 8 + i * 5, e: null })), out: new Map(), born: w.now, tea: 0, hill: 0, geese: [], lv: Math.max(WAR.lv, Math.round(folk.reduce((n, p) => n + p.c.level, 0) / folk.length)), far: [0, 0], said: -9, ...o };
  const [cx, cy] = at(0, 0); W.cheese = z.add({ id: w.nextId(), k: 'g', st1: 1, s: 'cw_c0', x: cx, y: cy }); (w.wars = w.wars || new Set()).add(W); crowd(W);
  const sets = [...new Map(folk.map((p) => [p.party || p, folk.filter((q) => (p.party ? q.party === p.party : q === p))])).values()].sort((a, b) => b.length - a.length); let first = Math.random() < 0.5 ? 0 : 1; for (const S of sets) for (const p of S) { let i = W.team[0].length === W.team[1].length ? first : W.team[0].length < W.team[1].length ? 0 : 1; if (S.length > 1 && S !== sets[0]) i = W.team[1].length < WAR.team ? 1 : 0; else if (S.length > 1) i = 0; if (W.team[i].length >= WAR.team) i = 1 - i; if (p.homeBack == null || !p.z.inst) p.homeBack = { map: p.z.map, x: p.x, y: p.y }; join(W, p, i); p.cwas = [p.hp, p.sp]; }
  for (const i of [0, 1]) while (W.team[i].length < WAR.team) villager(W, i);
  for (const i of [0, 1]) for (const p of W.team[i]) if (!p.bot) { if (p.sit) p.setSit(false); p.endTrade(); p.enter(z, ...home(W, i)); p.hp = p.hpMax; p.sp = p.D.spMax; p.meHp(); }
  tellAll(W); say(W, 'open'); return W;
}
const CROWD = ['vl_baker', 'vl_corm', 'vl_thistle', 'vl_thorn', 'vl_thrum', 'vl_koll', 'vl_tansy', 'vl_quell'];
function crowd(W) { const z = W.z, folk = (o, a, b) => { const [x, y] = at(a, b); return z.add({ id: z.w.nextId(), k: 'n', actor: 1, st: {}, hp: 1, hpMax: 1, speed: 2, x, y, d: b < 0 ? 1 : 5, ...o }); }; W.crowd = CROWD.map((s, i) => folk({ sprite: s, name: '', mute: 1 }, (i < 4 ? -13.6 : 9.4) + (i % 4) * 1.4, -9.2 + (i % 2) * 0.5)); W.magda = folk({ sprite: 'cw_magda', name: 'Old Magda' }, 4.4, -4.6); }
const bubble = (W, e, m) => W.z.near(e, { t: 'sc', a: 'bub', i: e.id, m, s: 2 + m.length * 0.05 }), shout = (p, l) => p.z.near(p, { t: 'say', i: p.id, m: one(l) });
export function warLeft(p) { // somebody goes home before the end
  const W = p.z && p.z.war; if (!W) return; const i = sideOf(W, p); if (i < 0) return; W.team[i] = W.team[i].filter((q) => q !== p); W.st.delete(p); W.out.delete(p); if (!p.bot && !p.gone && p.cwas) { p.hp = Math.max(1, Math.min(p.hpMax, p.cwas[0])); p.sp = Math.min(p.D.spMax, p.cwas[1]); p.dead = false; p.cwas = null; p.lastHit = -99; } if (W.s === 'end' || p.bot) return; if (![...W.team[0], ...W.team[1]].some((q) => !q.bot)) return shut(W); villager(W, i); tellAll(W);
}
function shut(W) { const z = W.z, w = z.w; if (W.shut) return; W.shut = true; W.s = 'end'; w.wars.delete(W); for (const p of [...z.players]) if (p.bot) w.leave(p); else goHome(p); if (w.zones[z.id] === z) w.dropInstance(z); }
const goHome = (p) => { const b = p.homeBack || { map: 'haven', x: 30.5, y: 36.5 }; if (p.dead) p.rise(1); p.enter(b.map, b.x, b.y); };
const plays = (S) => S.push > 6 || S.k > 0 || S.dmg > 0.5;
function finish(W, i, why) {
  const w = W.z.w; W.s = 'end'; W.t = w.now + 40; W.v = 0; W.won = i; for (const m of W.geese) W.z.remove(m); W.geese = []; const score = (p) => { const S = W.st.get(p); return S.k * 3 + S.push * 0.4 + S.dmg * 2; }, L = [...W.team[0], ...W.team[1]].sort((a, b) => score(b) - score(a)), best = L[0], b = board(W), long = clamp((w.now - W.born - WAR.count) / 120, 0.4, 1.25);
  for (const p of W.z.players) { w.halt(p); p.tgt = null; p.intent = null; p.castNow = null; if (p.dead) { p.rise(1); W.out.delete(p); } const mine = sideOf(W, p) === i; p.z.near(p, { t: 'em', i: p.id, e: mine ? 5 : 3 }); }
  for (const p of humans(W)) {
    const mine = sideOf(W, p) === i, S = W.st.get(p), x = p.c.x2, ok = plays(S); x.cw = x.cw || [0, 0]; x.cw[mine ? 0 : 1]++; let rind = 0, cr = 0; count(p, 'cheeseN'); if (mine) count(p, 'cheese'); if (S.k) count(p, 'cheeseK', S.k);
    if (ok) { rind = (mine ? 5 : 3) + (p === best ? 2 : 0); const l = p.c.level, k = (mine ? 46 : 32) * long; p.gain(mobXp(l) * k * w.xpRate, mobXp(l) * k * 0.8 * w.xpRate); cr = Math.round(l * (mine ? 26 : 16) * long); p.c.cr += cr; p.give({ id: 'rind', n: rind }); p.bag(); p.me(); }
    sendExt(p); p.send({ t: 'cw', s: 'end', won: i, me: mine ? 1 : 0, why, x: r2(W.x), b, best: best.id, rind, cr, rec: x.cw, ok: ok ? 1 : 0 });
  }
  W.z.at(W.cheese.x, W.cheese.y, { t: 'sc', a: 'fx', k: 'burst', x: W.cheese.x, y: W.cheese.y, c: 'gold', n: 60, z: 40 }); for (const c of W.crowd) W.z.near(c, { t: 'em', i: c.id, e: 5 });
}

// ---- a blow, and what comes of it
export function warFell(w, p, by) { // instead of dying
  const W = p.z.war, i = sideOf(W, p), S = W.st.get(p); p.dead = true; p.hp = 0; p.path = null; p.tgt = null; p.intent = null; p.castNow = null; for (const k in p.st) w.cure(p, k); p.buffs = {}; p.recompute(); p.hp = 0; for (const s of [...p.z.sums]) if (s.owner === p) p.z.remove(s, 1); if (S) S.d++;
  const q = by && own(by), Q = q && W.st.get(q); if (Q) { Q.k++; Q.run = (Q.run || 0) + 1; if (Q.run === 4) say(W, 'king', q.c.name); if (q.bot && Math.random() < 0.3) shout(q, HIT); } if (S) S.run = 0; if (Math.random() < 0.3) say(W, 'fell', p.c.name); if (p.bot && Math.random() < 0.5) shout(p, FELL);
  const lead = i ? -W.x : W.x, n = WAR.wait + (lead > 11 ? 3 : 0) + Math.round(clamp((w.now - W.t0) / 75, 0, 4)); W.out.set(p, w.now + n); p.z.near(p, { t: 'die', i: p.id }); p.meHp(); if (!p.bot) p.send({ t: 'cw', s: 'out', n, by: q ? q.c.name : '' }); all(W, { s: 'fell', i: p.id, by: q ? q.id : 0, a: q ? q.c.name : '', b: p.c.name });
}
export function warHurt(p, by, d) { const W = p.z.war, Q = by && W.st.get(own(by)); if (Q) Q.dmg += d / p.hpMax; }

// ---- ten times a second
export function tickWars(w, dt, now) {
  if (!w.wars) return; for (const W of [...w.wars]) {
    const z = W.z; if (!humans(W).length) { shut(W); continue; } w.crew(z);
    for (const [p, t] of [...W.out]) if (now >= t) { W.out.delete(p); if (p.gone || p.z !== z || !p.dead) continue; const i = sideOf(W, p); w.warpTo(p, ...home(W, i)); p.rise(1); p.sp = p.D.spMax; p.grace = now + 2; p.lastHit = -99; p.meHp(); if (!p.bot) p.send({ t: 'cw', s: 'back' }); }
    if (W.s === 'count') { for (const p of z.players) { const i = sideOf(W, p); if (i >= 0 && Math.abs(p.x - MID[0]) < 22) w.warpTo(p, ...home(W, i)); } if (now >= W.t) { W.s = 'on'; W.t = now + WAR.time; W.t0 = now; W.next = now + 45 + Math.random() * 20; W.deck = ['tea', 'geese', 'hill', 'geese'].sort(() => Math.random() - 0.5); tellAll(W); say(W, 'go'); for (const p of z.players) if (p.bot && Math.random() < 0.6) shout(p, [YELL[sideOf(W, p)]]); } continue; }
    if (W.s === 'end') { if (now > W.t) shut(W); continue; }
    roll(W, dt, now); if (W.s !== 'on') continue; const tick = Math.floor(now * 2) !== Math.floor((now - dt) * 2); if (tick) { picks(W, now); events(W, now); all(W, { s: 'at', x: r2(W.x), v: r2(W.v), n: W.n, ms: Math.round((W.t - now) * 1000), o: W.late ? 1 : 0 }); } geese(W, now);
  }
}
function roll(W, dt, now) {
  const z = W.z, C = W.cheese, n = [0, 0]; if (W.tea > now) { W.v = 0; W.n = n; return; }
  for (const i of [0, 1]) for (const p of W.team[i]) if (p.z === z && !p.dead && far(p, C) < WAR.reach) { n[i]++; W.st.get(p).push += dt; }
  const d = n[0] - n[1], both = n[0] && n[1]; const s = Math.sign(d) || (both ? (W.way || 0) * 0.45 : 0); if (d && s !== W.way) { W.way = s; W.go = 0; } W.go = Math.min(1, W.go + dt / 6); let v = !d ? s * 0.6 : s * Math.min(1.3, 0.55 + 0.22 * (Math.abs(d) - 1)) * (both ? 0.55 : 1) * (1 + W.go * 0.5) * (0.9 + 0.75 * young(W)); /* what rolls, rolls easier */ if (W.hill > now) v -= Math.sign(W.x || 1) * 0.42; W.v = v; W.n = n; const was = W.x; W.x = clamp(W.x + v * dt, -WAR.goal, WAR.goal); C.x = MID[0] + W.x;
  if (v) for (const p of z.players) if (!p.dead && Math.abs(p.y - C.y) < 1.15 && Math.abs(p.x - C.x) < 1.05 && Math.sign(p.x - C.x) === Math.sign(v)) { const y = C.y + (p.y >= C.y ? 1.7 : -1.7); if (walkable(z.m, p.x, y)) w0(W).warpTo(p, p.x, y); } // one does not stand in front of it
  const lead = W.x > 0 ? 0 : 1, a = Math.abs(W.x); for (const [k, m] of [['half', 11], ['near', 18]]) if (a > m && Math.abs(was) <= m) say(W, k, SIDES[lead].n); if (both && Math.random() < dt * 0.05) say(W, 'hold'); else if (d && !both && Math.random() < dt * 0.05) say(W, 'push', SIDES[d > 0 ? 0 : 1].n);
  if (Math.random() < dt * 0.12) { const L = [...z.players].filter((p) => p.bot && !p.dead && far(p, C) < WAR.reach); if (L.length) shout(one(L), v ? ROLL : HIT); }
  if (a >= WAR.goal) return finish(W, lead, 'home');
  if (now > W.t) { const behind = W.x > 0 ? n[1] : n[0]; if (!W.late && (behind || !W.x)) { W.late = now + WAR.over; W.t = W.late; say(W, 'over'); return; } if (!W.late || now >= W.late) finish(W, W.x === 0 ? one([0, 1]) : lead, 'time'); }
  else if (W.late && !(W.x > 0 ? n[1] : n[0])) finish(W, lead, 'time');
}
const w0 = (W) => W.z.w;
function picks(W, now) {
  const z = W.z, w = z.w; for (const P of W.picks) {
    if (!P.e) { if (now >= P.t) { const [x, y] = at(...P.q), s = one(Object.keys(PICKS)); P.e = z.add({ id: w.nextId(), k: 'g', st1: 1, s, x, y, label: PICKS[s], glow: 'gold' }); } continue; }
    const p = [...z.players].find((q) => !q.dead && far(q, P.e) < 1.1); if (!p) continue; const s = P.e.s, i = sideOf(W, p); z.remove(P.e, 1); P.e = null; P.t = now + 24 + Math.random() * 10; all(W, { s: 'pick', i: p.id, k: s, n: p.c.name });
    if (s === 'cw_mustard') p.buff('mustard', 14, MODS.mustard); else if (s === 'cw_cracker') p.heal(p.hpMax * 0.5); else if (s === 'cw_bell') { for (const q of W.team[i]) if (!q.dead) q.buff('cowbell', 9, MODS.cowbell); } else { const foes = W.team[1 - i].filter((q) => !q.dead && far(q, W.cheese) < 5.5); for (const q of foes) w.afflict(q, 'slow', 5, p); z.at(W.cheese.x, W.cheese.y, { t: 'sc', a: 'fx', k: 'boom', x: W.cheese.x, y: W.cheese.y, r: 4, c: 'gold', j: 3 }); }
  }
}
function events(W, now) {
  if (W.teaOn && now > W.tea) { W.teaOn = false; say(W, 'teaoff'); all(W, { s: 'ev', k: '' }); } if (now < W.next || W.late) return; const k = W.deck.shift(); if (!k) return; W.next = now + 48 + Math.random() * 25; const w = w0(W);
  if (k === 'tea') { W.tea = now + 8; W.teaOn = true; say(W, 'tea'); all(W, { s: 'ev', k: 'tea', ms: 8000 }); for (const p of W.z.players) { if (p.dead) continue; w.halt(p); p.tgt = null; p.intent = null; p.castNow = null; p.heal(p.hpMax * 0.35); if (p.bot) p.setSit(true); } }
  else if (k === 'hill') { if (Math.abs(W.x) < 2) { W.deck.push('hill'); W.next = now + 15; return; } W.hill = now + 14; say(W, 'hill', SIDES[W.x > 0 ? 0 : 1].n); all(W, { s: 'ev', k: 'hill', ms: 14000, d: -Math.sign(W.x) }); }
  else { const a = clamp(W.x + (Math.random() - 0.5) * 6, -18, 18); W.flock = { a, t: now + 2.6 }; say(W, 'geese'); all(W, { s: 'ev', k: 'geese', ms: 2600, x: r2(MID[0] + a), y: MID[1] }); }
}
function geese(W, now) {
  const z = W.z, w = z.w; if (W.flock && now >= W.flock.t) { const { a } = W.flock; W.flock = null; for (let i = 0; i < 7; i++) { const [x, y] = at(a + (i % 3) * 0.9 - 0.9, -8.6 - i * 0.55), g = z.add({ id: w.nextId(), k: 'n', actor: 1, st: {}, hp: 1, hpMax: 1, speed: 7.5, x, y, d: 3, mob: 'goose', name: '', mute: 1, hit: new Set() }); W.geese.push(g); w.walk(g, [[x, MID[1] + 8.8]]); } }
  for (const g of [...W.geese]) { w.step(g, 0.1); if (!g.path) { z.remove(g); W.geese.splice(W.geese.indexOf(g), 1); continue; } for (const p of z.players) if (!p.dead && !g.hit.has(p) && far(p, g) < 0.95 && !(p.grace > now)) { for (const q of W.geese) q.hit.add(p); w.afflict(p, 'stun', 1.4, null); p.hp = Math.max(1, p.hp - p.hpMax * 0.12); p.meHp(); if (p.bot) shout(p, ['GEESE!', 'It BIT me!', 'Honk yourself!']); } }
}

// ---- what a villager does
export function warThink(w, b, p, cast) {
  const W = p.z.war, i = sideOf(W, p), now = w.now; if (i < 0 || W.s === 'end') return; b.next = now + 0.35 + Math.random() * 0.4; if (p.dead) return; if (W.s === 'count') { if (!p.path && Math.random() < 0.1) { const [x, y] = home(W, i); p.recv({ t: 'move', x, y }); } return; } if (W.tea > now) return; if (p.sit) p.setSit(false);
  const C = W.cheese, foes = W.team[1 - i].filter((q) => !q.dead && !q.hidden && q.z === p.z && !(q.grace > now)), dF = (q) => far(p, q) + (q.hp / q.hpMax) * 3 + (far(q, C) > 5 ? 3 : 0);
  if (W.flock && Math.abs(p.x - MID[0] - W.flock.a) < 2 && b.wit > 0.4) return void p.recv({ t: 'move', x: p.x + (p.x - MID[0] > W.flock.a ? 2.5 : -2.5), y: p.y });
  b.wit ??= Math.random(); const near = foes.filter((q) => far(p, q) < 8).sort((x, y) => dF(x) - dF(y))[0], on = far(p, C) < WAR.reach - 0.4, mates = W.team[i].filter((q) => q !== p && !q.dead && far(q, C) < WAR.reach).length;
  const snack = W.picks.find((P) => P.e && far(p, P.e) < (p.hp < p.hpMax * 0.5 ? 14 : b.wit > 0.6 ? 8 : 4)); if (snack && (mates || p.hp < p.hpMax * 0.4) && !near) return void p.recv({ t: 'move', x: snack.e.x, y: snack.e.y });
  if (near && (on || far(near, C) < 6 || far(p, near) < 3.5)) { if (p.tgt !== near) p.recv({ t: 'atk', id: near.id }); if (Math.random() < 0.8) cast(p, near); return; }
  if (p.tgt) p.recv({ t: 'stop' }); if (on && p.path) return; if (!on || Math.random() < 0.1) { const s = i ? 1 : -1, x = C.x + s * (0.9 + Math.random() * 1.3), y = C.y + (Math.random() < 0.5 ? 1 : -1) * (1.2 + Math.random() * 0.9); if (walkable(p.z.m, x, y) && !(p.path && Math.hypot(p.path.at(-1)[0] - C.x, p.path.at(-1)[1] - C.y) < 2.6)) p.recv({ t: 'move', x, y }); }
}

// ---- signing up
const able = (p) => !(p.gone || p.dead || p.duel || p.cup || p.lock || p.trade || p.shop || p.glide || p.gig || (p.nines && !p.nines.over) || p.z.stage || p.z.war || p.z.keep) && p.w.now - p.lastHit > 4 && (!p.z.inst || p.z.home || p.z.vil);
const line = (w) => w.warQ && [...w.warQ.l].filter((p) => !p.gone && able(p)), tellQ = (w) => { const L = line(w) || []; for (const p of L) p.send({ t: 'cw', s: 'queue', n: L.length, ms: Math.max(0, Math.round((w.warQ.t - w.now) * 1000)) }); };
export function tickWarQ(w, now) { const Q = w.warQ; if (!Q) return; const L = line(w); for (const p of Q.l) if (!L.includes(p) && !p.gone) p.send({ t: 'cw', s: 'queue', n: 0 }); Q.l = new Set(L); if (!L.length) { w.warQ = null; return; } if (now >= Q.t || L.length >= WAR.team * 2) { w.warQ = null; startWar(w, L.slice(0, WAR.team * 2)); if (L.length > WAR.team * 2) w.warQ = { l: new Set(L.slice(WAR.team * 2)), t: now + 15 }; } else tellQ(w); }
export const WAR_OPS = {
  cw(p, m) {
    const w = p.w, W = p.z.war;
    if (m.a === 'join') { if (W && W.s !== 'end') return; if (p.c.level < WAR.lv) return p.note(`Old Magda does not let anybody near the cheese before level ${WAR.lv}.`, 'warn'); if (W) goHome(p); if (!able(p)) return p.note('Not just now.', 'warn'); const alone = ![...w.players.values()].some((q) => q !== p && !q.bot); if (!w.warQ) { w.warQ = { l: new Set(), t: w.now + (alone ? 1.5 : 25) }; if (!alone) w.all({ t: 'sys', m: `${p.c.name} is going to the Cheese War. Old Magda in Haven takes names.` }); } w.warQ.l.add(p); return tellQ(w); }
    if (m.a === 'out') { if (w.warQ && w.warQ.l.delete(p)) p.send({ t: 'cw', s: 'queue', n: 0 }); return; }
    if (m.a === 'leave' && W) return goHome(p); if (m.a === 'board' && W) p.send({ t: 'cw', s: 'board', b: board(W) });
  },
};
