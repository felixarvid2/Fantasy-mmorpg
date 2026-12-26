// Happenings: small scripted scenes out in the open, for whoever is near. They use the same stage directions as the tales
// (shared/stage.js), but nobody is locked in: walk up and you are part of it, walk off and you are not. Choices are made with the feet.
import { Stage } from './stage.js';
import { MAPS, walkable } from './maps.js';
import { MOBS } from './monsters.js';
import { mobXp } from './formulas.js';
import { count } from './systems.js';
import { ASKED } from './riddles.js';
import { more } from './happen2.js';
import { streets } from './happen3.js';
import { skies } from './happen4.js';
import { more8 } from './happen8.js';
import { more7 } from './happen7.js';
import { crowds } from './happen5.js';
import { chores } from './happen6.js';

const D = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), R = (a, b) => a + Math.random() * (b - a), pick = (a) => a[Math.floor(Math.random() * a.length)], mix = (a) => a.map((v) => [Math.random(), v]).sort((x, y) => x[0] - y[0]).map((v) => v[1]);
export const NEAR = 21, TOWNS = ['haven', 'vael'];

export class Happening {
  constructor(w, z, id, x, y) {
    Object.assign(this, { w, z, id, x, y, H: HAPPENINGS[id], mem: {}, easy: 0, fails: 0, loops: new Set(), actors: new Set(), rings: new Map(), beams: new Map(), eyes: new Set(), bits: new Set(), foes: [], score: new Map(), t0: w.now, tag: 0, cp: 0, empty: 0, slow: 0 }); this.name = this.H.name; const L = z.def.lv || [20, 30]; this.lv = Math.round(L[0] + (L[1] - L[0]) * 0.6); z.happen = this;
    w.all({ t: 'sys', c: 'boss', m: `${this.H.call.replace('%', z.def.name)}` }); for (const p of z.players) this.tell(p); if (this.H.calm) for (const m of z.mobs) if (m.tgt && !m.boss && !m.raid && D(m, this) < 14) { m.tgt = null; m.back = true; w.walk(m, [[m.hx, m.hy]]); } this.gen = this.H.run(this); this.pull();
  }
  get hero() { const l = this.crowd(); return l.length ? pick(l) : [...this.z.players][0]; }
  crowd(r = NEAR) { return [...this.z.players].filter((p) => !p.dead && D(p, this) < r); }
  tell(p) { p.send({ t: 'hap', on: 1, id: this.id, n: this.name, x: this.x, y: this.y }); }
  send(m) { for (const p of this.eyes) p.send(m); }
  near(e, m) { this.send(m); }
  block() {}
  cut() {} cam() {}
  add(p, n = 1) { if (p) this.score.set(p, (this.score.get(p) || 0) + n); }
  at(dx, dy, r = 1.2) { return this.z.freeSpot(this.x + dx, this.y + dy, r); }
  spotAround(a, b, near = this) { for (let i = 0; i < 40; i++) { const q = R(0, 6.28), d = R(a, b), x = near.x + Math.cos(q) * d, y = near.y + Math.sin(q) * d; if (walkable(this.z.m, x, y)) return [x, y]; } return [this.x, this.y]; }
  cast(o) { const a = Stage.prototype.cast.call(this, o); this.bits.add(a); return a; }
  prop(s, x, y, o = {}) { const e = Stage.prototype.prop.call(this, s, x, y, { ...o, solid: false }); this.bits.add(e); return e; }
  foe(mob, x, y, o) { const m = Stage.prototype.foe.call(this, mob, x, y, { tgt: true, ...o }); this.foes.push(m); return m; }
  drop(e) { if (e && this.z.ents.has(e.id)) this.z.remove(e, 0); this.bits.delete(e); this.actors.delete(e); }
  ring(id, x, y, r, c = 'gold', o = {}) { const m = x == null ? { t: 'sc', a: 'ring', id } : { t: 'sc', a: 'ring', id, x: +x.toFixed(2), y: +y.toFixed(2), r, c, ...o }; if (x == null) this.rings.delete(id); else this.rings.set(id, m); this.send(m); }
  beam(id, a, b, c = 'red', o = {}) { Stage.prototype.beam.call(this, id, a, b, c, o); }
  use(e, m, f) { e.use = m; e.on = (p) => { if (p && !this.done) f(p, e); }; for (const p of this.z.players) p.anew(e); return e; }
  hold(p, k) { if (this.done && k) return; p.carry = k || ''; this.w.halt(p); this.send({ t: 'sc', a: 'carry', i: p.id, k: k || '' }); }
  *talk(who, m, s) { const sec = s || 1.8 + m.length * 0.052; if (who.id) who.say(m, sec); this.radio(who, m, sec); yield this.sec(sec); }
  // stand where you agree
  *vote(who, q, opts, time = 12) {
    const n = opts.length, C = ['gold', 'cyan', 'violet', 'green'], P = opts.map((_, i) => { const a = Math.PI * 0.25 + (i - (n - 1) / 2) * 0.95; for (let r = 3.8; r > 2; r -= 0.4) for (const o of [0, 0.12, -0.12, 0.24, -0.24]) { const x = this.x + Math.cos(a + o) * r, y = this.y + Math.sin(a + o) * r; if (walkable(this.z.m, x, y)) return [x, y]; } return [this.x + Math.cos(a) * 3.8, this.y + Math.sin(a) * 3.8]; }); this.radio(who, q, Math.min(time, 11)); const votes = () => { const v = opts.map(() => 0); for (const p of this.crowd()) P.forEach(([x, y], i) => { if (Math.hypot(p.x - x, p.y - y) < 1.75) v[i]++; }); return v; }; let nx = 0; const draw = this.loop((dt, now) => { if (now < nx) return; nx = now + 0.5; const v = votes(), s = Math.max(1, v.reduce((a, b) => a + b, 0)); P.forEach(([x, y], i) => this.ring(`v${i}`, x, y, 1.7, C[i], { m: opts[i], fill: v[i] / s })); }); this.goal('Stand on your answer', { time });
    const w = this.sec(time); w.auto = (r) => { for (const p of this.crowd()) this.w.warpTo(p, ...P[Math.floor(((r * 7.3 + (this.autoVote ?? 0)) % 1) * n)]); }; yield w; this.unloop(draw); const v = votes(), b = Math.max(...v), who2 = P.map(([x, y]) => this.crowd().filter((p) => Math.hypot(p.x - x, p.y - y) < 1.75)); P.forEach((_, i) => this.ring(`v${i}`)); this.goal(); this.voters = who2; return b ? pick(v.map((k, i) => (k === b ? i : -1)).filter((i) => i >= 0)) : -1;
  }
  tick(dt, now) {
    if (this.done) return; this.now = now; for (const a of this.actors) if (a.path && !this.w.stuck(a)) this.w.step(a, dt);
    if (now > this.slow) { // who can see this
      this.slow = now + 0.5; for (const p of this.z.players) { const on = D(p, this) < NEAR + 4; if (on && !this.eyes.has(p)) { this.eyes.add(p); if (this.goalMsg && this.goalMsg.m) p.send(this.goalMsg); for (const m of this.rings.values()) p.send(m); } else if (!on && this.eyes.has(p)) { this.eyes.delete(p); this.unsee(p); } if (on && !p.dead) this.mem[p.id] = (this.mem[p.id] || 0) + 0.5; } for (const p of this.eyes) if (p.z !== this.z || p.gone) this.eyes.delete(p); this.empty = this.crowd().length ? 0 : this.empty + 0.5; if (this.empty > 90) return this.end(false, '');
    }
    for (const f of [...this.loops]) if (this.loops.has(f)) { f(dt, now); if (this.done) return; }
    const q = this.wait; if (!q) return; let v = null; if (q.done) v = q.done(now); if (v == null && q.until && now >= q.until) v = q.late ?? false; if (v != null) this.pull(v);
  }
  pull(v) { while (this.gen && !this.done) { const n = this.gen.next(v); if (n.done) return this.end(n.value !== false, typeof n.value === 'string' ? n.value : ''); v = undefined; const q = n.value; if (!q) continue; this.wait = q; if (q.begin) q.begin(); return; } }
  later(sec, f) { this.z.later.push({ t: this.w.now + sec, f: () => { if (!this.done) f(); } }); }
  unsee(p) { if (p.carry) this.hold(p, ''); p.send({ t: 'sc', a: 'goal' }); for (const id of this.rings.keys()) p.send({ t: 'sc', a: 'ring', id }); }
  end(won, line) {
    if (this.done) return; this.done = true; this.gen = null; this.z.happen = null; for (const p of this.z.players) if (this.eyes.has(p) || p.carry) this.unsee(p); for (const e of this.bits) if (this.z.ents.has(e.id)) { this.fx('poof', e.x, e.y); this.z.remove(e, 0); } for (const m of this.foes) if (!m.dead && this.z.mobs.has(m)) this.z.remove(m, 1); for (const p of this.z.players) p.send({ t: 'hap', on: 0, won: won ? 1 : 0 });
    const l = [...this.z.players].filter((p) => this.score.get(p) > 0 || this.mem[p.id] > 25), best = Math.max(1, ...this.score.values()); if (!won || !l.length) { if (l.length || this.eyes.size) this.send({ t: 'sys', c: 'info', m: line || this.H.lost }); return; } this.w.all({ t: 'sys', c: 'boss', m: line || this.H.won });
    for (const p of l) { const k = 0.55 + 0.45 * Math.min(1, (this.score.get(p) || 0) / best), x = mobXp(Math.min(this.lv, p.c.level + 5)) * 26 * k; p.gain(x * this.w.xpRate, x * 0.8 * this.w.xpRate); const cr = Math.round((60 + this.lv * 22) * k); p.c.cr += cr; p.send({ t: 'got', it: 'credits', n: cr }); for (const [it, n] of [['seal', this.lv > 40 ? 3 : 2], ...(Math.random() < 0.3 ? [[pick(['staralloy', 'aetherore', 'clover', 'riftshard', 'tonic']), 1]] : []), ...(this.gift ? [this.gift] : [])]) if (p.give({ id: it, n })) p.send({ t: 'got', it, n }); const h = (p.c.x2.hap = p.c.x2.hap || {}); h[this.id] = (h[this.id] || 0) + 1; count(p, 'hap'); count(p, 'hapKinds', Object.keys(h).length, true); p.dirty = true; p.bag(); p.me(); }
  }
}
Object.setPrototypeOf(Happening.prototype, Stage.prototype);

