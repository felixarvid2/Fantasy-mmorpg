// A village of one's own, on an island that is not on the map because nobody lives there. Yet.
// In the save: x2.vil = { n: which name, h: { who: which piece of ground }, in: { who: 1 once they have really moved in }, d: the day the table was last cleared }
import { buildMap, walkable, findPath } from './maps.js';
import { TALES } from './tales/index.js';
import { gardenAdd, tickGarden } from './garden.js';
import { FOLK, FOLK_IDS, PLOTS, NAMES, SQUARE, MID, islandMap, hearts, settled, yard } from './tales/island.js';

export { FOLK, FOLK_IDS, PLOTS, NAMES, TRAITS, RINGS, hearts, settled, islandMap, crowd } from './tales/island.js';
const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k), int = (v) => (Number.isInteger(v) ? v : -1), today = () => Math.floor(Date.now() / 864e5), pick = (a) => a[Math.floor(Math.random() * a.length)];
export const ISLAND = { lv: 10, move: 2 };
export const built = (v) => (v ? FOLK_IDS.filter((k) => v.h[k] != null) : []);
// what the next house costs: a little more timber for each one that stands there already
export const priceOf = (v, id) => ({ wood: 3 + Math.floor(built(v).length * 0.72), cr: FOLK[id].lv * 60 });
export const wantsTimber = (c) => !!(c.x2 && c.x2.vil) && settled(c.x2.vil).length < 12;
export const tableFull = (c) => !!c.x2.vil && settled(c.x2.vil).length > 0 && c.x2.vil.d !== today();
export function cleanVillage(x) { // saves can come from anywhere
  const v = x.vil; if (!v) return; if (typeof v !== 'object' || Array.isArray(v)) { delete x.vil; return; } const h = {}, took = new Set(), o = v.h && typeof v.h === 'object' ? v.h : {}, was = v.in && typeof v.in === 'object' ? v.in : {}; for (const k of FOLK_IDS) if (has(o, k) && Number.isInteger(o[k]) && o[k] >= 0 && o[k] < PLOTS.length && !took.has(o[k])) { h[k] = o[k]; took.add(o[k]); }
  x.vil = { n: Number.isInteger(v.n) && v.n >= 0 && v.n < NAMES.length ? v.n : 0, h, in: Object.fromEntries(FOLK_IDS.filter((k) => h[k] != null && has(was, k)).map((k) => [k, 1])), d: Number.isInteger(v.d) ? v.d : 0 };
}

// ---- what everybody leaves on the long table in the morning. It gets better the more they like it here
const T = (l) => (l < 14 ? 0 : l < 30 ? 1 : l < 46 ? 2 : 3);
export const GIFTS = {
  baker: (l, h) => [['potion_s', 'potion_m', 'potion_l', 'potion_x'][T(l)], 2 + h, 'Buns. They are still warm. They heal most things.'], corm: (l, h) => [['fs_minnow', 'fs_koi', 'fs_eel', 'fs_moon'][T(l)], h, 'Caught it. Looked at it. Did not like its face.'], twins: (l, h) => ['ration', h > 2 ? 2 : 1, 'Two packed lunches. They are identical. Do not tell either of them.'],
  nock: (l, h) => ['beacon', h, 'FOUND ON PATROL. IT WAS BLINKING. SO WAS I.'], thrum: (l, h) => ['stim', h > 2 ? 2 : 1, 'It is what I have before breakfast. It is why I am like this.'], quell: (l, h) => (l < 40 ? ['runeshard', 2 * h, 'These fell. I saw all of them do it.'] : ['starcore', h > 2 ? 2 : 1, 'It fell. I saw it do it.']),
  koll: (l, h) => [h > 2 ? 'staralloy' : 'aetherore', 1, 'Left over from a ladle.'], marrow: (l, h) => ['runeshard', 1 + 2 * h, 'I found them in the wall, dear. I am often in the wall.'], tansy: (l, h) => [['hb_sun', 'hb_sun', 'hb_glow', 'hb_dream'][T(l)], h, 'I had to use a saw.'],
  oren: (l, h) => (h > 1 ? ['tonic', 1, '(A bottle, and a note: "Shake before reading.")'] : ['ether_m', 2, '(A bottle. It has got a shelf mark.)']), dollop: (l, h) => [['f_minnow', 'f_koi', 'f_eel', 'f_dream'][T(l)], h > 2 ? 2 : 1, 'blup.'], brisk: (l, h) => (h > 1 ? ['clover', 1, 'Picked at four thousand feet. Do not ask what it was growing on.'] : ['blinkchip', 2, 'Ballast. You are welcome to it.']),
};
const MAYOR = ['Meh.', 'Meeeh.', '(It chews. It thinks about you. It chews.)', '(It has got a bit of a form in its beard.)', '(It looks at you the way that one looks at somebody who has not got an appointment.)', '(It is standing on something. When it sees that you want to see what it is, it stands on it harder.)', 'Mh.'];

