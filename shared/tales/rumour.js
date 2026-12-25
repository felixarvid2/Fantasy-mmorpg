// A rumour goes about on two legs, and it grows on the way. There is only one thing that stops it, and that is something dull.
import { craft, mix, pick } from '../craft/kit.js';
import { AT } from '../craft/sets.js';
// what is being said, by how many mouths it has been through
export const GROWS = [
  ['Mrs. Alba has bought a spade.', 'It is a BIG spade.', 'She bought it at NIGHT.', 'And nobody has seen Albin since.', 'She has got him under the ROSES.', 'All three of him!'],
  ['Mrs. Alba was asking for lime.', 'Not the fruit.', 'A whole BARROW of it.', 'You know what THAT is for.', 'He was heard. From under the shed.', 'He is asking for a lawyer!'],
  ['Mrs. Alba has been crying.', 'Or laughing. It was dark.', 'She has got a black dress out.', 'She has ordered the ham.', 'She has married the BUTCHER.', 'It was the butcher all along!'],
];
const DULL = ['"It is for potatoes."', '"It was on offer."', '"She has got a garden. People dig in them."', '"I saw the receipt. It was a very ordinary receipt."', '"Albin is at the dentist."', '"It is only a pond."'], OH = ['Oh. ...Is that all?', 'Potatoes. I see. Well, I have got things to do.', 'That is not nearly as good.', 'I KNEW that. I was only saying.', 'You have spoiled my whole morning.'], NO = ['Potatoes? That is just what they WANT you to think!', 'I had it from somebody who had it from somebody!', 'And who told YOU that? The BUTCHER?'];
const FOLK = [['fk_baker', 'Baker Lund'], ['fk_weaver', 'Weaver Agnes'], ['fk_porter', 'Porter Bo'], ['fk_nurse', 'Nurse Hild'], ['fk_sailor', 'Old Sven'], ['fk_dandy', 'Mr. Florian'], ['fk_student', 'Ebba, Who Is Studying'], ['fk_gardener', 'Elsie'], ['fk_welder', 'Rut'], ['kid2', 'A Boy']], SPOT = [[-12, -3], [-8, 3.4], [-5, -3.6], [-1.5, 3], [2, -3.4], [5, 3.6], [8.5, -3], [12, 2.6], [-12.5, 3.6], [12.4, -3.4]];
export const FULL = 6, WHISPER = 2.8;

