// Everybody who can say something has a portrait, and it knows where its own mouth is.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { moodOf } from '../client/js/mood.js';

const at = (p) => new URL(`../client/assets/${p}`, import.meta.url), I = JSON.parse(readFileSync(at('faces/index.json'))), names = (d) => readdirSync(at(d)).filter((f) => f.endsWith('.json') && !/^(hats|mounts|arms)/.test(f)).map((f) => f.slice(0, -5));
const size = (f) => { const b = readFileSync(at(`faces/${f}.png`)); return [b.readUInt32BE(16), b.readUInt32BE(20)]; };

test('everybody has a face, and so does every form of a hero', () => {
  assert.deepEqual(names('npcs').filter((n) => !I[n]), []);
  assert.deepEqual(names('monsters').filter((n) => !I[n]), []);
  assert.deepEqual(names('heroes').map((n) => n.replace(/_([mf])$/, ':$1')).filter((n) => !I[n]), []);
});
test('faces lie inside their picture and patches inside the face', () => {
  const S = {}; for (const [n, [f, R]] of Object.entries(I)) { const [W, H] = (S[f] = S[f] || size(f)); for (const [k, q] of Object.entries(R)) { if (k === 'brow' || k === 'm') continue; const [x, y, w, h, X, Y] = q; assert.ok(x >= 0 && y >= 0 && x + w <= W && y + h <= H, `${n} ${k}`); assert.ok(X >= 0 && Y >= 0 && X + w <= 104 && Y + h <= 112, `${n} ${k} in the frame`); } assert.ok(R[0], n); }
});
test('a face follows what is said', () => {
  for (const [s, m] of [['How DARE you! Get out of my kitchen, thief!', 'cross'], ['Thank you. That was kind.', 'glad'], ['...She never came back.', 'sad'], ['What?! It is ALIVE!', 'shock'], ['The gate is north of here.', 'calm'], ['', 'calm'], [undefined, 'calm']]) assert.equal(moodOf(s), m, s);
});
