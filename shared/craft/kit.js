// What a class quest is made of: small games that belong to a trade (stand in the way of an arrow, look after a ward, shoot at what moves), to be strung together into a scene.
import { kit } from '../tales/story.js';
import { walkable } from '../maps.js';
import { LINES, EVOLVE_BASE, CALL, formName } from '../classes.js';
import { AT } from './sets.js';
import { mobHp } from '../formulas.js';
export const D = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), R = (a, b) => a + Math.random() * (b - a), pick = (a) => a[Math.floor(Math.random() * a.length)], clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), TAU = 6.2832;
export const mix = (a) => a.map((v) => [Math.random(), v]).sort((x, y) => x[0] - y[0]).map((v) => v[1]);
export const circle = (n, r, off = 0, k = 1) => Array.from({ length: n }, (_, i) => [Math.cos(off + (i / n) * TAU) * r, Math.sin(off + (i / n) * TAU) * r * k]);
const segment = (p, a, b) => { const dx = b.x - a.x, dy = b.y - a.y, f = clamp(((p.x - a.x) * dx + (p.y - a.y) * dy) / (dx * dx + dy * dy || 1)); return [Math.hypot(p.x - a.x - dx * f, p.y - a.y - dy * f), f]; };
const TONES = ['cyan', 'gold', 'green', 'red', 'violet', 'white'];

