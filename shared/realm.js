// What players build between themselves: street stalls, and Starfall Keep, which one guild holds at a time.
import { ITEMS } from './items.js';
import { MOBS } from './monsters.js';
import { mobXp } from './formulas.js';
import { count, guildAll, guildOnline, tellLook, unmount, endWork } from './systems.js';

const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k), dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
const int = (v, lo, hi) => { v = Math.floor(Number(v)); return Number.isFinite(v) ? Math.max(lo, Math.min(hi, v)) : lo; };
const pick = (l) => l[Math.floor(Math.random() * l.length)];

// ---- stalls. Goods stay in the seller's bag; every sale checks that they are still there.
export const STALL_SLOTS = 12, STALL_MAX = 99999999;
export const wares = (p) => p.shop.items.map((o) => { const it = o.u ? p.gear(o.u) : null, n = o.u ? (it ? 1 : 0) : Math.min(o.n, p.count(o.id)); return { ...(it ? { id: it.id, u: it.u, r: it.r || 0, c: it.c || [] } : { id: o.id }), n, p: o.p }; });
export function closeShop(p, why) { if (!p.shop) return; for (const q of p.shop.eyes) q.send({ t: 'vend', s: 'gone' }); p.shop = null; p.setSit(false); tellLook(p); p.send({ t: 'vend', s: 'off', m: why || '' }); }
const showShop = (p, q) => q.send({ t: 'vend', s: 'view', id: p.id, n: p.c.name, title: p.shop.title, items: wares(p) });
const tellShop = (p) => { p.send({ t: 'vend', s: 'on', title: p.shop.title, items: wares(p), got: p.shop.got }); for (const q of [...p.shop.eyes]) if (q.gone || q.z !== p.z || dist(p, q) > 9) p.shop.eyes.delete(q); else showShop(p, q); };

// ---- Starfall Keep
export const KEEP = { spot: [29.5, 29.5], truce: 900, first: 900, every: 2400, raid: 260, waves: 4 };
const ORDER = 'order', guildOf = (w) => w.meta.keep && w.meta.guilds[w.meta.keep.g];
export const keepOwner = (w) => { const g = guildOf(w); return g ? { name: g.name, tag: g.tag } : { name: 'The Ashen Order', tag: '' }; };
export const keepMods = (p) => (p.guild && p.w.meta.keep && p.w.meta.keep.g === p.guild.id ? [{ xpp: 6, dropp: 6 }] : []);
const sideOf = (p) => (p.guild ? p.guild.id : '');
// may a hurt b? null means the ordinary rules decide
export function keepHostile(a, b) {
  const own = (e) => (e.k === 's' ? e.owner : e), pa = own(a), pb = own(b);
  if (a.k === 'm' && b.k === 'm') return !!(a.side && b.side && a.side !== b.side); if (!a.z.keep) return null;
  if (b.k === 'm' && b.side && pa.k === 'p') { if (pa.guild && pa.guild.id === b.side) return false; if (b.stone) return !!pa.guild && a.z.w.now >= a.z.keep.truce; return null; }
  if (a.k === 'm' && a.side && pb.k === 'p') return !(pb.guild && pb.guild.id === a.side);
  if (pa.k === 'p' && pb.k === 'p') return pa !== pb && !!pa.guild && !!pb.guild && pa.guild !== pb.guild && !b.hidden && !(pa.party && pa.party === pb.party); return null;
}
export const stoneNote = (p, t) => (sideOf(p) && sideOf(p) === t.side ? 'This is your Heartstone. Keep it whole.' : !p.guild ? 'Only a guild can claim the Heartstone.' : p.z.keep && p.w.now < p.z.keep.truce ? `A truce holds for ${Math.ceil((p.z.keep.truce - p.w.now) / 60)} more minutes.` : '');

