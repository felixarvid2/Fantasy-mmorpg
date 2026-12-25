// Returned to Tallow & Nobody, the fourth thing: a watch that gives you the last quarter of a minute again. You are still in it, the last time that you were there. That is how one person carries a bed.
import { craft, pick } from '../craft/kit.js';
import { AT } from '../craft/sets.js';
const STEP = 0.2, OPEN = 2;
// gates: [where, the stone that opens it]. A gate is only open for as long as somebody stands on its stone
export const YARDS = [{ from: [-16, 0], gates: [[-9, [-13, 3.4]]], to: [-4.5, 0] }, { from: [-6, 0], gates: [[0, [-3.4, -3.6]], [7, [3.6, 3.6]]], to: [12, 0] }];
// how the bed goes: [second, x, y, how many corners everybody has moved on]
export const WAY = [[0, -14, 0, 0], [1.3, -14, 0, 0], [3.5, -9, 0, 0], [5, -5.2, 1.5, 0], [5.6, -5.2, 1.5, 0], [7.4, -5.2, 1.5, 1], [7.8, -5.2, 1.5, 1], [9.9, 0, 0, 1], [11.6, 3.6, -1.6, 1], [12.1, 3.6, -1.6, 1], [13.9, 3.6, -1.6, 2], [14.3, 3.6, -1.6, 2], [15.9, 7, 0, 2], [18.2, 13, 0, 2], [18.6, 13, 0, 2]];
export const bedAt = (t) => { let i = 0; while (i < WAY.length - 2 && WAY[i + 1][0] <= t) i++; const a = WAY[i], b = WAY[i + 1], k = Math.max(0, Math.min(1, (t - a[0]) / (b[0] - a[0]))); return [1, 2, 3].map((q) => a[q] + (b[q] - a[q]) * k); };
const CORNER = [[1.9, 1.3], [-1.9, 1.3], [-1.9, -1.3], [1.9, -1.3]];
export const cornerAt = (i, t) => { const [x, y, r] = bedAt(t), k = Math.floor(r), f = r - k, a = CORNER[(i + k) % 4], b = CORNER[(i + k + 1) % 4]; return [x + a[0] + (b[0] - a[0]) * f, y + a[1] + (b[1] - a[1]) * f]; };
const LAST = WAY[WAY.length - 1][0];
const CHAT = ['Is it me, or is it me?', 'I remember this bit.', 'You are doing it wrong. I would know.', 'Do I really walk like that?', 'Do not look at me. I shall forget what I did.', 'I was you, quarter of a minute ago. It was nicer.', 'Is that what my hair looks like from behind?'], DROP = ['(The bed says "bump". Everybody holds their breath. "...no, Albert, that is the CAT\'s chair..." She sleeps on.)', '(One leg touches the road. A snore stops, in the middle. It thinks about it. It goes on.)', '(You were not at your corner. The other ones look at you. It is a very particular look, and you have often used it yourself.)'];

