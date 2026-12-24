// The five big toys at the far end of the five vaults. None of them can be beaten by hitting alone: each one wants the thing that its vault has just given you.
const D2 = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), pick = (a) => a[Math.floor(Math.random() * a.length)], TAU = 6.2832;
const hero = (p) => Math.max(p.D.atk, p.D.matk) * 3.2; // about what a hero does in a second, so that every fight takes as long as it was meant to
const near = (D, R, m) => D.folk(R).filter((p) => !p.dead).sort((a, b) => D2(a, m) - D2(b, m))[0] || D.S.hero;

// what all of them have in common: a number of rounds, a shell that opens for a while, and something to say
function* bout(S, D, R, { mob, at, name, hello, sub, rounds = 3, sec = 26, open = 6.5, tick, start, shut, auto, goal, song = 'boss', atk = 0.8, still, amb = [0.42, 0.38, 0.54] }) {
  const mid = D.at(R, ...at), m = S.foe(mob, ...mid, { full: hero(S.hero) * sec * (1 + 0.6 * (D.folk(R).length - 1)), atk, tgt: false, still }); m.room = R; R.foes.push(m); m.nap = 1; m.low = 1; m.ward = 1; const B = { m, R, n: 0, open: 0, t: 0, shell: 1, say: (t, s) => m.say(t, s) }; S.sky({ amb, dim: 1 });
  S.cut(true); S.cam(...mid); S.music('none'); S.sfx('rumble'); S.shake(6); yield S.sec(0.8); S.sfx('roar'); m.say(hello, 2.6); S.card(name, sub, 2.4); yield S.sec(2.6); S.cut(false); S.music(song); m.nap = 0; m.tgt = S.hero;
  const floor = () => (m.hpMax * (rounds - 1 - B.n)) / rounds; B.expose = (s = open) => { if (B.open || m.dead) return; B.open = S.w.now + s * (1 + S.easy); m.ward = 0; m.low = Math.max(0, floor()); m.nap = 1; m.soft = 0; S.w.halt(m); S.sfx('bell'); S.fx('ring', m.x, m.y, { c: 'gold', r: 3, s: 0.7 }); S.ring('open', m.x, m.y, 1.7, 'gold', { m: 'now!' }); };
  B.close = () => { if (!B.open) return; const done = m.hp <= Math.max(1, floor()) + 1; B.open = 0; m.ward = 1; m.nap = 0; m.low = Math.max(1, Math.min(m.hp, m.low || 1)); if (done) B.n = Math.min(rounds - 1, B.n + 1); m.tgt = near(D, R, m); S.ring('open'); S.sfx('door'); if (shut) shut(B, done); }; B.boom = (x, y, r = 1.3, o = {}) => S.boom(x, y, r, { warn: 1.15, pct: 0.15, el: 'neutral', what: name, ...o }); if (start) start(B);
  const L = S.loop((dt, now) => { if (S.z.hold || m.dead) return; B.t += dt; if (B.open) { if (now > B.open || (B.n < rounds - 1 && m.hp <= floor() + 1)) B.close(); else if (B.n < rounds - 1) m.low = floor(); } else { m.ward = 1; if (!m.tgt && !m.nap) m.tgt = near(D, R, m); } if (!D.still || now > D.still) tick(B, dt, now); else if (B.frozen) B.frozen(dt, now); if (now > (B.g || 0)) { B.g = now + 0.5; S.goal(B.open ? 'Now!' : goal(B), { on: m, bar: Math.max(0, m.hp / m.hpMax), q: 1 }); } });
  const hit = () => { if (m.dead) return; if (B.open) { m.hp = Math.max(0.5, floor()); S.w.hurt(S.hero, m, m.hp); if (!m.dead && B.n < rounds - 1) B.open = S.w.now; } else auto(B); }; yield S.till(() => (m.dead ? true : null), 0, hit); S.unloop(L); S.ring('open'); S.goal(); S.music('none'); for (const f of R.foes) if (!f.dead && f !== m) S.z.remove(f, 0); R.foes = []; S.fx('boom', m.x, m.y, { r: 3, c: 'gold', j: 10 }); yield S.sec(1.2); D.mood(S.hero); return B;
}
const lampsOf = (R) => R.E.filter((q) => q.c === 'T'), dark = (D, q) => { if (!q.on) return; q.on = 0; D.skin(q, 'vt_lamp0', { glow: '', use: 'Light' }); };

