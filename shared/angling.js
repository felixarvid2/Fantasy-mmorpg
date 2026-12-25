// Fishing, as the server does it: the bite, the fight, and the book that it all goes into. What there is to catch, and how hard it pulls, is in fish.js.
import { KINDS, WATERS, FISH_IDS, LEGENDS, biter, hooked, haul, sensible, grams, pageDone, share } from './fish.js';
import { timeOfDay, weatherAt } from './sky.js';
import { ITEMS } from './items.js';
let count = () => {}, retank = () => {}; export const useFishCount = (f) => { count = f; }, useTankView = (f) => { retank = f; };
const n0 = (v, a, b) => (Number.isFinite(v) ? Math.max(a, Math.min(b, Math.floor(v))) : a);
// { b: { kind: [how many, best in grams] }, dry: bites since the last legend, tank: [kinds] }
export function cleanFish(x) {
  const f = x.fish; if (!f || typeof f !== 'object' || Array.isArray(f)) { delete x.fish; return; } const b = {}; for (const k of FISH_IDS) { const v = f.b && f.b[k]; if (Array.isArray(v) && n0(v[0], 0, 1e6)) b[k] = [n0(v[0], 1, 1e6), n0(v[1], 1, Math.round(KINDS[k].to * 1000))]; }
  x.fish = { b, dry: n0(f.dry, 0, 200), tank: (Array.isArray(f.tank) ? f.tank : []).filter((k, i, a) => b[k] && a.indexOf(k) === i).slice(0, TANK) };
}
export const TANK = 6;
export const fishOf = (c) => (c.x2.fish = c.x2.fish || { b: {}, dry: 0, tank: [] });
export const skyNow = (z, w) => { const d = z.def.dim ? 0.9 : z.def.hour ?? timeOfDay(w.now), q = weatherAt(z.map, w.now); return { day: d > 0.24 && d < 0.79, rain: !!q && q.k === 'rain' }; };
export const nibble = (z, w, p) => biter(z.map, skyNow(z, w), p.c.x2.trade.fish[0], p.runs || 0, fishOf(p.c).dry);
// it is on the line. end(p, what) is called once, with 'land', 'snap' or 'gone'
export function hook(p, id, end, o = {}) {
  const lost = (p.lostFish || {})[id] || 0; p.reel = Object.assign(hooked(id, o.skill ?? p.c.x2.trade.fish[0], Math.min(1, lost * 0.22)), { end, last: p.w.now, sent: 0, x: o.x, y: o.y }); p.send({ t: 'fight', id, p: p.reel.p, x: o.x, y: o.y, d: p.reel.d }); if (p.z) p.z.near(p, { t: 'line', i: p.id, on: 1 });
}
export function letGo(p) { if (!p.reel) return; p.reel = null; p.send({ t: 'fight' }); if (p.z) p.z.near(p, { t: 'line', i: p.id, on: 0 }); }
const LOST = { snap: ['Snap. It has gone, and so has the hook.', 'The line sang, and then it did not.', 'Snap! Let go when it runs.'], gone: ['It swam off with the line. All of it.', 'It has gone over the edge of the world, or as good as.', 'Too far. It waved.'] };
export function tickReel(p, now) {
  const f = p.reel, dt = Math.min(0.25, now - f.last); f.last = now; if (dt <= 0) return; if (p.dead) return letGo(p); if (p.bot || f.auto) f.on = sensible(f); const run = f.run, leap = f.leap, r = haul(f, dt);
  if (r) { const end = f.end; if (r !== 'land') { p.lostFish = { ...(p.lostFish || {}), [f.id]: ((p.lostFish || {})[f.id] || 0) + 1 }; p.note(LOST[r][Math.floor(Math.random() * 3)], 'warn'); } else if (p.lostFish) delete p.lostFish[f.id]; letGo(p); return end(p, r); }
  if (now >= f.sent || (f.run && !run) || (f.leap && !leap)) { f.sent = now + 0.12; p.send({ t: 'reel', d: +f.d.toFixed(3), k: +f.t.toFixed(3), r: f.run ? 1 : 0, l: f.leap ? 1 : 0, w: f.warn ? (f.what ? 2 : 1) : 0 }); }
}
// into the book. Gives back what is worth saying about it
export function landed(p, id, g = grams(id, (p.runs || 0) * 0.05 + p.c.x2.trade.fish[0] * 0.012)) {
  const F = fishOf(p.c), K = KINDS[id], was = F.b[id], full = pageDone(F.b, K.map); F.b[id] = [(was ? was[0] : 0) + 1, Math.max(was ? was[1] : 0, g)]; if (K.legend) F.dry = 0; p.dirty = true; if (!was && F.tank.length < TANK) F.tank.push(id);
  const n = Object.keys(F.b).length, page = !full && pageDone(F.b, K.map); count(p, 'fishKinds', n, true); count(p, 'fishLegends', LEGENDS.filter((k) => F.b[k]).length, true); if (share(id, g) > 0.9) count(p, 'fishBig'); if (page) count(p, 'fishPages', Object.keys(WATERS).filter((m) => pageDone(F.b, m)).length, true);
  const gifts = [...(!was ? [['pearl', K.legend ? 4 : 1]] : K.legend ? [['pearl', 1]] : []), ...(page ? [['pearl', 3], ['clover', 1]] : [])]; for (const [i, k] of gifts) p.give({ id: i, n: k }); const m = { t: 'catch', i: p.id, id, g, first: was ? 0 : 1, best: was && g > was[1] ? 1 : 0, n: F.b[id][0], kinds: n, page: page ? K.map : '', gifts: gifts.map(([i, k]) => `${ITEMS[i].name}${k > 1 ? ` ×${k}` : ''}`) };
  p.send(m); if (p.z) p.z.near(p, { t: 'held', i: p.id, id, g }); if (K.legend && !was) p.w.all({ t: 'note', m: `${p.c.name} has landed ${K.name}!`, c: 'good' }, p); return m;
}
export const FISH_OPS = {
  haul(p, m) { if (p.reel) p.reel.on = m.on ? 1 : 0; },
  tank(p, m) { const F = fishOf(p.c), k = m.id; if (!Object.prototype.hasOwnProperty.call(F.b, k)) return; const i = F.tank.indexOf(k); if (i >= 0) F.tank.splice(i, 1); else if (F.tank.length < TANK) F.tank.push(k); else return p.note('The tank is full. Take one out first.', 'warn'); p.dirty = true; if (p.z && p.z.home === p) retank(p.z); },
};
