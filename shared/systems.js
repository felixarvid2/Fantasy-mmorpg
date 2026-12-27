// Everything around the fighting: companions, trades and crafting, champions, rifts, the Endless Spire,
// contracts, guilds, achievements. world.js calls the hooks; OPS2 holds the client messages.
import { undress } from './shape.js';
import { dawnMods } from './dawn.js';
import { chartDrop, hoardKill } from './charts.js';
import { tickWanted, wantedKill, tellWanted } from './wanted.js';
import { MOBS, MOB_IDS, ELITES } from './monsters.js';
import { fellowMods, fellowKill, useFellowCount, mood } from './fellows.js';
import { useReactCount } from './react.js'; import { useSignCount } from './signs.js'; import { useOddCount } from './odd.js';
import { ITEMS, NODES, TRADES, TRADE_CAP, tradeNeed, FISH, PETS, MOUNTS, MOUNT_SPEED, BOND_CAP, bondNeed, petMods, TOKEN_SHOP } from './items.js';
import { MAPS, findPath, walkable } from './maps.js';
import { RECIPES, craftXp } from './craft.js';
import { FEATS, FEAT } from './feats.js'; import { gleam } from './gleam.js';
import { trOf } from './classes.js';
import { makeContract, QUESTS } from './quests.js';
import { STORY_IDS, TALES, TALE_IDS } from './tales/index.js';
import { fuel } from './panes.js';
import { weatherAt } from './sky.js';
import { mobXp } from './formulas.js';
import { keepMods, tickKeep } from './realm.js';
import { press, albumMods } from './album.js';
import { tickGig, useCount } from './busk.js';
import { onCount, overKill, tellOver } from './over.js';
import { useMaps, useNineCount } from './nines.js'; import { cleanHunts } from './tales/huntkit.js'; import { cleanRump, useRumpCount } from './rumpus.js'; import { cleanKit } from './nightkitchen.js'; import { cleanStint } from './stint.js'; import { cleanTable } from './tabletop.js'; import { cleanHotel } from './hotel.js'; import { cleanShop } from './curios.js'; import { cleanLamps } from './lamps.js'; import { cleanDig } from './dig.js'; import { cleanBus } from './bus.js'; import { cleanLong } from './marble.js'; import { cleanCourt } from './court.js'; import { cleanGate } from './gate.js'; import { cleanHall } from './variety.js'; import { cleanSafari } from './safari.js'; import { useWildCount } from './tales/wild.js'; import { cleanSwap } from './swap.js'; import { useSwapCount } from './tales/swap.js'; import { cleanWords } from './words.js'; import { useWordCount } from './tales/wordshop.js'; import { cleanArgue } from './argue.js'; import { useClubCount } from './tales/club.js'; import { useHallCount } from './tales/palace.js'; import { useGateCount } from './tales/gatehouse.js'; import { useCourtCount } from './tales/courtroom.js'; import { useLongCount } from './tales/longway.js'; import { cleanFish, useFishCount, nibble, hook, letGo, tickReel, landed, fishOf } from './angling.js'; import { cleanLoot } from './burglars.js'; import { cleanYard } from './yard.js'; import { cleanSnow } from './snow.js'; import { cleanGolf } from './golf.js';
import { cleanHome, tickHomes, nearUse } from './home.js';
import { cleanVillage, tickVillages, tableFull, wantsTimber } from './village.js';
import { cleanEnvelopes } from './vault/envelope.js'; import { cleanHat, tellHat, tickHats, useHatCount } from './hatter.js'; import { cleanTalk, tellTalk, tickTalk, talkKill, talk, useTalkCount } from './talker.js'; import { cleanShip, tellShip, useSailCount } from './sail.js'; import { cleanGarden, tellGarden, useGardenCount } from './garden.js'; import { cleanRockets, tellRockets, tickRockets, laterRockets, useRocketCount } from './rockets.js';

const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y), has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
const int = (v, lo, hi) => { v = Math.floor(Number(v)); return Number.isFinite(v) ? Math.max(lo, Math.min(hi, v)) : lo; };
const pick = (l) => l[Math.floor(Math.random() * l.length)];
export const GUILD_COST = 20000, GUILD_MAX = 40, guildNeed = (l) => 400 * l * l;

// the part of a character added after launch; fills in old saves
export function ext(c) {
  const x = (c.x2 = c.x2 || {}); if (x.v2 !== 3) { x.v2 = 3; for (const k of [...STORY_IDS, ...Object.keys(QUESTS).filter((q) => q.startsWith('b_'))]) if (c.quests && c.quests[k]) c.quests[k] = QUESTS[k].goals.map(() => 0); } if (c.quests) for (let t = 1; t < 5; t++) { const q = c.quests[`evo${t}`]; if (q && c.tier <= t) { if (q[0] && c.tier === t) x.tried = t; delete c.quests[`evo${t}`]; } else if (q) q.length = 1; } /* the Oracle's old trials: the guilds count what was done */ if (!x.sk3) { x.sk3 = 1; c.skp = (c.skp || 0) + 2 * ((c.tier || 1) - 1); } /* two points more for every form since the third shelf of skills was put up, also for those who grew before that */ x.cnt = x.cnt || {}; x.kb = x.kb || {}; x.ach = x.ach || []; x.title = x.title || ''; x.pets = x.pets || []; if (x.pet == null) x.pet = -1; x.trade = x.trade || {}; for (const k in TRADES) x.trade[k] = x.trade[k] || [1, 0]; x.con = x.con || []; x.mounts = x.mounts || []; x.ride = x.ride || ''; x.spire = x.spire || 0; x.alb = x.alb || {}; x.tale = x.tale || {}; return x;
}
export const look = (p) => { const x = p.c.x2, c = p.c.equip.costume, wp = p.c.equip.weapon && ITEMS[p.c.equip.weapon.id].proc, pet = x.pets[x.pet]; return { co: c ? ITEMS[c.id].look : '', ti: x.title ? FEAT[x.title]?.title || '' : '', pe: pet ? pet.id : '', pn: pet ? pet.n : '', gd: p.guild ? p.guild.tag : '', mo: p.mount || '', wg: gleam(p.c.equip), rl: wp ? wp.el : (p.c.equip.weapon && ITEMS[p.c.equip.weapon.id].glow) || '', sh: p.shop ? p.shop.title : '', re: x.re || 0 }; };
export const tellLook = (p) => { if (p.z) p.z.near(p, { t: 'look', i: p.id, ...look(p) }); };

