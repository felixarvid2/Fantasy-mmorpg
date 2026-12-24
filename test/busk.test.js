import test from 'node:test'; import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js'; import { barsOf, chordsFor, clean, INSTRUMENTS, lengthOf, roleOf, sheetOf, songOf } from '../shared/busk.js'; import { compose, SONGS } from '../shared/score.js';
const mk = (w, name, line = 'minstrel') => { const p = w.join(newChar({ name, line, sex: 'f', hair: 0, dye: 0 }), () => {}); p.recv({ t: 'dev', lv: 20 }); p.enter('haven', 30.5, 36.5); return p; };
const run = (w, s) => { for (let i = 0; i < s * 10; i++) w.tick(0.1); };
test('a sheet is cleaned, cut into bars and given chords', () => {
  assert.equal(clean('5-3 <b>|| A!\n7'), '5-3 b|A 7'); assert.deepEqual(barsOf('5-3-|5-A-1', 8), ['5-3-5-A-', '1.......']); assert.equal(chordsFor(['1-3-5-3-', '4-6-A-6-', '7-5-2-5-', '1-------']), '1451'.replace('45', '45')); assert.equal(sheetOf({ s: 'x'.repeat(999), b: 9999, m: '__proto__' }).b, 180); assert.equal(sheetOf({ m: '__proto__' }).m, 'bright');
  const S = songOf({ id: '', o: sheetOf({ s: '1-3-5-3-4-6-A-6-' }) }), c = compose(S); assert.ok(c.notes.length > 20); for (const n of c.notes) if (n.p !== 'drum') assert.ok(n.m > 20 && n.m < 109);
});
test('playing a song: heard by those nearby, tips from the town, and it ends by itself', () => {
  const w = new World({ dev: true }); w.arrivals = false; const a = mk(w, 'Anna'), b = mk(w, 'Berit', 'vanguard'); run(w, 1); const out = []; b.raw = (m) => out.push(...[].concat(typeof m === 'string' ? JSON.parse(m) : m)); a.recv({ t: 'music', a: 'play', id: 'field' }); run(w, 1); b.flush(); assert.ok(a.gig); const seen = JSON.stringify(out); assert.ok(seen.includes('"gig"'), seen.slice(0, 300));
  const cr = a.c.cr; run(w, 20); assert.ok(a.c.cr > cr, 'no tips'); run(w, lengthOf({ id: 'field' })); assert.equal(a.gig, null); assert.equal(a.c.x2.cnt.gigs, 1); a.recv({ t: 'music', a: 'play', o: { s: '5-3-5-A-7-5-2---', b: 170 } }); assert.ok(a.gig); a.recv({ t: 'move', x: 34, y: 38 }); a.x += 2; run(w, 2); assert.equal(a.gig, null);
});
test('a party is a band, and nobody can buy, play or send what they should not', () => {
  const w = new World({ dev: true }); w.arrivals = false; const a = mk(w, 'Anna'), b = mk(w, 'Berit'); a.recv({ t: 'party', a: 'invite', n: 'Berit' }); b.recv({ t: 'party', a: 'accept' }); run(w, 1); b.c.cr = 5000; b.recv({ t: 'music', a: 'buy', k: 'drums' }); assert.equal(b.c.cr, 1000); a.recv({ t: 'music', a: 'band', id: 'coast' }); assert.equal(a.gig.r, 'lead'); assert.equal(b.gig.r, 'drum'); assert.equal(b.gig.n, 2);
  b.recv({ t: 'music', a: 'buy', k: 'piano' }); assert.ok(!b.c.x2.mus.own.includes('piano')); b.recv({ t: 'music', a: 'use', k: 'piano' }); assert.equal(b.c.x2.mus.k, 'drums'); for (const m of [{ a: 'play', id: 'constructor' }, { a: 'live', n: 'x' }, { a: 'live', n: [[1e9, 'q'], null, 4] }, { a: 'keep', o: null }, { a: 'play', o: { s: '....' } }, {}]) b.recv({ t: 'music', ...m }); run(w, 1);
  for (const k in INSTRUMENTS) for (const i of [-1, 0, 1, 2, 3]) assert.ok(roleOf(k, i)); for (const k in SONGS) assert.ok(lengthOf({ id: k }) > 15);
});