// ---- the place itself: one for everybody who has got one, for as long as somebody is there
const state = (p) => p.c.x2.vil;
const thing = (z, s, x, y, use, on, o = {}) => { const e = z.add({ id: z.w.nextId(), k: 'g', st1: 1, vi: 1, s, x: SQUARE[0] + x, y: SQUARE[1] + y, use, on, ...o }); z.m.block[(e.y | 0) * z.m.n + (e.x | 0)] = 1; return e; };
function furnish(z) { // everything that is not part of the ground
  for (const e of [...z.ents.values()]) if (e.k === 'n' || e.vi) z.remove(e); const p = z.vil, v = state(p), n = settled(v).length; z.m = islandMap(buildMap('village'), v);
  for (const q of z.m.npcs) z.add({ id: z.w.nextId(), k: 'n', npc: q, x: q.x + 0.5, y: q.y + 0.5, d: q.d });
  thing(z, 'vi_board', -4.4, 3.4, 'Read', (q) => q.send({ t: 'vil', open: 1 }), { label: 'the notice board' }); if (n > 3) thing(z, 'vi_table', 1.4, 5.6, 'Sit down and eat', (q) => supper(q), { label: 'the long table' }); if (tableFull(p.c)) z.gift = thing(z, 'vi_parcel', n > 3 ? -0.8 : 1.6, n > 3 ? 5.3 : 4.4, 'See what they have left', (q) => clearTable(q), { label: 'something from everybody', glow: 'gold' });
  if (v.in && v.in.dollop) { const [a, b] = PLOTS[v.h.dollop]; z.add({ id: z.w.nextId(), k: 'n', actor: 1, vi: 1, st: {}, hp: 1, hpMax: 1, mob: 'vl_dollop', name: 'Mrs. Dollop', x: SQUARE[0] + a + 2.4, y: SQUARE[1] + b + 1, d: 1, speed: 1, use: 'Talk', on: (q) => q.send({ t: 'vil', who: 'dollop' }) }); }
  gardenAdd(z, SQUARE, () => z.w.nextId());
  z.goat = z.add({ id: z.w.nextId(), k: 'n', actor: 1, vi: 1, st: {}, hp: 1, hpMax: 1, mob: 'vl_goat', name: 'The Mayor', x: SQUARE[0] + 2, y: SQUARE[1] - 2, d: 1, speed: 1.5, use: 'Talk', on: (q) => { z.w.halt(z.goat); q.send({ t: 'vil', say: pick(MAYOR), i: z.goat.id }); } });
}
const redo = (p) => { const z = p.z; furnish(z); for (const q of [...z.players]) q.enter(z, ...z.freeSpot(q.x, q.y, 1.5)); };
function place(w, p) { const id = `vil#${p.c.name}`; let z = w.zones[id]; if (!z) { z = w.addInstance(id, 'village', true); z.vil = p; furnish(z); } else if (z.vil !== p) { z.vil = p; furnish(z); } return z; }
export const tellVillage = (p, o) => p.send({ t: 'vil', v: state(p) || null, ...o });
export function goVillage(p, at) { const z = place(p.w, p); if (!p.z.inst) p.homeBack = { map: p.z.map, x: p.x, y: p.y }; p.enter(z, ...z.freeSpot(...(at || [MID[0] + 18.5, MID[1] + 0.5]), 1)); }
const goBack = (p) => { const b = p.homeBack || { map: 'haven', x: 30.5, y: 36.5 }; p.enter(b.map, b.x, b.y); };
export function tickVillages(w) { // once a second
  for (const id in w.zones) if (id.startsWith('vil#')) { const z = w.zones[id]; for (const q of [...z.players]) if (q.x > MID[0] + 23.4 && !q.dead) goBack(q); if (!z.players.size) { w.dropInstance(z); continue; } if (w.players.get(z.vil.c.name.toLowerCase()) !== z.vil) { for (const q of [...z.players]) goBack(q); continue; }
    tickGarden(z); const g = z.goat; if (g.path) w.step(g, 1); else if (Math.random() < 0.14) { const a = SQUARE[0] + (Math.random() - 0.5) * 14, b = SQUARE[1] + (Math.random() - 0.5) * 12; if (walkable(z.m, a, b)) w.walk(g, findPath(z.m, g.x, g.y, a, b, 900)); } }
}
function clearTable(p) {
  const v = state(p), c = p.c; if (p.z.vil !== p || !tableFull(c)) return; v.d = today(); const L = []; for (const k of settled(v)) { const [id, n, m] = GIFTS[k](c.level, Math.max(1, hearts(v, k).n)); if (!n) continue; if (p.give({ id, n })) { p.send({ t: 'got', it: id, n }); L.push([k, id, n, m]); } } p.bag(); tally(p, 'morning'); if (p.z.gift) { const e = p.z.gift; p.z.gift = null; p.z.m.block[(e.y | 0) * p.z.m.n + (e.x | 0)] = 0; p.z.remove(e); } tellVillage(p, { gifts: L });
}
function supper(p) { const n = settled(state(p.z.vil)).length; p.hp = p.hpMax; p.sp = p.D.spMax; p.meHp(); p.buff('table', 1800, { dropp: n, xpp: Math.ceil(n / 2) }); p.z.near(p, { t: 'fx', k: 'mend', i: p.id, b: p.id, x: p.x, y: p.y }); p.note(`You sit down. Somebody passes you something. (+${n}% finds and +${Math.ceil(n / 2)}% experience for half an hour)`, 'good'); }

