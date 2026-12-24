import test from 'node:test'; import assert from 'node:assert/strict';
import { SONGS, fits, compose, clash } from '../client/js/score.js';
import { MAPS } from '../shared/maps.js'; import { TALES } from '../shared/tales/index.js'; import { TUNED, opening, tuneFor } from '../shared/tales/tunes.js';
test('every bar of every song adds up, and every note is one that can be played', () => {
  for (const [k, S] of Object.entries(SONGS)) { assert.deepEqual(fits(S), [], k); for (const c of [compose(S), clash(S)]) for (const n of c.notes) { assert.ok(n.t >= 0 && n.d > 0 && n.v > 0 && n.v < 1.2, k); if (n.p !== 'drum') assert.ok(n.m >= 20 && n.m <= 108, `${k} ${n.p} ${n.m}`); assert.ok(n.p === 'drum' || S[n.p], `${k} has nobody to play ${n.p}`); } }
});
test('every area and every tale asks for a song that exists', () => {
  for (const [k, M] of Object.entries(MAPS)) assert.ok(SONGS[M.music], `map ${k}: ${M.music}`);
  for (const [k, T] of Object.entries(TALES)) for (const m of [opening(k, T.music), ...[...String(T.run).matchAll(/S\.music\('([a-z]+)'\)/g)].map((x) => tuneFor(k, x[1]))]) assert.ok(m === 'none' || m === undefined || SONGS[m], `tale ${k}: ${m}`);
  for (const k in TUNED) assert.ok(TALES[k], `no such tale: ${k}`);
});