export function setupKeep(w) { const z = w.zones.keep; if (!z) return; w.keep = z.keep = { truce: 0, next: w.now + KEEP.first, raid: null }; if (w.meta.keep && !guildOf(w)) w.meta.keep = null; garrison(w); }
function garrison(w) {
  const z = w.zones.keep, g = guildOf(w), side = g ? g.id : ORDER, tag = g ? g.tag : '*', lvl = 38 + (g ? g.lv * 2 : 0); for (const m of [...z.mobs]) if (m.side && !m.raid) z.remove(m, 1); z.respawn = z.respawn.filter((r) => !MOBS[r.id].hid);
  const add = (id, x, y, extra) => { const m = z.spawnMob(id, x, y, { lvl, side, tag, ...extra }); return m; }; z.keep.stone = add('heartstone', ...KEEP.spot, { stone: true, once: true, d: 1 });
  for (const [x, y] of [[26, 26], [32, 26], [26, 32], [32, 32], [29, 41], [30, 17], [17, 29], [41, 30], [22, 40], [37, 40]]) add('keepguard', x + 0.5, y + 0.5, { post: true });
}
export function guardBack(w, m) { if (w.zones.keep !== m.z || !m.post) return false; const side = m.side; m.z.later.push({ t: w.now + 75, f: () => { const g = guildOf(w); if ((g ? g.id : ORDER) === side) m.z.spawnMob('keepguard', m.hx, m.hy, { lvl: m.level, side, tag: m.tag, post: true }); } }); return true; }
export function keepState(w, p) { const K = w.keep, g = guildOf(w), k = w.meta.keep; return { t: 'keep', own: keepOwner(w), mine: g && p.guild === g ? 1 : 0, truce: Math.max(0, Math.round(K.truce - w.now)), next: g ? Math.max(0, Math.round(K.next - w.now)) : 0, raid: K.raid ? { w: K.raid.wave, n: K.raid.alive.size, ms: Math.max(0, (K.raid.until - w.now) * 1000) } : null, trib: g && p.guild === g && (k.trib || {})[p.c.name] !== day() ? 1 : 0, log: w.meta.keepLog || [] }; }
const day = () => Math.floor(Date.now() / 864e5);
export const tellKeep = (w) => { for (const p of w.zones.keep.players) p.send(keepState(w, p)); };
const chronicle = (w, m) => { w.meta.keepLog = [{ m, d: Date.now() }, ...(w.meta.keepLog || [])].slice(0, 8); w.metaDirty = true; };

