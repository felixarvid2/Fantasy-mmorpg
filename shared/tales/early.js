// Tales for the first twenty levels.
const D = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);

export const EARLY = {
  fell: {
    name: 'The Thing That Fell', npc: 'captain', lv: 2, after: 's1', map: 'meadow', spot: ['meadow', 30, 61], at: [30, 63], hour: 0.93, clear: [[30, 60, 7]], xp: 260, cr: 250, items: [['potion_s', 10]], music: 'spire',
    text: 'Something came down in the meadow, south of the old wall. Not a star. Stars do not brake. The fields are dry, so if it is burning, I need somebody there before the wind turns. That is you.', goal: 'Go to the light in the south of Glimmer Meadows', hook: 'something is burning in the grass ahead.', done: 'A thing that brakes. I will write "weather balloon" in the log.',
    ends: [['home', 'Gone Home', 'The meadow swallowed one small light, and nobody can say which.', [['clover', 1]]], ['brave', 'Not For Sale', 'You bought a stranger\'s freedom with bruises. It hums your name now, more or less.', [['egg_glimmop', 1]]], ['sold', 'A Fair Price', 'The money is good. The meadow is very quiet tonight.', [['ether_s', 15]]]],
    *run(S) {
      const h = S.hero, pod = S.prop('asteroid', 30, 58, { solid: true, scale: 1.7, glow: 'cyan' }); let wren, blip;
      if (S.cp === 2) return yield* sneak();
      if (S.cp === 3) { wren = S.npc('kid', 'Wren', 33, 62, { scale: 0.8, speed: 4.4 }); blip = S.beast('glimmop', 37, 61, { name: 'Blip', scale: 0.7, speed: 4.8 }); return yield* brave(); }
      if (S.cp < 1) {
        wren = S.npc('kid', 'Wren', 37, 57, { scale: 0.8, speed: 4.4 }); S.cut(true); S.cam(30, 58, 10); S.sky({ hour: 0.93 }); yield S.fade(0, '', '', 900); S.card('The Thing That Fell', 'Glimmer Meadows, an hour before dawn'); yield S.sec(2.4);
        wren.run(31.5, 62); yield S.go(h, 30, 61.5); S.cam(h); yield S.till(() => !wren.path, 5); wren.face(h);
        yield S.say(wren, 'You are the Watch? You are ONE person? Listen, I saw it come down. It stopped in the air first. It thought about it. Then it fell.'); yield S.say(wren, 'And the grass is burning, and my mums\' barley is right over there, and the wind is waking up!');
        const c = yield S.ask(wren, 'What do we DO?', ['"Where is the nearest water?"', '"You run home. I will handle the fire."', '"What do you mean, it thought about it?"']);
        if (c === 0) yield S.say(wren, 'The old well! I will shout at you while you work. I am very good at it.'); else if (c === 1) yield S.say(wren, 'No. It is my meadow. There is a well behind you. I will do the shouting.'); else yield S.say(wren, 'Like when you stand in a doorway and forget why you came. Fire first! There is a well behind you!');
        const well = S.prop('well', 25, 63, { solid: true, use: 'Fill the bucket' }), spots = [[34, 56], [26, 56], [34, 61], [30, 54]], fires = spots.map(([x, y]) => S.prop('bush_b', x, y, { lit: true, use: 'Throw the water' })); let out = 0, full = 0; S.cut(false); wren.loopT = 0;
        const say = ['Behind the rock! No, the OTHER rock!', 'You are doing great! It is getting worse!', 'Two hands! Use two hands!', 'I can smell the barley being nervous!']; let n = 0;
        S.loop((dt, now) => { if (now > wren.loopT) { wren.loopT = now + 9; wren.say(say[n++ % say.length], 3.4); } for (const f of fires) if (f.lit && !h.dead && D(f, h) < 1.05 && now > (f.t || 0)) { f.t = now + 0.8; S.burn(h, 0.08, 'the grass fire', 'fire'); } });
        const end = S.w.now + 80; const tell = () => S.goal(full ? `Throw the water on a fire (${full} left in the bucket)` : 'Fill the bucket at the well', { n: out, of: 4, time: end - S.w.now, ...(full ? {} : { on: well }) }); tell();
        while (out < 4) {
          const e = yield S.use([well, ...fires.filter((f) => f.lit)], end - S.w.now); if (!e) return S.fail('The wind turned. The barley went up all at once.');
          if (e === well) { if (!full) { full = 2; S.carry('barrel'); S.sfx('splash'); } tell(); continue; } if (!full) { S.note('The bucket is empty.', 'warn'); continue; }
          full--; out++; S.fx('burst', e.x, e.y, { c: 'frost', n: 30 }); S.fx('rise', e.x, e.y, { c: 'neutral', n: 26 }); S.sfx('frost'); S.drop(e); e.lit = false; S.prop('f_crack', e.x, e.y); if (!full) S.carry(''); tell();
        }
        S.carry(''); S.goal(); S.save(1, 30, 61);
      } else { S.cut(true); wren = S.npc('kid', 'Wren', 32, 61.5, { scale: 0.8, speed: 4.4 }); }
      // the pod opens
      S.cut(true); wren.run(32, 60.6); yield S.go(h, 30, 60.6); h.path = null; S.cam(30, 58); S.music('dream'); yield S.sec(0.8); S.shake(4); S.sfx('door'); S.fx('ring', 30, 58, { c: 'light', r: 2 }); yield S.sec(0.9); S.shake(7); S.fx('burst', 30, 58, { c: 'light', n: 40, z: 20 }); S.flash('#bff6ff', 500);
      blip = S.beast('glimmop', 30, 59.2, { name: 'Something Small', scale: 0.7, speed: 4.8 }); blip.face(h); yield S.sec(0.7); blip.emote(1); yield S.say(blip, 'Blip.'); yield S.say(wren, 'It is a glimmop. But a glimmop from UP THERE. Can we name it? I have named it. It is called Blip.');
      const k = yield S.ask(blip, 'It looks at you with the whole of its face.', ['Hold out a hand', 'Say "blip" back', 'Give it a stern look']); S.fx('rise', blip.x, blip.y, { c: 'gold', n: 14 }); blip.emote(k === 2 ? 0 : 2); yield S.tell(k === 0 ? 'It is warm, and lighter than it has any right to be. It climbs into your palm.' : k === 1 ? 'A pause. Then it laughs, or boils. It is hard to be sure.' : 'It gives you exactly the same look back. You have never felt so understood.');
      const voss = S.npc('fixer', 'Collector Voss', 38, 63, { speed: 3 }), d1 = S.npc('guard', 'Hired guard', 39.5, 62, { speed: 3 }), d2 = S.npc('guard', 'Hired guard', 39, 64.4, { speed: 3 }); voss.walk(34, 61.5); d1.walk(35.5, 60.6); d2.walk(35.2, 62.9); S.cam(33, 61); S.music('boss'); yield S.till(() => !voss.path && !d1.path, 6); voss.face(h);
      yield S.say(voss, 'Good morning. Lovely work with the fire. I represent people who own things that fall out of the sky.'); yield S.say(voss, 'A pod came down here. There was something in it. I would like to pay you for it, and I would like us both to feel good about that.');
      let c = yield S.ask(voss, 'So. Have you seen anything small and expensive?', ['(Hide it under your coat) "Only a rock."', '"What do your people want with it?"', '"It is right here. How much?"']);
      if (c === 1) { yield S.say(voss, 'Light, friend. A glimmop from orbit glows for a hundred years if you never let it sleep. There are ballrooms that would kill for it.'); yield S.say(wren, 'Never let it SLEEP?'); c = (yield S.ask(voss, 'I should not have said that last part. Anyway! The creature?', ['(Hide it) "Only a rock here."', '"Take it, then."'])) ? 2 : 0; }
      if (c === 2) {
        yield S.say(voss, 'A professional. I do love a professional.'); blip.walk(33.4, 61.2); yield S.till(() => !blip.path, 4); yield S.say(blip, 'Blip?'); wren.face(blip); yield S.say(wren, '...'); S.cam(36, 62); for (const [a, x, y] of [[voss, 39, 63.4], [d1, 40, 62.4], [d2, 40, 64.4], [blip, 38, 63.2]]) a.walk(x, y, 1.5); yield S.sec(2.2); blip.face(h); S.sfx('n0'); blip.say('Blip?', 3);
        c = yield S.ask('', 'It keeps looking back. It has not understood yet.', ['"Voss! The deal is off."', 'Count the money']); if (c === 1) { blip.leave(); voss.leave(); d1.leave(); d2.leave(); yield S.say(wren, 'My mums said the Watch were the good ones.'); wren.run(44, 57); yield S.sec(2); S.ending = 'sold'; return; }
        yield S.say(voss, 'Oh dear. A professional with a conscience. Gentlemen?'); return yield* brave();
      }
      // hiding: lead it home past the lanterns
      blip.leave(); yield S.say(voss, 'A rock. Naturally. You will not mind if my men look around. Wake the lamps, please. Nobody leaves the meadow.'); yield S.say(wren, 'There is a whole burrow of glimmops up by the big rocks, north of here. They would take it in. They take everyone in. Stay out of the light!'); wren.leave(); voss.leave(); d1.leave(); d2.leave(); yield S.fade(1); S.save(2, 30, 60); return yield* sneak();
      function* sneak() {
        const men = [[[24, 55], [35, 55]], [[37, 50], [25, 50]], [[27, 46], [36, 46]]]; S.w.warpTo(h, 30.5, 60); S.carry('cry_c'); for (const [i, r] of men.entries()) { const g = S.npc('guard', 'Hired guard', ...r[0], { mute: true }); S.guard(g, r, { r: 4.6, half: 0.5, speed: 1.8 + i * 0.15, pause: 1.6, seen: (a) => { a.say('There! The rock is GLOWING!', 3); S.fail('Voss\'s men have it. It did not even struggle.'); } }); }
        S.prop('rock_a', 29, 52.5, { solid: true }); S.prop('rock_b', 33, 52.5, { solid: true }); S.prop('bush_a', 31, 47.8, { solid: true }); S.prop('rock_a', 26, 48, { solid: true }); S.prop('lamp', 38, 57, { glow: 'gold' }); S.prop('lamp', 23, 57, { glow: 'gold' }); S.fade(0); S.cut(false); S.music('dungeon'); S.goal('Carry Blip to the burrow. Keep out of the light cones', { x: 31, y: 42.5 }); S.ring('home', 31, 42.5, 1.6, 'cyan'); yield S.reach(31, 42.5, 1.7);
        S.ring('home'); S.goal(); S.cut(true); S.carry(''); S.music('dream'); blip = S.beast('glimmop', 31, 42, { name: 'Blip', scale: 0.7, speed: 3 }); const kin = [[29, 40], [31, 39.4], [33, 40.2], [30, 38.5], [32.4, 38.6]].map(([x, y]) => S.beast('glimmop', x, y, { mute: true, speed: 2.4 })); S.cam(31, 41); yield S.sec(1); kin.forEach((g) => { g.face(blip); g.emote(1); S.fx('rise', g.x, g.y, { c: 'gold', n: 8 }); }); S.sfx('n2'); yield S.sec(0.8);
        yield S.tell('One by one the burrow lights up. None of them asks where it came from.'); blip.face(h); yield S.say(blip, 'Blip.'); yield S.tell('You are almost certain that was "thank you". It might have been "blip".'); blip.walk(31, 39.6); yield S.sec(1.6); S.ending = 'home';
      }
      function* brave() {
        S.save(3, 35, 61); S.cut(false); for (const a of [...S.actors]) if (a !== wren && a !== blip) a.leave(); S.fade(0, '', '', 200); S.music('boss'); S.goal('Get Blip back'); const f = S.wave([['raider', 39.5, 62.4, { name: 'Hired Guard', lvl: S.lv + 1, hp: 0.55 }], ['raider', 40, 64.4, { name: 'Hired Guard', lvl: S.lv + 1, hp: 0.55 }], ['raider', 39, 66, { name: 'Collector Voss', lvl: S.lv + 3, hp: 1 }]]); yield S.slay(f); S.goal(); S.cut(true); S.music('dream'); yield S.sec(0.8);
        blip.run(h.x + 1, h.y + 0.6); yield S.till(() => !blip.path, 6); S.fx('burst', blip.x, blip.y, { c: 'gold', n: 26 }); yield S.say(blip, 'BLIP!'); if (!wren.left) { wren.run(h.x - 1.2, h.y); yield S.till(() => !wren.path, 6); yield S.say(wren, 'You punched a COLLECTOR. For a glimmop! I am going to tell everyone and I am going to make it bigger every time.'); } S.ending = 'brave';
      }
    },
  },
};
