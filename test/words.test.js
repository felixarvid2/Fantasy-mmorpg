// The Word Shop: every sentence that can be written works, nobody writes what they may not, and the smallest word gets through the street.
import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { SKILLS } from '../shared/skills.js';
import { beginTale } from '../shared/stage.js';
import { findPath } from '../shared/maps.js';
import { shut } from '../shared/tales/wordshop.js';
import { MOST, SHAPES, STUFF, WORDS, WORD_IDS, cleanWords, inkAt, inkOfSpell, mayWrite, owns, readSpell, spellId, spellOf } from '../shared/words.js';
const hero = (lv, line = 'vanguard', tier = 1) => { const w = new World({ dev: true }), out = [], p = w.join(newChar({ name: 'Knop', line, sex: 'f', hair: 1, dye: 0 }), (m) => { for (const q of [].concat(typeof m === 'string' ? JSON.parse(m) : m)) out.push(q); }); p.c.level = lv; p.c.tier = tier; p.recompute(true); p.hp = p.hpMax; p.sp = p.D.spMax; return { w, p, out }; };
const all = (c) => { for (const k of WORD_IDS) { const u = WORDS[k].u; if (u) c.x2.cnt[u[0]] = Math.max(c.x2.cnt[u[0]] || 0, u[1]); } c.x2.tale.onlynot = { on: 1 }; };
const some = (n, r = Math.random) => { const out = []; for (let i = 0; i < n; i++) { const s = Object.keys(SHAPES)[Math.floor(r() * 9)], e = Object.keys(STUFF)[Math.floor(r() * 7)], w = []; for (let j = 0; j < 9; j++) { const k = WORD_IDS[Math.floor(r() * WORD_IDS.length)]; if (!w.includes(k) && readSpell(spellId({ s, e, w: [...w, k] }))) w.push(k); } out.push(spellId({ s, e, w })); } return out; };
test('every word fits somewhere, and every sentence reads', () => {
  const used = new Set(); for (const id of some(3000)) { const s = SKILLS[id]; assert.ok(s, id); assert.equal(s.id, id); assert.ok(s.name.length < 44 && s.desc.length < 330 && !/undefined|NaN|,,|\s\s/.test(s.name + s.desc + JSON.stringify(s)), s.name + s.desc); assert.ok(s.cd >= 3 && s.sp[0] > 0); readSpell(id).w.forEach((k) => used.add(k)); } assert.equal(used.size, WORD_IDS.length);
  for (const id of ['own', 'own.', 'own.dart.fire', 'own.dart.fire.very-very', 'own.dart.fire.rude-very', 'own.dart.fire.rude-here', 'own.mend.fire.rude', 'own.__proto__.fire.', 'own.dart.constructor.', 'own.dart.fire.toString', `own.dart.fire.${'very-'.repeat(40)}`, 'constructor']) if (id !== 'constructor') assert.equal(SKILLS[id], undefined, id); assert.equal(Object.keys(SKILLS).some((k) => k.startsWith('own')), false); assert.ok(MOST === 6);
});
test('pages, ink and words have to be your own', () => {
  const { w, p } = hero(12), say = (o) => { w.tick(1); p.recv({ t: 'wd', ...o }); }, x = () => p.c.x2.wd; say({ a: 'write', i: 0, k: 'own.dart.fire.very' }); assert.equal(x().s[0], 'own.dart.fire.very'); assert.ok(p.c.hot.includes('own.dart.fire.very')); assert.ok(owns(p.c, 'own.dart.fire.very'));
  for (const o of [{ i: 1, k: 'own.dart.neutral.' }, { i: 0, k: 'own.dart.fire.very-big' }, { i: 0, k: 'own.rain.fire.very-big' }, { i: 0, k: 'own.dart.fire.stay' }, { i: 0, k: 'own.dart.void.' }, { i: 0, k: 'bash' }, { i: 0, k: 5 }, { i: '0', k: 'own.dart.neutral.' }, { i: 0.5, k: 'own.dart.neutral.' }]) { say({ a: 'write', ...o }); assert.equal(x().s[0], 'own.dart.fire.very', JSON.stringify(o)); assert.equal(x().s[1], null); }
  say({ a: 'write', i: 0, k: 'own.rain.fire.very-big-rare' }); assert.equal(x().s[0], 'own.rain.fire.very-big-rare', 'a bad word pays for a good one'); assert.ok(!p.c.hot.includes('own.dart.fire.very')); p.recv({ t: 'hot', s: ['own.dart.fire.very', 'own.rain.fire.very-big-rare'] }); assert.deepEqual(p.c.hot.slice(0, 2), [null, 'own.rain.fire.very-big-rare']);
  say({ a: 'drop', i: 0 }); assert.equal(x().s[0], null); assert.ok(!p.c.hot.some((q) => q && q.startsWith('own'))); const c = { level: 80, x2: { wd: { s: ['own.dart.fire.rude-here', 'own.dart.fire.', 7], n: -3 } } }; cleanWords(c); assert.deepEqual(c.x2.wd, { s: [null, 'own.dart.fire.', null], n: 0 }); const h = hero(80); all(h.p.c); for (const id of some(300)) assert.equal(mayWrite(h.p.c, id), inkOfSpell(readSpell(id)) <= inkAt(80));
});
const foe = (w, p, hp = 1e8) => { for (const m of [...p.z.mobs]) p.z.remove(m); const m = p.z.spawnMob('mirejelly', p.x + 2, p.y); if (m) { m.hp = m.hpMax = hp; m.D = m.D || {}; } return m; };
test('whatever is written can be said, by everybody', () => {
  for (const line of ['vanguard', 'arcanist', 'acolyte', 'gunner']) { const { w, p } = hero(80, line, 5); all(p.c); p.enter('meadow', 40, 40); w.tick(0.1); let said = 0, hurt = 0; for (const id of some(60)) { if (!mayWrite(p.c, id)) continue; p.recv({ t: 'wd', a: 'write', i: 0, k: id }); assert.equal(p.c.x2.wd.s[0], id); const m = foe(w, p); assert.ok(m, 'an enemy'); p.cds = {}; p.gcd = 0; p.hp = p.hpMax * 0.6; p.sp = p.D.spMax; p.st = {}; const was = m.hp, before = p.c.x2.cnt.wdCast || 0; p.recv({ t: 'skill', k: id, id: m.id, x: m.x, y: m.y }); for (let i = 0; i < 60; i++) { m.st = m.st || {}; w.tick(0.1); p.hp = Math.max(p.hp, p.hpMax * 0.5); } if ((p.c.x2.cnt.wdCast || 0) > before) said++; if (m.hp < was) hurt++; } assert.ok(said > 15, `${line} said ${said}`); assert.ok(hurt > 8, `${line} hurt ${hurt}`); }
});
test('onlynot: both ways, on foot, with four NOTs and no more', () => {
  for (const r of [0, 0.99]) for (const trick of ['dark', 'dog']) {
    const { w, p } = hero(20); p.c.quests.t_onlynot = [0]; const S = beginTale(p, 'onlynot', 0), go = (x, y) => w.walk(p, findPath(S.z.m, p.x, p.y, x, y, 2400)), near = (e) => Math.hypot(p.x - e.x, p.y - e.y); let last = null, i = 0, st = 0; const X = S.T.at[0];
    const plan = [['gate', 1], ['past', -8.6], ['gate', 0], ['door', 0], ['past', 0], [trick, 0], ['bridge', 1], ['past', 9.6], ['goose', 1], ['past', 14.6], ['last', 1]];
    for (; i < 6000 && !S.closed && !(S.over > w.now + 100); i++) {
      w.tick(0.1); const q = S.wait; if (!q || S.over) continue; if (q.kind === 'line' || q.kind === 'ask') { if (q !== last) { last = q; q.auto(r); } continue; } if (S.z.hold) continue;
      if (S.shy) { const { book } = S.shy; if (i % 30 === 0) st = st ? 0 : -1; if (i % 5 === 0) go(book.x + (st ? -4.4 : -1.4), book.y - 0.6); continue; } if (st < 0) st = 0;
      if (S.signs && q.kind === 'use') { const G = S.signs; if (st === 0) st = 1; const s = plan[st - 1]; if (!s) { if (i % 5 === 0) go(G.end.x, G.end.y); if (near(G.end) < 2) S.used = G.end; continue; } assert.ok(G.bag() + G.g.filter((o) => o.not).length <= 5); if (s[0] === 'past') { if (p.x > X + s[1] - 0.3) st++; else if (i % 5 === 0) go(X + s[1], S.T.at[1]); continue; } const o = G.at[s[0]]; if (!!o.not === !!s[1]) { st++; continue; } if (s[1] && !G.bag()) assert.fail(`no NOT left at ${s[0]} ${trick} ${JSON.stringify(G.g.map((o) => [o.k, o.not]))}`); if (near(o.e) < 2.4) S.used = o.e; else if (i % 5 === 0) go(st === 3 ? X + o.wall + 1.2 : o.wx, o.wy + (o.y < 0 ? 1 : -1)); }
    }
    assert.ok(S.over || S.closed, `stuck at ${st} ${plan[st - 1]} cp ${S.cp} ${JSON.stringify(S.goalMsg)} x ${(p.x - X).toFixed(1)}`); assert.ok(p.c.x2.tale.onlynot[r ? 'her' : 'on']); if (process.env.TELL) console.log('onlynot', r, trick, i / 10, 's, falls', S.fails);
  }
  assert.ok(shut({ k: 'door', not: 1 }) && !shut({ k: 'door' }) && shut({ k: 'gate' }) && !shut({ k: 'gate', not: 1 }));
});
test('a spell from the shop is no better than the ones in the book', () => { for (const t of [1, 3, 5]) { const best = some(4000).filter((id) => inkOfSpell(readSpell(id)) <= inkAt([12, 45, 80][(t - 1) / 2])).map((id) => { const s = spellOf(id), v = (q) => q[0] + q[1] * (t - 1); return s.type === 'heal' ? 0 : (v(s.mult) * (s.hits || 1) * (s.tick ? v(s.dur) / s.tick : 1) * (1 + (s.crit || 0) / 200)) / s.cd; }); const top = Math.max(...best); if (process.env.TELL) console.log('tier', t, 'best per second', top.toFixed(2)); assert.ok(top < [1.3, 2.4, 3.2][(t - 1) / 2], `${top}`); } });
