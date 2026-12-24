// What a case is made of: a notebook, a room to look round in, people who tell you what happened, and the moment when one of them says something that cannot be true.
import { pick } from './kit.js';

const ASK = ['Go on.', 'Tell me more about that.', 'That is not true. Look at this.'], NIX = { t: 'Never mind', d: 'Listen to it once more' };
const SHRUG = ['That is all there is to say about it.', 'What else would you like to know? It was a Tuesday.', 'I have already said it. I can say it again, but it will be the same.'];
const MISS = ['And what has THAT got to do with it?', 'I see it. It is very nice. So?', 'Is that supposed to frighten me?', 'You are waving things about. Please stop.'];

// `T` is everything that can turn up: { id: [prop, name, what it tells you] }
// Inspector Moth, private detective. He is drawn to lamps, and there is usually a goat in it
export const inspector = (S, C, a, b, lamps = [], o = {}) => {
  const e = C.who('ca_moth', 'Inspector Moth', a, b, { speed: 2.2, ...o }); let i = 0, n = 0;
  e.flit = () => S.loop((dt, now) => { if (S.z.hold || e.stay || now < n || e.path) return; n = now + 5 + Math.random() * 6; if (!lamps.length) return; const [x, y] = C.spot(...lamps[i++ % lamps.length], 1.2); e.walk(x, y, 2.2); if (Math.random() < 0.55) e.say(pick(['What a very good lamp.', 'I am only looking.', 'Is it warm in here, or is it me?', 'Hm! HM!', 'I have seen enough. I have seen it twice.', 'Nobody move. ...You may move.', 'Goats. Mark my words.']), 2.6); });
  return e;
};

