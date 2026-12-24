// The Night Round. Once a year, somebody walks round Haven with parcels, and nobody is supposed to see who. This year he has got a bad foot, and the snow has eaten the labels.
import { D, R, pick, mix } from '../craft/kit.js';
const AMB = 'xm_ambrose';
// who sleeps where, what one sees through the window, and what the right parcel does when it is shaken
const FOLK = [
  { n: 'Captain Rook', s: 'captain', d: [37.5, 20.6], see: 'Captain Rook sleeps sitting up, in his boots, with his face to the door. There is a blanket, but it lies folded on the table. There is a hole in it, and he does not want to make it bigger.', tag: 'an old blanket with a hole',
    k: 'Soft, and heavier than it looks. When you press it, it presses back. It smells of wool.', kt: 'something soft that smells of wool', got: ['captain', 'It is a blanket. It has got my name in the corner. ...Somebody has been looking through my window. Good. I should hope so.'] },
  { n: 'Smith Borun', s: 'smith', d: [46.5, 30], see: 'Borun snores like a pair of bellows. His hands are lying on top of the cover, because they hurt when they are underneath. Every finger has split from the cold.', tag: 'hands split by the cold',
    k: 'A small, round tin. Something slides about in there, slowly, like butter. It smells of sheep and lavender.', kt: 'something that slides like butter', got: ['smith', 'Grease. For HANDS. Forty years, and it never struck me that one could grease anything but the hinges.'] },
  { n: 'Scholar Ozren', s: 'scholar', d: [18.5, 28.6], see: 'Ozren has fallen asleep on an open book. The candle has burnt down to the table. Beside it lie nine dead matches. It looks as though he had struck each of them to see how many were left.', tag: 'a candle, burnt out',
    k: 'Long, and tied up in a bundle. It knocks like wood, but softer. It smells the way that a church does.', kt: 'a bundle that smells of church', got: ['scholar', 'Candles! Twelve! I can finish the chapter! I can finish the BOOK! ...It is a rather bad book, but still.'] },
  { n: 'Warmaster Sigrun', s: 'warmaster', d: [15.5, 43.4], see: 'Sigrun lies as straight as a spear. On her window sill there are eleven tin soldiers in a row. At the end of the row there is a clean patch in the dust, as big as a thumb.', tag: 'eleven soldiers, one gap',
    k: 'Tiny, and as heavy as a bullet. It rattles once. Then it seems to stand to attention.', kt: 'something tiny that stands to attention', got: ['warmaster', 'The twelfth man. I dropped him from the ferry when I was six. I have not told that to anybody. ...At ease, soldier.'] },
  { n: 'Tilda Voss', s: 'armorer', d: [46.5, 43.2], see: 'Tilda has gone to sleep at the kitchen table. In front of her lies the back of an old bill. "Dear sister", it says, seven times over, and every time it has been crossed out.', tag: '"Dear sister", crossed out',
    k: 'Flat, with corners. Something thin rolls to and fro inside. There is a stamp in there, you can feel it with your thumb. Just the one.', kt: 'something flat, with one stamp in it', got: ['armorer', 'Paper, a pen, and one stamp. Only the one. So there is no point in writing it badly to begin with. ...I had better just write it, then.'] },
  { n: 'Pip Quillon', s: 'alchemist', d: [26.6, 47.2], see: 'The bed is empty. Pip Quillon is lying underneath it, with a frying pan. He has put a chair against the cupboard. The cupboard is on the other side of the room.', tag: 'afraid of the cupboard',
    k: 'It makes no sound at all. But it is a little warm, and there is light coming out at one of the corners.', kt: 'something warm, with light at one corner', got: ['alchemist', 'A night-light! Not that I need one. I am a grown man. It is for the cupboard. The CUPBOARD is afraid.'] },
];
const SMALL = ['a button that is not from anything', 'three nuts, polished', 'a drawing of you with too many arms', 'one sock ("The other one comes next year.")', 'a very good stone', 'a key ("I do not know what it fits. Nor does anybody else.")', 'a ginger biscuit with one bite gone', 'a list of everything that you broke, with "never mind" at the bottom', 'a whistle that only geese can hear', 'half a map ("I have got the other half. So you will have to come by.")'];
const LOW = [['Olle', 0], ['Frida', 1], ['Bo', 2]];

