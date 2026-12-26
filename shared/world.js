// The authoritative world simulation. It has no I/O: a host (the Node server, or the page itself in
// solo mode) feeds it messages through Player.recv and gets messages back through the send callback.
import { LINES, ALL_LINES, LINE_IDS, EVOLVE_BASE, TIERS, CALL, JOB_CAP, BASE_CAP, HAIR_COLORS, DYE_COLORS, formName, traits, trOf, dealOf } from './classes.js';
import { touch, ail } from './react.js';
import { SKILLS, STATUS, lv, skillSp, skillCd, skillCast, canLearn } from './skills.js';
import { MOBS } from './monsters.js';
import { ITEMS, SHOPS, SLOTS, dropsOf, gearDropPool, gearDropRate, sellPrice, canWear, addMods } from './items.js';
import { QUESTS, lacking, unmet, tierFits } from './quests.js';
import { joinQuest } from './craft/index.js';
import { MAPS, MAP_IDS, WARP_COST, setSeason, buildMap, walkable, findPath, sight } from './maps.js';
import { signTick, signOff } from './signs.js';
import { plantOdd } from './odd.js'; import { plantStray } from './vault/stray.js';
import { ext, look, tellLook, count, census, sendExt, modsOf, onJoin, onKill, makeElite, tickPlayer2, tickWorld, plantNodes, endWork, rank, openRift, unmount, bossMove, guildOnline, sendGuild, OPS2 } from './systems.js';
import { gearMods, trigger } from './relics.js';
import { spend, outgrown } from './fit.js';
import { useSets } from './sets.js';
import { FELLOW_OPS, fellowTick, tickFellow, fellowFell, chat as fellowSays, mood } from './fellows.js';
import { habitsOf, habitTick, habitHurt, habitDying, habitDead } from './habits.js';
import { gather, convert, trip, setMods, tickProcs, strongOf } from './procs.js';
import { HOME_OPS, nearUse } from './home.js';
import { BUSK_OPS } from './busk.js';
import { WATCH_OPS } from './tales/watch.js'; import { KIT_OPS } from './nightkitchen.js'; import { BURGLAR_OPS } from './burglars.js'; import { YARD_OPS } from './yard.js'; import { SNOW_OPS } from './snowball.js'; import { GOLF_OPS } from './golf.js'; import { STINT_OPS } from './tales/stint.js'; import { CURIO_OPS } from './tales/curios.js'; import { TABLETOP_OPS } from './tales/tabletop.js'; import { HOTEL_OPS } from './tales/hotel.js'; import { LAMP_OPS } from './tales/lamps.js'; import { DIG_OPS } from './tales/dig.js'; import { BUS_OPS } from './tales/bus.js'; import { LONG_OPS } from './tales/longway.js'; import { COURT_OPS } from './tales/courtroom.js'; import { GATE_OPS } from './tales/gatehouse.js'; import { HALL_OPS } from './tales/palace.js'; import { WILD_OPS } from './tales/wild.js'; import { CLUB_OPS } from './tales/club.js'; import { SWAP_OPS } from './tales/swap.js'; import { WORD_OPS, spoke } from './tales/wordshop.js'; import { owns } from './words.js'; import { FISH_OPS } from './angling.js';
import { CUP_OPS, tickCup } from './cup.js';
import { WAR_OPS, tickWars, tickWarQ, warHostile, warScale, warAllies, warFell, warHurt, warLeft } from './cheese.js';
import { recruit, runCrew } from './bots.js';
import { DUEL_OPS, duelists, duelScale, duelBlow, duelOff, endDuel, tickDuels } from './duel.js';
import { POST_OPS, postJoin, tickPost, sweepPost } from './post.js';
import { PRESS_OPS } from './press.js';
import { WANTED_OPS } from './wanted.js';
import { CHART_OPS, readChart, tickDig, tellChart } from './charts.js';
import { tickGlide } from './glide.js';
import { REBIRTH, DAWNS, dawnXp, reborn } from './dawn.js';
import { NINE_OPS, tickNines } from './nines.js'; import { RUMP_OPS, tickRumps } from './rumpus.js';
import { DERBY_OPS, setupDerby, tickDerby, leaveDerby } from './derby.js';
import { VAULT_OPS, heartsOf } from './vault/dig.js'; import { DUO_OPS, duoWalk } from './vault/sunday.js';
import { HOP_OPS, inAir, noteRed } from './hop.js';
import { STAGE_OPS, Stage, taleSpots, lockedOut } from './stage.js';
import { starMods, starBoons, starXp } from './stars.js';
import { useOver, held, onFell, overdue, overTick, overMods, play, summonOverdue, OVER_OPS } from './over.js';
import { UNIQUE_IDS } from './uniques.js';
import { turn, fromCloset, spared, undress, suits, kin } from './shape.js';
import { wantsOil } from './panes.js';
import { VILLAGE_OPS, wantsTimber } from './village.js'; import { GARDEN_OPS } from './garden.js'; import { PAPER_OPS } from './envelopes.js'; import { ROCKET_OPS } from './rockets.js'; import { HAT_OPS } from './hatter.js'; import { TALK_OPS, talkBoons, talk } from './talker.js'; import { SAIL_OPS, SAIL_OK, sailLeft, tickSail, boatLook, vesselLook } from './sail.js';
import { openHappening, tickHappen, HAP_OPS } from './happen.js';
import { setupKeep, keepHostile, stoneNote, breakStone, guardBack, closeShop, keepState, openRaid, STALL_OK, OPS3 } from './realm.js';
import { STATS, STAT_CAP, statCost, statPointsAt, needBase, needJob, derive, damage, hitChance, mobHp, mobAtk, mobMood, mobDef, mobXp, refineRate, refineBonus } from './formulas.js';

export const VIEW = 21, BAG = 120, STORE = 300, PARTY_MAX = 6;
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
const int = (v, lo, hi) => { v = Math.floor(Number(v)); return Number.isFinite(v) ? Math.max(lo, Math.min(hi, v)) : lo; };
const num = (v) => (Number.isFinite(Number(v)) ? Number(v) : 0);
const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
let EID = 1;
let UID = 0;
const uid = () => `${Date.now().toString(36)}${(UID++ % 46656).toString(36).padStart(3, '0')}${Math.floor(Math.random() * 46656).toString(36)}`;

export const NAME_RE = /^[\p{L}\p{N}][\p{L}\p{N}_-]{2,15}$/u;
export function newChar({ name, line = 'novice', sex, hair, dye }) {
  if (!NAME_RE.test(name || '')) throw new Error('Names are 3-16 letters or digits.');
  if (!ALL_LINES.includes(line)) throw new Error('Unknown class.');
  const L = LINES[line], c = {
    name, line, tier: 1, sex: sex === 'f' ? 'f' : 'm', hair: int(hair, 0, HAIR_COLORS.length - 1), dye: int(dye, 0, DYE_COLORS.length - 1),
    level: 1, xp: 0, job: 1, jxp: 0, stats: { ...L.start }, pts: 6, skp: 1, skills: {}, cr: 200, inv: [{ id: 'potion_s', n: 15 }, { id: 'ether_s', n: 5 }, { id: 'beacon', n: 2 }],
    equip: {}, store: [], quests: {}, done: [], map: 'haven', x: 30.5, y: 35.5, hp: 1e9, sp: 1e9, save: { map: 'haven', x: 30.5, y: 35.5 }, hot: [], visited: ['haven'], created: Date.now(),
  };
  c.equip.weapon = { id: `w_${L.weapon}_1`, u: uid(), r: 0, c: [] };
  c.equip.armor = { id: `a_${L.armor}_1`, u: uid(), r: 0, c: [] };
  c.hot = [null, null, null, null, null, null, null, 'i:potion_s', 'i:ether_s'];
  return c;
}

class Zone {
  constructor(world, id, map = id, bare = false) {
    this.w = world; this.id = id; this.map = map; this.inst = map !== id; this.m = buildMap(map); this.def = MAPS[map];
    this.ents = new Map(); this.players = new Set(); this.mobs = new Set(); this.fields = new Set(); this.drops = new Set(); this.sums = new Set(); this.respawn = []; this.later = [];
    if (bare) return;
    for (const n of this.m.npcs) this.add({ id: EID++, k: 'n', npc: n, x: n.x + 0.5, y: n.y + 0.5, d: n.d });
    for (const [mob, n] of Object.entries(this.def.mobs || {})) for (let i = 0; i < n; i++) this.spawnMob(mob);
    if (this.m.bossAt) this.spawnMob(this.m.bossAt.mob, this.m.bossAt.x + 0.5, this.m.bossAt.y + 0.5);
    plantNodes(this); plantOdd(this); plantStray(this);
  }
  add(e) { e.z = this; this.ents.set(e.id, e); return e; }
  remove(e, why = 0) {
    if (e.k === 's') e.gone = true; this.ents.delete(e.id); this.mobs.delete(e); this.drops.delete(e); this.sums.delete(e); this.players.delete(e);
    for (const p of this.players) if (p.known.delete(e.id) || p.stale.delete(e.id)) p.send({ t: 'de', i: e.id, w: why });
  }
  near(e, msg, self = true) { for (const p of this.players) if ((p === e && self) || (p !== e && p.known.has(e.id))) p.send(msg); }
  at(x, y, msg) { if (msg.t === 'tg' && this.w) noteRed(this, this.w, msg); for (const p of this.players) if (Math.abs(p.x - x) < VIEW && Math.abs(p.y - y) < VIEW) p.send(msg); }
  freeSpot(x, y, r = 3) { for (let i = 0; i < 24; i++) { const a = Math.random() * 6.283, d = Math.random() * r, X = x + Math.cos(a) * d, Y = y + Math.sin(a) * d; if (walkable(this.m, X, Y)) return [X, Y]; } return [x, y]; }
  randomSpot(avoid = 9) {
    const H = this.def.hamlet, n = this.m.n / 2; // nothing hatches between the houses
    for (let i = 0; i < 40; i++) {
      const k = this.m.free[Math.floor(Math.random() * this.m.free.length)], x = (k % this.m.n) + 0.5, y = Math.floor(k / this.m.n) + 0.5;
      if (H && Math.hypot(n - x, n - y) < H.r + 4) continue;
      if (this.m.portals.every((p) => Math.hypot(p.x - x, p.y - y) > avoid)) return [x, y];
    }
    const k = this.m.free[0]; return [(k % this.m.n) + 0.5, Math.floor(k / this.m.n) + 0.5];
  }
  // the way in is gentle: what is strong for the area lives deeper inside it, what is weak lives near the gate
  wildSpot(M) {
    const lv = this.def.lv, g = this.m.portals && this.m.portals[0]; let s = this.randomSpot(); if (!lv || !g || lv[1] <= lv[0]) return s; const k = Math.max(0, Math.min(1, (M.level - lv[0]) / (lv[1] - lv[0]))), far = this.m.n * (k > 0.55 ? 0.2 + k * 0.17 : 0), D = (q) => Math.hypot(q[0] - g.x, q[1] - g.y);
    for (let i = 0; i < 12 && D(s) < far; i++) s = this.randomSpot(); if (k < 0.3) { const o = this.randomSpot(); if (D(o) < D(s)) s = o; } return s;
  }
  spawnMob(id, x, y, extra = {}) {
    const M = MOBS[id]; const wild = x == null; if (wild) [x, y] = this.wildSpot(M);
    const l = extra.lvl || M.level, hp = Math.floor(mobHp(l) * M.hp), hits = mobAtk(l) * M.atk * (M.boss ? 1 : mobMood(l, !this.inst && !this.stage));
    const e = { id: EID++, k: 'm', mob: id, M, x, y, hx: x, hy: y, d: Math.floor(Math.random() * 8), hp, hpMax: hp, atk: hits, matk: hits, def: mobDef(l) * M.def, sdef: l * 0.3, mdef: mobDef(l) * (M.mg ? 1.2 : 0.7),
      hit: l * 1.5 + 14, flee: l * 1.25 + (M.fly ? 6 : 0), el: M.el, race: M.race, boss: !!M.boss, level: l, speed: 2.5 * M.spd, st: {}, dmgBy: new Map(), next: Math.random() * 4, nextAtk: 0, path: null, habs: this.stage || extra.half ? [] : habitsOf(id), ...extra };
    if (wild && !M.boss && l > 3 && Math.random() < 0.03) makeElite(e); this.mobs.add(e); return this.add(e);
  }
}

export class World {
  constructor({ xpRate = 1, dropRate = 1, dev = false, onSave = () => {}, onMeta = () => {}, meta = null, bossRespawn = 360, season = '', known = null, onCommit = null, unhurried = false } = {}) { setSeason(season); this.season = season;
    Object.assign(this, { xpRate, dropRate, dev, onSave, onMeta, known, onCommit, bossRespawn, meta: { guilds: {}, board: {}, ...meta }, spires: new Map(), rift: null, nextRift: 240 });
    this.now = 0; this.players = new Map(); this.zones = {}; this.parties = new Map(); this.scan = 0; this.slow = 0;
    for (const id of MAP_IDS) if (!unhurried) this.zones[id] = new Zone(this, id); else Object.defineProperty(this.zones, id, { configurable: true, enumerable: false, get: () => { const value = new Zone(this, id); Object.defineProperty(this.zones, id, { value, configurable: true, enumerable: true, writable: true }); return value; } }); // an area can be made the first time that somebody asks for it; until then nobody comes across it in a list
    setupKeep(this); setupDerby(this); sweepPost(this);
  }
  makeOne() { const id = MAP_IDS.find((k) => !Object.prototype.propertyIsEnumerable.call(this.zones, k)); return !!id && !!this.zones[id]; } // one more area of a world that was made without hurry; false when there are none left
  nextId() { return EID++; }
  commit(p) { p.snapshot(); if (this.onCommit) this.onCommit(p.c, this.meta); else { this.onSave(p.c); this.onMeta(this.meta); } } // things that changed hands: the bag and the letterbox are kept in one go

  addInstance(id, map, bare) { return (this.zones[id] = new Zone(this, id, map, bare)); }
  dropInstance(z) { delete this.zones[z.id]; }
  join(c, send, quiet) {
    const old = this.players.get(c.name.toLowerCase()); if (old) this.leave(old);
    const p = new Player(this, c, send); if (quiet) p.guest = true;
    this.players.set(c.name.toLowerCase(), p);
    onJoin(this, p); p.recompute(); p.enter(c.map, c.x, c.y); if (p.guild) sendGuild(this, p); postJoin(p);
    if (!quiet) this.all({ t: 'sys', m: `${c.name} enters the world.` }, p);
    return p;
  }
  elite(m, k) { return makeElite(m, k); }
  board(k, p, v) { rank(this, k, p, v); }
  later1(z, sec, f) { z.later.push({ t: this.now + sec, f }); }
  leave(p) {
    if (p.gone) return; closeShop(p); duelOff(p, 'left'); if (p.z.map === 'derby') leaveDerby(this, p); p.gone = true; if (p.z.war) warLeft(p);
    p.endTrade(); p.snapshot(); this.onSave(p.c);
    if (p.party) this.partyLeave(p);
    for (const s of [...p.z.sums]) if (s.owner === p) p.z.remove(s);
    p.z.remove(p); this.players.delete(p.c.name.toLowerCase());
  }
  all(m, except) { for (const p of this.players.values()) if (p !== except) p.send(m); }
  saveAll() { this.onMeta(this.meta); for (const p of this.players.values()) { p.snapshot(); this.onSave(p.c); } }