export const BOSS = {
  // it is only big in the dark
  *coatstand(S, D, R) {
    let next = 0, blow = 0; const lamps = lampsOf(R); for (const q of lamps) dark(D, q);
    yield* bout(S, D, R, {
      mob: 'coatstand', at: [7, 4], name: 'The Thing Under the Stairs', sub: 'It has a great many sleeves', hello: 'WHOSE FEET ARE THOSE?', amb: [0.24, 0.21, 0.35], atk: 0.7, open: 7, goal: () => 'It is only big in the dark. Light a lamp when it stands close to it',
      start(B) { B.m.scale = 1.35; B.m.z.near(B.m, { t: 'sc', a: 'big', i: B.m.id, s: 1.35 }); },
      shut(B, done) { for (const q of lamps) dark(D, q); S.sfx('gust'); S.send({ t: 'sc', a: 'big', i: B.m.id, s: 1.35 }); B.m.scale = 1.35; B.say(done ? pick(['PUT IT OUT! PUT IT OUT!', 'I AM VERY BIG. I AM.']) : 'HA. DARK AGAIN.'); next = S.w.now + 1.6; if (done && B.n) for (const x of [4, 10]) D.foe(R, 'windmouse', x, 6, { tgt: true, hp: 0.4 }); },
      tick(B, dt, now) {
        const m = B.m; if (B.open) return; const l = lamps.find((q) => q.on && D2(q.e, m) < 3.5); if (l) { m.scale = 0.75; S.send({ t: 'sc', a: 'big', i: m.id, s: 0.75 }); S.flash('#ffe9b0', 220); B.say(pick(['Oh. ...Hello.', 'Do not LOOK at me!', 'I am only coats. I am only coats!']), 2.4); B.expose(); return; }
        const lit = lamps.filter((q) => q.on); if (lit.length > 2 || (lit.length && now > blow)) { if (blow && now > blow) { for (const q of lit) dark(D, q); S.sfx('gust'); blow = 0; } } else blow = lit.length ? blow : now + 6; if (lit.length && !blow) blow = now + 6;
        if (now > next) { next = now + 3.4 - B.n * 0.6 + S.easy * 2; const p = near(D, R, m), a = Math.atan2(p.y - m.y, p.x - m.x); if (B.t % 2 < 1 || !B.n) for (let i = 1; i <= 4; i++) B.boom(m.x + Math.cos(a) * i * 1.5, m.y + Math.sin(a) * i * 1.5, 0.95, { warn: 0.9 + i * 0.13, el: 'void' }); else for (let i = 0; i < 6; i++) B.boom(m.x + Math.cos(a + (i / 6) * TAU) * 2.8, m.y + Math.sin(a + (i / 6) * TAU) * 2.8, 1.05, { warn: 1.2, el: 'void' }); }
      },
      auto(B) { const l = lamps.sort((a, b) => D2(a.e, B.m) - D2(b.e, B.m))[0]; S.w.warpTo(B.m, l.e.x + (l.e.x < R.ox + 7 ? 1.4 : -1.4), l.e.y); S.w.warpTo(S.hero, l.e.x, l.e.y + (l.e.y < R.oy + 6 ? 1 : -1)); D.light(R, l, S.hero); },
    });
  },
  // he has got two hundred kilos over his head, and you have got the strong hand
  *strongman(S, D, R) {
    let at = 0, up = 0, toss = 0; const lift = (B, p) => { if (!up) return false; const m = B.m, a = Math.atan2(p.y - m.y, p.x - m.x); S.w.face(p, m); S.beam('grab', [p.x, p.y], [m.x, m.y], 'cyan'); S.later(0.3, () => S.beam('grab')); up = 0; S.sfx('zap'); S.sfx('clang'); S.shake(12); S.ring('lift'); m.lift = 0; S.send({ t: 'sc', a: 'anim', i: m.id, n: 'hurt', s: 0.6 }); B.say(pick(['MY WEIGHTS!', 'That is CHEATING!', 'On my FOOT!']), 2); S.fx('boom', m.x + Math.cos(a), m.y + Math.sin(a), { r: 1.6, c: 'gold' }); B.expose(); at = S.w.now + 10; return true; };
    yield* bout(S, D, R, {
      mob: 'strongman', at: [7, 4], name: 'The Great Bolderini', sub: 'The strongest man in the box', hello: 'WHO WANTS TO SEE ME LIFT SOMETHING?', amb: [0.8, 0.7, 0.68], atk: 0.9, goal: () => (up ? 'He has got them over his head! Pull them out of his hands!' : 'He hides behind his weights. Wait until he lifts them'),
      start(B) { at = S.w.now + 3; D.bossPull = (p) => (D2(p, B.m) > 9 ? false : up ? lift(B, p) : (S.sfx('clank'), S.note('He holds on too tightly. Wait until he lifts them.', 'info'), true)); },
      shut(B, done) { at = S.w.now + 2.6; B.say(done ? 'I was not READY!' : 'HA! Light as a feather!'); if (done) D.foe(R, 'tinsoldier', 3, 9, { tgt: true, hp: 0.4 }); },
      tick(B, dt, now) {
        const m = B.m; if (B.open) return; if (up) { m.nap = 1; if (now > up) { up = 0; m.nap = 0; S.ring('lift'); S.shake(18); B.boom(m.x, m.y, 4.4, { warn: 0.05, pct: 0.3 }); for (let i = 0; i < 8; i++) B.boom(m.x + Math.cos((i / 8) * TAU) * 5.6, m.y + Math.sin((i / 8) * TAU) * 5.6, 1.1, { warn: 0.8 }); at = now + 5.5 - B.n; } return; }
        if (now > at) { up = now + (3 - B.n * 0.35) * (1 + S.easy); S.w.halt(m); m.nap = 1; S.ring('lift', m.x, m.y, 4.4, 'red', { fill: 1 }); S.sfx('warn'); S.send({ t: 'sc', a: 'anim', i: m.id, n: 'cast', s: 3 }); B.say('AND... HUP!', 2); return; }
        if (now > toss) { toss = now + 2.7 - B.n * 0.4; const p = near(D, R, m); B.boom(p.x, p.y, 1.35, { warn: 1.05 }); if (B.n) B.boom(p.x + pick([-2.4, 2.4]), p.y + pick([-2.4, 0, 2.4]), 1.2, { warn: 1.3 }); }
      },
      auto(B) { if (up) { S.w.warpTo(S.hero, ...S.z.freeSpot(B.m.x + 3, B.m.y, 1)); D.tool(S.hero, 'magnet'); } },
    });
  },
  // four looking glasses. She stands in front of one of them; in front of the others there is only what they remember
  *misstaken(S, D, R) {
    const G = [[5, 3], [9, 3], [5, 7], [9, 7]]; let k = 0, go = 0, shot = 0; const E = G.map((g) => { const a = S.beast('misstaken', ...D.at(R, ...g), { name: '', mute: true, ghost: true, tint: 1 }); R.extra.push(a); return a; });
    const stand = (B, i) => { k = i; const m = B.m; S.w.warpTo(m, ...D.at(R, ...G[i])); m.nap = 1; E.forEach((a, j) => { const [x, y] = D.at(R, ...G[j]); a.at(j === i ? -40 : x, j === i ? -40 : y); }); for (const [x, y] of G) S.fx('burst', ...D.at(R, x, y), { c: 'light', n: 12 }); S.sfx('chime'); go = S.w.now + 11; };
    yield* bout(S, D, R, {
      mob: 'misstaken', at: [5, 3], still: true, name: 'Miss Taken', sub: 'She has been told that she looks like you', hello: 'Oh, look! It is me!', amb: [0.52, 0.48, 0.68], song: 'cavern', open: 7, goal: () => 'She is only real in the light. Put your mirror where the light goes past her, and turn it',
      start(B) { R.extra = R.extra || []; stand(B, 0); },
      shut(B, done) { S.sfx('chime'); if (D.hand) { S.fx('burst', D.hand.q.e.x, D.hand.q.e.y, { c: 'light', n: 30 }); D.pick(); S.note('She has knocked your mirror over.', 'info'); } let i; do i = Math.floor(Math.random() * 4); while (i === k); stand(B, i); B.say(done ? pick(['You LOOKED at me!', 'That is not my good side!']) : pick(['Now I am over here!', 'Which one is it, darling?']), 2.2); if (done && B.n === 2) for (const x of [3, 11]) D.foe(R, 'jackbox', x, 5, { tgt: true, hp: 0.4 }); },
      tick(B, dt, now) {
        const m = B.m; m.nap = 1; if (B.open) return; const [x, y] = G[k]; if ((R.hit || []).some(([a, b]) => a === x && b === y)) { S.flash('#fff6d8', 260); B.say(pick(['Ow! Bright!', 'Who turned that on?', 'I am NOT cracked!']), 2.2); B.expose(); return; }
        if (now > go) { let i; do i = Math.floor(Math.random() * 4); while (i === k); stand(B, i); B.say(pick(['Peekaboo!', 'Not me! Me!', 'Try the other one!']), 1.8); } if (now > shot) { shot = now + 2.5 - B.n * 0.45 + S.easy; const p = near(D, R, m); B.boom(p.x, p.y, 1.25, { warn: 1.05, el: 'light' }); if (B.n) { const g = G[Math.floor(Math.random() * 4)], [u, v] = D.at(R, ...g), a = Math.atan2(p.y - v, p.x - u); for (let i = 1; i < 5; i++) B.boom(u + Math.cos(a) * i * 1.4, v + Math.sin(a) * i * 1.4, 0.85, { warn: 1 + i * 0.12, el: 'light' }); } }
      },
      auto(B) { const [x, y] = G[k]; S.w.warpTo(S.hero, ...D.at(R, x + (x < 7 ? 1 : -1), 6)); D.place(S.hero, R, x, 5, y < 5 ? 1 : 0); void B; },
    }); for (const e of E) { S.fx('burst', e.x, e.y, { c: 'light', n: 16 }); e.leave(); } R.extra = R.extra.filter((e) => !E.includes(e));
  },
  // he is a quarter of an hour ahead of you. Except when the bird comes out
  *quarterpast(S, D, R) {
    let bird = 0, out = 0, dash = 0, hand = 0; const cx = R.ox + 7.5, cy = R.oy + 5.5;
    yield* bout(S, D, R, {
      mob: 'quarterpast', at: [7, 4], name: 'Mr. Quarter-Past', sub: 'You are late', hello: 'YOU ARE LATE. YOU ARE LATE. YOU ARE LATE.', amb: [0.7, 0.62, 0.52], song: 'clockwork', open: 5, goal: () => (out ? 'The bird is out! Stop the time!' : 'He is too fast. Wait for the bird, and stop the time just then'),
      start(B) { bird = S.w.now + 4; B.frozen = () => { B.m.nap = 1; }; D.onStill = () => { if (B.open) return; if (out) { out = 0; S.ring('bird'); B.say('Cuck...', 4); B.expose(5.4); } else { S.sfx('clank'); S.note('His door is shut. Wait for the bird.', 'info'); } }; },
      shut(B, done) { bird = S.w.now + 4.5; B.say(done ? 'THAT WAS NOT IN THE TIMETABLE.' : 'NOW YOU ARE EVEN LATER.'); if (done) D.foe(R, pick(['tinsoldier', 'windmouse']), 3, 5, { tgt: true, hp: 0.4 }); },
      tick(B, dt, now) {
        const m = B.m; if (B.open) { m.nap = 1; return; } if (out) { m.nap = 1; S.w.halt(m); if (now > out) { out = 0; m.nap = 0; S.ring('bird'); bird = now + 4.4; } return; } m.nap = 0;
        if (now > bird) { out = now + 2.1 * (1 + S.easy); S.w.halt(m); S.ring('bird', m.x, m.y, 1.5, 'gold', { m: 'the bird!' }); S.sfx('bell2'); B.say('CUCKOO!', 1.8); S.send({ t: 'sc', a: 'anim', i: m.id, n: 'cast', s: 1.8 }); return; }
        if (now > dash) { dash = now + 3.4 - B.n * 0.6; const p = near(D, R, m), a = Math.atan2(p.y - m.y, p.x - m.x); for (let i = 1; i < 6; i++) B.boom(m.x + Math.cos(a) * i * 1.3, m.y + Math.sin(a) * i * 1.3, 0.8, { warn: 0.75 + i * 0.05, el: 'volt' }); const X = Math.max(R.ox + 2, Math.min(R.ox + 13, m.x + Math.cos(a) * 7)), Y = Math.max(R.oy + 2, Math.min(R.oy + 10, m.y + Math.sin(a) * 7)); S.later(0.9, () => { if (!m.dead && !B.open && !out && !(D.still > S.w.now)) { S.fx('dust', m.x, m.y, { n: 6 }); S.w.warpTo(m, X, Y); S.sfx('whoosh'); S.fx('dust', X, Y, { n: 6 }); } }); }
        if (B.n && now > hand) { hand = now + 0.42; B.h = (B.h || 0) + 1; const a = (B.h / 12) * TAU; for (const r of [2, 3.6, 5.2]) if (B.h % 24 < 12) B.boom(cx + Math.cos(a) * r, cy + Math.sin(a) * r * 0.8, 0.8, { warn: 1.1, pct: 0.1, el: 'volt' }); }
      },
      auto() { if (out && S.w.now > D.cool) D.tool(S.hero, 'watch'); },
    });
  },
  // nobody has to beat this one. It is afraid, there is a nail in its foot, it does not know what it looks like, and everything goes too fast
  *unfinished(S, D, R) {
    const at = D.at(R, 10, 3), m = S.beast('unfinished', ...at, { name: 'The Unfinished', d: 1, bar: true, hp: 0, hpMax: 4 }), lamps = lampsOf(R); R.extra = [...(R.extra || []), m]; for (const q of lamps) dark(D, q); S.sky({ amb: [0.3, 0.27, 0.4], dim: 1 }); S.cut(true); S.cam(...at); S.music('none'); S.sfx('creak'); yield S.sec(1); S.shake(8); S.sfx('roar'); m.say('WHO. WHO. WHO.', 2.4); S.card('The Unfinished', 'One arm, no face'); yield S.sec(2.6); S.cut(false); S.music('siege');
    let next = 0, n = 0, wait = 0; const NEED = ['It is afraid of the dark. Light all four lamps', 'There are nails sticking out of it. Pull them out', 'It does not know what it looks like. Send the light up to it with your mirror', 'Everything goes too fast for it. Go close to it, and stop the time'], CRY = [['DARK. DARK. DARK.', 'WHERE IS THE LIGHT.'], ['IT HURTS. IT HURTS HERE.', 'SHARP. SHARP.'], ['WHAT AM I.', 'HAVE I GOT A FACE.'], ['TOO MUCH. TOO MUCH.', 'EVERYTHING IS SO LOUD.']]; let nails = 3;
    const boom = (x, y, r, w = 1.2) => S.boom(x, y, r, { warn: w, pct: 0.13, el: 'neutral', what: 'something that did not mean to' }), good = (t) => { n++; m.hp = n; S.near(m, { t: 'hp', i: m.id, hp: n }); S.sfx('evolve'); S.fx('rise', m.x, m.y, { c: 'gold', n: 40, r: 1 }); m.say(t, 3); wait = S.w.now + 3; };
    D.bossPull = (p) => { if (n !== 1 || D2(p, m) > 8) return false; if (S.w.now < wait) return true; wait = S.w.now + 1.3; nails--; S.beam('nail', [p.x, p.y], [m.x, m.y], 'cyan'); S.later(0.3, () => S.beam('nail')); S.sfx('clang'); S.shake(8); m.play('hurt', 0.5); if (nails) { m.say(pick(['OW.', 'OW. ...OH.']), 1.4); for (let i = 0; i < 6; i++) boom(m.x + Math.cos((i / 6) * TAU) * 2.6, m.y + Math.sin((i / 6) * TAU) * 2.6, 1.1); } else good('OH. IT HAS STOPPED.'); return true; };
    D.onStill = (p) => { if (n !== 3) return; if (D2(p, m) > 5.5) return S.note('You are too far away from it.', 'info'); good('...QUIET.'); };
    const L = S.loop((dt, now) => {
      if (S.z.hold || now < D.still) return; if (now > (L.g || 0)) { L.g = now + 0.5; S.goal(NEED[Math.min(3, n)], { on: m, n, of: 4, q: 1 }); }
      if (n === 0) { const lit = lamps.filter((q) => q.on).length; if (lit === lamps.length) { S.sky({ amb: [0.62, 0.55, 0.5], dim: 1 }); good('LIGHT.'); } else if (lit && now > (L.w || (L.w = now + 14 + S.easy * 14))) { L.w = 0; dark(D, pick(lamps.filter((q) => q.on))); S.sfx('gust'); } if (!lit) L.w = 0; }
      if (n === 2 && now > wait && (R.hit || []).some(([a, b]) => Math.abs(a - 10) < 2 && Math.abs(b - 3) < 2)) good('IS THAT ME. ...I HAVE GOT EARS.');
      if (now > next && n < 4) { next = now + 2.3 - n * 0.15 + S.easy; const p = near(D, R, m); boom(p.x, p.y, 1.4); if (Math.random() < 0.5) for (let i = 1; i < 5; i++) { const a = Math.atan2(p.y - m.y, p.x - m.x); boom(m.x + Math.cos(a) * i * 1.6, m.y + Math.sin(a) * i * 1.6, 1, 0.9 + i * 0.15); } if (Math.random() < 0.6) { m.say(pick(CRY[Math.min(3, n)]), 2); S.sfx('creak'); m.play('atk', 0.6); } }
    });
    yield S.till(() => (n >= 4 && S.w.now > wait ? true : null), 0, () => { const h = S.hero; if (S.w.now < wait || n > 3) return; if (n === 0) for (const q of lamps) { S.w.warpTo(h, q.e.x, q.e.y + (q.e.y < R.oy + 6 ? 1 : -1)); D.light(R, q, h); } else if (n === 1) { S.w.warpTo(h, m.x - 3, m.y + 2); D.tool(h, 'magnet'); } else if (n === 2) { S.w.warpTo(h, ...D.at(R, 10, 7)); D.place(h, R, 10, 6, 1); } else { S.w.warpTo(h, m.x - 2, m.y + 2); if (S.w.now > D.cool) D.tool(h, 'watch'); } });
    S.unloop(L); S.goal(); S.music('none'); D.still = 0; m.play('sit', 60); R.big = m; D.over = yield* D.V.last(S, D, R); D.mem.done = 1;
  },
};
