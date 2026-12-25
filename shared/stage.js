// The director. A tale is a small play: a generator that yields what it is waiting for, run in its own copy of a map.
// `yield S.say(captain, 'Quiet.')` holds until the line is read, `yield S.slay(wolves)` until they are down, and so on.
import { inAir, noteRed } from './hop.js';
import { lookOdd } from './odd.js'; import { openStray } from './vault/stray.js';
import { opening, tuneFor } from './tales/tunes.js';
import { trOf } from './classes.js'; import { setOut } from './vault/envelope.js';
import { MAPS, walkable, findPath, sight, pave } from './maps.js';
import { MOBS } from './monsters.js';
import { TALES, TALE_IDS } from './tales/index.js';
import { paneOpen, panePaid } from './panes.js';
import { villageOpen, villagePaid, goVillage, useStart, wantsTimber, crowd, islandMap } from './village.js';
import { QUESTS } from './quests.js';
import { tallies, count, rank } from './systems.js';
import { meetFellow } from './fellows.js';
import { openTable, closeTable, liveNines, rivalDeck } from './nines.js'; import { openRump, closeRump, liveRumps, teamOf, rumpOf } from './rumpus.js';

const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k), clamp = (v, a, b) => Math.max(a, Math.min(b, v)), r2 = (v) => +v.toFixed(2);
const dirOf = (dx, dy) => { const sx = dx - dy, sy = (dx + dy) / 2; return (Math.round(Math.atan2(sy, sx) / (Math.PI / 4)) + 8) % 8; };
export const dirAngle = (d) => { const a = (d * Math.PI) / 4, sx = Math.cos(a), sy = Math.sin(a) * 2; return Math.atan2((sy - sx) / 2, (sx + sy) / 2); }; // world angle of a screen direction
export const D2 = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
const LOCKED = new Set(['move', 'atk', 'stop', 'skill', 'sit', 'pick', 'use', 'npc', 'gather', 'mount', 'emote', 'spire', 'home', 'trade', 'vend', 'warp', 'music', 'hop']);
export const lockedOut = (p, t) => (p.lock && LOCKED.has(t)) || (p.meek && (t === 'atk' || t === 'skill' || t === 'mount'));

// ---- people and beasts on the stage
class Actor {
  constructor(S, o) { Object.assign(this, { S, k: 'n', actor: 1, x: 0, y: 0, d: 1, speed: 2.6, path: null, st: {}, hp: 1, hpMax: 1, def: 0, mdef: 0, sdef: 0, smdef: 0, flee: 0, hit: 0, s: {}, race: 'humanoid', el: 'neutral' }, o); }
  walk(x, y, v) { if (v) this.speed = v; const m = this.S.z.m, p = sight(m, this.x, this.y, x, y) || this.ghost ? [[x, y]] : findPath(m, this.x, this.y, x, y, 2400); this.S.w.walk(this, p.length ? p : null); return this; }
  run(x, y) { return this.walk(x, y, 5); }
  at(x, y) { this.S.w.warpTo(this, x, y); return this; }
  face(t, y) { const x = typeof t === 'object' ? t.x : t; y = typeof t === 'object' ? t.y : y; this.d = dirOf(x - this.x, y - this.y); this.S.near(this, { t: 'sc', a: 'face', i: this.id, d: this.d }); return this; }
  say(m, sec = 0) { this.S.near(this, { t: 'sc', a: 'bub', i: this.id, m, s: sec || 2 + m.length * 0.05 }); return this; }
  emote(e) { this.S.near(this, { t: 'em', i: this.id, e }); return this; }
  play(an, sec = 0.6) { this.S.near(this, { t: 'sc', a: 'anim', i: this.id, n: an, s: sec }); if (an === 'dead') this.down = true; return this; }
  look(o) { Object.assign(this, o); for (const p of this.S.z.players) p.anew(this); return this; } // shown again with its new looks
  leave() { if (this.z) this.S.z.remove(this, 0); this.left = true; }
}