  tick(dt) {
    this.now += dt; const now = this.now;
    const scan = (this.scan += dt) >= 0.2; if (scan) this.scan = 0;
    const slow = (this.slow += dt) >= 1; if (slow) this.slow = 0;
    for (const z of Object.values(this.zones)) { if (this.dev) { this.tickZone(z, dt, now, slow, scan); continue; } try { this.tickZone(z, dt, now, slow, scan); } catch (e) { console.error(`${z.map} tripped`, e); } } // one place at a time: what goes wrong in one does not stop the others
    tickDerby(this, dt, now); tickWars(this, dt, now); if (slow) { tickWorld(this, now); tickHappen(this, now); tickNines(this); tickRumps(this); tickPost(this, now); overdue(this, now); tickDuels(this, now); tickCup(this, now); tickWarQ(this, now); for (const p of this.players.values()) taleSpots(p, now); }
    if (slow) for (const pt of this.parties.values()) this.partySync(pt);
  }
  tickZone(z, dt, now, slow, scan) {
    for (let i = z.respawn.length - 1; i >= 0; i--) if (z.respawn[i].t <= now) { const r = z.respawn.splice(i, 1)[0]; z.spawnMob(r.id, r.x, r.y); if (MOBS[r.id].boss) this.all({ t: 'sys', c: 'boss', m: `${MOBS[r.id].name} has awakened in ${z.def.name}.` }); }
    if (!z.players.size) return;
    for (let i = z.later.length - 1; i >= 0; i--) if (z.later[i].t <= now) z.later.splice(i, 1)[0].f();
    for (const p of [...z.players]) this.tickPlayer(p, dt, now, slow);
    if (z.stage) { z.stage.tick(dt, now); if (z.stage.closed) return; }
    if (z.happen) z.happen.tick(dt, now); if (z.sail) tickSail(z, dt, now);
    if (!z.hold) for (const m of [...z.mobs]) if (z.mobs.has(m)) this.tickMob(m, dt, now, slow, scan);
    for (const s of [...z.sums]) this.tickSummon(s, now, dt);
    for (const f of [...z.fields]) this.tickField(f, now);
    for (const d of [...z.drops]) if (d.until < now) z.remove(d);
    if (scan) for (const p of z.players) this.view(p);
  }
  view(p) {
    for (const e of p.z.ents.values()) {
      const v = e === p || e.seen || (Math.abs(e.x - p.x) < VIEW && Math.abs(e.y - p.y) < VIEW && !(e.hidden && e !== p && !(p.party && p.party === e.party)));
      if (v && !p.known.has(e.id)) { p.known.add(e.id); p.stale.delete(e.id); p.send({ t: 'sp', e: this.pub(e) }); } else if (!v && (p.known.delete(e.id) || p.stale.delete(e.id))) p.send({ t: 'de', i: e.id, w: 0 });
    }
  }
  pub(e) {
    const o = { i: e.id, k: e.k, x: +e.x.toFixed(2), y: +e.y.toFixed(2) };
    if (e.k === 'd') return { ...o, it: e.item.id, n: e.item.n || 1, r: e.item.r || 0, cr: e.cr || 0 };
    if (e.k === 'v') return { ...o, ...vesselLook(e) }; if (e.actor) return { ...o, act: 1, n: e.name, d: e.d, p: e.path || null, v: +this.speedOf(e).toFixed(2), hp: Math.ceil(e.hp), mx: e.hpMax, ...(e.sprite ? { s: e.sprite } : {}), ...(e.mob ? { b: e.mob } : {}), ...(e.like || {}), ...(e.scale ? { sc: e.scale } : {}), ...(e.guise ? { gz: e.guise } : {}), ...(e.perch ? { perch: e.perch } : {}), ...(e.ghost === true ? { gh: 1 } : {}), ...(e.ride ? { mo: e.ride } : {}), ...(e.bar ? { br: 1 } : {}), ...(e.down ? { dead: 1 } : {}), ...(e.tint ? { ti2: e.tint } : {}), ...(e.use ? { u: e.use, ...(e.far ? { fr: 1 } : {}) } : {}), ...(e.mute ? { q: 1 } : {}), ...(e.wears ? { cy: e.wears } : {}), ...(e.glow ? { gw: e.glow } : {}) };
    if (e.k === 'n') return { ...o, npc: e.npc.id, n: e.npc.name, s: e.npc.sprite, d: e.npc.d, role: e.npc.role };
    if (e.k === 'g') return { ...o, s: e.s, nd: e.node ? 1 : 0, rf: e.rift ? 1 : 0, ...(e.st1 ? { st1: 1, ...(e.use ? { u: e.use, ...(e.far ? { fr: 1 } : {}) } : {}), ...(e.glow ? { gw: e.glow } : {}), ...(e.scale ? { sc: e.scale } : {}), ...(e.lift ? { lf: e.lift } : {}), ...(e.lit ? { lt: 1 } : {}), ...(e.legs ? { legs: 1 } : {}), ...(e.odd ? { od: e.odd } : {}), ...(e.stray ? { sy: e.stray } : {}), ...(e.label ? { lb: e.label } : {}), ...(e.near ? { nr: e.near } : {}), ...(e.perch ? { perch: e.perch } : {}) } : {}), ...(e.hf != null ? { hf: 1, fl: e.fl, fg: e.fg, use: e.use, ...(e.tk ? { tk: e.tk } : {}) } : {}) };
    Object.assign(o, { hp: Math.ceil(e.hp), mx: e.hpMax, d: e.d, st: Object.keys(e.st || {}), p: e.path || null, v: +this.speedOf(e).toFixed(2) });
    if (e.k === 'm') return { ...o, m: e.mob, ...(e.like || {}), ...(e.scale ? { sc: e.scale } : {}), ...(e.elite ? { el: e.elite } : {}), ...(e.level !== MOBS[e.mob].level ? { lv: e.level } : {}), ...(e.side ? { fr: e.tag } : {}), ...(e.wanted ? { wn: 1 } : {}), ...(e.M.name !== MOBS[e.mob].name && !e.elite ? { n: e.M.name } : {}) };
    if (e.k === 's') return { ...o, n: e.fel ? e.nm : `${e.owner.c.name}'s ${e.nm}`, ...(e.fel ? { fe: e.fel, ...(e.scale !== 1 ? { sc: e.scale } : {}) } : {}), ...(e.walk ? { w: 1 } : {}), s: e.sprite, ...(e.big && e.big !== 1 ? { sc: e.big } : {}), o: e.owner.id, ...(e.like || {}) };
    const c = e.c; return { ...o, n: c.name, l: c.line, tr: trOf(c), sx: c.sex, h: c.hair, dy: c.dye, lv: c.level, sit: e.sit ? 1 : 0, dead: e.dead ? 1 : 0, ...(e.mini ? { sc: 0.66 } : {}), ...(e.morph ? { mf: e.morph } : e.skin ? { mf: e.skin.m, ...(e.skin.sc !== 1 && !e.mini ? { sc: e.skin.sc } : {}) } : {}), ...(e.guise ? { gz: e.guise } : {}), ...(e.boat ? { bt: boatLook(e.boat) } : {}), pt: e.party ? e.party.id : 0, hid: e.hidden ? 1 : 0, bf: Object.keys(e.buffs), ...look(e) };
  }
  // ---- movement
  speedOf(e) { let s = e.k === 'p' ? e.D.speed * (e.carry ? 0.72 : 1) * (e.boost || 1) : e.speed || 0; if (e.st && e.st.slow) s *= 0.55; if (e.k === 'm' && e.tgt) s *= 1.45; return s; }
  stuck(e) { for (const k in e.st) if (STATUS[k].stop || STATUS[k].root) return true; return false; }
  stunned(e) { for (const k in e.st) if (STATUS[k].stop) return true; return false; }
  walk(e, path) { e.path = path && path.length ? path : null; e.z.near(e, { t: 'mv', i: e.id, x: +e.x.toFixed(2), y: +e.y.toFixed(2), p: (path || []).map(([x, y]) => [+x.toFixed(2), +y.toFixed(2)]), v: +this.speedOf(e).toFixed(2) }); }
  halt(e) { if (e.path) this.walk(e, null); }
  warpTo(e, x, y) { e.path = null; e.x = x; e.y = y; e.z.near(e, { t: 'tp', i: e.id, x: +x.toFixed(2), y: +y.toFixed(2) }); }
  step(e, dt) {
    if (e.k === 'p') e.movedAt = this.now;
    let left = this.speedOf(e) * dt;
    while (e.path && left > 0) { const [tx, ty] = e.path[0], dx = tx - e.x, dy = ty - e.y, d = Math.hypot(dx, dy); if (d <= left) { e.x = tx; e.y = ty; left -= d; e.path.shift(); if (!e.path.length) e.path = null; } else { e.x += (dx / d) * left; e.y += (dy / d) * left; left = 0; } }
  }
  shove(e, fx, fy, d) { // knockback (positive) or pull (negative) relative to a point
    if (e.boss || !d) return; const L = Math.hypot(e.x - fx, e.y - fy) || 1; if (d < 0) d = -Math.min(-d, Math.max(0, L - 0.4));
    const ux = (e.x - fx) / L, uy = (e.y - fy) / L; let q = 0; const s = Math.sign(d);
    while (q < Math.abs(d) && walkable(e.z.m, e.x + ux * s * (q + 0.25), e.y + uy * s * (q + 0.25))) q += 0.25;
    if (q) this.warpTo(e, e.x + ux * s * q, e.y + uy * s * q);
  }
  // ---- combat
  hostile(a, b) {
    if (!b || b.gone || b.dead || b.z !== a.z || a === b) return false;
    const pa = a.k === 's' ? a.owner : a, pb = b.k === 's' ? b.owner : b; if (a.z.war) return !!warHostile(a, b); if (a.z.keep || a.side) { const v = keepHostile(a, b); if (v != null) return v; }
    if (pa.k === 'p' && b.k === 'm') return true;
    if (a.k === 'm') return b.k === 'p' || b.k === 's';
    if (pa.k === 'p' && pb.k === 'p' && pa.duel) return duelists(pa, pb) && !b.hidden;
    if (pa.k === 'p' && pb.k === 'p') return a.z.def.pvp && pa !== pb && !(pa.party && pa.party === pb.party) && !b.hidden;
    return false;
  }
  targets(a, x, y, r) { const out = []; for (const e of a.z.ents.values()) if ((e.k === 'm' || e.k === 'p') && Math.hypot(e.x - x, e.y - y) <= r + (e.boss ? 0.8 : 0.2) && this.hostile(a, e)) out.push(e); return out; }
  combat(e) { return e.k === 'p' ? e.D : e.k === 's' ? e.owner.D : e; }
  face(a, b) { a.d = dirOf(b.x - a.x, b.y - a.y); }
  strike(a, b, o = {}) { // one attack or skill on one target, possibly several hits
    const A = this.combat(a), B = this.combat(b), hits = o.hits || 1, el = o.el || (a.k === 'm' ? a.el : A.endow) || 'neutral', list = [], frozen = !!(b.st && b.st.freeze), slept = !!(b.st && b.st.sleep); if (slept) this.cure(b, 'sleep');
    let crit = false, any = false; const hero = b.k === 'm' && !a.fel ? (a.k === 'p' ? a : a.owner && a.owner.k === 'p' ? a.owner : null) : null, deal = hero ? dealOf(hero.c) : 1;
    for (let i = 0; i < hits; i++) {
      const cr = !o.mag && Math.random() * 100 < (A.crit || 1) + (o.crit || 0); const blind = a.st && a.st.blind ? 30 : 0;
      if (!cr && !o.mag && !o.sure && Math.random() > hitChance(A.hit - blind, B.flee)) { list.push(0); continue; }
      let mult = (o.mult || 1) * deal; if (o.execute) mult *= 1 + o.execute * (1 - b.hp / b.hpMax) * 1.6; if (o.bonus && b.st && o.bonus[0].some((x) => b.st[x])) mult *= 1 + o.bonus[1] / 100; if (A.rage && a.k === 'p') mult *= 1 + A.rage / 100 * (1 - a.hp / a.hpMax); if (b.st && b.st.mark) mult *= 1.2; if (hero && a.k === 'p' && a.skin && a.skin.k === 'borrowshape') mult *= kin(a, b, el); if (b.guard > this.now) mult *= 0.2; if (b.fel) mult *= o.k === 'slam' ? 0.45 : 0.8;
      let d = damage(A, { ...B, el: b.k === 'm' ? (b.st.freeze ? 'frost' : b.el) : 'neutral', race: b.k === 'm' ? b.race : 'humanoid', boss: b.boss, hp: b.hp }, { mult, mag: o.mag, el, crit: cr });
      if (a.k !== 'm' && b.k === 'p') d = Math.max(1, Math.floor(a.z.war ? Math.min(d * warScale(a, b), b.hpMax * 0.36 / hits) : d * duelScale(a, b))); // PvP damping
      list.push(d); crit = crit || cr; any = true;
    }
    if (any && inAir(this, b)) { list.fill(0); any = crit = false; } // jumped aside
    const sum = list.reduce((q, v) => q + v, 0);
    a.z.near(b, { t: 'dmg', a: a.id, b: b.id, d: list, c: crit ? 1 : 0, el, k: o.k || 0, hp: Math.max(0, Math.ceil(b.hp - sum)) });
    if (any) {
      if (o.status && Math.random() < o.status[1]) this.afflict(b, o.status[0], o.status[2], a);
      if (a.k === 'p') {
        if (A.lifesteal && !o.mag) a.heal(sum * A.lifesteal / 100, true);
        const wp = !o.relic && a.c.equip.weapon, I = wp && ITEMS[wp.id]; if (I && I.proc) trigger(this, a, b, crit ? 'crit' : 'hit', I);
        for (const s of a.statusp) if (Math.random() < s[1]) this.afflict(b, s[0], s[2], a);
        if (!o.relic && a.fxOn) { a.lastBlow = this.now; const x = { sum, el, k: o.k || 0, slept }; if (crit) { trip(this, a, 'crit', b, x); talk(a, 'crit', 0.02, 50); } trip(this, a, 'hit', b, x); }
      } else if (a.k === 's' && a.owner.fxOn) trip(this, a.owner, 'pet', b, { sum, el });
      if (b.k === 'p' && b.fxOn) trip(this, b, 'hurt', a, { sum, el });
      if (b.k === 'p' && a.k !== 's' && b.c.equip.weapon && ITEMS[b.c.equip.weapon.id].proc?.on === 'hurt') trigger(this, b, a, 'hurt', ITEMS[b.c.equip.weapon.id]);
      if (b.k === 'p' && B.reflect && a.k === 'm' && !o.mag && dist(a, b) < 3) this.hurt(b, a, Math.max(1, Math.floor(sum * B.reflect / 100)), true);
      if (a.leech && a.k === 'm') { a.hp = Math.min(a.hpMax, a.hp + sum * 2); a.z.near(a, { t: 'hp', i: a.id, hp: Math.ceil(a.hp) }); }
      this.hurt(a, b, sum); if (b.k === 'm' && a.k !== 'm' && !this.reacting) touch(this, a, b, { el, mag: o.mag, k: o.k, frozen });
    } else { this.provoke(b, a); if (b.k === 'p' && b.fxOn) trip(this, b, 'dodge', a); }
    return sum;
  }
  provoke(b, a) { if (b.march) return; const src = a.k === 's' ? a.owner : a; if (b.k === 'm' && !b.M.still && (!b.tgt || (b.raid && b.tgt.k === 'm' && Math.random() < 0.5)) && (src.k === 'p')) { b.tgt = src; b.path = null; b.back = false; if (b.M.as) for (const m of b.z.mobs) if (m.mob === b.mob && !m.tgt && dist(m, b) < 7) { m.tgt = src; m.back = false; } } }
  hurt(a, b, d, show = false) {
    if (b.dead || b.hp <= 0 || b.glide) return;
    if (b.low && (b.ward || b.hp - d < b.low)) { d = b.ward ? 0 : Math.max(0, b.hp - b.low); b.z.near(b, { t: 'hp', i: b.id, hp: Math.ceil(b.hp - d) }); } // the big one of a scene, between rounds
    if (b.tame && d > 0) { d = b.tame(a, d); if (b.hp > d) b.z.near(b, { t: 'hp', i: b.id, hp: Math.ceil(b.hp - d) }); } // a dark on its way up Lamplighter's Lane
    if (b.wall > 0 && d > 0) { const q = Math.min(b.wall, d); b.wall -= q; d -= q; b.z.near(b, { t: 'wal', i: b.id, a: Math.round(q), n: Math.round(b.wall) }); }
    if (b.k === 'p' && b.D.nott && d >= b.hp && !b.duel && this.now >= (b.nottAt || 0)) { b.nottAt = this.now + 150; d = 0; b.hp = Math.max(b.hp, b.hpMax * b.D.nott / 100); b.grace = this.now + 2; b.z.near(b, { t: 'fx', k: 'nottoday', i: b.id, b: b.id, x: +b.x.toFixed(2), y: +b.y.toFixed(2), d: b.d }); b.note('Not today.', 'good'); }
    if (b.k === 'p' && b.skin && d >= b.hp && spared(this, b)) d = 0;
    if (b.ouch) b.ouch(a, d, show); if (b.soft) d = Math.round(d * 1.6); else if (b.sig && !show) d = Math.ceil(d * 0.45); b.hp -= d; const src = a && a.k === 's' ? a.owner : a;
    if (show) b.z.near(b, { t: 'dmg', a: 0, b: b.id, d: [d], c: 0, el: 'neutral', k: 'dot', hp: Math.max(0, Math.ceil(b.hp)) });
    if (b.st && b.st.freeze && !show && Math.random() < 0.35) this.cure(b, 'freeze');
    if (b.k === 'm') {
      if (src && src.k === 'p') { b.dmgBy.set(src.c.name, (b.dmgBy.get(src.c.name) || 0) + Math.min(d, d + Math.min(0, b.hp))); this.provoke(b, a); }
      if (b.side && src && src.k === 'm' && !b.stone && (!b.tgt || b.tgt.stone)) b.tgt = src;
      if (b.hp <= 0) { if (!b.habs.length || !habitDying(this, b)) this.killMob(b, src); } else if (b.habs.length) { habitHurt(this, b, a); }
      if (b.hp > 0 && b.boss && b.M.adds && !b.called && b.hp < b.hpMax * 0.5) { b.called = true; for (let i = 0; i < b.M.adds[1]; i++) { const [x, y] = b.z.freeSpot(b.x, b.y, 4); b.z.spawnMob(b.M.adds[0], x, y, { tgt: b.tgt, once: true }); } b.z.at(b.x, b.y, { t: 'say', i: b.id, m: 'RISE!' }); }
    } else if (b.k === 'p') { b.sit && b.setSit(false); if (b.fxOn && b.fxOn.low && b.hp > 0 && b.hp < b.hpMax * 0.35 && b.hp + d >= b.hpMax * 0.35) trip(this, b, 'low', a && a.k !== 'p' && a.hp > 0 ? a : null); b.lastHit = this.now; if (b.z.war) warHurt(b, src, d); if (b.mount) unmount(b); if (b.hidden) b.unhide(); if (b.hp <= 0) { if (!b.duel || !duelBlow(this, b, src)) this.killPlayer(b, src); } else b.meHp(); } else if (b.k === 's' && b.hp <= 0) { if (b.fel) fellowFell(this, b); b.z.remove(b, 1); }
  }
  afflict(b, k, sec, a) {
    if (b.dead || b.hp <= 0 || (b.k === 's' && !b.walk)) return; if (b.boss) { if (Math.random() > 0.3) return; sec *= 0.5; }
    if (b.k === 'p') sec *= Math.max(0.3, 1 - b.D.s.vit / 150);
    const A = a ? this.combat(a) : null, src = a && a.k === 's' ? a.owner : a;
    const fresh = !b.st[k]; b.st[k] = { until: this.now + sec, next: this.now + 1, src, dot: STATUS[k].dot ? Math.max(1, Math.floor(b.k === 'p' ? b.hpMax * STATUS[k].dot : Math.max(A ? Math.max(A.atk, A.matk) * 0.3 : 1, 1))) : 0 };
    if (STATUS[k].stop || STATUS[k].root) { this.halt(b); if (STATUS[k].stop) { b.castNow = null; } }
    if (fresh) b.z.near(b, { t: 'st', i: b.id, k, on: 1, ms: sec * 1000 }); if (b.k === 'm' && a && a.k !== 'm') ail(this, a, b, k);
  }
  cure(b, k) { if (b.st[k]) { delete b.st[k]; b.z.near(b, { t: 'st', i: b.id, k, on: 0 }); } }
  tickStatus(e, now) {
    for (const k in e.st) { const s = e.st[k]; if (s.until <= now) { this.cure(e, k); continue; } if (s.dot && s.next <= now) { s.next += 1; if (e.k === 'p' && e.hp <= s.dot) continue; this.hurt(s.src && !s.src.gone ? s.src : null, e, s.dot, true); if (e.hp <= 0) return; } }
  }
  killMob(m, killer) {
    if (m.boss) signOff(m);
    if (m.stone) return breakStone(this, m, killer); const z = m.z; m.dead = true; if (m.habs.length) habitDead(this, m); const kept = guardBack(this, m); z.remove(m, 1);
    if (!m.once && !kept) z.respawn.push({ id: m.mob, t: this.now + (m.boss ? this.bossRespawn : 9 + Math.random() * 9), ...(m.boss ? { x: m.hx, y: m.hy } : {}) });
    const total = [...m.dmgBy.values()].reduce((a, b) => a + b, 0) || 1, xp = mobXp(m.level) * m.M.xp * this.xpRate * (m.xpk || (m.once ? 0.6 : 1)), shares = new Map();
    for (const [name, d] of m.dmgBy) {
      const p = this.players.get(name.toLowerCase()); if (!p || p.z !== z || p.dead) continue;
      const mates = p.party ? p.party.m.filter((q) => q.z === z && !q.dead && dist(q, m) < 28) : [p]; if (!mates.includes(p)) mates.push(p);
      const part = (d / total) * (1 + 0.15 * (mates.length - 1)) / mates.length;
      for (const q of mates) shares.set(q, (shares.get(q) || 0) + part);
    }
    for (const [p, s] of shares) {
      const gap = p.c.level - m.level, k = gap > 8 ? Math.max(0.1, 1 - (gap - 8) * 0.08) : gap < -12 ? 0.6 : 1;
      const b = 1 + (p.D.xpp || 0) / 100; p.gain(xp * s * k * b, xp * s * k * 0.85 * b); p.questKill(m.mob, z.map);
    }
    onKill(this, m, shares, killer); if (killer && killer.k === 'p' && killer.fxOn) trip(this, killer, 'kill', m); if (m.once && !m.loot) return;
    let owner = killer && killer.k === 'p' ? killer : null, best = 0; for (const [n, d] of m.dmgBy) if (d > best) { best = d; owner = this.players.get(n.toLowerCase()) || owner; }
    if (m.boss && !z.inst) this.all({ t: 'sys', c: 'boss', m: `${m.M.name} was defeated by ${owner ? owner.c.name : 'someone'}.` });
    const luck = (1 + (owner ? owner.D.s.luk : 0) / 200) * (1 + ((owner && owner.D.dropp) || 0) / 100) * (z.inst ? (m.boss ? 0.4 : 0.35) : 1) * (m.elite ? 1.6 : 1), drop = (item, cr = 0) => { const [x, y] = z.freeSpot(m.x, m.y, m.boss ? 2.4 : 0.9); const e = z.add({ id: EID++, k: 'd', item, cr, x, y, owner: owner && owner.c.name, party: owner && owner.party, free: this.now + 10, until: this.now + 60 }); z.drops.add(e); };
    if (Math.random() < 0.6 || m.boss) drop({ id: 'credits', n: 1 }, Math.floor((m.level * 2.6 + 6) * (0.7 + Math.random() * 0.6) * (m.boss ? (z.inst ? 6 : 40) : m.elite ? (m.elite === 'gold' ? 30 : 6) : 1)));
    for (const [id, ch, lo, hi] of dropsOf(m.M)) if (Math.random() < ch * this.dropRate * luck) drop(ITEMS[id].kind === 'gear' ? this.roll(id) : { id, n: lo + Math.floor(Math.random() * (hi - lo + 1)) });
    const pool = gearDropPool(m.M), rate = gearDropRate(m.M), rolls = z.inst ? (m.boss ? 1 : 0) : m.boss ? rate : m.elite ? 1 + (m.elite === 'gold') : Math.random() < rate * this.dropRate * luck ? 1 : 0;
    if (m.elite && Math.random() < 0.35) drop({ id: 'riftshard', n: 1 });
    if (owner && !z.inst && wantsOil(owner.c) && Math.random() < (m.elite ? 0.1 : 0.012)) drop({ id: 'lampoil', n: 1 }); if (owner && !z.inst && wantsTimber(owner.c) && Math.random() < (m.boss ? 1 : m.elite ? 0.5 : 0.07)) drop({ id: 'timber', n: m.boss ? 3 : 1 });
    for (let i = 0; i < rolls; i++) drop(this.roll(pool[Math.floor(Math.random() * pool.length)]));
  }
  roll(id, up = 0.12) { return { id, u: uid(), r: ITEMS[id].slot !== 'costume' && Math.random() < up ? 1 + Math.floor(Math.random() * 3) : 0, c: [] }; }
  killPlayer(p, by) {
    if (p.z.war) return warFell(this, p, by); unmount(p); if (p.duel) endDuel(this, p.duel, null, 'time');
    endWork(p); count(p, 'deaths'); if (by && by.k === 'p') count(by, 'pvp');
    p.dead = true; p.hp = 0; p.path = null; p.carry = ''; p.tgt = null; p.intent = null; p.castNow = null; p.endTrade(); for (const k in p.st) this.cure(p, k); p.buffs = {}; p.recompute();
    p.hp = 0; let lost = 0; if (p.c.level >= 10 && !p.z.def.pvp && !p.z.inst) { lost = Math.min(p.c.xp, Math.floor(needBase(p.c.level) * 0.01)); p.c.xp -= lost; }
    onFell(p, by); talk(p, 'down', 0.8); p.z.near(p, { t: 'die', i: p.id }); p.me(); if (p.z.stage) return p.z.stage.fell(p); if (p.carry) { p.carry = ''; p.z.near(p, { t: 'sc', a: 'carry', i: p.id, k: '' }); } p.send({ t: 'dead', by: by ? (by.k === 'p' ? by.c.name : by.M && by.M.name) : 'your wounds', lost });
    if (by && by.k === 'p') this.all({ t: 'sys', c: 'pvp', m: `${by.c.name} defeated ${p.c.name} in ${p.z.def.name.replace(/^The /, 'the ')}.` });
    for (const m of p.z.mobs) if (m.tgt === p) { m.tgt = null; m.back = true; }
  }

