// The Rocket That Would Not. Number fifteen has been standing on the cart for so long that it has got roots, and everybody has got an opinion about what it is for. Nobody has asked it.
import { D, R, pick } from '../craft/kit.js';
import { COLOURS, flower } from '../garden.js';
const NAMES = ['Nod', 'Gladys', 'Fifteen'], CUP = { rk_t1: 1, rk_t2: 2, rk_t3: 3 }, MIXED = { 1: [1], 2: [2], 3: [3], 4: [1, 2], 5: [2, 3], 6: [1, 3], 7: [1, 2, 3] };

export const ROCKET = {
  rocket: {
    name: 'The Rocket That Would Not', npc: 'fuse', lv: 12, map: 'haven', spot: ['haven', 39, 32], at: [39.5, 35.5], clear: [[39.5, 34, 4.6]], hour: 0.9, air: 'stars', music: 'dream', alone: true, xp: 3400, cr: 900, items: [['tonic', 2], ['clover', 2]],
    text: 'You look like somebody with patience. I have got none, it burnt off with the first eyebrows. There is one on the cart that will not go. Number fifteen. I have lit it nine times! It blows the match out. And on Tuesday I went to have a word with it, and it had got ROOTS. A rocket! In a pot! I do not know whether to call an engineer or a gardener. Come back when it is dark, and have a look at it. It does not care for me. I think I shout.',
    goal: 'Find out what is the matter with rocket number fifteen', hook: 'something small and blue on the cart is trying not to be seen.', done: 'I asked the next one, before I lit it. "Do you want to?" I said. It takes twice as long like that. But do you know, they go a great deal higher.',
    ends: [['up', 'Because It Wanted To', 'It lit itself. It had always been able to. Nobody had ever let it finish being afraid first.', [['tonic', 3]]], ['stay', 'A Rocket in a Pot', 'It stays where it is. It has got a view, a name and a great deal of earth. In spring it means to try a leaf.', [['clover', 4]]], ['string', 'Up, and Back Again', 'You tied a string to it. It was nobody\'s first idea of a rocket, and it is the only one that has ever come home and told them what it looks like.', [['seal', 3]]]],
    *run(S) {
      const h = S.hero, W = S.w, C = [39.5, 34]; function* talk(...l) { for (let i = 0; i < l.length; i += 2) yield S.say(l[i], l[i + 1]); }
      const at = (x, y) => S.spot([x, y]), fuse = S.npc('rk_fuse', 'Fuse Wetherby', ...at(41.6, 33), { d: 1, speed: 4 }), nm = () => S.mem.nm || 'Number fifteen', pot = S.prop('rk_shy', ...C, { name: nm(), glow: 'cyan' }), shy = { name: nm(), face1: 1, s: 'rk_shy' };
      const up = (k, c, x = 36.5, y = 29.5, tx, flat) => S.send({ t: 'rk', x, y, ...(flat ? { flat: 1 } : {}), p: Array.isArray(k) ? k : [0, 1, flower(k, c)], ...(tx ? { tx } : {}) }), title = (n) => { S.mem.nm = shy.name = n; S.redo(pot, { name: n, label: n }); };

      // ---- a word with it
      if (S.cp < 1) {
        if (!S.fails) {
          S.cut(true); S.cam(39.5, 34, 10); yield S.fade(0, '', '', 900); S.card('The Rocket That Would Not', 'Haven, after dark'); yield S.sec(2.4); fuse.face(pot); W.face(h, pot);
          yield* talk(fuse, 'There. Do not make any sudden movements. Good EVENING, fifteen! Shall we have another GO?', '', 'The rocket pulls itself down into the pot, as far as it will go. That is about a finger\'s breadth. A leaf goes up in front of its face.', fuse, 'You see? Four hundred rockets I have made, and all of them were GLAD to. I shall go and stand over there, before I say something.'); fuse.walk(42.6, 31.8); yield S.sec(1.2);
          const a = yield S.ask('', 'It looks at you past the leaf. It has got two very small eyes, and the look in them is one that you know.', ['"Hello. What is your name?"', '"You do not have to do anything."', '(Sit down beside it, and say nothing)']);
          yield* talk('', ['It thinks about it. It has got a number on its side, a 15, and it seems to know that that is not what you asked.', 'The leaf comes down a little. Nobody has started like that before.', 'You sit there. After a while it leans over. Not much. About as much as a rocket can.'][a]);
          const n = yield S.ask('', 'It ought to have a name, if one is going to talk to it.', NAMES); title(NAMES[n]); S.sfx('good'); pot.emote(2);
          yield* talk(shy, `...${NAMES[n]}.`, shy, 'Is it true that it is a LONG WAY?', h, '"Is what a long way?"', shy, 'Up.', '', 'So that is what it is. It is not that it will not. It is that nobody has told it anything about it, except how loud one is supposed to be.', shy, 'I have never seen anything go up and come down again. They go up, and then everybody claps, and then they are not there.');
        } else { S.fade(0); title(S.mem.nm || NAMES[0]); }
        // ---- keep the bubble up
        S.cut(true); fuse.at(42, 33.4); fuse.face(h); yield* talk(fuse, 'Up and DOWN again? Is that all? Well, I have got a hoop, and I have got soap!', fuse, 'Get under it, and it bounces off your head. Do not ask me why. I make a good soap.'); S.cut(false); S.music('comedy');
        const N = 14, air = []; let n = 0, lost = 0, id = 0; const go = () => S.goal(`Stand where the bubble comes down${n > 4 ? '. All of them' : ''}`, { n, of: N, q: n ? 1 : 0 });
        const toss = (b, x, y) => { for (let i = 0; i < 30; i++) { const a = R(0, 6.28), r = R(1.7, 3.1), p = [x + Math.cos(a) * r, y + Math.sin(a) * r]; if (Math.hypot(p[0] - C[0], p[1] - C[1]) < 4 && Math.hypot(p[0] - C[0], p[1] - C[1]) > 0.9 && air.every((q) => q === b || Math.hypot(q.to[0] - p[0], q.to[1] - p[1]) > 1.6)) { b.to = p; break; } } b.at = W.now + b.s; S.send({ t: 'sc', a: 'hop', i: b.e.id, x: b.to[0], y: b.to[1], s: b.s, h: 74, b: 30 }); S.ring(b.r, ...b.to, 1.05, 'gold'); };
        const blow = () => { const b = { e: S.prop('rk_bubble', fuse.x, fuse.y, { glow: 'cyan' }), s: 2.7 + S.easy * 2 - Math.min(0.7, n * 0.05), r: `bu${id++}`, to: [0, 0] }; air.push(b); S.sfx('blip'); toss(b, C[0], C[1]); }, burst = (b) => { air.splice(air.indexOf(b), 1); S.drop(b.e); S.ring(b.r); };
        go(); blow(); const L = S.loop((dt, now) => { if (S.z.hold || n >= N) return; for (const b of [...air]) { if (now < b.at) continue; b.e.x = b.to[0]; b.e.y = b.to[1]; if (Math.hypot(h.x - b.to[0], h.y - b.to[1]) < 1.15) { n++; S.sfx('blip'); S.fx('burst', ...b.to, { c: 'frost', n: 10, z: 34 }); go(); if (n === 5 || n === 10) { fuse.say(pick(['And ANOTHER!', 'You are not busy enough!']), 2); blow(); } if (n === 3) pot.say('It came DOWN again.', 2.4); if (n === 8) pot.say('And it is not cross about it!', 2.6); if (n < N) { b.s = Math.max(1.8, b.s - 0.05) + S.easy; toss(b, ...b.to); } } else { lost++; S.sfx('miss'); S.fx('burst', ...b.to, { c: 'frost', n: 26, z: 20 }); burst(b); if (lost === 1) pot.say('Oh.', 1.6); if (lost === 4) pot.say('It does not seem to mind that either.', 2.8); if (!air.length || air.length < (n >= 10 ? 3 : n >= 5 ? 2 : 1)) S.later(0.7, () => { if (n < N) blow(); }); } } });
        yield S.till(() => n >= N, 0, () => { if (air[0]) W.warpTo(h, ...air[0].to); }); S.unloop(L); for (const b of [...air]) { S.fx('burst', b.e.x, b.e.y, { c: 'light', n: 20, z: 24 }); burst(b); } S.goal(); S.save(1, ...C.map((v, i) => v + i * 1.5));
      } else { S.fade(0); title(S.mem.nm || NAMES[0]); }

      // ---- what it looks like from close by
      if (S.cp < 2) {
        S.cut(true); S.music('dream'); fuse.at(42.8, 33.4); fuse.face(h); pot.x = C[0]; W.face(h, pot);
        if (S.fails < 1) yield* talk(shy, 'So one can come down. All right. That was only soap, though. What is it like when it is one of US?', fuse, 'Ha! Now you are talking! Three tubes! I shout a colour, and your friend here loads it. Red, yellow, blue.', h, '"And if you shout green?"', fuse, 'Then you had better have been awake in school. Two tubes!', shy, 'I shall look. I shall look with ONE eye.'); S.cut(false); S.music('chase');
        const T = [['rk_t1', 36.6, 34.6], ['rk_t2', 38, 37.2], ['rk_t3', 41.4, 37]].map(([s, x, y]) => S.prop(s, ...at(x, y), { use: `Load ${COLOURS[CUP[s]][0].toLowerCase()}`, label: COLOURS[CUP[s]][0], glow: 'gold' })), list = [1, 3, 2, 4, 1, 6, 5, 4, 5, 7], cry = (c) => `${COLOURS[c][0].toUpperCase()}!`; let k = 0, slow = 0;
        while (k < list.length) {
          const c = list[k], need = new Set(MIXED[c]), sec = 6.4 - k * 0.22 + (need.size - 1) * 2.2 + S.easy * 4, until = W.now + sec, name = c === 7 ? 'STARS! All of them!' : cry(c); fuse.say(name, 2.4); S.sfx('rkTick'); let bad = '';
          while (need.size && !bad) {
            S.goal(`"${name}"${need.size < MIXED[c].length ? ` One more tube.` : ''}`, { n: k, of: list.length, time: Math.max(0.5, until - W.now) }); S.used = null;
            const e = yield S.till(() => { const u = S.used; S.used = null; return u && T.includes(u) ? u : W.now > until ? 'late' : null; }, 0, () => { S.used = T.find((q) => need.has(CUP[q.s])); });
            if (e === 'late') bad = 'late'; else if (!need.has(CUP[e.s])) bad = 'wrong'; else { need.delete(CUP[e.s]); S.sfx('tick'); S.fx('rise', e.x, e.y, { c: ['', 'fire', 'gold', 'cyan'][CUP[e.s]], n: 14 }); if (need.size) S.radio(fuse, pick(['And?', 'Go on, go on!', 'Half of it!']), 1.4); }
          }
          if (bad) { slow++; S.sfx('miss'); S.fx('poof', T[1].x, T[1].y); fuse.say(bad === 'late' ? pick(['Too late! It has gone out!', 'Now it is only a warm tube.']) : pick(['That is not a colour! That is an accident!', 'Pfff. Brown. Nobody wants a BROWN one.']), 2.2); yield S.sec(1.1); continue; }
          k++; for (const q of MIXED[c]) S.fx('burst', T[q - 1].x, T[q - 1].y, { c: 'gold', n: 16 }); up(c === 7 ? 3 : k % 6, c, 38.4, 31.6, '', 1); if (k === 2) pot.say('That was LOUD.', 2); if (k === 4) pot.say('Orange. I did not know that there was orange.', 2.8); if (k === 7) pot.say('...Both eyes.', 2.4); yield S.sec(k < 4 ? 1.3 : 0.7);
        }
        S.goal(); S.mem.slow = slow; yield S.sec(2.4); for (const e of T) S.redo(e, { use: '', glow: '' }); S.save(2, C[0], C[1] + 1.5); for (const e of T) S.drop(e);
      }

      // ---- nobody lights it but itself
      if (S.cp < 3) {
        S.cut(true); fuse.at(43, 33.6); fuse.face(pot); const heap = [[36, 31.2], [43.4, 30.8], [35.4, 37], [43.6, 37.2]].map((p) => S.prop('rk_tube', ...at(...p)));
        if (S.fails < 1) yield* talk(shy, 'I should like to think about it. Is one allowed to think about it?', fuse, 'Take all the time you like! There is no hurry! I shall just put these warm tubes over here, on top of the others, where I keep the...', '', 'It is not a large bang. It is the kind that is followed by a great many small ones.'); S.shake(10); S.sfx('boom'); S.flash('#ffd9a0', 300); for (const e of heap) S.fx('boom', e.x, e.y, { c: 'fire', r: 1.6, j: 2 });
        yield S.say(fuse, 'The powder! It is running all over the square! Stamp on it! STAMP on it! They are going for the POT!'); if (S.fails < 1) yield S.say(shy, 'I had not DECIDED!'); S.cut(false); S.music('chase');
        const N = 18, live = []; let out = 0, sent = 0, hit = 0, nx = 0, nb = W.now + 4, c = 0; const go = () => S.goal(`Stamp out the sparks before they get to ${nm()}`, { n: out, of: N, bar: 1 - hit / 4, q: out ? 1 : 0 }); go();
        const M = S.loop((dt, now) => {
          if (S.z.hold || out >= N) return; const most = sent < 5 ? 1 : sent < 12 ? 2 : 3;
          if (now > nx && live.length < most) { nx = now + R(0.7, 1.5) + S.easy; const a = R(0, 6.28), r = 6.2; live.push({ id: `sp${c++}`, x: C[0] + Math.cos(a) * r, y: C[1] + Math.sin(a) * r, v: 1.15 + Math.min(0.7, sent * 0.04) - S.easy, f: 0, w: R(0, 6) }); sent++; S.sfx('rkUp'); }
          for (const s of [...live]) {
            const d = Math.hypot(C[0] - s.x, C[1] - s.y), w = Math.sin(now * 3 + s.w) * 0.5; const ux = (C[0] - s.x) / d, uy = (C[1] - s.y) / d; s.x += (ux - uy * w) * s.v * dt; s.y += (uy + ux * w) * s.v * dt; const gone = Math.hypot(h.x - s.x, h.y - s.y) < 0.95;
            if (now > s.f) { s.f = now + 0.16; S.beam(s.id, [s.x, s.y], C, 'gold'); S.fx('burst', s.x, s.y, { c: 'gold', n: 7, z: 5, sp: 2 }); }
            if (gone) { out++; S.sfx('hit'); S.fx('poof', s.x, s.y); if (out === 6) fuse.say('With BOTH feet!', 2); if (out === 12) pot.say('Mind your toes!', 2); } else if (d > 0.7) continue; else { hit++; S.sfx('boom'); S.shake(6); S.fx('burst', ...C, { c: 'fire', n: 40, z: 30 }); pot.say(pick(['OW!', 'Not YET!', 'My leaf!']), 1.6); if (hit > 3) { S.fail(`${nm()} went off before it had made up its mind. That is not how it ought to be.`); return; } }
            S.beam(s.id); live.splice(live.indexOf(s), 1); go(); if (out >= N) for (const q of live) S.beam(q.id);
          }
          if (now > nb) { nb = now + R(2.6, 4) + S.easy * 2; const e = pick(heap), v = h.path && h.path[0], a = v ? Math.atan2(v[1] - h.y, v[0] - h.x) : 0, k = v ? 1.2 : 0; S.boom(h.x + Math.cos(a) * k, h.y + Math.sin(a) * k, 1.3, { warn: 1.3 + S.easy, pct: 0.08, el: 'fire', what: 'a rocket that went sideways' }); S.fx('rise', e.x, e.y, { c: 'fire', n: 16 }); S.sfx('rkWee'); }
        });
        yield S.till(() => out >= N, 0, () => { const s = live[0]; if (s) W.warpTo(h, s.x, s.y); }); S.unloop(M); for (const s of live) S.beam(s.id); S.goal(); yield S.sec(1); for (const e of heap) S.drop(e); S.save(3, C[0], C[1] + 1.5);
      }

      // ---- up?
      S.cut(true); S.music('tender'); S.sky({ hour: 0.95 }); W.warpTo(h, ...at(C[0], C[1] + 1.6)); W.face(h, pot); fuse.at(41.8, 34.8); fuse.face(pot); S.cam(C[0], C[1] + 0.4); yield S.sec(1);
      yield* talk(fuse, 'Well. That was my fault. I ought to have asked. Thirty-one years, and I have never asked one of them.', fuse, '...Would you LIKE to, fifteen?', shy, `It is ${nm()}.`, fuse, `${nm()}. I beg your pardon.`, shy, 'You stood in front of me. All those sparks, and you stood in front. Nobody has ever minded WHEN.', shy, 'I think that I am still afraid. But it is a different size now. What would you do, if you were a rocket?');
      const c = yield S.ask('', `${nm()} looks at you. So does Fuse. It is very quiet on the square.`, ['"I should be afraid. And then I should go."', '"I should stay in the pot, and grow something."', '"I should tie a string to myself."']);
      if (c === 0) {
        yield* talk(shy, 'Both? One can do BOTH?', '', 'It gets up. The roots come out of the earth one by one, quite carefully, as if it were taking off a pair of boots that somebody else is going to wear.', shy, 'Stand back, please. I have always wanted to say that.'); S.redo(pot, { s: 'rk_shy2', glow: 'gold' }); S.sfx('rkUp'); yield S.sec(1.8); S.drop(pot); S.prop('planter', ...C); S.fx('rise', ...C, { c: 'gold', n: 60 }); S.shake(4); S.music('none');
        up([0, 1, flower(0, 7), 4, 0, flower(3, 3), 4, 2, flower(3, 3), 7, 1, flower(5, 7), 10, 0, flower(1, 2), 10, 2, flower(1, 2), 13, 1, flower(3, 7)], 0, C[0], C[1] - 1, nm().toUpperCase()); S.cam(); yield S.sec(9.5); S.music('tender');
        yield* talk(fuse, 'It wrote its NAME. I never put that in. There is not a rocket in the world that can... I never PUT that in!', '', 'On the edge of the flowerpot there is a leaf, laid there quite tidily. It is still a little warm.'); S.ending = 'up';
      } else if (c === 1) {
        yield* talk(shy, 'One can do THAT?', fuse, 'Of course one can\'t! It is a ROCKET! It is... it is...', '', 'Fuse stops. You can see how it goes round, behind the third set of eyebrows.', fuse, '...It is out of the powder business. That is what it is. I shall put a sign on you. "Not for sale." And a saucer underneath.'); S.fx('rise', ...C, { c: 'heal', n: 50 }); S.redo(pot, { glow: 'green' }); S.sfx('evolve'); pot.emote(2);
        yield* talk(shy, 'And I can watch the others. From here. With both eyes.', fuse, 'Best seat in the house. You can tell me what is wrong with them.', shy, 'The green ones are too short.', fuse, '...They ARE too short. I have been saying so for YEARS.'); up([0, 1, flower(0, 5), 3, 0, flower(3, 5), 3, 2, flower(3, 5), 6, 1, flower(5, 2)], 0); S.cam(); yield S.sec(5); S.ending = 'stay';
      } else {
        yield* talk(fuse, 'A STRING? On a rocket? What would you do with a rocket on a string?', h, '"Pull."', '', `Nobody says anything for a while. Then Fuse gets out a ball of string. It takes a very long time to find the end. ${nm()} insists on tying the knot.`); S.redo(pot, { s: 'rk_shy2', glow: 'gold' }); S.sfx('rkUp'); yield S.sec(1.4); const hop = (x, y, s, H) => S.send({ t: 'sc', a: 'hop', i: pot.id, x, y, s, h: H }); S.sfx('rkWee'); hop(...C, 7, 260); const B = S.loop(() => { S.beam('str', [h.x, h.y], C, 'white'); }); S.fx('rise', ...C, { c: 'gold', n: 50 }); yield S.sec(1.4);
        S.radio(shy, 'I can see the SEA! I can see the back of the clock! There is somebody on the roof of the bakery, eating a bun!', 4.6); yield S.sec(5.4); S.unloop(B); S.beam('str'); S.redo(pot, { s: 'rk_shy', glow: 'cyan' }); S.fx('dust', ...C, { n: 8 }); S.sfx('land'); pot.emote(2);
        yield* talk(shy, 'It is not a long way at ALL. It is just the right way. Again?', fuse, 'Again? AGAIN? There is no AGAIN with a...', '', 'Fuse looks at the string. Then at the four hundred on the cart. Then at the string.', fuse, 'I shall need more string.'); S.ending = 'string';
      }
      fuse.emote(2); S.sfx('evolve'); yield S.sec(1.4); void D; return S.ending;
    },
  },
};