export class Stage {
  constructor(w, hero, id, o = null) { // `o` belongs to a play that is dealt anew every time: where it is set, how deep, how late
    this.opt = 0; if (TALES[id].deal) o = TALES[id].deal(hero, o || {}); this.o = o || {};
    this.w = w; this.id = id; this.T = o && o.map ? { ...TALES[id], ...o } : TALES[id]; this.hero = hero; this.name = hero.c.name; this.lv = Math.max(this.T.lv, Math.min(80, hero.c.level)); this.cp = 0; this.mem = {}; this.fails = 0; this.t0 = w.now;
    this.z = w.addInstance(`tale#${w.nextId()}`, this.T.map, true); if (this.T.strict) this.lv = hero.c.level; this.z.stage = this; if (this.T.vl && this.T.map === 'village') this.vil = structuredClone(hero.c.x2.vil || (this.T.vl.folk || this.T.vl.need || this.T.vl.n ? crowd(12) : { n: 0, h: {}, in: {} })); const base = this.vil ? islandMap(this.z.m, this.vil, true) : this.T.draw ? setOut((this.draw = hero.paper).m) : this.z.m; this.z.m = { ...base, ...pave(base, this.T.clear), portals: [], npcs: [] }; this.base = this.z.m.block.slice();
  }
  // ---- opening and closing
  open(folk) {
    for (const p of folk) { if (!p.z.inst) p.stageBack = { map: p.z.map, x: p.x, y: p.y }; else if (p.z.vil === p) p.stageBack = { ...(p.homeBack || { map: 'haven', x: 30.5, y: 36.5 }), vil: [p.x, p.y] }; p.enter(this.z, ...this.spot(this.T.at)); p.lock = false; } this.start();
  }
  spot(a) { return this.z.freeSpot(a[0], a[1], 0.8); }
  start() {
    const z = this.z; for (const e of [...z.ents.values()]) if (e.k !== 'p') z.remove(e); z.respawn.length = z.later.length = 0; z.fields.clear(); z.m.block.set(this.base);
    this.loops = new Set(); this.actors = new Set(); this.wait = null; this.over = 0; this.rings = new Map(); this.tag = 0; this.send({ t: 'sc', a: 'reset' }); this.goalMsg = null; this.easy = this.T.strict ? 0 : Math.min(0.5, this.fails * 0.14);
    if (this.hero.morph || this.hero.meek) this.morph(''); this.boost(1); for (const p of z.players) { p.lock = false; p.carry = ''; p.st = {}; if (p.dead) p.rise(1); p.hp = p.hpMax; p.sp = p.D.spMax; p.grace = 0; p.meHp(); this.w.warpTo(p, ...this.spot((this.cp && this.cpAt) || this.T.at)); }
    z.hold = false; this.gen = this.T.run(this); this.pull();
  }
  look() { const T = this.T; return { hour: T.hour, name: T.name, music: opening(this.id, T.music), wx: T.wx, clear: T.clear, amb: T.amb, air: T.air, dim: T.dim, cp: this.cp, ...(this.vil ? { vil: this.vil } : {}), ...(this.draw ? { own: this.draw.m } : {}) }; }
  close() { // everybody goes back to where they were
    if (this.closed) return; this.closed = true; const c = this.hero.c; if (this.T.once && c.quests[this.T.q]) { delete c.quests[this.T.q]; c.done.push(this.T.q); this.hero.me(); } this.gen = null; for (const p of [...this.z.players]) { p.lock = false; p.carry = ''; if (p.dead) p.rise(1); const b = p.stageBack || { map: 'haven', x: 30.5, y: 36.5 }; p.stageBack = null; if (b.vil && p.c.x2.vil) goVillage(p, b.vil); else p.enter(b.map, b.x, b.y); } this.w.dropInstance(this.z);
  }
  // ---- messages
  send(m) { if (m.t === 'tg') noteRed(this.z, this.w, m); for (const p of this.z.players) p.send(m); }
  near(e, m) { this.send(m); }
  // ---- the clock
  // a mistake in one scene must never stop the clock for everybody else: the scene goes back to its last quiet moment, and after three of them it lets you go
  tick(dt, now) { this.safe(() => this.act(dt, now)); }
  safe(f) { if (this.w.dev) return f(); try { f(); } catch (e) { console.error(`the tale ${this.id} tripped`, e); this.trips = (this.trips || 0) + 1; try { if (this.trips > 3) { this.hero.note('Something went wrong backstage. You can try again.', 'warn'); this.close(); } else { this.over = 0; this.fail('Something fell over backstage.'); } } catch (q) { console.error(q); this.closed = true; for (const p of [...this.z.players]) { p.lock = false; p.enter('haven', 30.5, 36.5); } } } }
  act(dt, now) {
    if (this.closed) return; this.now = now; const h = this.hero; if (h.gone || h.z !== this.z || !this.z.players.size) return this.close();
    for (const a of this.actors) if (a.path && !this.w.stuck(a)) this.w.step(a, dt); if (this.z.hold) for (const m of this.z.mobs) if (m.path) this.w.step(m, dt);
    if (this.over) { if (now >= this.over) { const f = this.after; this.over = 0; f(); } return; }
    for (const f of [...this.loops]) if (this.loops.has(f)) { f(dt, now); if (this.over || this.closed) return; }
    const q = this.wait; if (!q) return; let v = null; if (q.done) v = q.done(now); if (v == null && q.until && now >= q.until) v = q.late ?? false; if (v != null) this.pull(v);
  }
  pull(v) {
    const w = this.wait; if (w && w.k && (w.kind === 'line' || w.kind === 'ask') && this.z) this.send({ t: 'sc', a: 'lx', k: w.k }); // read by one, gone for all
    while (this.gen && !this.over) { const n = this.gen.next(v); if (n.done) { if (!this.closed && !this.over) this.finish(this.ending || this.T.ends[0][0]); return; } v = undefined; const q = n.value; if (!q) continue; this.wait = q; if (q.begin) q.begin(); return; }
  }
  later(sec, f) { this.z.later.push({ t: this.w.now + sec, f: () => { if (!this.closed && !this.over) this.safe(f); } }); }
  tally(p, k, n, set) { count(p, k, n, set); }
  rank(k, v) { rank(this.w, k, this.hero, v); }
  fell(p) { // somebody dropped
    if (this.rescue && this.rescue(p)) return;
    if (p === this.hero) this.fail(p.lastWords || 'You fell.'); else this.later(5, () => { if (p.z === this.z && p.dead) p.rise(0.6); });
  }
  fail(why = 'Not like this.') { if (this.over || this.closed) return; this.fails++; this.cut(true); this.send({ t: 'sc', a: 'fade', to: 1, ms: 900, m: why, sub: this.cp ? 'Back to the last quiet moment' : 'Once more, from the beginning' }); this.over = this.w.now + 2.8; this.after = () => { this.start(); this.send({ t: 'sc', a: 'fade', to: 0, ms: 700 }); }; }
  save(n, x, y) { if (n > this.cp) { this.cp = n; this.cpAt = x == null ? [this.hero.x, this.hero.y] : [x, y]; } }
  finish(end) { // an ending has been reached
    const E = this.T.ends.find((e) => e[0] === end) || this.T.ends[0]; this.cut(true); this.over = this.w.now + 600; const t = Math.round(this.w.now - this.t0);
    for (const p of this.z.players) { const fresh = reward(p, this, E, p === this.hero); p.send({ t: 'sc', a: 'end', id: this.id, e: E[0], m: this.epi ? this.epi[0] : E[1], sub: this.epi ? this.epi[1] : E[2], n: Object.keys(p.c.x2.tale[this.id]).length, of: this.T.ends.length, fresh: fresh ? 1 : 0, s: t }); } this.after = () => this.close();
  }
  // people whose tales this hero has seen to an end, and how it ended
  acquainted() { const x = this.hero.c.x2.tale || {}, npcs = Object.values(MAPS).flatMap((m) => m.npcs), out = []; for (const id of TALE_IDS) { const T = TALES[id], e = x[id] && T.ends.find((q) => x[id][q[0]]), n = e && npcs.find((q) => q.id === T.npc); if (n) out.push({ id, name: n.name, sprite: n.sprite, end: e[1] }); } return out; }
  // ---- casting
  cast(o) { const a = new Actor(this, { id: this.w.nextId(), ...o }); this.actors.add(a); this.z.add(a); return a; }
  npc(sprite, name, x, y, o = {}) { return this.cast({ sprite, name, x, y, ...o }); }
  beast(mob, x, y, o = {}) { return this.cast({ mob, name: MOBS[mob] ? MOBS[mob].name : '', x, y, ...o }); }
  double(x, y, o = {}) { const c = this.hero.c; return this.cast({ like: { l: c.line, tr: trOf(c), sx: c.sex, h: c.hair, dy: c.dye }, name: c.name, x, y, ...o }); }
  foe(mob, x, y, o = {}) {
    const { hp = 0.7, full, atk = 1, lvl = this.lv, name, tgt, still, ...rest } = o, m = this.z.spawnMob(mob, x, y, { lvl, once: true, xpk: 0.15, ...rest }); m.hp = m.hpMax = Math.max(1, Math.floor((full || m.hpMax * hp) * (1 - this.easy * 0.5))); m.atk *= atk * (1 - this.easy); m.matk *= atk * (1 - this.easy);
    if (name || still) m.M = { ...m.M, ...(name ? { name } : {}), ...(still ? { still: true } : {}) }; if (tgt !== false && tgt) { m.tgt = tgt === true ? this.hero : tgt; } if (m.raid == null) m.raid = 1; m.say = (t, sec = 0) => { this.near(m, { t: 'sc', a: 'bub', i: m.id, m: t, s: sec || 2 + t.length * 0.05 }); return m; }; return m;
  }
  wave(list, o = {}) { return list.map(([mob, x, y, q]) => { const m = this.foe(mob, x, y, { tgt: true, ...o, ...q }); this.fx('poof', x, y); return m; }); }
  prop(s, x, y, o = {}) { const e = this.z.add({ id: this.w.nextId(), k: 'g', st1: 1, s, x, y, ...o }); if (o.name) { e.face1 = 1; e.label ??= o.name; for (const k of ['say', 'emote', 'look']) e[k] = Actor.prototype[k]; e.S = this; } if (o.solid) this.block(x, y, 1, o.solid === true ? 0 : o.solid); return e; }
  block(x, y, v = 1, r = 0) { const m = this.z.m; for (let b = -r; b <= r; b++) for (let a = -r; a <= r; a++) { const k = ((y | 0) + b) * m.n + (x | 0) + a; m.block[k] = v || this.base[k] ? 1 : 0; if (!v) m.block[k] = 0; } }
  redo(e, o) { Object.assign(e, o); for (const p of this.z.players) p.anew(e); } // a prop that changed its looks
  drop(e) { if (!e || !this.z.ents.has(e.id)) return; if (e.solid) this.block(e.x, e.y, 0); this.z.remove(e, 0); this.actors.delete(e); }
  // someone who fights at your side
  fighter(a, { hit = 0.05, every = 1.1, reach = 1.6, range = 8 } = {}) {
    let next = 0; return this.loop((dt, now) => { if (a.left || a.down || this.z.hold || now < next) return; next = now + 0.25; let t = null, b = range; for (const m of this.z.mobs) { const d = D2(a, m); if (!m.dead && d < b && !m.peace) { b = d; t = m; } }
      if (!t) { if (a.follow && D2(a, this.hero) > 3) this.w.chase(a, this.hero, now, 1.8); return; } if (b > reach) { if (now > (a.repath || 0)) this.w.chase(a, t, now, reach - 0.3); return; }
      this.w.halt(a); next = now + every; a.d = dirOf(t.x - a.x, t.y - a.y); this.near(a, { t: 'atk', a: a.id, b: t.id, ms: 500, rg: reach > 3 ? 1 : 0 }); const d = Math.max(1, Math.round(t.hpMax * hit * (0.8 + Math.random() * 0.4))); this.near(t, { t: 'dmg', a: a.id, b: t.id, d: [d], c: 0, el: 'neutral', k: 0, hp: Math.max(0, Math.ceil(t.hp - d)) }); this.w.hurt(this.hero, t, d); });
  }
  follow(a, gap = 1.8) { a.speed = Math.max(a.speed, 4.6); return this.loop((dt, now) => { if (!a.left && !a.stay && !this.z.hold && D2(a, this.hero) > gap + 0.8) this.w.chase(a, this.hero, now, gap); }); }
  // ---- staging
  cut(on) { this.z.hold = !!on; for (const p of this.z.players) { p.lock = !!on; if (on) { p.tgt = null; p.intent = null; p.castNow = null; this.w.halt(p); } } this.send({ t: 'sc', a: 'cut', on: on ? 1 : 0 }); if (!on) this.cam(); }
  cam(x, y, ms = 900) { if (x == null) { const W = this.wide; this.send(W ? { t: 'sc', a: 'cam', x: W[0], y: W[1], r: W[2], ms: 900 } : { t: 'sc', a: 'cam' }); } else if (typeof x === 'object') this.send({ t: 'sc', a: 'cam', i: x.id, x: r2(x.x), y: r2(x.y), ms: y || 900 }); else this.send({ t: 'sc', a: 'cam', x, y, ms }); }
  goal(m, o = {}) { const e = o.on; this.goalMsg = m ? { t: 'sc', a: 'goal', m, ...(e ? { i: e.id, x: r2(e.x), y: r2(e.y) } : {}), ...(o.x != null ? { x: o.x, y: o.y } : {}), ...(o.n != null ? { n: o.n, of: o.of } : {}), ...(o.time ? { ms: o.time * 1000 } : {}), ...(o.bar != null ? { bar: o.bar } : {}), ...(o.q ? { q: 1 } : {}), ...(o.keep ? { keep: 1 } : {}) } : { t: 'sc', a: 'goal' }; this.send(this.goalMsg); }
  sky(o) { this.send({ t: 'sc', a: 'sky', ...o }); }
  music(k) { this.send({ t: 'sc', a: 'mus', k: tuneFor(this.id, k) }); }
  sfx(k) { this.send({ t: 'sc', a: 'sfx', k }); }
  shake(n = 8) { this.send({ t: 'sc', a: 'shake', n }); }
  flash(c = '#fff', ms = 400) { this.send({ t: 'sc', a: 'flash', c, ms }); }
  fx(k, x, y, o = {}) { this.send({ t: 'sc', a: 'fx', k, x: r2(x), y: r2(y), ...o }); }
  note(m, c = 'info') { this.send({ t: 'note', m, c }); }
  ring(id, x, y, r, c = 'gold', o = {}) { if (x == null) { this.rings.delete(id); return this.send({ t: 'sc', a: 'ring', id }); } this.rings.set(id, 1); this.send({ t: 'sc', a: 'ring', id, x: r2(x), y: r2(y), r, c, ...o }); }
  beam(id, a, b, c = 'red', o = {}) { if (b && b.id) { o = { ...o, to: b.id }; b = [b.x, b.y]; } this.send(a ? { t: 'sc', a: 'beam', id, p: [r2(a[0]), r2(a[1]), r2(b[0]), r2(b[1])], c, ...o } : { t: 'sc', a: 'beam', id }); }
  carry(k) { this.hero.carry = k || ''; this.w.halt(this.hero); this.near(this.hero, { t: 'sc', a: 'carry', i: this.hero.id, k: k || '' }); }
  morph(mob, meek = !!mob) { const h = this.hero; h.morph = mob; h.meek = meek; this.near(h, { t: 'sc', a: 'morph', i: h.id, m: mob }); this.fx('poof', h.x, h.y); } // the hero, wearing somebody else
  boost(v) { const h = this.hero; if ((h.boost || 1) === v) return; h.boost = v; if (h.path) this.near(h, { t: 'mv', i: h.id, x: r2(h.x), y: r2(h.y), p: h.path, v: r2(this.w.speedOf(h)) }); }
  wage(k = 1, p = this.hero) { // small daily pay for a tale that is new every day
    const d = Math.floor(Date.now() / 864e5), x = (p.c.x2.wage = p.c.x2.wage || {}); if (x[this.id] === d) { p.note('You have been paid for today. The rest was for love.', 'info'); return false; } x[this.id] = d; const l = p.c.level; p.gain(l * l * 24 * k * this.w.xpRate, l * l * 18 * k * this.w.xpRate); p.c.cr += Math.round(l * 60 * k); p.give({ id: 'seal', n: 3 }); p.send({ t: 'got', it: 'seal', n: 3 }); p.bag(); return true;
  }
  loop(f) { this.loops.add(f); return f; }
  unloop(f) { this.loops.delete(f); }
  // a warning on the ground, then pain. `pct` is a share of whoever is standing there
  boom(x, y, r, { warn = 1.1, pct = 0.22, el = 'fire', fx = 'slam', what = 'the blast' } = {}) {
    this.send({ t: 'tg', x, y, r, ms: warn * 1000, el }); this.later(warn, () => { this.send({ t: 'fx', k: fx, i: 0, b: 0, x, y, r, el }); for (const p of this.z.players) if (!p.dead && Math.hypot(p.x - x, p.y - y) <= r) this.burn(p, pct, what, el); });
  }
  burn(p, pct, what, el = 'neutral') { if (p.dead || p.lock || this.over) return; if (inAir(this.w, p)) { this.near(p, { t: 'dmg', a: 0, b: p.id, d: [0], c: 0, el, k: 'dot', hp: Math.ceil(p.hp) }); return; } const d = Math.max(1, Math.round(p.hpMax * pct * (1 - this.easy))); p.lastWords = `Undone by ${what}.`; this.near(p, { t: 'dmg', a: 0, b: p.id, d: [d], c: 0, el, k: 'dot', hp: Math.max(0, Math.ceil(p.hp - d)) }); this.w.hurt(null, p, d); p.lastWords = ''; }
  // ---- things to wait for. Every one carries `auto`, which is how the tests play the whole repertoire
  waitFor(q) { return q; }
  sec(s) { const until = this.w.now + s; return { until, late: true }; }
  line(who, m, o) { // a line may begin with the face it is said with: [sad] I see.
    const f = /^\[(calm|glad|sad|cross|shock)\] /.exec(m); if (f) { m = m.slice(f[0].length); o = { ...o, mo: f[1] }; }
    const k = ++this.tag, a = typeof who === 'object' && who, say = { t: 'sc', a: 'line', k, m, n: a ? a.name || (a.c && a.c.name) : who || '', ...(a ? { i: a.id } : {}), ...(a && a.face1 ? { pp: a.s } : a && a.sprite ? { s: a.sprite } : a && (a.mob || a.M) ? { b: a.mob } : a && a.like ? { lk: a.like } : a && a.k === 'p' ? (a.morph ? { b: a.morph } : { me: 1 }) : {}), ...o };
    return { kind: 'line', msg: say, k, o: o && o.o, begin: () => this.send(say) };
  }
  say(who, m) { const q = this.line(who, m); q.until = this.w.now + 90; q.late = true; q.auto = () => this.pull(true); return q; }
  speak(m, s) { this.near(this.hero, { t: 'sc', a: 'bub', i: this.hero.id, m, s: s || 3 }); }
  radio(who, m, s) { const q = { ...this.line(who, m).msg, a: 'chat', sec: s || 2.4 + m.length * 0.055 }; this.send(q); }
  tell(m) { return this.say('', m); }
  ask(who, m, opts, time = 0) { const q = this.line(who, m, { o: opts, ...(time ? { ms: time * 1000 } : {}) }); q.kind = 'ask'; q.until = this.w.now + (time || 240); q.late = time ? -1 : 0; q.auto = (r) => this.pull(Math.floor(r * opts.length)); return q; }
  go(a, x, y, v) { if (a.k === 'p') this.w.walk(a, findPath(this.z.m, a.x, a.y, x, y, 2400)); else a.walk(x, y, v); return { done: () => (a.path ? null : true), until: this.w.now + 14, late: true, begin: null }; }
  reach(x, y, r = 1.5, time) { const h = this.hero; return { done: () => (Math.hypot(h.x - x, h.y - y) <= r ? true : null), ...(time ? { until: this.w.now + time, late: false } : {}), auto: () => this.w.warpTo(h, x, y) }; }
  slay(list, time) { list = Array.isArray(list) ? list : [list]; const left = () => list.filter((m) => !m.dead && m.z.ents.has(m.id)); return { done: () => { const l = left(); if (!l.length) return true; const g = this.goalMsg; if (g && g.i && list.some((m) => m.id === g.i) && !l.some((m) => m.id === g.i)) { const m = l.sort((p, q) => D2(p, this.hero) - D2(q, this.hero))[0]; this.send(this.goalMsg = { ...g, i: m.id, x: r2(m.x), y: r2(m.y), q: 1 }); } return null; }, left, ...(time ? { until: this.w.now + time, late: false } : {}), auto: () => { for (const m of left()) { m.hp = 1; this.w.hurt(this.hero, m, 5); } } }; }
  use(list, time) { list = Array.isArray(list) ? list : [list]; this.used = null; return { kind: 'use', list, done: () => { const e = this.used; this.used = null; return e && (list[0] === '*' || list.includes(e)) ? e : null; }, ...(time ? { until: this.w.now + time, late: null, done0: 1 } : {}), auto: (r) => { const o = list.filter((e) => this.z.ents.has(e.id)); this.used = o[Math.floor(r * o.length)]; } }; }
  till(f, time, auto) { return { done: () => { const v = f(); return v === false || v == null ? null : v; }, ...(time ? { until: this.w.now + time, late: false } : {}), auto: auto || (() => {}) }; }
  cards(foe, o = {}) { let M = null, res = null, at = 0; return { kind: 'cards', begin: () => { this.cut(false); M = openTable(this.w, this.hero, { ...foe, deck: foe.deck || rivalDeck(foe.like) }, { ...o, tale: 1, done: (r) => { res = r; at = this.w.now; } }); }, done: () => (res != null && (!liveNines.has(M) || this.w.now > at + 14) ? (closeTable(M), res) : null), auto: (r) => { if (res == null) { res = r < 0.62 ? 1 : -1; at = -99; M.o.done = null; closeTable(M); } } }; } // a game of Nines: 1 won, -1 lost
  rump(foe, o = {}) { let M = null, res = null, at = 0; return { kind: 'rump', begin: () => { this.cut(false); M = openRump(this.w, this.hero, o.mine || teamOf(this.hero, rumpOf(this.hero.c).t), foe, { where: foe.where, tale: 1, done: (r) => { res = r; at = this.w.now; } }); }, done: () => (res != null && (!liveRumps.has(M) || this.w.now > at + 30) ? (closeRump(M), res) : null), auto: (r) => { if (res == null) { res = r < 0.62 ? 1 : -1; at = -99; M.o.done = null; closeRump(M); } } }; } // a rumpus: 1 won, -1 lost
  perform(id, inst, o = {}) { const k = ++this.tag; return { kind: 'perf', k, begin: () => { this.w.halt(this.hero); this.send({ t: 'sc', a: 'perf', k, id, inst, form: o.form || 'A', hard: o.hard ? 1 : 0 }); }, until: this.w.now + 200, late: 0, auto: (r) => this.pull(Math.round(35 + r * 65)) }; } // the hero plays: gives 0-100
  band(e, inst) { this.send({ t: 'sc', a: 'inst', i: e.id, k: inst || '' }); }
  // whichever comes first: gives its place in the list
  first(...list) { return { done: (now) => { for (let i = 0; i < list.length; i++) { const q = list[i]; if ((q.done && q.done(now) != null) || (q.until && now >= q.until)) return i; } return null; }, auto: (r) => { const q = list[Math.floor(r * list.length)]; if (q.auto) q.auto(r); else if (list[0].auto) list[0].auto(r); } }; }
  fade(on, m = '', sub = '', ms = 700) { this.send({ t: 'sc', a: 'fade', to: on ? 1 : 0, ms, m, sub }); return this.sec(ms / 1000 + (m ? 1.6 + (m.length + sub.length) * 0.03 : 0.1)); }
  card(m, sub = '', s = 2.6) { this.send({ t: 'sc', a: 'card', m, sub, s }); return this.sec(s * 0.6); }
  did(tale, end) { const t = this.hero.c.x2.tale[tale]; return !!(t && (!end || t[end])); } // what the hero chose in other tales
  // ---- sneaking. Guards look where they face; `seen` runs when one has stared long enough
  guard(a, route, { r = 5, half = 0.55, pause = 1.4, speed = 1.7, seen, stare = 0.55 } = {}) {
    a.speed = speed; a.cone = [r, half]; let i = 0, hold = 0, heat = 0, turn = 0; const base = a.d;
    return this.loop((dt, now) => {
      if (this.z.hold || a.down || a.left) return; const mv = !!a.path; if (mv) { const [x, y] = a.path[0]; if (Math.hypot(x - a.x, y - a.y) > 0.05) a.fa = Math.atan2(y - a.y, x - a.x); } else if (now > hold) { if (route.length > 1) { i = (i + 1) % route.length; a.walk(...route[i], speed); hold = now + pause + 0.2 + Math.hypot(route[i][0] - a.x, route[i][1] - a.y) / speed; } else { hold = now + pause + 1; turn = (turn + 1) % 4; a.d = (base + [0, 1, 0, 7][turn]) % 8; a.fa = dirAngle(a.d); this.near(a, { t: 'sc', a: 'face', i: a.id, d: a.d }); } }
      if (a.fa == null) a.fa = dirAngle(a.d); const h = this.hero, d = D2(a, h), an = Math.atan2(h.y - a.y, h.x - a.x); let q = Math.abs(((an - a.fa + 9.4248) % 6.2832) - 3.1416);
      const sees = !h.dead && !h.hidden && !h.cover && ((d < r && q < half) || d < 0.9) && sight(this.z.m, a.x, a.y, h.x, h.y); heat = clamp(heat + (sees ? dt / stare : -dt / 1.2), 0, 1.01); if (heat > 0 !== !!a.alert) { a.alert = heat > 0; if (a.alert) a.emote(0); }
      if (now > (a.tell || 0)) { a.tell = now + 0.15; this.send({ t: 'sc', a: 'cone', i: a.id, f: r2(a.fa), r, w: half, h: r2(heat) }); } if (heat > 1) { heat = 0; seen(a); }
    });
  }
}
function reward(p, S, E, lead) {
  const x = p.c.x2, T = S.T, was = (x.tale[S.id] = x.tale[S.id] || {}), fresh = !was[E[0]], first = !Object.keys(was).length; was[E[0]] = (was[E[0]] || 0) + 1; if (!T.job && !T.story && !T.pane && !T.vl) tallies(p);
  if (T.vl) villagePaid(p, S.id, E[0], first, S, count); else if (T.pane) { if (first) panePaid(p, S.id, count); } else if (first) p.finishTale(S.id, E); else if (fresh && !T.job) { p.gain(T.xp * 0.4 * p.w.xpRate, T.xp * 0.3 * p.w.xpRate); p.give({ id: 'seal', n: 3 }); p.send({ t: 'got', it: 'seal', n: 3 }); p.finishTale(S.id, null); } else p.finishTale(S.id, null);
  if (first && !T.vl && !T.pane && wantsTimber(p.c)) { p.give({ id: 'timber', n: 2 }); p.send({ t: 'got', it: 'timber', n: 2 }); }
  if (T.fellow && lead) meetFellow(p, T.fellow, E[0]);
  if (fresh && E[3]) for (const [it, n] of E[3]) if (p.give({ id: it, n })) p.send({ t: 'got', it, n }); p.bag(); return fresh;
}

