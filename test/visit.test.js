// Friends in one another's worlds, without the wires: two ends in one room.
import test from 'node:test'; import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js'; import { packHero } from '../shared/carry.js'; import { Door, Line, Trip, EDITION_KEY } from '../shared/visit.js';
const hero = (name, o = {}) => ({ ...newChar({ name, line: 'novice', sex: 'f', hair: 1, dye: 0 }), ...o }), nap = (ms = 5) => new Promise((r) => { setTimeout(r, ms); });
function pair(w, o = {}) { // -> { door, trip, seen, kept }
  const seen = [], kept = [], R = {}; const a = { send: (t) => R.trip.take(t), close: () => { if (R.trip) R.trip.line.close(); } }, b = { send: (t) => R.door.take(t), close: () => { if (R.door) R.door.line.close(); } };
  R.door = new Door(w, a, { World, taken: (n) => n === 'Taken', ...o }); R.trip = new Trip(b, { on: (m) => seen.push(m), keep: (c) => kept.push(c), over: (why) => { R.over = why; } }); return Object.assign(R, { seen, kept });
}
test('long things go through in pieces, and nothing goes on for ever', () => {
  const got = [], out = []; const L = new Line({ send: (t) => out.push(t), close() {} }, (m) => got.push(m)); const big = { t: 'x', s: 'å'.repeat(50000) }; L.send(big); assert.ok(out.length > 3 && out.every((t) => t.length <= 14001)); out.forEach((t) => L.take(t)); assert.deepEqual(got, [big]);
  L.take('.not json'); L.take('.[1]'); L.take('.7'); assert.equal(got.length, 1); let shut = 0; const M = new Line({ send() {}, close: () => { shut = 1; } }, () => {}, 1000); for (let i = 0; i < 20; i++) M.take(`+${'a'.repeat(100)}`); assert.equal(shut, 1);
});
test('a friend comes in, plays, and goes home with what they got', async () => {
  const w = new World({ unhurried: true }), host = w.join(hero('Hosta'), () => {}), t = pair(w, { beside: () => [host.z.id, host.x, host.y] }), c = hero('Friend', { map: 'meadow', cr: 40 }); t.trip.go('Friend', await packHero(c)); await nap(60);
  assert.equal(t.over, undefined); assert.ok(t.seen.some((m) => m.t === 'enter')); const p = w.players.get('friend'); assert.equal(p.z, host.z); assert.ok(Math.hypot(p.x - host.x, p.y - host.y) < 3); for (const q of w.players.values()) q.flush(); w.tick(0.1); for (const q of w.players.values()) q.flush(); assert.ok(t.seen.some((m) => m.t === 'b'));
  t.trip.send({ t: 'chat', c: 'say', m: 'hello' }); p.c.cr += 500; p.give({ id: 'potion_s', n: 3 }); for (let i = 0; i < 100; i++) t.door.tick(0.1); assert.equal(t.kept.at(-1).cr, 540); p.c.cr += 60; t.trip.send({ t: 'logout' }); assert.equal(t.over, ''); assert.equal(t.kept.at(-1).cr, 600); assert.ok(!w.players.has('friend')); assert.equal(w.players.size, 1);
});
test('who does not fit is told why', async () => {
  const w = new World({ unhurried: true }); let t = pair(w); t.trip.go('Taken', await packHero(hero('Taken'))); await nap(60); assert.match(t.over, /somebody called Taken/); t = pair(w); t.trip.go('Nobody', 'HOLLOWSTAR1.abc.'); await nap(20); assert.match(t.over, /changed on the way/);
  t = pair(w); t.trip.line.send({ t: 'hello', v: '1.2.3', hero: await packHero(hero('Older')) }); await nap(20); assert.match(t.over, /same edition/); assert.equal(w.players.size, 0); assert.match(EDITION_KEY, /^\d+\.\d+\.\d+\.\d+$/);
  t = pair(w); t.door.take('.{"t":"dev","lv":80}'); t.door.take('.{"t":"move","x":3,"y":3}'); assert.equal(w.players.size, 0); t.trip.end('');
});
test('when the line breaks, nobody is left standing about', async () => {
  const w = new World({ unhurried: true }), t = pair(w); t.trip.go('Lost', await packHero(hero('Lost'))); await nap(60); assert.ok(w.players.has('lost')); for (let i = 0; i < 260; i++) t.door.tick(0.1); assert.ok(!w.players.has('lost')); assert.match(t.over, /gone quiet/);
  const u = pair(w); u.trip.go('Other', await packHero(hero('Other'))); await nap(60); const kept = u.kept.length; u.trip.hear({ t: 'keep', c: hero('Somebody') }); u.trip.hear({ t: 'keep', c: { name: 'Other' } }); assert.equal(u.kept.length, kept); u.door.sendHome(); assert.match(u.over, /home again/); await nap(450);
});