  // ---- player tick
  tickPlayer(p, dt, now, slow) {
    this.tickStatus(p, now); if (p.dead) return;
    let changed = false; for (const k in p.buffs) if (p.buffs[k].until <= now) { delete p.buffs[k]; changed = true; if (k === 'cloak') p.unhide(); p.z.near(p, { t: 'bf', i: p.id, k, on: 0 }); }
    if (changed) p.recompute(true);
    if (p.dig) tickDig(this, p, now);
    if ((p.glide || p.z.m.pads) && tickGlide(this, p, now)) return;
    if (p.hopB) { if (now < p.hopB) return; p.hopB = 0; if (p.hopGo) { const m = p.hopGo; p.hopGo = null; OPS.move(p, m, now); } }
    if (p.path && !p.castNow && !this.stuck(p)) { this.step(p, dt); if (p.known.size && !p.busy && !p.tgt && !p.intent) this.portal(p, now); /* whoever is after a monster is not travelling */ }
    if (p.next && !p.castNow && now >= p.next.at) { const n = p.next; p.next = null; if (now < n.end) this.begin(p, n.k, n.o, now); }
    if (p.castNow) { if (p.castNow.t <= now) { const c = p.castNow; p.castNow = null; this.fire(p, c.k, c.l, c.o); } } else if (p.intent) this.runIntent(p, now); else if (p.tgt && now >= (p.hopWait || 0)) this.autoAttack(p, now);
    tickPlayer2(this, p, now, slow); if (p.c.x2.felOn) tickFellow(p, now); if (slow) { tickProcs(this, p, now); overTick(this, p, now); }
    if ((p.regen += dt) >= 2) {
      p.regen = 0; const k = p.sit ? 3.2 : now - p.lastHit < 5 ? 0.5 : 1;
      if (p.hp < p.hpMax || p.sp < p.D.spMax) { p.hp = Math.min(p.hpMax, p.hp + p.D.hpRegen * k * 2); p.sp = Math.min(p.D.spMax, p.sp + p.D.spRegen * k); p.meHp(); }
    }
    if (slow && (p.tick10 = (p.tick10 || 0) + 1) % 45 === 0) { p.snapshot(); this.onSave(p.c); }
  }
  portal(p, now) {
    if (now < p.portalAt) return;
    for (const g of p.z.m.portals) if (Math.hypot(g.x + 0.5 - p.x, g.y + 0.5 - p.y) < 0.95) {
      const to = buildMap(g.to), back = to.portals.find((q) => q.to === p.z.map) || to.portals[0];
      const lim = MAPS[g.to].lv ? MAPS[g.to].lv[0] - 6 : 0; if (p.c.level < lim) { p.note(`${MAPS[g.to].name} is too dangerous before level ${lim}.`, 'warn'); p.portalAt = now + 3; this.halt(p); return; }
      let x = back.x + 0.5, y = back.y + 0.5; const cx = to.n / 2 - x, cy = to.n / 2 - y, L = Math.hypot(cx, cy) || 1; const [ax, ay] = this.zones[g.to].freeSpot(x + (cx / L) * 2.4, y + (cy / L) * 2.4, 0.8); p.enter(g.to, ax, ay); return;
    }
  }
  autoAttack(p, now) {
    const t = p.tgt; if (!this.hostile(p, t) || t.hp <= 0) { p.tgt = null; this.halt(p); return; }
    if (this.stunned(p)) return; const r = p.D.range + (t.boss ? 0.8 : 0.1), d = dist(p, t);
    if (d > r || (r > 3 && !sight(p.z.m, p.x, p.y, t.x, t.y))) { if (d > 20) { p.tgt = null; return; } this.chase(p, t, now, d > r ? r - 0.3 : 1.5); return; }
    this.halt(p); if (now < p.nextAtk) return;
    p.nextAtk = now + 1 / p.D.aps; this.face(p, t); const crit = p.hidden ? 100 : 0; if (p.hidden) p.unhide();
    p.z.near(p, { t: 'atk', a: p.id, b: t.id, ms: Math.min(700, 1000 / p.D.aps), rg: p.D.range > 3 ? 1 : 0 });
    const o = traits(p.c).magic ? { mag: true, mult: 0.85 } : { crit }; this.strike(p, t, o); if (p.D.dbl && Math.random() * 100 < p.D.dbl && t.hp > 0) this.strike(p, t, o);
  }
  chase(e, t, now, stop) {
    if (now < (e.repath || 0) || this.stuck(e)) return; e.repath = now + 0.35;
    const m = e.z.m; let path = sight(m, e.x, e.y, t.x, t.y) ? [[t.x, t.y]] : findPath(m, e.x, e.y, t.x, t.y, e.k === 'p' ? 1600 : 420); if (!path.length) return;
    // stop short of the target instead of standing on it
    const [lx, ly] = path[path.length - 1], prev = path.length > 1 ? path[path.length - 2] : [e.x, e.y], L = Math.hypot(lx - prev[0], ly - prev[1]);
    if (L > stop) path[path.length - 1] = [lx - ((lx - prev[0]) / L) * stop, ly - ((ly - prev[1]) / L) * stop]; else if (path.length === 1) return;
    this.walk(e, path);
  }
  // ---- skills
  begin(p, k, o, now) {
    const s = SKILLS[k], l = Math.min(int(o.l || 99, 1, 99), p.c.skills[k] || (owns(p.c, k) ? p.c.tier : 0)); if (!s || !l || s.type === 'passive') return;
    if (p.dead || this.stunned(p)) return; if (p.st.silence) return p.note('You are silenced.', 'warn');
    // a key pressed a little early is remembered, and a spell that is on its way is never started over
    const wait = p.castNow ? p.castNow.t - now : Math.max(p.cds[k] || 0, p.gcd || 0) - now; if (wait > 0) { if (p.castNow ? p.castNow.k !== k : wait < 0.6) p.next = { k, o, at: now + wait, end: now + wait + 0.6 }; return; } p.next = null;
    const sp = this.spOf(p, s, l); if (p.sp < sp) return p.note('Not enough SP.', 'warn');
    if (p.sit) p.setSit(false); unmount(p);
    const q = { x: num(o.x), y: num(o.y), id: 0 };
    if (s.aim === 'enemy') { const t = p.z.ents.get(o.id) || p.tgt; if (!this.hostile(p, t) && s.borrow && p.skin) return void undress(p); if (!this.hostile(p, t)) return p.note('Pick a target first.', 'warn'); q.id = t.id; } else if (s.aim === 'ally') { const t = p.z.ents.get(o.id); q.id = t && t.k === 'p' && !t.dead && !this.hostile(p, t) ? t.id : p.id; } else if (s.aim === 'corpse') { const t = p.z.ents.get(o.id); if (!t || t.k !== 'p' || !t.dead) return p.note('Target a fallen ally.', 'warn'); q.id = t.id; } else if (s.aim === 'ground') { if (!walkable(p.z.m, q.x, q.y) && s.blink) return p.note('You cannot go there.', 'warn'); }
    p.intent = { k, l, q, until: now + 6 }; this.runIntent(p, now);
  }
  runIntent(p, now) {
    const { k, l, q, until } = p.intent, s = SKILLS[k]; if (until < now) { p.intent = null; return; } if (this.stunned(p)) return;
    let at = null; if (s.aim === 'enemy' || s.aim === 'ally' || s.aim === 'corpse') { at = p.z.ents.get(q.id); if (!at || at.gone || (s.aim === 'enemy' && !this.hostile(p, at))) { p.intent = null; return; } } else if (s.aim === 'ground') at = q;
    if (at && at !== p) { const r = (s.range || p.D.range) + (at.boss ? 0.8 : 0.15) + (s.range && s.aim === 'enemy' && traits(p.c).range > 7 ? p.D.range - traits(p.c).range : 0); if (dist(p, at) > r || !sight(p.z.m, p.x, p.y, at.x, at.y)) { this.chase(p, at, now, dist(p, at) > r ? r - 0.4 : 1); return; } this.face(p, at); }
    p.intent = null; this.halt(p); if (s.aim === 'enemy' && at.k === 'm') p.tgt = at;
    const cast = skillCast(s, l) * p.D.cast; p.gcd = now + 0.28;
    if (cast > 0.05) { p.castNow = { k, l, o: q, t: now + cast }; p.z.near(p, { t: 'cast', i: p.id, k, ms: Math.round(cast * 1000), x: q.x, y: q.y, b: q.id, r: s.r || s.aoe || 0 }); } else this.fire(p, k, l, q);
  }
  fire(p, k, l, q, free) { // `free`: cast by something that the hero wears
    const s = SKILLS[k], now = this.now, z = p.z, sp = this.spOf(p, s, l); if (!free && p.sp < sp) return;
    const t = q.id ? z.ents.get(q.id) : null; if (s.aim === 'enemy' && !this.hostile(p, t)) return;
    if (s.type === 'summon' && s.aim === 'ground' && !walkable(z.m, q.x, q.y)) return p.note('It needs solid ground.', 'warn');
    if (!free) { p.sp -= sp; const cd = skillCd(s, l) * (1 - p.D.cdp / 100); p.cds[k] = now + cd; p.send({ t: 'cd', k, ms: cd * 1000 }); p.meHp(); p.nextAtk = Math.max(p.nextAtk, now + 0.35); if (s.own) spoke(p, t); }
    let mult = lv(s.mult || 1, l) * (free ? free.mult : 1), cb = 0; if (!free && s.combo && p.lastSk && s.combo[0].includes(p.lastSk[0]) && now - p.lastSk[1] < 4) { mult *= 1 + s.combo[1] / 100; cb = 1; } if (!free) p.lastSk = [k, now]; if (s.far && t) mult *= 1 + s.far / 100 * Math.min(1, dist(p, t) / 9); if (s.still && now - (p.movedAt || 0) > 1 + (s.cast || 0) * 0.5) mult *= 1 + s.still / 100; mult *= suits(p, s); if (s.hpc && !free) { p.hp = Math.max(1, p.hp - p.hpMax * s.hpc / 100); p.meHp(); } const st = s.status ? [s.status[0], lv(s.status[1], l), s.status[2]] : null, mag = free ? strongOf(p).mag : this.magic(p, s), crit = (s.crit || 0) + (p.hidden ? 100 : 0);
    const X = s.aim === 'ground' ? q.x : t ? t.x : p.x, Y = s.aim === 'ground' ? q.y : t ? t.y : p.y;
    if (t && t !== p) this.face(p, t); else if (s.aim === 'ground') this.face(p, q);
    if (p.hidden && k !== 'cloak' && !free) p.unhide();
    const chain = s.chain && t ? this.links(p, t, Math.floor(lv(s.chain, l) + 1e-6)) : null;
    z.near(p, { t: 'fx', k, l, i: p.id, b: q.id || 0, x: +X.toFixed(2), y: +Y.toFixed(2), d: p.d, r: s.aoe || s.r || 0, ...(cb ? { cb } : {}), ...(chain ? { to: chain.map((e) => [+e.x.toFixed(2), +e.y.toFixed(2)]) } : {}) });
    const opts = { k, mult, mag, el: s.elskin && p.skin && p.skin.el !== 'neutral' ? p.skin.el : s.el, hits: s.hits, status: st, crit, execute: s.execute, bonus: s.bonus, sure: mag || !!free || s.type === 'field', relic: !!free };
    if (s.type === 'hit') {
      let list = chain || [t]; if (s.aoe) list = this.targets(p, X, Y, s.aoe); else if (s.pierce) list = this.targets(p, p.x, p.y, 12).filter((e) => { const dx = t.x - p.x, dy = t.y - p.y, L = Math.hypot(dx, dy) || 1, ex = e.x - p.x, ey = e.y - p.y, al = (ex * dx + ey * dy) / L; return al > 0 && Math.abs(ex * dy - ey * dx) / L < 0.9; });
      const go = () => { let sum = 0, first = null; for (const [i, e] of list.entries()) if (this.hostile(p, e)) { first = first || e; sum += this.strike(p, e, chain && i ? { ...opts, mult: mult * 0.85 ** i } : opts); if (s.kb && e.hp > 0) { if (s.kb < 0 && s.aim === 'ground') this.shove(e, X, Y, s.kb); else this.shove(e, p.x, p.y, s.kb); } } if (sum) this.reap(p, s, l, sum, first); if (s.sic || s.pop) this.friends(p, s, l, t, opts); };
      if (s.proj && dist(p, { x: X, y: Y }) > 1.5) z.later.push({ t: now + dist(p, { x: X, y: Y }) / 18, f: () => { if (s.aoe) list = this.targets(p, t && !t.dead ? t.x : X, t && !t.dead ? t.y : Y, s.aoe); go(); } }); else go();
    } else if (s.type === 'field') { const f = { id: EID++, k, l, own: p, z, x: X, y: Y, r: s.r, until: now + lv(s.dur, l), every: s.tick, next: now + (s.trap ? 0 : 0.25), s, opts }; z.fields.add(f); z.at(X, Y, { t: 'fd', i: f.id, k, x: X, y: Y, r: s.r, ms: (f.until - now) * 1000, o: p.id, fw: s.follow ? 1 : 0 }); } else if (s.type === 'heal') {
      const amt = (q_) => (s.pct ? q_.hpMax * lv(s.pct, l) : ((free ? Math.max(p.D.matk, p.D.atk * 0.8) : p.D.matk) * mult + p.c.level * 4) * (1 + p.D.healp / 100));
      const list = s.aim === 'party' ? this.allies(p) : [s.aim === 'self' ? p : t || p]; for (const a of list) a.heal(amt(a)); if (k === 'communion' || s.mend) for (const e of z.sums) if (e.owner === p) { e.hp = Math.min(e.hpMax, Math.ceil(e.hp + e.hpMax * (s.mend ? lv(s.mend, l) : 1))); z.near(e, { t: 'hp', i: e.id, hp: e.hp }); }
      if (s.aim === 'ally' && t && t.k === 'p') for (const m of z.mobs) if (m.tgt === t && !m.boss && Math.random() < 0.15) m.tgt = p;
    } else if (s.type === 'buff') { const mods = {}; for (const m in s.mods) mods[m] = m === 'statusp' ? s.mods[m] : Array.isArray(s.mods[m]) ? lv(s.mods[m], l) : s.mods[m]; for (const a of s.aim === 'party' ? this.allies(p) : [s.aim === 'ally' ? t || p : p]) a.buff(k, lv(s.dur, l), mods, s.stealth); if (s.prop && p.hidden && !p.guise) { p.guise = p.prop = s.prop; z.near(p, { t: 'sc', a: 'guise', i: p.id, k: s.prop }); } if (s.lure) for (const m of this.targets(p, p.x, p.y, lv(s.lure, l))) if (m.k === 'm') { m.tgt = p; m.back = false; m.taunt = now + 5; } if (s.pct) (s.aim === 'party' ? this.allies(p) : [p]).forEach((a) => a.heal(a.hpMax * lv(s.pct, l))); } else if (s.type === 'taunt') { for (const m of this.targets(p, p.x, p.y, lv(s.r, l))) if (m.k === 'm') { m.tgt = p; m.back = false; m.taunt = now + 5; } } else if (s.type === 'cleanse') { const a = t || p; for (const x in a.st) this.cure(a, x); a.heal(a.hpMax * 0.05); } else if (s.type === 'res') { if (t && t.dead) { t.rise(lv(s.pct, l)); t.note(`${p.c.name} brought you back.`, 'good'); } } else if (s.type === 'dash') this.dash(p, t, s, l, q, opts);
    else if (s.type === 'shape') { const was = p.skin; turn(this, p, k, l, t); if (!free && (!p.skin || p.skin === was)) { p.sp = Math.min(p.D.spMax, p.sp + sp); p.cds[k] = now + 0.8; p.send({ t: 'cd', k, ms: 800 }); p.meHp(); } } else if (s.type === 'summon') {
const most = Math.floor(lv(s.count || (s.mega ? 1 : 2), l) + 1e-6), mine = [...z.sums].filter((e) => e.owner === p && e.sk === k && !e.free === !free); for (let i = 0; i < Math.min(most, s.atonce || 1); i++) {
      while (mine.length >= Math.max(1, most)) z.remove(mine.shift(), 1);
      const [x, y] = s.walk ? z.freeSpot(p.x, p.y, 1.6) : [q.x, q.y], hp = Math.floor(p.hpMax * (s.hpk || (s.mega ? 0.8 : 0.4)));
      const one = z.add({ id: EID++, k: 's', owner: p, sk: k, x, y, d: p.d, hp, hpMax: hp, mega: !!s.mega, sprite: s.spirit || (s.mega ? 'siegeturret' : 'turret'), nm: s.nm || (s.spirit ? s.spirit.slice(6) : 'turret'), ...(s.self && p.skin ? { sprite: p.skin.m, big: p.skin.sc } : s.self ? { like: { l: p.c.line, tr: trOf(p.c), sx: p.c.sex, h: p.c.hair, dy: p.c.dye } } : {}), until: now + (free ? 15 : lv(s.dur, l)), ...(free ? { free: 1, best: mag } : {}), mult, aoe: s.aoe, next: now + 0.6, st: {}, speed: s.walk || 0, walk: !!s.walk, sp: s, path: null }); z.sums.add(one); mine.push(one); }
    }
    if (s.shed && p.skin && !free) { undress(p); p.heal(p.hpMax * lv(s.shed, l)); }
    if (!free && p.fxOn) trip(this, p, 'skill', t && t !== p ? t : null, { s, sk: k, k, l, q, t, el: s.el || 'neutral' });
  }
  // whoever walks with this hero lends a hand: they jump on the target, or they go off with a bang
  friends(p, s, l, t, opts) {
    const z = p.z, own = [...z.sums].filter((e) => e.owner === p && e.walk && !e.sp.mends), m = lv(s.sic || s.pop, l) * (1 + p.D.sump / 100) * Math.min(1, 4 / Math.max(1, own.length)) ** 0.5; let n = 0;
    for (const e of own) {
      if (s.sic) { if (!this.hostile(p, t)) return; e.tgt = t; if (dist(e, t) > 11) continue; z.near(e, { t: 'fx', k: 'sic', i: e.id, b: t.id, x: +t.x.toFixed(2), y: +t.y.toFixed(2), d: e.d }); this.strike(p, t, { mult: m * (e.mega ? 2 : 1), mag: opts.mag, el: e.sp.el, sure: true, k: 'sic' }); }
      else if (!e.mega) { const [x, y] = [e.x, e.y]; z.remove(e, 1); z.near(p, { t: 'fx', k: 'pop', i: p.id, b: 0, x: +x.toFixed(2), y: +y.toFixed(2), r: 2.4 }); if (++n < 12) for (const q of this.targets(p, x, y, 2.4)) this.strike(p, q, { mult: m, mag: opts.mag, el: e.sp.el, sure: true, k: 'pop' }); }
    }
  }
  magic(p, s) { return s.dmg === 'mag' || (s.dmg === 'any' && !!traits(p.c).magic); }
  spOf(p, s, l) { return Math.max(1, Math.round(skillSp(s, l) * (1 - p.D.spc / 100))); }
  // what jumps from one enemy to the next: always the nearest one that has not been hit yet
  links(p, t, n) { const out = [t]; while (out.length < n) { const a = out[out.length - 1]; let b = null, bd = 5; for (const e of this.targets(p, a.x, a.y, 5)) { const d = dist(a, e); if (!out.includes(e) && d < bd) { bd = d; b = e; } } if (!b) break; out.push(b); } return out; }
  // what comes back from a blow: health for the hero (or for everybody near), and sometimes a purse
  reap(p, s, l, sum, t) {
    if (p.dead || p.gone) return; if (s.drain) { const v = Math.min(sum * lv(s.drain, l) / 100, p.hpMax * 0.3) * (1 + p.D.healp / 200); for (const a of s.share ? this.allies(p) : [p]) a.heal(v); }
    if (s.steal && t && t.k === 'm' && !t.robbed) { t.robbed = true; const n = Math.floor((t.level * 2 + 5) * lv(s.steal, l) * (t.boss ? 6 : 1)); p.c.cr += n; p.send({ t: 'got', it: 'credits', n }); p.bag(); }
  }
  crew(z) { runCrew(this, z); }
  recruit(o) { return recruit(this, o); }
  allies(p) { return p.z.war ? warAllies(p) : p.party ? p.party.m.filter((q) => q.z === p.z && !q.dead && dist(q, p) < 16) : [p]; }
  dash(p, t, s, l, q, opts) {
    const m = p.z.m;
    if (s.blink) { let f = 1; const dx = q.x - p.x, dy = q.y - p.y; while (f > 0.1 && !walkable(m, p.x + dx * f, p.y + dy * f)) f -= 0.1; this.warpTo(p, p.x + dx * f, p.y + dy * f); if (s.aoe) { let sum = 0, one = null; for (const e of this.targets(p, p.x, p.y, s.aoe)) { one = one || e; sum += this.strike(p, e, opts); if (s.kb && e.hp > 0) this.shove(e, p.x, p.y, s.kb); } if (sum) this.reap(p, s, l, sum, one); } return; }
    if (!t) return; const dx = t.x - p.x, dy = t.y - p.y, L = Math.hypot(dx, dy) || 1;
    if (s.back) { this.strike(p, t, opts); let b = 0; while (b < s.back && walkable(m, p.x - (dx / L) * (b + 0.5), p.y - (dy / L) * (b + 0.5))) b += 0.5; this.warpTo(p, p.x - (dx / L) * b, p.y - (dy / L) * b); return; }
    let x = t.x + (dx / L) * (s.behind ? 1 : -1), y = t.y + (dy / L) * (s.behind ? 1 : -1); if (!walkable(m, x, y)) [x, y] = p.z.freeSpot(t.x, t.y, 1.2); this.warpTo(p, x, y); this.face(p, t); let sum = this.strike(p, t, opts); if (s.aoe) for (const e of this.targets(p, t.x, t.y, s.aoe)) if (e !== t) sum += this.strike(p, e, opts); if (sum) this.reap(p, s, l, sum, t);
  }
  tickField(f, now) {
    const s = f.s, z = f.z; if (f.until <= now || f.own.gone || f.own.z !== z || (s.follow && f.own.dead)) { z.fields.delete(f); z.at(f.x, f.y, { t: 'fe', i: f.id }); return; }
    if (s.follow) { f.x = f.own.x; f.y = f.own.y; } if (now < f.next) return; f.next = now + (f.every || 0.15);
    const list = this.targets(f.own, f.x, f.y, f.r);
    if (s.trap) { if (!list.length) return; f.until = 0; z.at(f.x, f.y, { t: 'fx', k: f.k, l: f.l, i: f.own.id, b: 0, x: f.x, y: f.y, trig: 1, r: f.r }); }
    if (s.heals) { for (const a of this.allies(f.own)) if (Math.hypot(a.x - f.x, a.y - f.y) <= f.r) a.heal((f.own.D.matk * lv(s.mult, f.l) + f.own.c.level * 2 + (s.pct ? a.hpMax * lv(s.pct, f.l) : 0)) * (1 + f.own.D.healp / 100)); for (const e of list) if (e.k === 'm' && (e.race === 'undead' || e.el === 'void')) this.strike(f.own, e, { ...f.opts, mag: true }); return; }
    for (const e of list) { this.strike(f.own, e, f.opts); if (s.pull && e.hp > 0) this.shove(e, f.x, f.y, -s.pull * (f.every || 0.5)); }
  }
  // Spirits walk with their caller, bite what the caller fights, and the moth looks after whoever is hurt.
  tickSpirit(s, now, dt) {
    const p = s.owner, S = s.sp, z = s.z, away = dist(s, p); this.tickStatus(s, now); if (s.path && !this.stuck(s)) this.step(s, dt); if (this.stunned(s)) return;
    if (away > 13) { this.warpTo(s, ...z.freeSpot(p.x, p.y, 1.6)); return; }
    const heel = () => { if (away > 2.6 && !p.dead) this.chase(s, p, now, 1.5); }, power = 1 + p.D.sump / 100;
    if (S.mends) {
      heel(); if (now < s.next) return; s.next = now + 0.4; let low = null, f = 0.97; for (const a of [...this.allies(p), ...[...z.sums].filter((e) => e.owner === p)]) if (!a.dead && dist(a, s) < 9 && a.hp / a.hpMax < f) { f = a.hp / a.hpMax; low = a; }
      if (!low) return; s.next = now + S.rate; const v = (p.D.matk * s.mult + p.c.level * 2) * (1 + p.D.healp / 100) * power; this.face(s, low); z.near(s, { t: 'fx', k: 'mothlight', i: s.id, b: low.id, x: +low.x.toFixed(2), y: +low.y.toFixed(2), d: s.d }); if (low.k === 'p') low.heal(v); else { low.hp = Math.min(low.hpMax, low.hp + v); z.near(low, { t: 'hp', i: low.id, hp: Math.ceil(low.hp) }); } return;
    }
    const ok = (m) => m && !m.dead && !m.gone && m.hp > 0 && m.z === z && this.hostile(s, m) && dist(m, p) < 11; let best = ok(p.tgt) ? p.tgt : ok(s.tgt) ? s.tgt : null;
    if (!best) { let bd = 9; for (const m of z.mobs) if (m.tgt && (m.tgt === p || m.tgt === s || m.tgt.owner === p || (p.party && m.tgt.party === p.party)) && ok(m)) { const d = dist(s, m); if (d < bd) { bd = d; best = m; } } }
    s.tgt = best; if (!best) { heel(); return; }
    const arm = S.reach || 1.6; if (dist(s, best) > arm || (S.reach && !sight(z.m, s.x, s.y, best.x, best.y))) { this.chase(s, best, now, S.reach ? arm - 0.6 : 1.1); return; } this.halt(s); if (now < s.next) return; s.next = now + S.rate; this.face(s, best); z.near(s, { t: 'atk', a: s.id, b: best.id, ms: 420, rg: S.reach ? 1 : 0 });
    for (const e of s.aoe ? this.targets(s, best.x, best.y, s.aoe) : [best]) { this.strike(s, e, { mult: s.mult * power, mag: s.best ?? this.magic(p, S), sure: true, status: S.status ? [S.status[0], lv(S.status[1], 1), S.status[2]] : null, k: s.aoe ? s.sk : 0, el: S.el }); if (S.guards && e.k === 'm' && !e.M.still && e.hp > 0 && (e.tgt === p || Math.random() < 0.5)) { e.tgt = s; e.back = false; } }
  }
  tickSummon(s, now, dt) {
    if (s.until <= now || s.owner.gone || s.owner.z !== s.z) { s.z.remove(s, 1); return; } if (s.fel) { fellowTick(this, s, now, dt); return; } if (s.walk) { this.tickSpirit(s, now, dt); return; } if (now < s.next) return;
    let best = s.owner.tgt && this.hostile(s, s.owner.tgt) && dist(s, s.owner.tgt) < 8 ? s.owner.tgt : null, bd = 8; if (!best) for (const m of s.z.mobs) { const d = dist(s, m); if (d < bd && (m.tgt || d < 6) && sight(s.z.m, s.x, s.y, m.x, m.y)) { bd = d; best = m; } }
    if (!best) { s.next = now + 0.3; return; } s.next = now + (s.mega ? 1.4 : 0.7); this.face(s, best); s.z.near(s, { t: 'atk', a: s.id, b: best.id, ms: 400, rg: 1 });
    for (const e of s.aoe ? this.targets(s, best.x, best.y, s.aoe) : [best]) this.strike(s, e, { mult: s.mult * (1 + s.owner.D.sump / 100), sure: true, k: s.mega ? 'megaturret' : 0, el: s.mega ? 'fire' : undefined });
  }