export function breakStone(w, m, killer) {
  const z = m.z, p = killer && killer.k === 'p' ? killer : null, old = keepOwner(w), g = p && p.guild; m.dead = true; z.at(m.x, m.y, { t: 'fx', k: 'stone', i: m.id, b: 0, x: m.x, y: m.y, r: 7 }); for (const e of [...z.mobs]) if (e.raid) z.remove(e, 1); w.keep.raid = null;
  if (g) {
    w.meta.keep = { g: g.id, since: Date.now(), trib: {} }; w.keep.truce = w.now + KEEP.truce; w.keep.next = w.now + KEEP.first; g.xp += 60; chronicle(w, `${g.name} took the Keep from ${old.name}.`); w.all({ t: 'sys', c: 'boss', m: `The Heartstone is broken! ${g.name} has taken Starfall Keep from ${old.name}.` });
    for (const q of guildOnline(w, g)) if (q.z === z && !q.dead) { count(q, 'keepWins'); q.give({ id: 'banner', n: 6 }); q.send({ t: 'got', it: 'banner', n: 6 }); q.gain(mobXp(Math.min(50, q.c.level)) * 20, mobXp(Math.min(50, q.c.level)) * 16); q.bag(); }
  } else { w.meta.keep = null; w.keep.truce = w.now + 60; chronicle(w, `The Ashen Order took the Keep back from ${old.name}.`); w.all({ t: 'sys', c: 'boss', m: `Starfall Keep has fallen. The Ashen Order took it back from ${old.name}.` }); }
  w.metaDirty = true; for (const q of w.players.values()) if (q.guild) q.recompute(true); garrison(w); tellKeep(w);
}
export function openRaid(w) {
  const z = w.zones.keep, g = guildOf(w); if (!g || w.keep.raid) return; w.keep.raid = { wave: 0, alive: new Set(), until: w.now + KEEP.raid, pause: w.now + 25 }; guildAll(w, g, 'The Ashen Order marches on Starfall Keep! Open the Guild window to answer the call.', 'warn'); w.all({ t: 'sys', c: 'boss', m: `The Ashen Order marches on Starfall Keep, held by ${g.name}.` }); tellKeep(w); return z;
}
export function tickKeep(w, now) { // once a second
  const K = w.keep, z = w.zones.keep, g = guildOf(w); if (!K) return; if (w.meta.keep && !g) { chronicle(w, 'The Keep stood empty. The Ashen Order moved in.'); w.meta.keep = null; garrison(w); tellKeep(w); }
  if (!g) return; const r = K.raid; if (!r) { if (now >= K.next) { if (guildOnline(w, g).some((p) => !p.bot)) openRaid(w); else K.next = now + 300; } return; }
  if (now > r.until) { const held = !r.alive.size || z.players.size === 0 || r.wave < KEEP.waves; for (const m of r.alive) z.remove(m, 1); return endRaid(w, held || K.stone.hp > 0); }
  if (!z.players.size) return; for (const m of [...r.alive]) if (m.dead || !z.mobs.has(m)) r.alive.delete(m); else if (!m.tgt || m.tgt.dead || m.tgt.gone) { m.tgt = K.stone; m.back = false; }
  if (r.alive.size || now < r.pause) return; if (r.wave >= KEEP.waves) return endRaid(w, true); r.wave++; r.pause = now + 6; const L = Math.max(30, Math.min(66, Math.round([...z.players].reduce((s, p) => s + p.c.level, 0) / z.players.size))), n = 3 + r.wave + z.players.size * 2;
  for (let i = 0; i < n; i++) { const gate = [[29.5, 46], [29.5, 12], [12, 29.5], [46, 29.5]][(i + r.wave) % (r.wave > 2 ? 4 : 2)], [x, y] = z.freeSpot(gate[0], gate[1], 2.5), last = r.wave === KEEP.waves && i === 0, m = z.spawnMob(last ? pick(['streetronin', 'dunechief', 'mirrorknight']) : pick(['raider', 'dunechief', 'domehunter', 'pyromancer', 'voidacolyte', 'streetronin']), x, y, { lvl: L, side: ORDER, tag: '*', raid: true, once: true, loot: true }); if (last) { m.hp = m.hpMax *= 6; m.atk *= 1.3; m.M = { ...m.M, name: 'Ashen Captain' }; } m.tgt = K.stone; r.alive.add(m); }
  z.at(...KEEP.spot, { t: 'fx', k: 'horn', i: 0, b: 0, x: KEEP.spot[0], y: KEEP.spot[1] }); tellKeep(w);
}
function endRaid(w, held) {
  const z = w.zones.keep, g = guildOf(w); w.keep.raid = null; w.keep.next = w.now + KEEP.every; if (held && g) { const S = w.keep.stone; S.hp = S.hpMax; z.near(S, { t: 'hp', i: S.id, hp: S.hp }); chronicle(w, `${g.name} held the walls.`); w.all({ t: 'sys', c: 'boss', m: `${g.name} held Starfall Keep against the Ashen Order.` }); g.xp += 80; for (const p of guildOnline(w, g)) if (p.z === z) { count(p, 'keepHolds'); p.give({ id: 'banner', n: 4 }); p.send({ t: 'got', it: 'banner', n: 4 }); p.gain(mobXp(Math.min(60, p.c.level)) * 16, mobXp(Math.min(60, p.c.level)) * 13); p.bag(); } } tellKeep(w);
}
const toKeep = (p) => { const [x, y] = p.w.zones.keep.freeSpot(29.5, 49, 1.2); p.enter('keep', x, y); };