// ---- counters and achievements
export function count(p, k, n = 1, set = false) {
  const x = p.c.x2; x.cnt[k] = set ? Math.max(x.cnt[k] || 0, n) : (x.cnt[k] || 0) + n; if (!set) onCount(p, k, n); const v = x.cnt[k];
  for (const f of FEATS) if (f.c === k && v >= f.n && !x.ach.includes(f.id)) { x.ach.push(f.id); for (const [id, q] of f.reward) p.give(ITEMS[id].kind === 'gear' ? p.w.roll(id, 0) : { id, n: q }); p.send({ t: 'feat', id: f.id }); p.bag(); if (f.title && !p.guest) p.w.all({ t: 'sys', c: 'evo', m: `${p.c.name} earned the title "${f.title}".` }, p); p.dirty = true; }
}
function growPet(p, pet, n) { if (!pet || pet.b >= BOND_CAP) return; pet.x += n; if (pet.x < bondNeed(pet.b)) return; pet.x = 0; pet.b++; count(p, 'bond', pet.b, true); p.note(`${pet.n} trusts you more. Bond ${pet.b}.`, 'good'); p.recompute(true); p.dirty = true; p.z.near(p, { t: 'fx', k: 'love', i: p.id, b: 0, x: p.x, y: p.y }); }
useCount(count); useFishCount(count); useTalkCount(count); useNineCount(count); useLongCount(count); useCourtCount(count); useGateCount(count); useHallCount(count); useWildCount(count); useClubCount(count); useWordCount(count); useSwapCount(count); useRumpCount(count, (p, pet, n) => { growPet(p, pet, n); sendExt(p); }); useReactCount(count); useSignCount(count); useOddCount(count); useFellowCount(count); useMaps(MAPS); useGardenCount(count); useRocketCount(count); useHatCount(count); useSailCount(count);
export function tallies(p) { const t = p.c.x2.tale || {}, ids = TALE_IDS.filter((k) => t[k]); count(p, 'tales', ids.length, true); count(p, 'hunts', ids.filter((k) => TALES[k].hunt && !TALES[k].after).length, true); count(p, 'supper', t.hu_bill ? 1 : 0, true); count(p, 'crossed', Object.values(p.c.x2.hu || {}).filter((q) => q[1]).length, true); count(p, 'endings', ids.reduce((n, k) => n + TALES[k].ends.filter((e) => t[k][e[0]]).length, 0), true); count(p, 'wholeTales', ids.filter((k) => TALES[k].ends.every((e) => t[k][e[0]])).length, true); }
export function census(p) { // counters that follow from the rest of the save
  const c = p.c, x = c.x2; count(p, 'maps', c.visited.filter((k) => !MAPS[k]?.craft).length, true); count(p, 'quests', c.done.length, true); count(p, 'tier', c.tier, true); count(p, 'level', c.level, true); count(p, 'pets', x.pets.length, true); count(p, 'kinds', Object.keys(x.kb).length, true); count(p, 'bossKinds', Object.keys(x.kb).filter((k) => MOBS[k]?.boss).length, true); tallies(p);
}
export function sendExt(p) { p.dirty = false; const x = p.c.x2; x.con.forEach((c, i) => { if (!c.on && MOBS[c.mob] && p.c.level - MOBS[c.mob].level > 12 && p.c.level < 90) x.con[i] = makeContract(p.c.level); }); p.send({ t: 'ext', vil: x.vil || null, cw: x.cw || null, ...(x.hearts || x.tools || x.vault ? { vaults: { h: x.hearts || [], t: x.tools || [], d: Object.keys(x.vault || {}).filter((k) => x.vault[k].done || x.vault[k].paid) } } : {}), morn: tableFull(p.c) ? 1 : 0, prc: x.parcel === today() ? 1 : 0, ...(x.sun ? { sun: { d: x.sun.d || 0, b: x.sun.b || {}, at: x.sun.at || 0 } } : {}), odd: x.odd || [], cnt: x.cnt, kb: x.kb, ach: x.ach, title: x.title, pets: x.pets, pet: x.pet, trade: x.trade, con: x.con, spire: x.spire, mounts: x.mounts, ride: x.ride, alb: x.alb, tale: x.tale, ex: x.ex || null, vg: x.vg || null, nk: x.nk || null, hb: x.hb || null, yd: x.yd || null, sn: x.sn || null, gf: x.gf || null, bs: x.bs || null, tw: x.tw || null, cs: x.cs || null, ht: x.ht || null, lm: x.lm || null, dg: x.dg || null, nb: x.nb || null, lw: x.lw || null, gt: x.gt || null, hu: x.hu || null, hud: x.hud || 0, mh: x.mh || null, sf: x.sf || null, wd: x.wd || null, sw: x.sw || null, ar: x.ar ? { ...x.ar, run: x.ar.run ? 1 : 0 } : null, ct: x.ct ? { ...x.ct, run: x.ct.run ? { day: x.ct.run.day, step: x.ct.run.step, hp: x.ct.run.hp, of: x.ct.run.of } : null } : null, fish: x.fish || null, re: x.re || 0, em: x.em || {}, fel: x.fel || {}, rx: x.rx || {}, felOn: x.felOn || '', pane: fuel(p.c) ? 1 : 0, sets: x.sets || [], ...tellOver(p) }); }
export function modsOf(p) { // companion and guild
  const out = [], x = p.c.x2, pet = x.pets[x.pet]; if (pet && PETS[pet.id]) out.push(petMods(pet)); if (p.guild) out.push({ xpp: p.guild.lv, dropp: p.guild.lv }); if (p.mount) out.push({ movep: MOUNT_SPEED }); const fm = fellowMods(p); if (fm) out.push(fm); out.push(...keepMods(p), ...albumMods(x.alb), ...dawnMods(x)); if (p.fare && p.z && p.z.stage) out.push(...p.fare); return out;
}

export function unmount(p) { if (!p.mount) return; p.mount = ''; p.recompute(true); tellLook(p); }