export const craft = (S) => {
  const K = kit(S), { h, X, Y, talk } = K, W = S.w, ok = (x, y) => walkable(S.z.m, x, y), P = (a, b) => [X + a, Y + b], base = { el: 'neutral', what: 'the trial' };
  const spot = (a, b, r = 1.6) => { const [x, y] = P(a, b); return ok(x, y) ? [x, y] : S.z.freeSpot(x, y, r); };
  const boom = (x, y, r = 1.3, o = {}) => S.boom(x, y, r, { warn: 1.25, pct: 0.13, ...base, ...o });
  const C = {
    ...K, W, P, spot, ok, boom,
    style(o) { Object.assign(base, o); },
    who: (sprite, name, a, b, o = {}) => S.npc(sprite, name, ...spot(a, b), { d: 1, ...o }),
    beast: (mob, a, b, o = {}) => S.beast(mob, ...spot(a, b), o),
    prop: (s, a, b, o = {}) => S.prop(s, ...P(a, b), o),
    foe: (mob, a, b, { sec, ...o } = {}) => { const [x, y] = spot(a, b); S.fx('poof', x, y); return S.foe(mob, x, y, { tgt: true, ...(S.T.craft ? { full: power(S) * (sec || 16 + 5 * (o.hp || 1)) } : {}), ...o }); },
    // the curtain goes up. After a fall there is no speech, only the work
    *begin(a, b, ...lines) { if (S.cp || S.fails) { yield S.fade(0, '', '', 500); S.cut(false); return; } yield* K.open(a, b); yield* talk(...lines); S.cut(false); },
    *say(...l) { S.cut(true); yield* talk(...l); S.cut(false); },
    *lose(why) { S.fail(why); yield S.sec(99); },
    *choose(w, q, L) { const a = clamp(yield S.ask(w, q, L.map((o) => o[0])), 0, L.length - 1); for (const r of L[a].slice(1)) if (r) yield S.say(w, r); return a; },
    *to(a, b, m, { r = 1.5, label = '', c = 'gold', time } = {}) { const [x, y] = spot(a, b); S.ring('to', x, y, r, c, label ? { m: label } : {}); S.goal(m, { x, y, ...(time ? { time } : {}) }); const v = yield S.reach(x, y, r, time); S.ring('to'); S.goal(); S.sfx(v === false ? 'miss' : 'good'); return v; },
    // rings one after another, each open for a moment only
    *steps(L, { m = 'Follow the steps', time = 3.2, r = 1.15, hurt = 0.08, c = 'gold', max = 7, on, label } = {}) {
      let miss = 0; for (let i = 0; i < L.length; i++) { const [x, y] = spot(...L[i], 0.8), n = L[i + 1]; if (n) S.ring('st2', ...spot(...n, 0.8), r * 0.7, 'white'); S.ring('st', x, y, r, c, { fill: 1, ...(label ? { m: typeof label === 'function' ? label(i) : label } : {}) }); S.goal(m, { x, y, n: i, of: L.length, q: i ? 1 : 0, ...(i ? { time: time + S.easy * 2 } : {}) }); const v = yield S.reach(x, y, r + 0.15, i ? time + S.easy * 2 : 0); S.ring('st2');
        if (v === false) { miss++; S.sfx('miss'); S.burn(h, hurt, base.what, base.el); if (miss > max) { S.ring('st'); yield* C.lose('Too slow. Your feet will learn.'); } i--; continue; } S.sfx(`n${i % 4}`); S.fx('ring', x, y, { c: 'gold', r: 1.2 }); if (on) on(i, x, y); }
      S.ring('st'); S.goal(); return miss;
    },
    // watch, remember, repeat
    *echo(E, rounds, { m = 'Watch, and then do the same', wrong } = {}) {
      for (let k = 0; k < rounds.length; k++) { const Q = Array.from({ length: rounds[k] }, () => 0); for (let i = 0; i < Q.length; i++) { do Q[i] = Math.floor(Math.random() * E.length); while (i && Q[i] === Q[i - 1] && E.length > 1); }
        let good = false; while (!good) { S.goal('Watch', { n: k, of: rounds.length }); yield S.sec(0.7); for (const i of Q) { const e = E[i]; S.ring('ec', e.x, e.y, 1.25, TONES[i], { fill: 1 }); S.sfx(`n${i % 4}`); S.fx('rise', e.x, e.y, { c: 'light', n: 12 }); yield S.sec(0.62 + S.easy * 0.6); S.ring('ec'); yield S.sec(0.16); }
          good = true; for (let j = 0; j < Q.length; j++) { S.goal(m, { n: j, of: Q.length, q: 1 }); const q = S.use(E); q.auto = () => { S.used = Math.random() < 0.96 ? E[Q[j]] : pick(E); }; const e = yield q; if (!e) { j--; continue; } const i = E.indexOf(e); S.sfx(`n${i % 4}`); S.fx('ring', e.x, e.y, { c: 'light', r: 1.4 }); if (i !== Q[j]) { S.sfx('bad'); S.shake(3); if (wrong) wrong(e); good = false; yield S.sec(0.9); break; } } if (good) S.sfx('good'); } }
      S.goal();
    },
    // the right things in the right order
    *order(E, seq, { m, wrong, right, keep } = {}) { for (let j = 0; j < seq.length; j++) { S.goal(typeof m === 'function' ? m(j) : m, { n: j, of: seq.length, q: j ? 1 : 0 }); const q = S.use(E.filter((e) => e.use)); q.auto = () => { S.used = Math.random() < 0.9 ? seq[j] : pick(E.filter((e) => e.use)); }; const e = yield q; if (!e) { j--; continue; } if (e !== seq[j]) { S.sfx('bad'); S.shake(3); if (wrong) { const back = yield* wrong(e, j); if (back === 'again') j = -1; else j--; } else j--; continue; } S.sfx('good'); if (!keep) S.redo(e, { use: '' }); if (right) yield* right(e, j); } S.goal(); },
    // somebody is being shot at. Be in the way
    *shield(from, ward, { n = 8, every = 0.55, warn = 1.35, hp = 3, m = 'Stand in the way of the shots', what = 'an arrow', yell = ['Ow!'], fx = 'burst' } = {}) {
      let bad = 0; for (let i = 0; i < n; i++) { const w = typeof ward === 'function' ? ward() : ward, a0 = pick(typeof from === 'function' ? from() : from), a = Array.isArray(a0) ? { x: P(...a0)[0], y: P(...a0)[1] } : a0; S.goal(m, { on: w, n: i, of: n, q: i ? 1 : 0 }); S.beam('sh', [a.x, a.y], w, 'red'); S.sfx('tick'); const q = S.sec(warn + S.easy); q.auto = () => { const f = 0.75; W.warpTo(h, a.x + (w.x - a.x) * f, a.y + (w.y - a.y) * f); }; yield q; S.beam('sh'); const [d, f] = segment(h, a, w);
        if (d < 1.15 && f > 0.06) { S.sfx('clang'); S.fx('burst', h.x, h.y, { c: 'light', n: 26, z: 18 }); S.shake(3); } else { bad++; S.sfx('hit'); S.fx(fx, w.x, w.y, { c: 'fire', n: 30 }); S.shake(6); if (w.say && !w.down) w.say(pick(yell), 1.8); if (bad >= hp) yield* C.lose(`Nobody was in the way of ${what}.`); } yield S.sec(every); }
      S.goal(); return bad;
    },
    // it is coming down. Be underneath it
    *under(where, { n = 8, warn = 2.4, r = 1.5, gap = 0.5, lose = 3, m = 'Stand where it will land', c = 'cyan', label = 'here', fx = 'light', land, missed } = {}) {
      let bad = 0; for (let i = 0; i < n; i++) { const p = typeof where === 'function' ? where(i) : where[i % where.length], [x, y] = spot(...p); S.ring('un', x, y, r, c, { fill: 1, m: label }); S.goal(m, { x, y, n: i, of: n, q: i ? 1 : 0 }); S.sfx('whoosh'); const q = S.sec(warn + S.easy * 2); q.auto = () => W.warpTo(h, x, y); yield q; S.ring('un'); S.shake(5); if (Math.hypot(h.x - x, h.y - y) <= r + 0.2) { S.sfx('clang'); S.fx('burst', x, y, { c: fx, n: 34, z: 14 }); if (land) land(i, x, y); } else { bad++; S.sfx('boom'); S.fx('boom', x, y, { c: 'dust', r: 1.6 }); if (missed) missed(i, x, y); if (bad >= lose) yield* C.lose('You were somewhere else.'); } yield S.sec(gap); }
      S.goal(); return bad;
    },
    // get through a stretch of time
    *endure(secs, m, every, f, extra) { let t = 0, n = 0, nx = 1, g = 0; S.goal(m, { bar: 0 }); const L = S.loop((dt, now) => { if (S.z.hold) return; if (!extra || extra(dt, now) !== false) t += dt; if (f && now > (L.n || 0) && t + 0.01 >= nx) { nx = t + (typeof every === 'function' ? every(n) : every) * (1 + S.easy); f(n++, now); } if (now > g) { g = now + 0.5; S.goal(m, { bar: clamp(t / secs), q: 1 }); } }); const q = S.till(() => (t >= secs ? true : null)); q.auto = () => { if (extra && extra.auto) extra.auto(); }; yield q; S.unloop(L); S.goal(); },
    // people who need one thing each, and the shelf where it stands
    *ward(beds, shelf, { n = 7, wait = 15, lose = 4, m = 'Ask, fetch, give', thanks = ['Oh, that is better.'], sour = ['It is all right. I will manage.'], most = 2 } = {}) {
      let done = 0, bad = 0, hold = null, nx = 0; const T = new Map(), clear = (b) => { T.delete(b); S.ring(`b${beds.indexOf(b)}`); }, bar = () => S.goal(m, { n: done, of: n, q: 1 }); S.goal(m, { n: 0, of: n }); for (const b of beds) b.look ? b.look({ use: 'Help' }) : S.redo(b, { use: 'Help' });
      const L = S.loop((dt, now) => { if (S.z.hold || done >= n) return; for (const [b, q] of [...T]) if (now > q.t) { clear(b); bad++; S.sfx('miss'); if (b.say) b.say(pick(sour), 2.2); S.burn(h, 0.06, 'a bad conscience'); if (bad >= lose) S.fail('Too many of them had to wait.'); } if (T.size < Math.min(most, 1 + Math.floor(done / 2)) && now > nx) { nx = now + 1.6; const free = beds.filter((b) => !T.has(b)); if (free.length) { const b = pick(free), s = pick(shelf); T.set(b, { s, t: now + wait * (1 + S.easy) }); S.ring(`b${beds.indexOf(b)}`, b.x, b.y, 1, s.c || 'red', { m: s.n }); if (b.say) b.say(pick(s.ask), 4); S.sfx('chat'); } } });
      while (done < n) { bar(); const q = S.use([...beds, ...shelf.map((s) => s.e)]); q.auto = () => { const [b, w] = [...T][0] || []; if (b) S.used = hold === w.s ? b : w.s.e; }; const e = yield q; if (!e) continue; const s = shelf.find((v) => v.e === e); if (s) { hold = s; S.carry(s.k); S.sfx('pick'); continue; } const w = T.get(e); if (!w) { if (e.say) e.say('I am quite all right, thank you.', 1.6); continue; } if (!hold) { S.note(`Fetch it first: ${w.s.n}.`); continue; } if (hold !== w.s) { S.sfx('bad'); if (e.say) e.say('That is not it. But I like the thought.', 2); continue; } clear(e); hold = null; S.carry(''); done++; S.sfx('heal'); S.fx('rise', e.x, e.y, { c: 'heal', n: 30 }); if (e.say) e.say(pick(thanks), 2.2); if (e.emote) e.emote(2); }
      S.unloop(L); for (const b of beds) { clear(b); b.look ? b.look({ use: '' }) : S.redo(b, { use: '' }); } S.goal(); return bad;
    },
    // targets a long way off. make(i) gives { s, x, y, v?, bad? }
    *shoot(make, { n = 8, every = 1.5, life = 4.2, lose = 5, m = 'Click a target to shoot it', verb = 'Shoot', c = 'gold', most = 3, hit, lost } = {}) {
      let got = 0, bad = 0, i = 0, nx = 0, sh = 0; const live = new Set(), off = (e) => { live.delete(e); S.drop(e); }; S.goal(m, { n: 0, of: n });
      const L = S.loop((dt, now) => { if (S.z.hold || got >= n) return; if (live.size < most && now > nx) { nx = now + every * (1 + S.easy * 0.5); const o = make(i++), [x, y] = P(o.x, o.y), e = S.prop(o.s, x, y, { use: verb, far: true, glow: o.bad ? 'red' : 'gold', ...(o.scale ? { scale: o.scale } : {}) }); Object.assign(e, { vv: o.v, bad: o.bad, end: now + life * (1 + S.easy) }); live.add(e); } for (const e of live) { if (e.vv && now > (e.mv || 0)) { e.mv = now + 0.12; e.x += e.vv[0] * 0.12; e.y += e.vv[1] * 0.12; S.send({ t: 'sc', a: 'slide', i: e.id, x: +e.x.toFixed(2), y: +e.y.toFixed(2) }); } if (now > e.end) { S.fx('poof', e.x, e.y); off(e); if (!e.bad) { bad++; S.sfx('miss'); if (lost) lost(e); if (bad >= lose) S.fail('Too many of them got away.'); } } } });
      while (got < n) { S.goal(m, { n: got, of: n, q: 1 }); const q = S.use(['*']); q.done = () => { const e = S.used; S.used = null; return e && live.has(e) ? e : null; }; q.auto = () => { S.used = [...live].find((e) => !e.bad) || null; }; const e = yield q; if (!e) continue; W.halt(h); W.face(h, e); S.near(h, { t: 'sc', a: 'anim', i: h.id, n: 'atk', s: 0.4 }); const k = `ar${sh++ % 4}`; S.beam(k, [h.x, h.y], [e.x, e.y], c); S.later(0.2, () => S.beam(k)); S.sfx(S.T.form && S.T.form[0] === 'gunner' ? 'shot' : 'arrow'); S.fx('burst', e.x, e.y, { c: e.bad ? 'blood' : 'gold', n: 24, z: 16 }); off(e); if (e.bad) { bad++; S.sfx('bad'); if (lost) lost(e); if (bad >= lose) yield* C.lose('You shot at the wrong things.'); } else { got++; S.sfx('hit'); if (hit) hit(got, e); } }
      S.unloop(L); for (const e of [...live]) off(e); S.goal(); return bad;
    },
    // strike while it shines
    *strike(e, n, { m = 'Strike when it shines', verb = 'Strike', lit = 1, dark = 1.3, hurt = 0.07, hit, miss } = {}) {
      let k = 0, on = false, nx = S.w.now + 1; S.redo(e, { use: verb }); const L = S.loop((dt, now) => { if (S.z.hold || now < nx) return; on = !on; nx = now + (on ? lit * (1 + S.easy) : dark * R(0.7, 1.4)); if (on) { S.ring('hit', e.x, e.y, 1.5, 'gold', { fill: 1, m: 'NOW' }); S.sfx('chime'); } else S.ring('hit'); });
      while (k < n) { S.goal(m, { on: e, n: k, of: n, q: k ? 1 : 0 }); const q = S.use(e); q.auto = () => { if (on) S.used = e; }; if (!(yield q)) continue; S.near(h, { t: 'sc', a: 'anim', i: h.id, n: 'atk', s: 0.4 }); if (on) { on = false; S.ring('hit'); nx = S.w.now + dark; k++; S.sfx('forge'); S.shake(8); S.fx('burst', e.x, e.y, { c: 'gold', n: 40, z: 16 }); if (hit) hit(k); } else { S.sfx('clank'); S.fx('dust', e.x, e.y, { n: 10 }); S.burn(h, hurt, 'your own swing'); if (miss) miss(); } }
      S.unloop(L); S.ring('hit'); S.redo(e, { use: '' }); S.goal();
    },
    // the other one is standing at the other end of the street. Not before the bell
    *duel(e, n, { m = 'Wait for the bell. Then click them', verb = 'Draw', tricks = ['a coat moves', 'somebody coughs', 'a door creaks'], time = 1.3, hurt = 0.13, sig = 'bell', what = 'the other gun', win, lose, early } = {}) {
      e.look({ use: verb, far: true }); W.face(h, e); e.face(h); let k = 0; while (k < n) { S.goal(m, { on: e, n: k, of: n, q: k ? 1 : 0 }); let foul = false; const T = Array.from({ length: 1 + Math.floor(R(0, 3)) }, () => pick(tricks)); for (const t of ['', ...T]) { if (t) { S.ring('du', e.x, e.y, 1.2, 'red', { m: t }); S.sfx(pick(['creak', 'tick', 'door'])); } const q = S.use(e, R(0.9, 1.9)); q.auto = () => {}; if (yield q) { foul = true; break; } S.ring('du'); }
        if (foul) { S.ring('du'); S.sfx('bad'); S.burn(h, hurt * 0.7, 'your own hurry'); if (early) early(); else e.say('Not yet.', 1.6); yield S.sec(0.9); continue; }
        S.ring('du', e.x, e.y, 1.4, 'gold', { fill: 1, m: 'NOW' }); S.sfx(sig); S.shake(3); const q = S.use(e, time * (1 + S.easy * 1.5)); q.auto = () => { S.used = e; }; const u = yield q; S.ring('du'); W.halt(h); W.face(h, e); S.near(h, { t: 'sc', a: 'anim', i: h.id, n: 'atk', s: 0.35 }); S.sfx('shot'); S.beam('dl', u ? [h.x, h.y] : [e.x, e.y], u ? [e.x, e.y] : [h.x, h.y], u ? 'gold' : 'red'); S.later(0.22, () => S.beam('dl'));
        if (u) { k++; S.fx('burst', e.x, e.y, { c: 'gold', n: 34, z: 20 }); S.shake(6); if (win) win(k); } else { S.burn(h, hurt, what); S.fx('burst', h.x, h.y, { c: 'fire', n: 24, z: 16 }); if (lose) lose(); } yield S.sec(1.1); }
      e.look({ use: '', far: false }); S.goal();
    },
    // beasts walk away from you, so walk on the far side of them
    *herd(B, [pa, pb, pr], { m = 'Walk behind them, and drive them in', shy = 3.2, v = 3, home } = {}) {
      const [px, py] = P(pa, pb), IN = new Set(); S.ring('pen', px, py, pr, 'green', { m: 'in here' }); S.goal(m, { x: px, y: py, n: 0, of: B.length });
      const L = S.loop((dt, now) => { if (S.z.hold) return; for (const b of B) { if (IN.has(b)) continue; if (Math.hypot(b.x - px, b.y - py) < pr) { IN.add(b); b.walk(px + R(-0.6, 0.6) * pr, py + R(-0.6, 0.6) * pr, 1.6); b.emote(2); S.sfx('good'); if (home) home(b, IN.size); S.goal(m, { x: px, y: py, n: IN.size, of: B.length, q: 1 }); continue; } if (now < (b.nx || 0)) continue; const d = D(b, h); if (d < shy) { b.nx = now + 0.3; const a = Math.atan2(b.y - h.y, b.x - h.x), t = Math.atan2(py - b.y, px - b.x), u = a + clamp(((t - a + 9.4248) % 6.2832) - 3.1416, -0.5 - S.easy, 0.5 + S.easy); for (const s of [0, 0.6, -0.6, 1.3, -1.3]) { const x = b.x + Math.cos(u + s) * 2, y = b.y + Math.sin(u + s) * 2; if (ok(x, y)) { b.walk(x, y, v); break; } } } else if (Math.random() < 0.3) { b.nx = now + R(1.4, 3); const [x, y] = [b.x + R(-1, 1), b.y + R(-1, 1)]; if (ok(x, y)) b.walk(x, y, 1); } else b.nx = now + 0.8; } });
      const q = S.till(() => (IN.size >= B.length ? true : null)); q.auto = () => { const b = B.find((e) => !IN.has(e)); if (b) b.at(px, py); }; yield q; S.unloop(L); S.ring('pen'); S.goal();
    },
    // things that must not be broken, and those who would like to
    *keep(T, { secs = 40, mobs = ['gloombat'], every = 5.5, n = 2, hp = 4, lose = 2, m = 'Keep them safe', r = 8.5, foe = {}, hurt, tick } = {}) {
      let gone = 0, t = 0, g = 0, nx = 0; const F = new Set(); for (const e of T) e.hp1 = hp; S.goal(m, { bar: 0 }); const live = () => T.filter((e) => e.hp1 > 0);
      const L = S.loop((dt, now) => { if (S.z.hold) return; t += dt; if (now > g) { g = now + 0.6; S.goal(m, { bar: clamp(t / secs), q: 1 }); } for (const f of F) if (f.dead) F.delete(f); if (tick) tick(t, now);
        if (now > nx && t < secs - 3) { nx = now + every * (1 + S.easy); const e = pick(live()); if (e) { for (let i = 0; i < n; i++) { const a = R(0, TAU), [x, y] = spot(Math.cos(a) * r, Math.sin(a) * r, 3), f = S.foe(pick(mobs), x, y, { hp: 0.35, atk: 0.55, tgt: false, ...foe }); f.want = e; S.fx('poof', x, y); F.add(f); } S.ring('at', e.x, e.y, 1.8, 'red', { m: 'here' }); S.sfx('warn'); } }
        for (const f of F) { let e = f.want; if (!e || e.hp1 <= 0) { e = f.want = pick(live()); if (!e) continue; } if (D(f, h) < 2) { f.tgt = h; continue; } if (f.tgt) continue; if (D(f, e) > 1.6) W.chase(f, e, now, 1.2); else if (now > (f.bite || 0)) { f.bite = now + 2.4; if (now > (e.sore || 0)) { e.sore = now + 1.2; e.hp1--; S.fx('burst', e.x, e.y, { c: 'blood', n: 14, z: 14 }); S.sfx('hit'); if (e.say) e.say('Help!', 1.4); if (e.hp1 <= 0) { gone++; S.fx('poof', e.x, e.y); if (hurt) hurt(e); if (gone >= lose || !live().length) S.fail('It is broken.'); } } } } });
      yield S.till(() => (t >= secs && ![...F].some((f) => !f.dead) ? true : t >= secs + 25 ? true : null), 0, () => { for (const f of F) if (!f.dead) { f.hp = 1; W.hurt(h, f, 5); } }); S.unloop(L); for (const f of F) if (!f.dead) S.z.remove(f, 0); S.ring('at'); S.goal(); return gone;
    },
    // past people who are looking the other way. L: [sprite, name, route, options]
    watchers(L, line = 'Seen.') { return L.map(([s, n, r, o = {}]) => { const pts = r.map(([a, b]) => spot(a, b, 0.6)), g = S.npc(s, n, ...pts[0], { d: o.d ?? 1 }); S.guard(g, pts, { r: 4.6, half: 0.5, seen: () => { g.say(o.m || 'You there!', 2); S.sfx('alarm'); S.fail(line); }, ...o }); return g; }); },
    // one big one, with a habit
    *beat(mob, a, b, o, m, every, f) { const { hp = 3, ...q } = o, e = C.foe(mob, a, b, { hp, atk: 0.7, scale: 1.5, ...q }); S.music(o.music || 'boss'); S.sfx('roar'); S.shake(8); S.goal(m, { on: e }); let n = 0; const L = S.loop((dt, now) => { if (e.dead || S.z.hold) return; if (now > (L.n || (L.n = now + 2.4))) { L.n = now + every * (1 + S.easy); f(n++, e, now); } }); yield S.slay([e]); S.unloop(L); S.goal(); S.shake(10); S.fx('boom', e.x, e.y, { c: 'light', r: 2 }); return e; },
    pull(x, y, every = 0.7, d = 0.5) { return S.loop((dt, now) => { const L = C.pull; if (S.z.hold || h.dead || now < (L.n || 0)) return; L.n = now + every; if (Math.hypot(h.x - x, h.y - y) > 0.8) W.shove(h, x, y, -d); }); },
    // shapes of trouble
    rain(n, r = 6, o) { for (let i = 0; i < n; i++) { const a = R(0, TAU), q = Math.sqrt(Math.random()) * r; boom(h.x + (i ? Math.cos(a) * q : 0), h.y + (i ? Math.sin(a) * q : 0), 1.3, o); } },
    ring(x, y, r, n, o) { for (let i = 0; i < n; i++) boom(x + Math.cos((i / n) * TAU) * r, y + Math.sin((i / n) * TAU) * r, 1.2, o); },
    cross(x, y, k, o) { for (let i = -4; i <= 4; i++) { boom(x + (k ? i * 1.6 : i * 1.15), y + (k ? 0 : i * 1.15), 1.1, o); boom(x + (k ? 0 : i * 1.15), y + (k ? i * 1.6 : -i * 1.15), 1.1, o); } },
    row(b, gap, w = 8, o) { for (let a = -w; a <= w; a += 1.7) if (Math.abs(a - gap) > 1.7) { const [x, y] = P(a, b); if (ok(x, y)) boom(x, y, 1.05, { warn: 1.6, ...o }); } },
    double(like, name, a, b, o = {}) { const c = h.c; return S.cast({ like: { l: like[0], tr: like[1], sx: c.sex, h: c.hair, dy: c.dye }, name, x: spot(a, b)[0], y: spot(a, b)[1], ...o }); },
    // the last thing that happens: whoever you are about to be comes and stands in front of you
    *become(...lines) {
      S.goal(); S.cut(true); S.music('tender'); S.sky({ amb: [1.06, 0.98, 1.02] }); const [l, tr] = S.T.form, c = h.c, [x, y] = S.z.freeSpot(h.x - 1.6, h.y - 1.6, 1), e = S.cast({ like: { l, tr, sx: c.sex, h: c.hair, dy: c.dye }, name: formName(l, tr), x, y, glow: [LINES[l].color, 150] }); S.fx('rise', x, y, { c: 'light', n: 70, r: 1.2 }); S.sfx('light'); e.face(h); W.face(h, e); S.cam(h);
      for (const t of lines) yield S.say(e, t); e.walk(h.x, h.y, 2.2); yield S.sec(0.7); S.fx('suck', h.x, h.y, { c: 'gold', n: 90 }); S.sfx('evolve'); yield S.sec(0.7); e.leave(); S.flash('#ffffff', 800); S.fx('rise', h.x, h.y, { c: 'light', n: 90, r: 1.3 }); S.shake(5); yield S.sec(1.1);
    },
  };
  return C;
};