export const sleuth = (S, C, T, { mate = null } = {}) => {
  const bag = [], has = (id) => bag.includes(id), thing = (id) => ({ face1: 1, s: T[id][0], name: T[id][1] }), smart = (p) => Math.random() < p, card = (id) => ({ t: T[id][1], p: T[id][0], d: T[id][2] });
  const K = {
    bag, has,
    have(...ids) { for (const id of ids) if (!has(id)) bag.push(id); }, // what was in the notebook when you fell
    *got(id) { if (has(id)) return; bag.push(id); S.sfx('pick'); S.cut(true); yield S.say(thing(id), T[id][2]); S.note(`In the notebook: ${T[id][1]}`, 'good'); S.cut(false); },
    // things to look at. Everything with `ev` goes into the notebook, and the rest is only the world
    *search(L, { m = 'Look round for something that does not fit' } = {}) {
      S.cut(false);
      const E = L.map((q) => Object.assign(q.e || C.prop(q.s, ...q.at, { solid: !!q.big, ...(q.o || {}) }), { q })), need = E.filter((e) => e.q.ev), todo = () => need.filter((e) => !has(e.q.ev)), word = (e, use) => (e.look ? e.look({ use }) : S.redo(e, { use })); let idle = S.w.now;
      for (const e of E) if (!(e.q.ev && has(e.q.ev))) word(e, e.q.use || 'Look at it');
      while (todo().length) {
        S.goal(m, { n: need.length - todo().length, of: need.length, q: todo().length < need.length ? 1 : 0, ...(S.easy || S.w.now - idle > 45 ? { on: todo()[0] } : {}) }); const u = S.use(E.filter((e) => e.use), 46); u.auto = () => { S.used = smart(0.85) ? todo()[0] : pick(E.filter((e) => e.use)); }; const e = yield u; if (!e) continue; idle = S.w.now;
        S.w.face(S.hero, e); if (e.q.say) yield* C.say(...(typeof e.q.say === 'function' ? e.q.say() : e.q.say)); if (e.q.ev) yield* K.got(e.q.ev); if (e.q.then) yield* e.q.then(e); if (!e.q.stay) word(e, '');
      }
      for (const e of E) if (e.use) word(e, ''); S.goal();
    },
    // which of the things that I have? Gives what was shown
    *show(who, q, right, { wrong = [], from } = {}) {
      const R = [right].flat(); for (let n = 0; ; n++) { const L = (from || bag).slice(), a = S.ask(who, q, L.map(card)); a.auto = () => S.pull(smart(0.8) ? L.indexOf(R.find((r) => L.includes(r))) : Math.floor(Math.random() * L.length)); const id = L[yield a]; if (R.includes(id)) { S.sfx('good'); return id; } S.sfx('bad'); S.shake(3); yield S.say(who, wrong[n % (wrong.length || 1)] || 'No. Think again. It is in the notebook.'); }
    },
    // which of these people? `L`: [sprite, name, what about them]
    *whom(who, q, L, right, { wrong = [] } = {}) { for (let n = 0; ; n++) { const a = S.ask(who, q, L.map(([s, t, d]) => (s.startsWith('p:') ? { p: s.slice(2), t, d } : { s, t, d }))); a.auto = () => S.pull(smart(0.7) ? right : Math.floor(Math.random() * L.length)); const i = yield a; if (i === right) { S.sfx('good'); return n; } S.sfx('bad'); S.shake(3); yield S.say(who, (Array.isArray(wrong[i]) ? wrong[i][0] : wrong[i]) || 'No. That does not fit. Look at the notebook.'); } },
    // the loud part
    *but(m = 'Hold on!') { S.cut(true); S.send({ t: 'sc', a: 'but', m }); S.sfx('clang'); S.shake(9); S.flash('#fff6d8', 260); yield S.sec(1.25); },
    // somebody tells you what happened. L: [{ m, ask: [...], more: {another statement}, no: { id: [...what happens then] } }]
    *hear(who, title, L, { trust = 5, hint, wrong = MISS, yell, start = [] } = {}) {
      S.cut(true); if (who.id) S.cam(who); if (start.length) yield* C.talk(...start); yield S.card(title, `What ${who.name} says`, 2.2); yield S.sec(0.7); L = L.slice(); let left = trust + Math.round(S.easy * 6), i = 0, round = 0, bad = 0;
      for (;;) {
        const q = L[i], w0 = q.who || who, a = S.ask(w0, q.m, ASK, 0); Object.assign(a.msg, { of: [i + 1, L.length], tr: left }); const best = L.findIndex((v) => v.no), dig = L.findIndex((v) => v.more); a.auto = () => S.pull(smart(0.12) ? 1 : i === best ? 2 : i === dig ? 1 : 0); const v = yield a;
        if (v === 0) { i++; if (i >= L.length) { i = 0; round++; if (mate && (round === 2 || round === 4) && hint) yield S.say(mate, hint); else if (mate && round === 1) yield S.say(mate, pick(['From the beginning, then. Something in there does not fit with the notebook.', 'Once more. Ask about the parts that sound too smooth.', 'Hm. Again. Listen to what it says, and not to how it says it.'])); } continue; }
        if (v === 1) { yield* C.talk(...(q.ask || [w0, pick(SHRUG)])); if (q.more) { L.splice(i + 1, 0, q.more); q.more = null; S.sfx('chime'); S.note('There is something new in what they say', 'good'); i++; } continue; }
        const B = bag.map(card), w = S.ask(w0, `"${q.m.replace(/^\[\w+\] /, '')}"`, [...B, NIX]); Object.assign(w.msg, { tr: left, mo: 'cross' }); w.auto = () => S.pull(q.no && smart(0.9) ? bag.findIndex((id) => q.no[id]) : B.length); const k = yield w, id = bag[k]; if (!id) continue;
        if (q.no && q.no[id]) { yield* K.but(yell); yield* C.talk(...q.no[id]); return id; }
        left--; bad++; S.sfx('miss'); S.shake(4); yield S.say(w0, pick(wrong)); if (mate && hint && bad === 2) yield S.say(mate, hint); if (left <= 0) { S.fail(`${who.name} has had enough of you, and goes for a walk. Then comes back.`); yield S.sec(99); }
      }
    },
    // somebody has decided to run for it. They have to stop for breath
    *grab(e, pts, { m = 'Catch them! Everybody has to stop for breath', v = 4.4, r = 1.5, puff = ['Ha... haah...', 'One moment...', 'I am not... as young...'], use } = {}) {
      S.cut(false); let i = 0, tired = 0; e.speed = v; const L = S.loop((dt, now) => { if (S.z.hold || e.path || now < tired) return; i = (i + 1 + Math.floor(Math.random() * 2)) % pts.length; const [x, y] = C.spot(...pts[i], 1); if (Math.hypot(x - S.hero.x, y - S.hero.y) < 2.4) return; if (Math.random() < 0.34 && L.n) { tired = now + 1.5 + S.easy * 2; L.n = 0; if (e.say) e.say(pick(puff), 1.4); return; } L.n = 1; e.walk(x, y, v); });
      S.goal(m, { on: e }); yield S.till(() => (Math.hypot(e.x - S.hero.x, e.y - S.hero.y) < r ? true : null), 0, () => S.w.warpTo(S.hero, e.x, e.y)); S.unloop(L); S.w.halt(e); S.goal(); S.sfx('good'); S.fx('burst', e.x, e.y, { c: 'dust', n: 24, z: 12 });
    },
    // the end of a case: a stamp, and the small thing that nobody wants to talk about
    *shut(n, m) { S.cut(true); S.sfx('forge'); S.shake(5); yield S.card(`Case ${n} is closed`, m, 2.8); yield S.sec(0.9); },
  };
  return K;
};