// ---- boss attacks. Every one is drawn on the ground first; standing outside it is always safe.
export const MOVES = { thunderhead: ['rain', 'cross', 'ring', 'charge'], birthday: ['slam', 'rain', 'spin', 'nova', 'charge'], exmachina: ['cross', 'rain', 'slam', 'charge', 'nova'], undertow: ['charge', 'ring', 'slam', 'rain', 'nova'], shush: ['nova', 'cross', 'ring', 'rain', 'slam'], doorman: ['slam', 'charge', 'cross', 'ring'], twelve: ['spin', 'cross', 'ring', 'rain', 'nova'], monday: ['slam', 'rain', 'charge', 'cross', 'nova'], nevermind: ['ring', 'rain', 'nova', 'cross', 'spin', 'slam'], tenpastnine: ['charge', 'slam', 'ring'], queenbee: ['slam', 'nova', 'charge', 'rain'], drownedmoon: ['ring', 'rain', 'nova'], fullstop: ['slam', 'nova', 'cross', 'rain'], fathom: ['slam', 'rain', 'charge', 'ring', 'nova'], forbest: ['spin', 'rain', 'cross', 'charge', 'ring', 'nova'], quetzalcoil: ['spin', 'charge', 'cross', 'rain', 'nova'], autopilot: ['cross', 'ring', 'slam', 'spin', 'rain', 'nova'], bramble: ['slam', 'roots'], mothergulp: ['slam', 'nova', 'rain'], sandmaw: ['slam', 'charge', 'ring'], warden: ['slam', 'cross', 'rain'], aurorawyrm: ['charge', 'rain', 'ring'], vulkar: ['slam', 'cross', 'nova', 'rain'], nhalzur: ['slam', 'ring', 'cross', 'rain', 'nova'], tidemaw: ['slam', 'charge'], lumora: ['rain', 'nova'], orrery: ['cross', 'ring', 'spin'], rootfather: ['slam', 'roots', 'charge'], oneiros: ['rain', 'ring', 'spin', 'charge', 'nova'], basso: ['ring', 'slam', 'nova', 'cross'], manekitron: ['slam', 'spin', 'rain', 'charge'], grimbuck: ['slam', 'charge', 'ring', 'rain'], pumpkinregent: ['slam', 'roots', 'spin', 'nova', 'rain'], nineforty: ['slam', 'ring', 'rain'], windrose: ['ring', 'charge', 'nova', 'slam', 'rain'] };
const inLine = (e, x, y, a, len, w) => { const dx = e.x - x, dy = e.y - y, u = dx * Math.cos(a) + dy * Math.sin(a), v = -dx * Math.sin(a) + dy * Math.cos(a); return u > -0.4 && u < len && Math.abs(v) < w; };
export function bossMove(w, m, t, now) {
  const s = m.M.slam, z = m.z, L = MOVES[m.mob] || ['slam'], k = L[(m.mv = (m.mv || 0) + 1) % L.length], rage = m.hp < m.hpMax * 0.35; m.nextSlam = now + s.every * (0.85 + Math.random() * 0.3) * (rage ? 0.7 : 1); if (rage && !m.raged) { m.raged = true; z.at(m.x, m.y, { t: 'say', i: m.id, m: 'ENOUGH!' }); }
  m.wind = true; w.halt(m); w.face(m, t); z.near(m, { t: 'atk', a: m.id, b: t.id, ms: 1100 }); const foes = () => [...z.players, ...z.sums].filter((e) => !e.dead), free = (sec) => z.later.push({ t: now + sec, f: () => { m.wind = false; } });
  const hit = (delay, warn, shape, test, mult, fx) => { z.later.push({ t: now + delay, f: () => { if (!m.dead && !m.gone) z.at(shape.x, shape.y, { t: 'tg', ...shape, ms: warn * 1000, el: s.el }); } }); z.later.push({ t: now + delay + warn, f: () => { if (m.dead || m.gone) return; for (const f of fx) z.at(f.x, f.y, { t: 'fx', k: 'slam', i: m.id, b: 0, el: s.el, ...f }); for (const e of foes()) if (test(e)) w.strike(m, e, { mult: s.mult * mult, el: s.el, sure: true, k: 'slam' }); } }); };
  const circle = (delay, warn, x, y, r, mult) => hit(delay, warn, { x, y, r }, (e) => Math.hypot(e.x - x, e.y - y) <= r, mult, [{ x, y, r }]), line = (delay, warn, a, len, wd, mult, x = m.x, y = m.y) => hit(delay, warn, { x, y, r: len, a, w: wd }, (e) => inLine(e, x, y, a, len, wd), mult, [1, 3, 5, 7, 9].filter((d) => d < len).map((d) => ({ x: x + Math.cos(a) * d, y: y + Math.sin(a) * d, r: wd })));
  const at = Math.atan2(t.y - m.y, t.x - m.x), x0 = m.x, y0 = m.y;
  if (k === 'slam') { circle(0, 1.25, t.x, t.y, s.r, 1); free(1.25); } else if (k === 'nova') { circle(0, 1.7, x0, y0, s.r * 1.25, 1.15); free(1.7); } else if (k === 'ring') { const a = 2.6, b = s.r * 1.75; hit(0, 1.6, { x: x0, y: y0, r: b, i: a }, (e) => { const d = Math.hypot(e.x - x0, e.y - y0); return d <= b && d >= a; }, 1.05, [0, 1, 2, 3, 4, 5].map((i) => ({ x: x0 + Math.cos(i * 1.047) * (a + b) / 2, y: y0 + Math.sin(i * 1.047) * (a + b) / 2, r: 1.6 }))); free(1.6); }
  else if (k === 'cross') { for (let i = 0; i < 4; i++) line(0, 1.4, at + i * 1.5708, 9.5, 1.1, 0.95); free(1.4); } else if (k === 'spin') { for (let i = 0; i < 6; i++) line(i * 0.32, 1.1, at + i * 0.6, 8.5, 0.9, 0.7); free(2.6); }
  else if (k === 'rain' || k === 'roots') { const n = (k === 'rain' ? 8 : 6) + (rage ? 4 : 0); for (let i = 0; i < n; i++) { const p = pick(foes()) || t, c = i % 3 === 0, x = p.x + (c ? 0 : (Math.random() - 0.5) * 7), y = p.y + (c ? 0 : (Math.random() - 0.5) * 7); circle(i * 0.24, 1.05, x, y, k === 'rain' ? 1.5 : 1.8, 0.6); } free(1.4); }
  else if (k === 'charge') { let len = 0; while (len < Math.min(10, dist(m, t) + 2.5) && walkable(z.m, x0 + Math.cos(at) * (len + 0.5), y0 + Math.sin(at) * (len + 0.5))) len += 0.5; if (len < 2) { circle(0, 1.25, t.x, t.y, s.r, 1); return free(1.25); } line(0, 1.15, at, len + 0.8, 1.2, 1.1); z.later.push({ t: now + 1.14, f: () => { if (!m.dead && !m.gone) w.warpTo(m, x0 + Math.cos(at) * len, y0 + Math.sin(at) * len); } }); free(1.4); }
}

