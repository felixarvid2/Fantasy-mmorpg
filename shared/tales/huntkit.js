// The Forty. Each of them is hunted once, and none of them can be beaten by only hitting it: there is a rule, and one has to find it.
// A rule is a small object: step(dt, now) runs the monster, hurt(a, share) says how much of a blow counts (0 = nothing), bot() says what somebody who has understood it would do.
import { craft, R, pick, clamp } from '../craft/kit.js';
import { AT } from '../craft/sets.js';
export const TAU = 6.2832, FAST = 0.042, SLOW = 0.027; // the share of its life that it can lose in a second of open fight: at most, and at least
export const dirOf = (dx, dy) => (Math.round(Math.atan2((dx + dy) / 2, dx - dy) / (Math.PI / 4)) + 8) % 8;
export const turn = (a, b) => ((((b - a) % TAU) + TAU + Math.PI) % TAU) - Math.PI; // the short way round from one angle to another

export function arena(S, C, B, o) {
  const { h, W, P } = C, kept = new Set(), rings = new Set(), beams = new Set(), E = {
    S, C, B, h, W, o, t: 0, over: false, open: true, bucket: 0.1, last: 0, quiet: 0, size: o.size || [8, 6], label: '', bar: null, adds: [], speedy: 1,
    get x() { return B.x - C.X; }, get y() { return B.y - C.Y; }, get hx() { return h.x - C.X; }, get hy() { return h.y - C.Y; }, get d() { return Math.hypot(B.x - h.x, B.y - h.y); }, get left() { return B.hp / B.hpMax; }, get now() { return S.z.w.now; },
    say: (m, s) => B.say(m, s), P,
    ring(id, x, y, r, c, q) { if (x == null) { rings.delete(id); return S.ring(id); } rings.add(id); S.ring(id, ...P(x, y), r, c, q); },
    beam(id, a, b, c) { if (!a) { beams.delete(id); return S.beam(id); } beams.add(id); S.beam(id, P(...a), P(...b), c); },
    prop(s, x, y, q) { const e = S.prop(s, ...P(x, y), q); kept.add(e); return e; }, lose(e) { kept.delete(e); S.drop(e); }, mood: 0, tw: '', zoom: 1, get rage() { return E.tw === 'hurry' && E.t > 60 ? 2 : 1; },
    add(mob, x, y, q = {}) { const e = S.foe(mob, ...P(x, y), { hp: 1, atk: 0.5, tgt: false, ...q }); Object.assign(e, { nap: true, called: true, raid: 1 }); E.adds.push(e); return e; }, unadd(e) { E.adds = E.adds.filter((q) => q !== e); if (S.z.ents.has(e.id)) S.z.remove(e, 0); },
    boom(x, y, r = 1.3, q = {}) { const z = { warn: 1.15, pct: 0.12, el: o.el || 'neutral', what: o.by, ...q }; z.pct *= o.soft || 1; if (E.mood) { z.warn *= 0.8; z.pct *= 1.4; } z.pct *= E.rage; if (E.tw === 'huge') r *= 1.25; S.boom(...P(x, y), r, z); if (E.tw === 'echo') S.later(z.warn * 0.75, () => { if (!E.over && E.rule) S.boom(...P(x, y), r, z); }); },
    burn(pct = 0.09) { if (E.now < (E.sore || 0)) return false; E.sore = E.now + 1; S.burn(h, pct * (o.soft || 1) * (E.mood ? 1.4 : 1) * E.rage, o.by, o.el || 'neutral'); S.sfx('hit'); return true; },
    touch(r = 0.9, pct = 0.09, e = B) { return Math.hypot(e.x - h.x, e.y - h.y) < r && E.burn(pct); },
    in(x, y, m = 0) { const [w, k] = E.size, q = Math.hypot(x / (w - m), y / (k - m)); return q > 1 ? [x / q, y / q] : [x, y]; }, // nothing leaves the place
    put(e, x, y) { e.x = C.X + x; e.y = C.Y + y; if (E.now > (e.told || 0)) { e.told = E.now + 0.09; S.send({ t: 'sc', a: 'slide', i: e.id, x: +e.x.toFixed(2), y: +e.y.toFixed(2) }); } },
    walk(e, x, y, v, dt) { const ex = e.x - C.X, ey = e.y - C.Y, l = Math.hypot(x - ex, y - ey); e.d = l > 0.05 ? dirOf(x - ex, y - ey) : e.d; const s = Math.min(l, v * dt * (1 - S.easy * 0.3) * (e !== B ? 1 : E.mood ? 1.15 : E.tw === 'tiny' ? 1.25 : E.tw === 'huge' ? 0.9 : 1)); if (l > 0.01) E.put(e, ...E.in(ex + ((x - ex) / l) * s, ey + ((y - ey) / l) * s, -1.5)); return l < 0.3; },
    chase(v, dt, gap = 0.7) { if (E.d > gap) E.walk(B, E.hx, E.hy, v, dt); else B.d = dirOf(E.hx - E.x, E.hy - E.y); },
    jump(x, y) { S.fx('poof', B.x, B.y); W.warpTo(B, ...P(x, y)); S.fx('poof', B.x, B.y); }, lift(z) { S.near(B, { t: 'sc', a: 'slide', i: B.id, x: B.x, y: B.y, z }); },
    wild(on, v = 1) { B.nap = !on; B.tgt = on ? h : null; if (on) B.speed = 2.3 * v * (E.mood ? 1.15 : E.tw === 'tiny' ? 1.25 : E.tw === 'huge' ? 0.9 : 1); else W.halt(B); }, act: (n = 'attack', s = 0.6) => S.near(B, { t: 'sc', a: 'anim', i: B.id, n, s }),
    big(k) { k *= E.zoom; B.scale = k; for (const p of S.z.players) p.anew(B); },
    spot: (r = 1) => { const a = R(0, TAU), q = Math.sqrt(R(0.12, 1)) * r; return [Math.cos(a) * E.size[0] * q * 0.82, Math.sin(a) * E.size[1] * q * 0.82]; },
    deal(share, c = 'gold') { if (E.over) return; const d = share * B.hpMax; E.quiet = E.now; S.near(B, { t: 'dmg', a: h.id, b: B.id, d: [Math.max(1, Math.round(d))], c: 1, el: 'neutral', k: 0, hp: Math.max(0, Math.ceil(B.hp - d)) }); B.hp = Math.max(1, B.hp - d); S.near(B, { t: 'hp', i: B.id, hp: Math.ceil(B.hp) }); if (c) S.fx('burst', B.x, B.y, { c, n: 14, z: 30 }); E.down(); },
    heal(share) { B.hp = Math.min(B.hpMax, B.hp + B.hpMax * share); S.near(B, { t: 'hp', i: B.id, hp: Math.ceil(B.hp) }); S.fx('rise', B.x, B.y, { c: 'heal', n: 10 }); }, down() { if (B.hp <= 1.5) E.over = true; },
    // a blow has landed: how much of it counts. Everybody who knows the trick needs about as long as everybody else, whatever they hit with
    blow(d, k = 1) { const now = E.now, gap = Math.min(1, now - E.last); E.last = now; E.bucket = Math.min(0.1, E.bucket + gap * FAST); const w = clamp((d / B.hpMax) * k, SLOW * gap * Math.min(1.5, k), Math.max(0.002, E.bucket * Math.min(1, k))); E.bucket -= w; return Math.min(w * B.hpMax, B.hp - 1); },
    no() { if (E.now > (E.nay || 0)) { E.nay = E.now + 3.4; const L = E.rule.no || o.no; if (L) B.say(pick([L].flat()), 2.4); S.sfx('clank'); } },
    clear() { for (const e of [...kept]) E.lose(e); for (const id of [...rings]) E.ring(id); for (const id of [...beams]) E.beam(id); for (const e of [...E.adds]) E.unadd(e); if (h.carry) S.carry(''); E.wild(false); E.lift(0); E.bar = null; E.label = ''; E.open = true; E.sleepy = 0; },
    use(e, m, f, glow = 'gold') { e.on = () => { if (!S.z.hold && !E.over && e.use) f(e); }; S.redo(e, { use: m, glow }); return e; }, unuse(e, look = {}) { S.redo(e, { use: '', glow: '', ...look }); },
  }; return E;
}
// one rule, from when it is laid down until the monster has had enough (or, for the last of them, until the next rule)
export function* round(E, rule, until = 0) {
  const { S, B } = E; E.rule = rule(E); E.quiet = E.now; let tg = 0, tm = 0, ox = E.hx, oy = E.hy; E.end = until;
  B.tame = (a, d) => { if (d >= 1e8) return d; if (S.z.hold || E.over || !E.rule) return 0; const U = E.rule, k = U.hurt ? U.hurt(a, d / B.hpMax) : E.open ? 1 : 0; if (!k || k <= 0) { E.no(); return 0; } const w = E.blow(d, k); E.quiet = E.now; if (U.hit) U.hit(w / B.hpMax); if (B.hp - w <= 1.5) E.over = true; return w; };
  const L = S.loop((dt, now) => {
    if (S.z.hold || E.over || !E.rule) return; E.t += dt; const U = E.rule, mx = E.hx - ox, my = E.hy - oy; ox = E.hx; oy = E.hy; if (mx * mx + my * my > 1e-4) E.h.d = dirOf(mx, my); U.step(dt, now); /* which way the hero is looking: the way that they walk, or at what they hit */ if (E.over) return; if (!B.nap && !B.tgt) B.tgt = E.h;
    const open = U.lit ? U.lit() : E.open; if (now > tm) { tm = now + 0.14; if (U.mark !== 0) E.ring('mk', E.x, E.y, (U.mark || 1) * (B.scale || 1), open ? 'green' : 'red'); if (B.nap && !U.own) B.d = dirOf(E.hx - E.x, E.hy - E.y); }
    if (now > tg) { tg = now + 0.25; S.goal(U.goal ? U.goal() : E.o.goal2, { on: U.at ? U.at() : B, q: 1, ...(E.bar != null ? { bar: clamp(E.bar) } : {}) }); }
    if (now - E.quiet > 15) { E.quiet = now; S.radio(E.o.adviser || '', U.tip || E.o.tip, 5); }
    for (const [q, m] of E.o.mid || []) if (E.left <= q && !(E.said || (E.said = {}))[q]) { E.said[q] = 1; B.say(m, 3.4); }
    if (until && E.left <= until) E.over = true;
  });
  S.hunt = E; yield S.till(() => E.over || null, 0, () => { E.over = true; }); S.unloop(L); const U = E.rule; E.rule = null; if (U.stop) U.stop(); E.clear(); S.goal(); S.hunt = null;
}
export const PAY = (lv) => { const T = [[4, 700, 320], [8, 2000, 500], [12, 4000, 1300], [16, 8200, 1700], [20, 14000, 2600], [24, 20000, 3300], [28, 29000, 3900], [32, 45000, 5200], [36, 62000, 7200], [40, 74000, 9000], [48, 120000, 12500], [52, 190000, 16000], [56, 260000, 20000], [60, 330000, 25000], [64, 420000, 30000], [68, 510000, 33000], [72, 600000, 40000], [80, 900000, 70000]]; let i = 0; while (i < T.length - 2 && T[i + 1][0] < lv) i++; const [a, b] = [T[i], T[i + 1]], k = clamp((lv - a[0]) / (b[0] - a[0])), m = (j) => Math.round((a[j] + (b[j] - a[j]) * k) / 100) * 100; return { xp: m(1), cr: m(2) }; };
const SOON = (lv) => (lv < 20 ? 'potion_m' : lv < 60 ? 'potion_l' : 'potion_x');
export const HUNTS = {};
// what somebody remembers of a hunt: the best time, and whether they have beaten it when it was in a bad mood. x2.hu = { goose: [seconds, 1] }
export function cleanHunts(c) { const x = c.x2 && c.x2.hu; if (!x) return; const o = {}; if (typeof x === 'object') for (const k of Object.keys(HUNTS)) { const v = Object.hasOwn(x, k) && x[k]; if (Array.isArray(v) && v[0] > 0 && Number.isFinite(v[0])) o[k] = [Math.min(9999, Math.round(v[0])), v[1] ? 1 : 0]; } c.x2.hu = o; if (!Number.isInteger(c.x2.hud)) delete c.x2.hud; }
// one of those that you have beaten is out again every day, and there is something odd about it
export const TWISTS = {
  tiny: ['Tiny', 'It is very small today, and very quick.'], huge: ['Enormous', 'It has had a big breakfast. Everything that it does takes up more room.'], night: ['In the dark', 'Somebody has put the light out. The rings on the floor still glow.'],
  echo: ['Everything twice', 'Whatever lands, lands once more in the same place.'], hurry: ['In a hurry', 'After one minute it loses its patience, and everything hurts twice as much.'],
};
const mix = (a, b) => { let h = Math.imul(a ^ 0x9e3779b9, 0x85ebca6b) ^ Math.imul(b + 1, 0xc2b2ae35); h ^= h >>> 15; h = Math.imul(h, 0x2c1b3c6d); return (h ^ (h >>> 13)) >>> 0; };
export const huntDay = (t = Date.now()) => Math.floor(t / 864e5);
export function dayHunt(tale, day = huntDay()) { let best = null, low = Infinity; Object.keys(HUNTS).forEach((k, i) => { if (!tale || !Object.hasOwn(tale, k)) return; const v = mix(day, i); if (v < low) { low = v; best = k; } }); return best && { id: best, twist: Object.keys(TWISTS)[mix(day, 77) % 5] }; }
export const dayPay = (lv) => [['seal', 6], [lv < 40 ? 'staralloy' : 'starcore', 1]];
export const crossPay = (lv) => [['staralloy', 2 + (lv >> 4)], ['seal', 5]];
function remember(p, id, secs, mood, lv, twist) {
  if (twist) { const d = huntDay(); if (p.c.x2.hud !== d) { p.c.x2.hud = d; for (const [it, n] of dayPay(p.c.level)) if (p.give({ id: it, n })) p.send({ t: 'got', it, n }); const c = p.c.x2.cnt; c.dayhunts = (c.dayhunts || 0) + 1; p.note('That was the hunt of the day. There is a new one tomorrow.', 'good'); p.bag(); } p.dirty = true; return; }
  const B = (p.c.x2.hu = p.c.x2.hu || {}), was = B[id], t = Math.max(1, Math.round(secs)); B[id] = [was ? Math.min(was[0], t) : t, (was && was[1]) || mood ? 1 : 0]; if (was && t < was[0]) p.note(`A new best time: ${t} seconds.`, 'good');
  if (mood && !(was && was[1])) { for (const [it, n] of crossPay(lv)) if (p.give({ id: it, n })) p.send({ t: 'got', it, n }); p.note('Beaten in a bad mood! It is in the hunting book.', 'good'); p.bag(); } p.dirty = true;
}
export function hunt(id, o) {
  const face = (B, v) => (v === 'B' ? B : v === 'me' ? B.S.hero : v), text = (B, L) => L.map((v, i) => (i % 2 ? v : face(B, v)));
  HUNTS[`hu_${id}`] = {
    ...PAY(o.lv), npc: o.npc, name: o.name, lv: o.lv, map: `tr_hu_${id}`, at: AT[`tr_hu_${id}`], hour: o.hour ?? 0.5, music: o.music || 'dungeon', items: [[SOON(o.lv), 4]], text: o.text, goal: o.goal, hook: o.hook, done: o.done, hunt: o.mob, ...(o.after ? { after: o.after, need: o.need } : {}), ends: o.ends.map(([k, n, m], i) => [k, n, m, [o.loot ? o.loot[i] : ['staralloy', 1 + (o.lv >> 5)]]]),
    *run(S) {
      const C = craft(S), { h, W, P, begin, choose } = C, [bx, by] = o.from || [3, 0]; C.style({ el: o.el || 'neutral', what: o.by }); W.warpTo(h, ...P(...(o.hero || [-4, 1.4]))); S.wide = [C.X, C.Y, o.wide || 11];
      const B = S.foe(o.mob, ...P(bx, by), { atk: o.atk || 0.75, tgt: false, name: o.who, ...(o.scale ? { scale: o.scale } : {}) }); Object.assign(B, { nap: true, ward: false, called: true, raid: 1, S, home: P(bx, by) }); B.tame = () => 0; const E = arena(S, C, B, o), done = S.hero.c.x2.tale || {}; E.mood = S.opt === 1 && done[`hu_${id}`] ? 1 : 0; const D = S.opt === 2 && dayHunt(done), tw = D && D.id === `hu_${id}` ? D.twist : ''; E.tw = tw; if (tw === 'tiny' || tw === 'huge') { E.zoom = (o.scale || 1) * (tw === 'tiny' ? 0.55 : 1.45); E.big(1); } if (tw === 'night') S.sky({ amb: [0.26, 0.28, 0.5] }); let secs = 0; if (o.sky) S.sky(o.sky);
      W.face(B, h); yield* begin((bx - 4) / 2, by / 2, ...text(B, o.open)); if (o.setup) o.setup(E); if (S.cp < 1) S.save(1, ...P(...(o.hero || [-4, 1.4])));
      if (tw) S.radio('', `${TWISTS[tw][0]}. ${TWISTS[tw][1]}`, 5); if (E.mood) { S.fx('rise', B.x, B.y, { c: 'fire', n: 20 }); S.radio('', 'It has not forgotten the last time. Everything is quicker, and hurts more.', 4); } S.music(o.beat || 'boss'); S.sfx('roar'); B.say(o.roar || o.open[o.open.length - 1].slice(0, 50), 2.6);
      if (o.rounds) for (let i = 0; i < o.rounds.length; i++) { const [rule, m] = o.rounds[i], end = 1 - (i + 1) / o.rounds.length; if (E.left <= end + 0.001) continue; if (m) { B.say(m, 4); yield S.sec(1.6); } E.over = false; yield* round(E, rule, end); if (E.left > end + 0.01 && end) { B.hp = B.hpMax * end; } B.hp = Math.max(1, B.hp); S.fx('boom', B.x, B.y, { c: 'gold', r: 2 }); S.shake(8); } else yield* round(E, o.rule); secs = E.t;
      E.over = true; S.cut(true); h.path = null; W.halt(h); S.music('none'); S.cam(B); S.sfx('boom'); S.shake(12); S.fx('boom', B.x, B.y, { c: 'gold', r: 2.4 }); B.st = {}; if (h.dead) { S.fail('So close.'); return void (yield S.sec(99)); } h.hp = Math.max(h.hp, h.hpMax * 0.4); if (E.d < 1.7) W.walk(h, [P(...E.in(E.x + (E.x > 0 ? -1.9 : 1.9), E.y + 0.5))]); yield S.sec(0.9); /* nobody stands in front of somebody who is speaking */
      if (o.quiet) o.quiet(E); yield* C.talk(...text(B, o.last)); const { x, y } = B; B.tame = null; W.hurt(h, B, 1e9); S.sfx('kill'); S.fx('burst', x, y, { c: 'gold', n: 40, z: 30 }); yield S.sec(1.5); S.music('tender');
      let what = null; if (o.leaves) { what = S.prop(o.leaves, x, y, { glow: 'gold' }); S.cam(x, y, 700); } if (o.found) yield* C.talk('', o.found);
      const a = yield* choose('', o.ask, o.pick.map(([m, r]) => [m, r])); S.ending = o.ends[a][0]; remember(S.hero, `hu_${id}`, secs, E.mood, o.lv, tw); S.sfx('good'); if (what) S.fx('rise', what.x, what.y, { c: 'gold', n: 24 }); yield S.sec(0.8);
    },
  };
}
