// The Word Shop: what the server does when somebody writes a spell of their own, and a very small word that has run away.
import { craft, D, R, pick } from '../craft/kit.js';
import { AT } from '../craft/sets.js';
import { WORD_IDS, fresh, knows, mayWrite, pagesAt } from '../words.js';
let count = () => {}; export const useWordCount = (f) => { count = f; };
const known = (p) => count(p, 'wdKnown', WORD_IDS.filter((k) => knows(p.c, k)).length, true);
export const WORD_OPS = {
  // writing costs nothing, and can be done anywhere: all that is asked is that the page, the ink and the words are one's own
  wd(p, m) {
    const c = p.c, x = (c.x2.wd ||= fresh()), i = m.i; if (!Number.isInteger(i) || i < 0 || i >= pagesAt(c.level)) return; const was = x.s[i];
    if (m.a === 'drop') { if (!was) return; x.s[i] = null; c.hot = c.hot.map((q) => (q === was ? null : q)); p.dirty = true; p.me(); return; }
    if (m.a !== 'write' || !mayWrite(c, m.k) || x.s.includes(m.k)) return; if (was && p.castNow && p.castNow.k === was) { p.note('Finish saying it first.', 'info'); return; }
    if (was && p.cds[was] > p.w.now) p.cds[m.k] = Math.max(p.cds[m.k] || 0, p.cds[was]); // a new sentence does not make anybody less out of breath
    x.s[i] = m.k; x.n++; if (was && c.hot.includes(was)) c.hot = c.hot.map((q) => (q === was ? m.k : q)); else if (!c.hot.includes(m.k)) { const at = c.hot.findIndex((q, j) => !q && j < 18); if (at >= 0) c.hot[at] = m.k; else p.note('There is no room on your bar. Drag it there yourself.', 'info'); }
    count(p, 'wdMade'); known(p); p.dirty = true; p.me();
  },
};
export function spoke(p) { count(p, 'wdCast'); }
// ---- everything here is as the signs say. A sign may have a NOT hung on it
const SIGN = [
  { k: 'gate', x: -10.6, y: -2, a: 'THE GATE IS', b: 'LOCKED', wall: -10 }, { k: 'door', x: -3.6, y: -2, a: 'THE DOOR IS', b: 'OPEN', not: 1, wall: -2, need: 0 },
  { k: 'dark', x: 1.4, y: -2.6, a: 'IT IS', b: 'DARK', not: 1 }, { k: 'dog', x: 3.4, y: 2.6, a: 'THE DOG IS', b: 'ANGRY', not: 1 },
  { k: 'bridge', x: 5, y: -2.6, a: 'THE BRIDGE IS', b: 'BROKEN', wall: 8 }, { k: 'goose', x: 9.8, y: 2.4, a: 'THE GOOSE IS', b: 'IN THE WAY', wall: 13 }, { k: 'last', x: 17.4, y: -2, a: 'THIS IS', b: 'AS FAR AS YOU GET', wall: 18 },
];
const reads = (s) => `${s.a}${s.not ? ' NOT' : ''} ${s.b}`;
export const shut = (s) => (s.k === 'door' ? !!s.not : !s.not);
export const WORDSHOP = {
  onlynot: {
    name: 'The Smallest Word There Is', npc: 'blott', lv: 20, map: 'tr_wd_street', at: AT.tr_wd_street, hour: 0.42, music: 'comedy', xp: 21000, cr: 2500, items: [['potion_m', 8]],
    text: 'I have lost one. One of the SMALL ones. It was lying right there, between "nose" and "nothing", and I left the window open. It is NOT. (She waits.) No, that is what it is called. NOT. And you may laugh, but it is rather important! The whole street has begun to do as it says on the signs. It says WALK ON THE GRASS. It says FEED THE GOOSE. It says I AM OPEN on the shop, all night long, and people come IN.', goal: 'Catch the word NOT, and get it through the street', hook: 'a very small word has run away, and now everything is allowed.', done: 'It is lying between "nose" and "nothing" again. I have put a paperweight on it. You may borrow it whenever you like, but do NOT lose it. Oh. There it went again.',
    ends: [['on', 'This Is NOT the End', 'You hung it on the last sign in the street. There is more street now. Nobody knows where it goes, but the goose has gone there, with a suitcase.', [['pearl', 2]]], ['her', 'You Are NOT Alone', 'You hung it on the note on her door. She has not taken it down. There are tea and biscuits at four, every day, for whoever comes.', [['aetherore', 6]]]],
    *run(S) {
      const C = craft(S), { h, W, begin, choose, P } = C, bl = C.who('wd_blott', 'Miss Inka Blott', -21.6, -1.4, { d: 1 }), book = C.prop('st_lectern', -18.6, -1.6, { name: 'The Dictionary, at N' }); W.warpTo(h, ...P(-20, 1.6)); S.wide = [C.X, C.Y, 34];
      yield* begin(-20, 1, bl, 'There it is! THERE! Do not chase it, whatever you do. It is NOT. It does the opposite.', bl, 'If you go towards it, it goes away. If you go away from it... yes. Exactly. It is a very lonely word.');
      if (S.cp < 1) {
        const n = C.beast('inkblot', -14.6, 0.6, { name: 'NOT', scale: 0.8 }); let got = false, lx = h.x, ly = h.y, tg = 0; n.say('NOT!', 2); S.shy = { n, book };
        const L = S.loop((dt, now) => { if (S.z.hold || got) return; const vx = h.x - lx, vy = h.y - ly, mv = Math.hypot(vx, vy); lx = h.x; ly = h.y; const d = D(h, n); if (mv > 0.02 && now > (L.n || 0)) { L.n = now + 0.25; const to = (vx * (n.x - h.x) + vy * (n.y - h.y)) / (mv * (d || 1)); if (to > 0.35 && d < 7) { const a = Math.atan2(n.y - h.y, n.x - h.x) + R(-0.5, 0.5), x = Math.min(C.X - 11.4, Math.max(C.X - 23, n.x + Math.cos(a) * 1.6)), y = Math.min(C.Y + 3, Math.max(C.Y - 3, n.y + Math.sin(a) * 1.6)); n.walk(x, y, 3.6); if (Math.random() < 0.2) n.say(pick(['NOT!', 'Not here!', 'Not you!']), 1); } else if (to < -0.2 && d > 1.3) { n.walk(h.x, h.y, 3.1); if (Math.random() < 0.12) n.say(pick(['...not?', 'Do not go.', 'Not yet!']), 1.2); } } if (D(n, book) < 1.7) got = true; if (now > tg) { tg = now + 0.3; S.ring('bk', book.x, book.y, 1.7, 'gold', { fill: 1 }); S.goal('Walk AWAY from it, past the dictionary, and it will follow', { x: book.x, y: book.y }); } });
        yield S.till(() => got || null, 0, () => { got = true; }); S.unloop(L); S.shy = null; S.ring('bk'); S.goal(); S.sfx('chime'); S.fx('poof', n.x, n.y); n.leave(); S.save(1, ...P(-18, 0.6));
        yield* C.say(bl, 'HA! (She slams the book. It says "not!" from inside.) Good. No, wait. Take it with you. The street is still doing as it is told, and someone has got to go to the other end and see how bad it is.', bl, 'Hang it on a sign, and it is NOT so. Take it down, and it is so again. There are a few more of them hanging out there. Somebody was careful, once.');
      }
      // ---- the street
      const g = SIGN.map((s) => ({ ...s })), at = Object.fromEntries(g.map((s) => [s.k, s])), dog = C.beast('cg_dog', -0.2, 2.2, { name: 'The Dog' }), goose = C.beast('goose', 13, 0, { name: 'The Goose', scale: 1.5 }), end = C.prop('st_lectern', 21.6, 0.6, { use: 'Read it', name: 'The Last Page' }); let bag = 1, skip = false, nip = 0, tg = 0, was = {};
      for (const s of g) { [s.wx, s.wy] = P(s.x, s.y); s.e = S.prop('sign', s.wx, s.wy, { name: reads(s), use: 'Read it' }); }
      const show = () => g.forEach((s) => s.e.look({ name: reads(s), label: reads(s), use: s.not ? 'Take down the NOT' : bag ? 'Hang up a NOT' : 'Read it' })), walls = () => { for (const s of g) if (s.wall != null) { const w = shut(s); if (was[s.k] === w) continue; was[s.k] = w; for (let i = 0; i < 5; i++) S.ring(`${s.k}${i}`, ...(w ? [...P(s.wall, -3.4 + i * 1.7), 0.85, 'red', { fill: 1 }] : [])); } };
      show(); walls(); S.signs = { g, at, bag: () => bag, end };
      const L = S.loop((dt, now) => {
        if (S.z.hold) return; for (const s of g) if (s.wall != null && shut(s) && !skip) { const x = C.X + s.wall, d = h.x - x; if (Math.abs(d) < 0.75) { W.halt(h); h.path = null; W.warpTo(h, x + (d < 0 ? -0.85 : 0.85), h.y); if (now > nip) { nip = now + 1.5; S.sfx(s.k === 'goose' ? 'bark' : 'clang'); if (s.k === 'goose') goose.say(pick(['HONK.', 'It says so. On the sign.']), 1.6); else S.speak({ gate: 'It is locked. It says so.', door: 'It is NOT open. It says so.', bridge: 'It is broken. It says so!', last: 'This is as far as I get. It says so.' }[s.k], 1.6); } } }
        if (!at.dog.not && !skip) { const d = D(dog, h); if (now > (L.d || 0)) { L.d = now + 0.3; dog.walk(Math.max(C.X - 1, Math.min(C.X + 7, h.x)), h.y, 2.7 - S.easy * 0.4); if (h.x > C.X + 8.6 && Math.random() < 0.05) dog.say('(It does not like bridges.)', 2); if (Math.random() < 0.2) dog.say(pick(['GRRR!', 'WOOF!', 'It is on the sign!']), 1); } if (d < 0.9 && now > (L.g || 0)) { S.burn(h, 0.06, 'the dog', 'neutral'); at.dog.not = 1; bag = Math.max(0, bag - 1); if (bag + g.filter((s) => s.not).length > 4) { const o = g.find((s) => s.not && s.k !== 'door' && s.k !== 'dark' && s.k !== 'dog' && s.wall > (h.x - C.X)); if (o) o.not = 0; } dog.say('...Sorry. It is NOT me. It is the sign.', 2.4); dog.walk(...P(-0.2, 2.2), 3); show(); walls(); S.sfx('hit'); } }
        if (now > tg) { tg = now + 0.4; S.goal(`Everything is as the signs say. Get to the last page. In your pocket: ${['no NOT', 'one NOT', 'two NOTs', 'three NOTs', 'four NOTs'][bag] || 'a lot of NOTs'}`, { x: end.x, y: end.y }); }
      });
      for (;;) {
        const q = S.use([...g.map((s) => s.e), end]); q.auto = () => { skip = true; S.used = end; }; const e = yield q; if (!e) continue; if (e === end) break; const s = g.find((o) => o.e === e); if (!s) continue;
        if (s.not) { s.not = 0; bag++; S.sfx('whoosh'); e.say('not!', 1); if (s.k === 'dog') { L.g = S.z.w.now + 1.5; L.d = L.g; dog.say('...What did you do with my NOT?', 1.6); } } else if (bag) { s.not = 1; bag--; S.sfx('chime'); e.say('NOT!', 1.2); S.fx('ring', e.x, e.y, { c: 'gold', r: 1.1 }); } else { S.sfx('miss'); S.speak(`"${s.a} ${s.b}." I have no NOT left.`, 2); continue; }
        if (s.k === 'dark') S.sky({ hour: s.not ? 0.42 : 0.98, wx: '' }); if (s.k === 'goose' && s.not) { goose.say('Very well. I am NOT here.', 2); goose.walk(...P(13, -3.6), 2.4); } else if (s.k === 'goose') goose.walk(...P(13, 0), 2.4); show(); walls();
      }
      S.unloop(L); S.signs = null; S.goal(); for (const s of g) if (s.wall != null) for (let i = 0; i < 5; i++) S.ring(`${s.k}${i}`); S.sky({ hour: 0.42, wx: '' });
      S.cut(true); S.music('tender'); h.path = null; W.halt(h); W.warpTo(h, ...P(20.4, 1.2)); bl.at(...P(23, 1.4)); S.cam(...P(21.6, 0.4), 800);
      yield* C.talk('', 'There is one last sign out here. It says: THIS IS THE END. And beside it there is a small note, in a neat hand, that has been torn off a door. It says: I AM ALONE.', bl, 'Oh. That one is mine. I put it up as a joke. I had meant to write "I am alone IN THE SHOP TODAY", but there was no more room. (She does not look at you.) And then it was as it was. One does as it says on the signs.', '', 'The NOT is wriggling in your pocket. There is only one of it left.');
      const a = yield* choose(bl, 'Well. Where are you going to hang it?', [['THIS IS ___ THE END.', '(There is a creak, and the street gets a bit longer. And then a bit more.) Good heavens. There is a BAKERY.', ''], ['I AM ___ ALONE.', '(She reads it. She reads it one more time, with a finger under the word.) ...No. No, that is quite right. So it says.', '']]); S.ending = a ? 'her' : 'on'; S.sfx('good'); bl.emote(2); S.fx('burst', ...P(21.6, 0.4), { c: 'gold', n: 24 }); yield S.sec(1);
    } },
};