// ---- the plays
export function villageOpen(p, id) {
  const c = p.c, v = state(p), T0 = TALES[id], done = !!(c.x2.tale && c.x2.tale[id]); if (!T0 || !T0.vl) return false; if (p.w.dev && p.anyVillage) return true;
  if (id === 'vl_deed') { if (v) return false; if (!p.nearNpc((n) => n.role === 'registrar')) return false; if (c.level < ISLAND.lv) { p.note(`Clementine Halfpenny does not take anybody across before level ${ISLAND.lv}. It is the boat. It is nervous.`, 'warn'); return false; } return true; }
  if (!v || p.z.vil !== p) return false; const N = T0.vl, S = settled(v); if (N.folk) return v.h[N.folk] != null; if (done) return true; if (c.level < T0.lv) { p.note(`This one is for level ${T0.lv}.`, 'warn'); return false; } return (!N.need || N.need.every((k) => S.includes(k))) && S.length >= (N.n || 0);
}
// what can be played now, for the board: the ones that nobody has seen the end of
export const waiting = (c) => { const v = c.x2.vil, t = c.x2.tale || {}, S = settled(v); return v ? Object.keys(TALES).filter((k) => { const N = TALES[k].vl; return N && k !== 'vl_deed' && !t[k] && (N.folk ? v.h[N.folk] != null : (!N.need || N.need.every((q) => S.includes(q))) && S.length >= (N.n || 0)); }) : []; };
export function villagePaid(p, id, end, first, S, count) { // a play has been seen to its end
  const c = p.c, N = TALES[id].vl; if (id === 'vl_deed') { if (!c.x2.vil) c.x2.vil = { n: Math.max(0, S.pick || 0), h: {}, in: {}, d: today() }; p.give({ id: 'timber', n: 3 }); p.send({ t: 'got', it: 'timber', n: 3 }); p.homeBack = p.stageBack || { map: 'haven', x: 30.5, y: 36.5 }; p.stageBack = { ...p.homeBack, vil: [MID[0] + 16.5, MID[1] + 0.5] }; }
  const v = c.x2.vil; if (N.folk && v && v.h[N.folk] != null) { if (!v.in[N.folk]) v.in[N.folk] = 1; if (p.stageBack && p.stageBack.vil) p.stageBack.vil = yard(v.h[N.folk]); } if (!first) return; const l = c.level, k = id === 'vl_fair' ? 7 : N.folk ? 1.8 : 1.5, z = Math.min(l, TALES[id].lv + 14); p.gain(z * z * 14 * k * p.w.xpRate, z * z * 11 * k * p.w.xpRate); const cr = Math.round(z * 60 * k); c.cr += cr; p.send({ t: 'got', it: 'credits', n: cr }); if (!N.folk && id !== 'vl_deed' && wantsTimber(c)) { p.give({ id: 'timber', n: 3 }); p.send({ t: 'got', it: 'timber', n: 3 }); } count(p, 'folk', settled(v).length, true); joy(p); if (id === 'vl_fair') count(p, 'fair', 1, true);
}
const joy = (p) => { const v = state(p); if (v) tally(p, 'joy', settled(v).reduce((a, k) => a + hearts(v, k).n, 0), true); }; // how many hearts there are on the island, at the most
let start = () => {}, tally = () => {}; export const useStart = (f, g) => { start = f; tally = g; };
export const VILLAGE_OPS = {
  vil(p, m) {
    const w = p.w, c = p.c, v = state(p), mine = p.z.vil === p, calm = () => !(p.dead || p.lock || w.now - p.lastHit < 4) || (p.note('Not in the middle of a fight.', 'warn'), false); if (p.z.stage) return; if (m.a === 'state') return tellVillage(p); if (p.trade || p.shop) return p.note('Finish your trade first.', 'warn');
    if (m.a === 'go') { if (!v) return p.note('Clementine Halfpenny, by the south road in Haven, knows of an island.', 'info'); if (p.z.vil || !calm()) return; if (!(p.z.def.safe || p.z.home)) return p.note('Go to a town first. The boat does not come out here.', 'warn'); goVillage(p); return; }
    if (m.a === 'leave') return void (p.z.vil && !p.dead && goBack(p)); if (!v || !mine || !calm()) return;
    if (m.a === 'name') { const n = int(m.n); if (n < 0 || n >= NAMES.length || n === v.n) return; v.n = n; redo(p); return tellVillage(p); }
    const id = typeof m.id === 'string' && has(FOLK, m.id) ? m.id : null, at = int(m.p); if (!id) return;
    if (m.a === 'build') {
      if (v.h[id] != null || at < 0 || at >= PLOTS.length || Object.values(v.h).includes(at)) return; const F = FOLK[id], q = priceOf(v, id); if (c.level < F.lv) return p.note(`${F.n} has not written to you yet. That will be at level ${F.lv}.`, 'warn'); if (p.count('timber') < q.wood) return p.note(`The house needs ${q.wood} pieces of good timber. You have got ${p.count('timber')}.`, 'warn'); if (c.cr < q.cr) return p.note('Not enough credits.', 'warn');
      p.take('timber', q.wood); c.cr -= q.cr; v.h[id] = at; furnish(p.z); p.me(); p.bag(); tellVillage(p); return void start(p, `vl_${id}`);
    }
    if (m.a === 'move') { if (v.h[id] == null || at < 0 || at >= PLOTS.length || v.h[id] === at) return; if (p.count('timber') < ISLAND.move && settled(v).length < 12) return p.note(`Moving a house takes ${ISLAND.move} pieces of good timber, for rolling it on.`, 'warn'); if (settled(v).length < 12) p.take('timber', ISLAND.move); const other = FOLK_IDS.find((k) => v.h[k] === at); if (other) v.h[other] = v.h[id]; v.h[id] = at; p.bag(); redo(p); joy(p); return tellVillage(p); }
  },
};