export const RUMOUR = {
  rumour: {
    name: 'She Has Bought a Spade', npc: 'postmaster', lv: 36, map: 'tr_rpquay', at: AT.tr_rpquay, hour: 0.36, music: 'comedy', xp: 68000, cr: 7000, items: [['potion_l', 5]],
    text: 'I have done something dreadful. I said one thing at breakfast. I said: "Mrs. Alba has bought a spade." That was all! And by ten o\'clock she had buried her husband. By eleven it was three husbands. It is walking about down at the fish market, and at noon it will get to Albin himself, who is not even dead. You cannot stop a rumour by shouting at it. I have tried. It only gets better. You have to tell them something DULL.', goal: 'Be as dull as you can', hook: 'something is walking from mouth to mouth down by the fish market, and it is a good deal larger than it was this morning.', done: 'Not a word! I went down there and listened. They were talking about POTATOES. It was the dullest thing I have ever heard. I could have wept.',
    ends: [['pond', 'A Very Ordinary Pond', 'He got it on his birthday: two metres across, with a bench, and one duck. The whole quay was there. "We knew it all along," they said.', [['ether_m', 6]]], ['kind', 'Another One', 'You said it once, to one person. By evening the whole town knew it, and every time it had been through another mouth, she had become a little kinder.', [['potion_l', 6]]]],
    *run(S) {
      const C = craft(S), { h, begin, say, choose, P } = C, W = S.w, Q = FOLK.map(([s, n], i) => ({ e: C.who(s, n, ...SPOT[i], { speed: 2 }), i, hop: -1, deaf: false, busy: 0, to: null })), alba = C.who('hb_aunt', 'Mrs. Alba', 0, -5.4), V = (S.ru = { Q, on: false, k: 0 }); W.warpTo(h, ...P(0, 0.6));
      yield* begin(0, 0, Q[0].e, 'Good morning! Have you heard about Mrs. Alba? She has bought a SPADE.', Q[1].e, 'A spade? What does she want with a SPADE?', Q[0].e, 'I am not saying anything. I am only SAYING.', '', 'You can see it happen. It goes in at one ear and comes out at the mouth, and on the way it has grown. Whoever has got it walks straight over to the next one.', h, '"She has got a garden," you say.', Q[1].e, 'Oh. ...Has she? Well. That is not very interesting.');
      let tired = 0;
      for (let k = S.cp; k < GROWS.length; k++) {
        const G = GROWS[k]; V.k = k; for (const q of Q) { q.hop = -1; q.deaf = false; q.busy = 0; q.to = null; q.no = 0; q.e.look({ use: 'Say something dull' }); } const first = mix(Q).slice(0, k === 2 ? 2 : 1); let most = 0;
        const has = () => Q.filter((q) => q.hop >= 0), bar = () => { const n = has().length; most = Math.max(most, n); const w = [...has()].sort((x, y) => Math.hypot(x.e.x - h.x, x.e.y - h.y) - Math.hypot(y.e.x - h.x, y.e.y - h.y))[0]; S.goal('Say something dull to whoever has got it', { n, of: FULL, q: 1, ...(w ? { on: w.e } : {}) }); }, mark = (q) => (q.hop >= 0 ? S.ring(`r${q.i}`, q.e.x, q.e.y, 0.8 + q.hop * 0.08, q.hop > 2 ? 'red' : 'gold', { fill: 1 }) : S.ring(`r${q.i}`)), hear = (q, hop) => { q.hop = Math.min(G.length - 1, hop); q.no = q.hop > 2 ? 1 : 0; q.busy = S.now + 0.7; q.to = null; W.halt(q.e); q.e.say(G[q.hop], 2.6); mark(q); S.sfx(hop ? 'pick' : 'warn'); bar(); };
        S.cut(true); S.card(['Before Ten', 'Before Eleven', 'Before Noon'][k], ['One mouth', 'One mouth, and it is a quick one', 'Two mouths at the same time'][k], 2); yield S.sec(2); S.cut(false); V.on = true; first.forEach((q) => hear(q, 0)); let rt = 0;
        const L = S.loop((dt, now) => {
          if (S.z.hold || !V.on) return; const draw = now > rt; if (draw) rt = now + 0.2;
          for (const q of has()) {
            if (draw) mark(q); if (now < q.busy) continue; if (q.tell) { const o = q.tell; q.tell = null; q.busy = now + 0.8; if (o.hop < 0 && !o.deaf && Math.hypot(o.e.x - q.e.x, o.e.y - q.e.y) < 2.4) hear(o, q.hop + 1); if (has().length >= FULL) { V.on = false; return; } continue; }
            if (!q.to || q.to.hop >= 0 || q.to.deaf) { const L2 = Q.filter((o) => o.hop < 0 && !o.deaf && !Q.some((z) => z !== q && z.to === o)); q.to = L2.sort((a, b) => Math.hypot(a.e.x - q.e.x, a.e.y - q.e.y) - Math.hypot(b.e.x - q.e.x, b.e.y - q.e.y))[0] || null; if (!q.to) { q.busy = now + 1; continue; } }
            const d = Math.hypot(q.to.e.x - q.e.x, q.to.e.y - q.e.y); if (d < 1.5) { W.halt(q.e); q.e.face(q.to.e); q.tell = q.to; q.busy = now + (WHISPER - k * 0.3) * (1 + S.easy); q.e.say('Psst...', 1.6); } else if (now > (q.rp || 0)) { q.rp = now + 0.6; q.e.speed = 1.9 + k * 0.25; W.chase(q.e, q.to.e, now, 1.2); }
          }
        });
        bar();
        for (;;) {
          const u = S.use(Q.map((q) => q.e)); u.done0 = 0; const was = u.done; u.done = () => (!V.on ? 'full' : !has().length ? 'dull' : was()); u.auto = () => { const q = has()[0]; if (q) { W.warpTo(h, q.e.x + 0.8, q.e.y); S.used = q.e; } }; const e = yield u; if (e === 'full' || e === 'dull') { V.won = e === 'dull'; break; } const q = Q.find((o) => o.e === e); if (!q) continue;
          W.halt(h); e.face(h); W.face(h, e); if (q.deaf) { e.say('Yes, yes. Potatoes. You said.', 1.8); continue; } S.near(h, { t: 'sc', a: 'bub', i: h.id, m: pick(DULL), s: 1.6 }); tired++; h.lock = true; q.busy = S.now + 1.2; yield S.sec(0.55); h.lock = false; if (!V.on) { V.won = false; break; }
          if (q.no > 0) { q.no--; q.busy = S.now + 0.9; e.say(pick(NO), 2); S.sfx('miss'); continue; } q.hop = -1; q.deaf = true; q.tell = q.to = null; W.halt(e); mark(q); e.look({ use: '' }); e.say(pick(OH), 2); S.sfx('good'); S.fx('dust', e.x, e.y, { c: 'dust', n: 8 }); bar();
        }
        S.unloop(L); V.on = false; h.lock = false; for (const q of Q) { q.hop = -1; mark(q); q.tell = null; W.halt(q.e); }
        if (!V.won) { yield* C.lose('It has got to Albin. He is reading about it in the paper, with his own name in a black frame.'); return; }
        S.sfx('evolve'); if (k === 2 && most <= 3) S.tally(h, 'ruDull', 1, true); S.save(k + 1); yield S.sec(0.8); if (k < 2) { S.cut(true); yield S.tell(k ? 'It is so quiet that you can hear the fish. Then somebody says: "She was seen CRYING, though." And somebody else says it too, over by the crates.' : 'It has died out. Somebody yawns. And then, behind a barrel: "Do you know what I heard? About the LIME?"'); S.cut(false); }
      }
      S.goal(); S.cut(true); S.music('tender'); W.warpTo(h, ...P(0, -3.6)); S.cam(...P(0, -4.6)); alba.face(h); yield* C.talk(alba, 'You are the one who has been going about saying that I have got a garden. ...That was kind of you. It is the first true thing that anybody has said the whole week.', h, '"What IS the spade for?"', alba, 'Promise not to tell. He is sixty on Sunday. He grew up by a lake, and we have never lived near one since. So I am digging him one. It is not very big. I do it at night, and I cry a bit, because it is clay.');
      const a = yield* choose(alba, 'And now they have all stopped talking about me. It is almost a pity. One gets used to it.', [['"Ask them to come. They have got spades as well."', 'All of them? They will talk! ...They will talk about a POND. Yes. Let them.'], ['Turn to the boy, and say one thing, quite quietly: "She sat up with a sick neighbour once. All night"', '(She has gone quite red.) That was a cat.']]); S.ending = a ? 'kind' : 'pond';
      if (a) { const L = ['She sat up with a sick neighbour!', 'For a WEEK!', 'She carried him to the doctor! In the SNOW!', 'She IS a doctor!', 'She has given away a KIDNEY!', 'BOTH of them!']; for (let i = 0; i < L.length; i++) { const q = Q[(9 + i * 3) % 10]; q.e.say(L[i], 2.6); S.sfx('pick'); yield S.sec(0.8); } yield* say(alba, 'Oh dear. ...Oh dear, oh dear. Well. I suppose that I shall have to try and live up to it.'); }
      else { Q.forEach((q, i) => q.e.walk(...P(-5 + (i % 5) * 2.4, -2.4 + (i > 4 ? 1.4 : 0)), 3)); yield S.sec(2); Q[4].e.say('Clay, is it? You want a pickaxe for clay.', 3); yield S.sec(1.2); Q[7].e.say('I have got water lilies!', 3); yield S.sec(1.2); Q[9].e.say('I have got a DUCK!', 3); yield S.sec(1.6); }
    } },
};
