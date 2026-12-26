// The Court of Small Grievances: what the server does about it, and the last file on the shelf.
import { craft, D, R, pick } from '../craft/kit.js';
import { AT } from '../craft/sets.js';
import { APPEALS, act, dailySeed, fresh, sit, today } from '../court.js';
const DOOR = (p) => p.z && p.z.m.id === 'haven' && !p.dead;
let count = () => {}; export const useCourtCount = (f) => { count = f; };
const courtOf = (c) => (c.x2.ct ||= fresh());
// what goes over the wire: everything except the order of the cards that have not been drawn, and what a secret is about to do
const view = (s) => { if (!s) return null; const { r, ...o } = s; void r; if (!s.f) return o; const { draw, ...f } = s.f; return { ...o, f: { ...f, draw: draw.map((q) => [...q]).sort((a, b) => (a[0] < b[0] ? -1 : 1)) } }; };
const keep = (p) => { const x = courtOf(p.c), s = p.ct; if (s && ['files', 'won', 'hall'].includes(s.at)) x.run = structuredClone(s); p.dirty = true; };
const pay = (p, k) => { const l = p.c.level, w = p.w; p.gain(l * l * 11 * k * w.xpRate, l * l * 7 * k * w.xpRate); p.c.cr += Math.round((l * 22 + 40) * k); p.me(); };
const show = (p, ev = []) => p.send({ t: 'ct', v: view(p.ct), ev });
export const COURT_OPS = {
  ct(p, m) {
    if (!DOOR(p) || p.c.level < 6) return; const x = courtOf(p.c);
    if (m.a === 'open') { if (!p.ct && x.run) p.ct = structuredClone(x.run); show(p); return; } if (m.a === 'shut') { p.ct = null; return; } if (m.a === 'quit') { p.ct = null; x.run = null; p.dirty = true; show(p); return; }
    if (m.a === 'new' || m.a === 'day') { if (x.run) return; const d = today(); if (m.a === 'day') { if (x.d === d) return; x.d = d; p.ct = sit(dailySeed(d), 1, 99, d); } else { const ap = Number.isInteger(m.n) ? Math.max(0, Math.min(x.up, APPEALS, m.n)) : 0; p.ct = sit((Math.random() * 2 ** 31) | 0, ap, x.n); } keep(p); show(p, [['day', 0]]); return; }
    if (m.a !== 'do' || !p.ct) return; const s = p.ct, ev = act(s, { k: m.k, i: m.i, o: m.o }); if (!ev) return;
    if (ev.some((e) => e[0] === 'won')) { const f = s.last; x.n = Math.min(1e6, x.n + 1); if (!x.seen.includes(f)) x.seen.push(f); count(p, 'ctCases'); count(p, 'ctSeen', x.seen.length, true); if (f === 'geese') count(p, 'ctGeese'); pay(p, [0.3, 0.45, 0.6][s.day]); }
    const three = ev.filter((e) => e[0] === 'three').length; if (three) count(p, 'ctThree', three);
    if (s.at === 'over') { x.w++; x.run = null; count(p, 'ctWins'); if (!s.of && s.ap === x.up && x.up < APPEALS) x.up++; count(p, 'ctUp', x.up, true); pay(p, s.of ? 4 : 3); p.give({ id: 'seal', n: s.of ? 2 : 1 }); p.send({ t: 'got', it: 'seal', n: s.of ? 2 : 1 }); if (s.of) count(p, 'ctDays'); p.bag(); } else if (s.at === 'lost') x.run = null; else keep(p); p.dirty = true; if (ev.some((e) => ['won', 'lost', 'over'].includes(e[0]))) p.ctEnd = 1;
    show(p, ev); if (s.at === 'over' || s.at === 'lost') p.ct = null;
  },
};
export const COURTROOM = {
  lastfile: {
    name: 'The One That She Could Not Decide', npc: 'writ', lv: 14, need: ['ctWins', 1], map: 'tr_ct_attic', at: AT.tr_ct_attic, hour: 0.8, music: 'tender', xp: 12000, cr: 2000, items: [['potion_m', 8]],
    text: 'She is awake. She has been awake since you were here. She sits up there with her nightcap on, and asks for a file. The same file, every time. Case number one. I have looked for it for nineteen years, it is not on the shelf. It is SOMEWHERE in the attic. There are eleven thousand files up there, and somebody has had the window open. Would you help me look? I do not like to go up on my own. They whisper.', goal: 'Find the very first file', hook: 'the clerk is standing at the bottom of a ladder, looking up.', done: 'I have put it at the front. Number one. "Settled." I had to look up how one spells it.',
    ends: [['tea', 'Settled, Over Tea', 'They have not agreed. They have agreed on that. It is on Tuesdays, at four, with the small cups, and it has never once been about the bench.', [['pearl', 2]]], ['bench', 'The Bench', 'It stands in the park now, right between the two halves. On the back it says, "For anybody who has to wait." Somebody is always sitting on it.', [['aetherore', 8]]]],
    *run(S) {
      const C = craft(S), { h, W, begin, choose, P } = C, w = C.who('ct_clerk', 'Beatrice Writ', -10.6, 1.4); W.warpTo(h, ...P(-11.4, 0)); S.wide = [C.X, C.Y, 16];
      yield* begin(-4, 0, w, 'There. Eleven thousand. (Something rustles.) ...They do that. They would all like to be read.', w, 'When you come close to the right one it goes quiet. All of the others are shouting, you see. But number one has been waiting for so long that it has stopped.', '', 'Listen. The files whisper when you walk past. Look for the one that says nothing.');
      const SAY = ['"...eleven CENTIMETRES..."', '"...and he KNEW that it was my chair..."', '"...it was the principle of the thing..."', '"...my client, a goose..."', '"...not since the wedding..."', '"...HALF a biscuit..."', '"...she calls it a hat..."', '"...I only ever wanted him to ask..."'];
      const go = function* (n, of) { const L = [], q0 = Math.floor(R(0, 7.99)); for (let i = 0; i < 8; i++) { const e = C.prop('hb_g_book', -9 + i * 2.6, i % 2 ? 2.6 : -1.8, { use: 'Take it out', name: 'A File' }); e.i = i; e.q = i === q0; L.push(e); } let near = null, g = 0; S.shelf = () => L; S.goal('Find the file that does not say anything', { n, of });
        const lp = S.loop((dt, now) => { if (S.z.hold || now < g) return; const e = L.filter((v) => D(v, h) < 1.7).sort((a, b) => D(a, h) - D(b, h))[0]; if (e === near) return; near = e; if (!e) return; g = now + 0.5; if (e.q) { S.speak('(...)', 1.4); S.sfx('drip'); } else { S.speak(SAY[(e.i + n * 3) % 8], 1.6); S.sfx('chat'); } });
        for (;;) { const u = S.use(L); u.auto = () => { S.used = L[q0]; }; const e = yield u; if (!e) continue; if (e.q) { S.sfx('good'); S.fx('rise', e.x, e.y, { c: 'gold', n: 12 }); break; } S.sfx('chat'); w.say(pick(['No, no. That is the goose.', 'Put it back! It will talk all night!', 'That one was settled. It will not admit it.']), 2.2); S.shake(3); S.drop(e); L.splice(L.indexOf(e), 1); } S.unloop(lp); S.goal(); for (const e of L) S.drop(e); };
      const LINE = [[w, '"Page two of three." Then there are two more. Somebody has torn it up. ...It is her handwriting.'], [w, '"The plaintiff says that the bench was hers. The defendant says that they had always shared it." Oh, no. Oh, I think I know what this is.']];
      for (let k = Math.min(S.cp, 2); k < 3; k++) { yield* go(k, 3); if (k < 2) { S.save(k + 1, ...P(-11.4, 0)); yield* C.say(...LINE[k]); W.warpTo(h, ...P(-11.4, 0)); } }
      S.cut(true); S.music('reunion'); const j = C.who('ct_judge', 'Judge Dormer', 11, 0.4, { d: 3 }); C.prop('fm_stool', 8.4, 1.6, {}); W.warpTo(h, ...P(3.4, 0.4)); w.at(...P(2.2, 1.6)); S.cam(...P(6.4, 0), 900); j.walk(...P(6, 0.2), 1.6); yield S.sec(2.4);
      yield* C.talk(j, 'You have found it. ...Read it to me. I have not got my glasses. (They are on her nose.)', w, '"Case number one. Ottoline Dormer v. Wilfred Dormer. About a bench." ...You were the plaintiff. And the judge.', j, 'There was nobody else! It was a very small court! ...It was OUR bench. In the park. And then we fell out, about nothing, I do not even know, about a sandwich. And he said, "Well, you had better decide whose it is, then. You are the judge." And I could not. I could see both sides. I could see BOTH SIDES.');
      const b = C.who('ct_wait', 'Somebody Who Is Waiting', 10.6, 0.4, { d: 3 }); b.walk(...P(8, 0.2), 1.4); yield S.sec(1.8); yield* C.talk('', 'Somebody has come up the ladder. He has got a hat in his hand, and a number. It is number one.', b, 'They said downstairs that it was my turn.', j, '...Wilfred. You have got OLD.', b, 'You said that it would only take a moment, Otti.');
      const a = yield* choose(w, '(She whispers.) They are both looking at you. I think that they would like it to be somebody else who decides. Just this once.', [['"Would you like some tea?"', '(They both say, at the same time:) "With three sugars."', ''], ['"The bench belongs to whoever is waiting."', '(The judge picks up her gavel. She looks at it. She taps with it, once, very lightly, on his shoulder.) "So ordered."', '']]);
      S.ending = a ? 'bench' : 'tea'; j.emote(2); b.emote(2); S.sfx('chime'); yield* C.talk('', a ? 'All the way along the attic, eleven thousand files stop whispering. It is as though somebody had opened a window. Somebody had.' : 'There are only two cups. The clerk goes to find a third one, and a fourth, and is gone for a good while, and blows her nose out on the stairs.'); S.sfx('good'); yield S.sec(1.2);
    } },
};