const kin = (S, big) => { const k = Object.keys(S.z.def.mobs || {}).filter((m) => !MOBS[m].boss && !MOBS[m].still); return k.length ? (big ? k.sort((a, b) => MOBS[b].level - MOBS[a].level)[Math.floor(Math.random() * Math.min(3, k.length))] : pick(k)) : 'glimmop'; };

export const HAPPENINGS = {
  // an owl with questions
  riddle: {
    name: 'The Owl Who Asks', calm: 1, call: 'A very large owl has landed in %, and it is clearing its throat.', won: 'The Owl Who Asks has flown off, rather impressed.', lost: 'The owl sighs, and flies off to find somebody cleverer.',
    *run(S) {
      const owl = S.beast('hourowl', S.x, S.y, { name: 'Professor Strix', scale: 1.7, d: 1 }); yield* S.talk(owl, 'Good. An audience. Gather round. Standing is participating.', 7); const Q = mix(ASKED).slice(0, 5); let right = 0;
      for (let i = 0; i < 5; i++) { const [q, ok, ...no] = Q[i], o = mix([ok, ...no]); S.autoVote = Math.random(); yield* S.vote(owl, `${['First', 'Second', 'Third', 'Fourth', 'Last'][i]}: ${q}`, o, 13); const k = o.indexOf(ok), W = S.voters; for (const p of W[k]) { S.add(p, 1); S.fx('burst', p.x, p.y, { c: 'gold', n: 24, z: 30 }); } W.forEach((l, j) => { if (j !== k) for (const p of l) { S.fx('bolt', p.x, p.y, { c: 'volt' }); S.burn(p, 0.12, 'a wrong answer', 'volt'); } }); if (W[k].length) right++; S.sfx(W[k].length ? 'good' : 'bad'); owl.emote(W[k].length ? 1 : 2); yield* S.talk(owl, `${W[k].length ? pick(['Correct.', 'Quite so.', 'Hm! Yes.']) : pick(['No.', 'Dear me.', 'And they gave you a sword?'])} ${ok}.`, 3.6); }
      if (right < 2) return false; yield* S.talk(owl, right === 5 ? 'All five. I shall have to write new ones. I have not written new ones since the war.' : 'Not hopeless. Not hopeless at all.', 4); return true;
    },
  },
  // a small robot, a long way from home
  stray: {
    name: 'Lost Property', call: 'Someone small and made of tin is lost in %.', won: 'A small tin somebody got home safely. It has asked for your names, to put in a drawer.', lost: 'The small robot went back into its box to think about it.',
    *run(S) {
      const b = S.npc('robot', 'Lost Property No. 9', S.x, S.y, { scale: 0.8, speed: 2.2, bar: 1 }); let hp = 1; b.hpMax = 100; b.hp = 100; yield* S.talk(b, 'HELLO. I AM LOST PROPERTY. I AM NOT LOST. I AM MISPLACED. WILL YOU WALK WITH ME? THE DARK IS FULL OF TEETH.', 7); const say = ['THAT IS A FLOWER. I HAVE A PICTURE OF ONE OF THOSE.', 'DO YOU ALSO HAVE A SHELF? EVERYBODY SHOULD HAVE A SHELF.', 'I AM NOT SCARED. MY KNEES ARE LOOSE.', 'IS IT FAR? DO NOT TELL ME. IS IT, THOUGH?'], show = () => S.goal('Walk with Lost Property. Keep them off it', { bar: Math.max(0, hp), on: b });
      const hurt = S.loop((dt, now) => { let n = 0; for (const m of S.foes) if (!m.dead && D(m, b) < 2.6) n++; if (n) { hp -= dt * 0.035 * n; b.hp = Math.max(1, hp * 100); if (now > (hurt.n || 0)) { hurt.n = now + 0.9; b.play('hurt', 0.3); S.near(b, { t: 'dmg', a: 0, b: b.id, d: [n * 3], c: 0, el: 'neutral', k: 'dot', hp: Math.ceil(b.hp) }); show(); } } S.x = b.x; S.y = b.y; });
      for (let leg = 0; leg < 4; leg++) { const [x, y] = S.spotAround(7, 11, b); show(); b.walk(x, y); b.say(say[leg], 4); const w = S.till(() => (hp <= 0 ? 'dead' : !b.path || null), 25); yield w; if (hp <= 0) return false; const n = 2 + Math.min(4, S.crowd().length), f = []; b.emote(0); for (let i = 0; i < n; i++) { const [a, c] = S.spotAround(5, 7, b), m = S.foe(kin(S), a, c, { hp: 0.8 }); S.fx('poof', a, c); m.walkTo = b; f.push(m); } const q = S.slay(f, 60), a0 = q.auto; q.done0 = q.done; q.done = () => (hp <= 0 ? 'dead' : q.done0()); q.auto = a0; yield q; if (hp <= 0) return false; for (const p of S.crowd(12)) S.add(p, 1); }
      S.unloop(hurt); S.goal(); const box = S.prop('crate', b.x + 1.2, b.y, { glow: 'gold' }); void box; yield* S.talk(b, 'THIS IS MY BOX. IT HAS MY NUMBER ON IT. YOU BROUGHT ME ALL THE WAY TO MY NUMBER.', 5); b.emote(1); return true;
    },
  },
  // catch me
  thief: {
    name: 'Stop, Thief!', calm: 1, call: 'Somebody has stolen the Haven tax money, and is running very fast through %.', won: 'The tax money is back. Most of it. Do not look at us like that.', lost: 'The thief got clean away, and has bought a boat.',
    *run(S) {
      const t = S.npc('thief', 'Quick Nick', S.x, S.y, { speed: 5.4 }); let got = 0; const NEED = 6; yield* S.talk(t, 'You will never catch me! I have been running since I was SIX!', 4); const mv = S.loop((dt, now) => { if (now < (t.rest || 0)) return; let q = null, b = 7; for (const p of S.crowd(40)) { const d = D(p, t); if (d < b) { b = d; q = p; } } if (q && b < 1.35) { got++; S.add(q, 2); const cr = 20 + S.lv * 4; q.c.cr += cr; q.send({ t: 'got', it: 'credits', n: cr }); q.me(); S.fx('burst', t.x, t.y, { c: 'gold', n: 30, z: 20 }); S.sfx('coin'); t.say(pick(['Not the ankle!', 'Unhand me! Rehand me the MONEY!', 'That was a decoy bag!', 'Ow! Fair. Ow!']), 2); S.fx('poof', t.x, t.y); t.at(...S.spotAround(6, 10, S)); S.fx('poof', t.x, t.y); t.rest = now + 1.1; show(); return; } if (now > (t.turn || 0) && (q || !t.path)) { t.turn = now + (q ? 0.5 : 1.5); let x, y, best = -1; for (let i = 0; i < 9; i++) { const s = S.spotAround(2, 13), d = q ? Math.hypot(s[0] - q.x, s[1] - q.y) + R(0, 3) : R(0, 5); if (d > best) { best = d; [x, y] = s; } } t.walk(x, y, S.crowd().length > 2 ? 5.6 : 4.5); } });
      const end = S.w.now + 80, show = () => S.goal('Run into the thief', { n: got, of: NEED, time: end - S.w.now, on: t }); show(); const w = S.till(() => got >= NEED || null, 80, () => { const p = S.hero; if (p) S.w.warpTo(p, t.x, t.y); }), ok = yield w; S.unloop(mv); S.goal(); if (!ok) { yield* S.talk(t, 'Ha! Tell them... tell them it was... hff... EASY.', 3); return false; } S.w.halt(t); yield* S.talk(t, 'All right! All RIGHT! Take it! It is mostly receipts!', 3.4); return true;
    },
  },
  // she dropped herself
  star: {
    name: 'A Star, in Pieces', call: 'A star has fallen in %. It seems to be all right. It seems to be crying.', won: 'There is a new star tonight. If you wave, it blinks.', lost: 'The little star sat until morning, and then you could not see it any more.',
    *run(S) {
      S.sfx('whoosh'); S.shake(6); S.fx('boom', S.x, S.y, { c: 'light', r: 3 }); const s = S.beast('starspawn', S.x, S.y, { name: 'Pip, a Star', scale: 0.9 }); yield* S.talk(s, 'I fell off. I was looking at you, and I leaned too far. And now I am all over the place.', 5.5); let got = 0; const N = 6 + Math.min(4, S.crowd().length); const make = () => { const [x, y] = S.spotAround(5, 13), e = S.prop('cry_c', x, y, { glow: 'gold', lift: 6, scale: 0.8 }); S.fx('rise', x, y, { c: 'light', n: 14 }); return S.use(e, 'Pick up a piece of star', (p) => { if (p.carry) return p.note('Your hands are full of star.', 'info'); S.drop(e); L.delete(e); S.hold(p, 'cry_c'); p.note('Warm. It hums. Take it to Pip.', 'info'); }); }, L = new Set(); for (let i = 0; i < N; i++) L.add(make()); const end = S.w.now + 110, show = () => S.goal('Carry the pieces of star back to Pip', { n: got, of: N, time: end - S.w.now, on: s }); show(); let half = 0;
      const f = S.loop((dt, now) => { for (const p of S.crowd()) if (p.carry === 'cry_c' && D(p, s) < 2.1) { S.hold(p, ''); got++; S.add(p, 1); S.fx('burst', s.x, s.y, { c: 'light', n: 30, z: 26 }); S.sfx(`n${got % 4}`); s.say(pick(['That is my elbow!', 'Oh, I missed that one.', 'I am nearly ME.', 'Mind the point!']), 2.2); show(); } if (!half && got >= N / 2) { half = 1; s.say('Oh no. They can smell me now.', 3); const n = 2 + S.crowd().length; for (let i = 0; i < Math.min(8, n); i++) S.foe(kin(S), ...S.spotAround(8, 11), { hp: 0.7 }); } });
      const w = S.till(() => got >= N || null, 110, () => { const p = S.crowd()[0]; if (!p) return; if (p.carry) S.w.warpTo(p, s.x + 1, s.y); else { const e = [...L][0]; if (e) { S.w.warpTo(p, e.x, e.y); e.on(p); } } }), ok = yield w; S.unloop(f); S.goal(); if (!ok) return false; yield* S.talk(s, 'That is all of me! I can feel up again! Which way is it? Oh, it is UP.', 4); S.flash('#fff6d8', 900); S.fx('rise', s.x, s.y, { c: 'light', n: 60, r: 1.4 }); S.beam('up', [s.x, s.y], [s.x - 9, s.y - 9], 'gold', { z: 40 }); s.leave(); S.sfx('light'); yield S.sec(1); S.beam('up'); return true;
    },
  },
  // two of them, and one hill
  clash: {
    name: 'Two Kings, One Hill', calm: 1, call: 'Two enormous creatures are having an argument in %.', won: 'There is one king of the hill, and it owes you a favour.', lost: 'Both kings went home. The hill has declared independence.',
    *run(S) {
      const a = kin(S, true); let b = kin(S, true); for (let i = 0; i < 6 && b === a; i++) b = kin(S, true); const mk = (m, x, n) => S.beast(m, S.x + x, S.y - x * 0.4, { name: n, scale: 2.1, speed: 3 }), A = mk(a, -3.2, pick(['King Bartholomew', 'Queen Brunhild', 'Lord Humphrey'])), B = mk(b, 3.2, pick(['Emperor Norbert', 'Empress Dot', 'His Majesty Keith'])); A.face(B); B.face(A); let k = 0; const brawl = S.loop((dt, now) => { if (now < (brawl.n || 0)) return; brawl.n = now + 1.1; const [p, q] = k++ % 2 ? [A, B] : [B, A]; p.play('atk', 0.6); S.later(0.3, () => { q.play('hurt', 0.4); S.fx('burst', q.x, q.y, { c: 'fire', n: 16, z: 26 }); S.shake(3); }); });
      yield* S.talk(A, `This is MY hill. I sat on it FIRST.`, 3.6); yield* S.talk(B, 'You sat on it because I got UP. To get you a SANDWICH.', 4); const v = yield* S.vote(B, 'You! Small ones! Whose hill is it?', [A.name, B.name], 13); S.unloop(brawl); if (v < 0) { yield* S.talk(A, 'They do not care. NOBODY cares about our hill, Norbert.', 3.4); return false; } const [w, l] = v ? [B, A] : [A, B]; yield* S.talk(l, 'TRAITORS! I will sit on ALL of you!', 3); const n = Math.max(1, S.crowd().length), f = S.foe(l.mob, l.x, l.y, { name: l.name, hp: 7 + n * 5, atk: 1.25, scale: 2.1 }); S.drop(l); S.follow = () => {}; S.fighter(w, { hit: 0.018, every: 1.4, reach: 2.4, range: 20 }); S.goal(`Help ${w.name}`, { on: w }); S.loop((dt, now) => { if (f.dead || now < (f.sp || (f.sp = now + 3))) return; f.sp = now + 4.5; for (const p of S.crowd(12)) if (Math.random() < 0.7) S.boom(p.x, p.y, 1.7, { warn: 1.2, pct: 0.16, el: 'terra', what: 'a large royal behind' }); });
      const q = S.slay([f], 150), ok = yield q; S.goal(); if (!ok) return false; for (const p of S.crowd()) S.add(p, 1); yield* S.talk(w, 'MINE! My hill! ...It is quite small, really, when you are alone on it. Do you want a sandwich?', 5); return true;
    },
  },
  // do not wake it
  hush: {
    name: 'Tiptoe', calm: 1, call: 'Something very big is asleep on a heap of gold in %. Shh.', won: 'The big one is still asleep. The heap is a good deal smaller.', lost: 'It woke up. It counted. It is not happy.',
    *run(S) {
      const g = S.beast(kin(S, true), S.x, S.y, { name: 'Zzz', scale: 2.6 }); let got = 0, awake = false, at = 0, nx = S.w.now + 6, wakes = 0; const N = 8 + Math.min(8, S.crowd().length * 2), was = new Map(), L = new Set(), end = S.w.now + 90, show = () => S.goal(awake ? 'IT IS LISTENING. Do not move' : 'Take the gold. Freeze when the snoring stops', { n: got, of: N, time: Math.max(1, end - S.w.now), q: 1 }); S.radio('', 'It snores. As long as it snores, you may walk. When it stops snoring, so do you. Stop, that is.', 7);
      for (let i = 0; i < N; i++) { const a = (i / N) * 6.28, [x, y] = S.at(Math.cos(a) * R(2.4, 5.5), Math.sin(a) * R(2.4, 5.5), 0.6), e = S.prop(pick(['ore_a', 'ore_c', 'fu_chest', 'cry_a']), x, y, { glow: 'gold', scale: 0.8 }); L.add(e); S.use(e, 'Take it, quietly', (p) => { if (awake) return; S.drop(e); L.delete(e); got++; S.add(p, 1); const cr = 20 + S.lv * 5; p.c.cr += cr; p.send({ t: 'got', it: 'credits', n: cr }); p.me(); S.sfx('blip'); show(); }); } show();
      const f = S.loop((dt, now) => { if (now > nx) { awake = !awake; at = now; nx = now + (awake ? R(1.8, 3) : R(3, 6)); g.say(awake ? '...?' : 'zzzZZZzzz', awake ? 2 : 3); S.sfx(awake ? 'tick' : 'whoosh'); if (awake) { g.emote(0); S.ring('ear', g.x, g.y, 9, 'red'); was.clear(); } else S.ring('ear'); show(); } if (!awake && now > (f.z || 0)) { f.z = now + 3; g.say('zzzZZZzzz', 2.4); } if (awake && now > at + 0.7) for (const p of S.crowd(9)) { const o = was.get(p); was.set(p, [p.x, p.y]); if (o && Math.hypot(o[0] - p.x, o[1] - p.y) > 0.02 && now > (p.hushAt || 0)) { p.hushAt = now + 2; wakes++; g.face(p); g.play('atk', 0.6); S.boom(p.x, p.y, 1.8, { warn: 0.4, pct: 0.3, el: 'terra', what: 'a very large paw' }); S.shake(6); g.say('WHO IS THAT', 2); } } });
      const w = S.till(() => (got >= N ? 'all' : wakes > 5 + S.crowd().length * 2 ? 'up' : null), 90, () => { const e = [...L][0], p = S.crowd()[0]; if (e && p && !awake) { S.w.warpTo(p, e.x, e.y + 0.3); e.on(p); } }), r = yield w; S.unloop(f); S.goal(); S.ring('ear'); if (r === 'up') { const m = S.foe(g.mob, g.x, g.y, { name: 'Not Asleep', hp: 5 + S.crowd().length * 3, scale: 2.4 }); S.drop(g); S.goal('It is awake. Oh dear'); const ok = yield S.slay([m], 90); if (!ok) return false; return 'The big one is asleep again, in a manner of speaking.'; } return got >= N / 2;
    },
  },
  // pass the bucket
  fire: {
    name: 'Bucket Chain', calm: 1, maps: ['meadow', 'rustwood', 'dome', 'gloam', 'coast', 'mire', 'orchard'], call: 'Smoke over %! Bring your hands!', won: 'The fire is out. Everyone smells of soup and glory.', lost: 'It burned itself out, in the end. The grass will be back in spring.',
    *run(S) {
      const w = S.prop('well', S.x, S.y); let out = 0, heat = 0.3; const L = new Set(), N = 8 + Math.min(8, S.crowd().length * 2), kid = S.npc('kid', 'Wren', S.x + 1.6, S.y + 1.4, { scale: 0.8, speed: 4 }), show = () => S.goal('Fill a bucket at the well. Throw it on the fires', { bar: heat, n: out, of: N, q: 1, on: w }); const light = (x, y) => { const e = S.prop('bush_b', x, y, { lit: true, glow: 'red' }); L.add(e); return S.use(e, 'Throw the water', (p) => { if (p.carry !== 'st_bucket') return p.note('You need water.', 'warn'); S.hold(p, ''); L.delete(e); S.drop(e); out++; heat = Math.max(0, heat - 0.05); S.add(p, 1); S.fx('burst', x, y, { c: 'frost', n: 30 }); S.fx('rise', x, y, { c: 'neutral', n: 20 }); S.sfx('splash'); show(); }); }; S.use(w, 'Fill a bucket', (p) => { if (!p.carry) { S.hold(p, 'st_bucket'); S.sfx('splash'); } }); for (let i = 0; i < 4; i++) light(...S.spotAround(5, 9)); show(); yield* S.talk(kid, 'It started by itself! It was NOT me! It was a LITTLE bit me!', 4);
      const f = S.loop((dt, now) => { heat += dt * 0.0045 * L.size; if (now > (f.n || 0)) { f.n = now + 5.5; if (L.size < 8 && out + L.size < N) { const e = pick([...L]); light(...(e ? S.spotAround(1.5, 3.5, e) : S.spotAround(5, 9))); } show(); kid.say(pick(['Over THERE!', 'Two hands!', 'You are so WET!', 'It is getting worse! You are doing great!']), 2.6); } for (const p of S.crowd()) for (const e of L) if (D(p, e) < 0.9 && now > (p.hotAt || 0)) { p.hotAt = now + 1; S.burn(p, 0.06, 'a bush', 'fire'); } });
      const q = S.till(() => (out >= N ? 'won' : heat >= 1 ? 'lost' : null), 0, () => { const p = S.crowd()[0], e = [...L][0]; if (p && !p.carry) w.on(p); else if (p && e) { S.w.warpTo(p, e.x + 1, e.y); e.on(p); } }), r = yield q; S.unloop(f); S.goal(); if (r !== 'won') return false; yield* S.talk(kid, 'We did it! Can we do it AGAIN?', 3); return true;
    },
  },
  // a very bad orchestra
  band: {
    name: 'The Worst Band in the World', calm: 1, call: 'A band is setting up in %. Nobody asked them to.', won: 'The Worst Band in the World played an encore, and somebody clapped.', lost: 'The band has broken up over artistic differences.',
    *run(S) {
      const c = S.npc('conductor', 'Maestro Flump', S.x, S.y, { d: 1 }), P = [[-3, 2.4], [-0.6, 4], [2, 3.4], [4, 1]].map(([x, y], i) => { const [a, b] = S.at(x, y, 0.3), e = S.prop(`st_chime${i + 1}`, a, b, { glow: ['red', 'gold', 'green', 'cyan'][i] }); e.v = i; return e; }), COL = ['rose', 'gold', 'terra', 'cyan']; yield* S.talk(c, 'You! And you! You are the orchestra now! The last one ran away! Play what I play!', 5); let miss = 0; for (let n = 0; n < 4; n++) {
        const s = Array.from({ length: 3 + n }, () => Math.floor(Math.random() * 4)); S.goal('Listen', { n, of: 4 }); yield S.sec(0.8); for (const v of s) { S.sfx(`n${v}`); S.fx('ring', P[v].x, P[v].y, { c: COL[v], r: 1.3, s: 0.5 }); S.beam('m', [c.x, c.y], [P[v].x, P[v].y], ['red', 'gold', 'green', 'cyan'][v], { z: 26 }); yield S.sec(0.55); S.beam('m'); yield S.sec(0.12); } let k = 0, bad = false; const show = () => S.goal('Now you. Same notes, same order', { n: k, of: s.length, q: 1 }); show(); for (const e of P) S.use(e, 'Strike', (p) => { S.sfx(`n${e.v}`); S.fx('ring', e.x, e.y, { c: COL[e.v], r: 1.3, s: 0.5 }); if (bad || k >= s.length) return; if (s[k] === e.v) { k++; S.add(p, 1); show(); } else bad = true; });
        const q = S.till(() => (bad ? 'bad' : k >= s.length ? 'ok' : null), 25 + n * 4, (r) => { const p = S.crowd()[0]; if (p) P[r < 0.94 ? s[k] : 0].on(p); }), r = yield q; for (const e of P) S.use(e, '', () => {}); if (r !== 'ok') { miss++; S.sfx('bad'); c.emote(2); if (miss > 2) { yield* S.talk(c, 'I have never been so... no. I have. In Vael. But NEARLY never!', 3.6); return false; } yield* S.talk(c, pick(['That was a goose! You played a GOOSE!', 'No! No, no. Again! With FEWER wrong ones!']), 3); n--; } else { S.sfx('good'); c.emote(1); yield* S.talk(c, pick(['Bravo! I wept! I had something in my eye, but I ALSO wept!', 'YES! Like that! But LONGER!', 'My mother would have hated it! PERFECT!']), 2.8); } }
      S.goal(); for (let i = 0; i < 10; i++) { S.sfx(`n${pick([0, 1, 2, 3])}`); S.fx('burst', S.x + R(-5, 5), S.y + R(-5, 5), { c: pick(COL), n: 16, z: 50 }); yield S.sec(0.16); } return true;
    },
  },
  // it is warm, and it is moving
  egg: {
    name: 'Whatever Hatches', calm: 1, call: 'There is an egg the size of a cart in %. It is knocking.', won: 'It has hatched. It thinks that you are its mother. All of you.', lost: 'Nobody said anything, so the egg decided to stay in.',
    *run(S) {
      const e = S.prop('st_egg', S.x, S.y, { scale: 1.3, glow: 'gold' }), rg = { name: 'Junia', sprite: 'beastkeeper' }; const wob = S.loop((dt, now) => { if (now > (wob.n || 0)) { wob.n = now + 2.2; S.shake(2); S.sfx('tick'); S.fx('dust', S.x + R(-1, 1), S.y + 0.6); } }); yield* S.talk(rg, 'Nobody touch it! What you do in the next minute decides what comes out. That is how eggs work. I am nearly certain.', 6.5); const p = []; for (const [q, o] of [['It is cold. How do we warm it up?', ['Sit on it', 'Light a fire', 'Tell it a joke']], ['It has gone quiet. It is listening. What do we say?', ['"You are safe."', '"FIGHT ME."', '"Soup."']], ['It is cracking! What do we do with our hands?', ['Hold them out', 'Draw swords', 'Applaud']]]) { S.autoVote = Math.random(); const v = yield* S.vote(rg, q, o, 12); p.push(v); if (v >= 0) for (const w of S.voters[v]) S.add(w, 1); S.fx('ring', S.x, S.y, { c: ['light', 'fire', 'rose'][Math.max(0, v)], r: 3 }); S.sfx(v < 0 ? 'bad' : 'good'); if (v < 0 && p.every((k) => k < 0) && p.length > 1) return false; } S.unloop(wob); const n = [0, 1, 2].map((k) => p.filter((v) => v === k).length), top = n.indexOf(Math.max(...n)); S.sfx('door'); S.shake(8); S.flash('#fff', 500); S.fx('boom', S.x, S.y, { c: ['light', 'fire', 'gold'][top], r: 3 }); S.drop(e);
      if (top === 1) { S.radio(rg, 'You told it to FIGHT you. What did you THINK would happen?', 5); const m = S.foe(kin(S, true), S.x, S.y, { name: 'Your Own Fault', hp: 6 + S.crowd().length * 4, scale: 2.2, atk: 1.2 }); S.goal('Apologise to your child'); const ok = yield S.slay([m], 120); S.goal(); return ok ? 'It hatched angry. It has been hugged, firmly, and has gone to live on a farm.' : false; } if (top === 2) { for (let i = 0; i < 12; i++) { const k = S.beast(pick(['glimmop', 'puffcap', 'moonhare', 'pumpling', 'lullsheep']), S.x, S.y, { name: 'Baby', scale: 0.6, speed: 4 }); k.walk(...S.spotAround(2, 7)); k.emote(pick([1, 3])); yield S.sec(0.12); } yield* S.talk(rg, 'That is... that is twelve different animals. That is not how eggs work AT ALL.', 5); return 'It hatched. It was twelve of them. Nobody can explain it, and nobody is trying to.'; }
      const k = S.beast('lullsheep', S.x, S.y, { name: 'Little One', scale: 1.4, speed: 2.4 }); for (const w of S.crowd()) { k.walk(w.x, w.y); k.emote(1); S.fx('rise', w.x, w.y, { c: 'heal', n: 16 }); w.heal(w.hpMax); yield S.sec(0.9); } yield* S.talk(rg, 'Oh, look at it. It is going round to everybody. It is counting its mothers.', 4.6); return true;
    },
  },
  // snow, applied by hand
  snow: {
    name: 'Snowball Fight', calm: 1, maps: ['frost', 'yule'], call: 'The snow people of % have declared war. They are giggling.', won: 'The snow people have surrendered, and would like a rematch.', lost: 'You have snow down your neck. All of you do. They won.',
    *run(S) {
      const L = Array.from({ length: 3 + Math.min(4, S.crowd().length) }, (_, i) => S.beast('snowling', ...S.spotAround(5, 8), { name: ['Olle', 'Snorri', 'Frida', 'Flake', 'Bo', 'Pudding', 'Greta'][i], scale: 1.15, speed: 3.6 })), P = [0, 1, 2, 3].map((i) => S.prop('yl_drift', ...S.at(Math.cos(i * 1.57) * 3, Math.sin(i * 1.57) * 3, 0.6))); let us = 0, them = 0; const WIN = 12 + Math.min(12, S.crowd().length * 3), show = () => S.goal(`Snowballs! Them: ${them}`, { n: us, of: WIN, q: 1 }); for (const e of P) S.use(e, 'Make a snowball', (p) => { if (!p.carry) S.hold(p, 'yl_balls'); }); for (const a of L) S.use(a, 'Throw!', () => {}); yield* S.talk(L[0], 'WAR! Snow war! No stones! No crying! GO!', 3.4); show(); const hit = (p) => { const a = L.filter((q) => D(q, p) < 6.5).sort((q, r) => D(q, p) - D(r, p))[0]; if (!a || p.carry !== 'yl_balls') return false; S.hold(p, ''); S.beam(`s${p.id}`, [p.x, p.y], [a.x, a.y], 'white', { z: 22 }); S.later(0.12, () => S.beam(`s${p.id}`)); us++; S.add(p, 1); S.fx('burst', a.x, a.y, { c: 'frost', n: 22, z: 20 }); a.play('hurt', 0.4); a.say(pick(['Bff!', 'My good side!', 'In the MOUTH!', 'Hee hee!']), 1.4); a.walk(...S.spotAround(4, 8)); S.sfx('frost'); show(); return true; }; for (const a of L) a.on = hit;
      const f = S.loop((dt, now) => { for (const a of L) { if (now > (a.th || (a.th = now + R(1, 4)))) { a.th = now + R(2.6, 4.6); const p = S.crowd(14).sort((q, r) => D(q, a) - D(r, a))[0]; if (!p) continue; a.face(p); a.play('atk', 0.5); const x = p.x, y = p.y; S.send({ t: 'tg', x, y, r: 1.1, ms: 900, el: 'frost' }); S.later(0.9, () => { S.fx('burst', x, y, { c: 'frost', n: 18 }); for (const q of S.crowd(14)) if (Math.hypot(q.x - x, q.y - y) < 1.1) { them++; S.burn(q, 0.03, 'a snowball', 'frost'); if (q.carry) S.hold(q, ''); show(); } }); } else if (!a.path && Math.random() < dt * 0.4) a.walk(...S.spotAround(4, 8)); } });
      const w = S.till(() => (us >= WIN ? 'us' : them >= WIN ? 'them' : null), 150, () => { const p = S.crowd()[0]; if (!p) return; if (!p.carry) S.hold(p, 'yl_balls'); else { S.w.warpTo(p, L[0].x + 1, L[0].y); hit(p); } }), r = yield w; S.unloop(f); S.goal(); if (r !== 'us') return false; yield* S.talk(L[0], 'We surrender! We are out of us!', 3); return true;
    },
  },
};
Object.assign(HAPPENINGS, more({ kin, R, pick, mix, D, walkable }), streets({ R, pick, D, walkable }), skies({ R, pick, walkable }), crowds({ R, pick, D, walkable }), chores({ R, pick, mix, D, walkable }), more7({ R, pick, mix, D, walkable }), more8({ R, pick, mix, D, walkable }));
export const HAP_IDS = Object.keys(HAPPENINGS);
export const HAP_OPS = { haps(p) { const h = p.c.x2.hap || {}; p.send({ t: 'haps', l: HAP_IDS.map((k) => { const H = HAPPENINGS[k], n = Number.isInteger(h[k]) ? h[k] : 0; return [H.name, H.maps || null, n ? H.won.replace('%', 'the place') : '', n]; }) }); } };