export const MINUTE = {
  rmin: {
    name: 'A Quarter of a Minute, Again', npc: 'hob', lv: 71, after: 't_rrope', map: 'tr_rmin', at: AT.tr_rmin, hour: 0.03, music: 'comedy', xp: 520000, cr: 36000, items: [['potion_x', 5]],
    text: 'This one is not a complaint. It is worse. Somebody has sent back a watch, and she has written "please" four times. It gives you the last quarter of a minute again. Only a quarter. But you are still in it, you see, from the last time. So then there are two of you. She needs four people, at the far end of Candle Street, at once, in the middle of the night, and they have to be very quiet. She has only got me. And I am in the attic.', goal: 'Be four people', hook: 'somebody needs four strong people, in the middle of the night. There is one of you. There is a watch.', done: 'Four of you! And did you get on? I have often wondered about that. I do not think that I would ask me back.',
    ends: [['dance', 'The Last Quarter of a Minute', 'She used it at once. It was platform two, in the rain, in another year. She came back with a wet shoulder, and she would not say whose hat that was.', [['ether_l', 5]]], ['four', 'Four Cups', 'You sat on the kerb, all four of you, and had cocoa. The third one told a joke, and nobody laughed, because you all knew it. Then you laughed anyway.', [['potion_x', 4]]]],
    *run(S) {
      const C = craft(S), { h, begin, say, choose, P, X, Y } = C, W = S.w, M = S.mem, V = (S.min = { olds: [], gates: [], n: 0 }), nina = C.who('fk_weaver', 'Nina Ott', -17.4, -2), bed = C.prop('ht_bed', -14, 0, { name: 'Oma Ott, Asleep', scale: 1.25, seen: 1 }); W.warpTo(h, ...P(-16, 1.6));
      yield* begin(-14, 0, nina, 'Sssh! ...Thank you for coming. That is my grandmother. She has not slept for eleven nights. Not one minute. She lies there and listens. And tonight they took the roof off for the new chimney, so I got her down here, bed and all, only while I fetched the neighbours, and...', nina, '...and she fell ASLEEP. In the road. Look at her! She is SMILING.', h, '"And at six o\'clock..."', nina, 'At six o\'clock comes the milk. Forty churns, on an iron cart. My aunt\'s house is at the other end, and it has got a door like a barn. It takes four, one at each corner. The neighbours are all in bed. So there is you, and there is this watch.', '', 'You wind it. It ticks for a quarter of a minute, and then it clears its throat.');
      // ---- the quarter of a minute: what you did in it is written down, and done again beside you
      const old = (path) => { const e = S.double(...path[0], { name: ['You, the First Time', 'You, the Second Time', 'You, the Third Time'][V.olds.length] || 'You, Earlier' }); V.olds.push({ e, path, i: -1 }); return e; }, empty = () => { for (const o of V.olds) o.e.leave(); V.olds = []; };
      const quarter = function* (sec, from, tick, m) {
        W.warpTo(h, ...P(...from)); for (const o of V.olds) { o.i = -1; W.halt(o.e); o.e.at(...o.path[0]); } S.sfx('bell2'); S.fx('ring', ...P(...from), { c: 'gold', r: 1.6 }); const rec = [[h.x, h.y]]; let t = 0, out = null, talk = 3; S.goal(m, { time: sec, n: V.olds.length, of: V.want, q: V.n++ ? 1 : 0 });
        const L = S.loop((dt) => {
          if (S.z.hold || out) return; t += dt; while (rec.length * STEP <= t) rec.push([h.x, h.y]);
          for (const o of V.olds) { const i = Math.min(o.path.length - 1, Math.floor(t / STEP) + 1); if (i === o.i) continue; o.i = i; const [x, y] = o.path[i], d = Math.hypot(x - o.e.x, y - o.e.y); if (d > 0.04) { o.e.speed = Math.max(0.4, Math.min(12, d / STEP)); W.walk(o.e, [[x, y]]); } }
          if (V.olds.length && t > talk) { talk = t + 5 + Math.random() * 4; pick(V.olds).e.say(pick(CHAT), 2.6); } out = tick(t, dt) || (t >= sec ? 'late' : null);
        });
        const q = S.till(() => out); q.auto = () => { V.auto = 1; }; const r = yield q; S.unloop(L); V.auto = 0; W.halt(h); return [r, rec];
      };
      // ---- two yards with gates
      for (let k = S.cp; k < YARDS.length; k++) {
        const D = YARDS[k], row = (x, f) => { for (let y = -6; y <= 6; y++) f(X + x, Y + y, Math.abs(y) <= OPEN); }; V.k = k; V.want = D.gates.length; const goal = P(...D.to); 
        const G = (V.gates = D.gates.map(([x, st]) => { const g = { x, st: P(...st), open: null, bars: [], stone: C.prop('v_plate0', ...st, {}) }; row(x, (a, b, mid) => { S.block(a, b, 1); if (!mid) g.bars.push(S.prop('gl_fence', a, b)); }); return g; }));
        const near = (e, [x, y], r = 0.9) => Math.hypot(e.x - x, e.y - y) < r, swing = (g, on) => { if (g.open === on) return; const first = g.open == null; g.open = on; for (const e of g.leaf || []) S.drop(e); g.leaf = []; for (let y = -OPEN; y <= OPEN; y++) { S.block(X + g.x, Y + y, on ? 0 : 1); if (!on) g.leaf.push(S.prop('gl_fence', X + g.x, Y + y, { glow: 'red' })); } S.redo(g.stone, { s: on ? 'v_plate1' : 'v_plate0' }); if (!first) S.sfx(on ? 'door' : 'clank'); }; for (const g of G) swing(g, false);
        let still = 0; const stones = G.map((g, i) => { S.ring(`g${i}`, ...g.st, 0.9, ['gold', 'cyan'][i], { m: 'stand here' }); return g; }); S.ring('to', ...goal, 1.4, 'green', { fill: 1, m: 'the catch' });
        for (;;) {
          still = 0; const [r, rec] = yield* quarter(12 + S.easy * 6, D.from, (t, dt) => {
            const taken = (g) => V.olds.some((o) => near(o.e, g.st)); for (const g of G) swing(g, taken(g) || near(h, g.st) || (g.open && Math.abs(h.x - X - g.x) < 1.1 && Math.abs(h.y - Y) < OPEN + 0.8)); if (V.auto && t > 1) { const i = G.findIndex((g) => !V.olds.some((o) => near({ x: o.path[o.path.length - 1][0], y: o.path[o.path.length - 1][1] }, g.st))); if (i < 0 ? G.every((g) => g.open) : G.slice(0, i).every((g) => g.open)) { const to = i < 0 ? goal : G[i].st; if (!near(h, to, 0.5)) W.warpTo(h, ...to); } }
            if (near(h, goal, 1.4)) return 'through'; const g = G.find((q) => near(h, q.st) && !V.olds.some((o) => near({ x: o.path[o.path.length - 1][0], y: o.path[o.path.length - 1][1] }, q.st))); still = g ? still + dt : 0; return still > 1.1 ? 'held' : null;
          }, V.olds.length ? (V.olds.length < G.length ? 'You are holding one gate. Go through, and stand on the next stone' : 'You are holding every gate. Go through, to the catch') : 'A gate is open while somebody stands on its stone. Stand on one');
          if (r === 'through') break; if (r === 'held') { S.sfx('good'); old(rec); yield S.sec(0.4); if (V.olds.length === 1 && k === 0) { S.cut(true); yield S.tell('The watch clears its throat. The quarter of a minute is there again, like a clean plate. And so are you. You are standing over there, and here, and both of you are looking at your own back.'); S.cut(false); } } else { S.sfx('tick'); h.note('A quarter of a minute went by, and nobody was any the wiser. The watch gives it to you again.', 'info'); yield S.sec(0.5); }
        }
        S.sfx('evolve'); S.fx('ring', ...goal, { c: 'gold', r: 2 }); for (const [i, g] of stones.entries()) { S.ring(`g${i}`); swing(g, true); S.drop(g.stone); } S.ring('to'); yield S.sec(0.6); empty(); S.save(k + 1); if (!k) { S.cut(true); yield* say(nina, 'That one stays open now. There is one more, and then there is only the road. ...Which of you was the real one? No, do not tell me.'); S.cut(false); }
      }
      if (S.cp >= 2 && V.k === undefined) for (const D of YARDS) for (const [x] of D.gates) for (let y = -6; y <= 6; y++) if (Math.abs(y) > OPEN) { S.block(X + x, Y + y, 1); S.prop('gl_fence', X + x, Y + y); }
      // ---- the bed: three times with nothing in your hands, and then all of you at once
      V.k = 2; V.want = 4; const T = M.taken || (M.taken = []); for (const p of T) old(p); if (!T.length) { S.cut(true); S.cam(...P(-14, 0)); yield* C.talk(nina, 'Now. Four corners. The watch will only give you a corner at a time, so you had better practise. Walk beside the bed as if it were there. Keep in step, and halfway, twice, put it down, and everybody moves on one corner. Otherwise somebody has to walk backwards the whole way.', nina, 'And when there are four of you, we LIFT.'); S.cut(false); }
      let slips = 0; for (let i = T.length; i < 4; i++) {
        const lift = i === 3; if (lift) { S.cut(true); yield* say(nina, 'There are three of you standing in the road, and they are all looking at the fourth corner. ...Ready? One. Two. And very, very softly...'); S.cut(false); S.music('tender'); }
        for (;;) {
          let off = 0, rt = -1, bt = -1, turn = 0; const a0 = cornerAt(i, 0); S.redo(bed, { x: P(-14, 0)[0], y: P(-14, 0)[1] }); const [r, rec] = yield* quarter(LAST, a0, (t, dt) => {
            const c = P(...cornerAt(i, t)), n = Math.floor(t / 0.15); if (V.auto) W.warpTo(h, ...c); if (n !== rt) { rt = n; S.ring('co', ...P(...cornerAt(i, Math.min(LAST, t + 0.25))), 1.3 + S.easy, off > 0.4 ? 'red' : 'gold', { fill: 1 }); }
            const now2 = Math.ceil(bedAt(t)[2]); if (now2 > turn) { turn = now2; S.sfx('swap'); S.radio(nina, '(In a whisper.) Change! One corner on!', 1.8); }
            if (lift && n !== bt) { bt = n; const [x, y] = bedAt(t); S.redo(bed, { x: X + x, y: Y + y }); } off = Math.hypot(h.x - c[0], h.y - c[1]) > 1.35 + S.easy ? off + dt : Math.max(0, off - dt * 0.6); if (off > 1.1 + S.easy) return 'drop'; return t >= LAST - 0.05 ? 'there' : null;
          }, lift ? 'All together. Keep hold of your corner' : 'Walk your corner of the bed to the other end of the street. Stay in the ring');
          S.ring('co'); if (r === 'there') { if (!lift) { T.push(rec); old(rec); S.sfx('good'); S.save(2); yield S.sec(0.5); } break; }
          slips++; S.sfx('thud'); S.shake(5); S.cut(true); yield S.tell(DROP[(slips - 1) % DROP.length]); S.cut(false);
        }
      }
      if (!slips) S.tally(h, 'rmClean', 1, true); S.goal(); S.sfx('evolve'); S.cut(true); nina.at(...P(15.4, -1.6)); S.cam(...P(13, 0)); yield S.sec(0.8);
      yield* C.talk('', 'You put it down. All four of you let go at the same time. Nobody has ever let go of anything so well.', bed, '(In her sleep, quite clearly.) "Thank you, boys. And the girl."', nina, 'She thinks that you are the band. She used to sing. ...You can keep the watch, if you like. I sent it back because of her. She sat with it every night, and wound it, and nothing happened. It only gives you the LAST quarter of a minute, you see. And the one that she wants is sixty years old.', '', 'The watch clears its throat. There is one quarter left on it. The other three are looking at you. They know what you are thinking, of course.');
      const a = yield* choose(nina, 'What is it?', [['Turn it back. All the way, with all four thumbs. Put it in her hand', 'You can... all four of you? At the same TIME?'], ['"Have you got any cocoa? For four?"', 'For FOUR? ...Yes. Yes, of course. Sit down. All of you. I will get the big pan.']]); S.ending = a ? 'four' : 'dance';
      if (!a) { S.sfx('tick'); for (const o of V.olds) o.e.walk(...P(12 + V.olds.indexOf(o), 2.2), 3); yield S.sec(1); S.sfx('bell2'); S.fx('ring', ...P(13, 0), { c: 'gold', r: 4 }); yield* C.talk('', 'Four thumbs. It goes back a minute. A year. It goes back past the war, and past the other one. It ticks in her hand, and she stops snoring.', bed, '"...Oh! It is raining. And you have come after all. You have got my umbrella, you donkey."', '', 'It lasts for a quarter of a minute. When it is over, she is asleep, and there is a hat on the blanket.'); for (const o of V.olds) { o.e.say('Well. That was us.', 2); } }
      else { V.olds.forEach((o, i) => { o.e.at(...P(10 + i * 1.3, 2.6)); o.e.d = 1; }); yield S.sec(0.8); const [p, q, r] = V.olds.map((o) => o.e); yield* C.talk(p, 'I had the worst corner.', q, 'You did not. I had the feet.', r, 'I had to walk BACKWARDS.', '', 'Nobody says anything for a while. It is good cocoa.', p, 'You do rather more than you think, you know. In a quarter of a minute. We were there. We saw it.'); }
      S.sfx('gust'); for (const o of V.olds) { S.fx('rise', o.e.x, o.e.y, { c: 'gold', n: 18 }); o.e.leave(); } yield S.sec(1.2);
    } },
};
