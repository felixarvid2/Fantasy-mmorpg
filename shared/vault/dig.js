// What happens in the five vaults: doors, blocks, lamps, light, saws and boards that come and go. The rooms themselves are drawn in rooms.js.
import { VAULTS, SIDE, TOOLS, cellOf } from './rooms.js';
import { findPath, walkable } from '../maps.js';
import { BOSS } from './bosses.js';
const DIR = { n: [0, -1], s: [0, 1], e: [1, 0], w: [-1, 0] }, RAY = [[1, 0], [0, 1], [-1, 0], [0, -1]], r2 = (v) => +v.toFixed(2), D = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
const turnOf = [[1, 0, 3, 2], [3, 2, 1, 0]]; // which way the light goes on after a mirror that leans one way or the other
export const memOf = (c, id) => { const v = c.x2.vault && typeof c.x2.vault === 'object' ? c.x2.vault : (c.x2.vault = {}); const m = v[id] || (v[id] = {}); m.r = m.r || []; m.o = m.o || []; m.k = m.k || 0; return m; };
export const toolsOf = (c) => (Array.isArray(c.x2.tools) ? c.x2.tools : (c.x2.tools = [])), heartsOf = (c) => (Array.isArray(c.x2.hearts) ? c.x2.hearts : (c.x2.hearts = []));