// ---- hooks
export function onJoin(w, p) { cleanHome(p.c.x2); cleanHunts(p.c); cleanVillage(p.c.x2); cleanGarden(p.c.x2); cleanRockets(p.c.x2); cleanEnvelopes(p.c.x2); cleanHat(p.c.x2); cleanTalk(p.c); cleanRump(p.c); cleanKit(p.c); cleanStint(p.c); cleanTable(p.c); cleanHotel(p.c); cleanLamps(p.c); cleanDig(p.c); cleanBus(p.c); cleanLong(p.c); cleanCourt(p.c); cleanGate(p.c); cleanHall(p.c); cleanSafari(p.c); cleanArgue(p.c); cleanWords(p.c); cleanSwap(p.c); cleanShop(p.c); cleanFish(p.c.x2); cleanLoot(p.c); cleanYard(p.c); cleanSnow(p.c); cleanGolf(p.c); cleanShip(p.c.x2); if (p.c.x2.gar) tellGarden(p); if (p.c.x2.rk) tellRockets(p); if (p.c.x2.want) tellWanted(p); if (p.c.x2.hat) tellHat(p); tellTalk(p); if (p.c.x2.ship) tellShip(p); if (p.c.x2.chart) p.send({ t: 'chart', c: p.c.x2.chart }); if (p.c.x2.home) p.send({ t: 'home', h: p.c.x2.home, at: '', mine: 0, open: [] }); p.guild = Object.values(w.meta.guilds).find((g) => g.m.some((q) => q.n === p.c.name)) || null; const x = p.c.x2; while (x.con.length < 3) x.con.push(makeContract(p.c.level)); if (p.guild) { const q = p.guild.m.find((m) => m.n === p.c.name); q.lv = p.c.level; q.l = p.c.line; } }
export function onKill(w, m, shares, owner) {
  if (m.wanted) wantedKill(w, m, shares); else if (m.hoard) hoardKill(w, m); else for (const [p] of shares) if (!m.M.hid) chartDrop(p, m);
  for (const [p] of shares) if (!m.M.hid) {
    fellowKill(p, m); talkKill(p, m);
    const x = p.c.x2; x.kb[m.mob] = (x.kb[m.mob] || 0) + 1; count(p, 'kills'); if (x.kb[m.mob] === 1) { count(p, 'kinds', Object.keys(x.kb).length, true); p.dirty = true; } if (m.elite) count(p, 'elites'); if (m.boss) { count(p, 'bosses'); count(p, 'bossKinds', Object.keys(x.kb).filter((k) => MOBS[k]?.boss).length, true); }
    x.con.forEach((c, i) => { if (c.on && c.mob === m.mob && c.p < c.n) { c.p++; p.send({ t: 'con', i, p: c.p }); if (c.p === c.n) p.note('Contract fulfilled. Report to the harbormaster or Captain Rook.', 'good'); } });
    growPet(p, x.pets[x.pet], m.boss ? 25 : m.elite ? 6 : 1);
    if (p.guild) { const g = p.guild, q = g.m.find((r) => r.n === p.c.name), n = m.boss ? 40 : m.elite ? 5 : 1; if (q) q.c += n; g.xp += n; if (g.lv < 10 && g.xp >= guildNeed(g.lv)) { g.xp = 0; g.lv++; guildAll(w, g, `The guild reached level ${g.lv}!`); for (const r of guildOnline(w, g)) r.recompute(true); } w.metaDirty = true; }
  }
  overKill(w, m, shares); if (m.rift && w.rift) w.rift.alive.delete(m); if (m.spire) m.spire.alive.delete(m);
}
export function makeElite(e, kind) {
  const k = kind || pick(Object.keys(ELITES)), E = ELITES[k], M = e.M, xh = 4.2 * (E.hp || 1); e.elite = k; e.hp = e.hpMax = Math.floor(e.hp * xh); e.atk *= 1.35 * (E.atk || 1); e.matk = e.atk; e.def *= E.def || 1; e.speed *= E.spd || 1.1; e.leech = E.leech; e.M = { ...M, ag: 1, xp: M.xp * 5, st: E.st || M.st, name: `${E.name} ${M.name}` }; return e;
}
export function tickPlayer2(w, p, now, slow) {
  if (p.reel) tickReel(p, now); if (p.work && !p.reel) work(w, p, now);
  if (!slow) return; if (p.dirty) sendExt(p); tickGig(w, p, now);
  const x = p.c.x2, pet = x.pets[x.pet]; if (pet && pet.b >= 5 && !p.dead) { let b = null, bd = 6; for (const d of p.z.drops) if (d.owner === p.c.name) { const q = dist(p, d); if (q < bd) { bd = q; b = d; } } if (b && p.c.inv.length < 118) { p.z.near(p, { t: 'fetch', i: p.id, d: b.id }); p.pickup(b); } }
}
export function tickWorld(w, now) { // once a second
  for (const z of Object.values(w.zones)) if (z.regrow) for (let i = z.regrow.length - 1; i >= 0; i--) if (z.regrow[i].t <= now) spawnNode(z, z.regrow.splice(i, 1)[0].s);
  rift(w, now); tickWanted(w); tickKeep(w, now); tickHomes(w); tickVillages(w); tickRockets(w); tickHats(w); tickTalk(w); laterRockets(w); for (const s of [...w.spires.values()]) spire(w, s, now); if (w.metaDirty && now > (w.metaAt || 0)) { w.metaDirty = false; w.metaAt = now + 20; w.onMeta(w.meta); }
}

// ---- gathering
export function plantNodes(z) { z.regrow = []; for (const [s, n] of Object.entries(z.def.nodes || {})) for (let i = 0; i < n; i++) spawnNode(z, s); }
function spawnNode(z, s) {
  let e; if (s === 'fish') { if (!z.m.shore.length) return; let q, k = 0; do q = pick(z.m.shore); while (k++ < 12 && [...z.ents.values()].some((o) => o.k === 'g' && Math.hypot(o.x - q[2], o.y - q[3]) < 5)); e = { x: q[2], y: q[3], sx: q[0], sy: q[1], left: 4 + Math.floor(Math.random() * 4) }; } else { const [x, y] = z.randomSpot(7); e = { x, y }; }
  z.add({ id: z.w.nextId(), k: 'g', s, node: s, ...e });
}
const fishFor = (z, l) => { const lv = z.def.lv ? z.def.lv[0] : 1, base = lv < 8 ? 0 : lv < 24 ? 0.9 : lv < 38 ? 1.7 : 2.4; return FISH[Math.max(0, Math.min(3, Math.round(base + (Math.random() - 0.55) * 1.7 + l * 0.012)))]; };
function work(w, p, now) {
  const k = p.work, n = p.z.ents.get(k.id); if (!n || p.tgt || p.intent) return endWork(p); const S = NODES[n.s], at = n.sx ? { x: n.sx, y: n.sy } : n;
  if (!k.on) { if (dist(p, at) < (n.sx ? 0.9 : 1.6)) { w.halt(p); w.face(p, n); k.on = 1; const ms = S[1] === 'fish' ? (2500 + Math.random() * 5000) * (rainy(p.z, w) ? 0.6 : 1) : S[1] === 'mine' ? 2100 : 1500; k.t = now + ms / 1000; p.z.near(p, { t: 'work', i: p.id, k: S[1], x: n.x, y: n.y, d: p.d, ms: Math.round(ms) }); } else if (!p.path) endWork(p); return; }
  if (now < k.t) return;
  if (S[1] === 'fish') { if (!k.bite) { k.bite = 1; k.t = now + 1.5; k.from = now; p.z.near(p, { t: 'bite', i: p.id, ms: 1500 }); } else { p.note('It got away with the bait.', 'warn'); endWork(p); } return; }
  const T = p.c.x2.trade[S[1]], num = 1 + (Math.random() < 0.35 + T[0] * 0.02) + (Math.random() < T[0] * 0.012); yieldOf(p, S[0], num, S[1], S[3]); if (S[1] === 'mine' && Math.random() < 0.04) yieldOf(p, pick(['aetherore', 'staralloy']), 1); if (S[1] === 'herb' && Math.random() < 0.02) yieldOf(p, 'clover', 1); if (wantsTimber(p.c) && Math.random() < 0.12) yieldOf(p, 'timber', 1);
  const z = p.z; z.remove(n, 1); z.regrow.push({ s: n.s, t: now + 40 + Math.random() * 50 }); endWork(p);
}
function yieldOf(p, id, n, trade, xp) { if (!p.give({ id, n })) return p.note('Your bag is full.', 'warn'); p.send({ t: 'got', it: id, n, g: 1 }); if (trade) { count(p, trade); if (trade === 'fish') talk(p, 'fish', 0.3, 40); learn(p, trade, xp); p.gain(mobXp(p.z.def.lv ? p.z.def.lv[0] : 1) * 0.8, 0); } p.bag(); }
export function learn(p, k, xp) { const T = p.c.x2.trade[k]; if (T[0] >= TRADE_CAP) return; T[1] += xp; while (T[0] < TRADE_CAP && T[1] >= tradeNeed(T[0])) { T[1] -= tradeNeed(T[0]); T[0]++; p.note(`${TRADES[k]} level ${T[0]}.`, 'good'); } p.dirty = true; }
export const rainy = (z, w) => { const q = weatherAt(z.map, w.now); return !!q && q.k === 'rain'; };
export function endWork(p) { if (p.reel) letGo(p); if (!p.work) return; const on = p.work.on; p.work = null; if (on && p.z) p.z.near(p, { t: 'work', i: p.id, k: '' }); }