  // ---- monsters
  tickMob(m, dt, now, slow, scan) {
    this.tickStatus(m, now); if (m.hp <= 0 || m.dead) return; const M = m.M, z = m.z;
    if (m.path && !this.stuck(m)) this.step(m, dt); if (m.boss && signTick(this, m, dt, now)) return; if (m.march || this.stunned(m) || m.wind || m.nap || M.still) return;
    if (m.back) { if (dist(m, { x: m.hx, y: m.hy }) < 2.5 || !m.path) { m.back = false; m.dmgBy.clear(); m.called = m.raged = false; m.sgn = 0; m.shelled = m.cross = m.ran = 0; if (m.hp < m.hpMax) { m.hp = m.hpMax; z.near(m, { t: 'hp', i: m.id, hp: m.hp }); } } return; }
    const t = m.tgt;
    if (t) {
      if (m.raid) { if (t.gone || t.dead || t.z !== z || t.hidden || (t.k !== 'm' && dist(m, t) > 11)) { m.tgt = null; return; } } else if (t.gone || t.dead || t.z !== z || t.hidden || Math.hypot(m.x - m.hx, m.y - m.hy) > (m.boss ? 16 : 22) || dist(m, t) > 18) { m.tgt = null; m.back = true; this.walk(m, findPath(z.m, m.x, m.y, m.hx, m.hy, 900)); return; }
      const r = (M.rg || (m.boss ? 2.2 : 1.35)), d = dist(m, t);
      if (M.slam && now > (m.nextSlam || (m.nextSlam = now + 3)) && d < 9) {
        bossMove(this, m, t, now); return;
      }
      if (m.habs.length && habitTick(this, m, t, now)) return;
      if (d > r || (r > 3 && !sight(z.m, m.x, m.y, t.x, t.y))) { this.chase(m, t, now, Math.min(r - 0.3, 5)); return; } this.halt(m);
      if (now >= m.nextAtk) { m.nextAtk = now + (m.boss ? 1.5 : 1.7) * (m.fury > now ? 0.6 : 1) + Math.random() * 0.3; this.face(m, t); z.near(m, { t: 'atk', a: m.id, b: t.id, ms: 600, rg: r > 3 ? 1 : 0, el: m.el }); this.strike(m, t, { mag: M.mg, status: M.st }); }
      return;
    }
    if (scan && m.side && z.keep && z.keep.raid) for (const e of z.mobs) if (e.side && e.side !== m.side && !e.stone && dist(m, e) < 6) { m.tgt = e; return; }
    if (scan && M.ag && (m.look = (m.look || 0) + 1) % 3 === 0) { let bd = m.boss ? 8 : 5.5; const quiet = z.happen && z.happen.H.calm && !m.raid && z.happen; for (const p of z.players) if (!p.dead && !p.hidden && !p.calm && now > p.grace && !(quiet && dist(p, quiet) < 13)) { const d = dist(m, p); if (d < bd && p.c.level < m.level + 14 && this.hostile(m, p) && sight(z.m, m.x, m.y, p.x, p.y)) { bd = d; m.tgt = p; } } if (m.tgt) { z.near(m, { t: 'em', i: m.id, e: 0 }); return; } }
    if (now > m.next) { m.next = now + 3 + Math.random() * 6; const a = Math.random() * 6.283, r = 1 + Math.random() * 3.5, x = m.x + Math.cos(a) * r, y = m.y + Math.sin(a) * r; if (Math.hypot(x - m.hx, y - m.hy) < 7 && sight(z.m, m.x, m.y, x, y) && !this.stuck(m)) this.walk(m, [[x, y]]); }
  }

