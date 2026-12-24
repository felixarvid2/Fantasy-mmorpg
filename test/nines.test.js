import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { DECKABLE, RIVALS, STARTER, beats, capOf, lay, legal, rivalDeck, sides, starsOf, think } from '../shared/nines.js';

const mk = (w, name = 'Niner') => { const p = w.join(newChar({ name, line: 'strider', sex: 'f', hair: 0, dye: 0 }), () => {}); p.recv({ t: 'dev', lv: 30 }); return p; };
const got = (p, t) => { p.w.tick(0.05); p.flush(); const l = p.log.filter((m) => m.t === t); return l; };
const spy = (w, name) => { const log = [], p = w.join(newChar({ name, line: 'strider', sex: 'f', hair: 0, dye: 0 }), (s) => { for (const m of [].concat(typeof s === 'string' ? JSON.parse(s) : s)) log.push(m); }); p.recv({ t: 'dev', lv: 30 }); p.log = log; return p; };

test('every monster is a card with fair sides', () => {
  assert.ok(DECKABLE.length > 140); for (const k of DECKABLE) { const s = sides(k), n = starsOf(k), t = s.reduce((a, q) => a + q, 0); assert.equal(s.length, 4); assert.ok(s.every((q) => q >= 1 && q <= 10), k); assert.ok(t >= 11 + n * 2 && t <= 28, `${k} ${t}`); assert.deepEqual(s, sides(k)); }
  assert.ok(legal(STARTER.slice(0, 5), 12)); assert.ok(!legal(['glimmop', 'glimmop', 'buzzbit', 'sporeling', 'dewtoad'])); assert.ok(!legal(['constructor', 'moonhare', 'buzzbit', 'sporeling', 'dewtoad']));
});
test('the higher side turns the lower one, and elements settle a tie', () => {
  const T = Array(9).fill(''), B = Array(9).fill(null), low = DECKABLE.find((k) => sides(k)[3] <= 2), high = DECKABLE.find((k) => sides(k)[1] >= 7); B[5] = [low, 1]; const [N, won] = lay(B, T, 4, high, 0); assert.deepEqual(won, [5]); assert.equal(N[5][1], 0); assert.equal(B[5][1], 1, 'the old board is left alone');
  assert.deepEqual(lay(B.map((q, i) => (i === 3 ? [low, 1] : null)), T, 2, high, 0)[1], [], 'the edge of the board is an edge'); assert.ok(beats('frost', 'fire') && !beats('fire', 'frost') && !beats('fire', 'fire'));
});
test('fourteen people play, and each has a full hand', () => { assert.equal(Object.keys(RIVALS).length, 14); for (const id in RIVALS) for (let i = 0; i < 20; i++) { const d = rivalDeck(id); assert.equal(d.length, 5, id); assert.ok(legal(d, 99), id); } });
test('a game with the captain: played, paid, and a card to take home', () => {
  const w = new World({ dev: true }), p = spy(w, 'Niner'), n = w.zones.haven.m.npcs.find((q) => q.id === 'captain'); p.enter('haven', n.x + 1.5, n.y + 1.5); let wins = 0;
  for (let g = 0; g < 14 && !wins; g++) { p.recv({ t: 'nines', a: 'sit', k: 'captain' }); const M = p.nines; assert.ok(M, 'no table'); for (let i = 0; i < 900 && !M.over; i++) { w.tick(0.1); if (M.turn === 0 && !M.over) { const [h, q] = think(M, 0, 3); p.recv({ t: 'nines', a: 'lay', h, i: q }); } } assert.ok(M.over, 'never ended'); if (M.res === 0) { wins++; const cr = p.c.cr; assert.ok(cr > 0); const k = M.pick[0]; if (k) { p.recv({ t: 'nines', a: 'pick', k }); assert.ok(p.c.x2.nines.own[k]); p.recv({ t: 'nines', a: 'pick', k: M.foe.deck[1] }); } } p.recv({ t: 'nines', a: 'up' }); assert.equal(p.nines, null); }
  assert.ok(wins, 'could not beat the captain in fourteen games'); assert.equal(p.c.x2.nines.won.captain, 1); assert.equal(capOf(p.c.x2.nines), 12);
});
test('nonsense at the table changes nothing', () => {
  const w = new World({ dev: true }), p = spy(w, 'Niner'), n = w.zones.haven.m.npcs.find((q) => q.id === 'captain'); p.enter('haven', n.x + 1.5, n.y + 1.5); for (const m of [{ a: 'lay', h: 0, i: 0 }, { a: 'pick', k: 'sandmaw' }, { a: 'up' }, { a: 'yes' }, { a: 'ask', n: 'nobody' }, { a: 'sit', k: 'constructor' }, { a: 'sit', k: 'sleeper' }, { a: 'deck', d: ['sandmaw', 'moonhare', 'buzzbit', 'sporeling', 'dewtoad'] }, { a: 'deck', d: 5 }, {}]) p.recv({ t: 'nines', ...m }); assert.ok(!p.nines); assert.ok(!p.c.x2.nines.own.sandmaw);
  p.recv({ t: 'nines', a: 'sit', k: 'captain' }); const M = p.nines; for (const m of [{ h: -1, i: 0 }, { h: 9, i: 0 }, { h: 0, i: 9 }, { h: 'x', i: null }, { h: 0.5, i: 1e9 }]) p.recv({ t: 'nines', a: 'lay', ...m }); assert.ok(M.n <= 1); p.enter('meadow'); w.tick(0.1);
});
test('two players, and one of them stands up', () => {
  const w = new World({ dev: true }), a = spy(w, 'Anna'), b = spy(w, 'Bert'); a.enter('haven', 30.5, 36.5); b.enter('haven', 31.5, 36.5); a.recv({ t: 'nines', a: 'ask', n: 'Bert' }); assert.equal(got(b, 'ninv').length, 1); b.recv({ t: 'nines', a: 'yes' }); const M = a.nines; assert.ok(M && b.nines === M);
  for (let i = 0; i < 700 && !M.over; i++) { w.tick(0.1); const p = M.P[M.turn]; if (!M.over && p) { const [h, q] = think(M, M.turn, 1); p.recv({ t: 'nines', a: 'lay', h, i: q }); } } assert.ok(M.over); assert.equal(a.c.x2.nines.w + b.c.x2.nines.w, 1); assert.equal(got(a, 'nines').filter((m) => m.a === 'table').some((m) => m.th), false, 'the other hand is a secret');
  for (let i = 0; i < 40; i++) w.tick(0.1); a.recv({ t: 'nines', a: 'ask', n: 'Bert' }); b.recv({ t: 'nines', a: 'yes' }); assert.ok(a.nines && a.nines !== M); b.recv({ t: 'nines', a: 'up' }); assert.equal(a.nines, null); assert.equal(b.nines, null);
});
