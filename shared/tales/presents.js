// Presents Under the Ground. An old surveyor has looked into holes all her life for something that she heard when she was seven: hammering, at night, under the stairs.
import { VAULTS, org } from '../vault/rooms.js';
import { Dig } from '../vault/dig.js';
const OD = 'va_odile', GU = 'va_gull';
const od = { name: 'Odile, on the rope telephone', sprite: OD }, gu = { name: 'Gull, who holds the rope', sprite: GU };
const letter = (S, ...L) => (function* () { for (const l of L) yield S.say({ name: 'The letter', sprite: undefined }, l); }());
function* talk(S, ...l) { for (let i = 0; i < l.length; i += 2) yield S.say(l[i], l[i + 1]); }
function* begin(S, D, sub, ...l) { S.cut(true); yield S.fade(0, '', '', 700); S.card(S.T.name, sub, 2.8); yield S.sec(2.4); yield* talk(S, ...l); D.hud(); }
const box = (S, D, R) => { const q = R.E.find((e) => e.c === 'F'); if (q) { D.skin(q, 'vt_last1', { use: '' }); S.fx('rise', q.e.x, q.e.y, { c: 'gold', n: 60, r: 1 }); S.sfx('evolve'); S.cam(q.e.x, q.e.y + 0.5); } return q ? q.e : S.hero; };
const guest = (S, D, R, who, x, y, d = 1) => { const [a, b] = D.at(R, x, y), e = S.npc(who === 'o' ? OD : GU, who === 'o' ? 'Odile Underhay' : 'Gull', a, b, { d }); S.fx('poof', a, b); return e; };

