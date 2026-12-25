// The Sunday House. Behind the wash-house there is a door with two handles, one up here and one down there. An old woman and her father built what is behind it, and it takes two.
import { Duo } from '../vault/sunday.js';
import { HOUSE, BOOK, place } from '../vault/playroom.js';
import { PAR, roomOf } from '../vault/book.js';
import { playedPaper } from '../vault/envelope.js';
const OD = 'va_odile', GU = 'va_gull', od = { name: 'Odile, on the rope telephone', sprite: OD }, gu = { name: 'Gull, who holds the rope', sprite: GU };
function* talk(S, ...l) { for (let i = 0; i < l.length; i += 2) yield S.say(l[i], l[i + 1]); }
export const sunOf = (c) => { const s = c.x2.sun && typeof c.x2.sun === 'object' ? c.x2.sun : (c.x2.sun = {}); if (!s.b || typeof s.b !== 'object') s.b = {}; return s; };

// what is said in the tin between the rooms
const BETWEEN = {
  2: [od, 'Is the mouse hole still there? I painted the front door round it. He could only get his arm in. He used to lie on the floor with his arm in there, and shake hands with everybody who lived in it.', od, 'I was everybody who lived in it.'],
  3: [od, 'Jumping on it does not help. I weighed as much as a goose. He would stand there with one foot on the plate and look at the ceiling, as if it had nothing to do with him.'],
  5: [gu, 'He THREW you?', od, 'Eleven hundred times. My mother counted. She could not look, so she stood outside the door and counted.', od, 'I have never been frightened of heights. I suppose that is where it went.'],
  8: [od, 'It is always an O on the blocks. I asked why it was always an O. He said that he had only cut out the one letter, and that he did not see what he would want with the others.'],
  10: [od, 'Have you met the Inspector? The cat. He made it so that we should have somebody to hide from. It never caught me. Not once.', '', 'The tin is quiet for a moment.', od, '...He used to cough. When I was about to go the wrong way. I have only just thought of that.'],
  13: [od, 'That must be nearly all of them. We did them in order, every Sunday, and then we did them again from the beginning, faster. I had a watch. I shouted out the seconds. He could not work at all with me shouting.', gu, 'Was he any good at it?', od, 'He was hopeless. He let me win. ...One cannot win. It is the same side.'],
};
function* opening(S, D) {
  const two = !!D.mate; S.cut(true); yield S.fade(0, '', '', 700); S.card('The Sunday House', 'Behind the wash-house, through the door with two handles', 2.8); yield S.sec(2.4);
  yield* talk(S, '', 'One of the door handles is where door handles usually are. The other one is as high as your knee. They have to be turned at the same time.', od, 'He got the wood from a ship. I got to hold the nails. It took us a year of Sundays, and then we had something to do on Sundays.');
  if (two) yield* talk(S, gu, 'There are TWO of you! Oh, good. Then you do not need the toy. I did not want to touch the toy.', od, 'The house will see to it that one of you is small. Do not ask me how. I was always the small one, so I never noticed.');
  else yield* talk(S, gu, 'I have put something in your bag. It is a toy. You wind it up and it looks like YOU. I do not like it. I had to carry it with my eyes shut.', od, 'He made it for when I had the measles, so that he could practise. You are both of them in there. You just change over. One of you will be small. That is as it should be.');
  yield* talk(S, S.hero, '"There are chalk marks on the wall. Rows and rows of them."', od, 'Those are the Sundays. ...Do you hear that? There is a musical box in the wall. It is his tune. He whistled it when he thought that nobody was listening.'); S.cut(false);
}
function* last(S, D) { // she comes in herself
  const k = HOUSE.length - 1, two = !!D.mate; S.cut(true); S.fade(1, '', '', 10); yield S.sec(0.3); yield* talk(S, '', 'The last door has no number. Somebody has written on it in chalk, in big careful letters: NEXT SUNDAY.', S.hero, '"Odile? There is one more. It does not look as if anybody has ever been in there."');
  yield* talk(S, od, '...No. Nobody has.', od, 'I had had a cold. He built it while I was in bed. He stood in the doorway with sawdust in his eyebrows, and said that this one was REALLY good, and that he was not going to say anything, and then he said nearly all of it. Next Sunday, he said.', od, 'And then we never did have a next Sunday.', '', 'The tin gets no further. But there are steps on the other side of the wall, and a small click. It is the low handle.');
  if (!two) { D.cast = S.npc(OD, 'Odile', ...S.spot(S.T.at)); }
  const R = D.enter(k, { role: 'big' }); S.fade(0, '', '', 700); if (two) { const a = S.npc(OD, 'Odile', ...D.at(R.w + 1), { d: 1 }); a.ghost = true; D.guest = a; yield* talk(S, a, 'Do not mind me. I shall stand here in the doorway, and shout out the seconds.'); } else yield* talk(S, D.cast, 'Well. Here I am. I am the small one.', D.cast, 'I have always been the small one. I am eighty-one, and I know where to stand. Shall we?');
  S.cut(false); S.goal('Play the last room', { x: D.at(R.mats[0])[0], y: D.at(R.mats[0])[1] }); S.card(HOUSE[k].n, HOUSE[k].by, 2.4); const q = S.till(() => (D.won ? true : null)); q.auto = () => D.auto(); yield q; const o = D.guest || D.cast;
  S.cut(true); S.music('tender'); yield S.sec(1.2); yield* talk(S, '', 'The bell over the door rings. It is a very small bell. It has been waiting to do that for seventy-one years.', o, 'It WAS good.', o, 'He said that it was good, and it was. The one with the cat, and then the block... Did you see? He knew that I would try that first. He knew exactly what I would do.', '', `On the wall by the way out there is a row of chalk marks, and after the last of them an empty square, drawn with a ruler. A piece of chalk hangs next to it on a string.`);
  const c = yield S.ask(S.hero, 'The chalk is hardly used.', ['Put a mark in the square, and write: "O. and a friend"', 'Give her the chalk. "What would the next one look like?"']);
  if (c < 1) { S.sfx('chalk'); yield* talk(S, '', 'You write it small, to leave room. She looks at it for a long time with her head on one side.', o, 'That leaves a lot of wall.', gu, 'There are CHILDREN out here. They want to know if it is open. I said that I would ask. There are nine of them. One of them has brought a goose.', o, '...Tell them to bring one big one each.'); D.end(); return 'open'; }
  S.sfx('chalk'); yield* talk(S, '', 'She takes it. She does not know what to do with it at first. Then she draws a wall, and a little door in the wall, and a cat.', o, 'And here there would be a hole. And one would think that one had to go round, but one would NOT have to go round, because...', '', 'She has got chalk in her eyebrows. She talks for three quarters of an hour, and says that she is not going to say anything.', gu, 'I am the big one! I have decided! Next Sunday I am the big one!'); D.end(); return 'next';
}
const at = (k) => { const [x, y] = place(k), m = k >= 100 ? BOOK[k - 100] : HOUSE[k].map, r = m.findIndex((q) => q.includes('L')); return [x + m[r].indexOf('L') + 0.5, y + r + 0.5]; };
export const SUNDAY = {
  sunday: {
    npc: 'odile', name: 'The Sunday House', lv: 15, after: 't_present1', map: 'sunday', at: at(0), coop: true, folk: 2, dim: true, amb: [0.86, 0.78, 0.66], air: 'motes', music: 'sunday', xp: 14000, cr: 3200, items: [['tonic', 3], ['seal', 4]],
    text: 'This one is not a hole. It is a house, and it is behind the wash-house, and I have always known where it was. He and I built it together. I have not been in there since I was ten. One cannot, you see. It takes a big one and a small one. Bring a friend, if you have got one. If not, Gull has got something in a box.', goal: 'Go through the door with two handles', done: 'I had forgotten that one can be on the same side.',
    src: Object.assign(() => 0, { toString: () => [opening, last, talk].map(String).join('\n') + JSON.stringify(Object.values(BETWEEN)) }),
    *run(S) {
      const D = new Duo(S), sun = sunOf(S.hero.c), N = HOUSE.length - 1; let k = Math.max(0, Math.min(N, sun.at | 0)); S.fade(1, '', '', 10); if (!k) { D.enter(0); yield* opening(S, D); }
      for (; k < N; k++) { S.cut(false); yield* D.play(k); sun.at = k + 1; S.save(k + 1, ...at(0)); if (BETWEEN[k]) { S.cut(true); yield* talk(S, ...BETWEEN[k]); S.cut(false); } }
      const e = yield* last(S, D); sun.at = 0; return void (S.ending = e);
    },
    ends: [['open', 'O. and a Friend', 'It is open on Sundays now, and on most other days. There is a queue. On the wall there are forty-one marks, and then a great many more. Odile stands by the door and shouts out the seconds.', [['timber', 2]]], ['next', 'Next Sunday', 'She draws a new room every week, and Gull builds it, and it is never quite straight. They have both got chalk in their eyebrows.', [['timber', 2]]]],
  },
  // the drawer: one room at a time. `opt` is which one, or 0 for the one that is today's
  sundays: {
    npc: 'odile', job: true, strict: true, from: 'sunday', name: 'The Drawer', lv: 15, map: 'sundays', at: at(100), coop: true, folk: 2, dim: true, amb: [0.72, 0.74, 0.8], air: 'motes', music: 'sunday', xp: 0, cr: 0, items: [], text: 'There is a drawer full of rooms that he drew and never built. Gull builds one every night now. She cannot sleep otherwise.', goal: 'Get them both onto the mats', done: 'He would have wanted to see how you did it.',
    *run(S) {
      const D = new Duo(S), sun = sunOf(S.hero.c), day = Math.floor(Date.now() / 864e5), today = S.opt < 1; let i = today ? roomOf(day) : Math.min(BOOK.length, S.opt | 0) - 1; if (!today && sun.b[i] == null && i >= Object.keys(sun.b).length + 4) i = Object.keys(sun.b).length; D.voice = 'Odile'; S.fade(1, '', '', 10); const two = !!D.mate, r = yield* D.play(100 + i), first = sun.b[i] == null, was = sun.b[i];
      for (const p of S.z.players) { const s = sunOf(p.c); if (two) s.b[i] = s.b[i] || 0; else s.b[i] = s.b[i] ? Math.min(s.b[i], r.turns) : r.turns; if (today && s.d !== day) { s.d = day; S.wage(1.2, p); } else if (first) p.gain(p.c.level * p.c.level * 9 * S.w.xpRate, p.c.level * p.c.level * 6 * S.w.xpRate); S.tally(p, 'envelopes', Object.keys(s.b).length, true); p.dirty = true; }
      D.end(); S.epi = [two ? 'Together' : r.turns <= PAR[i] ? 'It Cannot Be Done Faster' : 'Done', two ? `Room ${i + 1}. There were two of you, and nobody counted.` : `Room ${i + 1}, in ${r.turns} turns. ${r.turns <= PAR[i] ? 'That is the fewest that there are.' : `It can be done in ${PAR[i]}.`}${was && r.turns < was ? ' Better than last time.' : ''}`]; S.ending = 'done';
    },
    ends: [['done', 'Done', 'He would have wanted to see how you did it.']],
  },
  envelope: { // a room that somebody has drawn: one's own, or one that came in a letter. Nobody is paid for these
    npc: 'odile', job: true, strict: true, from: 'sunday', draw: true, name: 'The Back of an Envelope', lv: 15, map: 'envelope', at: [15.5, 14.5], coop: true, folk: 2, dim: true, amb: [0.8, 0.76, 0.72], air: 'motes', music: 'sunday', xp: 0, cr: 0, items: [], text: 'There are plenty of envelopes left. He never threw one away.', goal: 'Get them both onto the mats', done: 'He would have asked you to sit down, and show him how.',
    *run(S) {
      const D = new Duo(S), room = S.draw; D.voice = 'Odile'; S.fade(1, '', '', 10); const two = !!D.mate, r = yield* D.play(1000), T = `${r.turns} ${r.turns === 1 ? 'turn' : 'turns'}`, first = playedPaper(S.hero, room, two ? null : r.turns, (k) => S.tally(S.hero, k)); D.end();
      S.epi = [room.n, two ? `Drawn by ${room.by}. There were two of you, and nobody counted.` : first === 'proof' ? `You have done it yourself, in ${T}. Now you may send it to somebody.` : `Drawn by ${room.by}. You did it in ${T}.${room.t == null || room.by === S.hero.c.name ? '' : r.turns < room.t ? ` It took them ${room.t}. You had better write and tell them.` : r.turns === room.t ? ' So did they.' : ` It took them ${room.t}.`}`]; S.ending = 'done';
    },
    ends: [['done', 'Done', 'He would have asked you to sit down, and show him how.']],
  },
};