// what somebody behind a stall may still do
export const STALL_OK = new Set(['vend', 'chat', 'emote', 'hot', 'stat', 'party', 'guild', 'title', 'board', 'keep', 'equip', 'unequip', 'card', 'pet']);
export const OPS3 = {
  vend(p, m) {
    const w = p.w; if (m.a === 'close') return closeShop(p, 'Your stall is closed.');
    if (m.a === 'open') {
      if (p.trade || p.dead) return; if (!p.z.def.safe) return p.note('Open your stall in a town.', 'warn'); if (p.z.m.npcs.some((n) => Math.hypot(n.x + 0.5 - p.x, n.y + 0.5 - p.y) < 2) || p.z.m.portals.some((g) => Math.hypot(g.x + 0.5 - p.x, g.y + 0.5 - p.y) < 3)) return p.note('Not right in front of someone else. Step aside a little.', 'warn'); for (const q of p.z.players) if (q !== p && q.shop && dist(p, q) < 1.4) return p.note('There is a stall here already. Step aside a little.', 'warn');
      const items = [], seen = new Set(); for (const o of (Array.isArray(m.items) ? m.items : []).slice(0, STALL_SLOTS)) { if (!o || typeof o !== 'object') continue; const price = int(o.p, 1, STALL_MAX); if (o.u) { const it = p.gear(String(o.u)); if (!it || ITEMS[it.id].bound || seen.has(it.u)) continue; seen.add(it.u); items.push({ u: it.u, id: it.id, n: 1, p: price }); } else if (has(ITEMS, o.i) && p.count(o.i) && !seen.has(o.i)) { seen.add(o.i); items.push({ id: o.i, n: int(o.n, 1, p.count(o.i)), p: price }); } }
      if (!items.length) return p.note('Put something on the stall first.', 'warn'); const title = String(m.title || '').replace(/[\u0000-\u001f\u007f]/g, '').trim().slice(0, 32) || `${p.c.name}'s stall`; unmount(p); endWork(p); w.halt(p); p.tgt = null; p.intent = null; p.d = 1; p.shop = { title, items, got: 0, eyes: new Set() }; p.setSit(true); tellLook(p); return tellShop(p);
    }
    const q = p.z.ents.get(m.id); if (!q || q.k !== 'p' || !q.shop || q === p) return p.send({ t: 'vend', s: 'gone' });
    if (m.a === 'view') { if (dist(p, q) > 5) return p.note('Walk a little closer.', 'info'); q.shop.eyes.add(p); return showShop(q, p); } if (m.a === 'leave') return void q.shop.eyes.delete(p); if (m.a !== 'buy' || p.shop || p.trade) return;
    if (dist(p, q) > 6) return p.note('Walk a little closer.', 'info'); const k = int(m.k, 0, STALL_SLOTS - 1), o = q.shop.items[k], v = wares(q)[k]; if (!o || !v || v.id !== m.i || v.p !== m.p) return showShop(q, p); if (v.n < 1) return p.note('Sold out.', 'warn'); const n = o.u ? 1 : int(m.n || 1, 1, v.n), cost = v.p * n; if (p.c.cr < cost) return p.note('Not enough credits.', 'warn');
    if (o.u) { if (p.c.inv.length >= 120) return p.note('Your bag is full.', 'warn'); const it = q.gear(o.u); q.c.inv.splice(q.c.inv.indexOf(it), 1); p.give(it); } else { if (!p.give({ id: o.id, n })) return p.note('Your bag is full.', 'warn'); q.take(o.id, n); } o.n -= n; p.c.cr -= cost; q.c.cr += cost; q.shop.got += cost; count(q, 'sold', n); count(q, 'stallCr', cost); q.shop.items = q.shop.items.filter((r) => r.n > 0);
    p.send({ t: 'got', it: o.id, n, buy: 1 }); q.note(`${p.c.name} bought ${ITEMS[o.id].name}${n > 1 ? ` ×${n}` : ''} for ${cost.toLocaleString('en-US')} credits.`, 'good'); p.bag(); q.bag(); w.onSave(p.snapshot()); w.onSave(q.snapshot()); tellShop(q); if (!q.shop.items.length) { showShop(q, p); closeShop(q, 'Everything is sold.'); } else if (!q.shop.eyes.has(p)) showShop(q, p);
  },
  keep(p, m) {
    const w = p.w, K = w.keep, g = guildOf(w), mine = g && p.guild === g, near = p.nearNpc((n) => n.role === 'siege'); if (m.a === 'state') return p.send(keepState(w, p)); if (p.shop) return;
    if (m.a === 'go') { if (!near && !(mine && K.raid)) return; if (p.z.inst || p.z.id === 'keep') return p.note('Not from here.', 'warn'); if (p.c.level < 25) return p.note('The Warmaster will not send you before level 25.', 'warn'); if (w.now - p.lastHit < 4) return p.note('Not in the middle of a fight.', 'warn'); toKeep(p); p.send(keepState(w, p)); }
    else if (m.a === 'tribute') { if (!near || !mine) return; const T = (w.meta.keep.trib = w.meta.keep.trib || {}); if (T[p.c.name] === day()) return p.note('You have had your share today.', 'info'); T[p.c.name] = day(); w.metaDirty = true; const cr = p.c.level * 220; p.c.cr += cr; for (const [id, n] of [['staralloy', 2], ['aetherore', 3], ['seal', 4], ['banner', 3]]) { p.give({ id, n }); p.send({ t: 'got', it: id, n }); } p.send({ t: 'got', it: 'credits', n: cr }); p.bag(); p.send(keepState(w, p)); }
  },
};
