// How the Sunday House is played. There are two bodies in every room, a big one and a small one. Alone, you are one of them and the other stands still, and
// you may change over whenever you like; with a friend, each of you is one. What the rooms are made of is in duo.js, and what they look like in playroom.js.
import { read, stand, down, sees, gaze, flight, won, advice, solve } from './duo.js';
import { HOUSE, BOOK, place } from './playroom.js';
import { findPath } from '../maps.js';
import { trOf } from '../classes.js';
import { ITEMS } from '../items.js';
const C = 'abc', MINI = 0.66, LIKE = (c) => ({ l: c.line, tr: trOf(c), sx: c.sex, h: c.hair, dy: c.dye });

export class Duo {
  // `rooms`: a list of numbers. Rooms from the story are 0 and up, rooms from the book 100 and up
  constructor(S) { this.S = S; S.duo = this; this.paper = S.draw || null; this.done = 0; this.turns = 0; this.shown = new Map(); this.S.loop((dt, now) => this.tick(dt, now)); this.twin = null; this.cast = null; S.rescue = null; }
  def(k) { return k >= 1000 ? { n: this.paper.n, by: this.paper.t != null ? `${this.paper.by}: ${this.paper.t} ${this.paper.t === 1 ? 'turn' : 'turns'}` : `Drawn by ${this.paper.by}`, map: this.paper.m, t: this.paper.t || 0 } : k >= 100 ? { n: `Room ${k - 99}`, map: BOOK[k - 100] } : HOUSE[k]; }
  at(i) { const R = this.R; return [R.ox + (i % R.w) + 0.5, R.oy + ((i / R.w) | 0) + 0.5]; }
  cell(e) { const R = this.R, x = Math.floor(e.x) - R.ox, y = Math.floor(e.y) - R.oy; return x < 0 || y < 0 || x >= R.w || y >= R.h ? -1 : y * R.w + x; }
  get state() { return { b: this.big.c, s: this.small.c, O: this.O.map((q) => q.c).sort((a, z) => a - z), full: this.full }; }
  body(p) { return this.big && this.big.e === p ? this.big : this.small && this.small.e === p ? this.small : null; }
  other(b) { return b === this.big ? this.small : this.big; }
  get mate() { return [...this.S.z.players].find((p) => p !== this.S.hero) || null; }
  // ---- setting a room out
  enter(k, o = {}) {
    const S = this.S, d = this.def(k); this.k = k; this.wipe(); const [ox, oy] = place(k), R = this.R = Object.assign(read(d.map), { ox, oy, k }); this.O = []; this.full = []; this.won = 0; this.busy = 0; this.turns = 0; this.moved = 0; this.way = null; this.flung = 0; this.t0 = S.w.now; this.look = []; this.gazeOn = new Map(); this.things = []; this.hush = 0;
    for (let i = 0; i < R.n; i++) {
      const c = R.c[i]; let s = ''; if (c === '~') this.put(i, '', 1); else if (c === ':') s = 'v_dnews'; else if (c === 'x') s = 'v_dmat0'; else if (c === '=' || c === 'm') { const h = '#=~'.includes(R.c[i - 1]) && '#=~'.includes(R.c[i + 1]), v = '#=~'.includes(R.c[i - R.w]) && '#=~'.includes(R.c[i + R.w]); s = `${c === 'm' ? 'vdhole' : 'vdrail'}_${v && !h ? 'x' : 'y'}`; } else if (c >= '1' && c <= '6') s = `v_dg_${C[(c - 1) % 3]}${c > 3 ? 1 : 0}`; else if (C.includes(c)) s = `v_dl_${c}0`; else if ('ABC'.includes(c) && c !== '.') s = `v_dh_${c.toLowerCase()}0`; else { const g = R.cats.find((e) => e[0] === i); if (g) s = `vdcat${g[1]}`; }
      if (s) this.put(i, s).kind = c;
    }
    for (const i of R.O) { const [x, y] = this.at(i), q = { c: i, e: S.prop('vt_block', x, y, { use: 'Push' }) }; q.e.on = (e, p) => this.lean(q, p || S.hero); this.O.push(q); }
    const mate = this.mate, a = { c: R.big, small: false }, b = { c: R.small, small: true }; if (!this.twin || this.twin.left) this.twin = null; if (mate && this.twin) { this.twin.leave(); this.twin = null; }
    const second = mate || this.cast || (this.twin = S.cast({ like: { ...LIKE(S.hero.c), co: S.hero.c.equip.costume ? ITEMS[S.hero.c.equip.costume.id].look : '' }, name: S.hero.c.name, x: 0, y: 0, mute: true })); const swap = o.role === 'small'; a.e = swap ? second : S.hero; b.e = swap ? S.hero : second; this.big = a; this.small = b;
    for (const q of [a, b]) { S.w.warpTo(q.e, ...this.at(q.c)); this.size(q); q.was = q.c; if (q.e.k === 'p') { q.e.meek = true; q.e.lock = !!S.z.hold; } } this.fresh(true); for (const p of S.z.players) p.send({ t: 'sc', a: 'cam', x: ox + R.w / 2, y: oy + R.h / 2, r: (R.w + R.h) / 2, ms: 300 }); this.hud(); return R;
  }
  put(i, s, solid = 0) { const S = this.S, [x, y] = this.at(i), q = { i, s, e: null }; if (s) q.e = S.prop(s, x, y); if (solid) S.block(x, y, 1); this.things.push(q); return q; }
  wipe() { const S = this.S; if (!this.R) return; for (const q of this.things) if (q.e) S.drop(q.e); for (const q of this.O) S.drop(q.e); for (const e of this.gazeOn.values()) S.drop(e); if (this.land) { S.drop(this.land); this.land = null; } S.ring('tip'); }
  size(b, now = 1) { b.e.mini = b.small ? 1 : 0; if (b.e.k !== 'p') b.e.scale = b.small ? MINI : 1; this.S.send({ t: 'sc', a: 'big', i: b.e.id, s: b.small ? MINI : 1, now }); }
  skin(q, s) { if (q.s !== s) { q.s = s; this.S.redo(q.e, { s }); } }
  // ---- after anything has moved: plates, doors, cats, and where each of them may walk
  fresh(quiet) {
    const S = this.S, R = this.R, T = this.state, on = [0, 1, 2].map((k) => down(R, T, k)), was = this.on || []; this.on = on; let clank = 0;
    for (const q of this.things) { const c = q.kind; if (!c) continue; if (C.includes(c) || 'ABC'.includes(c)) { const light = C.includes(c), hot = T.b === q.i || T.O.includes(q.i) || (light && T.s === q.i), s = `v_d${light ? 'l' : 'h'}_${c.toLowerCase()}${hot ? 1 : 0}`; if (s !== q.s) { clank = hot ? 1 : clank || -1; this.skin(q, s); } } else if (c >= '1' && c <= '6') { const k = (c - 1) % 3, inv = c > 3, shut = on[k] === inv && T.b !== q.i && T.s !== q.i && !T.O.includes(q.i); this.skin(q, `${shut ? 'vdgate' : 'v_dg'}_${C[k]}${inv ? 1 : 0}`); } else if (c === 'x') this.skin(q, `v_dmat${T.b === q.i || T.s === q.i ? 1 : 0}`); }
    if (!quiet && clank) S.sfx(clank > 0 ? 'clank' : 'step'); if (!quiet && on.some((v, i) => v !== was[i])) S.sfx('door');
    const G = new Set(gaze(R, T)); for (const [i, e] of this.gazeOn) if (!G.has(i)) { S.drop(e); this.gazeOn.delete(i); } for (const i of G) if (!this.gazeOn.has(i) && !'~'.includes(R.c[i])) this.gazeOn.set(i, S.prop('v_dlook', ...this.at(i)));
    this.lanes(T); const f = this.S.over || this.won ? -1 : flight(R, T); if (f !== this.landAt) { this.landAt = f; if (this.land) S.drop(this.land); this.land = f >= 0 ? S.prop('v_dland', ...this.at(f)) : null; this.hud(); }
  }
  lanes(T = this.state) { // two people, two ideas of what is in the way
    const z = this.S.z.m, R = this.R; for (const b of [this.big, this.small]) { const m = b.lane || (b.lane = { ...z }); m.block = new Uint8Array(z.block); const o = b.small ? T.b : T.s; let no = ''; for (let i = 0; i < R.n; i++) { const [x, y] = this.at(i), ok = i !== o && (stand(R, T, i, b.small) || i === b.c); m.block[(y | 0) * z.n + (x | 0)] = ok ? 0 : 1; no += ok ? '.' : '#'; } b.no = no; if (b.e.k === 'p') { b.e.lane = m; if (b.sent !== no) { b.sent = no; b.e.send({ t: 'duo', a: 'way', x: R.ox, y: R.oy, w: R.w, no }); } } }
  }
  hud() {
    const S = this.S, d = this.def(this.k), mate = this.mate; for (const p of S.z.players) { const b = this.body(p); p.send({ t: 'duo', a: 'hud', k: this.k, wide: this.R.w + this.R.h, n: d.n, small: b && b.small ? 1 : 0, mate: mate ? 1 : 0, up: this.landAt >= 0 && b && !b.small ? 1 : 0, turns: this.turns, par: d.t || 0, on: this.over || !b ? 0 : 1, book: S.id === 'sunday' ? 0 : 1, ask: this.ask && this.ask.p !== p && S.w.now < this.ask.t ? 1 : 0, vow: d.by || '' }); }
  }
  // ---- walking
  tick(dt, now) {
    if (!this.R || this.won || this.over) return; const S = this.S; for (const b of [this.big, this.small]) if (b.e.gone || b.e.z !== S.z) return this.alone(b); if (now < this.busy) return; let ch = 0;
    for (const b of [this.big, this.small]) { const c = this.cell(b.e); if (c === b.c) { b.going = 0; continue; } if (b.going) { if (!b.e.path) S.w.walk(b.e, [this.at(b.c)]); continue; } const T = this.state, bad = c < 0 || c === this.other(b).c || !stand(this.R, T, c, b.small); if (bad) { S.w.warpTo(b.e, ...this.at(b.c)); continue; } b.was = b.c; b.c = c; ch = 1; this.moved = 1; if (b.small && this.R.c[c] === ':') S.sfx('paper'); if (this.caught(b)) return; }
    if (ch) { this.fresh(); if (won(this.R, this.state)) this.win(); }
  }
  caught(by) { // the cat has seen the small one
    const S = this.S, R = this.R, i = sees(R, this.state); if (i < 0) return false; const s = this.small, [x, y] = this.at(i); this.busy = S.w.now + 0.9; S.w.halt(s.e); S.w.halt(by.e); S.sfx('zap'); S.beam('cat', [x, y], [s.e.x, s.e.y], 'lime', { z: 26 }); s.e.k === 'p' ? S.near(s.e, { t: 'em', i: s.e.id, e: 0 }) : s.e.emote(0); this.S.tally(S.hero, 'pounce');
    S.later(0.55, () => { S.beam('cat'); S.fx('poof', s.e.x, s.e.y); const T = this.state, safe = (k) => k !== T.b && stand(R, T, k, true) && sees(R, { ...T, s: k }) < 0; let at = safe(R.small) ? R.small : -1; if (at < 0) { const Q = [R.small], seen = new Set(Q); while (Q.length && at < 0) { const k = Q.shift(); for (const d of R.step) { const n = k + d; if (n >= 0 && n < R.n && !seen.has(n) && R.c[n] !== '#') { seen.add(n); Q.push(n); if (safe(n)) { at = n; break; } } } } } if (at < 0) at = s.was; s.c = at; S.w.warpTo(s.e, ...this.at(at)); S.fx('poof', ...this.at(at)); this.fresh(true); });
    if (!this.told) { this.told = 1; S.radio(this.voice || 'Odile', 'It is only a tin cat. It carries the small one back to where they started. It never sees the big one; he said that it had been brought up that way.', 6); } return true;
  }
  // ---- the four things that one can do
  can(p) { const S = this.S; return this.R && !this.won && !this.over && !p.lock && !p.dead && S.w.now >= this.busy && !!this.body(p); }
  swap(p) { // change over
    const S = this.S; if (!this.can(p)) return; if (this.mate && !(this.ask && this.ask.p !== p && S.w.now < this.ask.t)) { this.ask = { p, t: S.w.now + 8 }; S.near(p, { t: 'sc', a: 'bub', i: p.id, m: 'Shall we change places?', s: 4 }); S.sfx('page'); return this.hud(); }
    this.ask = null; const a = this.big, b = this.small; S.w.halt(a.e); S.w.halt(b.e); const [A, B, da, db] = [[a.e.x, a.e.y], [b.e.x, b.e.y], a.e.d, b.e.d]; [a.e, b.e] = [b.e, a.e]; a.e.d = da; b.e.d = db; for (const [q, at] of [[a, A], [b, B]]) { S.w.warpTo(q.e, ...at); this.size(q); q.sent = ''; S.near(q.e, { t: 'sc', a: 'face', i: q.e.id, d: q.e.d }); } const me = this.body(p); S.sfx('swap'); S.fx('ring', me.e.x, me.e.y, { c: 'gold', r: me.small ? 0.7 : 1.1, s: 0.4 }); if (this.moved) this.turns++; this.lanes(); this.hud(); // who begins costs nothing
  }
  toss(p) {
    const S = this.S; if (!this.can(p)) return; const b = this.body(p), T = this.state, f = flight(this.R, T); if (b.small) return this.mate ? void S.near(p, { t: 'sc', a: 'bub', i: p.id, m: 'Up!', s: 2 }) : p.note('Only the big one can throw. Change over first.', 'info'); if (f < 0) { S.sfx('miss'); return p.note('Stand right next to the small one, and in line with where they are to go.', 'info'); }
    const s = this.small, [x, y] = this.at(f), [x0, y0] = [s.e.x, s.e.y], n = Math.max(Math.abs(x - x0), Math.abs(y - y0)), sec = 0.3 + n * 0.1; S.w.halt(p); S.w.halt(s.e); S.w.face(p, s.e); this.busy = S.w.now + sec + 0.1; S.near(p, { t: 'sc', a: 'anim', i: p.id, n: 'atk', s: 0.4 }); S.send({ t: 'sc', a: 'hop', i: s.e.id, x, y, s: sec, h: 34 + n * 6 }); S.sfx('whoosh'); this.flung++; S.tally(S.hero, 'flung');
    S.later(sec, () => { s.was = s.c; s.c = f; this.moved = 1; S.w.warpTo(s.e, x, y); S.fx('dust', x, y, { n: 4, r: 0.4 }); S.sfx('step'); this.busy = 0; if (this.caught(this.big)) return; this.fresh(); if (won(this.R, this.state)) this.win(); });
  }
  lean(q, p) { // on a block
    const S = this.S, R = this.R, b = this.body(p); if (!b || !this.can(p) || S.w.now < (this.pushAt || 0)) return; if (b.small) { S.sfx('clank'); return p.note('It does not move at all. It is as big as a house, from down here.', 'info'); }
    const T = this.state, d = R.step.indexOf(q.c - b.c); if (d < 0) { const L = R.step.map((s) => q.c - s).filter((i) => stand(R, T, i, false) && i !== T.s).map((i) => this.at(i)).sort((u, v) => Math.hypot(u[0] - p.x, u[1] - p.y) - Math.hypot(v[0] - p.x, v[1] - p.y)); for (const t of L) { const P = findPath(b.lane, p.x, p.y, ...t), e = P[P.length - 1]; if (e && Math.hypot(e[0] - t[0], e[1] - t[1]) < 0.3) return S.w.walk(p, P); } return; }
    this.pushAt = S.w.now + 0.24; this.moved = 1; const to = q.c + R.step[d], hole = R.c[to] === '~' && !this.full.includes(to); if (to === T.s || !(hole || stand(R, T, to, false))) { S.sfx('clank'); return; } if (R.c[q.c] === ':' || R.c[q.c] === 'm') return;
    const [x, y] = this.at(to), from = q.c; q.c = to; q.e.x = x; q.e.y = y; S.send({ t: 'sc', a: 'slide', i: q.e.id, x, y }); S.sfx('creak'); S.fx('dust', x, y, { n: 3, r: 0.4 }); S.near(p, { t: 'sc', a: 'anim', i: p.id, n: 'atk', s: 0.25 }); b.was = b.c; b.c = from; b.going = 1; S.w.walk(p, [this.at(from)]);
    if (hole) { this.O = this.O.filter((o) => o !== q); this.full = [...this.full, to].sort((u, v) => u - v); S.block(x, y, 0); S.later(0.16, () => { S.drop(q.e); this.put(to, 'v_sunk'); S.sfx('boom'); S.shake(3); }); } if (this.caught(b)) return; this.fresh(); if (won(R, this.state)) this.win();
  }
  again(p) { if (!this.R || this.won || this.over || p.lock) return; const b = this.body(this.S.hero); this.S.sfx('page'); this.enter(this.k, { role: b && b.small ? 'small' : 'big' }); }
  // what next: worked out from how things stand, and shown on the floor
  help(p) {
    const S = this.S; if (!this.can(p) || S.w.now < (this.helpAt || 0)) return; this.helpAt = S.w.now + 1.2; const d = this.def(this.k), v = this.voice || 'Odile'; this.asked = (this.asked || 0) + 1; if (d.hint && this.hush !== this.k + 1) { this.hush = this.k + 1; return S.radio(v, d.hint, 6); }
    const b = this.body(p), H = advice(this.R, this.state, this.mate || !this.moved ? -1 : b.small ? 1 : 0, b.small ? 1 : 0, this.paper ? 90000 : 400000), N = (w) => (w ? 'the small one' : 'the big one'); if (H && H.over) return S.radio(v, 'I cannot see that far ahead. Whoever drew this one had a lot of paper.', 5); if (!H) return S.radio(v, 'I do not think that it can be done from here. Start the room over. We did, all the time.', 5);
    const [x, y] = this.at(H.to), m = { walk: `Let ${N(H.who)} go here.`, throw: 'Throw the small one! They come down here.', push: 'Push the block. One step, this way.' }[H.how]; S.ring('tip', x, y, 0.5, 'cyan', { m: H.who ? 'the small one' : 'the big one' }); S.later(5, () => S.ring('tip')); S.radio(v, H.swap && !this.mate ? `Change over. ${m}` : m, 4);
  }
  alone(b) { // the friend has gone home: a toy takes over
    const S = this.S; if (b.e === S.hero) return; const o = b.e; o.lane = null; this.twin = S.cast({ like: LIKE(S.hero.c), name: S.hero.c.name, x: 0, y: 0, mute: true }); b.e = this.twin; S.w.warpTo(b.e, ...this.at(b.c)); this.size(b); this.fresh(true); this.hud(); S.radio(this.voice || 'Odile', 'They have gone home for supper. I have wound up the toy for you. Carry on.', 4);
  }
  win() { const S = this.S; this.won = 1; this.busy = 1e12; for (const b of [this.big, this.small]) { S.w.halt(b.e); S.fx('rise', b.e.x, b.e.y, { c: 'gold', n: 30 }); S.near(b.e, { t: 'sc', a: 'anim', i: b.e.id, n: 'cast', s: 0.6 }); } S.sfx('evolve'); this.done++; S.ring('tip'); if (this.land) { S.drop(this.land); this.land = null; this.landAt = -1; } this.hud(); }
  // one room, from the door to the mat
  *play(k, o = {}) {
    const S = this.S, R = this.enter(k, o), d = this.def(k); S.fade(0, '', '', 350); S.goal(d.goal || 'Get them both onto the mats', { x: this.at(R.mats[0])[0], y: this.at(R.mats[0])[1] }); if (d.t || k >= 100) S.card(d.n, d.by || (k >= 100 ? '' : 'Never been played'), 2); else S.card(d.n, d.by || '', 2);
    const q = S.till(() => (this.won ? true : null)); q.auto = () => this.auto(); yield q; const solo = !this.mate, best = solo && d.t && this.turns <= d.t; S.note(solo ? `Done, in ${this.turns} ${this.turns === 1 ? 'turn' : 'turns'}.${d.t ? (best ? ` As quick as they were.` : ` They took ${d.t}.`) : ''}` : 'Done. Together!', 'good'); if (best) S.tally(S.hero, 'quick'); yield S.sec(1); yield S.fade(1, '', '', 300); return { turns: this.turns, best };
  }
  end() { this.over = 1; this.R = null; for (const p of this.S.z.players) { p.lane = null; p.mini = 0; p.meek = false; p.send({ t: 'duo', a: 'off' }); } }
  // ---- how it is done, for the tests: the answer is worked out, and then walked with real feet
  auto() {
    const S = this.S, h = S.hero; if (this.won || h.lock || S.w.now < Math.max(this.busy, this.nap || 0)) return; const b = this.body(h), me = b.small ? 1 : 0, same = (Q) => { const T = this.state; return Q.b === T.b && Q.s === T.s && `${Q.O}` === `${T.O}`; };
    if (!this.way || !same(this.way[this.wi].S) || (!this.mate && this.way[this.wi].who !== me)) { const r = solve(this.R, this.state, this.mate || !this.moved ? -1 : me, 300000); if (!r || !r.way) throw new Error(`${this.def(this.k).n} cannot be done from ${JSON.stringify(this.state)}`); this.way = r.way; this.wi = 0; if (!this.mate && r.way[0].who !== me) return this.swap(h); } const W = this.way; let q = W[this.wi + 1]; this.nap = S.w.now + 0.05; if (!q) return;
    if (q.how === 'swap') { this.wi++; if (!this.mate) return this.swap(h); q = W[this.wi + 1]; if (!q || q.how === 'swap') return; } this.wi++; const who = this.mate ? (q.who ? this.small : this.big).e : h;
    if (q.how === 'throw') this.toss(who); else if (q.how === 'push') { const o = this.O.find((e) => e.c === q.S.b); this.pushAt = 0; this.lean(o, who); if (this.body(who).c !== q.S.b) throw new Error(`${this.def(this.k).n}: the block did not move`); S.w.warpTo(who, ...this.at(q.S.b)); } else { const to = q.who ? q.S.s : q.S.b, P = findPath(this.body(who).lane, who.x, who.y, ...this.at(to)), e = P[P.length - 1]; if (!e || Math.hypot(e[0] - this.at(to)[0], e[1] - this.at(to)[1]) > 0.3) throw new Error(`${this.def(this.k).n}: no way for ${q.who ? 'the small one' : 'the big one'} to ${to % this.R.w},${(to / this.R.w) | 0}`); S.w.warpTo(who, ...this.at(to)); this.tick(0, S.w.now); }
  }
}
export const duoWalk = (p) => p.lane || p.z.m;
export const DUO_OPS = { duo(p, m) { const S = p.z && p.z.stage, G = S && S.duo; if (!G || p.dead || S.over) return; if (m.a === 'swap') G.swap(p); else if (m.a === 'toss') G.toss(p); else if (m.a === 'help') G.help(p); else if (m.a === 'again') G.again(p); } };