// ---- rifts: every ten minutes or so something tears open near somebody
function rift(w, now) {
  const r = w.rift;
  if (!r) {
    if (now < w.nextRift) return; w.nextRift = now + 60; const zs = Object.values(w.zones).filter((z) => !z.inst && z.def.mobs && Object.keys(z.def.mobs).length && [...z.players].some((p) => !p.bot)); if (!zs.length) return; const z = pick(zs), p = pick([...z.players].filter((q) => !q.bot)); let spot = null;
    for (let i = 0; i < 60 && !spot; i++) { const a = Math.random() * 6.283, d = 8 + Math.random() * 7, x = p.x + Math.cos(a) * d, y = p.y + Math.sin(a) * d; if (walkable(z.m, x, y) && walkable(z.m, x + 1.5, y) && walkable(z.m, x - 1.5, y) && walkable(z.m, x, y + 1.5) && walkable(z.m, x, y - 1.5)) spot = [x, y]; } if (!spot) return; return openRift(w, z, spot[0], spot[1]);
  }
  const z = r.z; if (r.alive.size && now < r.until) return;
  if (now >= r.until) { for (const m of r.alive) z.remove(m, 1); closeRift(w, false); return; }
  if (now < r.pause) return; if (r.wave === 4) return closeRift(w, true); r.wave++; const near = [...z.players].filter((p) => !p.dead && dist(p, r) < 26), n = r.wave === 4 ? 1 + Math.floor(near.length / 2) : 3 + r.wave + near.length * 2, kinds = Object.keys(z.def.mobs);
  for (let i = 0; i < n; i++) { const [x, y] = z.freeSpot(r.x, r.y, 3.2), m = z.spawnMob(pick(kinds), x, y, { once: true, loot: true, rift: true }); if (r.wave === 4) makeElite(m); m.tgt = near.length ? pick(near) : null; r.alive.add(m); }
  r.pause = now + 3; z.at(r.x, r.y, { t: 'fx', k: 'rift', i: r.e.id, b: 0, x: r.x, y: r.y, r: 3.5 }); for (const p of z.players) p.send({ t: 'rift', on: 1, x: r.x, y: r.y, w: r.wave, ms: (r.until - now) * 1000 });
}
export function openRift(w, z, x, y) { const e = z.add({ id: w.nextId(), k: 'g', s: 'monolith', rift: 1, x, y }); w.rift = { z, x, y, e, wave: 0, alive: new Set(), until: w.now + 210, pause: w.now + 6 }; w.all({ t: 'sys', c: 'boss', m: `A rift is opening in ${z.def.name}!` }); for (const p of z.players) p.send({ t: 'rift', on: 1, x, y, w: 0, ms: 210000 }); }
function closeRift(w, won) {
  const r = w.rift, z = r.z; w.rift = null; w.nextRift = w.now + 420 + Math.random() * 300; z.remove(r.e, 1); for (const p of z.players) p.send({ t: 'rift', on: 0, won: won ? 1 : 0 });
  w.all({ t: 'sys', c: 'boss', m: won ? `The rift in ${z.def.name} has been closed.` : `The rift in ${z.def.name} closed by itself.` }); if (!won) return; const L = z.def.lv ? z.def.lv[1] : 10;
  for (const p of z.players) if (!p.dead && dist(p, r) < 26) { const n = 2 + Math.floor(Math.random() * 3) + (L > 40 ? 2 : 0); p.give({ id: 'riftshard', n }); p.send({ t: 'got', it: 'riftshard', n }); if (Math.random() < 0.4) { const o = pick(['staralloy', 'aetherore', 'elixir', 'tonic', 'clover']); p.give({ id: o, n: 1 }); p.send({ t: 'got', it: o, n: 1 }); } p.gain(mobXp(Math.min(L, p.c.level + 4)) * 14, mobXp(L) * 10); count(p, 'rifts'); p.bag(); }
}

