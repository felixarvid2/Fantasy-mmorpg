import test from 'node:test'; import assert from 'node:assert/strict'; import { Pace } from '../shared/pace.js';
const run = (P, fps, s) => { let hit = 0; for (let i = 0; i < fps * s; i++) if (P.frame(1 / fps)) hit++; return hit; };
test('smooth play is left alone', () => { assert.equal(run(new Pace(), 60, 120), 0); assert.equal(run(new Pace(), 30, 120), 0); });
test('steady slowness is noticed', () => { const P = new Pace(); assert.equal(run(P, 18, 10), 0, 'not at once'); assert.equal(run(P, 18, 5), 1); });
test('hiccups and hidden tabs do not count', () => { const P = new Pace(); let n = 0; for (let k = 0; k < 20; k++) { n += run(P, 15, 6); n += run(P, 60, 4); } for (let k = 0; k < 20; k++) { n += run(P, 15, 9); n += +P.frame(3); } assert.equal(n, 0); });
