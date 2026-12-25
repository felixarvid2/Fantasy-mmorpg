// Cabins: a private room aboard the ship for every hero who pays for one. Furniture lives in the save as [piece, x, y, mirrored].
import { MOBS } from './monsters.js';
import { walkable, buildMap } from './maps.js';
import { count } from './systems.js';
import { useTankView } from './angling.js';

const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
const int = (v, lo, hi) => { v = Math.floor(Number(v)); return Number.isFinite(v) ? Math.max(lo, Math.min(hi, v)) : lo; };
export const HOME = { price: 2500, level: 8, x0: 6, y0: 6, x1: 16, y1: 16, door: [15.5, 7.4], max: 60, lv: 0 };
// id: [name, price, group, [tiles along x, tiles along y], use, blurb]
export const FURN = {
  fu_bed: ['Captain\'s Bunk', 900, 'Comfort', [1, 2], 'rest', 'Sleep here: full HP and SP, and +8% experience for 30 minutes.'], fu_sofa: ['Velvet Sofa', 700, 'Comfort', [1, 2], 'sit', 'Swallows coins and small adventurers.'], fu_sofa2: ['Moss Sofa', 700, 'Comfort', [1, 2], 'sit', 'The moss is only the colour. Probably.'],
  fu_chair: ['Reading Chair', 350, 'Comfort', [1, 1], 'sit', 'Has opinions about posture.'], fu_fire: ['Hearth', 1600, 'Comfort', [1, 1], '', 'A real fire on a real starship. The captain does not know.'],
  fu_table: ['Tea Table', 400, 'Living', [1, 1], '', 'Flowers included.'], fu_books: ['Bookcase', 650, 'Living', [1, 1], '', 'One of these books is about you.'], fu_chest: ['Iron-bound Chest', 1200, 'Living', [1, 1], 'store', 'Opens your storage at home.'], fu_kitchen: ['Galley Kitchen', 1800, 'Living', [1, 2], 'craft', 'Cook and craft at home.'],
  fu_plant: ['Deck Palm', 300, 'Living', [1, 1], '', 'Thrives on neglect.'], fu_plant2: ['Pot of Glowbells', 260, 'Living', [1, 1], '', 'They ring when nobody listens.'], fu_tank2: ['The Long Tank', 9000, 'Living', [1, 3], '', 'For what you have caught yourself. Choose the guests in the fish book. The castle is included.'], fu_tank: ['Aquarium', 2200, 'Living', [1, 2], '', 'Three fish. They have names, but will not say.'],
  fu_lamp: ['Standing Lamp', 320, 'Light', [1, 1], '', 'Warm light, tasteful tassel.'], fu_lava: ['Slow Lamp', 450, 'Light', [1, 1], '', 'Hypnotic. Do not operate machinery.'],
  fu_juke: ['Jukebox', 2600, 'Fun', [1, 1], 'tune', 'Plays every tune in the known world.'], fu_arcade: ['Slime Invaders', 2400, 'Fun', [1, 1], '', 'High score: AAA.'], fu_screen: ['Wall Screen', 2000, 'Fun', [1, 2], '', 'Three hundred channels of weather.'], fu_synth: ['Star Synth', 2100, 'Fun', [1, 2], '', 'Only the black keys are in tune.'], fu_scope: ['Telescope', 1500, 'Fun', [1, 1], '', 'Pointed at a neighbour. Purely by accident.'], fu_orrery: ['Brass Orrery', 3000, 'Fun', [1, 1], '', 'All the worlds, minus the ones that fell.'], fu_dummy: ['Training Dummy', 500, 'Fun', [1, 1], '', 'Never hits back. Never complains.'],
  fu_easel: ['Easel for a Postcard', 900, 'Living', [1, 2], 'easel', 'Put one of your own postcards on it. Every tale leaves you one when it ends.'],
  fu_twelve: ['The House, Smaller', 4000, 'Fun', [1, 1], '', 'All twelve are burning. If you put your ear to it, somebody is arguing about salt.'],
  f_ruga: ['Compass Rug', 600, 'Rugs', [1, 1], '', 'Points in all directions at once.'], f_rugb: ['Tidal Rug', 600, 'Rugs', [1, 1], '', 'Pulls slightly at full moon.'], f_rugc: ['Dream Rug', 600, 'Rugs', [1, 1], '', 'Softer than it should be.'],
};
// a statue of every boss you have beaten yourself
export const STATUES = Object.keys(MOBS).filter((k) => MOBS[k].boss && !MOBS[k].hid);
export const piece = (k) => (has(FURN, k) ? FURN[k] : typeof k === 'string' && k.startsWith('st:') && STATUES.includes(k.slice(3)) ? [`Statue: ${MOBS[k.slice(3)].name}`, 800 + MOBS[k.slice(3)].level * 60, 'Trophies', [1, 1], '', 'You were there. Now it is here.'] : null);
export const STYLES = [['cabin_a', 'Officer\'s Cabin', 0], ['cabin_b', 'Harbor Suite', 3000], ['cabin_c', 'Engine Loft', 3000], ['cabin_d', 'Dreamer\'s Den', 6000]];
export const flat = (k) => k[1] === '_';
export const tiles = (k, x, y, fl) => { const P = piece(k); let [a, b] = P[3]; if (fl) [a, b] = [b, a]; const o = []; for (let j = 0; j < b; j++) for (let i = 0; i < a; i++) o.push([x + i, y + j]); return o; };
export const spotOf = (k, x, y, fl) => { const [a, b] = piece(k)[3]; return fl ? [x + b / 2, y + a / 2] : [x + a / 2, y + b / 2]; };
// may this piece stand here? `f` is the list of placed pieces
export function fits(f, k, x, y, fl) {
  if (!piece(k)) return false; const T = tiles(k, x, y, fl); for (const [a, b] of T) if (a < HOME.x0 || b < HOME.y0 || a > HOME.x1 || b > HOME.y1 || (!flat(k) && Math.abs(a + 0.5 - HOME.door[0]) < 1 && b < HOME.y0 + 2)) return false;
  for (const q of f) if (flat(q[0]) === flat(k)) for (const [a, b] of tiles(...q)) if (T.some(([c, d]) => a === c && b === d)) return false; return true;
}
const placed = (h, k) => h.f.reduce((q, e) => q + (e[0] === k ? 1 : 0), 0);
export const spare = (h, k) => (h.own[k] || 0) - placed(h, k);
export function cleanHome(x) { // saves can come from anywhere: keep only what makes sense
  const h = x.home; if (!h) return; h.own = h.own && typeof h.own === 'object' ? h.own : {}; for (const k in h.own) if (!piece(k)) delete h.own[k]; else h.own[k] = int(h.own[k], 0, 99); h.st = int(h.st, 0, STYLES.length - 1); h.styles = Array.isArray(h.styles) ? h.styles : [0]; const f = []; for (const q of Array.isArray(h.f) ? h.f : []) if (Array.isArray(q) && q.length === 4 && fits(f, ...q) && f.length < HOME.max) f.push(q); h.f = f;
}
const roomId = (p) => `home#${p.c.name}`;
useTankView((z) => furnish(z)); // who is in the tank has changed
function furnish(z) { // rebuild furniture entities and the blocked tiles from the save
  const h = z.home.c.x2.home; const old = new Map(); for (const e of [...z.ents.values()]) if (e.hf != null) old.set(e.key, e); z.m.block.set(buildMap(z.map).block);
  h.f.forEach((q, i) => { const [k, x, y, fl] = q, [a, b] = spotOf(k, x, y, fl), st = k.startsWith('st:'); const tk = k.startsWith('fu_tank') ? ((z.home.c.x2.fish || {}).tank || []).join() : '', key = q.join() + tk, same = old.get(key); if (same) { same.hf = i; old.delete(key); } else z.add({ id: z.w.nextId(), k: 'g', key, s: st ? 'fu_plinth' : k, x: a, y: b, hf: i, fl: fl ? 1 : 0, fg: st ? k.slice(3) : 0, tk, use: piece(k)[4] }); if (!flat(k)) for (const [c, d] of tiles(...q)) z.m.block[d * z.m.n + c] = 1; });
  for (const e of old.values()) z.remove(e);
  for (const p of z.players) { p.path = null; if (!walkable(z.m, p.x, p.y)) p.w.warpTo(p, ...z.freeSpot(p.x, p.y, 2.5)); }
}
function room(w, p) {
  const id = roomId(p), h = p.c.x2.home, map = STYLES[h.st][0]; let z = w.zones[id]; if (z && z.map === map) { if (z.home !== p) { z.home = p; furnish(z); } return z; } const old = z; z = w.addInstance(id, map); z.m = { ...z.m, block: new Uint8Array(z.m.block) }; z.home = p; furnish(z);
  if (old) for (const q of [...old.players]) q.enter(z, ...z.freeSpot(q.x, q.y, 1)); return z;
}
const goIn = (p, z) => { if (!p.z.inst) p.homeBack = { map: p.z.map, x: p.x, y: p.y }; const [x, y] = z.freeSpot(HOME.door[0], HOME.door[1] + 0.4, 0.6); p.enter(z, x, y); tellHome(p); };
const goOut = (p) => { const b = p.homeBack || { map: 'haven', x: 30.5, y: 36.5 }; p.enter(b.map, b.x, b.y); tellHome(p); };
export function tellHome(p) { const h = p.c.x2.home, z = p.z; p.send({ t: 'home', h: h || null, at: z.home ? z.home.c.name : '', mine: z.home === p ? 1 : 0, open: [...p.w.players.values()].filter((q) => q !== p && !q.bot && q.c.x2 && q.c.x2.home && q.c.x2.home.open).slice(0, 30).map((q) => q.c.name) }); }
export const nearUse = (p, u) => !!p.z.home && [...p.z.ents.values()].some((e) => e.use === u && Math.hypot(e.x - p.x, e.y - p.y) < 3.5);
export function tickHomes(w) { for (const id in w.zones) if (id.startsWith('home#')) { const z = w.zones[id]; for (const q of [...z.players]) if (Math.abs(q.x - HOME.door[0]) < 0.6 && q.y < HOME.y0 + 0.75 && !q.dead) goOut(q); if (!z.players.size) w.dropInstance(z); else if (w.players.get(z.home.c.name.toLowerCase()) !== z.home) for (const q of [...z.players]) { q.note('The owner has left. The door closes behind you.', 'info'); goOut(q); } } }