  // ---- parties
  partySync(pt) { const msg = { t: 'party', id: pt.id, l: pt.lead.c.name, m: pt.m.map((q) => ({ i: q.id, n: q.c.name, lv: q.c.level, l: q.c.line, tr: trOf(q.c), hp: Math.ceil(q.hp), mx: q.hpMax, sp: Math.ceil(q.sp), sm: q.D.spMax, map: q.z.map, x: +q.x.toFixed(1), y: +q.y.toFixed(1), dead: q.dead ? 1 : 0 })) }; for (const q of pt.m) q.send(msg); }
  partyLeave(p) {
    const pt = p.party; if (!pt) return; pt.m = pt.m.filter((q) => q !== p); p.party = null; if (!p.gone) p.send({ t: 'party', id: 0, m: [] }); p.z.near(p, { t: 'pt', i: p.id, pt: 0 });
    for (const q of pt.m) q.note(`${p.c.name} left the party.`);
    if (pt.m.length < 2) { for (const q of pt.m) { q.party = null; q.send({ t: 'party', id: 0, m: [] }); q.z.near(q, { t: 'pt', i: q.id, pt: 0 }); } this.parties.delete(pt.id); } else { if (pt.lead === p) pt.lead = pt.m[0]; this.partySync(pt); }
  }
}

export function dirOf(dx, dy) { // world delta -> screen direction index (E SE S SW W NW N NE)
  const sx = dx - dy, sy = (dx + dy) / 2; return (Math.round(Math.atan2(sy, sx) / (Math.PI / 4)) + 8) % 8;
}

