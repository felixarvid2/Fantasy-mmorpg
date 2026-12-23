import test from 'node:test';
import assert from 'node:assert/strict';
import { World, newChar } from '../shared/world.js';
import { FURN, HOME, STYLES, piece, fits, STATUES } from '../shared/home.js';
import { MAPS, buildMap } from '../shared/maps.js';
import { readFileSync } from 'node:fs';

const hero = (w, name, o = {}) => { const c = Object.assign(newChar({ name, line: 'vanguard', sex: 'f', hair: 0, dye: 0 }), { level: 30, cr: 1e6 }, o), out = [], p = w.join(c, (m) => { for (const q of Array.isArray(m) ? m : [m]) out.push(q); }); p.sent = out; return p; };
const run = (w, s) => { for (let i = 0; i < s * 10; i++) w.tick(0.1); };
const near = (p, w, id) => { const n = p.z.m.npcs.find((q) => q.id === id); [p.x, p.y] = p.z.freeSpot(n.x + 0.5, n.y + 0.5, 2.5); };
const rent = (w, p) => { p.enter('haven', 30, 34); near(p, w, 'steward'); p.recv({ t: 'home', a: 'deed' }); return p.z; };

test('every piece of furniture and every room has art', () => {
  const art = JSON.parse(readFileSync(new URL('../client/assets/world/props.json', import.meta.url))); for (const k in FURN) assert.ok(art[k], k); assert.ok(art.fu_plinth); assert.ok(STATUES.length > 12);
  for (const [m] of STYLES) { const M = buildMap(m); assert.equal(MAPS[m].inst, true); assert.equal(M.free.length, 121); for (const q of M.props) assert.ok(art[q.k], q.k); }
});
test('renting, furnishing, moving and saving a cabin', () => {
  const w = new World(), p = hero(w, 'Tenant'); const z = rent(w, p), h = p.c.x2.home; assert.ok(z.home === p && h, 'inside the new cabin'); assert.equal(p.c.cr, 1e6 - HOME.price);
  p.recv({ t: 'home', a: 'buy', k: 'fu_sofa' }); assert.equal(h.own.fu_sofa, 1); const n = h.f.length; p.recv({ t: 'home', a: 'put', k: 'fu_sofa', x: 12, y: 12, f: 0 }); assert.equal(h.f.length, n + 1); assert.ok(z.m.block[12 * 24 + 12] && z.m.block[13 * 24 + 12], 'two tiles taken');
  p.recv({ t: 'home', a: 'put', k: 'fu_sofa', x: 8, y: 12, f: 0 }); assert.equal(h.f.length, n + 1, 'only one was bought'); p.recv({ t: 'home', a: 'buy', k: 'fu_chair' }); p.recv({ t: 'home', a: 'put', k: 'fu_chair', x: 12, y: 13, f: 0 }); assert.equal(h.f.length, n + 1, 'no overlap'); p.recv({ t: 'home', a: 'put', k: 'fu_chair', x: 15, y: 6, f: 0 }); assert.equal(h.f.length, n + 1, 'the door stays free');
  const sofa = [...z.ents.values()].find((e) => e.s === 'fu_sofa'); [p.x, p.y] = [13.6, 13]; p.recv({ t: 'home', a: 'use', id: sofa.id }); assert.ok(p.sit); p.recv({ t: 'move', x: 14, y: 14 }); run(w, 2); assert.ok(!p.sit && p.x > 13.5, 'and gets up again');
  p.recv({ t: 'home', a: 'take', id: sofa.id }); assert.equal(h.f.length, n); assert.ok(!z.m.block[12 * 24 + 12]); p.recv({ t: 'home', a: 'style', n: 2 }); assert.equal(p.z.map, 'cabin_c'); assert.ok(p.z.home === p); run(w, 1); assert.ok(p.z.home === p);
  p.recv({ t: 'move', x: 15.5, y: 6.2 }); run(w, 5); assert.equal(p.z.id, 'haven', 'walking out through the door'); run(w, 0.5); assert.ok(!Object.keys(w.zones).some((k) => k.startsWith('home#')), 'empty rooms are cleared away');
});
test('beds, chests and kitchens work, and only at home', () => {
  const w = new World(), p = hero(w, 'Sleeper'), z = rent(w, p), bed = [...z.ents.values()].find((e) => e.s === 'fu_bed'); p.hp = 5; [p.x, p.y] = z.freeSpot(bed.x, bed.y, 2); p.recv({ t: 'home', a: 'use', id: bed.id }); assert.equal(p.hp, p.hpMax); assert.equal(p.D.xpp, 8);
  p.give({ id: 'potion_s', n: 5 }); p.recv({ t: 'store', d: 'in', i: 'potion_s', n: 5 }); assert.equal(p.c.store.length, 0); p.recv({ t: 'home', a: 'buy', k: 'fu_chest' }); p.recv({ t: 'home', a: 'put', k: 'fu_chest', x: 11, y: 6, f: 1 }); [p.x, p.y] = [11.5, 7.6]; p.recv({ t: 'store', d: 'in', i: 'potion_s', n: 5 }); assert.equal(p.c.store.length, 1);
  p.snapshot(); assert.equal(p.c.map, 'haven');
});
test('guests need an open door or a party, and strangers cannot rearrange', () => {
  const w = new World(), a = hero(w, 'Host'), b = hero(w, 'Guest'); rent(w, a); b.enter('haven', 30, 34); b.recv({ t: 'home', a: 'visit', n: 'Host' }); assert.equal(b.z.id, 'haven'); a.recv({ t: 'home', a: 'open', v: 1 }); b.recv({ t: 'home', a: 'visit', n: 'Host' }); assert.equal(b.z, a.z);
  const n = a.c.x2.home.f.length, e = [...a.z.ents.values()].find((q) => q.hf != null); b.recv({ t: 'home', a: 'take', id: e.id }); assert.equal(a.c.x2.home.f.length, n); assert.equal(a.c.x2.cnt.visits, 1);
  a.recv({ t: 'home', a: 'leave' }); run(w, 0.5); assert.equal(b.z.home, a, 'guests may stay a while'); a.recv({ t: 'home', a: 'go' }); assert.equal(a.z, b.z); w.leave(a); run(w, 1.5); assert.equal(b.z.id, 'haven', 'sent out when the owner logs off');
});
test('statues are earned, and broken saves are repaired', () => {
  const w = new World(), p = hero(w, 'Boaster'); rent(w, p); const k = `st:${STATUES[0]}`; p.recv({ t: 'home', a: 'buy', k }); assert.ok(!p.c.x2.home.own[k]); p.c.x2.kb[STATUES[0]] = 1; p.recv({ t: 'home', a: 'buy', k }); assert.equal(p.c.x2.home.own[k], 1); p.recv({ t: 'home', a: 'put', k, x: 9, y: 9, f: 0 }); assert.ok([...p.z.ents.values()].some((e) => e.fg === STATUES[0]));
  for (const bad of ['constructor', '__proto__', 'st:slime', 'st:', null, 5]) assert.equal(piece(bad), null);
  const q = hero(new World(), 'Mess', { x2: { home: { st: 99, own: { nope: 3, fu_bed: -4 }, f: [['nope', 1, 1, 0], ['fu_bed', 7, 7, 0], ['fu_bed', 7, 7, 0], 5, ['fu_bed', 99, 0, 0]] } } }), h = q.c.x2.home; assert.equal(h.f.length, 1); assert.equal(h.own.nope, undefined); assert.ok(h.st < STYLES.length); assert.ok(!fits(h.f, 'fu_chair', 7, 8, 0));
});