Object.assign(VAULTS.dark, {
  goal: 'Find out what is under the stairs',
  *open(S, D) {
    yield* begin(S, D, 'Eleven steps down, under the baker\'s',
      '', 'Behind the flour there was a door that is only as high as your elbow. Behind the door there were eleven steps. The rope goes tight, and then it goes slack, and then you are standing on a rug.',
      gu, 'Hello? HELLO? This is Gull. I hold the rope. Can you hear me through the tin? I am not coming down. I just want to say that at once.',
      od, 'What do you see? Is it a cellar? It is a cellar, is it not. It always is. Forty-one cellars, two wells, and a badger.',
      S.hero, '"It is a room. It has got wallpaper. Everything is very big."',
      od, '...Big how?', S.hero, '"Big as if I were seven."');
    S.radio('Gull', 'If you get stuck, ask me for a hint. I have got an uncle who is good at riddles.', 5);
  },
  *last(S, D, R) {
    const b = box(S, D, R); S.music('tender'); yield S.sec(1.2);
    yield* talk(S, '', 'It is a box, and in the box there is a candle, and round the candle there is a paper drum with holes cut in it. You light it. It starts to go round.', '', 'All over the walls there are stars, then. And under the stars two people are walking hand in hand, a big one and a small one. When they come to the corner they begin again.');
    yield* letter(S, 'Dear O. You asked me why I was hammering at night. I said that I was not hammering. That was the only lie that I have ever told you.', 'You asked what was under the stairs, as well. I said: nothing. So I had to put something there, or that would have been a lie too.', 'Now you have been in the dark, and you have seen what it is made of. It is made of coats. Happy birthday. Come and wake me, and we will go down and look at it together. Dad');
    yield* talk(S, od, 'What is it? You have gone quiet. Is it a badger?', gu, 'She is sitting on the bottom of the stairs up here. She has gone a funny colour. What did you FIND?');
    const c = yield S.ask(S.hero, 'Odile is eighty-one years old. She was seven when this was put here.', ['Read the letter to her, through the tin', '"You had better come down and see for yourself."']);
    if (c < 1) { S.sfx('paper'); yield* talk(S, '', 'You read it. It takes a while, because you have to stop twice. There is nothing at all in the tin when you have finished. Then somebody blows their nose.', od, 'He was hammering. I KNEW that he was hammering. Everybody said that I had dreamt it.', od, 'I waited for him to say something. He waited for me to ask. That is what we were like, the two of us. ...Bring the lamp up, would you? I do not sleep very well.'); return 'up'; }
    yield* talk(S, od, 'Down? Me? I do not go DOWN. I am the surveyor. I point.', gu, 'She is afraid of the dark. She has been a surveyor of holes for sixty years and she has never been in one. She sends people.', od, 'GULL!', '', 'Then nothing happens for a very long time. Then there is a foot on the top step. It takes her a quarter of an hour. She counts the steps out loud, and there are eleven.');
    const o = guest(S, D, R, 'o', 4, 5, 5); o.face(b); S.cam(b.x, b.y + 1); yield S.sec(1.2); yield* talk(S, o, '...It has got my wallpaper. From my room.', '', 'She puts out her hand, and the small one of the two shadows walks over it. She turns it over, to let it walk on the other side as well.', o, 'It is not so very dark at all, is it. When one is in it.'); return 'come';
  },
});
Object.assign(VAULTS.strong, {
  goal: 'Find the second present',
  *open(S, D) {
    yield* begin(S, D, 'Behind the boiler in the wash-house',
      od, 'There was a paper at the bottom of the lamp. "For your next birthday, look behind the boiler." My NEXT birthday. I was eight in the spring after, and I got a pair of stockings. I thought that he had forgotten.',
      gu, 'It is Gull again. I have got a longer rope. I have oiled it. I do not know if one should oil a rope.',
      S.hero, '"There are weights in here. And somebody has painted a moustache on the wall."',
      od, 'When I was eight I wanted to be the strongest person in the world. I had seen one on a poster.');
  },
  *last(S, D, R) {
    const b = box(S, D, R); S.music('tender'); yield S.sec(1.2);
    yield* talk(S, '', 'It is a piece of wood with a notch at one end. It takes you a moment. It is for pulling off somebody else\'s boots. On the handle there is a name burnt in: THE STRONGEST PERSON IN THE WORLD.');
    yield* letter(S, 'Dear O. When I come home at night I sit down in the hall, and I cannot get up again. And then you come in your nightdress, and take hold of my left boot, and lean back.', 'You think that I do not notice, because I am asleep. I am not asleep. I have never been asleep. I just did not want you to stop.', 'You wanted to know who is the strongest. I know who it is. I have known it since last winter. Dad');
    yield* talk(S, od, '...The left one was always the worst. One had to put a foot against the umbrella stand.');
    const c = yield S.ask(S.hero, 'There is something else in the corner: a lift, with two ropes. It takes two people to pull it.', ['Tie the boot-jack to the rope, and send it up to her', '"Odile, Gull: take one rope each. And pull!"']);
    if (c < 1) { S.sfx('lever'); yield* talk(S, '', 'It goes up a jerk at a time. You hear it bump against the edge, and you hear somebody pick it up. Then you hear a boot fall over.', od, 'It still works.', gu, 'She has pulled my boots off! BOTH of them! She did it in one go! I have not even got any socks on!'); return 'boots'; }
    yield* talk(S, gu, 'PULL? Pull what? Down THERE? No. No no no. She has got hold of the rope. She is eighty-one! She is going to... Oh, all right. ONE. TWO.', '', 'The floor shakes. It is not a lift for going up in. It is a lift for coming down in, as long as somebody pulls hard enough.');
    const o = guest(S, D, R, 'o', 3, 5, 0), g = guest(S, D, R, 'g', 5, 5, 2); S.sfx('boom'); S.shake(10); yield S.sec(0.8); g.emote(0); yield* talk(S, g, 'I am DOWN. I am in a HOLE. I pulled so hard that I pulled myself into a HOLE!', o, 'Yes. You did. That was very strong of you, Gull.', g, '...It was, rather.', '', 'Odile has found the box. She does not say anything. She sits down on the floor, eighty-one years old, takes hold of Gull\'s left boot, and leans back.'); return 'lift';
  },
});
Object.assign(VAULTS.faces, {
  goal: 'Find the third present',
  *open(S, D) {
    yield* begin(S, D, 'Through the back of a wardrobe, on the second floor',
      od, 'Nine. That was the bad year. I had got glasses, and a new nose. The old one had been a perfectly good nose.',
      gu, 'I have come down with the rope this time. Only to the first step. I am holding on to the wardrobe.',
      S.hero, '"It is full of mirrors down here."', od, 'Then I would never have gone in. ...He must have known that. Why did he build something that I would not have gone into?');
  },
  *last(S, D, R) {
    const b = box(S, D, R); S.music('tender'); yield S.sec(1.2);
    yield* talk(S, '', 'It is a frame, with a little curtain in front of it. You expect a mirror. It is not a mirror. It is a painting of a girl with glasses, and with a nose. She is looking at something that has made her laugh, and somebody has worked on it for a very long time.');
    yield* letter(S, 'Dear O. You have stopped looking into mirrors. You run past the one in the hall. I have counted.', 'A mirror only shows what one looks like when one is looking into a mirror. Nobody else has ever seen that face. So I have painted the one that WE see. It is from the time with the goat.', 'The nose is my mother\'s. I had missed it so much. And then one morning it came down to breakfast. Dad');
    yield* talk(S, od, 'What is it? Is it a mirror? If it is a mirror you can leave it there.');
    const c = yield S.ask(S.hero, 'She sounds as if she were nine.', ['"It is somebody who has just seen a goat."', 'Hang it in the hall down here, light the lamps, and ask her to walk past']);
    if (c < 1) { yield* talk(S, od, '...A goat.', od, 'It had eaten his hat. He stood there with the brim. He did not say anything, he just stood there with the brim, and I could not breathe.', '', 'You send it up. It is quiet for a while. Then you hear her laugh, all the way down through the wardrobe. It is a very young laugh. It sounds just like the painting.'); return 'goat'; }
    const g = guest(S, D, R, 'g', 6, 5, 2), o = guest(S, D, R, 'o', 1, 6, 0); g.say('I just came to hold her hand!', 2.4); yield S.sec(1.4); yield* talk(S, '', 'She walks quickly, with her eyes on the floor. She has done that for so long that she no longer knows that she does it. Eleven mirrors. Then there is one that is the wrong colour.'); o.walk(...D.at(R, 4, 5), 1.6); yield S.sec(1.8); o.face(b); yield* talk(S, o, '...Who is THAT?', g, 'That is you. That is what you look like! When you do not know that I am looking.', '', 'She takes her glasses off, and polishes them, and puts them on again. Then she goes back to the beginning and walks past once more. Slowly.'); return 'hall';
  },
});
Object.assign(VAULTS.late, {
  goal: 'Find the fourth present',
  *open(S, D) {
    yield* begin(S, D, 'Inside the clock on the market hall, and then down',
      od, 'I have been in that clock tower a hundred times. There was a trapdoor under my FEET. He was always late, you know. I sat in the window. He used to say "a quarter to", and then it was never a quarter to.',
      gu, 'I am on the ladder. Halfway! There is a sort of ticking that goes through one\'s teeth.',
      S.hero, '"It says on the wall: PLEASE WAIT."', od, 'Yes. That is him.');
  },
  *last(S, D, R) {
    const b = box(S, D, R); S.music('tender'); yield S.sec(1.2);
    yield* talk(S, '', 'It is a table, laid for two. There is a pot on it with a lid on, and a clock that has stopped at a quarter to. You lift the lid. There is steam. It is soup. It is still warm.');
    yield* letter(S, 'Dear O. I am late again. You had fallen asleep in the window with your forehead against the glass. The soup was cold, and you had not eaten any, because you wanted to wait.', 'I cannot make myself come earlier. I have tried. So I have made a clock that waits instead. As long as nobody winds it, it is a quarter to, and nothing gets cold.', 'You can come whenever you like. I shall be the one who sits here and waits, for once. Dad');
    yield* talk(S, od, 'Still WARM?', gu, 'She has started climbing down the ladder. She is climbing past me. She is climbing OVER me!');
    const o = guest(S, D, R, 'o', 3, 5, 0); yield S.sec(1); o.walk(...D.at(R, 4, 5), 2.4); yield S.sec(0.8); yield* talk(S, o, 'Leek. It is leek. ...I am seventy-one years late for supper.');
    const c = yield S.ask(S.hero, 'Two chairs. One spoon each. A clock with the key in it.', ['Sit down across from her, and wait together', 'Give her the key. "It is time to eat."']);
    if (c < 1) { yield* talk(S, '', 'You do not say anything. Neither does she. There is no hurry. You sit there for the whole of a quarter to, which is quite a long time if one is not in the middle of something else.', o, 'He used to blow on it for me. Even when I was ten. I said that I was too old. ...I was not.', '', 'Nobody winds the clock. The soup down there is still warm. It is a quarter to, if anybody asks.'); return 'wait'; }
    S.sfx('lever'); for (let i = 0; i < 4; i++) { S.sfx('tick'); yield S.sec(0.45); } S.sfx('bell'); yield* talk(S, '', 'She turns the key. The clock thinks about it. Then it says tick, as if it had only been waiting to be asked, and the steam goes straight up from the pot, seventy-one years at once.', o, 'Well! Do not just stand there, it is getting COLD. Gull! There is soup!', gu, 'Is there BREAD?'); return 'eat';
  },
});
Object.assign(VAULTS.unfinished, {
  goal: 'Find the last present', voice: 'Odile',
  *open(S, D) {
    yield* begin(S, D, 'Under the kitchen floor, in the house where she grew up',
      od, 'I have saved this one. I have known where it was for a month. There is a loose board under the stove, and I stood on it for seven years.',
      gu, 'We are both down here! We are at the door! She does not want to go in first.',
      od, 'I was ten, and then I was eleven. He went off on the Saturday to look at a bridge. He said that he would be back on Sunday, and I said "a quarter to, I suppose." That was the last thing that I said to him.',
      S.hero, '"There are tools on the floor. There is a coat on a nail. It looks as if somebody had only gone out for a moment."');
  },
  *last(S, D, R) {
    const m = R.big, [mx, my] = [m.x, m.y]; D.pick(); m.face({ x: mx + 1, y: my + 1 }); S.w.warpTo(S.hero, ...S.z.freeSpot(mx + 0.5, my + 4, 1.5)); S.hero.d = 6; S.sky({ amb: [0.86, 0.76, 0.66], dim: 1 }); S.music('tender'); S.cut(true); S.cam(mx, my + 1); yield S.sec(1.4);
    yield* talk(S, '', 'It has sat down on the floor with its one arm in its lap. Now that it is quiet you can see what it is. It is a man, more or less, made of wood. He has got big boots. He has got a hat, but there is no face under it yet. Only a pencil line, where a face was going to be.', '', 'There is a note tied to his thumb.');
    yield* letter(S, 'Dear O. This one is going to be the best. It is meant to be me. It is for the evenings when I am late: somebody who can sit in the hall, and who has got boots that one can pull.', 'He can only do two things so far. He can say "who", and he can be frightened. I am going to teach him the rest. I must just get the face right. I can never remember what I look like. I shall have to ask you.', 'It is not finished. I am sorry. I will do the rest on Sunday.');
    const o = guest(S, D, R, 'o', 8, 5, 7), g = guest(S, D, R, 'g', 6, 6, 7); yield S.sec(1); o.face(m); yield* talk(S, o, '...', '', 'She stands in front of him for a long time. Then she moves a chair, climbs up on it, and straightens his hat.', o, 'He had a crooked tooth. Here. And one eyebrow that did not agree with the other. He asked me, you know. On the Friday. "O., what do I look like?" And I said: "Late."', o, 'And he whistled. Always the same tune, all day long. I know how it goes. I have never been able to remember how it ends.', m, 'WHO.', o, 'Odile. It is only me. I have got old. It could not be helped.');
    const c = yield S.ask(S.hero, 'There is a pencil behind his ear. The paint has dried in the pots, but there is some of it left at the bottom.', ['Hand her the pencil. "It is Sunday tomorrow."', '"He does not have to be finished to sit in the hall."']);
    if (c < 1) { yield* talk(S, '', 'It takes all of Sunday. Gull mixes the paint, and gets most of it on the rope. You hold the lamp. She rubs out the mouth eleven times.', g, 'Is that him?', o, 'No. ...No. Wait. Give me that.', '', 'She draws one line, at the corner of the one eye. It is a very short line. And then there is suddenly somebody there.', m, 'O. ...AM I LATE.', o, 'No, Dad. It is a quarter to.'); m.look({ mob: 'finished' }); S.fx('rise', mx, my, { c: 'gold', n: 80, r: 1.2 }); S.sfx('evolve'); S.music('sunday'); yield S.sec(2.5); yield* talk(S, '', 'He gets up. He looks at his boots. And then he whistles, a little out of tune, because it is a wooden mouth. It is only eight bars long.', o, '...Oh. It goes DOWN at the end.'); return 'sunday'; }
    yield* talk(S, o, 'No. That is true. I am not finished either, and I have been sitting in halls for years.', '', 'You carry him up between you. It takes four, and he helps as well as he can with the one arm. He is put on the bench in the hall, with his boots straight out, just where one falls over them.', m, 'WHO.', o, 'Guess.', '', 'She has left the pencil behind his ear. If he should think of something himself.'); return 'bench';
  },
});

