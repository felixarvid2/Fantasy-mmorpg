// The Long Swap: what the server does about it. The rules, the things and the people are in shared/swap.js.
import { craft, R, pick } from '../craft/kit.js';
import { AT } from '../craft/sets.js';
import { FOLKS, GRAND, START, THINGS, deal, fresh, worth } from '../swap.js';
let count = () => {}; export const useSwapCount = (f) => { count = f; };
const pay = (p, k) => { const l = p.c.level, w = p.w; p.gain(l * l * 11 * k * w.xpRate, l * l * 7 * k * w.xpRate); p.c.cr += Math.round((l * 22 + 40) * k); };
const keep = (p, x, k) => { if (!x.all.includes(k)) { x.all.push(k); count(p, 'swThings', x.all.length, true); if (worth(k)) pay(p, 0.12 + worth(k) * 0.05); } };
export const SWAP_OPS = {
  sw(p, m) {
    if (p.dead || p.lock || typeof m.n !== 'string') return; const x = (p.c.x2.sw ||= fresh()); if (m.a === 'out') { if (m.i === '' || (GRAND.includes(m.i) && x.g[m.i])) { x.o = m.i; p.dirty = true; } return; } if (!p.nearNpc((q) => q.id === m.n)) return;
    if (m.n === START) { if (m.a !== 'go') return; x.i = 'button'; x.n = 0; keep(p, x, 'button'); p.dirty = true; p.send({ t: 'sw', k: 'button', was: '', n: 0 }); return; }
    if (!Object.hasOwn(FOLKS, m.n)) return; if (m.a === 'ask') { if (!x.k.includes(m.n)) { x.k.push(m.n); p.dirty = true; } return; }
    if (m.a !== 'swap' || m.i !== x.i || deal(x.i, m.n) !== 'yes') return; const k = FOLKS[m.n][1], was = x.i; if (!x.k.includes(m.n)) x.k.push(m.n); x.n++; count(p, 'swSwaps'); keep(p, x, k);
    if (worth(k) === 7) { const first = !x.g[k]; x.g[k] = Math.min(x.g[k] || 99, x.n); if (first) x.o = k; x.i = null; if (first) { pay(p, 3); p.give({ id: 'pearl', n: 3 }); p.send({ t: 'got', it: 'pearl', n: 3 }); p.bag(); p.w.all({ t: 'note', m: `${p.c.name} has swapped a red button for ${THINGS[k][0].replace(/^(A|An) /, (q) => q.toLowerCase())}.` }); } count(p, 'swGrand', GRAND.filter((g) => x.g[g]).length, true); } else x.i = k;
    p.me(); p.dirty = true; p.send({ t: 'sw', k, was, n: x.n });
  },
};
// ---- whose button it was
export const LEE = [[-14.6, 2], [-10, -2.4], [-5.6, 1.6], [-1.2, -1.8], [3.4, 2.4], [7.8, -1.4], [12, 1.2]];
export const STITCH = [0, 3, 1, 2]; // across, and then the other way across
export const SWAP_T = {
  whosebutton: {
    name: 'Whose Button It Was', npc: 'gull', lv: 40, need: ['swGrand', 1], map: 'tr_sw_coat', at: AT.tr_sw_coat, hour: 0.3, music: 'frost', xp: 62000, cr: 4800, items: [['potion_l', 8]],
    text: 'You got it! You got one of the ones that can not be bought! From a BUTTON! (Gull is so happy that the rope nearly slips.) But there is something I have to tell you. Somebody has been here and asked. About the button. It was very cold, and the voice came from quite high up. It said: "It has been blowing in for three weeks." And then it said "sorry" to the harbour, because it had frozen over. I said that I would send somebody. I have got a button left. And a needle. It is a very LARGE needle.', goal: 'Bring the red button back to whoever has lost it', hook: 'somebody very tall has been asking about a red button.', done: 'It has been and said thank you. All the ropes are frozen stiff. It is a very good knot, now. It is going to hold until May.',
    ends: [['shut', 'Buttoned All the Way Up', 'Winter has got a warm coat. It goes home a week earlier these days, and it says goodbye first. In March there is always a snowdrop in the buttonhole.', [['pearl', 3]]], ['open', 'The Top One Open', 'The top one is open, a hand wide. A little snow comes out of there at night, just enough for one snowman in every garden. Nobody has asked why it is always the right kind of snow.', [['aetherore', 10]]]],
    *run(S) {
      const C = craft(S), { h, W, begin, choose, P } = C, win = C.who('wd_winter', 'Somebody Very Tall', 17.6, -1.6, { d: 1, scale: 1.9 }); W.warpTo(h, ...P(-18, 0)); S.wide = [C.X, C.Y, 30]; for (const [x, y] of LEE) C.prop('yl_drift', x, y, { solid: 1 });
      yield* begin(-18, 0, '', 'It is blowing. Not back and forth, as wind does. It is blowing OUT, from one single place, a long way up there. It smells of the inside of a wardrobe.', { name: 'A Voice' }, '...oh dear, oh dear, oh dear...', '', 'When it takes a breath, it is quiet. Then it comes. One would have to stand behind something.');
      if (S.cp < 1) {
        let gust = 0, next = S.z.w.now + 3.2, tg = 0, skip = false; const lee = () => LEE.some(([x, y]) => { const d = C.X + x - h.x; return d > 0.2 && d < 3 && Math.abs(h.y - C.Y - y) < 1.25; }); S.gale = { lee, soon: () => next - S.z.w.now, on: () => gust > S.z.w.now };
        const L = S.loop((dt, now) => {
          if (S.z.hold || skip) return; const on = gust > now, left = next - now; if (!on && left < 1.2 && !L.w) { L.w = 1; S.sfx('wind'); win.say(pick(['Haaa...', 'I am so sorry...', 'Aah...']), 1.1); } if (left <= 0) { gust = now + 1.7; next = gust + R(3.1, 4) + S.easy * 0.6; L.w = 0; S.sfx('gust'); S.shake(3); }
          if (on) { if (!lee()) { W.halt(h); h.path = null; const x = h.x - dt * 5.4; if (x > C.X - 19.4 && C.ok(x, h.y)) W.warpTo(h, x, h.y); } if (now > (L.f || 0)) { L.f = now + 0.12; const y = R(-5, 5), x = h.x + R(-7, 8); S.beam(`g${L.i = ((L.i || 0) + 1) % 8}`, [x, C.Y + y], [x - 2.4, C.Y + y], 'white'); } } else if (L.i != null) { for (let i = 0; i < 8; i++) S.beam(`g${i}`); L.i = null; }
          if (now > tg) { tg = now + 0.25; const c = on || left < 1.2 ? 'gold' : 'cyan'; LEE.forEach(([x, y], i) => S.ring(`l${i}`, ...P(x - 1.8, y), 1.1, c, { fill: 1 })); S.goal(on ? 'HOLD ON! Stay behind the snow' : left < 1.2 ? 'It is taking a breath. Get behind a snowdrift!' : 'Now! Walk to the next snowdrift', { x: C.X + 15.4, y: C.Y }); }
        });
        yield S.till(() => skip || h.x > C.X + 14.8 || null, 0, () => { skip = true; }); S.unloop(L); S.gale = null; for (let i = 0; i < 8; i++) S.beam(`g${i}`); LEE.forEach((_, i) => S.ring(`l${i}`)); S.goal(); S.save(1, ...P(14.6, 0.6));
        yield* C.say(win, 'Is that... have you got... oh, it is my BUTTON. I have looked everywhere. I looked in Norway.', win, 'I am Winter. I do not mean to. It is only that when it comes undone, it all runs out. I tried to hold it shut. (It has got very large hands. They are shaking.) Can you sew? There are four holes. I shall try to stand still. I am not very good at it.');
      }
      if (S.cp < 2) {
        const BASE = [[13.6, -1.7], [17.2, -0.2], [13.4, 1.9], [17, 3.2]]; let n = 0, skip = false, tg = 0, prev = null, hold = 0; const NEED = 8, pos = (i, now) => { const a = now * (0.7 + i * 0.13) + i * 2; return P(BASE[i][0] + Math.cos(a) * 0.55, BASE[i][1] + Math.sin(a * 1.2) * 0.5); }; S.sew = { pos, want: () => STITCH[n % 4], n: () => n };
        const L = S.loop((dt, now) => { if (S.z.hold || skip) return; const H = BASE.map((_, i) => pos(i, now)), w = STITCH[n % 4]; for (let i = 0; i < 4; i++) if (now > hold && Math.hypot(h.x - H[i][0], h.y - H[i][1]) < 0.75) { if (i === w) { n++; hold = now + 0.35; prev = i; S.sfx(`n${n % 4}`); S.fx('ring', ...H[i], { c: 'gold', r: 1 }); if (n === 4) win.say('It tickles.', 1.6); } else if (i !== prev) { hold = now + 1.4; S.sfx('miss'); if (n) n--; prev = n ? STITCH[(n - 1) % 4] : null; win.say(pick(['Ow.', 'That was me.', 'Other one, I think. Sorry.']), 1.6); } break; }
          if (now > tg) { tg = now + 0.12; const q = STITCH[n % 4]; for (let i = 0; i < 4; i++) S.ring(`h${i}`, ...H[i], 0.8, i === q ? 'gold' : 'white', { fill: i === q ? 1 : 0, m: i === q ? 'HERE' : '' }); if (prev != null) S.beam('th', H[prev], [h.x, h.y], 'red'); for (let i = 1; i < Math.min(4, n % 4 || (n ? 4 : 0)); i++) S.beam(`t${i}`, H[STITCH[i - 1]], H[STITCH[i]], 'red'); S.goal('Sew it on: crosswise, through the hole that shines', { n: Math.min(n, NEED), of: NEED, x: H[q][0], y: H[q][1] }); } });
        yield S.till(() => skip || n >= NEED || null, 0, () => { skip = true; }); S.unloop(L); S.sew = null; for (let i = 0; i < 4; i++) { S.ring(`h${i}`); S.beam(`t${i}`); } S.beam('th'); S.goal(); S.sfx('chime'); S.fx('burst', ...P(15.4, 0.8), { c: 'fire', n: 26 }); S.save(2, ...P(14.4, 1));
      }
      S.cut(true); S.music('tender'); h.path = null; W.halt(h); W.warpTo(h, ...P(14.6, 1)); S.cam(...P(16, 0), 800); yield* C.talk('', 'You bite off the thread. It goes quiet. It goes so quiet that you hear a snowflake touch down, and then another one, a bit embarrassed.', win, 'It holds. (Winter looks down at itself for a long time.) Nobody has ever sewn anything for me. They put on more clothes when I come. They shut the door. I do understand. But one does hear it, through the door, when they are laughing in there.');
      const a = yield* choose(win, 'Shall I button it all the way up? Then you will hardly notice me.', [['"All the way. You must be freezing, too."', '(Winter does up the last one, very slowly, with its tongue between its teeth.) ...Oh. Is THIS what it is like?', ''], ['"Leave the top one open. The children would miss you."', 'Would... would they? (A bit of snow comes out. It is the good kind.) Sorry. That was the feelings.', '']]); S.ending = a ? 'open' : 'shut'; S.sfx('good'); win.emote(2); for (let i = 0; i < 5; i++) { S.fx('burst', ...P(R(12, 18), R(-3, 4)), { c: a ? 'frost' : 'fire', n: 14 }); yield S.sec(0.25); } yield S.sec(0.8);
    } },
};