// ---- the clock: one at a time, somewhere where there are people
export function openHappening(w, z, id, x, y) { if (z.happen) z.happen.end(false, ''); return new Happening(w, z, id, x, y); }
export function tickHappen(w, now) {
  if (now < (w.nextHap ?? (w.nextHap = 170))) return; const Z = Object.values(w.zones).filter((z) => z.players.size && !z.inst && (z.def.lv || TOWNS.includes(z.map)) && !z.happen && !z.keep && !(w.rift && w.rift.z === z)); w.nextHap = now + 60; if (!Z.length || Object.values(w.zones).some((z) => z.happen)) return; const z = pick(Z), l = HAP_IDS.filter((k) => (z.def.lv ? !HAPPENINGS[k].maps || HAPPENINGS[k].maps.includes(z.map) : HAPPENINGS[k].maps && HAPPENINGS[k].maps.includes(z.map)) && k !== w.lastHap && !(HAPPENINGS[k].season && HAPPENINGS[k].season[z.map] && HAPPENINGS[k].season[z.map] !== w.season)), id = pick(l), at = place(z, HAPPENINGS[id].fits); if (!at) return; w.lastHap = id; w.nextHap = now + 330 + Math.random() * 180; openHappening(w, z, id, ...at);
}
// an open bit of ground, not too far from somebody
export function place(z, fits) { // `fits` is for those that need a floor of their own
  const P = [...z.players], m = z.m; let best = null, bs = 0; for (let i = 0; i < (fits ? 400 : 70); i++) { const p = pick(P), a = R(0, 6.28), d = R(9, 20), x = Math.floor(p.x + Math.cos(a) * d) + 0.5, y = Math.floor(p.y + Math.sin(a) * d) + 0.5; if (x < 9 || y < 9 || x > m.n - 9 || y > m.n - 9 || !walkable(m, x, y) || (fits && !fits(m, x, y))) continue; let free = 0; for (let b = -5; b <= 5; b++) for (let c = -5; c <= 5; c++) if (walkable(m, x + c, y + b)) free++; if ((m.portals || []).some((g) => Math.hypot(g.x - x, g.y - y) < 7)) free -= 60; if (!z.def.lv && m.npcs.some((g) => Math.hypot(g.x - x, g.y - y) < 4)) free -= 40; if (free > bs) { bs = free; best = [x, y]; } if (free > 112) break; } return bs > (z.def.lv ? 60 : 48) ? best : null;
}
void MAPS;