// ---- how a tale begins
export const taleOpen = (p, id) => { const T = has(TALES, id) ? TALES[id] : null; return !!T && (p.c.quests[T.q] || (T.pane && paneOpen(p, id)) || (T.vl && villageOpen(p, id)) || (T.train && p.c.level >= T.lv) || (T.from && Object.keys(p.c.x2.tale[T.from] || {}).length > 0) || (!T.job && !T.pane && !T.vl && Object.keys(p.c.x2.tale[id] || {}).length > 0)); };
export function beginTale(p, id, opt = 0) {
  const T = has(TALES, id) ? TALES[id] : null, w = p.w; if (!T || p.dead || p.lock || p.z.stage) return; if (!taleOpen(p, id) || (T.draw && !p.paper)) return; if (p.z.inst && !p.z.home && !p.z.vil) return p.note('Not from in here.', 'warn'); if (p.trade || p.shop) return p.note('Finish your trade first.', 'warn'); const sp = T.spot, here = sp && sp[0] === p.z.map && Math.hypot(sp[1] + 0.5 - p.x, sp[2] + 0.5 - p.y) < 3; if (!here && w.now - p.lastHit < 4) return p.note('Not in the middle of a fight.', 'warn');
  const folk = [p]; if (p.party && p.party.lead === p && !T.alone) for (const q of p.party.m) if (folk.length < (T.folk || 9) && q !== p && q.z === p.z && !q.dead && !q.trade && !q.shop && D2(p, q) < 14) folk.push(q); const S = new Stage(w, p, id, T.deal && T.train ? { n: opt } : null); S.opt = opt; S.open(folk); return S;
}
// quests that begin at a place in the world: walk there and you are asked
export function taleSpots(p, now) { p.calm = false; if (p.z.inst || p.lock || p.dead) return; for (const q in p.c.quests) { const Q = has(QUESTS, q) ? QUESTS[q] : null, id = Q && Q.goals[0].scene; if (!id || p.c.quests[q][0]) continue; const s = TALES[id].spot; if (s && s[0] === p.z.map && Math.hypot(s[1] + 0.5 - p.x, s[2] + 0.5 - p.y) < 5.5) p.calm = true; /* nothing picks a fight next to a waiting scene */ if (s && s[0] === p.z.map && Math.hypot(s[1] + 0.5 - p.x, s[2] + 0.5 - p.y) < 2.2) { if (p.spotAt !== id) { p.spotAt = id; p.send({ t: 'sc', a: 'offer', id }); } return; } } p.spotAt = ''; }