// ---- the register. An id is j_<class> for becoming one, and e_<form> for growing into the next form
export const CRAFT = {};
// what a hero who has just got here can do in a second, by class and road: a trial is only ever taken by one kind of hero, so its fights can be made to measure
export const DPS = { vanguard: [157, 785, 1737, 3121, 1070, 2062, 5073], arcanist: [284, 768, 2766, 4996, 863, 1796, 5040], strider: [147, 549, 1187, 3037, 862, 1650, 2927], shade: [159, 557, 1327, 3730, 766, 1697, 3590], acolyte: [107, 248, 792, 1430, 1154, 2451, 4711], tinker: [233, 1134, 3034, 7015, 1725, 3485, 8220], minstrel: [147, 438, 1098, 2967, 610, 1230, 2990], caller: [93, 386, 1273, 3687, 842, 1787, 4557], gunner: [195, 725, 2700, 5700, 1230, 2600, 6600], summoner: [320, 1550, 3100, 6000, 930, 1700, 3400], changer: [200, 800, 1700, 3700, 900, 1800, 3700], novice: [153, 728, 1546, 3625] };
const power = (S) => { const [, l, t, b] = /^._([a-z]+?)(?:([2-5])(b?))?$/.exec(S.id), T = S.T; return (t ? DPS[l][t - 2 + (b && t > 2 ? 3 : 0)] : 45) * (mobHp(S.lv) / mobHp(T.lv)); };
export const MASTERS = { vanguard: ['gm_vanguard', 'rm_wall', 'rm_storm'], arcanist: ['gm_arcanist', 'rm_dark', 'rm_elem'], strider: ['gm_strider', 'rm_long', 'rm_sky'], shade: ['gm_shade', 'rm_blade', 'rm_trick'], acolyte: ['gm_acolyte', 'rm_light', 'rm_fist'], tinker: ['gm_tinker', 'rm_machine', 'rm_flask'], minstrel: ['gm_minstrel', 'rm_song', 'rm_dance'], caller: ['gm_caller', 'rm_pack', 'rm_lantern'], gunner: ['gm_gunner', 'rm_irons', 'rm_barrel'], summoner: ['gm_summoner', 'rm_pact', 'rm_page'], changer: ['gm_changer', 'rm_fur', 'rm_face'], novice: ['gm_novice', 'gm_novice'] };
const XP = [900, 5000, 50000, 237500, 700000];
export function quest(id, o) {
  const [, join, line, t, b] = /^(j|e)_([a-z]+?)(?:([2-5])(b?))?$/.exec(id), tier = join === 'j' ? 1 : +t, br = b ? 1 : 0, set = `tr_${id.slice(2)}`, { run, end, ...rest } = o;
  const T = { map: set, at: AT[set], music: 'dream', alone: true, craft: true, ...rest, lv: join === 'j' ? CALL.lv : EVOLVE_BASE[tier - 1], form: [line, br ? tier + 10 : tier], ends: [['done', ...end]], src: run, *run(S) { if (!S.sized) { S.sized = true; const foe = S.foe; S.foe = (m, x, y, o = {}) => foe.call(S, m, x, y, { ...(o.hp >= 20 ? {} : { full: power(S) * 4.5 * (o.hp || 0.7) }), ...o }); } yield* run(S, craft(S)); } };
  T.quest = { npc: MASTERS[line][join === 'j' ? 0 : 1 + br], name: o.name, lv: T.lv, tier: join === 'j' ? 1 : tier - 1, job: join === 'j' ? CALL.job : 20, line: join === 'j' ? 'novice' : line, ...(join === 'j' ? { join: line } : { evolve: tier, br }), text: o.text, xp: XP[tier - 1], cr: 0, done: o.done, goals: [] };
  CRAFT[id] = T;
}