export const HOME_OPS = {
  home(p, m) {
    const w = p.w, x = p.c.x2, h = x.home, mine = p.z.home === p, calm = () => !(p.dead || w.now - p.lastHit < 4) || (p.note('Not in the middle of a fight.', 'warn'), false), town = () => p.z.def.safe || !!p.z.home || !!p.z.vil || (p.note('Go to a town first. The lift does not come out here.', 'warn'), false);
    if (m.a === 'state') return tellHome(p); if (p.trade || p.shop) return p.note('Finish your trade first.', 'warn');
    if (m.a === 'deed') { if (h || !p.nearNpc((n) => n.role === 'home')) return; if (p.c.level < HOME.level) return p.note(`Cabins are let from level ${HOME.level}.`, 'warn'); if (p.c.cr < HOME.price) return p.note('Not enough credits.', 'warn'); p.c.cr -= HOME.price; x.home = { st: 0, styles: [0], open: 0, own: { fu_bed: 1, fu_lamp: 1, f_ruga: 1 }, f: [['fu_bed', 7, 6, 1], ['fu_lamp', 6, 6, 0], ['f_ruga', 11, 11, 0]] }; p.me(); count(p, 'cabin'); p.note('The key is yours. Welcome aboard.', 'good'); return goIn(p, room(w, p)); }
    if (m.a === 'go') { if (!h) return p.note('You have no cabin yet. Steward Maren Holt in Haven lets them.', 'info'); if (mine || !town() || !calm()) return; return goIn(p, room(w, p)); }
    if (m.a === 'leave') return void (p.z.home && goOut(p));
    if (m.a === 'visit') { const q = [...w.players.values()].find((e) => e.c.name === m.n && !e.gone && !e.bot); if (!q || !q.c.x2.home) return p.note('Nobody by that name has a cabin here.', 'warn'); if (!q.c.x2.home.open && !(p.party && p.party === q.party)) return p.note(`${q.c.name} is not receiving visitors.`, 'warn'); if (p.z.home === q || !town() || !calm()) return; goIn(p, room(w, q)); if (q !== p) count(q, 'visits'); if (q !== p) q.note(`${p.c.name} is visiting your cabin.`, 'info'); return; }
    if (m.a === 'use') { const e = p.z.home && p.z.ents.get(m.id); if (!e || e.hf == null || p.dead) return; if (Math.hypot(e.x - p.x, e.y - p.y) > 3) return; if (e.use === 'rest') { p.hp = p.hpMax; p.sp = p.D.spMax; p.buff('rested', 1800, { xpp: 8 }); p.z.near(p, { t: 'fx', k: 'mend', i: p.id, b: p.id, x: p.x, y: p.y }); p.meHp(); p.note('You slept like a rock on a soft planet.', 'good'); } else if (e.use === 'sit') { p.path = null; const q = e.fl ? [e.x, e.y + 0.3] : [e.x + 0.3, e.y]; if (piece(e.s)[3][1] > 1) { const side = [...p.z.players].some((o) => o !== p && o.sit && Math.hypot(o.x - e.x, o.y - e.y) < 0.6) ? -0.25 : 0.35; q[e.fl ? 0 : 1] += side; } w.warpTo(p, ...q); p.d = e.fl ? 3 : 1; // screen SW or SE
      p.setSit(false); p.setSit(true); } else if (e.use === 'tune') { p.z.tune = ((p.z.tune ?? -1) + 1) % 24; for (const q of p.z.players) q.send({ t: 'tune', n: p.z.tune }); } else if (e.use === 'store' || e.use === 'craft' || (e.use === 'easel' && mine)) p.send({ t: 'homeuse', u: e.use, i: e.id }); else if (e.use === 'easel') p.note('A postcard. You were not there, so you do not know what is so funny about it.', 'info'); return; }
    if (!h) return;
    if (m.a === 'buy') { const P = piece(m.k); if (!P) return; if (m.k === 'fu_twelve' && !x.tale.pane13) return p.note('It has got no door yet. Light the twelve windows first.', 'warn'); if (m.k.startsWith('st:') && !(x.kb[m.k.slice(3)] > 0)) return p.note('Beat it first. Then buy the statue.', 'warn'); if (p.c.cr < P[1]) return p.note('Not enough credits.', 'warn'); if ((h.own[m.k] || 0) >= 9) return p.note('Nine of those is enough for anyone.', 'warn'); p.c.cr -= P[1]; h.own[m.k] = (h.own[m.k] || 0) + 1; p.me(); return tellHome(p); }
    if (m.a === 'open') { h.open = m.v ? 1 : 0; return tellHome(p); }
    if (!mine) return p.note('Only in your own cabin.', 'warn');
    if (m.a === 'style') { const s = int(m.n, 0, STYLES.length - 1); if (s === h.st) return; if (!h.styles.includes(s)) { if (p.c.cr < STYLES[s][2]) return p.note('Not enough credits.', 'warn'); p.c.cr -= STYLES[s][2]; h.styles.push(s); p.me(); } h.st = s; room(w, p); return tellHome(p); }
    if (m.a === 'put') { const X = int(m.x, 0, 99), Y = int(m.y, 0, 99), fl = m.f ? 1 : 0; if (!piece(m.k) || spare(h, m.k) < 1) return; if (h.f.length >= HOME.max) return p.note('The floor is full.', 'warn'); if (!fits(h.f, m.k, X, Y, fl)) return p.note('It does not fit there.', 'warn'); if (!flat(m.k) && tiles(m.k, X, Y, fl).some(([a, b]) => [...p.z.players].some((q) => q !== p && Math.floor(q.x) === a && Math.floor(q.y) === b))) return p.note('Somebody is standing there.', 'warn'); h.f.push([m.k, X, Y, fl]); count(p, 'decor', h.f.length, true); furnish(p.z); return tellHome(p); }
    if (m.a === 'take') { const e = p.z.ents.get(m.id); if (!e || e.hf == null) return; const [k] = h.f.splice(e.hf, 1)[0]; furnish(p.z); p.send({ t: 'hometook', k, f: e.fl }); return tellHome(p); }
  },
};