useStart((p, id) => beginTale(p, id), count);
const S0 = (N, p, e) => N.w.walk(p, findPath(p.z.m, p.x, p.y, e.x, e.y));
export const STAGE_OPS = {
  scene(p, m) {
    if (m.a === 'use' && p.z && !p.z.stage) { const e = p.z.ents.get(m.id); if (e && e.odd) return void lookOdd(p, e); if (e && e.stray) return void openStray(p, e, count); }
    if (m.a === 'prologue') { const c = p.c; if (c.level === 1 && !c.done.length && !Object.keys(c.quests).length) { c.quests.p0 = [0]; if (!beginTale(p, 'p0')) delete c.quests.p0; } return; } if (m.a === 'start') return void beginTale(p, m.id, Number.isInteger(m.n) ? m.n : 0); const V = p.z && p.z.vil; if (V && m.a === 'use') { const e = p.z.ents.get(m.id); if (!e || !e.use || !e.on || p.dead || p.lock) return; if (D2(p, e) > (e.reach || 2.8)) { p.tgt = null; p.intent = null; return void p.w.walk(p, findPath(p.z.m, p.x, p.y, e.x, e.y)); } p.w.halt(p); return e.on(p); } const N = p.z && p.z.happen; if (N && m.a === 'use') { const e = p.z.ents.get(m.id); if (!e || !e.use || !e.on || p.dead || p.lock) return; if (e.k !== 'n' && D2(p, e) > 2.6) { p.tgt = null; p.intent = null; return S0(N, p, e); } N.w.halt(p); return e.on(p); } const S = p.z && p.z.stage; if (!S) return; if (m.a === 'quit') { if (p === S.hero) return S.close(); const b = p.stageBack || { map: 'haven', x: 30.5, y: 36.5 }; p.lock = false; p.stageBack = null; p.enter(b.map, b.x, b.y); return; }
    if (p !== S.hero && S.T.coop && m.a === 'use' && !p.lock && !p.dead) { const e = p.z.ents.get(m.id); if (!e || !e.use || !e.on) return; if (!e.far && D2(p, e) > 2.6) return S.w.walk(p, findPath(p.z.m, p.x, p.y, e.x, e.y)); return e.on(e, p); }
    if (p !== S.hero) return; const q = S.wait; if (m.a === 'done' && S.over && S.after && S.w.now < S.over - 60) { S.over = S.w.now; return; } if (S.over || !q) return;
    if (m.a === 'next' && q.kind === 'line' && m.k === q.k) S.pull(true); else if (m.a === 'perf' && q.kind === 'perf' && m.k === q.k) S.pull(clamp(Math.round(+m.n) || 0, 0, 100)); else if (m.a === 'pick' && q.kind === 'ask' && m.k === q.k && Number.isInteger(m.n) && m.n >= 0 && m.n < q.o.length) S.pull(m.n);
    else if (m.a === 'use' && !p.lock) { const e = p.z.ents.get(m.id); if (!e || !e.use) return; if (!e.far && D2(p, e) > 2.6) { p.tgt = null; p.intent = null; return S.w.walk(p, findPath(p.z.m, p.x, p.y, e.x, e.y)); } if (!e.far) S.w.halt(p); S.used = e; if (e.on) e.on(e); }
  },
};
export { TALES, TALE_IDS, walkable };