// ---- the Endless Spire: a private arena, one wave per floor, a boss every fifth
const THEMES = ['spire_a', 'spire_c', 'spire_b', 'spire_d'], BOSSES = MOB_IDS.filter((k) => MOBS[k].boss).sort((a, b) => MOBS[a].level - MOBS[b].level), PLAIN = MOB_IDS.filter((k) => !MOBS[k].boss);
export const spireLevel = (f) => Math.round(14 + f * 1.05);
export function enterSpire(w, p, floor) {
  const team = p.party ? p.party.m.filter((q) => q.z === p.z && !q.dead && dist(q, p) < 14) : [p]; const s = { id: w.nextId(), floor: floor - 1, alive: new Set(), team: new Set(team), state: 'rest', t: w.now + 5, z: null }; w.spires.set(s.id, s); moveSpire(w, s, floor); for (const q of team) q.note('Clear each floor before the bell. Every fifth floor has a master.', 'info');
}
function moveSpire(w, s, floor) { const map = THEMES[Math.floor((floor - 1) / 5) % 4], old = s.z; if (old && old.map === map) return; s.z = w.addInstance(`spire#${s.id}#${floor}`, map); s.z.spire = s; for (const p of s.team) if (!p.gone && (!old || p.z === old)) { const [x, y] = s.z.freeSpot(20, 25, 1.5); if (p.dead) p.rise(0.5); p.enter(s.z, x, y); } if (old) w.dropInstance(old); }
const tellSpire = (w, s) => { for (const p of s.z.players) p.send({ t: 'spire', f: s.floor, s: s.state, n: s.alive.size, ms: Math.max(0, (s.t - w.now) * 1000) }); };
function endSpire(w, s, why) { w.spires.delete(s.id); for (const p of [...s.z.players]) { if (p.dead) p.rise(0.5); p.send({ t: 'spire', f: 0 }); p.enter('vael', 32.5, 22.5); p.note(why, 'info'); } for (const p of s.team) p.spire = null; w.dropInstance(s.z); }
function spire(w, s, now) {
  const z = s.z, live = [...z.players].filter((p) => !p.dead); if (!z.players.size) { w.spires.delete(s.id); w.dropInstance(z); return; } if (s.state === 'fight' && !live.length) return endSpire(w, s, `The Spire put you down gently. You cleared floor ${s.floor - 1}.`);
  if (s.state === 'fight' && !s.alive.size) {
    s.state = 'rest'; s.t = now + 7; const f = s.floor, boss = f % 5 === 0, n = 1 + Math.floor(f / 10) + (boss ? 3 + Math.floor(f / 20) : 0);
    for (const p of z.players) { if (p.dead) p.rise(0.4); p.give({ id: 'sigil', n }); p.send({ t: 'got', it: 'sigil', n }); count(p, 'floors'); p.heal(p.hpMax * 0.35); p.gain(mobXp(Math.min(spireLevel(f), p.c.level + 6)) * (boss ? 12 : 4), mobXp(Math.min(spireLevel(f), p.c.level + 6)) * (boss ? 10 : 3)); const x = p.c.x2; if (f > x.spire) { x.spire = f; count(p, 'spire', f, true); p.dirty = true; rank(w, 'spire', p, f); } p.bag(); }
    return tellSpire(w, s);
  }
  if (now < s.t) return; if (s.state === 'fight') { for (const m of s.alive) z.remove(m, 1); s.alive.clear(); return endSpire(w, s, `The bell rang. You cleared floor ${s.floor - 1}.`); }
  s.floor++; moveSpire(w, s, s.floor); const Z = s.z, f = s.floor, L = spireLevel(f), team = Math.max(1, Z.players.size); s.state = 'fight'; s.t = now + (f % 5 ? 120 : 200);
  const put = (id, extra = {}) => { const a = Math.random() * 6.283, [x, y] = Z.freeSpot(20 + Math.cos(a) * 7, 20 + Math.sin(a) * 7, 2.5), m = Z.spawnMob(id, x, y, { lvl: L, once: true, loot: true, spire: s, xpk: 0.5, ...extra }); m.M = { ...m.M, ag: 1, adds: null }; m.tgt = pick([...Z.players]); s.alive.add(m); return m; };
  if (f % 5 === 0) { const near = BOSSES.filter((k) => Math.abs(MOBS[k].level - L) < 14), id = near.length ? pick(near) : BOSSES[BOSSES.length - 1 - Math.floor(Math.random() * 3)], m = put(id, { xpk: 0.06 }); m.hp = m.hpMax = Math.floor(m.hpMax * (0.3 + 0.12 * (team - 1))); m.atk *= 0.85; m.matk = m.atk; }
  const near = PLAIN.filter((k) => Math.abs(MOBS[k].level - L) < 7), pool = near.length ? near : PLAIN.filter((k) => MOBS[k].level > 58), n = (f % 5 ? 5 : 2) + Math.min(5, Math.floor(f / 6)) + (team - 1) * 2, a = pick(pool), b = pick(pool); for (let i = 0; i < n; i++) { const m = put(i % 3 ? a : b); if (f > 8 && i === 0 && f % 3 === 0) makeElite(m); }
  Z.at(20, 20, { t: 'fx', k: 'rift', i: 0, b: 0, x: 20, y: 20, r: 6 }); tellSpire(w, s);
}
export function rank(w, k, p, v) { const l = (w.meta.board[k] = (w.meta.board[k] || []).filter((q) => q.n !== p.c.name)); l.push({ n: p.c.name, v, l: p.c.line, tr: trOf(p.c) }); l.sort((a, b) => b.v - a.v); l.length = Math.min(20, l.length); w.metaDirty = true; }

// ---- guilds
export const guildOnline = (w, g) => g.m.map((q) => w.players.get(q.n.toLowerCase())).filter(Boolean);
export function guildAll(w, g, m, c = 'good') { for (const p of guildOnline(w, g)) { p.note(m, c); sendGuild(w, p); } }
export function sendGuild(w, p) { const g = p.guild; p.send({ t: 'guild', g: g ? { name: g.name, tag: g.tag, lead: g.lead, lv: g.lv, xp: g.xp, need: guildNeed(g.lv), motd: g.motd, m: g.m.map((q) => { const o = w.players.get(q.n.toLowerCase()); return { n: q.n, lv: o ? o.c.level : q.lv, l: q.l, c: q.c, on: o ? o.z.map : 0 }; }) } : null }); }
function leaveGuild(w, name, g) { g.m = g.m.filter((q) => q.n !== name); const p = w.players.get(name.toLowerCase()); if (p) { p.guild = null; p.recompute(true); tellLook(p); sendGuild(w, p); } if (!g.m.length) delete w.meta.guilds[g.id]; else { if (g.lead === name) g.lead = g.m[0].n; guildAll(w, g, `${name} left the guild.`, 'info'); } w.metaDirty = true; }