export class Dig {
  constructor(S, id) {
    this.S = S; S.dig = this; this.id = id; this.V = VAULTS[id]; const was = memOf(S.hero.c, id); if (was.done) S.hero.c.x2.vault[id] = { r: [], o: [], k: 0, paid: 1 }; this.mem = memOf(S.hero.c, id); this.ev = []; this.still = 0; this.cool = 0; this.i = 0; if (this.V.all) for (const k in TOOLS) if (!toolsOf(S.hero.c).includes(k)) toolsOf(S.hero.c).push(k); this.hand = null; this.rooms = {}; this.beams = 0; this.t = 0;
    for (const [k, R] of Object.entries(this.V.rooms)) this.rooms[k] = { d: R, id: k, w: R.w, h: R.h, ox: R.at[0] * 40 + 12, oy: R.at[1] * 40 + 12, E: [], doors: {}, foes: [], solved: this.has(`${k}!`), clock: 0, red: 1 };
    S.rescue = (p) => this.saved(p); S.cam = (...a) => (a.length ? Object.getPrototypeOf(S).cam.apply(S, a) : this.cams()); S.loop((dt, now) => this.tick(dt, now));
  }
  has(k) { return this.mem.o.includes(k); }
  mark(k) { if (!this.has(k)) this.mem.o.push(k); }
  owns(t) { return toolsOf(this.S.hero.c).includes(t); }
  // ---- places
  at(R, x, y) { return [R.ox + x + 0.5, R.oy + y + 0.5]; }
  cell(R, p) { return [Math.floor(p.x) - R.ox, Math.floor(p.y) - R.oy]; }
  el(R, x, y, f) { return R.E.find((q) => q.x === x && q.y === y && !q.gone && (!f || f(q))); }
  hard(R, x, y) { return this.el(R, x, y, (q) => q.solid); }
  floor(R, x, y) { return walkable(this.S.z.m, R.ox + x + 0.5, R.oy + y + 0.5); }
  folk(R) { return [...this.S.z.players].filter((p) => p.vr === R); }
  next(R, side) { const [dx, dy, back] = SIDE[side], q = Object.values(this.rooms).find((o) => o.d.at[0] === R.d.at[0] + dx && o.d.at[1] === R.d.at[1] + dy); return q && [q, back]; }
  // ---- things
  put(R, c, x, y, s, o = {}) { const { solid = 0, ...rest } = o, [X, Y] = this.at(R, x, y), q = { c, x, y, solid }; q.e = this.S.prop(s, X, Y, { ...rest, ...(solid ? { solid: true } : {}) }); if (rest.use) q.e.on = (e, p) => this.touch(R, q, p || this.S.hero); R.E.push(q); return q; }
  skin(q, s, o = {}) { if (q.e.s === s && !Object.keys(o).length) return; this.S.redo(q.e, { s, ...o }); }
  move(R, q, x, y) { const S = this.S; if (q.solid) S.block(q.e.x, q.e.y, 0); this.pitBack(R, q.x, q.y); q.x = x; q.y = y; [q.e.x, q.e.y] = this.at(R, x, y); if (q.solid) S.block(q.e.x, q.e.y, 1); S.send({ t: 'sc', a: 'slide', i: q.e.id, x: q.e.x, y: q.e.y }); }
  pitBack(R, x, y) { const c = cellOf(R.d, x, y); if ((c === '~' || c === 'G' || c === 'O' || c === 'o') && !R.full.has(`${x},${y}`) && c === '~') this.S.block(...this.at(R, x, y), 1); }
  clear(R) { for (const q of R.E) if (!q.gone) this.S.drop(q.e); for (const m of R.foes) if (!m.dead && this.S.z.ents.has(m.id)) this.S.z.remove(m, 0); for (const a of R.extra || []) a.leave(); R.E = []; R.foes = []; R.extra = []; if (this.hand && this.hand.R === R) this.hand = null; }
  build(R) {
    const S = this.S, V = this.V, d = R.d; this.clear(R); R.full = new Set(); R.clock = 0; R.red = 1; R.ord = 0; R.glass = 0; R.till = 0; let c = 0, l = 0, y0 = 0;
    d.map.forEach((row, y) => [...row].forEach((ch, x) => {
      const P = (s, o) => this.put(R, ch, x, y, s, o), own = (t) => this.owns(t);
      if (SIDE[ch]) { R.doors[ch] = this.put(R, ch, x, y, 'v_door_n_open'); R.doors[ch].side = ch; } else if (ch === '~') S.block(...this.at(R, x, y), 1);
      else if (ch === 'P') P('v_plate0'); else if (ch === 'B') P('vt_block', { solid: 1, use: 'Push' }); else if (ch === 'M') P('vt_tin', { solid: 1, use: own('magnet') ? 'Pull' : 'Push', far: own('magnet') }); else if (ch === 'A') P('vt_ring', { solid: 1, use: own('magnet') ? 'Reach for' : 'Look at', far: own('magnet') });
      else if (ch === 'T') { const q = P(R.solved ? 'vt_lamp1' : 'vt_lamp0', { solid: 1, use: 'Light', ...(R.solved ? { glow: 'gold' } : {}) }); q.on = R.solved ? 1 : 0; } else if (ch === 't') P('vt_lamp1', { solid: 1, glow: 'gold' });
      else if (ch === 'L') { const i = l++; if (d.order) { const [n, o] = d.order[i]; Object.assign(P(`vt_clock${i}`, { solid: 1, use: 'Wind up', label: n }), { ord: o }); } else if (d.timer) P('vt_lever0', { solid: 1, use: 'Pull' }); else { const on = this.has(`cog${i}`); Object.assign(P(on ? 'vt_axle1' : 'vt_axle0', { solid: 1, use: on ? '' : 'Put a cog on' }), { i, on }); } }
      else if (ch === 'X') P('vt_switch0', { solid: 1, use: 'Strike' }); else if (ch === 'r' || ch === 'b') this.bar(R, this.put(R, ch, x, y, `v_bar_${ch}`), 1);
      else if (ch >= '1' && ch <= '4') { const q = P(`vt_sun${ch}`, { solid: 1, glow: 'gold' }); q.sun = +ch - 1; } else if (ch === 'R') P('vt_eye0', { solid: 1 });
      else if (ch === '/' || ch === '\\') P(`vt_glass${ch === '/' ? 1 : 0}`, { solid: 1, use: 'Turn' }).lean = ch === '/' ? 1 : 0; else if (ch === '7' || ch === '8') P(`vt_glass${ch === '7' ? 1 : 0}f`, { solid: 1 }).lean = ch === '7' ? 1 : 0;
      else if (ch === 'O' || ch === 'o') P('v_board0'); else if (ch === 'G') { S.block(...this.at(R, x, y), 0); P('v_shy0'); } else if (ch === 'K' || ch === 'k') { const q = P('vt_saw'); q.v = 1; q.p = ch === 'K' ? x : y; q.f = q.p; }
      else if (ch === 'C') { const i = c++, k = `${R.id}C${i}`, had = this.has(k); const q = P(had ? 'vt_gift1' : 'vt_gift0', { solid: 1, use: had ? '' : 'Unwrap', ...(had ? {} : { glow: 'gold' }) }); q.key = k; q.what = d.C[i]; q.i = i; } else if (ch === 'S') P(`v${V.theme}_thing1`, { solid: 1 }); else if (ch === 'D') P(`v${V.theme}_thing2`, { solid: 1 });
      else if (ch === 'N') P('vt_note', { solid: 1, use: 'Read' }); else if (ch === 'F') P('vt_last', { solid: 1, use: 'Go to', glow: 'gold' }); else if (ch === 'Y') { const q = P('vt_mirror', { solid: 1, ...(d.arena ? {} : { use: 'That one!' }) }); q.i = y0++; }
      else if (ch === 'e' && !(d.clear && R.solved)) this.foe(R, V.foes[(x + y) % V.foes.length], x, y);
    }));
    if (R.solved && d.H) this.gift(R, 1); if (d.map.some((r) => r.includes('Y')) && !d.arena) this.shuffle(R); for (const k in R.doors) this.door(R, k); this.sides(R); R.ready = 1; this.beams = 1; if (R.solved) for (const q of R.E) if (q.c === 'P') this.skin(q, 'v_plate1');
  }
  foe(R, k, x, y, o = {}) { const m = this.S.foe(k, ...this.at(R, x, y), { hp: 0.55, ...o }); m.room = R; R.foes.push(m); return m; }
  gift(R, quiet) { const d = R.d; let at = null; d.map.forEach((row, y) => { const x = row.indexOf('H'); if (x >= 0) at = [x, y]; }); if (!at || this.el(R, ...at, (q) => q.c === 'H')) return; const k = `${R.id}H`, had = this.has(k), q = this.put(R, 'H', ...at, had ? 'vt_gift1' : 'vt_gift0', { solid: 1, use: had ? '' : 'Unwrap', ...(had ? {} : { glow: 'gold' }) }); q.key = k; q.what = d.H; if (!quiet) { this.S.fx('poof', q.e.x, q.e.y); this.S.fx('rise', q.e.x, q.e.y, { c: 'gold', n: 30 }); for (const p of this.folk(R)) if (D(p, q.e) < 0.8) this.S.w.warpTo(p, ...this.S.z.freeSpot(p.x, p.y, 1.4)); } }
  bar(R, q, quiet) { const up = (q.c === 'r') === !!R.red, S = this.S; q.solid = up ? 1 : 0; S.block(q.e.x, q.e.y, up ? 1 : 0); this.skin(q, up ? `vtbar_${q.c}` : `v_bar_${q.c}`); if (up && !quiet) for (const p of this.folk(R)) if (Math.floor(p.x) === Math.floor(q.e.x) && Math.floor(p.y) === Math.floor(q.e.y)) S.w.warpTo(p, ...S.z.freeSpot(p.x, p.y, 1.3)); }
  // ---- doors
  kind(R, k) { const id = `${R.id}${k}`, t = (R.d.doors || {})[k] || 'open'; if (R.d.clear && !R.solved && R.foes.length) return 'shut'; if (R.d.arena && !R.solved) return 'shut'; if (t === 'open' || this.has(id)) return 'open'; if (t === 'shut') return R.solved ? 'open' : 'shut'; if (t === 'timer') return this.S.w.now < R.till ? 'open' : 'shut'; if (t === 'gears') return [0, 1, 2].every((i) => this.has(`cog${i}`)) ? 'open' : 'shut'; return t; }
  door(R, k) { const q = R.doors[k], t = this.kind(R, k), s = { '^': 'n', '<': 'w', v: 's', '>': 'e' }[k]; if (!q || q.t === t) return false; q.t = t; q.solid = t === 'open' ? 0 : 1; this.S.block(q.e.x, q.e.y, q.solid); this.skin(q, `vdoor_${s}_${t}`, { use: t === 'key' || t === 'big' ? 'Unlock' : '' }); q.e.on = (e, p) => this.unlock(R, k, p || this.S.hero); return true; }
  sides(R) { let ch = 0; for (const k in R.doors) if (this.door(R, k)) ch = 1; return ch; }
  unlock(R, k) { const S = this.S, m = this.mem, t = this.kind(R, k); if (t !== 'key' && t !== 'big') return; if (t === 'key' ? !m.k : !m.big) { S.sfx('clank'); return S.note(t === 'key' ? 'It wants a small key.' : 'It wants the big key.', 'warn'); } if (t === 'key') m.k--; this.mark(`${R.id}${k}`); S.sfx('door'); S.fx('burst', R.doors[k].e.x, R.doors[k].e.y, { c: 'gold', n: 24 }); this.sides(R); this.hud(); }
  go(p, R, k) { // through a door
    const n = this.next(R, k); if (!n || p.away) return; const [Q, back] = n, S = this.S; p.away = 1; p.lock = true; S.w.halt(p); p.send({ t: 'sc', a: 'fade', to: 1, ms: 130 }); S.sfx('door'); S.later(0.17, () => { p.away = 0; p.lock = !!S.z.hold; this.enter(p, Q, back); p.send({ t: 'sc', a: 'fade', to: 0, ms: 220 }); });
  }
  enter(p, R, side) {
    const S = this.S, first = !this.mem.r.includes(R.id), was = p.vr; if (first) this.mem.r.push(R.id); const others = this.folk(R).some((q) => q !== p); if (!R.ready || (!others && !R.solved)) this.build(R);
    if (R.d.clear && !R.solved && !others) for (const m of R.foes) { m.tgt = p; }
    let x = R.w >> 1, y = R.h - 3; if (side) { const q = R.doors[side], [dx, dy] = SIDE[side]; x = q.x - dx; y = q.y - dy; } const [X, Y] = this.at(R, x, y); p.vin = [X, Y]; p.vr = R; S.w.warpTo(p, ...(walkable(S.z.m, X, Y) ? [X, Y] : S.z.freeSpot(X, Y, 2))); p.grace = S.w.now + 1.2; for (const m of S.z.mobs) if (m.tgt === p && m.room !== R) { m.tgt = null; m.path = null; }
    if (was && was !== R && this.hand && this.hand.R === was && !this.folk(was).length) this.pick(); this.cams(p); this.mood(p); if (p === S.hero && !R.d.arena) this.mem.at = R.id; this.sides(R); this.beams = 1; this.hud(); if (R.d.arena && !R.solved && p === S.hero) this.ev.push(() => this.fight(R)); else if (first && p === S.hero && R.d.say) this.ev.push(() => R.d.say(S, this, R));
  }
  cams(p) { for (const q of p ? [p] : this.S.z.players) if (q.vr) { const R = q.vr; q.send({ t: 'sc', a: 'cam', x: R.ox + R.w / 2, y: R.oy + R.h / 2, r: (R.w + R.h) / 2, ms: 300 }); } }
  mood(p) { const R = p.vr, dark = R.d.dark && !R.solved, lit = toolsOf(p.c).includes('lamp'); p.send({ t: 'sc', a: 'sky', amb: dark ? (lit ? [0.3, 0.27, 0.42] : [0.15, 0.13, 0.25]) : this.V.amb, dim: 1 }); }
  hud() { const m = this.mem; for (const p of this.S.z.players) if (p.vr) p.send({ t: 'vt', id: this.id, at: p.vr.id, r: m.r, o: m.o, k: m.k, big: m.big ? 1 : 0, g: m.g || 0, tools: toolsOf(this.S.hero.c), hero: p === this.S.hero ? 1 : 0, cool: Math.max(0, Math.round((this.cool - this.S.w.now) * 1000)), still: Math.max(0, Math.round((this.still - this.S.w.now) * 1000)) }); }
  // ---- hands
  touch(R, q, p) {
    const S = this.S, e = q.e, [px, py] = this.cell(R, p); if (p.vr !== R || p.lock) return;
    if (q.c === 'B') return this.push(R, q, p); if (q.c === 'M') return this.owns('magnet') ? this.pull(R, q, p) : (S.sfx('clank'), S.note('Tin, and full of something. Nobody could push that.', 'info')); if (q.c === 'A') return this.owns('magnet') ? this.pull(R, q, p) : S.note('An iron ring. It is polished, as if a hand had held it often.', 'info');
    if (q.c === 'T') return this.light(R, q, p); if (q.c === 'X') { R.red = R.red ? 0 : 1; S.sfx('lever'); S.fx('burst', e.x, e.y, { c: R.red ? 'blood' : 'cyan', n: 20 }); for (const o of R.E) if (o.c === 'X') this.skin(o, `vt_switch${R.red ? 0 : 1}`); for (const o of R.E) if (o.c === 'r' || o.c === 'b') this.bar(R, o); return; }
    if (q.c === '/' || q.c === '\\' || q.c === 'h') { q.lean = q.lean ? 0 : 1; this.skin(q, q.c === 'h' ? `vt_hand${q.lean}` : `vt_glass${q.lean}`); S.sfx('step'); this.beams = 1; return; }
    if (q.c === 'C' || q.c === 'H') return this.open(R, q, p); if (q.c === 'N') return void this.ev.push(function* () { S.cut(true); yield S.say('A note', R.d.note); S.cut(false); });
    if (q.c === 'F') return void this.ev.push(() => this.last(R)); if (q.c === 'Y') return this.guess(R, q);
    if (q.c === 'L') { if (R.d.order) { if (R.solved) return; if (q.ord === R.ord) { R.ord++; S.sfx(`n${q.ord}`); S.fx('ring', e.x, e.y, { c: 'gold', r: 1.3 }); } else { S.sfx('bad'); S.shake(3); R.ord = 0; S.note('They all go back to where they were.', 'info'); } return; } if (R.d.timer) { R.till = S.w.now + R.d.timer; this.skin(q, 'vt_lever1'); S.sfx('lever'); this.sides(R); return; } if (q.on) return; if (!this.mem.g) return S.note('An axle, with no cog on it.', 'info'); this.mem.g--; q.on = 1; this.mark(`cog${q.i}`); this.skin(q, 'vt_axle1', { use: '' }); S.sfx('clang'); S.fx('burst', e.x, e.y, { c: 'gold', n: 30 }); this.sides(R); this.hud(); }
    void px; void py;
  }
  // walks to the side of a thing that one is standing nearest to; true if one is there already
  beside(R, q, p) { const dx = q.e.x - p.x, dy = q.e.y - p.y, flat = Math.abs(dx) > Math.abs(dy); if (Math.max(Math.abs(dx), Math.abs(dy)) < 1.5 && Math.min(Math.abs(dx), Math.abs(dy)) < 0.62) return flat ? [Math.sign(dx), 0] : [0, Math.sign(dy)]; const L = RAY.map(([a, b]) => [q.x + a, q.y + b]).filter(([x, y]) => this.floor(R, x, y)).map(([x, y]) => this.at(R, x, y)).sort((a, b) => Math.hypot(a[0] - p.x, a[1] - p.y) - Math.hypot(b[0] - p.x, b[1] - p.y)); if (L.length) this.S.w.walk(p, findPath(this.S.z.m, p.x, p.y, ...L[0])); return null; }
  push(R, q, p) {
    const S = this.S, d = this.beside(R, q, p); if (!d || S.w.now < (this.pushAt || 0)) return; this.pushAt = S.w.now + 0.22; const x = q.x + d[0], y = q.y + d[1], hole = cellOf(R.d, x, y) === '~' && !R.full.has(`${x},${y}`), door = SIDE[cellOf(R.d, x, y)];
    if (door || this.hard(R, x, y) || (!hole && !this.floor(R, x, y)) || this.folk(R).some((o) => o !== p && Math.floor(o.x) - R.ox === x && Math.floor(o.y) - R.oy === y)) { S.sfx('clank'); return; }
    S.sfx('creak'); S.fx('dust', q.e.x, q.e.y, { n: 3, r: 0.4 }); this.move(R, q, x, y); if (hole) this.sink(R, q); S.near(p, { t: 'sc', a: 'anim', i: p.id, n: 'atk', s: 0.25 }); this.beams = 1;
  }
  sink(R, q) { const S = this.S, { x, y } = q; R.full.add(`${x},${y}`); q.gone = 1; q.solid = 0; S.later(0.16, () => { S.drop(q.e); S.block(...this.at(R, x, y), 0); this.put(R, '=', x, y, q.c === 'M' ? 'v_sunkt' : 'v_sunk'); S.sfx('boom'); S.fx('dust', ...this.at(R, x, y), { n: 7 }); S.shake(3); }); }
  pull(R, q, p) {
    const S = this.S, [px, py] = this.cell(R, p), dx = Math.sign(q.x - px), dy = Math.sign(q.y - py), n = Math.max(Math.abs(q.x - px), Math.abs(q.y - py)); if (S.w.now < (this.pullAt || 0)) return; if ((dx && dy) || !n) { S.sfx('miss'); return S.note('Stand in line with it.', 'info'); }
    this.pullAt = S.w.now + 0.35; S.w.halt(p); S.w.face(p, q.e); S.near(p, { t: 'sc', a: 'anim', i: p.id, n: 'cast', s: 0.4 }); S.beam(`pull${p.id}`, [p.x, p.y], [q.e.x, q.e.y], 'cyan'); S.later(0.3, () => S.beam(`pull${p.id}`)); S.sfx('zap');
    if (q.c === 'A') { for (let i = 1; i < n; i++) { const h = this.hard(R, px + dx * i, py + dy * i); if ((h && h.c !== 'r' && h.c !== 'b') || cellOf(R.d, px + dx * i, py + dy * i) === '#') { S.sfx('clank'); return S.note('Something is in the way.', 'info'); } } const x = q.x - dx, y = q.y - dy; if (n < 2 || !this.floor(R, x, y)) return; S.fx('dust', p.x, p.y, { n: 5 }); S.w.warpTo(p, ...this.at(R, x, y)); p.vsafe = S.w.now + 0.4; S.sfx('whoosh'); S.fx('burst', ...this.at(R, x, y), { c: 'cyan', n: 16 }); return; }
    let x = q.x, y = q.y, hole = false; while (Math.max(Math.abs(x - px), Math.abs(y - py)) > 1) { const X = x - dx, Y = y - dy, c = cellOf(R.d, X, Y); if (c === '#' || SIDE[c] || this.hard(R, X, Y)) break; x = X; y = Y; if (c === '~' && !R.full.has(`${x},${y}`)) { hole = true; break; } } if (x === q.x && y === q.y) { S.sfx('clank'); return; } S.later(0.12, () => { if (q.gone || (q.x === x && q.y === y)) return; this.move(R, q, x, y); S.sfx('clang'); if (hole) this.sink(R, q); this.beams = 1; });
  }
  light(R, q, p) { const S = this.S; if (q.on && !R.d.time) return; if (!this.owns('lamp')) return S.note('Oil, and a wick, and nothing to light it with.', 'info'); if (D(p, q.e) > 2.7) return; q.on = 1; q.till = R.d.time ? S.w.now + R.d.time * (1 + S.easy) : 0; this.skin(q, 'vt_lamp1', { glow: 'gold', use: R.d.time ? 'Light' : '' }); S.sfx('light'); S.fx('burst', q.e.x, q.e.y, { c: 'fire', n: 16, z: 30 }); }
  pick() { const h = this.hand; if (!h) return; this.hand = null; h.q.gone = 1; h.R.E = h.R.E.filter((q) => q !== h.q); this.S.drop(h.q.e); this.beams = 1; }
  place(p, R, x, y, lean = 0) { const S = this.S, c = cellOf(R.d, x, y); if (c === '#' || SIDE[c] || this.hard(R, x, y) || !this.floor(R, x, y)) { S.sfx('clank'); return S.note('There is no room for it there.', 'info'); } this.pick(); const q = this.put(R, 'h', x, y, `vt_hand${lean}`, { solid: 1, use: 'Turn' }); q.lean = lean; this.hand = { R, q }; for (const o of this.folk(R)) if (Math.floor(o.x) - R.ox === x && Math.floor(o.y) - R.oy === y) { const f = RAY.map(([a, b]) => [x + a, y + b]).find(([a, b]) => this.floor(R, a, b)); if (f) S.w.warpTo(o, ...this.at(R, ...f)); } S.sfx('chime'); S.fx('burst', q.e.x, q.e.y, { c: 'light', n: 14 }); this.beams = 1; }
  // the button: what the thing in your hand does where you stand
  tool(p, k, tx, ty) {
    const S = this.S, R = p.vr; if (!R || !this.owns(k) || p.lock || p.dead) return; const near = (f, r) => R.E.filter((q) => !q.gone && f(q) && D(q.e, p) <= r).sort((a, b) => D(a.e, p) - D(b.e, p))[0], [px, py] = this.cell(R, p);
    if (k === 'lamp') { const q = near((o) => o.c === 'T' && (!o.on || R.d.time), 2.7); return q ? this.light(R, q, p) : S.note('Nothing here to light. But it is a nice light.', 'info'); }
    if (k === 'magnet') { const L = R.E.filter((q) => !q.gone && (q.c === 'M' || q.c === 'A') && (q.x === px) !== (q.y === py)).sort((a, b) => D(a.e, p) - D(b.e, p)), f = p.d, look = L.filter((q) => { const [sx, sy] = [(q.e.x - p.x) - (q.e.y - p.y), ((q.e.x - p.x) + (q.e.y - p.y)) / 2]; return Math.abs((((Math.round(Math.atan2(sy, sx) / (Math.PI / 4)) + 8) % 8) - f + 12) % 8 - 4) <= 1; }); const q = look[0] || L[0]; if (this.bossPull && this.bossPull(p)) return; return q ? this.pull(R, q, p) : S.note('Stand in line with something made of tin or iron.', 'info'); }
    if (k === 'mirror') { if (Number.isInteger(tx)) return this.place(p, R, tx, ty); const h = this.hand; if (h && h.R === R && D(h.q.e, p) < 1.7) { this.pick(); return S.sfx('step'); } const a = (p.d * Math.PI) / 4, sx = Math.cos(a), sy = Math.sin(a) * 2, wx = (sy + sx) / 2, wy = (sy - sx) / 2, d = Math.abs(wx) > Math.abs(wy) ? [Math.sign(wx), 0] : [0, Math.sign(wy)]; const at = [d, ...RAY].map(([u, v]) => [px + u, py + v]).find(([x, y]) => this.floor(R, x, y) && !SIDE[cellOf(R.d, x, y)]); return at && this.place(p, R, ...at, h ? h.q.lean : 0); }
    if (k === 'watch') { const now = S.w.now; if (now < this.cool) return; this.still = now + 5; this.cool = now + 9; S.sfx('tick'); S.flash('#fff6d8', 260); S.fx('ring', p.x, p.y, { c: 'gold', r: 6, s: 0.8 }); if (this.onStill) this.onStill(p); this.hud(); }
  }
  open(R, q, p) {
    if (this.has(q.key)) return; const S = this.S, m = this.mem, e = q.e, lv = S.lv; this.mark(q.key); this.skin(q, 'vt_gift1', { use: '', glow: '' }); S.fx('rise', e.x, e.y, { c: 'gold', n: 40 }); S.sfx('good'); const w = q.what, folk = [...S.z.players];
    if (w === 'key') { m.k++; S.note('A small key, tied with a ribbon.', 'good'); } else if (w === 'big') { m.big = 1; S.card('The big key', 'It has got a face on it. It is smiling.'); } else if (w === 'gear') { m.g = (m.g || 0) + 1; S.note('A wooden cog, sanded smooth. Somebody has written "nearly" on it.', 'good'); }
    else if (w === 'heart') { for (const o of folk) { const H = heartsOf(o.c), k = `${this.id}:${R.id}`; if (!H.includes(k)) { H.push(k); o.recompute(true); S.tally(o, 'turns'); o.send({ t: 'note', c: 'good', m: `A turn of the key. You have got ${H.length}: ${(H.length * 0.5).toFixed(1).replace('.0', '')} percent more health and spirit.` }); } } S.card('A turn of the key', 'Wound up a little further than before'); }
    else if (w === 'cr' && m.paid) S.note('A peppermint. You took what was in here last time.', 'info'); else if (w === 'cr') { for (const o of folk) { const n = Math.round(lv * 45); o.c.cr += n; o.give({ id: 'seal', n: 1 }); o.send({ t: 'got', it: 'credits', n }); o.send({ t: 'got', it: 'seal', n: 1 }); o.me(); o.bag(); } } else if (w === 'tool') this.ev.push(() => this.gain(R));
    S.tally(p, 'gifts'); this.hud();
  }
  *gain(R) {
    const S = this.S, k = this.V.tool, T = TOOLS[k]; for (const p of S.z.players) { const L = toolsOf(p.c); if (!L.includes(k)) L.push(k); } S.cut(true); S.sfx('evolve'); S.fx('rise', S.hero.x, S.hero.y, { c: 'gold', n: 60, r: 1 }); S.card(T.n, T.s); yield S.sec(2.2); yield S.say(S.hero, { lamp: 'A night-light, shaped like a snail. It is warm.', magnet: 'A glove, made of red iron. It is much too small. It fits anyway.', mirror: 'A hand mirror. On the back it says: "Very good. Now look again."', watch: 'A pocket watch. It says that it is a quarter to. It has always been a quarter to.' }[k]); S.cut(false);
    for (const q of Object.values(this.rooms)) if (q.ready && q !== R) q.ready = 0; for (const q of R.E) if (q.c === 'A' || q.c === 'M') this.S.redo(q.e, { use: q.c === 'A' ? 'Reach for' : 'Pull', far: true }); for (const p of S.z.players) this.mood(p); this.hud();
  }
  // ---- looking glasses
  shuffle(R) { const S = this.S, L = R.E.filter((q) => q.c === 'Y'); for (const a of R.extra || []) a.leave(); R.odd = L[Math.floor(Math.random() * L.length)]; R.extra = L.map((q) => { const a = S.double(q.e.x + 0.02, q.e.y + 0.02, { mute: true, name: '', d: 1 }); a.g = q; return a; }); }
  guess(R, q) { const S = this.S; if (R.solved) return; if (q === R.odd) { R.glass++; S.sfx('good'); S.fx('burst', q.e.x, q.e.y, { c: 'light', n: 40, z: 30 }); if (R.glass < 3) this.shuffle(R); else { for (const a of R.extra) a.leave(); R.extra = []; } } else { S.sfx('bad'); S.shake(4); S.burn(S.hero, 0.08, 'your own reflection'); this.shuffle(R); } }
  // ---- light
  shine(R) {
    const S = this.S, seg = [], lit = new Set(); this.hits = this.hits || new Map(); const hit = [];
    for (const q of R.E) if (q.sun != null) { let d = q.sun, x = q.x, y = q.y, a = [q.e.x, q.e.y]; for (let i = 0; i < 90; i++) { x += RAY[d][0]; y += RAY[d][1]; const c = cellOf(R.d, x, y), o = this.hard(R, x, y); if (c === '#' || SIDE[c] || c === ' ') { seg.push([a, this.at(R, x - RAY[d][0] * 0.5, y - RAY[d][1] * 0.5)]); break; } if (!o || o.c === 'r' || o.c === 'b') { hit.push([x, y]); continue; } const at = this.at(R, x, y); seg.push([a, at]); if (o.lean == null) { if (o.c === 'R') lit.add(o); hit.push([x, y, o]); break; } a = at; d = turnOf[o.lean][d]; } }
    R.hit = hit; const n = seg.length; for (let i = 0; i < Math.max(n, R.segs || 0); i++) if (i < n) S.beam(`v${R.id}${i}`, seg[i][0], seg[i][1], 'gold'); else S.beam(`v${R.id}${i}`); R.segs = n;
    for (const q of R.E) if (q.c === 'R') { const on = lit.has(q); if (on !== !!q.on) { q.on = on; this.skin(q, `vt_eye${on ? 1 : 0}`, { glow: on ? 'cyan' : '' }); S.sfx(on ? 'chime' : 'step'); } }
  }
  fall(p) { const S = this.S; if (p.lock || p.dead || S.w.now < (p.vsafe || 0)) return; p.vsafe = S.w.now + 1; S.sfx('whoosh'); S.fx('poof', p.x, p.y); S.w.warpTo(p, ...p.vin); S.burn(p, 0.08, 'a long step down'); }
  // somebody falls: in an ordinary room you wake up by the door, and everything is as it was
  saved(p) { const S = this.S, R = p.vr; if (!R || (R.d.arena && !R.solved && p === S.hero)) return false; p.send({ t: 'sc', a: 'fade', to: 1, ms: 500, m: 'Up you get.' }); for (const m of S.z.mobs) if (m.tgt === p) { m.tgt = null; m.path = null; } S.later(1.6, () => { if (!p.dead) return; p.rise(0.7); S.w.warpTo(p, ...p.vin); p.grace = S.w.now + 2.5; p.meHp(); p.send({ t: 'sc', a: 'fade', to: 0, ms: 500 }); }); return true; }
  // ---- the clock
  tick(dt, now) {
    const S = this.S, still = now < this.still, live = new Set(); for (const p of S.z.players) { const R = p.vr; if (!R || p.dead || p.away) continue; live.add(R); const [x, y] = this.cell(R, p), c = cellOf(R.d, x, y); if (SIDE[c] && R.doors[c] && R.doors[c].t === 'open' && !p.lock) this.go(p, R, c); }
    if (still !== !!this.wasStill) { this.wasStill = still; S.send({ t: 'sc', a: 'sky', still: still ? 1 : 0 }); if (!still) S.sfx('tick'); }
    for (const R of live) this.live(R, dt, now, still);
  }
  live(R, dt, now, still) {
    const S = this.S, d = R.d, F = this.folk(R).filter((p) => !p.dead && !p.away); if (this.beams || R.dirty) { R.dirty = 0; this.beams = 0; this.shine(R); }
    if (still) for (const m of R.foes) { if (!m.dead) { m.nextAtk = Math.max(m.nextAtk || 0, now + 0.3); if (!m.frz) { m.frz = 1; m.nap = 1; S.w.halt(m); } } } else for (const m of R.foes) if (m.frz) { m.frz = 0; m.nap = 0; }
    if (d.beat) { if (!still) R.clock += dt; const ph = Math.floor(R.clock / d.beat) % 2, left = d.beat - (R.clock % d.beat); for (const q of R.E) if (q.c === 'O' || q.c === 'o') { const on = (q.c === 'O') === !ph, s = on ? (left < 0.42 && !still ? 'v_board2' : 'v_board1') : 'v_board0'; if (on !== !!q.on) { q.on = on; S.block(q.e.x, q.e.y, on ? 0 : 1); } if (q.e.s !== s) this.skin(q, s); if (!on) for (const p of F) if (Math.floor(p.x) - R.ox === q.x && Math.floor(p.y) - R.oy === q.y) this.fall(p); } if (ph !== R.ph) { R.ph = ph; S.sfx('tick'); } }
    if (!still) for (const q of R.E) if (q.v) this.saw(R, q, dt, now, F); if (still) for (const q of R.E) if (q.v) q.at = now;
    for (const q of R.E) { if (q.c === 'P') { const on = R.solved || R.E.some((o) => (o.c === 'B' || o.c === 'M') && !o.gone && o.x === q.x && o.y === q.y) || F.some((p) => D(p, q.e) < 0.62); if (on !== !!q.on) { q.on = on; this.skin(q, `v_plate${on ? 1 : 0}`); S.sfx(on ? 'clank' : 'step'); } } else if (q.c === 'T' && q.on && q.till && now > q.till && !R.solved) { q.on = 0; q.till = 0; this.skin(q, 'vt_lamp0', { glow: '', use: 'Light' }); S.sfx('whoosh'); } else if (q.c === 'G') { const on = this.owns('lamp') && F.some((p) => D(p, q.e) < 2.6); if (on !== !!q.on) { q.on = on; this.skin(q, `v_shy${on ? 1 : 0}`); } } }
    if (R.extra && R.extra.length && !R.solved) { const h = S.hero; for (const a of R.extra) { const w = a.g === R.odd ? (h.d + 4) % 8 : h.d; if (a.d !== w) { a.d = w; S.near(a, { t: 'sc', a: 'face', i: a.id, d: w }); } } }
    if (d.timer && R.till && now >= R.till) { R.till = 0; for (const q of R.E) if (q.c === 'L') this.skin(q, 'vt_lever0'); this.sides(R); S.sfx('door'); } else if (d.timer && R.till && still) R.till += dt; if (d.timer && R.till && now > (R.tk || 0)) { R.tk = now + 0.7; S.sfx('tick'); }
    if (!R.solved && !d.arena && this.won(R)) this.solve(R);
  }
  saw(R, q, dt, now, F) {
    const S = this.S, along = q.c === 'K', step = 3.7 * dt * q.v, to = q.p + step, k = Math.floor(to + 0.5 + q.v * 0.42), [cx, cy] = along ? [k, q.y] : [q.x, k], c = cellOf(R.d, cx, cy); if (c === '#' || c === '~' || SIDE[c] || c === ' ' || this.hard(R, cx, cy)) q.v = -q.v; else q.p = to; const [X, Y] = along ? this.at(R, q.p, q.y) : this.at(R, q.x, q.p); q.e.x = X; q.e.y = Y; if (now > (q.at || 0)) { q.at = now + 0.1; S.send({ t: 'sc', a: 'slide', i: q.e.id, x: r2(X), y: r2(Y) }); }
    for (const p of F) if (Math.hypot(p.x - X, p.y - Y) < 0.66 && now > (p.cutAt || 0)) { p.cutAt = now + 1.1; S.sfx('hit'); S.burn(p, 0.13, 'a saw'); S.shake(4); }
  }
  won(R) { const E = R.E, all = (c) => { const L = E.filter((q) => q.c === c); return !L.length || L.every((q) => q.on); }, has = (c) => E.some((q) => q.c === c); let any = 0; for (const c of ['P', 'T', 'R']) if (has(c)) { any = 1; if (!all(c)) return false; } if (R.d.order) { any = 1; if (R.ord < R.d.order.length) return false; } if (E.some((q) => q.c === 'Y')) { any = 1; if (R.glass < 3) return false; } if (R.d.clear) { any = 1; if (R.foes.some((m) => !m.dead)) return false; } return !!any; }
  solve(R) { const S = this.S; R.solved = 1; this.mark(`${R.id}!`); S.sfx('evolve'); for (const p of this.folk(R)) { S.fx('ring', p.x, p.y, { c: 'gold', r: 3, s: 0.8 }); this.mood(p); } if (R.d.H) S.later(0.5, () => this.gift(R)); this.sides(R); this.hud(); }
  again(p) { const R = p.vr; if (!R || R.solved || R.d.arena || p.lock) return; this.build(R); for (const q of this.folk(R)) { this.S.w.warpTo(q, ...q.vin); } this.hud(); } // the room as it was
  // ---- the play
  *run() {
    const S = this.S, m = this.mem, V = this.V; const at = this.rooms[m.at] || this.rooms[V.start]; for (const p of S.z.players) { p.away = 0; p.vr = null; } for (const p of S.z.players) this.enter(p, at, null); S.cut(true); if (!m.met) { yield* V.open(S, this); m.met = 1; } else S.card(V.name, m.r.length > 1 ? 'Where you left off' : ''); S.cut(false); S.goal(V.goal || 'Find the present at the end', {});
    while (!this.over) { const q = S.till(() => (this.ev.length ? this.ev.shift() : null)); q.auto = () => this.auto(); const f = yield q; if (f) { const g = f(); if (g && g.next) yield* g; } } S.ending = this.over;
  }
  *fight(R) { const S = this.S; this.bossOn = R; for (const p of S.z.players) if (p.vr !== R) this.enter(p, R, 'v' in R.doors ? 'v' : '<'); yield* BOSS[this.V.boss](S, this, R); this.bossOn = null; this.bossPull = null; this.onStill = null; if (!this.over) { this.solve(R); this.mem.at = R.id; } }
  *last(R) { const S = this.S; S.cut(true); this.over = yield* this.V.last(S, this, R); this.mem.done = 1; }
  // ---- how it is done, for the tests: V.way is a walk through the whole vault
  auto() {
    const S = this.S, p = S.hero, R = p.vr, W = this.V.way; if (p.lock || p.away || p.path || S.w.now < (this.nap || 0)) return; const s = W[this.i]; if (!s) throw new Error('the way ends here'); const [k, ...a] = s.split(' '), [x, y] = a.map(Number), done = () => { this.i++; }; const say = (m) => { throw new Error(`${this.id} ${R.id} step ${this.i} "${s}": ${m}`); };
    const to = (u, v, near) => { const [X, Y] = this.at(R, u, v); if (Math.hypot(p.x - X, p.y - Y) < 0.3) return true; const P = findPath(S.z.m, p.x, p.y, X, Y, 9000), e = P[P.length - 1]; if (!P.length || Math.hypot(e[0] - X, e[1] - Y) > (near || 0.3)) say(`no way to ${u},${v} from ${this.cell(R, p)} ${JSON.stringify(e)} want ${X},${Y}`); S.w.warpTo(p, X, Y); return true; }, side = (q) => { for (const [i, j] of RAY) { const [X, Y] = this.at(R, q.x + i, q.y + j); if (!walkable(S.z.m, X, Y)) continue; const P = findPath(S.z.m, p.x, p.y, X, Y, 9000), e = P[P.length - 1]; if (Math.hypot(p.x - X, p.y - Y) < 0.3 || (e && Math.hypot(e[0] - X, e[1] - Y) < 0.3)) { S.w.warpTo(p, X, Y); return true; } } return say(`cannot get to ${q.c} at ${q.x},${q.y}`); };
    if (this.rooms[k] && k.length === 1 && k !== 'v') { if (R.id !== k) say(`this is ${R.id}`); return done(); } if (SIDE[k]) { const q = R.doors[k]; if (q.t === 'key' || q.t === 'big') { side(q); this.unlock(R, k, p); return; } if (q.t !== 'open') { if ((this.tries = (this.tries || 0) + 1) > 40) say(`the door is ${q.t}`); return; } this.tries = 0; to(q.x, q.y); this.nap = S.w.now + 0.6; return done(); }
    const q = Number.isFinite(x) ? this.el(R, x, y, (o) => o.solid) : null, need = () => q || say('nothing there'); S.used = null;
    if (k === 'stand') { to(x, y); return done(); } if (k === 'push') { const B = R.E.find((o) => o.c === 'B'); to(B.x - 1, B.y); this.push(R, B, p); this.pushAt = 0; to(B.x, B.y + 1); this.push(R, B, p); this.pushAt = 0; to(B.x, B.y + 1); this.push(R, B, p); this.pushAt = 0; if (B.x !== x || B.y !== y) say(`it is at ${B.x},${B.y}`); return done(); }
    if (k === 'shove') { need(); const [dx, dy] = DIR[a[2]]; for (let i = 0; i < +a[3]; i++) { const [bx, by] = [q.x, q.y]; to(bx - dx, by - dy); this.pushAt = 0; this.push(R, q, p); if (!q.gone && q.x === bx && q.y === by) say(`stuck at ${bx},${by}`); if (q.gone) break; } this.nap = S.w.now + 0.3; return done(); }
    if (k === 'pull') { need(); if (q.c === 'A' && Math.abs(q.x - this.cell(R, p)[0]) + Math.abs(q.y - this.cell(R, p)[1]) < 2) return done(); const w = [q.x, q.y, p.x, p.y].join(); this.pullAt = 0; this.pull(R, q, p); this.nap = S.w.now + 0.4; S.later(0.35, () => { if ([q.x, q.y, p.x, p.y].join() === w && !q.gone) say('it did not come'); }); return done(); }
    if (k === 'use') { need(); side(q); this.touch(R, q, p); return done(); } if (k === 'lamp') { need(); side(q); this.light(R, q, p); return done(); } if (k === 'light') { for (const o of R.E.filter((e) => e.c === 'T')) { side(o); this.light(R, o, p); } return done(); }
    if (k === 'open') { const o = R.E.filter((e) => e.c === a[0][0])[+(a[0][1] || 0)]; if (!o) { if ((this.tries = (this.tries || 0) + 1) > 30) say(`no present here ${R.solved} ${R.E.filter((e) => e.c === 'T').map((e) => e.x + ',' + e.y + ':' + e.on)} ${this.has(R.id + '!')}`); return; } this.tries = 0; if (!this.has(o.key)) { side(o); this.open(R, o, p); this.nap = S.w.now + 0.3; } return done(); }
    if (k === 'kill') { const m = R.foes.find((e) => !e.dead); if (!m) return done(); m.hp = 1; m.guard = 0; S.w.hurt(p, m, 5); return; } if (k === 'glass') { if (!R.odd) return; to(R.odd.x, R.odd.y + 1); this.guess(R, R.odd); return done(); } if (k === 'order') { const L = R.E.filter((e) => e.c === 'L').sort((u, v) => u.ord - v.ord); for (const o of L) { side(o); this.touch(R, o, p); } return done(); }
    if (k === 'cross') { const [, , u, v] = a.map(Number); to(x, y); if (!this.crossAt) { const O = R.E.filter((e) => e.c === 'O'); if (this.owns('watch')) { if (!O.every((e) => e.on) || S.w.now < this.cool) return; this.tool(p, 'watch'); } else if (!R.E.some((e) => e.on && (e.c === 'O' || e.c === 'o'))) return; } S.w.warpTo(p, ...this.at(R, u, v)); return done(); }
    if (k === 'mirror') { to(x, y + 1); this.place(p, R, x, y, +a[2]); return done(); } if (k === 'boss') { if (R.solved) return done(); return this.V.boss && this.bossAuto ? this.bossAuto() : undefined; } if (k === 'end') { const o = R.E.find((e) => e.c === 'F'); if (o) { side(o); this.touch(R, o, p); this.nap = S.w.now + 5; } return; } say('what?');
  }
}
export const VAULT_OPS = {
  vt(p, m) { const S = p.z && p.z.stage, G = S && S.dig; if (!G || p.lock || p.dead || S.over) return; if (m.a === 'tool' && typeof m.k === 'string' && TOOLS[m.k]) G.tool(p, m.k); else if (m.a === 'again') G.again(p); else if (m.a === 'hint') { const R = p.vr, H = R && R.d.hints; if (!H) return; R.hint = Math.min(H.length, (R.hint || 0) + 1); S.radio(G.V.voice || 'Gull', H[R.hint - 1]); if (R.hint === H.length) R.hint = 0; } },
};