const at = (id) => { const V = VAULTS[id], R = V.rooms[V.start], [x, y] = org(R); return [10 + x + (R.w >> 1) + 0.5, 10 + y + R.h - 3 + 0.5]; };
const present = (id, o) => ({ npc: 'odile', map: `vault_${id}`, at: at(id), coop: true, dim: true, amb: VAULTS[id].amb, air: 'motes', vault: id, src: Object.assign(() => 0, { toString: () => String(VAULTS[id].open) + VAULTS[id].last }), *run(S) { const D = new Dig(S, id); yield* D.run(); }, ...o });
export const PRESENTS = {
  present1: present('dark', { name: 'The Room Under the Stairs', lv: 12, music: 'dark', xp: 9000, cr: 2200, items: [['tonic', 3], ['seal', 3]], text: 'You there. You look like somebody who fits into things. I am the Surveyor of Holes, and I have found one. When I was seven I lay in my bed, and somebody was hammering under the stairs. Everybody said that I had dreamt it. I have been looking for that hammering for seventy-four years. Would you go down, and say what you see? Gull holds the rope.', goal: 'Go down under the stairs', done: 'He was hammering. I was right. Do you know how long I have waited for somebody to say that?', ends: [['up', 'The Lamp by the Bed', 'You carried it up to her. Every night two people walk round the walls in Odile\'s bedroom, a big one and a small one. She has stopped counting cellars.', [['timber', 2]]], ['come', 'Eleven Steps', 'She came down by herself. It took her a quarter of an hour, and seventy-four years. It was not so very dark at all, when one was in it.', [['timber', 2]]]] }),
  present2: present('strong', { name: 'The Strongest Person in the World', lv: 26, after: 't_present1', music: 'strong', xp: 38000, cr: 6200, items: [['tonic', 4], ['seal', 3]], text: 'There was a piece of paper in the lamp. "For your next birthday, look behind the boiler." I have looked. There is a hole behind the boiler! In the WASH-HOUSE! I have been hanging my stockings in front of it. Gull has oiled the rope.', goal: 'Look behind the boiler', done: 'He was not asleep. Fancy that. All those evenings, he was not asleep.', ends: [['boots', 'The Left One Was the Worst', 'The boot-jack stands in Odile\'s hall. Gull has stopped wearing boots with laces.', [['seal', 3]]], ['lift', 'Pulled', 'Gull has been in a hole. Gull talks about it to everybody who comes by, and it is deeper every time.', [['seal', 3]]]] }),
  present3: present('faces', { name: 'The House of Faces', lv: 42, after: 't_present2', music: 'faces', xp: 98000, cr: 13500, items: [['tonic', 5], ['seal', 4]], text: 'The third one is behind a wardrobe. It is always behind something, with him. I was nine that year, and I would rather not talk about it. If there should be mirrors down there, I do not need to know.', goal: 'Go through the wardrobe', done: 'It is a good nose. It has been a good nose the whole time.', ends: [['goat', 'The Time With the Goat', 'It hangs over her table now. People ask who it is. She says: "Somebody who has just seen a goat."', [['seal', 4]]], ['hall', 'Once More, Slowly', 'She walked past it four times. The last time she stopped, and said good morning.', [['seal', 4]]]] }),
  present4: present('late', { name: 'A Quarter To', lv: 58, after: 't_present3', music: 'late', xp: 280000, cr: 24000, items: [['tonic', 6], ['seal', 5]], text: 'Now I am nervous. I know which one this is. I was ten, and I sat in the window every single night. He was late for everything. He was late for my christening; he had to be told what my name was. The trapdoor is under the big clock. Gull says that it ticks in the teeth.', goal: 'Go down under the clock on the market hall', done: 'He waited. It was his turn, and he waited.', ends: [['wait', 'The Whole of a Quarter To', 'Nobody wound the clock. The soup is still warm. She goes there on Thursdays.', [['seal', 5]]], ['eat', 'It Is Getting Cold', 'The clock goes now. It is always a little slow. Nobody has had the heart to set it.', [['seal', 5]]]] }),
  present5: present('unfinished', { name: 'The Unfinished', lv: 72, after: 't_present4', music: 'unfinished', xp: 600000, cr: 40000, items: [['tonic', 8], ['seal', 8]], text: 'There is one left. I have not told anybody. It is under the stove in the house where I grew up, and I have known it for a month. I was going to be eleven. I do not want to open it, because then there are no more. ...Will you go first?', goal: 'Look under the loose board', done: 'I thought that it would feel like the end of something. It does not. There is somebody sitting in my hall.', ends: [['sunday', 'On Sunday', 'It was a Sunday, in the end. It was only the wrong one. He sits in the hall with his boots straight out, and says "Am I late?" And every time she says no.', [['cos_delver', 1]]], ['bench', 'Not Finished', 'He has got no face, and only one arm, and he says "who" to the postman. She has never liked anybody\'s company so much. There is a pencil behind his ear.', [['cos_delver', 1]]]] }),
};