const today = () => Math.floor(Date.now() / 864e5);
export const OPS2 = {
  // one parcel a day from the postmaster in Lanternfall, two while the festival lasts
  parcel(p) {
    if (!p.nearNpc((n) => n.role === 'parcel')) return; const x = p.c.x2; if (x.parcel === today()) return p.note('That was today\'s parcel. Come back tomorrow.', 'info'); x.parcel = today(); const fest = p.w.season === 'winter', L = p.c.level;
    for (let i = 0; i < (fest ? 2 : 1); i++) { const r = Math.random(), it = r < 0.03 && !p.count('egg_snowling') ? ['egg_snowling', 1] : r < 0.09 && !p.count('cos_festive') ? ['cos_festive', 1] : r < 0.3 ? ['aetherore', 1 + (L > 40)] : r < 0.5 ? ['staralloy', 1 + (L > 40)] : r < 0.7 ? ['tonic', 2] : r < 0.9 ? ['elixir', 2] : ['starcore', 1]; if (p.give({ id: it[0], n: it[1] })) p.send({ t: 'got', it: it[0], n: it[1] }); }
    const cr = 100 + L * (fest ? 60 : 30); p.c.cr += cr; p.send({ t: 'got', it: 'credits', n: cr }); p.z.near(p, { t: 'fx', k: 'refine_ok', i: p.id, b: 0, x: p.x, y: p.y }); count(p, 'parcels'); p.bag();
  },
  album(p, m) { const r = press(p, m); if (!r) return p.note('No new cards to press.', 'warn'); count(p, 'album', Object.keys(p.c.x2.alb).length, true); for (const q of r.pages) { p.send({ t: 'page', m: q.map }); count(p, 'pages'); } p.note(r.n > 1 ? `${r.n} cards pressed into the album.` : 'Card pressed into the album.', 'good'); p.recompute(true); p.bag(); sendExt(p); },
  gather(p, m) { const n = p.z.ents.get(m.id); if (!n || n.k !== 'g' || !n.node) return; const S = NODES[n.s], T = p.c.x2.trade[S[1]]; if (T[0] < S[2]) return p.note(`Needs ${TRADES[S[1]]} level ${S[2]}.`, 'warn'); if (p.sit) p.setSit(false); unmount(p); endWork(p); p.tgt = null; p.intent = null; p.work = { id: n.id, on: 0 }; const at = n.sx ? [n.sx, n.sy] : [n.x, n.y]; if (Math.hypot(p.x - at[0], p.y - at[1]) >= (n.sx ? 0.9 : 1.6)) { const path = findPath(p.z.m, p.x, p.y, ...at); p.w.walk(p, path); } },
  reel(p, m, now) {
    const k = p.work, n = k && p.z.ents.get(k.id); if (p.reel || !k || !k.on || !n || n.s !== 'fish') return; const last = () => { p.z.near(p, { t: 'fx', k: 'splash', i: p.id, b: 0, x: n.x, y: n.y }); endWork(p); if (--n.left <= 0) { p.z.remove(n, 1); p.z.regrow.push({ s: 'fish', t: now + 40 + Math.random() * 40 }); } }; if (!k.bite) { p.note('Too early. The float had not moved.', 'warn'); return endWork(p); }
    const T = p.c.x2.trade.fish, r = Math.random(); if (r < 0.02 + T[0] * 0.001) yieldOf(p, 'pearl', 1, 'fish', 60); else if (r < 0.085 && p.c.level >= 5) { yieldOf(p, 'chart', 1, 'fish', 40); p.note('A bottle, with something rolled up in it.', 'good'); } else if (r < 0.13) { yieldOf(p, 'm_machine', 1); p.note('An old boot. A mechanical one.', 'info'); } else {
      const id = nibble(p.z, p.w, p), quick = now - k.from < 0.45, land = (g) => { const f = fishFor(p.z, T[0]); yieldOf(p, f, 1 + (quick ? 1 : 0) + (g ? 1 : 0), 'fish', (30 + FISH.indexOf(f) * 14) * (g ? 4 : 1)); mood(p, 'fish', 0.5, 400); };
      if (!id) land(0); else return hook(p, id, (q, r) => { if (r === 'land') { if (q.spotAt !== n.id) q.runs = 0; q.spotAt = n.id; q.runs = Math.min(6, (q.runs || 0) + 1); const m = landed(q, id); land(m.id.endsWith('3')); } else q.runs = 0; last(); fishOf(q.c).dry++; }, { x: n.x, y: n.y });
    }
    last();
  },
  craft(p, m) {
    if (!p.nearNpc((q) => q.role === 'craft') && !nearUse(p, 'craft')) return; const r = RECIPES[int(m.r, 0, RECIPES.length - 1)], T = p.c.x2.trade.craft; if (T[0] < r.lv) return p.note(`Needs Crafting level ${r.lv}.`, 'warn'); let n = ITEMS[r.id].kind === 'gear' ? 1 : int(m.n || 1, 1, 50); for (const k in r.need) n = Math.min(n, Math.floor(p.count(k) / r.need[k])); if (r.cr) n = Math.min(n, Math.floor(p.c.cr / r.cr)); if (n < 1) return p.note('You are missing something for that.', 'warn');
    const it = ITEMS[r.id].kind === 'gear' ? p.w.roll(r.id, 0) : { id: r.id, n: r.n * n }; if (p.c.inv.length >= 120 && !p.count(r.id)) return p.note('Your bag is full.', 'warn'); for (const k in r.need) p.take(k, r.need[k] * n); p.c.cr -= r.cr * n; p.give(it); p.send({ t: 'got', it: r.id, n: it.n || 1, craft: 1 }); count(p, 'craft', n); learn(p, 'craft', craftXp(r) * n); p.z.near(p, { t: 'fx', k: 'refine_ok', i: p.id, b: 0, x: p.x, y: p.y }); p.bag(); sendExt(p);
  },
  pet(p, m) {
    const x = p.c.x2, c = p.c; if (m.a === 'hatch') { const I = has(ITEMS, m.i) ? ITEMS[m.i] : null; if (!I || I.kind !== 'egg' || !p.count(I.id)) return; if (x.pets.length >= 20) return p.note('You have as many companions as you can feed.', 'warn'); p.take(I.id, 1); x.pets.push({ id: I.pet, n: PETS[I.pet][0], b: 1, x: 0 }); x.pet = x.pets.length - 1; count(p, 'pets', x.pets.length, true); p.note(`A ${PETS[I.pet][0]} hatched!`, 'good'); p.z.near(p, { t: 'fx', k: 'love', i: p.id, b: 0, x: p.x, y: p.y }); p.bag(); } else {
      const i = int(m.n, -1, x.pets.length - 1), q = x.pets[i]; if (m.a === 'on') x.pet = x.pet === i ? -1 : i; else if (m.a === 'name' && q) { const n = String(m.name || '').replace(/[^\p{L}\p{N} '-]/gu, '').trim().slice(0, 16); if (n) q.n = n; } else if (m.a === 'free' && q) { x.pets.splice(i, 1); if (x.pet === i) x.pet = -1; else if (x.pet > i) x.pet--; } else return; } p.recompute(true); tellLook(p); sendExt(p); p.w.onSave(p.snapshot(), c);
  },
  mount(p, m, now) {
    const x = p.c.x2; if (m.a === 'learn') { const I = has(ITEMS, m.i) ? ITEMS[m.i] : null; if (!I || I.kind !== 'mount' || !p.count(I.id)) return; if (p.c.level < I.lvl) return p.note(`Needs level ${I.lvl}.`, 'warn'); if (x.mounts.includes(I.mount)) return p.note('You already ride one of those.', 'warn'); p.take(I.id, 1); x.mounts.push(I.mount); x.ride = I.mount; p.note(`You can now ride the ${I.name}. Press U.`, 'good'); p.bag(); return sendExt(p); }
    const k = m.k && x.mounts.includes(m.k) ? m.k : x.ride; if (p.mount && (!m.k || m.k === p.mount)) return unmount(p); if (!k || p.dead) return p.note('You have nothing to ride yet. Tailor Perrin Lisle in Vael sells a leaf.', 'info'); if (p.z.inst || (p.z.def.pvp && !p.z.keep)) return p.note('Not here.', 'warn'); if (now - p.lastHit < 4) return p.note('Not in the middle of a fight.', 'warn'); undress(p);
    if (p.sit) p.setSit(false); endWork(p); x.ride = k; p.mount = k; p.recompute(true); tellLook(p); p.z.near(p, { t: 'fx', k: 'mount', i: p.id, b: 0, x: p.x, y: p.y }); sendExt(p);
  },
  title(p, m) { const f = m.id && has(FEAT, m.id) ? FEAT[m.id] : null, x = p.c.x2; if (f && (!f.title || !x.ach.includes(f.id))) return; x.title = f ? f.id : ''; tellLook(p); sendExt(p); },
  contract(p, m) {
    const x = p.c.x2, i = int(m.n, 0, 2), c = x.con[i]; if (!p.nearNpc((n) => n.id === 'harbormaster' || n.id === 'captain') || !c) return;
    if (m.a === 'take') c.on = 1; else if (m.a === 'swap') { if (p.c.cr < 300) return p.note('Not enough credits.', 'warn'); p.c.cr -= 300; x.con[i] = makeContract(p.c.level); p.bag(); } else if (m.a === 'claim' && c.on && c.p >= c.n) { p.c.cr += c.cr; if (wantsTimber(p.c)) { p.give({ id: 'timber', n: 2 }); p.send({ t: 'got', it: 'timber', n: 2 }); } p.give({ id: 'seal', n: c.seal }); p.send({ t: 'got', it: 'seal', n: c.seal }); x.con[i] = makeContract(p.c.level); count(p, 'contracts'); p.gain(c.xp, c.xp * 0.8); p.bag(); } else return; sendExt(p);
  },
  tbuy(p, m) {
    const S = has(TOKEN_SHOP, m.s) ? TOKEN_SHOP[m.s] : null, o = S && has(S, m.i) ? S[m.i] : null; if (!o || !p.nearNpc((n) => (m.s === 'spire' ? n.role === 'spire' : m.s === 'banner' ? n.role === 'siege' : m.s === 'glass' ? n.role === 'glazier' : m.s === 'rind' ? n.id === 'magda' : n.id === 'harbormaster'))) return; if (p.count(o[0]) < o[1]) return p.note(`Not enough ${ITEMS[o[0]].name}s.`, 'warn');
    if (!p.give(ITEMS[m.i].kind === 'gear' ? p.w.roll(m.i, 0) : { id: m.i, n: 1 })) return p.note('Your bag is full.', 'warn'); p.take(o[0], o[1]); p.send({ t: 'got', it: m.i, n: 1, buy: 1 }); p.bag();
  },
  spire(p, m) {
    if (m.a === 'leave') { if (!p.z.spire) return; const s = p.z.spire; s.team.delete(p); p.send({ t: 'spire', f: 0 }); p.enter('vael', 32.5, 22.5); return; } if (!p.nearNpc((n) => n.role === 'spire')) return; if (p.c.level < 20) return p.note('The Spire opens at level 20.', 'warn'); const top = Math.floor(p.c.x2.spire / 5) * 5 + 1; enterSpire(p.w, p, Math.min(top, Math.max(1, Math.floor(int(m.f || 1, 1, 9999) / 5) * 5 + 1)));
  },
  board(p) { p.send({ t: 'board', b: p.w.meta.board, g: Object.values(p.w.meta.guilds).map((g) => ({ n: g.name, tag: g.tag, lv: g.lv, m: g.m.length })).sort((a, b) => b.lv - a.lv).slice(0, 20) }); },
  guild(p, m) {
    const w = p.w, G = w.meta.guilds, g = p.guild, lead = g && g.lead === p.c.name;
    if (m.a === 'create') {
      const name = String(m.name || '').trim().replace(/\s+/g, ' '), tag = String(m.tag || '').trim(); if (g) return; if (!/^[\p{L}\p{N} '-]{3,24}$/u.test(name) || !/^[\p{L}\p{N}]{2,4}$/u.test(tag)) return p.note('Guild names are 3-24 letters, tags 2-4.', 'warn'); if (Object.values(G).some((q) => q.name.toLowerCase() === name.toLowerCase() || q.tag.toLowerCase() === tag.toLowerCase())) return p.note('That name or tag is taken.', 'warn'); if (p.c.cr < GUILD_COST) return p.note('Not enough credits.', 'warn');
      p.c.cr -= GUILD_COST; const id = `g${Date.now().toString(36)}${Math.floor(Math.random() * 1296).toString(36)}`; p.guild = G[id] = { id, name, tag, lead: p.c.name, lv: 1, xp: 0, motd: '', m: [{ n: p.c.name, lv: p.c.level, l: p.c.line, c: 0 }] }; w.metaDirty = true; w.all({ t: 'sys', c: 'evo', m: `${p.c.name} founded the guild ${name}.` }); p.recompute(true); p.bag(); tellLook(p); sendGuild(w, p);
    } else if (m.a === 'invite' && g) { const q = w.players.get(String(m.n || '').toLowerCase()); if (!q || q === p) return p.note('They are not online.', 'warn'); if (q.guild) return p.note('They already have a guild.', 'warn'); if (g.m.length >= GUILD_MAX) return p.note('The guild is full.', 'warn'); q.ginv = { g: g.id, t: w.now + 60 }; q.send({ t: 'ginv', n: p.c.name, g: g.name }); p.note(`Invited ${q.c.name}.`); } else if (m.a === 'accept') { const v = p.ginv; p.ginv = null; const q = v && v.t > w.now && has(G, v.g) ? G[v.g] : null; if (!q || g || q.m.length >= GUILD_MAX) return; q.m.push({ n: p.c.name, lv: p.c.level, l: p.c.line, c: 0 }); p.guild = q; w.metaDirty = true; p.recompute(true); tellLook(p); guildAll(w, q, `${p.c.name} joined the guild.`); } else if (m.a === 'leave' && g) leaveGuild(w, p.c.name, g); else if (m.a === 'kick' && lead && m.n !== p.c.name && g.m.some((q) => q.n === m.n)) leaveGuild(w, m.n, g); else if (m.a === 'lead' && lead && g.m.some((q) => q.n === m.n)) { g.lead = m.n; w.metaDirty = true; guildAll(w, g, `${m.n} now leads the guild.`); } else if (m.a === 'motd' && lead) { g.motd = String(m.m || '').replace(/[\u0000-\u001f]/g, '').slice(0, 160); w.metaDirty = true; for (const q of guildOnline(w, g)) sendGuild(w, q); } else sendGuild(w, p);
  },
};
