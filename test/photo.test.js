import test from 'node:test';
import assert from 'node:assert/strict';
import { ROUNDS, SIT, START, answers, wrong } from '../shared/tales/photo.js';
test('every picture can be taken, in few enough ways that it takes some thought', () => { ROUNDS.forEach((R, k) => { const n = answers(k).length; assert.ok(n >= 1 && n <= 6, `${k}: ${n}`); assert.ok(R.every((r) => SIT[r[0]] && r[1].length < 80)); }); });
test('nobody is content to begin with, and what was right for one picture is never right for the next', () => { assert.ok(wrong(0, START).length >= 3); for (let k = 0; k < 2; k++) for (const a of answers(k)) assert.ok(wrong(k + 1, a).length, `${k}`); });