export class Player {
  constructor(w, c, send) {
    Object.assign(this, { w, c, k: 'p', id: EID++, raw: send, out: [], known: new Set(), stale: new Set(), st: {}, buffs: {}, cds: {}, gcd: 0, nextAtk: 0, regen: 0, lastHit: -99, portalAt: 0, grace: 0, d: 2, path: null, party: null, statusp: [], chatT: [], opT: 0, opN: 0 });
    ext(c); this.recompute(); this.hp = Math.max(1, Math.min(this.hpMax, c.hp)); this.sp = Math.min(this.D.spMax, c.sp);
  }
  send(m) { this.out.push(m); }
  anew(e) { if (this.known.delete(e.id)) this.stale.add(e.id); } // it has changed its looks: to be sent again, but still to be taken away if it goes before that
  flush() { if (this.out.length) { this.raw(this.out); this.out = []; } }
  note(m, c = 'info') { this.send({ t: 'note', m, c }); }
  snapshot() { const c = this.c; if (this.boat) this.boat.s.hp = Math.max(1, this.boat.hp); if (this.z && !this.z.inst) { c.map = this.z.map; c.x = this.x; c.y = this.y; } else if (this.z) { const b = this.z.stage && this.stageBack ? this.stageBack : (this.z.home || this.z.vil || this.z.war || this.z.sail) && this.homeBack ? this.homeBack : { map: 'vael', x: 32.5, y: 22.5 }; Object.assign(c, { map: b.map, x: b.x, y: b.y }); } c.hp = this.dead ? 1 : this.hp; c.sp = this.sp; if (this.dead) Object.assign(c, { map: c.save.map, x: c.save.x, y: c.save.y, hp: Math.floor(this.hpMax * 0.5) }); return c; }
  recompute(tell) {
    const g = { statusp: [] }, c = this.c;
    for (const k in c.skills) { const s = SKILLS[k]; if (s && s.type === 'passive') { const m = {}; for (const q in s.mods) m[q] = lv(s.mods[q], c.skills[k]); addMods(g, m); } }
    for (const [slot, it] of Object.entries(c.equip)) if (it) { const I = ITEMS[it.id]; addMods(g, gearMods(I, c.level)); addMods(g, refineBonus(I.slot, it.r || 0)); for (const cd of it.c || []) addMods(g, ITEMS[cd].mods); }
    for (const m of setMods(c)) addMods(g, m); for (const m of starMods(c.x2)) addMods(g, m); for (const m of overMods(c)) addMods(g, m); gather(this, g, [...starBoons(c.x2), ...talkBoons(c), ...(this.runBoons || [])]);
    for (const k in this.buffs) addMods(g, this.buffs[k].mods); for (const m of modsOf(this)) addMods(g, m);
    this.D = derive(c, g); this.D.shapep = g.shapep || 0; this.D.spare = g.spare || 0; if (this.skin && !this.buffs[this.skin.k]) undress(this, true); { const n = heartsOf(c).length; if (n) { this.D.hpMax = Math.round(this.D.hpMax * (1 + n * 0.005)); this.D.spMax = Math.round(this.D.spMax * (1 + n * 0.005)); } } convert(this); this.D.xpp = g.xpp || 0; this.D.dropp = g.dropp || 0; this.statusp = g.statusp; if (!this.D.wall && !this.wallEnd) this.wall = 0; this.hpMax = this.D.hpMax; if (this.hp > this.hpMax) this.hp = this.hpMax; if (this.sp > this.D.spMax) this.sp = this.D.spMax;
    if (tell) this.me();
  }
  me() {
    const c = this.c, D = this.D; this.send({ t: 'me', name: c.name, line: c.line, tier: c.tier, br: c.br, tr: trOf(c), level: c.level, xp: c.xp, need: needBase(c.level), job: c.job, jxp: c.jxp, jneed: needJob(c.tier, c.job), stats: c.stats, pts: c.pts, skp: c.skp, skills: c.skills, cr: c.cr, hp: Math.ceil(this.hp), sp: Math.ceil(this.sp), hot: c.hot, quests: c.quests, done: c.done, visited: c.visited, save: c.save.map,
      D: { hpMax: D.hpMax, spMax: D.spMax, atk: D.atk, matk: D.matk, def: D.def, sdef: D.sdef, mdef: D.mdef, hit: D.hit, flee: D.flee, crit: +D.crit.toFixed(1), aps: +D.aps.toFixed(2), speed: +D.speed.toFixed(2), range: D.range, xpp: D.xpp, dropp: D.dropp, s: D.s }, bf: Object.entries(this.buffs).map(([k, b]) => [k, Math.round((b.until - this.w.now) * 1000)]) });
  }
  meHp() { this.send({ t: 'hs', hp: Math.ceil(this.hp), sp: Math.ceil(this.sp) }); if (this.z) this.z.near(this, { t: 'hp', i: this.id, hp: Math.ceil(this.hp), mx: this.hpMax }, false); }
  bag() { for (const it of this.c.inv) if (it.u && ITEMS[it.id].uq) held(this, it); this.send({ t: 'inv', inv: this.c.inv, eq: this.c.equip, cr: this.c.cr }); }
  enter(map, x, y) {
    let z = typeof map === 'object' ? map : null; if (z) map = z.map; else { if (!has(MAPS, map) || MAPS[map].inst) map = 'haven'; z = this.w.zones[map]; } endWork(this); if (this.mount && (z.inst || (z.def.pvp && !z.keep))) unmount(this); if (!z.sail) sailLeft(this); if (!z.sail && !walkable(z.m, x, y)) { const s = MAPS[map].spawn || [z.m.portals[0].x + 1.5, z.m.portals[0].y + 1.5]; [x, y] = z.freeSpot(s[0] + 0.5, s[1] + 0.5, 1.5); }
    duelOff(this, 'left'); if (this.z && this.z.war && this.z !== z) warLeft(this); if (this.z && this.z.map === 'derby') leaveDerby(this.w, this); if (this.z) { for (const s of [...this.z.sums]) if (s.owner === this) this.z.remove(s); this.z.remove(this); this.endTrade(); }
    Object.assign(this, { x, y, path: null, tgt: null, intent: null, castNow: null, npcAt: null }); this.known.clear(); this.stale.clear(); this.portalAt = this.w.now + 1; this.grace = this.w.now + 3; z.players.add(this); z.add(this); const fresh = !z.inst && !this.c.visited.includes(map); if (fresh) { this.c.visited.push(map); if (this.arrivals !== false) this.grace = this.w.now + 20; }
    this.glide = null; this.padOff = null; this.lock = false; this.carry = ''; this.boost = 1; this.guise = ''; this.morph = ''; this.meek = false; if ((this.runBoons || this.fare) && !z.stage) { this.runBoons = this.fare = null; this.recompute(); } this.send({ t: 'map', ...(z.stage ? { st: z.stage.look() } : {}), ...(this.w.season ? { s: this.w.season } : {}), ...(z.vil ? { vil: z.vil.c.x2.vil } : {}), ...(fresh && this.w.arrivals !== false ? { nw: 1 } : {}), id: map, i: this.id, x, y, c: Math.round(this.w.now * 10) / 10 }); this.me(); this.bag(); census(this); sendExt(this); this.w.view(this); const R = this.w.rift; this.send(R && R.z === z ? { t: 'rift', on: 1, x: R.x, y: R.y, w: R.wave, ms: (R.until - this.w.now) * 1000 } : { t: 'rift', on: 0 }); if (z.happen) z.happen.tell(this); else this.send({ t: 'hap', on: 0 });
    for (const f of z.fields) this.send({ t: 'fd', i: f.id, k: f.k, x: f.x, y: f.y, r: f.r, ms: (f.until - this.w.now) * 1000, o: f.own.id }); this.questVisit(map); if (z.keep) this.send(keepState(this.w, this));
  }
  heal(a, quiet) { if (this.dead) return; a = Math.floor(a); const before = this.hp; this.hp = Math.min(this.hpMax, this.hp + a); if (!quiet || this.hp > before) this.z.near(this, { t: 'heal', i: this.id, a, hp: Math.ceil(this.hp), q: quiet ? 1 : 0 }); if (this.hp !== before) this.meHp(); }
  buff(k, sec, mods, stealth) { if (this.dead) return; this.buffs[k] = { until: this.w.now + sec, mods }; if (mods && mods.wall) this.wall = Math.max(this.wall || 0, this.hpMax * mods.wall / 100); this.recompute(true); this.z.near(this, { t: 'bf', i: this.id, k, on: 1, ms: sec * 1000 }); if (stealth) { this.hidden = true; this.hid = k; this.tgt = null; this.z.near(this, { t: 'hide', i: this.id, on: 1 }); for (const m of this.z.mobs) if (m.tgt === this) { m.tgt = null; m.back = true; } } }
  unhide() { if (!this.hidden) return; this.hidden = false; if (this.prop) { if (this.guise === this.prop) { this.guise = ''; this.z.near(this, { t: 'sc', a: 'guise', i: this.id, k: '' }); } this.prop = ''; } delete this.buffs[this.hid || 'cloak']; this.recompute(true); this.z.near(this, { t: 'hide', i: this.id, on: 0 }); }
  setSit(on) { if (this.dead || this.sit === on) return; this.sit = on; if (on) { this.w.halt(this); this.tgt = null; this.intent = null; } this.z.near(this, { t: 'sit', i: this.id, on: on ? 1 : 0, d: this.d }); }
  rise(pct) { this.dead = false; this.hp = Math.max(1, Math.floor(this.hpMax * pct)); this.sp = Math.max(this.sp, this.D.spMax * 0.2); this.grace = this.w.now + 4; this.z.near(this, { t: 'rise', i: this.id, hp: Math.ceil(this.hp) }); this.me(); }
  gain(xp, jx) {
    const c = this.c; if (c.level < BASE_CAP) { xp *= dawnXp(c.x2); jx *= dawnXp(c.x2); } xp = Math.round(xp); jx = Math.round(jx); let up = false, jup = false; if (c.level < BASE_CAP) c.xp += xp; if (c.job < JOB_CAP) c.jxp += jx;
    while (c.level < BASE_CAP && c.xp >= needBase(c.level)) { c.xp -= needBase(c.level); c.level++; c.pts += statPointsAt(c.level); up = true; } if (c.level >= BASE_CAP) { c.xp = 0; const n = xp > 0 ? starXp(c.x2, xp) : 0, st = c.x2.star; if (n) { count(this, 'stars', n); count(this, 'starRank', st.r, true); rank(this.w, 'star', this, st.r); this.note(`Star rank ${st.r}. ${n > 1 ? `${n} points` : 'One point'} for the star map.`, 'good'); this.send({ t: 'star', r: st.r }); this.z.near(this, { t: 'fx', k: 'refine_ok', i: this.id, b: 0, x: this.x, y: this.y }); if (st.r % 10 === 0) { this.w.all({ t: 'sys', c: 'evo', m: `${c.name} has reached star rank ${st.r}.` }, this); this.dirty = true; } } }
    while (c.job < JOB_CAP && c.jxp >= needJob(c.tier, c.job)) { c.jxp -= needJob(c.tier, c.job); c.job++; c.skp++; jup = true; } if (c.job >= JOB_CAP) c.jxp = 0;
    this.send({ t: 'xp', a: xp, j: jx, ...(c.level >= BASE_CAP && c.x2.star ? { sr: [c.x2.star.r, Math.round(c.x2.star.xp)] } : {}) }); if (up) count(this, 'levels'); if (up) { this.recompute(); this.hp = this.hpMax; this.sp = this.D.spMax; } if (up || jup) { this.z.near(this, { t: 'lvup', i: this.id, b: up ? c.level : 0, j: jup ? c.job : 0 }); this.z.near(this, { t: 'hp', i: this.id, hp: Math.ceil(this.hp), mx: this.hpMax }, false); }
    if (up) { talk(this, 'level', 1, 6); if (this.fel) { this.fel.quiet = 0; fellowSays(this, 'level', 1, 20); } count(this, 'level', c.level, true); rank(this.w, 'level', this, c.level); }
    if ((up || jup) && c.tier < TIERS && c.level >= EVOLVE_BASE[c.tier] && c.job >= JOB_CAP && (c.level === EVOLVE_BASE[c.tier] || c.job === JOB_CAP)) this.note(`You are ready for your next form. ${c.line === 'novice' ? 'Jo Sundry has got a job for you, on the Twelfth Road.' : 'Your guild has got a trial for you.'} Take the gate in Haven to the Hall of Eleven Doors.`, 'good'); if ((up || jup) && c.line === 'novice' && c.tier === 1 && c.level >= CALL.lv && c.job >= CALL.job && (c.level === CALL.lv || c.job === CALL.job)) this.note('Eleven doors have opened. Take the gate in Haven to the Hall of Eleven Doors: every guild has got a trial for you, and you may choose which.', 'good'); if (REBIRTH && up && c.level === BASE_CAP && (c.x2.re || 0) < DAWNS) this.note('You have come to the top. Oracle Unit Seren knows a way to go on from here.', 'good'); this.me();
  }
  // ---- quests
  questKill(mob, map) { for (const id in this.c.quests) { const q = QUESTS[id], p = this.c.quests[id]; if (!q) continue; q.goals.forEach((g, i) => { if ((g.kill === mob || g.zone === map) && p[i] < g.n) { p[i]++; this.send({ t: 'qp', q: id, i, n: p[i] }); } }); } }
  questVisit(map) { for (const id in this.c.quests) { const q = QUESTS[id]; if (q) q.goals.forEach((g, i) => { if (g.visit === map && !this.c.quests[id][i]) { this.c.quests[id][i] = 1; this.send({ t: 'qp', q: id, i, n: 1 }); } }); } }
  questReady(id) { const q = QUESTS[id], p = this.c.quests[id]; return p && q.goals.every((g, i) => (g.item ? this.count(g.item) >= g.n : p[i] >= (g.n || 1))); }
  quest(a, id, m = {}) {
    const q = has(QUESTS, id) ? QUESTS[id] : null, c = this.c; if (!q) return;
    if (a === 'drop') { delete c.quests[id]; return this.me(); } if (!this.nearNpc((n) => n.id === q.npc)) return;
    if (a === 'take') { if (q.auto || (q.season && q.season !== this.w.season) || c.quests[id] || (c.done.includes(id) && !q.repeat) || c.level < q.lv || (q.rebirth && (!REBIRTH || (c.x2.re || 0) >= DAWNS)) || lacking(q, c.done).length || unmet(q, c.x2.cnt) || (q.line && q.line !== c.line) || !tierFits(q, c) || Object.keys(c.quests).length >= 12) return; c.quests[id] = q.goals.map((g) => (g.visit && c.visited.includes(g.visit)) || (q.evolve && c.x2.tried === q.tier) ? 1 : 0); this.note(`Quest accepted: ${q.name}`, 'good'); return this.me(); }
    if (a === 'turnin' && this.questReady(id)) {
      if (q.evolve || q.join) { if (q.line !== c.line || !tierFits(q, c) || c.level < q.lv) return; for (const k in c.quests) { const o = QUESTS[k]; if (k !== id && o && (o.join || (o.evolve && o.tier === q.tier))) delete c.quests[k]; } if (q.evolve === 2 && c.line !== 'novice') c.br = q.br; delete c.x2.tried; } this.payQuest(id);
    }
  }
  // a tale has been played to an end: whatever quest was waiting for it is done on the spot
  finishTale(id) {
    const c = this.c; for (const k in c.quests) { const q = QUESTS[k]; if (!q) continue; q.goals.forEach((g, i) => { if (g.scene === id) { c.quests[k][i] = 1; this.send({ t: 'qp', q: k, i, n: 1 }); } }); if (!q.evolve && !q.join && q.goals.some((g) => g.scene === id) && this.questReady(k)) this.payQuest(k); }
    if (c.x2.call) { const j = joinQuest(c.x2.call), q = QUESTS[j]; c.x2.call = null; if (!c.quests[j] && !c.done.includes(j) && c.line === 'novice' && tierFits(q, c) && c.level >= q.lv && Object.keys(c.quests).length < 12) { c.quests[j] = q.goals.map(() => 0); this.note(`Quest accepted: ${q.name}`, 'good'); this.me(); } }
  }
  payQuest(id) {
    const q = QUESTS[id], c = this.c; for (const g of q.goals) if (g.item) this.take(g.item, g.n); delete c.quests[id]; if (!c.done.includes(id)) c.done.push(id); c.cr += q.cr || 0; for (const [it, n] of q.items || []) this.give({ id: it, n });
    if (q.evolve) this.evolve(q.evolve); if (q.join) this.answer(q.join); if (q.rebirth && !reborn(this, count)) return this.me(); this.send({ t: 'qdone', q: id }); this.gain(q.xp * this.w.xpRate, q.xp * 0.8 * this.w.xpRate); census(this); this.bag();
  }
  // a Wakeling is taken in by one of the ten guilds: the class starts from its first form, and every point comes back
  answer(line) {
    const c = this.c; if (c.line !== 'novice' || c.tier !== 1 || !LINE_IDS.includes(line) || c.level < CALL.lv || c.job < CALL.job) return false; const L = LINES[line]; delete c.quests.call; this.unlearn();
    Object.assign(c, { line, job: 1, jxp: 0, stats: { ...L.start } }); c.skp += 1; const old = [];
    for (const s of Object.keys(c.equip)) if (c.equip[s] && !canWear(ITEMS[c.equip[s].id], c)) { old.push(c.equip[s]); delete c.equip[s]; } c.inv.push(...old); // even into a full bag: nothing may be lost here
    if (!c.equip.weapon) c.equip.weapon = { id: `w_${L.weapon}_2`, u: uid(), r: 0, c: [] }; if (!c.equip.armor) c.equip.armor = { id: `a_${L.armor}_2`, u: uid(), r: 0, c: [] };
    this.shape(`${c.name} has been taken in by a guild: ${L.forms[0]}!`); count(this, 'called', 1, true); return true;
  }
  unlearn() { // every stat and skill point back in the hand
    const c = this.c, st = LINES[c.line].start; for (const k of STATS) for (let v = st[k]; v < c.stats[k]; v++) c.pts += statCost(v); c.stats = { ...st }; for (const k in c.skills) c.skp += c.skills[k]; c.skills = {}; c.hot = c.hot.map((h) => (h && h.startsWith('i:') ? h : null)); this.shed();
  }
  shed() { for (const k in this.buffs) this.z.near(this, { t: 'bf', i: this.id, k, on: 0 }); if (this.hidden) this.unhide(); this.buffs = {}; for (const s of [...this.z.sums]) if (s.owner === this) this.z.remove(s); }
  shape(m) { this.recompute(); this.hp = this.hpMax; this.sp = this.D.spMax; this.z.near(this, { t: 'evo', i: this.id, tr: trOf(this.c), l: this.c.line }); tellLook(this); this.w.all({ t: 'sys', c: 'evo', m }); this.me(); this.bag(); }
  evolve(tier) { const c = this.c; c.tier = tier; c.job = 1; c.jxp = 0; c.skp += 5; c.pts += 10; this.shape(`${c.name} has evolved into ${formName(c.line, trOf(c))}!`); count(this, 'tier', tier, true); if (c.line === 'novice') count(this, 'ownway', tier, true); }
  // ---- inventory
  count(id) { const s = this.c.inv.find((i) => i.id === id && !i.u); return s ? s.n : 0; }
  give(it) { const inv = this.c.inv; if (it.u) { if (inv.length >= BAG) return false; inv.push(it); return true; } const s = inv.find((i) => i.id === it.id && !i.u); if (s) { s.n = Math.min(9999, s.n + it.n); return true; } if (inv.length >= BAG) return false; inv.push({ id: it.id, n: it.n }); return true; }
  take(id, n) { const i = this.c.inv.findIndex((q) => q.id === id && !q.u); if (i < 0 || this.c.inv[i].n < n) return false; if ((this.c.inv[i].n -= n) <= 0) this.c.inv.splice(i, 1); return true; }
  gear(u) { return this.c.inv.find((i) => i.u && i.u === u); }
  nearNpc(f, r = 5) { return this.z.m.npcs.find((n) => f(n) && Math.hypot(n.x + 0.5 - this.x, n.y + 0.5 - this.y) < r); }
  pickup(d) {
    if (d.owner && d.owner !== this.c.name && !(d.party && d.party === this.party) && this.w.now < d.free) return this.note('That belongs to someone else for a moment.', 'warn');
    if (d.cr) { this.c.cr += d.cr; this.send({ t: 'got', it: 'credits', n: d.cr }); } else { if (!this.give(d.item)) return this.note('Your bag is full.', 'warn'); if (ITEMS[d.item.id].uq || ITEMS[d.item.id].kind === 'card') mood(this, 'loot', 0.8, 120); if (ITEMS[d.item.id].uq) talk(this, 'uq', 0.8, 8); this.send({ t: 'got', it: d.item.id, n: d.item.n || 1, r: d.item.r || 0 }); } this.z.remove(d, 2); this.bag();
  }
  endTrade(msg) { const t = this.trade; if (!t) return; for (const p of [t.a, t.b]) { p.trade = null; p.send({ t: 'trade', s: 'end', m: msg || 'Trade cancelled.' }); } }
  tradeSync() { const t = this.trade; for (const p of [t.a, t.b]) { const o = p === t.a ? t.b : t.a, side = (q) => ({ items: t.of.get(q).items, cr: t.of.get(q).cr, ok: t.ok.has(q) ? 1 : 0 }); p.send({ t: 'trade', s: 'open', w: o.c.name, me: side(p), them: side(o) }); } }