export const ROUND = {
  nightround: {
    name: 'The Night Round', npc: 'ambrose', lv: 2, season: 'winter', map: 'haven', at: [36.5, 38], hour: 0.97, wx: 'snow', music: 'dream', alone: true, xp: 260, cr: 600, items: [['cos_carrier', 1]],
    text: 'Shh. Come closer. I am not here. I am the Night Carrier, and nobody sees the Night Carrier. That is the whole point of him. I work one night a year, I have done it for forty-one years, and this afternoon I fell off a stool. Look at that foot! It is as big as a loaf. The sleigh is full. The labels have got wet. And it has to be done before the sun comes up, by somebody that nobody would think of. They only know that you came with a ferry. You are PERFECT.', goal: 'Go round Haven at night with the parcels', hook: 'an old man beside the sleigh is pretending not to be there.', done: 'Shh. I am not here. But if I were, I should say: that was the best round in forty-one years. And I have counted mine as well.',
    ends: [['open', 'From Everybody', 'The last parcel was for you. Everyone had put something in it. You have got nowhere to keep it all, and you would not give away a single button.', [['clover', 3]]], ['give', 'Nobody Sees the Carrier', 'You wrote a new name on the last parcel. For forty-one years nobody had thought of asking who carries one to the carrier.', [['aetherore', 3]]], ['next', 'To Whoever Comes Next', 'You put it back in the bottom of the sleigh. Some year there will be somebody on the ferry who does not know a soul. It is their turn then.', [['seal', 3]]]],
    *run(S) {
      const h = S.hero, W = S.w, amb = S.npc(AMB, 'Ambrose Holloway', 38.6, 37.6, { d: 1 }), sit = 'Ambrose, on the sleigh'; let seen = 0;
      function* talk(...l) { for (let i = 0; i < l.length; i += 2) yield S.say(l[i], l[i + 1]); }
      if (!S.z.m.props.some((p) => p.k === 'yl_sleigh')) S.prop('yl_sleigh', 38.5, 35.5, { solid: true });
      const doors = FOLK.map((f) => { const [x, y] = S.spot(f.d), e = S.prop('gl_lamp', x, y, { use: '', name: f.n }); e.f = f; return e; });

      // ---- the parcels: shake them, look in through the windows, and put two and two together
      if (S.cp < 1) {
        if (!S.fails) {
          S.cut(true); S.cam(38, 36, 10); yield S.fade(0, '', '', 1000); S.card('The Night Round', 'Haven, when everybody is asleep'); yield S.sec(2.6); amb.face(h); W.face(h, amb);
          yield* talk(amb, 'Good. You are quiet. You walk like somebody who does not know where the furniture is. That is how one ought to walk.', amb, 'Six parcels. The labels have run. All that is left is "To", and on one of them a comma. So we shall have to do it the old way.', h, '"What is the old way?"', amb, 'You SHAKE it. And then you look in through the windows, and see who has got a hole in their life of just that shape. It is not difficult. Most people have only got the one.', amb, 'And mind the little ones. They cannot sleep. They never can, tonight. If they see you with a parcel in your arms, it goes straight back on the sleigh, and then I have to think of a lie.');
        } else S.fade(0);
        S.cut(false); S.music('yule');
        const at = [[35.6, 35.4], [35.2, 36.8], [40.8, 36.6], [40.6, 34.8], [36.8, 34.4], [39.9, 38.2]], order = mix([0, 1, 2, 3, 4, 5]), box = order.map((n, i) => { const [x, y] = S.spot(at[i]), e = S.prop(i % 2 ? 'yl_gift2' : 'yl_gift', x, y, { use: 'Shake it' }); e.n = n; e.home = [x, y]; return e; });
        let hold = null, left = 6, tries = 0; const aim = () => S.goal(hold ? `Who is it for? You have got ${FOLK[hold.n].kt}` : 'Shake a parcel, and look in through the windows', { n: 6 - left, of: 6, q: 1, ...(hold ? {} : { on: box.find((b) => !b.gone) }) });
        const back = () => { if (!hold) return; hold.gone = false; const e = S.prop(hold.s, ...hold.home, { use: 'Take it', label: FOLK[hold.n].kt }); e.n = hold.n; e.home = hold.home; e.known = true; box[box.indexOf(hold)] = e; hold = null; S.carry(''); aim(); };
        for (const [i, r] of [[[41, 31], [41, 41], [33, 43]], [[23, 32], [20, 40], [29, 44]], [[30, 23], [41, 24], [33, 27]]].entries()) { const pts = r.map((p) => S.spot(p)), g = S.beast('snowling', ...pts[0], { name: LOW[i][0] }); g.kid = true; S.guard(g, pts, { r: 4.4, half: 0.5, pause: 2.2, speed: 1.5, stare: 0.75, seen: () => {
          if (!hold) { g.say(pick(['I cannot sleep.', 'Are you awake too?', 'Have you seen him? The Carrier?']), 2.2); g.emote(2); return; } seen++; g.say(pick(['A PARCEL! I SAW a parcel!', 'It is HIM! No, it is not. Is it?', 'What have you got THERE?']), 2.4); S.sfx('alarm'); S.fx('poof', h.x, h.y); back(); W.warpTo(h, ...S.spot([37, 37.6])); amb.say(pick(['A cat. You saw a cat. With a bow on.', 'That was laundry, little friend.', 'He is a tax collector. Go to bed.']), 3); S.note('They saw you. The parcel is back beside the sleigh.', 'warn'); } }); }
        for (const e of doors) S.redo(e, { use: 'Look in' });
        while (left) {
          aim(); const q = S.use(['*']); /* the list changes while one waits: somebody may see you */ q.done = () => { const e = S.used; S.used = null; return e && ((e.n != null && !e.gone) || (e.f && !e.fed)) ? e : null; };
          q.auto = () => { S.used = hold ? doors.find((e) => e.f === FOLK[hold.n]) : box.find((b) => !b.gone); }; const e = yield q; if (!e) continue;
          if (e.n != null) { // a parcel
            if (hold) { S.note('One at a time. Two parcels make a noise.'); continue; }
            if (!e.known) { S.sfx('tick'); S.shake(2); S.cut(true); yield S.tell(FOLK[e.n].k); S.cut(false); e.known = true; }
            hold = e; e.gone = true; S.drop(e); S.carry('yl_gift'); S.sfx('pick'); continue;
          }
          if (!e.looked) { S.cut(true); S.cam(e.x, e.y - 1.4, 600); S.sfx('wind'); yield S.tell(e.f.see); S.cut(false); e.looked = true; S.redo(e, { label: `${e.f.n}: ${e.f.tag}` }); if (!hold) continue; }
          if (!hold) { S.cut(true); yield S.tell(e.f.see); S.cut(false); continue; }
          S.cut(true); const a = S.ask('', `${e.f.n}: ${e.f.tag}. You are holding ${FOLK[hold.n].kt}.`, ['Leave it on the step', 'No, this is for somebody else']); a.auto = (r) => S.pull(r < 0.8 ? 0 : 1); const c = yield a; S.cut(false); if (c) continue;
          if (FOLK[hold.n] !== e.f) { tries++; S.sfx('miss'); S.cut(true); yield S.tell(pick(['You put it down. You look at it, and at the window. No. You pick it up again.', 'It is a nice parcel. It is a nice person. They have got nothing to do with one another.', 'You are already on your way back when you turn round. That was wrong. You can feel it in your stomach.'])); S.cut(false); continue; }
          e.fed = true; hold = null; left--; S.carry(''); S.prop('yl_gift', e.x + 0.7, e.y + 0.2); S.redo(e, { use: '', lit: true, glow: 'gold', label: `${e.f.n}` }); S.sfx('good'); S.fx('rise', e.x, e.y, { c: 'gold', n: 30 }); if (left === 3) S.radio(sit, 'Three! In my first year I was still standing at the first window at this hour. I was reading over his shoulder.', 5); if (left === 1) S.radio(sit, 'One more. Can you see how blue it is getting, behind the tower?', 4);
        }
        S.goal(); S.mem.tries = tries; S.mem.seen = seen; S.save(1, 36.5, 38);
      } else { S.fade(0); for (const e of doors) { S.redo(e, { lit: true, glow: 'gold' }); S.prop('yl_gift', e.x + 0.7, e.y + 0.2); } }

      // ---- three who could not sleep
      if (S.cp < 2) {
        for (const e of [...S.actors]) if (e.kid) e.leave(); const K = LOW.map(([n], i) => S.beast('snowling', ...S.spot([[31.5, 33.5], [33, 31.8], [34.6, 30.6]][i]), { name: n }));
        S.cut(true); W.warpTo(h, ...S.spot([35, 35.6])); S.cam(33.4, 33); K.forEach((e) => e.face(h)); S.music('yule');
        if (S.fails < 1) yield* talk(K[1], 'We KNEW it! We have counted! There was no parcel at the smith\'s, and then you went by, and then there was a parcel at the smith\'s!', K[0], 'You are the Night Carrier!', h, '"I came with the ferry."', K[2], 'That is just what the Night Carrier would SAY.', amb, 'Oh dear. If they tell the grown-ups, there will be a committee.', K[1], 'We shall not tell. If you beat us. In a snowball fight. FIRST TO TEN.');
        S.cut(false); for (const e of K) e.leave(); const holes = [[30, 31], [33, 29.4], [36.2, 30], [29.4, 34.4], [31.6, 37.4], [37.4, 32]].map((p) => S.spot(p)); for (const [x, y] of holes) S.prop('yl_drift', x + 0.5, y + 0.5);
        let mine = 0, yours = 0, nx = 0; const up = new Set(), bar = () => S.goal(`Click them when they look up. Keep moving. They have got ${yours}`, { n: mine, of: 10, q: mine || yours ? 1 : 0 }), down = (e) => { up.delete(e); S.fx('poof', e.x, e.y); e.leave(); };
        const L = S.loop((dt, now) => { if (S.z.hold || mine >= 10) return; for (const e of up) { if (now > e.th && !e.thrown) { e.thrown = true; e.play('atk', 0.4); const v = h.path && h.path[0], a = v ? Math.atan2(v[1] - h.y, v[0] - h.x) : 0, k = v ? R(0.6, 1.8) : 0, x = h.x + Math.cos(a) * k, y = h.y + Math.sin(a) * k; S.beam(`sb${e.id}`, [e.x, e.y], [x, y], 'white'); S.later(0.25, () => S.beam(`sb${e.id}`)); S.sfx('whoosh'); S.boom(x, y, 1, { warn: 0.9 + S.easy, pct: 0.02, el: 'frost', what: 'a snowball' }); S.later(0.92 + S.easy, () => { if (mine < 10 && Math.hypot(h.x - x, h.y - y) < 1.05) { yours++; S.speak(pick(['Down the NECK.', 'Ow! Cold!', 'That one had a stone in it.']), 1.4); bar(); if (yours >= 10) S.fail('Ten to them. They are carrying each other round the square. "Again! AGAIN!"'); } }); } if (now > e.end) down(e); }
          if (now > nx && up.size < 2 + (mine > 5 ? 1 : 0)) { nx = now + R(0.5, 1.2); const free = holes.filter(([x, y]) => ![...up].some((e) => Math.hypot(e.x - x, e.y - y) < 1)), p = pick(free), e = S.beast('snowling', ...p, { name: pick(LOW)[0] }); e.look({ use: 'Throw a snowball', far: true }); e.face(h); e.th = now + 0.9 + S.easy; e.end = now + 2.9 + S.easy * 2; up.add(e); S.sfx('blip'); } });
        bar(); while (mine < 10) { const q = S.use(['*']); q.done = () => { const e = S.used; S.used = null; return e && up.has(e) ? e : null; }; q.auto = () => { S.used = [...up][0] || null; }; const e = yield q; if (!e) continue; mine++; W.face(h, e); S.near(h, { t: 'sc', a: 'anim', i: h.id, n: 'atk', s: 0.35 }); S.beam('me', [h.x, h.y], [e.x, e.y], 'white'); S.later(0.2, () => S.beam('me')); S.sfx('hit'); S.fx('burst', e.x, e.y, { c: 'frost', n: 34, z: 18 }); if (Math.random() < 0.4) e.say(pick(['Pfffh!', 'In my EAR!', 'Good one!']), 1); down(e); bar(); }
        S.unloop(L); for (const e of [...up]) down(e); S.goal(); S.cut(true); const M = LOW.map(([n], i) => S.beast('snowling', ...S.spot([h.x - 2.2 + i * 1.1, h.y - 2.2 - i * 0.3]), { name: n })); M.forEach((e) => e.face(h)); S.cam(h); yield S.sec(0.6);
        yield* talk(M[0], 'All right. We have seen nothing.', M[2], 'It was a cat. With a bow on.', M[1], 'But one thing. There is one more left. On the sleigh. Right at the bottom. We have looked.', '', 'Then they run off home, all three of them, and they are asleep before they have got their boots off.'); M.forEach((e, i) => e.walk(24 + i, 24, 4)); yield S.sec(1.2); M.forEach((e) => e.leave()); S.save(2, 36.5, 38);
      }

      // ---- the seventh parcel
      S.cut(true); S.music('tender'); W.warpTo(h, ...S.spot([37, 37.6])); amb.at(38.6, 37.6); amb.face(h); W.face(h, amb); S.cam(38, 37); yield S.sec(0.8); const last = S.prop('vi_parcel', ...S.spot([37.5, 38.7]), { glow: 'gold' });
      yield* talk(amb, S.mem.seen ? `Done! And seen by the little ones ${S.mem.seen > 1 ? `${S.mem.seen} times` : 'only once'}. In my third year I was seen by a brass band.` : 'Done! And nobody saw you. NOBODY. In my third year I was seen by a brass band.', h, '"There is one more."', amb, 'Is there? Well. So there is.', '', 'It is the only one that has kept its label. The ink is quite fresh. It has got your name on it.');
      const who = S.acquainted().filter((a, i, A) => A.findIndex((b) => b.name === a.name) === i), first = (n) => n.split(',')[0];
      yield* talk(amb, 'There is always one parcel for somebody who came during the year, and who thinks that nobody has noticed. I go round with a hat, in the autumn. People put something in.', amb, who.length > 2 ? `This year I had to go home and fetch a bigger hat. ${who.length} of them have got a story about you. I had to listen to every single one.` : 'They do not know you yet. But they put something in all the same. That is how one begins.');
      const c = yield S.ask(amb, 'So. It is yours. You may do what you like with it.', ['Open it', '(Cross out your name, and write "Ambrose" on it)', '(Put it back, for somebody who comes next year)']); S.sfx('paper');
      const sky = () => { S.sky({ hour: 0.29, amb: [1.08, 0.98, 0.96] }); S.sfx('bell'); };
      if (c < 1) {
        S.redo(last, { s: 'vt_gift1' }); S.fx('rise', last.x, last.y, { c: 'gold', n: 60 }); S.sfx('evolve'); const things = mix(SMALL);
        if (who.length > 2) { const L = mix(who).slice(0, 5); yield* talk('', `There is no end to it. ${L.slice(0, 3).map((a, i) => `From ${first(a.name)}: ${things[i]}.`).join(' ')}`, ...(L.length > 3 ? ['', L.slice(3).map((a, i) => `From ${first(a.name)}: ${things[i + 3]}.`).join(' ')] : []), '', 'And right at the bottom there is a card, with a great many different kinds of handwriting on it. It only says: "There you are."'); } else yield* talk('', `There is ${things[0]}. There is ${things[1]}. And there is a piece of paper with all their names on it, and what they look like, and when they have soup.`, '', '"To whoever came with the ferry," it says at the top. "We do not know you yet. The one with the moustache is kinder than he looks. Come by."');
        yield* talk(amb, 'I shall look the other way for a bit. I have got something in my eye. It is snow.'); S.ending = 'open';
      } else if (c === 1) {
        amb.emote(0); yield* talk(amb, 'What are you doing? You cannot just... That is not how it... That is my NAME.', '', 'He holds it as if it might go off. He shakes it. He has shaken nine thousand parcels in his life, and he does not know what to do with his face.', amb, 'Forty-one years. I have looked in through every window in this town. It never struck me that anybody might be looking out.'); S.fx('rise', amb.x, amb.y, { c: 'gold', n: 50 }); S.ending = 'give';
      } else {
        yield* talk('', 'You turn the label over, and write on the back: "To whoever comes next." Then you put something in yourself. It is not much. It is what you had on you when you came.', amb, '...Do you know, somebody did just that last year as well. It was there already, at the bottom, when I came to load.', amb, 'So there are two in there now. I shall need a bigger sleigh.'); S.redo(last, { glow: '' }); S.fx('suck', last.x, last.y, { c: 'gold', n: 40 }); S.ending = 'next';
      }

      // ---- morning
      sky(); yield S.fade(1, '', '', 700); S.music('yule'); for (const e of doors) S.redo(e, { label: '' }); const ring = [[34.4, 36.4], [34.6, 38.4], [35.6, 39.4], [37.4, 40.6], [39.4, 40.2], [41, 38.8]], P = FOLK.map((f, i) => S.npc(f.got[0], f.n, ...S.spot(ring[i]))); P.forEach((e) => e.face(amb)); S.cam(38, 38); yield S.fade(0, '', '', 900); S.sfx('bell2'); yield S.sec(0.6);
      for (const i of mix([0, 1, 2, 3, 4, 5]).slice(0, 4)) { S.cam(P[i]); P[i].emote(pick([1, 2])); yield S.say(P[i], FOLK[i].got[1]); } S.cam(38, 38);
      yield* talk(P[0], 'So. Who was it? Did anybody see anything?', amb, 'A cat.', P[5], 'A CAT?', amb, 'With a bow on.', '', 'They all look at you. You look at the snow. It is very interesting snow. Then Sigrun starts to laugh, which nobody in Haven has ever heard before, and after that it is simply morning.');
      for (const e of P) { e.emote(2); S.fx('rise', e.x, e.y, { c: 'light', n: 18 }); } S.sfx('evolve'); yield S.sec(1.6); void D; return S.ending;
    },
  },
};
