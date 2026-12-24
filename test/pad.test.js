// Keys that can be moved, and a gamepad that finds its way about.
import test from 'node:test';
import assert from 'node:assert/strict';
import { KEY_IDS, FIXED, logical, moveKey, setKeys, whereIs } from '../client/js/keys.js';
import { PAD_SLOTS, nearestTo, padGame, padSlot } from '../client/js/pad.js';
const sound = () => { setKeys({}); return KEY_IDS.every((k) => logical(k) === k); }, whole = () => assert.equal(new Set(KEY_IDS.map(whereIs)).size, KEY_IDS.length, 'one key each');

test('a key that is moved onto another changes places with it, and nothing is ever lost', () => {
  assert.ok(sound()); assert.equal(new Set(KEY_IDS).size, KEY_IDS.length); moveKey('KeyQ', 'KeyW'); assert.equal(logical('KeyW'), 'KeyQ'); assert.equal(logical('KeyQ'), 'KeyW'); whole();
  moveKey('KeyQ', 'Numpad1'); assert.equal(logical('Numpad1'), 'KeyQ'); assert.equal(logical('KeyW'), '', 'nobody lives there now'); assert.equal(logical('KeyQ'), 'KeyW'); whole(); moveKey('KeyZ', 'KeyW'); assert.equal(logical('KeyW'), 'KeyZ'); assert.equal(logical('KeyZ'), ''); whole();
  let r = 7; const rnd = (n) => { r = (r * 16807) % 2147483647; return r % n; }, all = [...KEY_IDS, 'Numpad1', 'Numpad2', 'F5', 'Slash']; for (let i = 0; i < 400; i++) { const id = KEY_IDS[rnd(KEY_IDS.length)], to = all[rnd(all.length)]; const m = moveKey(id, to); assert.equal(logical(to), id); assert.deepEqual(setKeys(m), m, 'and it is the same when it has been kept'); whole(); } assert.ok(sound());
});
test('what is kept can be nonsense', () => { for (const m of [null, 5, { KeyQ: 5 }, { nobody: 'KeyA' }, { KeyQ: 'KeyW' }, { KeyQ: 'Enter' }, { KeyA: 'KeyB', KeyB: 'KeyB' }]) { setKeys(m); whole(); } for (const k of FIXED) { sound(); assert.equal(moveKey('KeyQ', k), null); assert.equal(logical(k), k); } sound(); });
test('every slot has buttons of its own', () => { const all = Array.from({ length: 18 }, (_, i) => padSlot(i).join()); assert.equal(new Set(all).size, 18); assert.equal(PAD_SLOTS.length, 8); });
test('the cross goes to what lies that way', () => {
  const R = (n, l, t, w = 40, hh = 20) => ({ n, r: { left: l, top: t, right: l + w, bottom: t + hh } }), L = [R('right', 60, 0), R('far', 200, 0), R('below', 0, 40), R('corner', 60, 40), R('wide', 0, 80, 300)], me = R('me', 0, 0).r, go = (r, x, y) => nearestTo(r, L, x, y)?.n;
  assert.equal(go(me, 1, 0), 'right'); assert.equal(go(me, 0, 1), 'below'); assert.equal(go(me, -1, 0), undefined); assert.equal(go(L[1].r, 0, 1), 'wide'); assert.equal(go(L[2].r, 0, 1), 'wide'); assert.equal(go(L[3].r, 0, -1), 'right');
});
test('a skill for the ground lands on the foe, or a few steps ahead, and never in a wall', () => {
  const foe = { i: 9, x: 7, y: 5 }, g = { ents: new Map([[9, foe]]), target: 9, foes: () => [foe], my: { x: 5, y: 5, d: 1 }, padWay: null, r: { m: { n: 20, block: new Uint8Array(400) } } }; assert.deepEqual(padGame.padSpot.call(g, {}), [7, 5]); const on = padGame.padSpot.call({ ...g, foes: () => [] }, {}); assert.ok(Math.abs(Math.hypot(on[0] - 5, on[1] - 5) - 3) < 0.01); const b = padGame.padSpot.call({ ...g, padWay: [1, 1] }, { blink: 1 }); assert.ok(b[0] > 9 && Math.abs(b[1] - 5) < 0.01, 'the way the stick points');
  g.r.m.block.fill(1); assert.deepEqual(padGame.padSpot.call({ ...g, foes: () => [] }, {}), [5, 5]);
});