  // ---- messages from the client. Everything here is untrusted.
  recv(m) {
    if (this.gone || !m || typeof m !== 'object' || typeof m.t !== 'string') return; const now = this.w.now; if (now - this.opT > 1) { this.opT = now; this.opN = 0; } if (++this.opN > 40) return;
    const f = has(OPS, m.t) ? OPS[m.t] : null; if (!f || lockedOut(this, m.t)) return; if (this.boat && !SAIL_OK.has(m.t)) return; if (this.shop && !STALL_OK.has(m.t)) { if (m.t !== 'stop') this.note('Close your stall first.', 'info'); return; } if (this.dead && !['respawn', 'chat', 'party', 'hot'].includes(m.t)) return; f(this, m, now);
  }
}

const OPS = {
  ...OPS2, ...OPS3, ...HOP_OPS, wear(p, m) { fromCloset(p.w, p, m.m); }, ...HOME_OPS, ...VILLAGE_OPS, ...GARDEN_OPS, ...PAPER_OPS, ...ROCKET_OPS, ...HAT_OPS, ...TALK_OPS, ...SAIL_OPS, ...STAGE_OPS, ...VAULT_OPS, ...DUO_OPS, ...BUSK_OPS, ...NINE_OPS, ...RUMP_OPS, ...KIT_OPS, ...BURGLAR_OPS, ...YARD_OPS, ...SNOW_OPS, ...GOLF_OPS, ...STINT_OPS, ...TABLETOP_OPS, ...CURIO_OPS, ...HOTEL_OPS, ...LAMP_OPS, ...DIG_OPS, ...BUS_OPS, ...LONG_OPS, ...COURT_OPS, ...GATE_OPS, ...HALL_OPS, ...WILD_OPS, ...CLUB_OPS, ...WORD_OPS, ...SWAP_OPS, ...FISH_OPS, ...HAP_OPS, ...CHART_OPS, ...WANTED_OPS, ...PRESS_OPS, ...WATCH_OPS, ...POST_OPS, ...DUEL_OPS, ...CUP_OPS, ...WAR_OPS, ...DERBY_OPS, ...OVER_OPS, ...FELLOW_OPS,
  move(p, m, now) { if (p.hopB > now) { p.hopGo = m; return; } if (p.sit) p.setSit(false); if (p.w.stuck(p)) return; const G = p.z.stage; if (G && G.hole && G.hole.go(p, m)) { p.tgt = null; p.intent = null; p.npcAt = null; p.next = null; return; } p.next = null; if (p.castNow) { p.castNow = null; p.z.near(p, { t: 'castx', i: p.id }); } endWork(p); p.tgt = null; p.intent = null; p.npcAt = null; const path = findPath(duoWalk(p), p.x, p.y, num(m.x), num(m.y)); if (path.length) p.w.walk(p, path); },
  atk(p, m) { const t = p.z.ents.get(m.id); if (!p.w.hostile(p, t)) { if (t && t.stone) { const n = stoneNote(p, t); if (n) p.note(n, 'warn'); } return; } if (p.sit) p.setSit(false); endWork(p); unmount(p); p.tgt = t; p.intent = null; p.repath = 0; },
  stop(p) { endWork(p); p.tgt = null; p.intent = null; p.w.halt(p); },
  skill(p, m, now) { if (has(SKILLS, m.k) || owns(p.c, m.k)) p.w.begin(p, m.k, m, now); },
  sit(p) { p.setSit(!p.sit); },
  emote(p, m, now) { p.lastEm = [int(m.e, 0, 11), now]; p.z.near(p, { t: 'em', i: p.id, e: int(m.e, 0, 11) }); },
  pick(p, m) { const d = p.z.ents.get(m.id); if (!d || d.k !== 'd') return; if (dist(p, d) < 2.2) p.pickup(d); else { p.tgt = null; p.intent = null; p.w.walk(p, findPath(p.z.m, p.x, p.y, d.x, d.y)); } },
  use(p, m, now) {
    const it = has(ITEMS, m.i) ? ITEMS[m.i] : null; if (!it || it.kind !== 'use' || p.count(it.id) < 1 || now < (p.useAt || 0)) return; if (p.c.level < it.lvl) return p.note(`Needs level ${it.lvl}.`, 'warn'); const e = it.effect; p.useAt = now + 0.45; if (p.duel) return p.note('Not in a duel. That would be cheating.', 'warn'); if (p.z.war) return p.note('No bottles on the field. That has been the rule since the Vicar in 1866.', 'warn'); if (e.chart) return readChart(p.w, p);
    if (e.home && p.z.def.pvp && !p.z.keep) return p.note('Not in here.', 'warn'); p.take(it.id, 1); if (e.hp) p.heal(e.hp + (p.hpMax * (e.hpp || 0)) / 100); if (e.sp) { p.sp = Math.min(p.D.spMax, p.sp + e.sp + (p.D.spMax * (e.spp || 0)) / 100); p.meHp(); }
    if (e.cleanse) for (const k in p.st) p.w.cure(p, k); if (e.buff) p.buff(e.buff, e.dur, e.mods); if (e.blink) { const [x, y] = p.z.randomSpot(0); p.tgt = null; p.intent = null; p.w.warpTo(p, x, y); } if (e.home) { const s = p.c.save; p.enter(s.map, s.x, s.y); } p.z.near(p, { t: 'used', i: p.id, it: it.id }); p.bag(); if (e.hp || e.sp || e.buff) trip(p.w, p, 'drink', p.tgt);
  },
  equip(p, m) {
    const it = p.gear(m.u); if (!it) return; const I = ITEMS[it.id]; if (!canWear(I, p.c)) return p.note('You cannot wear that.', 'warn'); let slot = I.slot; if (slot === 'acc') slot = m.slot === 'acc2' || (m.slot !== 'acc1' && p.c.equip.acc1 && !p.c.equip.acc2) ? 'acc2' : 'acc1';
    const old = p.c.equip[slot]; p.c.inv.splice(p.c.inv.indexOf(it), 1); if (old) p.c.inv.push(old); p.c.equip[slot] = it; p.recompute(true); p.bag(); if (slot === 'costume' || slot === 'weapon') tellLook(p);
  },
  unequip(p, m) { if (!SLOTS.includes(m.slot) || !p.c.equip[m.slot]) return; if (p.c.inv.length >= BAG) return p.note('Your bag is full.', 'warn'); p.c.inv.push(p.c.equip[m.slot]); delete p.c.equip[m.slot]; p.recompute(true); p.bag(); if (m.slot === 'costume' || m.slot === 'weapon') tellLook(p); },
  stat(p, m) { if (m.auto) { const plan = spend(p.c); for (const k in plan) for (let i = 0; i < plan[k]; i++) { p.c.pts -= statCost(p.c.stats[k]); p.c.stats[k]++; } return p.recompute(true); } if (!STATS.includes(m.k)) return; let n = int(m.n || 1, 1, 10); while (n-- > 0) { const v = p.c.stats[m.k], c = statCost(v); if (v >= STAT_CAP || p.c.pts < c) break; p.c.stats[m.k]++; p.c.pts -= c; } p.recompute(true); },
  learn(p, m) { const s = has(SKILLS, m.k) ? SKILLS[m.k] : null, c = p.c; if (!s || !canLearn(s, c) || c.skp < 1 || (c.skills[m.k] || 0) >= s.max) return; for (const r in s.req) if ((c.skills[r] || 0) < s.req[r]) return; c.skills[m.k] = (c.skills[m.k] || 0) + 1; c.skp--; if (s.type !== 'passive' && !c.hot.includes(m.k)) { const i = [0, 1, 2, 3, 4, 5, 6].find((q) => !c.hot[q]); if (i != null) c.hot[i] = m.k; } p.recompute(true); },
  hot(p, m) { if (!Array.isArray(m.s)) return; p.c.hot = m.s.slice(0, 18).map((v) => (typeof v === 'string' && (has(SKILLS, v) || owns(p.c, v) || (v.startsWith('i:') && has(ITEMS, v.slice(2)))) ? v : null)); },
  respawn(p) { if (!p.dead) return; const s = p.c.save; p.dead = false; p.hp = Math.floor(p.hpMax * 0.5); p.sp = Math.floor(p.D.spMax * 0.5); if (p.z.keep) { const [x, y] = p.z.freeSpot(29.5, 49, 1.2); p.enter('keep', x, y); } else if (p.z.def.pvp) { const [x, y] = p.z.randomSpot(0); p.enter(p.z.id, x, y); } else p.enter(s.map, s.x, s.y); },
  chat(p, m, now) {
    const txt = String(m.m || '').replace(/[\u0000-\u001f\u007f]/g, '').trim().slice(0, 160); if (!txt) return; p.chatT = p.chatT.filter((t) => now - t < 8); if (p.chatT.length >= 6) return p.note('Slow down a little.', 'warn'); p.chatT.push(now); p.lastSay = m.c === 'say' || !['all', 'party', 'guild', 'w'].includes(m.c) ? [txt, now] : null; const msg = { t: 'chat', c: m.c, n: p.c.name, i: p.id, m: txt };
    if (m.c === 'all') p.w.all(msg); else if (m.c === 'party') { if (p.party) for (const q of p.party.m) q.send(msg); else p.note('You are not in a party.', 'warn'); } else if (m.c === 'guild') { if (p.guild) for (const q of guildOnline(p.w, p.guild)) q.send(msg); else p.note('You are not in a guild.', 'warn'); } else if (m.c === 'w') { const q = p.w.players.get(String(m.to || '').toLowerCase()); if (!q) return p.note('They are not online.', 'warn'); q.send({ ...msg, c: 'w' }); p.send({ ...msg, c: 'wo', n: q.c.name }); } else p.z.near(p, { ...msg, c: 'say' });
  },
  npc(p, m) { const n = p.z.m.npcs.find((q) => q.id === m.id); if (!n) return; if (Math.hypot(n.x + 0.5 - p.x, n.y + 0.5 - p.y) > 3.2) { p.tgt = null; p.w.walk(p, findPath(p.z.m, p.x, p.y, n.x + 0.5, n.y + 0.5)); return; } p.w.halt(p); p.send({ t: 'npc', id: n.id }); },
  quest(p, m) { p.quest(m.a, m.id, m); },
  doors(p) { if (p.nearNpc((q) => q.role === 'evolve') && !p.lock && !p.dead) p.enter('hall8'); },
  // heroes who evolved before the roads forked may look down the other one, once
  road(p, m) { const c = p.c; if (!p.nearNpc((q) => q.role === 'evolve') || c.tier < 2 || c.br != null || c.line === 'novice' || (m.br !== 0 && m.br !== 1)) return; c.br = m.br; if (m.br) { for (const k in c.skills) if (SKILLS[k].tier > 1) { c.skp += c.skills[k]; delete c.skills[k]; } c.hot = c.hot.map((h) => (h && !h.startsWith('i:') && !c.skills[h] ? null : h)); p.shed(); p.shape(`${c.name} has taken the other road: ${formName(c.line, trOf(c))}!`); } else p.me(); },
  buy(p, m) {
    const n = p.nearNpc((q) => q.shop && has(SHOPS, q.shop) && SHOPS[q.shop].includes(m.i)) || (p.nearNpc((q) => q.role === 'operator') && SHOPS.field.includes(m.i)); if (!n) return; const it = ITEMS[m.i], q = it.kind === 'gear' ? 1 : int(m.n, 1, 999), cost = it.price * q; if (p.c.cr < cost) return p.note('Not enough credits.', 'warn');
    if (!p.give(it.kind === 'gear' ? { id: it.id, u: uid(), r: 0, c: [] } : { id: it.id, n: q })) return p.note('Your bag is full.', 'warn'); p.c.cr -= cost; p.send({ t: 'got', it: it.id, n: q, buy: 1 }); p.bag();
  },
  sell(p, m) { if (!p.nearNpc((q) => q.shop || q.role === 'operator')) return; let got = 0, sold = 1; if (m.old) { for (const it of outgrown(p.c, p.c.inv)) { p.c.inv.splice(p.c.inv.indexOf(it), 1); got += Math.floor(sellPrice(ITEMS[it.id])); sold++; } if (!got) return; } else if (m.u) { const it = p.gear(m.u); if (!it) return; if (ITEMS[it.id].bound) return p.note('This one stays with you.', 'warn'); p.c.inv.splice(p.c.inv.indexOf(it), 1); got = sellPrice(ITEMS[it.id]) * (1 + 0.3 * (it.r || 0)); } else if (has(ITEMS, m.i)) { const n = int(m.n, 1, p.count(m.i)); if (!p.count(m.i) || !p.take(m.i, n)) return; got = sellPrice(ITEMS[m.i]) * n; sold = n; } p.c.cr += Math.floor(got); count(p, 'sells', sold); p.send({ t: 'got', it: 'credits', n: Math.floor(got) }); p.bag(); },
  refine(p, m) {
    if (!p.nearNpc((q) => q.refine)) return; const slot = SLOTS.find((s) => p.c.equip[s] && p.c.equip[s].u === m.u), it = p.gear(m.u) || (slot && p.c.equip[slot]); if (!it) return; const I = ITEMS[it.id]; if (I.slot === 'acc' || I.slot === 'costume' || it.r >= 10) return p.note('That cannot be refined further.', 'warn');
    const ore = I.slot === 'weapon' ? 'staralloy' : 'aetherore', fee = 100 * (I.tier + 1) * (it.r + 1); if (p.count(ore) < 1) return p.note(`You need ${ITEMS[ore].name}.`, 'warn'); if (p.c.cr < fee) return p.note('Not enough credits.', 'warn'); p.take(ore, 1); p.c.cr -= fee;
    const ok = Math.random() < refineRate(it.r); count(p, 'refines'); if (it === p.c.equip.weapon) talk(p, 'refine', 1, 4); if (ok) { it.r++; count(p, 'refine', it.r, true); } else it.r = Math.max(0, it.r - (it.r >= 6 ? 2 : 1)); p.send({ t: 'refine', ok: ok ? 1 : 0, r: it.r, it: it.id }); p.z.near(p, { t: 'fx', k: ok ? 'refine_ok' : 'refine_bad', i: p.id, b: 0, x: p.x, y: p.y }); p.recompute(true); p.bag(); if (slot === 'weapon') tellLook(p);
  },
  card(p, m) { const C = has(ITEMS, m.i) ? ITEMS[m.i] : null; if (!C || C.kind !== 'card' || p.count(C.id) < 1) return; const slot = SLOTS.find((s) => p.c.equip[s] && p.c.equip[s].u === m.u), it = p.gear(m.u) || (slot && p.c.equip[slot]); if (!it) return; const I = ITEMS[it.id]; if (I.slot !== C.slot || (it.c || []).length >= I.cards) return p.note('That card does not fit there.', 'warn'); p.take(C.id, 1); (it.c = it.c || []).push(C.id); count(p, 'cards'); p.note(`${C.name} socketed into ${I.name}.`, 'good'); p.recompute(true); p.bag(); },
  store(p, m) {
    if (!p.nearNpc((q) => q.role === 'operator') && !nearUse(p, 'store')) return; const c = p.c, a = m.d === 'in' ? c.inv : c.store, b = m.d === 'in' ? c.store : c.inv, cap = m.d === 'in' ? STORE : BAG;
    if (m.u) { const i = a.findIndex((q) => q.u === m.u); if (i >= 0 && b.length < cap) b.push(a.splice(i, 1)[0]); } else if (m.i) { const i = a.findIndex((q) => q.id === m.i && !q.u); if (i < 0) return; const n = int(m.n, 1, a[i].n), s = b.find((q) => q.id === m.i && !q.u); if (!s && b.length >= cap) return; if (s) s.n += n; else b.push({ id: m.i, n }); if ((a[i].n -= n) <= 0) a.splice(i, 1); } p.bag(); p.send({ t: 'store', s: c.store });
  },
  warp(p, m) { if (!p.nearNpc((q) => q.role === 'operator') || !has(MAPS, m.to) || !p.c.visited.includes(m.to) || m.to === p.z.map) return; const fee = WARP_COST[m.to]; if (p.c.cr < fee) return p.note('Not enough credits.', 'warn'); p.c.cr -= fee; const z = p.w.zones[m.to], g = z.m.portals[0], s = MAPS[m.to].spawn; const [x, y] = s ? z.freeSpot(s[0] + 0.5, s[1] + 0.5, 1.5) : z.freeSpot(g.x + 2.5, g.y + 1.5, 1.5); p.enter(m.to, x, y); },
  save(p) { if (!p.nearNpc((q) => q.role === 'operator')) return; if (p.z.inst) return; p.c.save = { map: p.z.map, x: p.x, y: p.y }; p.note(`Save point set: ${p.z.def.name}.`, 'good'); p.me(); },
  reset(p) { if (!p.nearNpc((q) => q.role === 'reset')) return; const c = p.c, fee = c.level * 60; if (c.cr < fee) return p.note('Not enough credits.', 'warn'); c.cr -= fee; p.unlearn(); p.recompute(true); p.bag(); p.note('Your points are yours again.', 'good'); },
  party(p, m) {
    const w = p.w;
    if (m.a === 'invite') { const q = w.players.get(String(m.n || '').toLowerCase()); if (!q || q === p) return p.note('They are not online.', 'warn'); if (q.party) return p.note('They already have a party.', 'warn'); if (p.party && (p.party.lead !== p || p.party.m.length >= PARTY_MAX)) return p.note('You cannot invite more people.', 'warn'); q.inv = { from: p, t: w.now + 30 }; q.send({ t: 'pinv', n: p.c.name }); p.note(`Invited ${q.c.name}.`); } else if (m.a === 'accept') { const v = p.inv; p.inv = null; if (!v || v.t < w.now || v.from.gone || p.party) return; const l = v.from; if (!l.party) { l.party = { id: EID++, lead: l, m: [l] }; w.parties.set(l.party.id, l.party); l.z.near(l, { t: 'pt', i: l.id, pt: l.party.id }); } if (l.party.m.length >= PARTY_MAX) return; p.party = l.party; l.party.m.push(p); p.z.near(p, { t: 'pt', i: p.id, pt: p.party.id }); for (const q of l.party.m) q.note(`${p.c.name} joined the party.`, 'good'); w.partySync(l.party); } else if (m.a === 'leave') w.partyLeave(p); else if (m.a === 'kick' && p.party && p.party.lead === p) { const q = p.party.m.find((x) => x.c.name === m.n); if (q && q !== p) w.partyLeave(q); }
  },
  trade(p, m) {
    const w = p.w, t = p.trade;
    if (m.a === 'ask') { const q = w.players.get(String(m.n || '').toLowerCase()); if (!q || q === p || q.z !== p.z || dist(p, q) > 8 || q.trade || q.shop || t) return p.note('They cannot trade right now.', 'warn'); q.tinv = { from: p, t: w.now + 30 }; q.send({ t: 'tinv', n: p.c.name }); p.note(`Asked ${q.c.name} to trade.`); } else if (m.a === 'accept') { const v = p.tinv; p.tinv = null; if (!v || v.t < w.now || v.from.gone || v.from.trade || t || v.from.z !== p.z) return; const T = { a: v.from, b: p, of: new Map(), ok: new Set() }; for (const q of [T.a, T.b]) { T.of.set(q, { items: [], cr: 0 }); q.trade = T; } p.tradeSync(); } else if (!t) return;
    else if (m.a === 'cancel') p.endTrade(); else if (m.a === 'cr') { t.of.get(p).cr = int(m.n, 0, p.c.cr); t.ok.clear(); p.tradeSync(); } else if (m.a === 'add') { const o = t.of.get(p); if (o.items.length >= 12) return; if (m.u) { const it = p.gear(m.u); if (it && ITEMS[it.id].bound) return p.note('This one stays with you.', 'warn'); if (!it || o.items.some((q) => q.u === m.u)) return; o.items.push({ ...it }); } else { const n = int(m.n, 1, p.count(m.i)); if (!has(ITEMS, m.i) || !p.count(m.i) || o.items.some((q) => q.id === m.i && !q.u)) return; o.items.push({ id: m.i, n }); } t.ok.clear(); p.tradeSync(); } else if (m.a === 'del') { t.of.get(p).items.splice(int(m.n, 0, 99), 1); t.ok.clear(); p.tradeSync(); } else if (m.a === 'ok') {
      t.ok.add(p); if (t.ok.size < 2) return p.tradeSync(); const valid = [t.a, t.b].every((q) => { const o = t.of.get(q), other = q === t.a ? t.b : t.a; return q.c.cr >= o.cr && other.c.inv.length + o.items.length <= BAG && o.items.every((i) => (i.u ? q.gear(i.u) : q.count(i.id) >= i.n)); }); if (!valid) return p.endTrade('The trade no longer works.');
      const moved = [t.a, t.b].map((q) => { const o = t.of.get(q); q.c.cr -= o.cr; return { cr: o.cr, items: o.items.map((i) => { if (!i.u) { q.take(i.id, i.n); return { id: i.id, n: i.n }; } const g = q.gear(i.u); q.c.inv.splice(q.c.inv.indexOf(g), 1); return g; }) }; }); [t.b, t.a].forEach((q, i) => { q.c.cr += moved[i].cr; for (const it of moved[i].items) q.give(it); q.bag(); q.me(); w.onSave(q.snapshot()); }); p.endTrade('Trade complete.');
    }
  },
  drop(p, m) { const it = m.u ? p.gear(m.u) : null; if (it) p.c.inv.splice(p.c.inv.indexOf(it), 1); else if (has(ITEMS, m.i)) p.take(m.i, int(m.n || 1, 1, 9999)); p.bag(); },
  dev(p, m) { if (!p.w.dev) return; const c = p.c; if (m.hap) { const [x, y] = p.z.freeSpot(p.x, p.y, 4); openHappening(p.w, p.z, m.hap, x, y); return; } if (m.lv) { c.level = int(m.lv, 1, BASE_CAP); c.pts += 200; } if (m.line && ALL_LINES.includes(m.line)) { c.line = m.line; delete c.br; c.skills = {}; c.equip = { weapon: { id: `w_${LINES[m.line].weapon}_1`, u: uid(), r: 0, c: [] } }; } if (m.br != null) c.br = int(m.br, 0, 1); if (m.tier) { c.tier = int(m.tier, 1, TIERS); tellLook(p); } if (m.job) { c.job = int(m.job, 1, JOB_CAP); c.skp += 60; } if (m.cr) c.cr += int(m.cr, 0, 1e9); if (m.give && has(ITEMS, m.give)) p.give(ITEMS[m.give].kind === 'gear' ? { id: m.give, u: uid(), r: int(m.r || 0, 0, 10), c: [] } : { id: m.give, n: int(m.n || 1, 1, 999) }); p.recompute(); if (m.heal) { p.hp = p.hpMax; p.sp = p.D.spMax; } if (m.map) { if (m.nw) c.visited = c.visited.filter((k) => k !== m.map); else if (has(MAPS, m.map) && !c.visited.includes(m.map)) c.visited.push(m.map); p.enter(m.map, num(m.x), num(m.y)); } if (m.raid) openRaid(p.w); if (m.rift) openRift(p.w, p.z, p.x + 3, p.y); if (m.spire) c.x2.spire = int(m.spire, 0, 999); if (m.star) { c.x2.star = { r: int(m.star, 0, 140), xp: 0, n: [] }; } if (m.uq) { c.x2.ov.cab = Object.fromEntries(UNIQUE_IDS.slice(0, int(m.uq, 0, 250)).map((k, i) => [k, i % 6])); } if (m.big) summonOverdue(p.w, m.big, p.z, 8); if (m.play) play(p, m.play, m.o); if (m.elite) { const [x, y] = p.z.freeSpot(p.x, p.y, 4), e = p.z.spawnMob(m.elite, x, y); makeElite(e); } p.dirty = true; p.me(); p.bag(); },
};
Object.assign(OPS, useSets(OPS));
useOver({ count, makeElite, rank, Stage, sendExt });
